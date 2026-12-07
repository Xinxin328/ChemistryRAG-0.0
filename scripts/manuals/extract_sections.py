"""Turn fetched manual HTML into keyword sections (plan W6.1 test).

The two sources need different cuts, so both are handled explicitly:

  * CP2K: one page holds many keywords, each in
    <table class="default" summary="keyword_description"> ... </table>,
    with the keyword name in <a href="#list_X" id="X">, the default in
    <code class="upper"> under "Default value:", and the unit under "Default unit:".
  * VASP wiki: one page per keyword; the body text after "ENCUT = [real]" carries the
    default table and the description. Formulas arrive as literal
    "[math]\\displaystyle{ ... }[/math]" spans, so no math decoding is needed.

Output: sections.jsonl next to each manifest

    section_id    cp2k-2023.1:MGRID/CUTOFF  |  vasp-wiki:ENCUT
    software, version, keyword, section_path, page_id, anchor, source_url
    text          plain text of the keyword block, newlines kept
    default_value, default_unit, value_type   (when the source states them)
    sha256_page   checksum of the HTML the text came from
    licence

Plain text is a derivative, not a replacement: the HTML stays the citable original.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/extract_sections.py \
        文献库/软件手册/cp2k/2023.1 文献库/软件手册/vasp/wiki
"""
import hashlib
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
         "ul", "ol", "dl", "dt", "dd", "table", "pre", "blockquote", "hr"}
SKIP_TAGS = {"script", "style", "nav", "footer", "header", "noscript"}
SKIP_IDS = {"toc", "mw-navigation", "siteSub", "contentSub", "jump-to-nav"}


class TextExtractor(HTMLParser):
    """Minimal HTML -> text: block tags give newlines, table cells get a separator,
    script/style/nav are dropped, <pre> keeps line structure."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0
        self.skip_ids = []
        self.pre = 0
        self.cell = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in SKIP_TAGS or a.get("id") in SKIP_IDS or "vector-toc" in (a.get("class") or ""):
            self.skip += 1
            self.skip_ids.append(tag)
            return
        if self.skip:
            return
        if tag == "pre":
            self.pre += 1
            self.out.append("\n")
        if tag in ("td", "th"):
            self.cell += 1
            self.out.append(" | ")
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if self.skip:
            if self.skip_ids and tag == self.skip_ids[-1]:
                self.skip_ids.pop()
                self.skip -= 1
            return
        if tag == "pre" and self.pre:
            self.pre -= 1
            self.out.append("\n")
        if tag in ("td", "th") and self.cell:
            self.cell -= 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if self.skip:
            return
        self.out.append(data.replace("\r", " ") if not self.pre else data)

    def text(self):
        t = "".join(self.out)
        lines = [" ".join(l.split()) for l in t.splitlines()]
        out = []
        for l in lines:
            if l.strip():
                out.append(l.strip())
        return "\n".join(out)


def to_text(fragment):
    p = TextExtractor()
    p.feed(fragment)
    p.close()
    return p.text()


def page_title(raw):
    m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
    return html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def cite_id(section_id):
    """Ids travel inside [seg:...]; the citation checker only accepts [A-Za-z0-9_:],
    so dots, dashes and slashes are replaced before the section reaches an answer."""
    return re.sub(r"[^A-Za-z0-9_]", "_", section_id)


CP2K_TABLE = re.compile(
    r'<table class="default" summary="keyword_description">(.*?)</table>', re.S)
CP2K_KEY = re.compile(r'<a href="#list_[^"]*" id="([^"]+)">([^<]+)</a>')
CP2K_DEFAULT = re.compile(r"Default value:\s*<code class=\"upper\">\s*([^<]*?)\s*</code>", re.S)
CP2K_UNIT = re.compile(r"Default unit:</a>\s*<code>\s*\[?([^\]<]*?)\]?\s*</code>", re.S)
CP2K_TYPE = re.compile(r"<code>&nbsp;\{(\w+)\}</code>")


def extract_cp2k(out_dir, meta, index):
    meta_by_page = {p["page_id"]: p for p in index["pages"]}
    sections, skipped = [], 0
    for page in index["pages"]:
        pid = page["page_id"]
        info = meta_by_page.get(pid, {})
        path = out_dir / "pages" / (pid + ".html")
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8", errors="replace")
        title = page_title(raw)
        section_path = [x.strip() for x in title.split(" / ") if x.strip()]
        url = info.get("url") or page["url"]
        base_url = url.split("#")[0]
        for block in CP2K_TABLE.findall(raw):
            km = CP2K_KEY.search(block)
            if not km:
                skipped += 1
                continue
            anchor, keyword = km.group(1), html.unescape(km.group(2)).strip()
            dm = CP2K_DEFAULT.search(block)
            um = CP2K_UNIT.search(block)
            tm = CP2K_TYPE.search(block)
            sections.append({
                "section_id": "%s-%s:%s/%s" % (meta["software"].lower(), meta["version"],
                                               section_path[-1] if section_path else pid, keyword),
                "software": meta["software"], "version": meta["version"],
                "keyword": keyword, "page_id": pid,
                "section_path": section_path, "anchor": anchor,
                "source_url": base_url + "#" + anchor,
                "text": to_text(block),
                "default_value": html.unescape(dm.group(1)) if dm else None,
                "default_unit": (um.group(1).strip() if um else None),
                "value_type": tm.group(1).lower() if tm else None,
                "sha256_page": sha(raw.encode("utf-8")),
                "licence": meta.get("licence"),
            })
            sections[-1]["cite_id"] = cite_id(sections[-1]["section_id"])
    return sections, skipped


VASP_CONTENT = re.compile(r'<div id="mw-content-text".*?</div>\s*<div class="printfooter"', re.S)
# the wiki writes "Default: ENCUT | = ..." on some pages (a table cell separator ends up
# between the tag and the value) and "Default: ISMEAR = 1" on others
VASP_DEFAULT = re.compile(r"Default:\s*([A-Z_0-9]+)\s*(?:\|\s*)?=\s*([^\n]+)")
VASP_TYPE = re.compile(r"^\s*[A-Z_0-9]+\s*=\s*(?:-?\d|\||\[(real|integer|logical|string)\])", re.M)


def extract_vasp(out_dir, meta, index):
    meta_by_page = {p["page_id"]: p for p in index["pages"]}
    sections = []
    for page in index["pages"]:
        pid = page["page_id"]
        info = meta_by_page.get(pid, {})
        path = out_dir / "pages" / (pid + ".html")
        if not path.is_file():
            continue
        raw = path.read_text(encoding="utf-8", errors="replace")
        title = page_title(raw).replace(" - VASP Wiki", "").strip()
        m = VASP_CONTENT.search(raw)
        fragment = m.group(0) if m else raw
        text = to_text(fragment)
        dm = VASP_DEFAULT.search(text)
        tm = VASP_TYPE.search(text)
        sections.append({
            "section_id": "%s-%s:%s" % (meta["software"].lower(), meta["version"], title),
            "software": meta["software"], "version": meta["version"],
            "keyword": title, "page_id": pid, "section_path": [title],
            "anchor": None, "source_url": info.get("url") or page["url"],
            "text": text,
            "default_value": dm.group(2).strip() if dm else None,
            "default_unit": None,
            "value_type": (tm.group(1) if tm and tm.group(1) else None),
            "sha256_page": sha(raw.encode("utf-8")),
            "licence": meta.get("licence"),
        })
        sections[-1]["cite_id"] = cite_id(sections[-1]["section_id"])
    return sections, 0


def main():
    for d in sys.argv[1:]:
        out_dir = Path(d)
        meta = json.loads((out_dir / "meta.json").read_text(encoding="utf-8"))
        index = json.loads((out_dir / "index.json").read_text(encoding="utf-8"))
        fn = extract_cp2k if meta["software"].lower() == "cp2k" else extract_vasp
        sections, skipped = fn(out_dir, meta, index)
        target = out_dir / "sections.jsonl"
        with target.open("w", encoding="utf-8") as fh:
            for s in sections:
                fh.write(json.dumps(s, ensure_ascii=False) + "\n")
        with_default = sum(1 for s in sections if s["default_value"])
        print("%s %s: %d sections (%d with default, %d tables without keyword) -> %s"
              % (meta["software"], meta["version"], len(sections), with_default, skipped, target))


if __name__ == "__main__":
    main()
