"""Evaluate the production retrieval service on qa2 dev (routing + index_text + windowed CE).

Same scoring as eval_crossencoder.py (expected card id in top-k), but the path is the one the
pipeline uses: RetrievalService.search. Chunk hits are mapped to their parent card id.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_route_ce.py [--split dev] [--limit N]
"""
import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--out", default="qa2/results_dev_route_ce.json")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/db"))
    from retrieval_service import RetrievalService
    svc = RetrievalService()

    items = [i for i in read_jsonl(ROOT / "qa2/items.jsonl")
             if i["split"] == a.split and i["type"] != "absent"]
    if a.limit:
        items = items[:a.limit]

    stat = defaultdict(Counter)
    rows, t0 = [], time.time()
    for n, it in enumerate(items, 1):
        res = svc.search(it["question"], k=a.k)
        ids = []
        for c in res["results"]:
            if c.get("card_id"):
                ids.append(c["card_id"])
            elif c.get("chunk_id"):
                ids.append((svc.kb.by_id.get(c["chunk_id"]) or {}).get("parent_id"))
        exp = it["expected"].get("card_id")
        stat[it["type"]]["n"] += 1
        stat[it["type"]]["top5"] += int(exp in ids[:5])
        stat[it["type"]]["top10"] += int(exp in ids[:10])
        rows.append({"item_id": it["item_id"], "type": it["type"], "expected": exp,
                     "route": (res.get("route") or {}).get("mode"), "top": ids[:5],
                     "hit5": exp in ids[:5]})
        if n % 50 == 0:
            print("items", n, "elapsed %.0fs" % (time.time() - t0), flush=True)

    out = {t: dict(c) for t, c in stat.items()}
    print(json.dumps(out, ensure_ascii=False))
    Path(a.out).write_text(json.dumps({"arm": "route+index_text+window_ce", "k": a.k,
                                       "stats": out, "items": rows},
                                      ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("written", a.out)


if __name__ == "__main__":
    main()
