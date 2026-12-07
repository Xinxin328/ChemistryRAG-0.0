"""Merge Step 1 records for the 20-document corpus (kb_v2 inputs).

Pilot 5 documents: copied verbatim from step1/review_v1 (reviewer claude-opus-5-5,
ai_designated_expert).  Expansion 15 documents: derived from the round-4 page review in
step1/review_work/expand (reviewer ai_assistant, ai_assistant_expansion_not_designated).

Writes step1/review_round4/:
  approved_segments.jsonl, segment_review_decisions.jsonl, page_review_log.jsonl,
  document_labels.jsonl, software_and_license_evidence.jsonl, manifest.jsonl

Reads step1/review_v1, step1/review_work/expand, step1/corpus_v1. Never modifies them.
"""
import json
import sys
from pathlib import Path

ROOT = Path("." )
PILOT = ROOT / "step1/review_v1"
EXPAND = ROOT / "step1/review_work/expand"
CORPUS = ROOT / "step1/corpus_v1"
OUT = ROOT / "step1/review_round4"

EXPANSION_REVIEWER = "ai_assistant"
EXPANSION_ROLE = "ai_assistant_expansion_not_designated"
EXPANSION_DATE = "2026-11-18"


def read_jsonl(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


def main():
    pilot_manifest = read_jsonl(ROOT / "step1/pilot_v3/manifest.jsonl")
    pilot_docs = {m["doc_id"] for m in pilot_manifest}
    corpus_manifest = read_jsonl(CORPUS / "manifest.jsonl")
    corpus_docs = {m["doc_id"]: m for m in corpus_manifest}

    # --- corpus-side segment metadata -------------------------------------
    seg_meta, pages_meta = {}, {}
    for doc_id in corpus_docs:
        for s in read_jsonl(CORPUS / "documents" / doc_id / "segments.jsonl"):
            seg_meta[s["segment_id"]] = s
        for p in read_jsonl(CORPUS / "documents" / doc_id / "pages.jsonl"):
            pages_meta[(doc_id, p["pdf_page"])] = p

    approved, decisions, pages = [], [], []

    # --- pilot records: verbatim ------------------------------------------
    approved += read_jsonl(PILOT / "approved_segments.jsonl")
    decisions += read_jsonl(PILOT / "segment_review_decisions.jsonl")
    pages += read_jsonl(PILOT / "page_review_log.jsonl")
    labels = read_jsonl(PILOT / "document_labels.jsonl")
    evidence = read_jsonl(PILOT / "software_and_license_evidence.jsonl")

    # --- expansion records: from the round-4 page review -------------------
    new_docs = sorted(set(corpus_docs) - pilot_docs)
    for doc_id in new_docs:
        for f in sorted((EXPAND).glob("E*/p*.json")):
            rec = json.loads(f.read_text(encoding="utf-8"))
            if rec["page"]["doc_id"] != doc_id:
                continue
            pg = rec["page"]
            meta = pages_meta.get((doc_id, pg["pdf_page"]), {})
            page_decisions = []
            for s in rec["segments"]:
                sm = seg_meta[s["segment_id"]]
                dec = "approved_for_index" if s["decision"] == "approved" else s["decision"]
                row = {
                    "segment_id": s["segment_id"], "doc_id": doc_id, "pdf_page": pg["pdf_page"],
                    "component": sm.get("component"),
                    "content_role": sm.get("content_role"), "quality_flags": sm.get("quality_flags", []),
                    "content_kind": s["content_kind"], "decision": dec,
                    "approved_for_index": dec == "approved_for_index",
                    "defects": s.get("defects", []), "caveats": s.get("caveats", []),
                    "table_ref": s.get("table_ref"), "decision_basis": s.get("basis"),
                    "reviewer": EXPANSION_REVIEWER, "reviewer_role": EXPANSION_ROLE,
                    "review_date": EXPANSION_DATE,
                }
                decisions.append(row)
                page_decisions.append(row)
                if dec == "approved_for_index":
                    approved.append({
                        "segment_id": s["segment_id"], "doc_id": doc_id, "pdf_page": pg["pdf_page"],
                        "component": sm.get("component"), "content_kind": s["content_kind"],
                        "caveats": s.get("caveats", []), "table_ref": s.get("table_ref"),
                        "reviewer": EXPANSION_REVIEWER, "reviewer_role": EXPANSION_ROLE,
                        "review_date": EXPANSION_DATE,
                        "page_image": pg.get("image"), "bbox": sm["bbox"],
                        "clean_char_start": sm["clean_char_start"], "clean_char_end": sm["clean_char_end"],
                        "section_path": sm.get("section_path", []),
                    })
            pages.append({
                "review_id": "rv4_%s_p%03d" % (doc_id.split("_")[1][:6], pg["pdf_page"]),
                "doc_id": doc_id, "pdf_page": pg["pdf_page"],
                "page_image": pg.get("image"), "component": meta.get("component", "article"),
                "printed_page": pg.get("printed_page"), "layout": pg.get("layout"),
                "visual_anchor": pg.get("visual_anchor"), "reading_order_ok": pg.get("reading_order_ok"),
                "segments_on_page": len(page_decisions),
                "approved": sum(1 for r in page_decisions if r["approved_for_index"]),
                "hold": sum(1 for r in page_decisions if r["decision"] == "hold"),
                "excluded": sum(1 for r in page_decisions if r["decision"] == "excluded"),
                "tables": [], "formulas": pg.get("formulas", []),
                "page_findings": pg.get("page_findings", []),
                "review_mode": pg.get("review_mode"),
                "reviewer": EXPANSION_REVIEWER, "reviewer_role": EXPANSION_ROLE,
            })
            for t in pg.get("tables", []):
                ids = [x for x in t.get("segments", []) if any(
                    r["segment_id"] == x for r in page_decisions)]
                if ids and all(any(r["segment_id"] == x and r["approved_for_index"] for r in page_decisions)
                               for x in ids):
                    pages[-1]["tables"].append({"table_ref": t.get("table_ref"), "segments": ids})
            for sv in pg.get("software_versions", []):
                evidence.append({"doc_id": doc_id, "pdf_page": pg["pdf_page"],
                                 "evidence_kind": "software_version",
                                 "software": sv.get("software"), "version": sv.get("version"),
                                 "segment_id": sv.get("segment_id"), "text": sv.get("quote"),
                                 "segment_decision": next(
                                     (r["decision"] for r in page_decisions
                                      if r["segment_id"] == sv.get("segment_id")), None)})
            for ls in pg.get("license_statements", []):
                evidence.append({"doc_id": doc_id, "pdf_page": pg["pdf_page"],
                                 "evidence_kind": "license_statement",
                                 "segment_id": ls.get("segment_id"), "text": ls.get("statement") or ""})

        # --- document label for a new document ----------------------------
        m = corpus_docs[doc_id]
        labels.append({
            "doc_id": doc_id, "doi": m.get("doi"), "title": m.get("title"),
            "document_type": "primary_research_article",
            "research_domain": [], "computational_tasks": [], "system_scope": [], "methods": [],
            "software_as_provided": m.get("software_as_provided", []),
            "license_status": "unknown",
            "label_source": "rule:scripts/step2/build_v2_inputs.py",
            "label_review_status": "not_reviewed",
            "reviewer_note": "round-4 expansion: document label not reviewed; only fields needed "
                             "by the chunk builder are filled",
        })

    OUT.mkdir(parents=True, exist_ok=True)
    write_jsonl(OUT / "approved_segments.jsonl", approved)
    write_jsonl(OUT / "segment_review_decisions.jsonl", decisions)
    write_jsonl(OUT / "page_review_log.jsonl", pages)
    write_jsonl(OUT / "document_labels.jsonl", labels)
    write_jsonl(OUT / "software_and_license_evidence.jsonl", evidence)
    write_jsonl(OUT / "manifest.jsonl", corpus_manifest)
    print(json.dumps({"approved": len(approved), "decisions": len(decisions),
                      "pages": len(pages), "labels": len(labels),
                      "evidence": len(evidence), "docs": len(corpus_manifest)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
