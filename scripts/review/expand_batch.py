"""Batch page review for the corpus expansion (Step 1 round 4).

Same record format and decision rules as `round3_batch.py`, but the batch table is
derived from `step1/corpus_v1` instead of a hardcoded pilot list, and there is no
round-2 baseline to compare against (every document here is newly reviewed).

Usage (run from the corpus root, Python 3.9, .venv-step2 interpreter):
  python -I -X utf8 scripts/review/expand_batch.py batches
  python -I -X utf8 scripts/review/expand_batch.py dump     <BATCH> <page>
  python -I -X utf8 scripts/review/expand_batch.py crop     <BATCH> <page> <x0> <y0> <x1> <y1> [dpi]
  python -I -X utf8 scripts/review/expand_batch.py template <BATCH> <page>
  python -I -X utf8 scripts/review/expand_batch.py check    <BATCH>

dump  prints every segment on one page in full, with corpus_v1 role/flags/bbox and
      table candidates, plus the page image path.
crop  renders a PDF-point rectangle of the source PDF at higher dpi (default 300)
      into step1/review_work/expand/crops/ for close reading of signs and cells.
template writes <batch>/pNNN.json with every segment id prefilled (decision null);
      it refuses to overwrite an existing file.
check validates the per-page result files <batch>/pNNN.json against the rulebook
      (see step1/review_work/expand/BRIEF.md for the record format).

Reads step1/corpus_v1 and step1/pilot_v3 (for the pilot doc list) only; writes only
under step1/review_work/expand/.
"""
import json
import sys
from pathlib import Path

CORPUS = Path("step1/corpus_v1")
PILOT_MANIFEST = Path("step1/pilot_v3/manifest.jsonl")
WORK = Path("step1/review_work/expand")
MAX_PAGES_PER_BATCH = 14

DECISIONS = {"approved", "hold", "excluded"}
KINDS_BY_DECISION = {
    "approved": {"body_text", "heading", "caption", "table_content"},
    "hold": {"body_text", "heading", "caption", "table_content", "formula"},
    "excluded": {"figure_text", "front_matter", "back_matter", "references", "page_artifact", "cover"},
}
KINDS = set().union(*KINDS_BY_DECISION.values())
DEFECTS = {
    "minus_sign_lost", "sign_or_symbol_lost", "digits_or_units_wrong", "exponent_lost",
    "text_missing", "text_extra_or_interleaved", "math_glyph_unresolved",
    "formula_not_transcribed", "table_structure_broken", "table_incomplete",
}
CAVEATS = {
    "line_end_hyphen_retained", "superscript_citation_merged", "sub_superscript_flattened",
    "angstrom_glyph_split", "inline_math_garbled", "ligature_or_spacing",
    "reading_order_page_level", "author_text_quirk", "embedded_supplement",
}
CAVEAT_PREFIXES = ("glyph_map:",)
PAGE_KEYS = {"doc_id", "pdf_page", "image", "printed_page", "layout", "visual_anchor",
             "reading_order_ok", "page_findings", "tables", "formulas", "crops_used",
             "proposed_corrections", "software_versions", "license_statements",
             "resource_pointers", "review_mode"}
REVIEW_MODE = "text_layer_only"
# 2026-11-17: 本环境 Read 对 >16 KB 的图片只返回 base64，页图与 crop 不可见。
# 因此记录一律按文本层审核，任何声称"看过图"的表述都按假核对拒收。
VISUAL_CLAIM_MARKERS = ("与图一致", "与页图一致", "裁图核对", "图上可见", "图上为",
                        "看图", "对照页图", "页面图上", "与页面图", "300 dpi")


def read_jsonl(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def split_pages(pages):
    """Split a page list into near-equal chunks of at most MAX_PAGES_PER_BATCH."""
    n = (pages + MAX_PAGES_PER_BATCH - 1) // MAX_PAGES_PER_BATCH
    if n <= 1:
        return [list(range(1, pages + 1))]
    size = (pages + n - 1) // n
    out, start = [], 1
    while start <= pages:
        out.append(list(range(start, min(start + size - 1, pages) + 1)))
        start += size
    return out


def build_batches():
    pilot = {json.loads(l)["doc_id"] for l in PILOT_MANIFEST.open(encoding="utf-8") if l.strip()}
    docs = []
    for d in sorted((CORPUS / "documents").iterdir()):
        if not d.is_dir() or d.name in pilot:
            continue
        segs = read_jsonl(d / "segments.jsonl")
        if not segs:
            continue
        docs.append((d.name, max(s["pdf_page"] for s in segs)))
    batches, i = {}, 0
    for doc_id, pages in docs:
        for rng in split_pages(pages):
            i += 1
            batches["E%02d" % i] = (doc_id, rng)
    return batches


BATCHES = build_batches()


def batch_segments(batch):
    doc, pages = BATCHES[batch]
    segs = read_jsonl(CORPUS / "documents" / doc / "segments.jsonl")
    return doc, list(pages), [s for s in segs if s["pdf_page"] in pages]


def image_path(doc, page):
    return CORPUS / "review_images" / ("%s-p%03d.png" % (doc, page))


def dump(batch, page):
    doc, pages, segs = batch_segments(batch)
    if page not in pages:
        sys.exit("page %d is not in batch %s (%s)" % (page, batch, pages))
    tables_path = CORPUS / "documents" / doc / "tables.jsonl"
    tables = []
    if tables_path.is_file() and tables_path.stat().st_size:
        tables = [t for t in read_jsonl(tables_path) if t.get("pdf_page") == page]
    rows = [s for s in segs if s["pdf_page"] == page]
    print("########## %s %s p%03d  segments=%d  (first batch page: %d, last: %d)"
          % (batch, doc, page, len(rows), pages[0], pages[-1]))
    print("image: %s" % image_path(doc, page))
    print("raw:   %s" % (CORPUS / "raw" / doc / ("page-%03d.txt" % page)))
    print("prior review: none (document is new in this round)")
    for t in tables:
        print("table candidate: %s" % json.dumps(t, ensure_ascii=False)[:300])
    for s in rows:
        bbox = ",".join("%.1f" % v for v in s["bbox"])
        print("\n[%s] ro=%s bbox=(%s) role=%s comp=%s flags=%s tables=%s" % (
            s["segment_id"], s.get("reading_order"), bbox, s.get("content_role"),
            s.get("component"), ",".join(s.get("quality_flags") or []) or "-",
            ",".join(s.get("table_ids") or []) or "-"))
        text = (s.get("text") or "").replace("\n", " / ")
        print("  text: " + "".join("<0x%02X>" % ord(c) if ord(c) < 32 else c for c in text))


def crop(batch, page, x0, y0, x1, y1, dpi):
    import fitz
    doc, pages, _ = batch_segments(batch)
    manifest = {d["doc_id"]: d for d in read_jsonl(CORPUS / "manifest.jsonl")}
    pdf = fitz.open(Path(manifest[doc]["source_path"]))
    out_dir = WORK / "crops"
    out_dir.mkdir(parents=True, exist_ok=True)
    n = len(list(out_dir.glob("%s-p%03d-%s-*.png" % (doc, page, batch)))) + 1
    out = out_dir / ("%s-p%03d-%s-%02d.png" % (doc, page, batch, n))
    pdf[page - 1].get_pixmap(dpi=dpi, clip=fitz.Rect(x0, y0, x1, y1)).save(out)
    print(out)


def template(batch, page):
    doc, pages, segs = batch_segments(batch)
    if page not in pages:
        sys.exit("page %d is not in batch %s (%s)" % (page, batch, pages))
    path = WORK / batch / ("p%03d.json" % page)
    if path.exists():
        sys.exit("%s exists; edit it instead" % path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rec = {
        "page": {
            "doc_id": doc, "pdf_page": page, "image": str(image_path(doc, page)).replace("\\", "/"),
            "review_mode": REVIEW_MODE,
            "printed_page": None, "layout": None, "visual_anchor": "", "reading_order_ok": None,
            "page_findings": [], "tables": [], "formulas": [], "crops_used": [],
            "proposed_corrections": [], "software_versions": [], "license_statements": [],
            "resource_pointers": [],
        },
        "segments": [
            {"segment_id": s["segment_id"], "decision": None, "content_kind": None,
             "defects": [], "caveats": [], "table_ref": None, "basis": ""}
            for s in segs if s["pdf_page"] == page
        ],
    }
    path.write_bytes((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(path)


def check(batch):
    doc, pages, segs = batch_segments(batch)
    errors = []
    page_rows, rows = [], []
    for page in pages:
        path = WORK / batch / ("p%03d.json" % page)
        if not path.is_file():
            errors.append("missing %s" % path)
            continue
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append("%s: invalid JSON (%s)" % (path, exc))
            continue
        page_rows.append(rec.get("page", {}))
        for r in rec.get("segments", []):
            if not r.get("segment_id", "").startswith("%s:p%03d:" % (doc, page)):
                errors.append("%s: segment %s does not belong to this page" % (path.name, r.get("segment_id")))
            rows.append(r)
    expected = {s["segment_id"] for s in segs}
    has_control = {s["segment_id"] for s in segs
                   if any(ord(c) < 32 and c not in "\n\r\t" for c in s.get("text") or "")}
    seen = {}
    for r in rows:
        sid = r.get("segment_id")
        if sid in seen:
            errors.append("duplicate %s" % sid)
        seen[sid] = r
        dec, kind = r.get("decision"), r.get("content_kind")
        defects, caveats = r.get("defects", []), r.get("caveats", [])
        if dec not in DECISIONS:
            errors.append("%s: decision %r" % (sid, dec))
            continue
        if kind not in KINDS_BY_DECISION[dec]:
            errors.append("%s: content_kind %r not allowed with %s" % (sid, kind, dec))
        bad = [x for x in defects if x not in DEFECTS]
        if bad:
            errors.append("%s: unknown defects %s" % (sid, bad))
        bad = [x for x in caveats if x not in CAVEATS and not x.startswith(CAVEAT_PREFIXES)]
        if bad:
            errors.append("%s: unknown caveats %s" % (sid, bad))
        if dec == "approved" and defects:
            errors.append("%s: approved but has blocking defects %s" % (sid, defects))
        if dec == "approved" and sid in has_control:
            errors.append("%s: text contains a control character; cannot be approved" % sid)
        if dec == "hold" and not defects:
            errors.append("%s: hold needs at least one defect" % sid)
        if kind == "formula" and "formula_not_transcribed" not in defects:
            errors.append("%s: formula must carry formula_not_transcribed" % sid)
        if kind == "table_content" and not r.get("table_ref"):
            errors.append("%s: table_content needs table_ref" % sid)
        if not (r.get("basis") or "").strip():
            errors.append("%s: empty basis" % sid)
        claim = [m for m in VISUAL_CLAIM_MARKERS if m in (r.get("basis") or "")]
        if claim:
            errors.append("%s: basis claims image inspection (%s); this round is text-layer only"
                          % (sid, ", ".join(claim)))
    missing = sorted(expected - set(seen))
    extra = sorted(set(seen) - expected)
    if missing:
        errors.append("missing decisions for %d segments, e.g. %s" % (len(missing), missing[:5]))
    if extra:
        errors.append("decisions for segments outside batch: %s" % extra[:5])
    # a table is approved only as a whole
    by_table = {}
    for r in rows:
        if r.get("content_kind") == "table_content":
            page = int(r["segment_id"].split(":p")[1][:3])
            by_table.setdefault((page, r["table_ref"]), set()).add(r["decision"])
    for key, decs in by_table.items():
        if len(decs) > 1:
            errors.append("table %s p%d is partly approved: %s" % (key[1], key[0], sorted(decs)))
    got_pages = {}
    for p in page_rows:
        miss = PAGE_KEYS - set(p)
        if miss:
            errors.append("page %s missing keys %s" % (p.get("pdf_page"), sorted(miss)))
        if not (p.get("visual_anchor") or "").strip():
            errors.append("page %s: empty visual_anchor" % p.get("pdf_page"))
        if p.get("review_mode") != REVIEW_MODE:
            errors.append("page %s: review_mode must be %r" % (p.get("pdf_page"), REVIEW_MODE))
        page_text = " ".join([p.get("visual_anchor") or "", " ".join(p.get("page_findings") or [])])
        claim = [m for m in VISUAL_CLAIM_MARKERS if m in page_text]
        if claim:
            errors.append("page %s: page fields claim image inspection (%s)"
                          % (p.get("pdf_page"), ", ".join(claim)))
        got_pages[p.get("pdf_page")] = p
    if sorted(got_pages) != pages:
        errors.append("page records %s != batch pages %s" % (sorted(got_pages), pages))
    summary = {}
    for r in rows:
        key = "%s/%s" % (r.get("decision"), r.get("content_kind"))
        summary[key] = summary.get(key, 0) + 1
    print(json.dumps({"batch": batch, "doc_id": doc, "pages": len(got_pages),
                      "segments": len(rows), "expected": len(expected),
                      "by_decision_kind": dict(sorted(summary.items())),
                      "errors": errors[:40], "error_count": len(errors)},
                     ensure_ascii=False, indent=2))
    return 1 if errors else 0


def list_batches():
    for b, (doc, pages) in BATCHES.items():
        print("%s  %s  pages %d-%d (%d pages)" % (b, doc, pages[0], pages[-1], len(pages)))
    print("total batches: %d, total new pages: %d"
          % (len(BATCHES), sum(len(p) for _, p in BATCHES.values())))


def main(argv):
    cmd = argv[1]
    if cmd == "batches":
        list_batches()
        return 0
    batch = argv[2]
    if batch not in BATCHES:
        sys.exit("unknown batch %s" % batch)
    if cmd == "dump":
        dump(batch, int(argv[3]))
    elif cmd == "crop":
        x0, y0, x1, y1 = (float(v) for v in argv[4:8])
        crop(batch, int(argv[3]), x0, y0, x1, y1, int(argv[8]) if len(argv) > 8 else 300)
    elif cmd == "template":
        template(batch, int(argv[3]))
    elif cmd == "check":
        return check(batch)
    else:
        sys.exit("unknown command %s" % cmd)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv))
