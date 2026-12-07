"""Round-3 page review helper: one batch = one document page range.

Usage (run from the corpus root):
  python -I -X utf8 scripts/review/round3_batch.py dump  <batch> <page>
  python -I -X utf8 scripts/review/round3_batch.py crop  <batch> <page> <x0> <y0> <x1> <y1> [dpi]
  python -I -X utf8 scripts/review/round3_batch.py template <batch> <page>
  python -I -X utf8 scripts/review/round3_batch.py check <batch>

dump  prints every segment on one page in full, with pilot_v3 role/flags/bbox and
      the round-2 decision, plus the page image path and table candidates.
crop  renders a PDF-point rectangle of the source PDF at higher dpi (default 300)
      into step1/review_work/round3/crops/ for close reading of signs and cells.
template writes <batch>/pNNN.json with every segment id prefilled (decision null);
      it refuses to overwrite an existing file.
check validates the per-page result files <batch>/pNNN.json against the rulebook
      (see step1/review_work/round3/BRIEF.md for the record format).

Reads pilot_v3 and the round-2 baseline snapshot only; writes only under
step1/review_work/round3/.
"""
import json
import sys
from pathlib import Path

PILOT = Path("step1/pilot_v3")
ROUND2 = Path("step1/review_work/round3/round2_baseline")
WORK = Path("step1/review_work/round3")

BATCHES = {
    "B1": ("doc_3806d3c18816", range(1, 16)),
    "B2": ("doc_3806d3c18816", range(16, 31)),
    "B3": ("doc_3806d3c18816", range(31, 45)),
    "B4": ("doc_f5e538c35463", range(1, 9)),
    "B5": ("doc_f5e538c35463", range(9, 16)),
    "B6": ("doc_feaec166d7fc", range(1, 10)),
    "B7": ("doc_feaec166d7fc", range(10, 19)),
    "B8": ("doc_a3ea5a9695dd", range(1, 9)),
    "B9": ("doc_8e13fbc56035", range(1, 12)),
}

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
             "resource_pointers"}


def read_jsonl(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def batch_segments(batch):
    doc, pages = BATCHES[batch]
    segs = read_jsonl(PILOT / "documents" / doc / "segments.jsonl")
    return doc, list(pages), [s for s in segs if s["pdf_page"] in pages]


def image_path(doc, page):
    return PILOT / "review_images" / ("%s-p%03d.png" % (doc, page))


def dump(batch, page):
    doc, pages, segs = batch_segments(batch)
    if page not in pages:
        sys.exit("page %d is not in batch %s (%s)" % (page, batch, pages))
    r2 = {d["segment_id"]: d for d in read_jsonl(ROUND2 / "segment_review_decisions.jsonl")}
    corr = [c for c in read_jsonl(ROUND2 / "corrections.jsonl")
            if doc == c["doc_id"] and page in (c["pdf_pages"] or [])]
    tables = [t for t in read_jsonl(PILOT / "documents" / doc / "tables.jsonl")
              if t.get("pdf_page") == page] if (PILOT / "documents" / doc / "tables.jsonl").stat().st_size else []
    rows = [s for s in segs if s["pdf_page"] == page]
    print("########## %s %s p%03d  segments=%d" % (batch, doc, page, len(rows)))
    print("image: %s" % image_path(doc, page))
    print("raw:   %s" % (PILOT / "raw" / doc / ("page-%03d.txt" % page)))
    for t in tables:
        print("table candidate: %s" % json.dumps(t, ensure_ascii=False)[:300])
    for c in corr:
        print("round-2 correction %s (%s): %s" % (c["correction_id"], c["kind"], c["finding"][:400]))
    for s in rows:
        d = r2.get(s["segment_id"], {})
        bbox = ",".join("%.1f" % v for v in s["bbox"])
        print("\n[%s] ro=%s bbox=(%s) role=%s comp=%s flags=%s tables=%s" % (
            s["segment_id"], s.get("reading_order"), bbox, s.get("content_role"),
            s.get("component"), ",".join(s.get("quality_flags") or []) or "-",
            ",".join(s.get("table_ids") or []) or "-"))
        print("  round2: %s | %s" % (d.get("decision"), d.get("decision_basis")))
        text = (s.get("text") or "").replace("\n", " / ")
        print("  text: " + "".join("<0x%02X>" % ord(c) if ord(c) < 32 else c for c in text))


def crop(batch, page, x0, y0, x1, y1, dpi):
    import fitz
    doc, pages, _ = batch_segments(batch)
    manifest = {d["doc_id"]: d for d in read_jsonl(PILOT / "manifest.jsonl")}
    pdf = fitz.open(Path(manifest[doc]["source_path"]))
    out_dir = WORK / "crops"
    out_dir.mkdir(parents=True, exist_ok=True)
    n = len(list(out_dir.glob("%s-p%03d-*.png" % (doc, page)))) + 1
    out = out_dir / ("%s-p%03d-%02d.png" % (doc, page, n))
    pdf[page - 1].get_pixmap(dpi=dpi, clip=fitz.Rect(x0, y0, x1, y1)).save(out)
    print(out)


def template(batch, page):
    doc, pages, segs = batch_segments(batch)
    if page not in pages:
        sys.exit("page %d is not in batch %s" % (page, batch))
    path = WORK / batch / ("p%03d.json" % page)
    if path.exists():
        sys.exit("%s exists; edit it instead" % path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rec = {
        "page": {
            "doc_id": doc, "pdf_page": page, "image": str(image_path(doc, page)).replace("\\", "/"),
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


def main(argv):
    cmd, batch = argv[1], argv[2]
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
    sys.exit(main(sys.argv))
