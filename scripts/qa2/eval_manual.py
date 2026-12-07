"""Evaluate the `manual` split of qa2 (38 questions, 9 software manuals).

Uses the production path: RetrievalService (route + lexical gate + windowed CE).
Reports Hit@1/3/5 overall and per software, the route distribution, and how often a paper
dev question receives a manual card in its top-5.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_manual.py \
        --items qa2/manual_items.jsonl --paper-questions step3/questions.jsonl --paper-limit 20
"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", default="qa2/manual_items.jsonl")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--paper-questions", default="step3/questions.jsonl")
    ap.add_argument("--paper-limit", type=int, default=20)
    ap.add_argument("--out", default="qa2/results_manual.json")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/db"))
    from retrieval_service import RetrievalService
    svc = RetrievalService()

    items = read_jsonl(ROOT / a.items)
    per = defaultdict(Counter)
    routes = Counter()
    rows = []
    for it in items:
        res = svc.search(it["question"], k=a.k)
        ids = [c.get("card_id") or c.get("chunk_id") for c in res["results"]]
        exp = it["expected"]["card_id"]
        rank = ids.index(exp) + 1 if exp in ids else None
        sw = it.get("software") or "?"
        per[sw]["n"] += 1
        per[sw]["hit1"] += rank == 1
        per[sw]["hit3"] += bool(rank and rank <= 3)
        per[sw]["hitk"] += bool(rank)
        routes[(res.get("route") or {}).get("mode")] += 1
        rows.append({"item_id": it["item_id"], "software": sw, "question": it["question"],
                     "expected": exp, "rank": rank,
                     "route": (res.get("route") or {}).get("mode"), "top1": ids[0] if ids else None})
        print("%-10s %-10s rank=%-4s route=%-14s %s" % (it["item_id"], sw, rank,
                                                        (res.get("route") or {}).get("mode"),
                                                        ids[0] if ids else "-"))

    n = len(items)
    overall = {"n": n,
               "hit1": sum(r["rank"] == 1 for r in rows) / n,
               "hit3": sum(bool(r["rank"] and r["rank"] <= 3) for r in rows) / n,
               "hitk": sum(bool(r["rank"]) for r in rows) / n,
               "routes": dict(routes)}
    print(json.dumps({"overall": overall,
                      "by_software": {k: dict(v) for k, v in per.items()}}, ensure_ascii=False))

    # paper-side leakage on dev questions
    paper = [q for q in read_jsonl(ROOT / a.paper_questions) if q.get("split") == "dev"][:a.paper_limit]
    leak_q = leak_items = 0
    for q in paper:
        res = svc.search(q["question"], k=a.k)
        man = [c for c in res["results"] if c.get("kind") == "manual_section"]
        leak_q += bool(man)
        leak_items += len(man)
    overall["paper_questions"] = len(paper)
    overall["paper_with_manual_in_topk"] = leak_q / len(paper) if paper else 0
    overall["paper_manual_item_share"] = leak_items / (len(paper) * a.k) if paper else 0
    print(json.dumps(overall, ensure_ascii=False))

    Path(a.out).write_text(json.dumps({"overall": overall,
                                       "by_software": {k: dict(v) for k, v in per.items()},
                                       "items": rows}, ensure_ascii=False, indent=1) + "\n",
                           encoding="utf-8")
    print("written", a.out)


if __name__ == "__main__":
    main()
