"""Extract keyword sections from a PDF software manual, reusing the paper PDF layout code.

The paper pipeline (scripts/prepare_step1.py) already turns PDF pages into ordered text
blocks with page and bbox. This adapter reuses those blocks and cuts at headings:

  * numbered headings      1 Introduction / 2.3.4 Solvation
  * short bold lines       (flags & 16, 3-90 chars, no trailing period)
  * ALL-CAPS headings

Each section keeps its start page and bbox, so a manual answer can cite page/bbox the same
way a paper answer cites segments. Text order is the same single/two-column heuristic as the
paper parser; no OCR is involved (these manuals are text PDFs).

Input directory layout (created by hand or by the fetch script for HTML):
    文献库/软件手册/<software>/<version>/
        manual.pdf
        manifest.json   {"software","version","pdf_url","licence","terms_url"}
        meta.json       {"software","version","fetched_at","licence","source"}
Output: sections.jsonl with the same fields as the HTML extractor, plus page/bbox.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/extract_pdf_manual.py \
        文献库/软件手册/amber/25
"""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import statistics

import pymupdf

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import prepare_step1 as p1  # noqa: E402  (layout_blocks / reading_order / clean_text)

NUM_HEAD = re.compile(r"^\d+(?:\.\d+){0,3}\.?\s+[A-Z][^\n]{2,80}$")
CAPS_HEAD = re.compile(r"^[A-Z][A-Z0-9 \-/&,()]{3,70}$")
SKIP_HEAD = re.compile(r"^(?:figure|fig\.|table|contents|index|references|bibliography)\b", re.I)


def body_size(blocks):
    sizes = []
    for b in blocks:
        for line in b["lines"]:
            for sp in line["spans"]:
                if sp["text"].strip():
                    sizes.extend([sp["size"]] * len(sp["text"]))
    return statistics.median(sizes) if sizes else 10.0


def is_toc_page(blocks):
    dots = 0
    for b in blocks:
        for line in b["lines"]:
            if re.search(r"\.{5,}\s*\d*\s*$", line["text"]):
                dots += 1
    return dots >= 5


def manual_heading(block, body=10.0):
    lines = [l for l in block["lines"] if l["text"].strip()]
    if not lines:
        return None
    first = lines[0]
    text = first["text"].translate(p1.LIGATURES).strip()
    if len(text) < 3 or len(text) > 90 or SKIP_HEAD.match(text):
        return None
    spans = [s for s in first["spans"] if s["text"].strip()]
    bold = bool(spans) and all(s["flags"] & 16 for s in spans)
    size = max((s["size"] for s in spans), default=0)
    big = size >= body * 1.18
    if NUM_HEAD.match(text) and (big or (bold and size >= body * 1.05) or len(text) < 70 and big):
        return text.rstrip(".")
    if CAPS_HEAD.match(text) and len(text.split()) <= 8 and (big or bold):
        return text
    if big and bold and not text.endswith(".") and not re.search(r"[,;=]", text) and len(lines) == 1:
        return text
    return None


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    for d in sys.argv[1:]:
        out_dir = Path(d)
        man = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
        meta = json.loads((out_dir / "meta.json").read_text(encoding="utf-8"))
        pdf = out_dir / "manual.pdf"
        if not pdf.is_file():
            raise SystemExit("missing %s" % pdf)
        doc = pymupdf.open(pdf)
        pdf_hash = sha256(pdf)
        sections, current = [], None
        for pno, page in enumerate(doc, start=1):
            blocks = p1.layout_blocks(page)
            if is_toc_page(blocks):
                continue
            body = body_size(blocks)
            ordered, _mode = p1.reading_order(blocks, page.rect.width)
            for b in ordered:
                text, _edits = p1.clean_text(b["raw_text"])
                # PDFs carry NUL/control characters that PostgreSQL text cannot store
                text = text.replace(chr(0), "")
                text = "".join(ch for ch in text if ch in (chr(10), chr(9)) or ord(ch) >= 32)
                if not text:
                    continue
                heading = manual_heading(b, body)
                if heading:
                    current = {"heading": heading, "page": pno,
                               "bbox": list(b["bbox"]), "parts": [(pno, text)]}
                    sections.append(current)
                elif current is not None:
                    current["parts"].append((pno, text))
        out = []
        seen = {}
        max_chars = 4000
        for s in sections:
            # a misplaced heading can swallow dozens of pages; cut long sections at page
            # boundaries so one card stays a readable, citable unit
            chunks, buf, blen, bpage = [], [], 0, None
            for pno, text in s["parts"]:
                if blen + len(text) > max_chars and buf:
                    chunks.append((bpage, chr(10).join(buf)))
                    buf, blen = [], 0
                if not buf:
                    bpage = pno
                buf.append(text)
                blen += len(text)
            if buf:
                chunks.append((bpage, chr(10).join(buf)))
            for i, (pno, text) in enumerate(chunks):
                if sum(1 for ln in text.splitlines() if re.search(r"(?:\.\s*){5,}", ln)) >= 5:
                    continue  # residual table-of-contents block
                kw = s["heading"] if len(chunks) == 1 else "%s (part %d)" % (s["heading"], i + 1)
                seen[kw] = seen.get(kw, 0) + 1
                key = kw if seen[kw] == 1 else "%s#%d" % (kw, seen[kw])
                out.append({
                    "section_id": "%s-%s:%s" % (meta["software"].lower(), meta["version"], key),
                    "software": meta["software"], "version": meta["version"],
                    "keyword": key, "page_id": None,
                    "section_path": [s["heading"]],
                    "anchor": None,
                    "source_url": man.get("pdf_url") or "",
                    "page": pno,
                    "bbox": s["bbox"],
                    "text": text,
                    "sha256_page": pdf_hash,
                    "licence": meta.get("licence"),
                })
        # citation-safe ids
        from extract_sections import cite_id
        for s in out:
            s["cite_id"] = cite_id(s["section_id"])
        target = out_dir / "sections.jsonl"
        with target.open("w", encoding="utf-8") as fh:
            for s in out:
                fh.write(json.dumps(s, ensure_ascii=False) + "\n")
        print("%s %s: %d sections from %d pages -> %s"
              % (meta["software"], meta["version"], len(out), len(doc), target))


if __name__ == "__main__":
    main()
