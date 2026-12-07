"""Build the round-3 review overlay (full page review) for step1/pilot_v3.

Usage (from the corpus root):
  python -I -X utf8 scripts/review/build_review_round3.py \
      step1/pilot_v3 step1/review_work/round3/round2_baseline step1/review_work/round3 step1/review_v1

Inputs:
  pilot_v3                   immutable parse snapshot
  round3/round2_baseline     snapshot of the 5 round-2 overlay files this build reads (decisions,
                             corrections C-01..C-09, labels, dev questions, resources); the rest of
                             round 2 and round 1 were deleted on 2026-11-01
  review_work/round3/B*/pNNN.json  per-page decisions by the designated AI expert reviewer

Writes into the output overlay (the current step1/review_v1):
  segment_review_decisions.jsonl  one row per segment (all 2021), round-3 decision
  approved_segments.jsonl         the index-eligible subset, with page image and reviewer
  page_review_log.jsonl           one row per PDF page (96)
  corrections.jsonl               C-01..C-09 carried forward + C-10 onward from round 3
  document_labels.jsonl           round-2 labels + round-3 review fields and evidence status
  development_questions.jsonl     round-2 questions re-checked against round-3 decisions
  resource_verification.csv       round-2 local verification, gap status recorded
  software_and_license_evidence.jsonl  versions, licence lines and resource pointers printed on pages

The reviewer is the model claude-opus-5-5, designated by the project owner as the expert
for this pilot (reviewer_role ai_designated_expert). It is not a human domain expert;
no record claims expert_confirmed.
"""
import collections
import csv
import json
import sys
from pathlib import Path

REVIEWER = "claude-opus-5-5"
REVIEWER_ROLE = "ai_designated_expert"
DESIGNATION = "designated by the project owner on 2026-11-01 as the expert reviewer for the Step 1 pilot"
REVIEW_DATE = "2026-11-01"
REVIEW_ROUND = 3
TOOL = "scripts/review/build_review_round3.py"
SUPPLEMENT_PAGES = {"doc_3806d3c18816": range(31, 45)}

DECISION_MAP = {"approved": "approved_for_index", "hold": "hold", "excluded": "excluded"}

# Round-3 corrections that come from the build itself (C-10, C-11). Reviewer-proposed
# corrections are appended after these, numbered in batch/page order.
FIXED_CORRECTIONS = [
    dict(correction_id="C-10", doc_id="doc_3806d3c18816", pdf_pages=list(range(31, 45)),
         kind="exclusion_rule_error", severity="decision_error",
         finding="Round 2 excluded every references_candidate segment as 'reference list or "
                 "mis-roled SI front matter'. In doc_3806d3c18816 that rule removed 270 segments of "
                 "the embedded supplement (PDF 31-43: Supplementary Tables 1-4, Figures 1-4 and SI "
                 "methods text) that are not references; pilot_v3 had labelled them "
                 "references_candidate although their component is embedded_supplement. The rule "
                 "never consulted the supplement boundary confirmed in C-04.",
         action="Round 3 decides every segment from the page image; content_role is no longer used "
                "to exclude. Only the printed SUPPLEMENTARY REFERENCES list is excluded as references. "
                "validate_review_round3.py fails if an embedded_supplement segment outside that list "
                "is excluded as references.",
         segments_rule="round2_excluded_references_in_supplement_not_references"),
    dict(correction_id="C-11", doc_id="*", pdf_pages=[],
         kind="text_layer_control_characters", severity="blocks_approval",
         finding="Math-font minus signs and operators are stored in the PDF text layer as ASCII "
                 "control characters (e.g. U+0002, U+0004). The characters are kept in segment text, "
                 "but they print invisibly, so a present sign reads as a missing one. Example: "
                 "doc_feaec166d7fc p7 Eq.1 shows '-NkBT ln' on the page; the text holds U+0002 before "
                 "NkBT. All 76 affected segments carry unmapped_glyph_or_control.",
         action="Segments whose text contains a control character are never approved; the round-3 "
                "tool prints them as <0xNN> and the validator rejects approval.",
         segments_rule="text_contains_control_character"),
]


# Reviewers named correction kinds freely; `category` groups them for reporting.
# The reviewer's own `kind` is kept unchanged.
CATEGORY_RULES = [
    ("sign_symbol_or_exponent_loss", ("exponent", "sign", "symbol_loss", "overbar", "fraction",
                                      "control_char", "digits", "citation_fused", "glyph")),
    ("unflagged_formula", ("formula",)),
    ("table_detection_or_structure", ("table",)),
    ("role_or_reading_order", ("role", "heading", "reading_order", "drop_cap", "caption",
                               "citation_split", "segment_", "invisible", "spurious_quality",
                               "text_missing", "evidence_miscitation", "component", "exclusion_rule",
                               "page_number", "license", "licence")),
]


def category_of(kind):
    for name, keys in CATEGORY_RULES:
        if any(k in kind for k in keys):
            return name
    return "other"


def read_jsonl(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


def has_control(text):
    return any(ord(c) < 32 and c not in "\n\r\t" for c in text or "")


def page_image(doc, page):
    return "../pilot_v3/review_images/%s-p%03d.png" % (doc, page)


def main(argv):
    pilot, prev, work, out = (Path(a) for a in argv[1:5])
    if prev.resolve() == out.resolve():
        sys.exit("previous overlay must differ from output")
    out.mkdir(parents=True, exist_ok=True)

    manifest = read_jsonl(pilot / "manifest.jsonl")
    doc_ids = [d["doc_id"] for d in manifest]
    segs = {d: {s["segment_id"]: s for s in read_jsonl(pilot / "documents" / d / "segments.jsonl")}
            for d in doc_ids}
    pages = {d: read_jsonl(pilot / "documents" / d / "pages.jsonl") for d in doc_ids}
    r2 = {r["segment_id"]: r for r in read_jsonl(prev / "segment_review_decisions.jsonl")}

    # collect reviewer page files -------------------------------------------
    page_recs, seg_recs = {}, {}
    for path in sorted(work.glob("B*/p*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        p = rec["page"]
        key = (p["doc_id"], p["pdf_page"])
        if key in page_recs:
            sys.exit("page reviewed twice: %s" % (key,))
        p["_batch"] = path.parent.name
        page_recs[key] = p
        for r in rec["segments"]:
            if r["segment_id"] in seg_recs:
                sys.exit("segment decided twice: %s" % r["segment_id"])
            seg_recs[r["segment_id"]] = r
    for d in doc_ids:
        for pg in pages[d]:
            if (d, pg["pdf_page"]) not in page_recs:
                sys.exit("page not reviewed: %s p%d" % (d, pg["pdf_page"]))
        for sid in segs[d]:
            if sid not in seg_recs or seg_recs[sid].get("decision") not in DECISION_MAP:
                sys.exit("segment without round-3 decision: %s" % sid)

    # corrections -----------------------------------------------------------
    corrections = []
    for c in read_jsonl(prev / "corrections.jsonl"):
        c["review_round"] = 2
        corrections.append(c)
    c10_segments = sorted(
        sid for sid, r in r2.items()
        if r["doc_id"] == "doc_3806d3c18816"
        and r["decision"] == "excluded_references_or_supplement_boilerplate"
        and r["component"] == "embedded_supplement"
        and seg_recs[sid]["content_kind"] != "references")
    c11_segments = sorted(sid for d in doc_ids for sid, s in segs[d].items() if has_control(s["text"]))
    for c in FIXED_CORRECTIONS:
        row = {k: v for k, v in c.items() if k != "segments_rule"}
        row["segments"] = c10_segments if c["correction_id"] == "C-10" else c11_segments
        if c["correction_id"] == "C-11":
            row["finding"] = row["finding"].replace("All 76", "All %d" % len(c11_segments))
        corrections.append(row)
    next_id = 12
    for key in sorted(page_recs):
        p = page_recs[key]
        for pc in p.get("proposed_corrections") or []:
            cid = "C-%02d" % next_id
            next_id += 1
            kind = pc.get("kind", "page_review_finding")
            corrections.append({
                "correction_id": cid, "doc_id": key[0], "pdf_pages": [key[1]],
                "kind": kind, "category": category_of(kind), "segments": pc.get("segments", []),
                "severity": pc.get("severity", "recorded"), "finding": pc.get("finding", ""),
                "action": pc.get("action", "Recorded; affected segments decided from the page image "
                                           "(see segment_review_decisions.jsonl)."),
            })
    for c in corrections:
        c.setdefault("category", category_of(c["kind"]))
        if c.get("review_round") == 2:
            continue
        c.update({"reviewer": REVIEWER, "reviewer_role": REVIEWER_ROLE, "review_date": REVIEW_DATE,
                  "review_round": REVIEW_ROUND, "status": "recorded_not_silently_fixed", "tool": TOOL})
    corr_by_seg = collections.defaultdict(list)
    for c in corrections:
        for sid in c.get("segments") or []:
            corr_by_seg[sid].append(c["correction_id"])

    # per-segment decisions -------------------------------------------------
    decisions, approved = [], []
    for d in doc_ids:
        for sid, s in segs[d].items():
            r = seg_recs[sid]
            decision = DECISION_MAP[r["decision"]]
            prev_row = r2[sid]
            row = {
                "segment_id": sid, "doc_id": d, "pdf_page": s["pdf_page"],
                "component": s.get("component"), "content_role": s.get("content_role"),
                "quality_flags": sorted(s.get("quality_flags") or []),
                "content_kind": r["content_kind"],
                "decision": decision,
                "approved_for_index": decision == "approved_for_index",
                "defects": r.get("defects", []), "caveats": r.get("caveats", []),
                "table_ref": r.get("table_ref"),
                "decision_basis": r["basis"],
                "reviewer": REVIEWER, "reviewer_role": REVIEWER_ROLE,
                "reviewer_designation": DESIGNATION, "review_date": REVIEW_DATE,
                "review_round": REVIEW_ROUND,
                "page_image": page_image(d, s["pdf_page"]),
                "correction_ids": sorted(set(corr_by_seg.get(sid, []))),
                "round2_decision": prev_row["decision"],
                "round2_basis": prev_row["decision_basis"],
                "expert_review_status": "ai_designated_expert_reviewed",
            }
            decisions.append(row)
            if row["approved_for_index"]:
                approved.append({k: row[k] for k in (
                    "segment_id", "doc_id", "pdf_page", "component", "content_kind", "caveats",
                    "table_ref", "reviewer", "reviewer_role", "review_date", "page_image")}
                    | {"bbox": s["bbox"], "clean_char_start": s["clean_char_start"],
                       "clean_char_end": s["clean_char_end"],
                       "section_path": s.get("section_path", [])})
    write_jsonl(out / "segment_review_decisions.jsonl", decisions)
    write_jsonl(out / "approved_segments.jsonl", approved)
    write_jsonl(out / "corrections.jsonl", corrections)
    dec_by_id = {r["segment_id"]: r for r in decisions}

    # page review log -------------------------------------------------------
    log = []
    for d in doc_ids:
        for pg in pages[d]:
            p = page_recs[(d, pg["pdf_page"])]
            on_page = [r for r in decisions if r["doc_id"] == d and r["pdf_page"] == pg["pdf_page"]]
            cnt = collections.Counter(r["decision"] for r in on_page)
            log.append({
                "review_id": "rv3_%s_p%03d" % (d[4:10], pg["pdf_page"]),
                "doc_id": d, "pdf_page": pg["pdf_page"], "batch": p["_batch"],
                "page_image": page_image(d, pg["pdf_page"]),
                "component": pg["component"],
                "printed_page": p.get("printed_page"), "layout": p.get("layout"),
                "visual_anchor": p.get("visual_anchor"),
                "reading_order_ok": p.get("reading_order_ok"),
                "segments_on_page": len(on_page),
                "approved": cnt["approved_for_index"], "hold": cnt["hold"], "excluded": cnt["excluded"],
                "tables": p.get("tables", []), "formulas": p.get("formulas", []),
                "page_findings": p.get("page_findings", []),
                "crops_used": p.get("crops_used", []),
                "reviewer": REVIEWER, "reviewer_role": REVIEWER_ROLE, "review_date": REVIEW_DATE,
                "review_round": REVIEW_ROUND,
            })
    write_jsonl(out / "page_review_log.jsonl", log)

    # software / licence / resource evidence printed on pages ----------------
    evidence = []
    for (d, page), p in sorted(page_recs.items()):
        for kind, field in (("software_version", "software_versions"),
                            ("license_statement", "license_statements"),
                            ("resource_pointer", "resource_pointers")):
            for item in p.get(field) or []:
                sid = item.get("segment_id")
                evidence.append(dict(item, evidence_kind=kind, doc_id=d, pdf_page=page,
                                     segment_decision=dec_by_id.get(sid, {}).get("decision"),
                                     reviewer=REVIEWER, review_date=REVIEW_DATE))
    write_jsonl(out / "software_and_license_evidence.jsonl", evidence)

    # document labels -------------------------------------------------------
    labels = []
    for lab in read_jsonl(prev / "document_labels.jsonl"):
        d = lab["doc_id"]
        doc_dec = [r for r in decisions if r["doc_id"] == d]
        for kind in ("methods", "software"):
            for item in lab.get(kind, []):
                ev = item["evidence"]
                states = [dec_by_id[s]["decision"] for s in ev.get("segment_ids", [])]
                ev["round3_segment_decisions"] = states
                ev["status"] = ("evidence_approved" if states and all(x == "approved_for_index" for x in states)
                                else "evidence_partly_held" if "approved_for_index" in states
                                else "evidence_held_or_excluded")
        lab.pop("page_verified_segment_ids", None)
        # licence status follows the licence lines recorded on this round's pages, not round 2
        cc = sorted(e["segment_id"] for e in evidence
                    if e["doc_id"] == d and e["evidence_kind"] == "license_statement"
                    and "creative commons" in e["text"].lower())
        if cc:
            lab["license_status"] = "license_stated_in_pdf"
        lab["license_evidence_segment_ids"] = cc
        lab.update({
            "reviewer": REVIEWER, "reviewer_role": REVIEWER_ROLE,
            "reviewer_designation": DESIGNATION, "review_date": REVIEW_DATE,
            "review_round": REVIEW_ROUND,
            "expert_review_status": "ai_designated_expert_reviewed",
            "review_status": "all_pages_reviewed_by_ai_designated_expert",
            "reviewed_pages": [pg["pdf_page"] for pg in pages[d]],
            "approved_segment_ids": sorted(r["segment_id"] for r in doc_dec if r["approved_for_index"]),
            "held_segment_ids": sorted(r["segment_id"] for r in doc_dec if r["decision"] == "hold"),
            "excluded_segment_count": sum(1 for r in doc_dec if r["decision"] == "excluded"),
            "corrections": sorted({c["correction_id"] for c in corrections
                                   if c["doc_id"] in (d, "*") and
                                   (c["doc_id"] == d or any(s in segs[d] for s in c.get("segments") or []))}),
            "resource_verification_status": "gap_recorded_not_closed",
        })
        labels.append(lab)
    write_jsonl(out / "document_labels.jsonl", labels)

    # development questions -------------------------------------------------
    dq = []
    for q in read_jsonl(prev / "development_questions.jsonl"):
        states = {s: dec_by_id[s]["decision"] for s in q["evidence_segment_ids"]}
        q["round3_evidence_decisions"] = states
        q["evidence_approved"] = all(v == "approved_for_index" for v in states.values())
        q["is_final_test"] = False
        dq.append(q)
    write_jsonl(out / "development_questions.jsonl", dq)

    # resources: round-2 local verification carried forward, gap recorded -------
    with (prev / "resource_verification.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    # Corpus-level gap: plan.md asks for "3-5 papers and part of the manuals" in the pilot,
    # but no manual, tutorial or resource list exists locally. Recorded from a directory scan.
    corpus_root = Path(manifest[0]["source_path"]).parts[0]
    lib_files = sorted(p.relative_to(corpus_root).as_posix() for p in Path(corpus_root).rglob("*")
                       if p.is_file() and p.name not in ("paper.pdf", "meta.json", "INPUT_CHECK.json"))
    manual_like = [f for f in lib_files
                   if any(k in f.lower() for k in ("manual", "tutorial", "guide", ".html", "手册", "教程"))]
    rows.append({
        "doc_id": "*", "doi": "", "kind": "software_manual",
        "previous_status": "not_recorded_in_round2",
        "verified_status": "not_locally_verified",
        "local_folder": corpus_root,
        "files_present": ";".join(lib_files),
        "file_count": len(lib_files),
        "supplement_or_asset_found": "yes" if manual_like else "no",
        "verification_basis": "plan.md 1.3 task 1A item 6 asks for part of the software manuals in the pilot; "
                              "no manual, tutorial or HTML documentation exists under %s (non-paper files "
                              "listed in files_present), and the software/website resource list assigned in "
                              "the 2026-10-22 kickoff minutes is not in the workspace. All 5 pilot documents "
                              "are research papers." % corpus_root,
        "reviewer": REVIEWER, "reviewer_role": REVIEWER_ROLE, "review_date": REVIEW_DATE,
        "upstream_hints_not_accepted_as_evidence": "plan.md 一.3 tick '确认配套软件手册、教程和网站资源清单' "
                                                   "(carried over from an earlier plan, not re-verified)",
    })
    for r in rows:
        r["gap_status"] = "gap_recorded_not_closed"
        r["acceptance_rule"] = "Step 1 accepts recorded gaps; gaps must not be claimed as covered"
    with (out / "resource_verification.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    # stale round-2 file: replaced by page_review_log/approved_segments -------
    for name in ("page_verified_segments.jsonl", "review_log.jsonl", "validation_v2.json"):
        if (out / name).exists():
            (out / name).unlink()

    summary = {
        "segments": len(decisions),
        "pages": len(log),
        "decisions": dict(collections.Counter(r["decision"] for r in decisions)),
        "by_kind": dict(sorted(collections.Counter("%s/%s" % (r["decision"], r["content_kind"])
                                                   for r in decisions).items())),
        "approved_by_doc": {d: sum(1 for r in decisions if r["doc_id"] == d and r["approved_for_index"])
                            for d in doc_ids},
        "corrections": len(corrections),
        "c10_segments": len(c10_segments), "c11_segments": len(c11_segments),
        "evidence_rows": len(evidence),
        "dev_questions_with_approved_evidence": sum(1 for q in dq if q["evidence_approved"]),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv)
