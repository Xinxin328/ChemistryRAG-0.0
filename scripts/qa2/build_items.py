"""Build module-2 style evaluation items with expected source locations (plan W5).

Item types (module 2 asks for four; this corpus supports three):
  table_value  - one cell of an approved table row card
  relation     - a fact stated by an audited edge (system/method/threshold)
  absent       - a parameter that the corpus does not contain (answer: "missing")

Every item carries `expected`: segment_ids (for table rows) or card_id + page, so scoring is
by source location, not by an LLM judge.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/build_items.py .
Outputs: qa2/items.jsonl, qa2/summary.json
"""
import json, re, random
from collections import Counter
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "qa2"
random.seed(7)


def read_jsonl(p):
    with p.open(encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def split_for(doc_id, docs):
    # every 4th document goes to test, mirroring the QA split rule
    return "test" if docs.index(doc_id) % 4 == 2 else "dev"


def main():
    OUT.mkdir(exist_ok=True)
    cards = read_jsonl(ROOT / "kg/cards_table.jsonl")
    edges = read_jsonl(ROOT / "kg/edges_final.jsonl")
    nodes = {n["node_id"]: n for n in read_jsonl(ROOT / "kg/nodes_final.jsonl")}
    docs = sorted({c["doc_id"] for c in cards})
    items, n = [], 0

    # 1. table values: pick rows whose cells contain a number
    for c in cards:
        nums = [(i, x) for i, x in enumerate(c["cells"]) if re.fullmatch(r"-?\d+(?:\.\d+)?", x.strip())]
        if not nums:
            continue
        i, val = nums[0]
        head = c["headers"][i] if i < len(c["headers"]) else "值"
        label = c["cells"][0] if c["cells"] else ""
        n += 1
        items.append({
            "item_id": "q2_%04d" % n, "type": "table_value",
            "question": "%s 中「%s」为 %s 的这项，对应的数值是多少？" % (c["table_ref"] or "该表", label, head),
            "doc_id": c["doc_id"], "expected": {"card_id": c["card_id"], "page": c["pdf_page"],
                                                "segment_ids": c.get("segment_ids_on_page") or []},
            "answer": {"value": float(val), "unit": "", "tolerance": {"type": "relative", "value": 0.01}},
            "split": split_for(c["doc_id"], docs), "review": "ai_assisted_draft_pending_project_review"})

    # 2. relation facts: one per audited edge
    for e in edges:
        src = nodes.get(e["source"], {}); tgt = nodes.get(e["target"], {})
        if not src or not tgt:
            continue
        n += 1
        items.append({
            "item_id": "q2_%04d" % n, "type": "relation",
            "question": "哪篇论文的 %s 与 %s 之间是「%s」关系？" % (src["name"], tgt["name"], e["relation"]),
            "doc_id": e.get("doc_id"), "expected": {"card_id": e.get("card_id"), "page": e.get("page"),
                                                    "segment_ids": []},
            "answer": None,
            "split": split_for(e.get("doc_id"), docs) if e.get("doc_id") in docs else "dev",
            "review": "ai_assisted_draft_pending_project_review"})

    # 3. absent parameters: reuse the step-3 no-answer questions
    qs = read_jsonl(ROOT / "step3/questions.jsonl")
    for q in qs:
        if q.get("answerability") != "no_answer":
            continue
        n += 1
        items.append({
            "item_id": "q2_%04d" % n, "type": "absent", "question": q["question"],
            "doc_id": (q.get("doc_ids") or [None])[0],
            "expected": {"card_id": None, "page": None, "segment_ids": []},
            "answer": None, "split": q.get("split", "dev"),
            "review": "ai_assisted_draft_pending_project_review"})

    (OUT / "items.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in items),
                                     encoding="utf-8")
    summary = {"items": len(items), "by_type": dict(Counter(i["type"] for i in items)),
               "by_split": dict(Counter(i["split"] for i in items)),
               "docs": len({i["doc_id"] for i in items if i["doc_id"]})}
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
