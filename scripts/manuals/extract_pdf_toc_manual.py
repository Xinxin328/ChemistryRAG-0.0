"""Cut a PDF manual at its own bookmarks (outline) instead of guessing headings by font.

All three purchased/downloaded manuals carry a real PDF outline:
    Multiwfn 650 entries, AMBER 284, FHI-aims 198.
Font-size heuristics mis-split Multiwfn badly; the outline gives exact titles, levels and
start pages. Sections are the text between consecutive outline entries:

  * different pages: text from the heading down to the page before the next entry
  * same page:        text between the two heading positions on that page

Output keeps page and bbox, same schema as the HTML extractor, so cards cite PDF pages.
This costs nothing and needs no external API (OXR quota is limited).

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/extract_pdf_toc_manual.py \
        文献库/软件手册/multiwfn/2026.11 文献库/软件手册/amber/25 文献库/软件手册/fhi-aims/2026.10
"""
import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from extract_sections import cite_id  # noqa: E402

MAX_LEVEL = 3
SKIP_TITLE = re.compile(r"^(contents|table of contents|index|references|bibliography)$", re.I)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def norm(s):
    return re.sub(r"[^a-z0-9]+", "", s.lower())[:60]


def page_blocks(page):
    blocks = []
    for b in page.get_text("blocks"):
        if b[6] != 0:
            continue
        text = " ".join((b[4] or "").split())
        if text:
            blocks.append({"bbox": list(b[:4]), "text": text, "y": b[1], "x": b[0]})
    return blocks


def find_heading(blocks, title):
    want = norm(title)
    for b in blocks:
        got = norm(b["text"])
        if got and (got == want or got.startswith(want) or want.startswith(got)):
            return b
    # fall back to the first block whose text contains the title's first 25 chars
    for b in blocks:
        if want[:25] and want[:25] in norm(b["text"]):
            return b
    return None


def text_of(blocks, y0, y1, same_page=True):
    picked = [b for b in blocks if (not same_page or y0 <= b["y"] < y1)]
    return "\n".join(b["text"] for b in sorted(picked, key=lambda b: (b["y"], b["x"])))


def main():
    for d in sys.argv[1:]:
        out_dir = Path(d)
        man = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
        meta = json.loads((out_dir / "meta.json").read_text(encoding="utf-8"))
        pdf = out_dir / "manual.pdf"
        doc = pymupdf.open(pdf)
        pdf_hash = sha256(pdf)
        toc = [e for e in doc.get_toc(simple=True)
               if 1 <= e[0] <= MAX_LEVEL and 1 <= e[2] <= len(doc) and e[1].strip()]
        entries = [(lvl, title.strip(), pno) for lvl, title, pno in toc
                   if not SKIP_TITLE.match(title.strip())]
        out, seen = [], {}
        for i, (level, title, pno) in enumerate(entries):
            nxt_page = entries[i + 1][2] if i + 1 < len(entries) else len(doc)
            nxt_title = entries[i + 1][1] if i + 1 < len(entries) else None
            page = doc[pno - 1]
            blocks = page_blocks(page)
            head = find_heading(blocks, title)
            y0 = head["y"] if head else 0.0
            if nxt_page == pno and nxt_title:
                nblocks = page_blocks(page)
                nh = find_heading(nblocks, nxt_title)
                y1 = nh["y"] if nh and nh["y"] > y0 else float("inf")
                text = text_of(nblocks, y0, y1, True)
                bbox = head["bbox"] if head else None
            else:
                parts = [text_of(blocks, y0, float("inf"), True)]
                for p in range(pno + 1, min(nxt_page, len(doc))):
                    parts.append(text_of(page_blocks(doc[p - 1]), 0, float("inf"), False))
                text = "\n".join(t for t in parts if t)
                bbox = head["bbox"] if head else None
            text = text.replace(chr(0), "")
            text = "".join(ch for ch in text if ch in (chr(10), chr(9)) or ord(ch) >= 32)
            if len(text) < 20:
                continue
            seen[title] = seen.get(title, 0) + 1
            key = title if seen[title] == 1 else "%s#%d" % (title, seen[title])
            out.append({
                "section_id": "%s-%s:%s" % (meta["software"].lower(), meta["version"], key),
                "software": meta["software"], "version": meta["version"],
                "keyword": key, "page_id": None, "section_path": [title],
                "anchor": None, "source_url": man.get("pdf_url") or "",
                "page": pno, "bbox": bbox, "text": text,
                "sha256_page": pdf_hash, "licence": meta.get("licence"),
            })
        for s in out:
            s["cite_id"] = cite_id(s["section_id"])
        target = out_dir / "sections.jsonl"
        with target.open("w", encoding="utf-8") as fh:
            for s in out:
                fh.write(json.dumps(s, ensure_ascii=False) + "\n")
        print("%s %s: %d TOC sections from %d pages -> %s"
              % (meta["software"], meta["version"], len(out), len(doc), target))


if __name__ == "__main__":
    main()
