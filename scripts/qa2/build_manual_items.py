"""Fold the four manual question batches into qa2 as one `manual` split.

Input:  文献库/软件手册/test_sets/test_questions*.jsonl (question + expected_section)
Output: qa2/manual_items.jsonl, same item schema as qa2/items.jsonl, with
        expected.card_id = the citation-safe section id used in the database.

The paper items keep their dev/test split; manual items get split="manual" so existing
qa2 evaluations are unchanged. Rerun the build after editing any of the four files.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/build_manual_items.py
"""
import json
import re
from pathlib import Path

ROOT = Path(".")
FILES = ["test_questions.jsonl", "test_questions_v2.jsonl", "test_questions_v3.jsonl",
         "test_questions_v4.jsonl", "test_questions_v5.jsonl", "test_questions_v6.jsonl", "test_questions_v7.jsonl"]


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    items, seen = [], set()
    for name in FILES:
        for q in read_jsonl(ROOT / "文献库/软件手册/test_sets" / name):
            card_id = re.sub(r"[^A-Za-z0-9_]", "_", q["expected_section"])
            key = (card_id, q["query"])
            if key in seen:
                continue
            seen.add(key)
            items.append({
                "item_id": "q2m_%04d" % (len(items) + 1),
                "type": "manual",
                "question": q["query"],
                "doc_id": None,
                "expected": {"card_id": card_id, "page": None, "segment_ids": [card_id]},
                "answer": None,
                "split": "manual",
                "software": q.get("software"),
                "source_batch": name,
                "review": "ai_assisted_draft_pending_project_review",
            })
    out = ROOT / "qa2/manual_items.jsonl"
    with out.open("w", encoding="utf-8") as fh:
        for it in items:
            fh.write(json.dumps(it, ensure_ascii=False) + "\n")
    print("wrote %d manual items -> %s" % (len(items), out))


if __name__ == "__main__":
    main()
