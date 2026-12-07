"""Cross-check the round-3 review overlay (step1/review_v1) against pilot_v3 and the
source PDFs.

Usage (from the corpus root):
  python -I -X utf8 scripts/review/validate_review_round3.py . step1/pilot_v3 step1/review_v1

Verifies, in order:
  1. source PDF SHA-256 against manifest/source_assets;
  2. every segment id, page/block/bbox mapping and clean-text offset still resolves;
  3. every segment has exactly one round-3 decision and every page one review log row
     with an existing page image;
  4. every approved segment: reviewer, role, date, page image, no blocking defect,
     no control character, approvable content kind; tables approved only as a whole;
  5. no embedded-supplement segment is excluded as references unless it is the printed
     supplementary reference list (C-10 guard);
  6. labels agree with the manifest and their evidence pointers resolve;
  7. development questions stay is_final_test=false and cite existing segments;
  8. every missing_resources.csv row is still recorded as a gap;
  9. no record claims a human expert (expert_confirmed / domain_expert).

Exit code 0 only when all checks pass. Writes validation_round3.json into the overlay.
"""
import collections
import csv
import hashlib
import json
import sys
from pathlib import Path

APPROVABLE = {"body_text", "heading", "caption", "table_content"}
EXCLUDABLE = {"figure_text", "front_matter", "back_matter", "references", "page_artifact", "cover"}
SUPPLEMENT_REFERENCE_PAGES = {"doc_3806d3c18816": {44}}


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_jsonl(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main(argv):
    corpus = Path(argv[1])
    pilot = Path(argv[2])
    review = Path(argv[3])
    errors, warnings, checks = [], [], []

    manifest = read_jsonl(pilot / "manifest.jsonl")
    assets = {r["doc_id"]: r for r in csv.DictReader((pilot / "source_assets.csv").open(encoding="utf-8-sig"))
              if r["role"] == "article_pdf"}

    # 1. checksums ---------------------------------------------------------
    for doc in manifest:
        did = doc["doc_id"]
        pdf = corpus / Path(doc["source_path"])
        if not pdf.is_file():
            errors.append("missing source pdf %s" % did)
            continue
        digest = sha256(pdf)
        if digest != doc["sha256"] or digest != assets[did]["sha256"]:
            errors.append("sha256 mismatch %s" % did)
    checks.append("checksums: %d pdfs" % len(manifest))

    # 2. segment structure -------------------------------------------------
    segments, page_records, total = {}, {}, 0
    for doc in manifest:
        did = doc["doc_id"]
        folder = pilot / "documents" / did
        segs = read_jsonl(folder / "segments.jsonl")
        pages = read_jsonl(folder / "pages.jsonl")
        clean = (folder / "clean.txt").read_text(encoding="utf-8")
        page_by_no = {p["pdf_page"]: p for p in pages}
        if len(pages) != doc["page_count"] or len(segs) != doc["segment_count"]:
            errors.append("page/segment count mismatch %s" % did)
        for s in segs:
            sid = s["segment_id"]
            page = page_by_no.get(s["pdf_page"])
            if page is None:
                errors.append("segment on unknown page %s" % sid)
                continue
            if clean[s["clean_char_start"]:s["clean_char_end"]] != s["text"]:
                errors.append("clean offset text mismatch %s" % sid)
            layout = json.loads((pilot / page["raw_layout_file"]).read_text(encoding="utf-8"))
            blk = {b["source_block_index"]: b for b in layout["blocks"]}.get(s["source_block_index"])
            if blk is None or any(abs(a - b) > 0.6 for a, b in zip(blk["bbox"], s["bbox"])):
                errors.append("bbox does not match layout block %s" % sid)
        segments[did] = {s["segment_id"]: s for s in segs}
        page_records[did] = page_by_no
        total += len(segs)
    checks.append("segments: %d across %d docs; ids, clean offsets, bbox/layout match" % (total, len(manifest)))

    # 3. coverage ----------------------------------------------------------
    decisions = read_jsonl(review / "segment_review_decisions.jsonl")
    logs = read_jsonl(review / "page_review_log.jsonl")
    by_id = {}
    for d in decisions:
        if d["segment_id"] in by_id:
            errors.append("duplicate decision %s" % d["segment_id"])
        by_id[d["segment_id"]] = d
    all_ids = {sid for m in segments.values() for sid in m}
    if set(by_id) != all_ids:
        errors.append("decisions cover %d of %d segments" % (len(set(by_id) & all_ids), len(all_ids)))
    logged = {(r["doc_id"], r["pdf_page"]) for r in logs}
    all_pages = {(d, p) for d, m in page_records.items() for p in m}
    if logged != all_pages:
        errors.append("page log covers %d of %d pages" % (len(logged & all_pages), len(all_pages)))
    for r in logs:
        if not (pilot / "review_images" / ("%s-p%03d.png" % (r["doc_id"], r["pdf_page"]))).is_file():
            errors.append("page image missing %s p%d" % (r["doc_id"], r["pdf_page"]))
        if not (r.get("visual_anchor") or "").strip():
            errors.append("page log without visual anchor %s p%d" % (r["doc_id"], r["pdf_page"]))
    checks.append("coverage: %d decisions, %d of %d pages logged with page images"
                  % (len(decisions), len(logged), len(all_pages)))

    # 4. approved segments --------------------------------------------------
    approved = [d for d in decisions if d["approved_for_index"]]
    tables = collections.defaultdict(set)
    for d in decisions:
        if d["approved_for_index"] != (d["decision"] == "approved_for_index"):
            errors.append("approved flag disagrees with decision %s" % d["segment_id"])
        if d["decision"] == "excluded" and d["content_kind"] not in EXCLUDABLE:
            errors.append("excluded with kind %s %s" % (d["content_kind"], d["segment_id"]))
        if d["decision"] == "hold" and not d["defects"]:
            errors.append("hold without defect %s" % d["segment_id"])
        if d["content_kind"] == "table_content":
            tables[(d["doc_id"], d["pdf_page"], d["table_ref"])].add(d["decision"])
    for d in approved:
        sid = d["segment_id"]
        for field in ("reviewer", "reviewer_role", "review_date", "page_image", "decision_basis"):
            if not d.get(field):
                errors.append("approved segment lacks %s: %s" % (field, sid))
        if d["content_kind"] not in APPROVABLE:
            errors.append("approved kind %s %s" % (d["content_kind"], sid))
        if d["defects"]:
            errors.append("approved with defects %s" % sid)
        text = segments[d["doc_id"]][sid]["text"]
        if any(ord(c) < 32 and c not in "\n\r\t" for c in text):
            errors.append("approved segment contains control character %s" % sid)
    for key, decs in tables.items():
        if "approved_for_index" in decs and len(decs) > 1:
            errors.append("table partly approved %s" % (key,))
    listed = {r["segment_id"] for r in read_jsonl(review / "approved_segments.jsonl")}
    if listed != {d["segment_id"] for d in approved}:
        errors.append("approved_segments.jsonl disagrees with decisions")
    checks.append("approved_for_index: %d, each with reviewer/date/page image, no defect, no control char; "
                  "tables approved whole" % len(approved))

    # 5. C-10 guard -----------------------------------------------------------
    bad = [d["segment_id"] for d in decisions
           if d["component"] == "embedded_supplement" and d["content_kind"] == "references"
           and d["pdf_page"] not in SUPPLEMENT_REFERENCE_PAGES.get(d["doc_id"], set())]
    if bad:
        errors.append("embedded supplement excluded as references outside its reference list: %s" % bad[:5])
    checks.append("supplement guard: no embedded-supplement segment excluded as references outside PDF 44")

    # 6. labels ---------------------------------------------------------------
    labels = read_jsonl(review / "document_labels.jsonl")
    if {l["doc_id"] for l in labels} != {d["doc_id"] for d in manifest}:
        errors.append("label doc set != manifest doc set")
    mdoi = {d["doc_id"]: d["doi"] for d in manifest}
    for lab in labels:
        if lab["doi"] != mdoi.get(lab["doc_id"]):
            errors.append("label doi mismatch %s" % lab["doc_id"])
        for sid in lab["approved_segment_ids"] + lab["held_segment_ids"]:
            if sid not in segments[lab["doc_id"]]:
                errors.append("label cites missing segment %s" % sid)
        for kind in ("methods", "software"):
            for item in lab[kind]:
                for sid in item["evidence"].get("segment_ids", []):
                    if sid not in segments[lab["doc_id"]]:
                        errors.append("label evidence cites missing segment %s" % sid)
    licence = {}
    for e in read_jsonl(review / "software_and_license_evidence.jsonl"):
        if e["evidence_kind"] == "license_statement" and "creative commons" in e["text"].lower():
            licence.setdefault(e["doc_id"], set()).add(e["segment_id"])
    for lab in labels:
        cc = licence.get(lab["doc_id"], set())
        if cc and lab["license_status"] != "license_stated_in_pdf":
            errors.append("licence printed on page but license_status=%s: %s"
                          % (lab["license_status"], lab["doc_id"]))
        if set(lab.get("license_evidence_segment_ids", [])) != cc:
            errors.append("license_evidence_segment_ids != page licence evidence: %s" % lab["doc_id"])
    checks.append("labels: %d docs, doi and evidence pointers resolve; license_status agrees "
                  "with page licence evidence" % len(labels))

    # 7. development questions ------------------------------------------------
    questions = read_jsonl(review / "development_questions.jsonl")
    for q in questions:
        if q["is_final_test"] is not False:
            errors.append("dev question not isolated %s" % q["question_id"])
        for sid in q["evidence_segment_ids"]:
            if sid not in segments.get(q["doc_id"], {}):
                errors.append("dev question cites missing segment %s" % sid)
    checks.append("dev questions: %d, all is_final_test=false, all segments resolve" % len(questions))

    # 8. resource gaps recorded ------------------------------------------------
    resources = list(csv.DictReader((review / "resource_verification.csv").open(encoding="utf-8")))
    upstream = list(csv.DictReader((pilot / "missing_resources.csv").open(encoding="utf-8-sig")))
    key = lambda r: (r["doc_id"], r["kind"])
    if {key(r) for r in upstream} - {key(r) for r in resources}:
        errors.append("missing resource rows dropped from verification")
    for r in resources:
        if r.get("gap_status") != "gap_recorded_not_closed" or not r["verification_basis"]:
            errors.append("resource row not recorded as gap %s %s" % (r["doc_id"], r["kind"]))
    # plan.md 1A.6: the pilot includes part of the manuals; while none is in the manifest
    # the absence must itself be a recorded gap.
    has_manual_doc = any(d.get("document_type") == "software_manual" for d in manifest)
    if not has_manual_doc and not any(r["kind"] == "software_manual" for r in resources):
        errors.append("no software manual in the pilot and no software_manual gap recorded")
    checks.append("resources: %d upstream rows, %d recorded gaps (software manual gap %s)"
                  % (len(upstream), len(resources),
                     "n/a: manual in pilot" if has_manual_doc else "recorded"))

    # 9. no human-expert claims --------------------------------------------------
    for path in list(review.glob("*.jsonl")) + list(review.glob("*.csv")):
        text = path.read_text(encoding="utf-8")
        for token in ('"expert_confirmed"', '"domain_expert"'):
            if token in text:
                errors.append("%s claim in %s" % (token, path.name))
    checks.append("reviewer claims: no expert_confirmed or domain_expert record in the overlay")

    result = {
        "documents_checked": len(manifest),
        "segments_checked": total,
        "pages_logged": len(logged),
        "approved_for_index": len(approved),
        "decisions": dict(collections.Counter(d["decision"] for d in decisions)),
        "resources_checked": len(resources),
        "dev_questions_checked": len(questions),
        "checks": checks, "warnings": warnings, "errors": errors[:50], "error_count": len(errors),
        "passed": not errors,
        "scope": "checksums, ids, page/block/bbox/clean-offset mapping, full-page review coverage, "
                 "approval integrity, supplement guard, label/manifest agreement, dev-question "
                 "isolation, resource-gap recording, reviewer-claim integrity; the scientific "
                 "judgement itself is the reviewer's, not this script's",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    (review / "validation_round3.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
