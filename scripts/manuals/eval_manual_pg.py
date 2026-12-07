"""Evaluate manual cards inside the production retrieval path (PostgreSQL + cross-encoder).

Two numbers matter for W6:

  1. manual questions: is the expected section in the top-k, and at which rank? The manual
     card competes with paper chunks, so this is stricter than the offline harness.
  2. paper questions: how often does a manual section leak into the top-k? Manuals must only
     be attached when the question names a keyword or quotes an error, not for every query.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/eval_manual_pg.py \
        --questions 文献库/软件手册/test_sets/test_questions.jsonl \
        --paper-questions step3/questions.jsonl --paper-split dev --paper-limit 20 \
        --k 5 --out 文献库/软件手册/test_sets/test_pg_results.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", required=True)
    ap.add_argument("--paper-questions", default="step3/questions.jsonl")
    ap.add_argument("--paper-split", default="dev")
    ap.add_argument("--paper-limit", type=int, default=20)
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    sys.path.insert(0, str(ROOT / "scripts/db"))
    from retrieval_service import RetrievalService
    svc = RetrievalService()

    rows, hits1, hits3, hitsk = [], 0, 0, 0
    manual_qs = read_jsonl(a.questions)
    for q in manual_qs:
        res = svc.search(q["query"], k=a.k)
        items = res["results"]
        ids = [x.get("card_id") or x.get("chunk_id") for x in items]
        # sections.jsonl stores the readable id; cards are keyed by the citation-safe one
        want = re.sub(r"[^A-Za-z0-9_]", "_", q["expected_section"])
        rank = ids.index(want) + 1 if want in ids else None
        kinds = [x["kind"] for x in items]
        hits1 += rank == 1
        hits3 += bool(rank and rank <= 3)
        hitsk += bool(rank)
        route = (res.get("route") or {}).get("mode")
        rows.append({"qid": q["qid"], "expected": q["expected_section"], "rank": rank,
                     "route": route,
                     "top": [{"id": i, "kind": k} for i, k in zip(ids, kinds)],
                     "top1_text": items[0]["text"][:200] if items else ""})
        print("%-8s rank=%-4s route=%-14s %s" % (q["qid"], rank, route, ids[0] if ids else "-"))

    # the expected card's own doc_id decides what counts as "manual"
    n = len(manual_qs)
    summary = {"manual_questions": n, "k": a.k,
               "hit1": hits1 / n if n else 0, "hit3": hits3 / n if n else 0,
               "hitk": hitsk / n if n else 0}

    paper = [q for q in read_jsonl(a.paper_questions) if q.get("split") == a.paper_split][:a.paper_limit]
    leak_q, leak_items, items_total = 0, 0, 0
    for q in paper:
        items = svc.search(q["question"], k=a.k)["results"]
        man = [x for x in items if x["kind"] == "manual_section"]
        leak_q += bool(man)
        leak_items += len(man)
        items_total += len(items)
    summary["paper_questions"] = len(paper)
    summary["paper_with_manual_in_topk"] = leak_q / len(paper) if paper else 0
    summary["paper_manual_item_share"] = leak_items / items_total if items_total else 0
    print(json.dumps(summary, ensure_ascii=False, indent=1))

    if a.out:
        Path(a.out).write_text(json.dumps({"summary": summary, "manual": rows},
                                          ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("written", a.out)


if __name__ == "__main__":
    main()
