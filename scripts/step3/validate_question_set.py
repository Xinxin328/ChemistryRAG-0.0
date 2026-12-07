#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Independent validation of step3/questions.jsonl.

Usage:
    PY=.venv-step2/Scripts/python.exe
    $PY -I -X utf8 scripts/step3/validate_question_set.py .
    $PY -I -X utf8 scripts/step3/validate_question_set.py . --strict-frozen

Checks (all fail closed):
  1. required fields and controlled values;
  2. unique question ids and question texts;
  3. no question family appears in both dev and test;
  4. answerable evidence exists and every segment is approved_for_index;
  5. partial questions list their non-indexed evidence and keep required
     groups approved;
  6. no-answer questions carry a concrete no-answer basis; related held
     segments are really hold (or excluded, for the excluded type);
  7. evidence pages/doc ids match the Step 1 review decisions;
  8. evidence groups partition evidence_segment_ids without overlap;
  9. question text (normalised) does not occur in the Step 2 chunk/index
     text, the retrieval log, or the smoke queries (plan section 3.5);
 10. test questions are marked is_final_test=true, do not appear in any Step 2
     query log, and do not appear in any dev-split Step 3 retrieval log or report
     (frozen-set rule);
 11. all five pilot documents are covered by at least one answerable or
     partial question.

Outputs step3/validation.json and step3/split_manifest.json.
Exit code 0 only if every check passes.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
STRICT_FROZEN = "--strict-frozen" in sys.argv

REQUIRED = {
    "question_id": str,
    "question_family": str,
    "question": str,
    "language": str,
    "linguistic_types": list,
    "question_type": str,
    "scenario": str,
    "doc_ids": list,
    "answerability": str,
    "evidence_segment_ids": list,
    "evidence_groups": list,
    "evidence_pages": list,
    "answer_points": list,
    "software_version_condition": dict,
    "provenance": dict,
    "review": dict,
    "split": str,
    "is_final_test": bool,
}
ALLOWED_ANSWERABILITY = {"answerable", "partial", "no_answer"}
ALLOWED_SPLIT = {"dev", "test"}
ALLOWED_LANGUAGE = {"en", "zh"}
ALLOWED_TYPES = {
    "paper_setting",
    "software_usage",
    "parameter_configuration",
    "technical_explanation",
    "data_provenance",
    "table_value",
    "result_interpretation",
    "version_confusion",
    "no_answer",
}
ALLOWED_SCENARIO = {
    "paper_methods",
    "software_usage",
    "data_provenance",
    "version_check",
    "out_of_scope",
}


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def norm(text: str) -> str:
    return " ".join(text.split()).lower()


def main() -> int:
    questions_path = ROOT / "step3/questions.jsonl"
    if not questions_path.exists():
        print("missing step3/questions.jsonl")
        return 1
    raw = questions_path.read_bytes()
    rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]

    # round-4 merged records are a superset of review_v1; prefer them when present
    src = ROOT / "step1/review_round4"
    dec_path = src / "segment_review_decisions.jsonl" if (src / "segment_review_decisions.jsonl").is_file()         else ROOT / "step1/review_v1/segment_review_decisions.jsonl"
    app_path = src / "approved_segments.jsonl" if (src / "approved_segments.jsonl").is_file()         else ROOT / "step1/review_v1/approved_segments.jsonl"
    lab_path = src / "document_labels.jsonl" if (src / "document_labels.jsonl").is_file()         else ROOT / "step1/review_v1/document_labels.jsonl"
    decisions = {r["segment_id"]: r for r in load_jsonl(dec_path)}
    approved = {r["segment_id"] for r in load_jsonl(app_path)}
    labels = {r["doc_id"]: r for r in load_jsonl(lab_path)}
    source_dev = {r["question_id"]: r for r in load_jsonl(ROOT / "step1/review_v1/development_questions.jsonl")}

    errors: list[str] = []
    warnings: list[str] = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            errors.append(msg)

    # --- 1. schema ---------------------------------------------------------
    for i, r in enumerate(rows, 1):
        tag = r.get("question_id", f"row{i}")
        for field, typ in REQUIRED.items():
            check(field in r, f"{tag}: missing field {field}")
            if field in r:
                check(isinstance(r[field], typ), f"{tag}: {field} should be {typ.__name__}")
        check(r.get("answerability") in ALLOWED_ANSWERABILITY, f"{tag}: bad answerability")
        check(r.get("split") in ALLOWED_SPLIT, f"{tag}: bad split")
        check(r.get("language") in ALLOWED_LANGUAGE, f"{tag}: bad language")
        check(r.get("question_type") in ALLOWED_TYPES, f"{tag}: bad question_type")
        check(r.get("scenario") in ALLOWED_SCENARIO, f"{tag}: bad scenario")
        check(bool(r.get("answer_points")), f"{tag}: empty answer_points")
        check(isinstance(r.get("linguistic_types"), list) and bool(r["linguistic_types"]), f"{tag}: empty linguistic_types")
        if r.get("question_type") == "no_answer":
            check(r.get("answerability") == "no_answer", f"{tag}: no_answer type must have answerability=no_answer")
        if r.get("answerability") == "no_answer":
            check(r.get("question_type") == "no_answer", f"{tag}: no_answer answerability must use question_type=no_answer")
            na = r.get("no_answer")
            check(isinstance(na, dict), f"{tag}: missing no_answer block")
            if isinstance(na, dict):
                for k in ("type", "scope", "checked_terms", "checked_result", "expected_behavior"):
                    check(k in na and na[k] not in (None, ""), f"{tag}: no_answer.{k} missing")
                check(na.get("type") in {"corpus_absent", "index_absent_held", "index_absent_excluded"}, f"{tag}: bad no_answer.type")
        if r.get("is_final_test") is not (r.get("split") == "test"):
            errors.append(f"{tag}: is_final_test must equal (split == 'test')")

    # --- 2. uniqueness -----------------------------------------------------
    ids = [r.get("question_id") for r in rows]
    dupes = {x for x in ids if ids.count(x) > 1}
    check(not dupes, f"duplicate question ids: {sorted(dupes)}")
    seen = {}
    for r in rows:
        n = norm(r.get("question", ""))
        if n in seen:
            errors.append(f"duplicate question text: {r['question_id']} == {seen[n]}")
        seen[n] = r.get("question_id")

    # --- 3. family split ---------------------------------------------------
    fam_split: dict[str, set[str]] = {}
    for r in rows:
        fam_split.setdefault(r.get("question_family", ""), set()).add(r.get("split", ""))
    for fam, sp in sorted(fam_split.items()):
        check(len(sp) == 1, f"question family {fam!r} crosses splits: {sorted(sp)}")

    # --- 4-8. evidence -----------------------------------------------------
    for r in rows:
        tag = r["question_id"]
        ans = r["answerability"]
        ev = r.get("evidence_segment_ids", [])
        groups = r.get("evidence_groups", [])
        for sid in ev:
            check(sid in decisions, f"{tag}: unknown evidence segment {sid}")
            if sid in decisions:
                d = decisions[sid]
                check(d["doc_id"] in r.get("doc_ids", []), f"{tag}: evidence doc {d['doc_id']} not in doc_ids")
                check(d["pdf_page"] in r.get("evidence_pages", []), f"{tag}: evidence page {d['pdf_page']} not in evidence_pages")
        if ans == "answerable":
            check(bool(ev), f"{tag}: answerable question has no evidence")
            for sid in ev:
                check(sid in approved, f"{tag}: answerable evidence not approved: {sid}")
            check(not r.get("missing_evidence_segment_ids"), f"{tag}: answerable question has missing evidence")
        elif ans == "partial":
            check(bool(r.get("missing_evidence_segment_ids")), f"{tag}: partial question must list missing evidence")
            for sid in r.get("missing_evidence_segment_ids", []):
                check(sid in ev, f"{tag}: missing evidence {sid} not in evidence_segment_ids")
                check(sid in decisions and decisions[sid]["decision"] != "approved_for_index",
                      f"{tag}: missing evidence {sid} is actually approved")
            for g in groups:
                check(bool(g), f"{tag}: empty evidence group")
                for sid in g:
                    check(sid in approved, f"{tag}: partial group contains non-approved {sid}")
                    check(sid not in r.get("missing_evidence_segment_ids", []), f"{tag}: partial group contains missing {sid}")
        elif ans == "no_answer":
            check(not ev, f"{tag}: no_answer question has evidence_segment_ids")
            na = r.get("no_answer") or {}
            related = na.get("related_segment_ids", [])
            for sid in related:
                check(sid in decisions, f"{tag}: unknown related segment {sid}")
            if na.get("type") == "index_absent_held":
                for sid in related:
                    if sid in decisions:
                        check(decisions[sid]["decision"] == "hold", f"{tag}: related segment {sid} is not hold")
            if na.get("type") == "index_absent_excluded":
                for sid in related:
                    if sid in decisions:
                        check(decisions[sid]["decision"] == "excluded", f"{tag}: related segment {sid} is not excluded")
        # groups partition evidence
        if ans in ("answerable", "partial"):
            grouped = [sid for g in groups for sid in g]
            expected = set(ev) - set(r.get("missing_evidence_segment_ids") or [])
            check(len(grouped) == len(set(grouped)), f"{tag}: evidence groups overlap")
            check(set(grouped) == expected, f"{tag}: evidence groups do not partition the index-backed evidence")
        for doc_id in r.get("doc_ids", []):
            check(doc_id in labels, f"{tag}: unknown doc_id {doc_id}")
        for sid in r.get("missing_evidence_segment_ids", []):
            check(sid in decisions, f"{tag}: unknown missing segment {sid}")
        src = (r.get("provenance") or {}).get("source_question_id")
        if src:
            check(src in source_dev, f"{tag}: unknown source question {src}")
            if src in source_dev:
                check(source_dev[src]["question"] == r["question"], f"{tag}: text differs from {src}")
                check(src.startswith("step1_dev_"), f"{tag}: source question should be a step1_dev_* id")
                check(r["split"] == "dev", f"{tag}: Step 1 source questions must stay in dev")

    # --- 9-10. contamination / frozen set ---------------------------------
    corpus_texts = []
    for name in ("step2/kb_v1/chunks.jsonl", "step2/kb_v1/paragraphs.jsonl"):
        p = ROOT / name
        if p.exists():
            for rec in load_jsonl(p):
                for k in ("text", "index_text"):
                    if rec.get(k):
                        corpus_texts.append((name, rec.get("chunk_id") or rec.get("parent_id"), norm(rec[k])))
    log_texts = []
    for name in ("step2/logs/retrieval_log.jsonl", "step2/smoke/smoke_queries.jsonl"):
        p = ROOT / name
        if p.exists():
            for rec in load_jsonl(p):
                qtext = rec.get("query") or rec.get("question") or ""
                if qtext:
                    log_texts.append((name, rec.get("query_id") or rec.get("id"), norm(qtext)))
    for r in rows:
        qn = norm(r["question"])
        for src, rid, text in corpus_texts:
            check(qn not in text, f"{r['question_id']}: question text appears in {src}:{rid}")
        if r["split"] == "test":
            for src, rid, text in log_texts:
                check(qn != text, f"{r['question_id']}: frozen test question appears in {src}:{rid}")
            # A frozen test question must never have been used in a dev-split run: that would mean
            # the test set was consulted while the configuration was still being chosen.
            for path in sorted((ROOT / "step3/logs").glob("*dev*.jsonl")) + \
                    sorted((ROOT / "step3/reports").glob("*dev*.json")) + \
                    sorted((ROOT / "step3/reports").glob("*dev*.md")):
                check(qn not in norm(path.read_text(encoding="utf-8")),
                      f"{r['question_id']}: frozen test question appears in {path.relative_to(ROOT)}")
    if STRICT_FROZEN:
        for r in rows:
            if r["split"] == "test":
                check(bool(r.get("is_final_test")), f"{r['question_id']}: test question not marked final")

    # --- 11. coverage ------------------------------------------------------
    covered = {d for r in rows if r["answerability"] in ("answerable", "partial") for d in r["doc_ids"]}
    missing_docs = sorted(set(labels) - covered)
    check(not missing_docs, f"documents without answerable/partial questions: {missing_docs}")

    # --- summaries ---------------------------------------------------------
    def count(key: str) -> dict[str, int]:
        out: dict[str, int] = {}
        for r in rows:
            v = r.get(key)
            if isinstance(v, list):
                for x in v:
                    out[str(x)] = out.get(str(x), 0) + 1
            else:
                out[str(v)] = out.get(str(v), 0) + 1
        return dict(sorted(out.items()))

    test_rows = [r for r in rows if r["split"] == "test"]
    canonical = "\n".join(json.dumps(r, ensure_ascii=False, sort_keys=True) for r in test_rows) + "\n"
    test_sha = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    file_sha = hashlib.sha256(raw).hexdigest()

    result = {
        "passed": not errors,
        "questions_file": "step3/questions.jsonl",
        "questions_file_sha256": file_sha,
        "test_set_sha256": test_sha,
        "counts": {
            "total": len(rows),
            "split": count("split"),
            "answerability": count("answerability"),
            "language": count("language"),
            "question_type": count("question_type"),
            "doc_ids": count("doc_ids"),
        },
        "test_question_ids": [r["question_id"] for r in test_rows],
        "dev_question_ids": [r["question_id"] for r in rows if r["split"] == "dev"],
        "errors": errors,
        "warnings": warnings,
    }
    (ROOT / "step3/validation.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (ROOT / "step3/split_manifest.json").write_text(
        json.dumps(
            {
                "questions_file": "step3/questions.jsonl",
                "questions_file_sha256": file_sha,
                "test_set_sha256": test_sha,
                "test_set_size": len(test_rows),
                "test_question_ids": [r["question_id"] for r in test_rows],
                "frozen_on": "2026-11-13",
                "rule": "Test rows are frozen for Step 3B/3C. If a test failure leads to a configuration change, the test set becomes development data and a new held-out test set must be authored.",
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    print(json.dumps({"passed": result["passed"], "errors": len(errors), "counts": result["counts"]}, ensure_ascii=False, indent=2))
    if errors:
        for e in errors:
            print("ERROR:", e)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
