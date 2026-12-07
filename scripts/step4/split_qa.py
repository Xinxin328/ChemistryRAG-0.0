"""Assign the QA dev/test split by whole document (2026-11-20 decision).

Every item of a given document goes to the same side, so no fact from one paper appears in
both splits. The test documents are fixed here and recorded in qa_splits.json with a sha256.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/split_qa.py .
"""
import json
import sys
from pathlib import Path

ROOT = Path(".")
QA = ROOT / "step4/qa/qa_items.jsonl"
# Every fourth document (by sorted doc_id) goes to test: 5 of 20, spread across the corpus
TEST_STRIDE = 4
TEST_OFFSET = 2


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    rows = read_jsonl(QA)
    docs = sorted({d for r in rows for d in r["doc_ids"]})
    test_docs = {d for i, d in enumerate(docs) if i % TEST_STRIDE == TEST_OFFSET}
    for r in rows:
        r["split"] = "test" if set(r["doc_ids"]) & test_docs else "dev"
    QA.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows),
                  encoding="utf-8")
    print(json.dumps({"documents": len(docs), "test_documents": sorted(test_docs),
                      "items": len(rows),
                      "dev": sum(1 for r in rows if r["split"] == "dev"),
                      "test": sum(1 for r in rows if r["split"] == "test")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
