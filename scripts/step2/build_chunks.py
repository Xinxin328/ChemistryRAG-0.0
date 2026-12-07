"""Build the Step 2 chunk store from the Step 1 approved segments. Run with python -I.

Usage (from the corpus root, inside .venv-step2):
  .venv-step2/Scripts/python.exe -I -X utf8 scripts/step2/build_chunks.py \
      scripts/step2/step2_config.json step2/kb_v1

Only step1/review_v1/approved_segments.jsonl enters the store. Held and excluded segments are
never copied into chunk text; a chunk that spans a held segment records the gap instead.
Source text is taken verbatim from pilot_v3 clean.txt via the clean offsets (no rewriting).

Writes into the output directory (which must not exist yet):
  paragraphs.jsonl   parent units: approved segments merged into paragraphs / whole tables
  chunks.jsonl       retrieval chunks with text, index_text, locations, labels and caveats
  chunk_build.json   inputs with sha256, config, counts and token statistics
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

from tokenizers import Tokenizer

TOOL = "scripts/step2/build_chunks.py"
CAPTION_LABEL = re.compile(r"^\s*(?:fig\.?|figure|supplementary\s+fig(?:ure)?\.?|table|supplementary\s+table)\s*\d*",
                           re.I)
TABLE_LABEL = re.compile(r"^\s*(?:supplementary\s+)?table\b", re.I)
SHORT_HEADING_CHARS = 160   # a heading this short is prefixed to the paragraph that follows it


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_jsonl(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


class Inputs:
    """Step 1 records joined per segment, in clean-text order per document."""

    def __init__(self, root, cfg):
        c = cfg["corpus"]
        self.paths = {k: root / v for k, v in c.items() if isinstance(v, str)}
        self.approved = {r["segment_id"]: r for r in read_jsonl(self.paths["approved_segments"])}
        self.decisions = {r["segment_id"]: r for r in read_jsonl(self.paths["segment_decisions"])}
        self.pages = {(r["doc_id"], r["pdf_page"]): r for r in read_jsonl(self.paths["page_review_log"])}
        self.labels = {r["doc_id"]: r for r in read_jsonl(self.paths["document_labels"])}
        self.manifest = {r["doc_id"]: r for r in read_jsonl(self.paths["manifest"])}
        self.evidence = read_jsonl(self.paths["software_evidence"])
        self.segments, self.clean, self.line_docs = {}, {}, {}
        docs_dir = self.paths["documents_dir"]
        for doc_id in sorted(self.manifest):
            folder = docs_dir / doc_id
            self.clean[doc_id] = (folder / "clean.txt").read_text(encoding="utf-8")
            rows = read_jsonl(folder / "segments.jsonl")
            rows.sort(key=lambda s: s["clean_char_start"])
            self.segments[doc_id] = rows
        self.check()

    def check(self):
        """Refuse to build if Step 1 and pilot_v3 disagree on any approved segment."""
        seen = set()
        for doc_id, rows in self.segments.items():
            clean = self.clean[doc_id]
            for s in rows:
                sid = s["segment_id"]
                if clean[s["clean_char_start"]:s["clean_char_end"]] != s["text"]:
                    raise SystemExit("clean offset mismatch %s" % sid)
                if sid in self.approved:
                    a, d = self.approved[sid], self.decisions[sid]
                    if d["decision"] != "approved_for_index" or not d["approved_for_index"]:
                        raise SystemExit("approved list disagrees with decisions: %s" % sid)
                    if (a["clean_char_start"], a["clean_char_end"]) != (s["clean_char_start"], s["clean_char_end"]):
                        raise SystemExit("approved offsets differ from pilot_v3: %s" % sid)
                    if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", s["text"]):
                        raise SystemExit("control character in approved segment %s" % sid)
                    seen.add(sid)
        missing = set(self.approved) - seen
        if missing:
            raise SystemExit("approved segments not found in pilot_v3: %s" % sorted(missing)[:5])


def kind(inputs, sid):
    return inputs.decisions[sid]["content_kind"]


def is_line_doc(rows, inputs):
    """arXiv-style PDFs store one printed line per segment; journal PDFs store blocks."""
    approved = [s for s in rows if s["segment_id"] in inputs.approved]
    single = sum("\n" not in s["text"] for s in approved)
    return bool(approved) and single / len(approved) > 0.8


def page_margins(rows, inputs):
    """Most common left / right x of approved body lines per page (line-level docs)."""
    left, right = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    for s in rows:
        if s["segment_id"] in inputs.approved and kind(inputs, s["segment_id"]) == "body_text":
            left[s["pdf_page"]][round(s["bbox"][0])] += 1
            right[s["pdf_page"]][round(s["bbox"][2])] += 1
    return ({p: c.most_common(1)[0][0] for p, c in left.items()},
            {p: c.most_common(1)[0][0] for p, c in right.items()})


def table_groups(inputs):
    """Approved whole tables from the page review log: segment ids, table_ref, page."""
    groups = []
    for (doc_id, page), log in sorted(inputs.pages.items()):
        for t in log["tables"]:
            ids = t["segments"]
            states = {inputs.decisions[i]["decision"] for i in ids}
            if states == {"approved_for_index"}:
                groups.append(dict(doc_id=doc_id, pdf_page=page, table_ref=t["table_ref"], segment_ids=ids))
            elif "approved_for_index" in states:
                raise SystemExit("table approved only in part: %s %s" % (doc_id, t["table_ref"]))
    return groups


def caption_ref(text):
    m = CAPTION_LABEL.match(text)
    if not m:
        return None
    return re.sub(r"\s+", " ", m.group(0)).strip().rstrip(".").lower()


def normalise_table_ref(ref):
    return re.sub(r"\s+", " ", ref).strip().lower()


class Paragraph:
    def __init__(self, doc_id, kind_, section_path):
        self.doc_id, self.kind, self.section_path = doc_id, kind_, section_path
        self.segment_ids, self.parts, self.table_ref = [], [], None
        self.front_page = False      # title / author / affiliation block on the first article page
        self.gaps = []               # held segments skipped: {after_segment_id, held_segment_ids}

    def add(self, seg):
        self.segment_ids.append(seg["segment_id"])
        self.parts.append(seg)

    def add_gap(self, held_id):
        after = self.segment_ids[-1]
        if self.gaps and self.gaps[-1]["after_segment_id"] == after:
            self.gaps[-1]["held_segment_ids"].append(held_id)
        else:
            self.gaps.append(dict(after_segment_id=after, held_segment_ids=[held_id]))

    @property
    def held_ids(self):
        return [h for g in self.gaps for h in g["held_segment_ids"]]


def build_paragraphs(inputs, cfg):
    """Group approved segments into parent units, in clean-text order.

    Journal PDFs: one approved body block is one paragraph. Line-level PDFs (arXiv): lines are
    merged until an indented first line, a short previous line, or a change of section/kind; held
    lines and formulas inside such a paragraph are skipped and recorded as gaps.
    Consecutive headings form one unit; a short heading is prefixed to the body paragraph that
    follows it. A caption block without a 'Fig./Table' label continues the last caption on the
    same page (captions split across columns). Approved tables become one unit each, together
    with their caption, heading and footnote blocks.
    """
    skip_kinds = set(cfg["chunking"]["line_merge"]["skip_excluded_kinds"])
    indent = cfg["chunking"]["line_merge"]["indent_pt"]
    tables = table_groups(inputs)
    table_of = {sid: g for g in tables for sid in g["segment_ids"]}
    out = []
    for doc_id, rows in inputs.segments.items():
        line_doc = inputs.line_docs[doc_id] = is_line_doc(rows, inputs)
        left, right = page_margins(rows, inputs) if line_doc else ({}, {})
        caption_owner = attach_captions(rows, inputs, tables)
        first_article_page = min(s["pdf_page"] for s in rows
                                 if s["component"] == "article" and s["segment_id"] in inputs.approved)
        current, last_caption = None, None
        table_units = {}

        def close():
            nonlocal current
            if current is not None and current not in out:
                out.append(current)
            current = None

        for s in rows:
            sid = s["segment_id"]
            dec = inputs.decisions[sid]
            if sid not in inputs.approved:
                if dec["decision"] == "hold":
                    if current is not None:
                        current.add_gap(sid)
                        if not (line_doc and current.kind == "body_text"):
                            close()
                elif dec["content_kind"] not in skip_kinds:
                    close()
                continue
            k = dec["content_kind"]
            path = list(s["section_path"])
            if sid in table_of or sid in caption_owner:
                g = table_of.get(sid) or caption_owner[sid]
                key = (g["doc_id"], g["table_ref"])
                close()
                unit = table_units.get(key)
                if unit is None:
                    unit = Paragraph(doc_id, "table", path)
                    unit.table_ref = g["table_ref"]
                    table_units[key] = unit
                    out.append(unit)
                unit.add(s)
                continue
            if k == "heading":
                if current is None or current.kind != "heading" or current.gaps:
                    close()
                    current = Paragraph(doc_id, "heading", path)
                    current.front_page = not path or s["pdf_page"] == first_article_page
                current.add(s)
                continue
            if current is not None and current.kind == "heading":
                short = sum(len(p["text"]) for p in current.parts) <= SHORT_HEADING_CHARS
                if k in ("body_text", "caption") and short and not current.gaps:
                    current.kind, current.section_path = k, path
                    current.add(s)
                    continue
                close()
            if k == "caption" and caption_ref(s["text"]) is None and last_caption is not None \
                    and last_caption.parts[-1]["pdf_page"] == s["pdf_page"] \
                    and (current is None or current.kind != "caption"):
                close()
                last_caption.add(s)
                continue
            gap_pending = bool(current and current.gaps
                               and current.gaps[-1]["after_segment_id"] == current.segment_ids[-1])
            starts_new = (current is None or current.kind != k or current.section_path != path
                          or (gap_pending and not (line_doc and k == "body_text")))
            if not starts_new and k == "caption" and caption_ref(s["text"]):
                starts_new = True
            if not starts_new and k == "body_text":
                if not line_doc:
                    starts_new = True
                else:
                    prev = current.parts[-1]
                    indented = s["bbox"][0] - left.get(s["pdf_page"], s["bbox"][0]) >= indent
                    prev_short = right.get(prev["pdf_page"], prev["bbox"][2]) - prev["bbox"][2] > 2 * indent
                    # a short line ends a paragraph only if it ends a sentence; wrapped list items
                    # ('of GP;') and text running into a held formula ('where') stay attached
                    ends_sentence = prev["text"].rstrip().endswith((".", "?", "!")) and not gap_pending
                    # numbered lists ('1. Run MD ...;' ... '6. Repeat ...') stay one unit: an indented
                    # item following a line that ends in ';' or ':' continues the list
                    list_item = bool(re.match(r"\s*(?:\d+[.)]|[-•])\s", s["text"])) \
                        and prev["text"].rstrip().endswith((";", ":"))
                    # a wrapped list line is indented deeper than the item start ('of GP;' at 102 vs 87)
                    hanging = s["bbox"][0] > prev["bbox"][0] + indent / 2 and prev["bbox"][0] > left.get(
                        s["pdf_page"], prev["bbox"][0]) + indent / 2
                    if (indented and not list_item and not hanging) or (prev_short and ends_sentence):
                        starts_new = True
            if starts_new:
                close()
                current = Paragraph(doc_id, k, path)
            current.add(s)
            if k == "caption":
                last_caption = current
        close()
    for i, p in enumerate(out):
        p.index = i
    return out


def attach_captions(rows, inputs, tables):
    """Map caption / footnote segment ids to the approved table they describe.

    A caption belongs to a table when it starts with the same table label (e.g. 'Table 3',
    'TABLE 1:' for Supplementary Table 1 in the line-level SI). A footnote block (caption kind
    without a label) belongs to the table when it directly follows the table's last segment on
    the same page in clean order, skipping only figure text.
    """
    owner = {}
    by_doc = [g for g in tables if g["doc_id"] == rows[0]["doc_id"]] if rows else []
    order = {s["segment_id"]: i for i, s in enumerate(rows)}
    for g in by_doc:
        ref = normalise_table_ref(g["table_ref"])
        short = re.sub(r"^supplementary\s+", "", ref)
        page_rows = [s for s in rows if s["pdf_page"] == g["pdf_page"]]
        for s in page_rows:
            sid = s["segment_id"]
            if sid not in inputs.approved or kind(inputs, sid) not in ("caption", "heading"):
                continue
            label = caption_ref(s["text"])
            if label is None:
                continue
            label = re.sub(r"[:.]$", "", label)
            if label in (ref, short):
                owner[sid] = g
        last = max(order[i] for i in g["segment_ids"])
        j = last + 1
        while j < len(rows):
            s = rows[j]
            sid = s["segment_id"]
            if s["pdf_page"] != g["pdf_page"]:
                break
            k = kind(inputs, sid)
            if k == "figure_text":
                j += 1
                continue
            if sid in inputs.approved and k == "caption" and caption_ref(s["text"]) is None:
                owner[sid] = g
                j += 1
                continue
            break
        caps = [sid for sid, gg in owner.items() if gg is g and caption_ref(rows[order[sid]]["text"])]
        if not caps:
            raise SystemExit("no caption found for approved %s %s" % (g["doc_id"], g["table_ref"]))
        # line-level captions continue on following caption lines without a label
        for sid in caps:
            j = order[sid] + 1
            while j < len(rows):
                s = rows[j]
                nsid = s["segment_id"]
                if nsid in inputs.approved and kind(inputs, nsid) == "caption" and caption_ref(s["text"]) is None \
                        and nsid not in owner and s["pdf_page"] == g["pdf_page"]:
                    owner[nsid] = g
                    j += 1
                    continue
                break
    return owner


class Chunker:
    def __init__(self, inputs, cfg):
        c = cfg["chunking"]
        self.inputs = inputs
        self.tok = Tokenizer.from_file(str(Path(cfg["_root"]) / c["tokenizer"]))
        self.target, self.overlap, self.max_tokens = c["target_tokens"], c["overlap_tokens"], c["max_index_tokens"]
        abbrev = "|".join(re.escape(a) for a in sorted(c["abbreviations"], key=len, reverse=True))
        self.abbrev = re.compile(r"(?:\b(?:%s)|\b[A-Z])\.$" % abbrev)
        self.version = c["chunk_version"]

    def ntok(self, text):
        return len(self.tok.encode(text, add_special_tokens=False).ids)

    def sentences(self, text):
        """Split text into sentences at '. ', '? ', '! ' followed by an upper-case letter / digit / bracket,
        but not after abbreviations or initials. Returns (start, end) character offsets."""
        out, start = [], 0
        for m in re.finditer(r"[.?!](?=\s+[A-Z0-9(\[])", text):
            head = text[start:m.end()]
            if self.abbrev.search(head):
                continue
            out.append((start, m.end()))
            start = m.end()
            while start < len(text) and text[start].isspace():
                start += 1
        if start < len(text):
            out.append((start, len(text)))
        return out


def para_text(inputs, para, line_doc):
    """Return (text, pieces) where pieces map text offsets back to clean offsets per segment.

    Segments are joined with '\n' inside a line-merged paragraph of a line-level document (the
    printed line break) and with '\n\n' between separate blocks (as in clean.txt). Table units keep
    '\n\n' between cell blocks. Nothing else is altered.
    """
    pieces, buf, pos = [], [], 0
    single_lines = line_doc and para.kind in ("body_text", "caption", "heading")
    for i, s in enumerate(para.parts):
        if i:
            sep = "\n" if single_lines else "\n\n"
            buf.append(sep)
            pos += len(sep)
        pieces.append(dict(segment_id=s["segment_id"], text_start=pos, text_end=pos + len(s["text"]),
                           clean_char_start=s["clean_char_start"], clean_char_end=s["clean_char_end"],
                           pdf_page=s["pdf_page"], bbox=s["bbox"]))
        buf.append(s["text"])
        pos += len(s["text"])
    return "".join(buf), pieces


def table_text(inputs, para, line_doc):
    """Headings and captions first (each caption followed by its unlabelled continuation lines),
    then header/body cells, then footnotes, each block in clean order."""
    caps, cells, notes = [], [], []
    for s in para.parts:
        k = kind(inputs, s["segment_id"])
        if k == "table_content":
            cells.append(s)
        elif k == "heading" or caption_ref(s["text"]):
            caps.append(s)
        elif caps and caps[-1]["pdf_page"] == s["pdf_page"] and kind(inputs, caps[-1]["segment_id"]) == "caption" \
                and line_doc:
            caps.append(s)          # wrapped caption line of the arXiv SI, e.g. 'of eV · Å−1.'
        elif cells:
            notes.append(s)
        else:
            caps.append(s)
    para.parts = caps + cells + notes
    return para_text(inputs, para, line_doc)


def location(pieces, start, end):
    """Segments, pages and bboxes covered by text[start:end]."""
    segs = [p for p in pieces if p["text_end"] > start and p["text_start"] < end]
    return segs


def split_long(chunker, text, start, end):
    """Split text[start:end] into token-bounded windows on sentence boundaries with overlap."""
    sub = text[start:end]
    sents = [(a + start, b + start) for a, b in chunker.sentences(sub)]
    sizes = [chunker.ntok(text[a:b]) for a, b in sents]
    # sentences longer than the hard limit are split on whitespace (never mid-token)
    fine = []
    for (a, b), n in zip(sents, sizes):
        if n <= chunker.target:
            fine.append((a, b, n))
            continue
        words = [(m.start() + a, m.end() + a) for m in re.finditer(r"\S+", text[a:b])]
        w0 = 0
        while w0 < len(words):
            w1 = w0
            while w1 + 1 < len(words) and chunker.ntok(text[words[w0][0]:words[w1 + 1][1]]) <= chunker.target:
                w1 += 1
            fine.append((words[w0][0], words[w1][1], chunker.ntok(text[words[w0][0]:words[w1][1]])))
            w0 = w1 + 1
    windows, i = [], 0
    while i < len(fine):
        j, total = i, fine[i][2]
        while j + 1 < len(fine) and total + fine[j + 1][2] <= chunker.target:
            j += 1
            total += fine[j][2]
        windows.append((fine[i][0], fine[j][1]))
        if j + 1 >= len(fine):
            break
        # overlap: carry trailing whole sentences totalling <= overlap_tokens into the next window
        k, carried = j, 0
        while k > i and carried + fine[k][2] <= chunker.overlap:
            carried += fine[k][2]
            k -= 1
        i = k + 1 if k < j else j + 1
    return windows


def build_chunks(inputs, cfg, paragraphs):
    chunker = Chunker(inputs, cfg)
    labels = DocLabels(inputs, cfg)
    chunks, parents = [], []
    for para in paragraphs:
        line_doc = inputs.line_docs[para.doc_id]
        if para.kind == "table":
            text, pieces = table_text(inputs, para, line_doc)
        else:
            text, pieces = para_text(inputs, para, line_doc)
        parent_id = "%s:par%04d" % (para.doc_id, para.index)
        n = chunker.ntok(text)
        if para.kind in ("table", "heading") or n <= chunker.target:
            windows = [(0, len(text))]
        else:
            windows = split_long(chunker, text, 0, len(text))
        if para.kind == "table" and n > chunker.max_tokens:
            raise SystemExit("table larger than max_index_tokens, needs row-group split: %s" % parent_id)
        parent = dict(parent_id=parent_id, doc_id=para.doc_id, unit_kind=para.kind, table_ref=para.table_ref,
                      section_path=para.section_path, segment_ids=para.segment_ids,
                      pdf_pages=sorted({p["pdf_page"] for p in pieces}), text=text, tokens=n,
                      held_gaps=para.gaps, chunk_ids=[], not_indexed_reason=None)
        parents.append(parent)
        if para.kind == "heading" and not para.front_page:
            # a section heading with no approved text after it (e.g. before a held table or a figure
            # whose caption is elsewhere): kept as a parent for context, not a retrieval target
            parent["not_indexed_reason"] = "heading_without_following_approved_text"
            continue
        for w, (a, b) in enumerate(windows):
            segs = location(pieces, a, b)
            chunk_id = "%s:c%04d" % (para.doc_id, len([c for c in chunks if c["doc_id"] == para.doc_id]))
            parent["chunk_ids"].append(chunk_id)
            chunks.append(make_chunk(inputs, labels, chunker, para, parent_id, chunk_id, text, a, b, segs, w,
                                     len(windows)))
    return parents, chunks


class DocLabels:
    """Document-level facts carried onto chunks; only values Step 1 recorded with evidence."""

    def __init__(self, inputs, cfg):
        self.inputs = inputs
        self.version_evidence = collections.defaultdict(list)
        self.licence = collections.defaultdict(list)
        for r in inputs.evidence:
            if r.get("evidence_kind") == "software_version":
                self.version_evidence[r["doc_id"]].append(r)
            if r.get("evidence_kind") == "license_statement":
                self.licence[r["doc_id"]].append(r)
        self.names = cfg["labels"]["software_names"]
        # aliases match across line breaks; a trailing run of digits is allowed because citation
        # superscripts are merged into the text ('i-PI133', 'Quantum ESPRESSO97', caveat
        # superscript_citation_merged). 'Gaussian' alone is not an alias: in these papers it is
        # mostly 'Gaussian process' / 'Gaussian smearing'.
        def alias(a):
            return r"\s+".join(re.escape(w) for w in a.split())
        self.patterns = {name: re.compile(r"(?<![\w+-])(?:%s)(?:\d{1,3}(?:[,–-]\d{1,3})*)?(?![\w+-])"
                                          % "|".join(alias(a) for a in aliases))
                         for name, aliases in self.names.items()}

    def doc(self, doc_id):
        m, lab = self.inputs.manifest[doc_id], self.inputs.labels[doc_id]
        lic = self.licence.get(doc_id, [])
        cc = [r for r in lic if "creative commons" in r["text"].lower()]
        return dict(title=m["title"], doi=m["doi"], year=m["year"], journal=m["journal"],
                    source_url=m["source_url"], document_type=lab["document_type"],
                    licence_from_page=("CC BY 4.0 printed on page" if cc else "none_printed"),
                    licence_evidence_pages=sorted({r["pdf_page"] for r in cc}),
                    step1_license_status=lab["license_status"])

    def software(self, doc_id, text, segment_ids):
        """Software named in the chunk text, with version only where Step 1 recorded the version
        on an approved segment that is part of this chunk; otherwise 'unknown_not_stated'."""
        found = []
        for name, pat in self.patterns.items():
            if not pat.search(text):
                continue
            versions = sorted({r["version"] for r in self.version_evidence.get(doc_id, [])
                               if r["software"].split(" (")[0] == name and r["segment_id"] in segment_ids
                               and r["segment_decision"] == "approved_for_index"})
            doc_versions = sorted({r["version"] for r in self.version_evidence.get(doc_id, [])
                                   if r["software"].split(" (")[0] == name
                                   and r["segment_decision"] == "approved_for_index"})
            found.append(dict(name=name,
                              version=versions[0] if len(versions) == 1 else (versions or "unknown_not_stated"),
                              version_source=("printed_in_this_chunk" if versions else
                                              "printed_elsewhere_in_doc" if doc_versions else "not_stated"),
                              doc_versions_printed=doc_versions,
                              label_status="rule_mention_unreviewed"))
        return found


def content_type(para, inputs, text):
    """Coarse content type by rule. Values: heading, caption, table, data_code_availability,
    computational_setup, body. Rule-based, unreviewed."""
    if para.kind == "heading":
        return "heading"
    if para.kind == "table":
        return "table"
    if para.kind == "caption":
        return "caption"
    path = " ".join(para.section_path).lower()
    if "availability" in path or re.match(r"\s*(data|code) availability", text, re.I):
        return "data_code_availability"
    if re.search(r"computational details|calculation conditions|molecular simulations|"
                 r"cut-?off|k-?point|basis set|functional|pseudopotential|time step|ensemble|"
                 r"supercell|hyperparameter", text, re.I):
        return "computational_setup"
    return "body"


def make_chunk(inputs, labels, chunker, para, parent_id, chunk_id, text, a, b, segs, w, nwin):
    body = text[a:b]
    seg_ids = [p["segment_id"] for p in segs]
    caveats = sorted({c for sid in seg_ids for c in inputs.approved[sid]["caveats"]})
    pages = sorted({p["pdf_page"] for p in segs})
    printed = []
    for p in pages:
        log = inputs.pages[(para.doc_id, p)]
        printed.append(dict(pdf_page=p, printed_page=str(log["printed_page"]) if log["printed_page"] is not None else None))
    component = sorted({inputs.approved[sid]["component"] for sid in seg_ids})
    doc = labels.doc(para.doc_id)
    heading = " > ".join(para.section_path)
    prefix = "%s\n%s" % (doc["title"], heading) if heading else doc["title"]
    if para.table_ref:
        prefix += "\n" + para.table_ref
    index_text = prefix + "\n\n" + body
    n_body, n_index = chunker.ntok(body), chunker.ntok(index_text)
    if n_index > chunker.max_tokens:
        raise SystemExit("index text exceeds max_index_tokens (%d): %s" % (n_index, chunk_id))
    return dict(
        chunk_id=chunk_id, doc_id=para.doc_id, parent_id=parent_id,
        window=dict(index=w, of=nwin),
        text=body, index_text=index_text, index_prefix=prefix,
        unit_kind=para.kind, content_type=content_type(para, inputs, body),
        content_type_source="rule:%s" % TOOL, content_type_status="rule_unreviewed",
        table_ref=para.table_ref, section_path=para.section_path,
        section_path_status="heuristic_not_verified (Step 1 section detection)",
        component=component,
        locations=[dict(segment_id=p["segment_id"], pdf_page=p["pdf_page"], bbox=p["bbox"],
                        clean_char_start=p["clean_char_start"] + max(0, a - p["text_start"]),
                        clean_char_end=p["clean_char_end"] - max(0, p["text_end"] - b),
                        whole_segment=(a <= p["text_start"] and p["text_end"] <= b))
                   for p in segs],
        pdf_pages=pages, printed_pages=printed,
        held_gaps=[g for g in para.gaps if g["after_segment_id"] in seg_ids],
        held_segments_in_parent=para.held_ids,
        caveats=caveats,
        software=labels.software(para.doc_id, body, set(seg_ids)),
        doc=doc,
        tokens=dict(text=n_body, index_text=n_index, tokenizer="Qwen3-Embedding-0.6B tokenizer.json"),
        review=dict(segment_review="approved_for_index",
                    reviewer=inputs.approved[seg_ids[0]].get("reviewer"),
                    reviewer_role=inputs.approved[seg_ids[0]].get("reviewer_role"),
                    review_date=inputs.approved[seg_ids[0]].get("review_date"),
                    chunk_review="not_reviewed"),
        chunk_version=chunker.version,
    )


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    config_path, out = Path(sys.argv[1]), Path(sys.argv[2])
    root = Path.cwd()
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    cfg["_root"] = str(root)
    if out.exists():
        raise SystemExit("output directory exists: %s" % out)
    inputs = Inputs(root, cfg)
    paragraphs = build_paragraphs(inputs, cfg)
    parents, chunks = build_chunks(inputs, cfg, paragraphs)
    covered = collections.Counter(loc["segment_id"] for c in chunks for loc in c["locations"])
    unindexed = {sid for p in parents if p["not_indexed_reason"] for sid in p["segment_ids"]}
    lost = set(inputs.approved) - set(covered) - unindexed
    if lost:
        raise SystemExit("approved segments not in any chunk: %s" % sorted(lost)[:5])
    extra = set(covered) - set(inputs.approved)
    if extra:
        raise SystemExit("non-approved segment in a chunk: %s" % sorted(extra)[:5])
    out.mkdir(parents=True)
    write_jsonl(out / "paragraphs.jsonl", parents)
    write_jsonl(out / "chunks.jsonl", chunks)
    tokens = sorted(c["tokens"]["index_text"] for c in chunks)
    summary = dict(
        tool=TOOL, chunk_version=cfg["chunking"]["chunk_version"], config=str(config_path),
        config_sha256=sha256(config_path), script_sha256=sha256(root / TOOL),
        inputs={k: dict(path=str(p.relative_to(root)).replace("\\", "/"), sha256=sha256(p))
                for k, p in inputs.paths.items() if p.is_file()},
        pilot_v3_documents={d: dict(clean_sha256=hashlib.sha256(t.encode("utf-8")).hexdigest())
                            for d, t in inputs.clean.items()},
        counts=dict(approved_segments=len(inputs.approved), parents=len(parents), chunks=len(chunks),
                    by_unit_kind=dict(collections.Counter(c["unit_kind"] for c in chunks)),
                    by_content_type=dict(collections.Counter(c["content_type"] for c in chunks)),
                    by_doc=dict(collections.Counter(c["doc_id"] for c in chunks)),
                    split_parents=sum(len(p["chunk_ids"]) > 1 for p in parents),
                    segments_in_more_than_one_chunk=sum(v > 1 for v in covered.values())),
        index_tokens=dict(min=tokens[0], median=tokens[len(tokens) // 2], max=tokens[-1],
                          over_target=sum(t > cfg["chunking"]["target_tokens"] for t in tokens)),
    )
    (out / "chunk_build.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
                                          encoding="utf-8")
    print(json.dumps(summary["counts"], ensure_ascii=False, indent=1))
    print(json.dumps(summary["index_tokens"]))


if __name__ == "__main__":
    main()
