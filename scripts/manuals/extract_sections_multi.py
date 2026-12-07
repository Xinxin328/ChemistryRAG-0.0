"""Extract keyword sections from generic manual HTML (LAMMPS, GROMACS, PLUMED, QE, NAMD).

The CP2K/VASP extractor in extract_sections.py is source-specific. This one is driven by the
manifest: every page says how it should be cut.

  split: "page"     one section for the whole page (keyword given in the manifest)
  split: "dt"       one section per <dt id="..."> entry (GROMACS mdp options)
  split: "anchors"  one section per <a name="idN"></a><a name="VAR"></a> (Quantum ESPRESSO
                    input variables)
  split: "headings" one section per h2/h3 (NAMD chapters, fallback)

Output: sections.jsonl next to the manifest, same fields as the CP2K/VASP version:
section_id, cite_id, software, version, keyword, page_id, section_path, anchor, source_url,
text, sha256_page, licence. Defaults are not parsed here; they stay inside the section text.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/extract_sections_multi.py \
        文献库/软件手册/lammps/stable 文献库/软件手册/gromacs/2024.5 ...
"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from extract_sections import cite_id, page_title, sha, to_text  # noqa: E402

DT_RE = re.compile(r'<dt[^>]*\bid="([^"]+)"[^>]*>(.*?)</dt>', re.S)
ANCHOR_RE = re.compile(r'<a name="id\d+"></a><a name="([^"]+)"></a>', re.S)
HEAD_RE = re.compile(r'<h([23])[^>]*(?:id="([^"]*)")?[^>]*>(.*?)</h\1>', re.S | re.I)
# NAMD parameter lists: <LI><B><TT>name </TT></B> ... Acceptable Values ... Default Value
LI_RE = re.compile(r'<li>\s*<b><tt>([^<]+)</tt>', re.S | re.I)
# Phonopy command options: <li><p><code>...<span class="pre">--mesh</span>...
LI_CODE_RE = re.compile(r'<li>\s*<p>(.*?)</p>', re.S | re.I)
CODE_RE = re.compile(r'<span class="pre">(--[a-z0-9-]+)</span>', re.I)


def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def clean_keyword(s):
    """Strip Sphinx permalink glyphs and Molcas-style section numbers."""
    s = clean(s).replace("", "").strip()
    s = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", s)
    return s.strip(" ¶#")


def sections_for_page(raw, page, meta, url):
    split = page.get("split") or ("page" if page.get("keyword") else "headings")
    title = re.sub(r"\s*\([^()]*User's Guide\)\s*$", "", page_title(raw)).strip()
    title = re.sub(r"\s*[—-]\s*Molcas Manual.*$", "", title)
    title = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", title).strip()
    out = []
    if split == "page":
        keyword = page.get("keyword") or title.replace(" - VASP Wiki", "").strip()
        return [{"keyword": keyword, "anchor": None,
                 "section_path": page.get("section_path") or [keyword],
                 "text": to_text(raw)}], title
    if split == "anchors":
        hits = [(m.start(), m.group(1)) for m in ANCHOR_RE.finditer(raw)]
    elif split == "li":
        hits = [(m.start(), m.group(1).strip()) for m in LI_RE.finditer(raw)]
    elif split == "li_code":
        # one section per option list item; every code in the item becomes an alias
        heads = [(m.start(), clean_keyword(m.group(3))) for m in HEAD_RE.finditer(raw)]
        hits = []
        for m in LI_CODE_RE.finditer(raw):
            codes = CODE_RE.findall(m.group(1))
            if not codes:
                continue
            prev = [h for h in heads if h[0] < m.start()]
            path = [title] + ([prev[-1][1]] if prev else [])
            hits.append((m.start(), codes[0], path, codes[1:]))
    elif split == "dt":
        # GROMACS: keep option-level <dt id="mdp-X">, skip enumerated values (mdp-value-*)
        hits = []
        for m in DT_RE.finditer(raw):
            did = m.group(1)
            if did.startswith("mdp-value-"):
                continue
            hits.append((m.start(), did[4:] if did.startswith("mdp-") else clean(m.group(2)).strip(" #")))
    else:
        hits = []
        for m in HEAD_RE.finditer(raw):
            kw = clean_keyword(m.group(3))
            if kw and kw.lower() not in ("contents", "table of contents", "search", "navigation"):
                hits.append((m.start(), kw))
    if not hits:
        return sections_for_page(raw, dict(page, split="page"), meta, url)
    seen = {}
    for i, hit in enumerate(hits):
        pos, kw = hit[0], hit[1]
        path = hit[2] if len(hit) > 2 and isinstance(hit[2], list) else None
        alts = hit[3] if len(hit) > 3 else []
        end = hits[i + 1][0] if i + 1 < len(hits) else len(raw)
        kw = kw.strip()
        if not kw:
            continue
        seen[kw] = seen.get(kw, 0) + 1
        key = kw if seen[kw] == 1 else "%s#%d" % (kw, seen[kw])
        piece = {"keyword": key, "anchor": None,
                 "section_path": path or ([title, kw] if title else [kw]),
                 "text": to_text(raw[pos:end])}
        if alts:
            piece["alt_keywords"] = [a for a in alts if a != kw]
        out.append(piece)
    return out, title


def main():
    for d in sys.argv[1:]:
        out_dir = Path(d)
        meta = json.loads((out_dir / "meta.json").read_text(encoding="utf-8"))
        index = json.loads((out_dir / "index.json").read_text(encoding="utf-8"))
        manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
        page_cfg = {p["page_id"]: p for p in manifest["pages"]}
        sections = []
        for page in index["pages"]:
            pid = page["page_id"]
            path = out_dir / "pages" / (pid + ".html")
            if not path.is_file():
                continue
            raw = path.read_text(encoding="utf-8", errors="replace")
            cfg = page_cfg.get(pid, {})
            pieces, title = sections_for_page(raw, cfg, meta, page.get("url"))
            for piece in pieces:
                kw = piece["keyword"].strip()
                if not kw:
                    continue
                sections.append({
                    "section_id": "%s-%s:%s" % (meta["software"].lower(), meta["version"], kw),
                    "software": meta["software"], "version": meta["version"],
                    "keyword": kw, "page_id": pid,
                    "section_path": piece["section_path"],
                    "anchor": piece.get("anchor"),
                    "source_url": (page.get("url") or "").split("#")[0] + (
                        "#" + piece["anchor"] if piece.get("anchor") else ""),
                    "text": piece["text"],
                    "sha256_page": sha(raw.encode("utf-8")),
                    "licence": meta.get("licence"),
                    **({"alt_keywords": piece["alt_keywords"]} if piece.get("alt_keywords") else {}),
                })
        # duplicate keys (same keyword on two pages) get a page suffix, then citation-safe ids
        seen = {}
        for s in sections:
            sid = s["section_id"]
            seen[sid] = seen.get(sid, 0) + 1
            if seen[sid] > 1:
                s["section_id"] = "%s:%s" % (sid, s["page_id"])
            s["cite_id"] = cite_id(s["section_id"])
        target = out_dir / "sections.jsonl"
        with target.open("w", encoding="utf-8") as fh:
            for s in sections:
                fh.write(json.dumps(s, ensure_ascii=False) + "\n")
        print("%s %s: %d sections -> %s" % (meta["software"], meta["version"], len(sections), target))


if __name__ == "__main__":
    main()
