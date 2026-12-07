"""Validate the QA evaluation set (step4/qa/qa_items.jsonl).

Checks every referenced segment exists and is approved_for_index, that numeric items carry a
value and unit, that ids and question texts are unique, and records the sha256 of the test
split. Writes step4/qa/validation.json.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/validate_qa.py .
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(".")
QA = ROOT / "step4/qa/qa_items.jsonl"
REQ = {"qa_id": str, "question": str, "language": str, "qa_type": str, "answer": (dict, type(None)),
       "reference": str, "evidence_segment_ids": list, "doc_ids": list, "split": str,
       "difficulty": str, "review": dict}


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    approved = {r["segment_id"]: r for r in read_jsonl(ROOT / "step1/review_round4/approved_segments.jsonl")}
    rows = read_jsonl(QA)
    errors, ids, texts = [], set(), {}
    for r in rows:
        tag = r.get("qa_id", "?")
        for k, t in REQ.items():
            if k not in r:
                errors.append("%s: missing %s" % (tag, k))
            elif not isinstance(r[k], t):
                errors.append("%s: %s has wrong type" % (tag, k))
        if tag in ids:
            errors.append("%s: duplicate qa_id" % tag)
        ids.add(tag)
        norm = " ".join((r.get("question") or "").split()).lower()
        if norm in texts:
            errors.append("%s: duplicate question (== %s)" % (tag, texts[norm]))
        texts[norm] = tag
        if r.get("language") not in ("zh", "en"):
            errors.append("%s: language %r" % (tag, r.get("language")))
        if r.get("qa_type") not in ("numeric", "factual", "no_answer"):
            errors.append("%s: qa_type %r" % (tag, r.get("qa_type")))
        if r.get("split") not in ("dev", "test"):
            errors.append("%s: split %r" % (tag, r.get("split")))
        if r.get("qa_type") == "numeric":
            a = r.get("answer") or {}
            if not isinstance(a.get("value"), (int, float)):
                errors.append("%s: numeric answer needs a number" % tag)
            if not (a.get("unit") or "").strip():
                errors.append("%s: numeric answer needs a unit" % tag)
        if r.get("qa_type") == "no_answer" and r.get("answer") is not None:
            errors.append("%s: no_answer must have null answer" % tag)
        for sid in r.get("evidence_segment_ids", []):
            if sid not in approved:
                errors.append("%s: segment not approved: %s" % (tag, sid))
        docs = {s.split(":")[0] for s in r.get("evidence_segment_ids", [])}
        if docs and set(r.get("doc_ids", [])) != docs:
            errors.append("%s: doc_ids %s != evidence docs %s" % (tag, r.get("doc_ids"), sorted(docs)))

    test_rows = [r for r in rows if r.get("split") == "test"]
    test_blob = json.dumps(test_rows, ensure_ascii=False, sort_keys=True).encode("utf-8")
    summary = {
        "passed": not errors,
        "total": len(rows),
        "split": dict(Counter(r.get("split") for r in rows)),
        "qa_type": dict(Counter(r.get("qa_type") for r in rows)),
        "language": dict(Counter(r.get("language") for r in rows)),
        "docs_covered": len({d for r in rows for d in r.get("doc_ids", [])}),
        "test_sha256": hashlib.sha256(test_blob).hexdigest(),
        "errors": errors,
    }
    (ROOT / "step4/qa/validation.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (ROOT / "step4/qa/qa_splits.json").write_text(json.dumps(
        {"test_qa_ids": sorted(r["qa_id"] for r in test_rows),
         "dev_qa_ids": sorted(r["qa_id"] for r in rows if r.get("split") == "dev"),
         "test_sha256": summary["test_sha256"]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "errors"}, ensure_ascii=False))
    for e in errors[:10]:
        print("ERROR:", e)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
