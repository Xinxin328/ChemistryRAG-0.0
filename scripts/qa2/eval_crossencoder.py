"""Validate a cross-encoder reranker on the qa2 dev items (plan W5/W6 support).

Pipeline under test: hybrid candidates (chunks + cards, no late-interaction rerank)
-> cross-encoder scores every candidate -> top-5 by score. Scoring is still by expected
card location, no LLM judging.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_crossencoder.py . [--limit N] [--k 40]
"""
import argparse, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with p.open(encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--split", default="dev")
    ap.add_argument("--k", type=int, default=40)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force-ce", action="store_true", help="score every item with the cross-encoder")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/db"))
    import pg_retrieve
    from crossencoder import CrossEncoder

    kb = pg_retrieve.PgKnowledgeBase("scripts/step2/step2_config_norank.json", "step2/kb_v2", ROOT)
    ce = CrossEncoder(ROOT / "models/bge-reranker-v2-m3")
    items = [i for i in read_jsonl(ROOT / "qa2/items.jsonl")
             if i["split"] == a.split and i["type"] != "absent"]
    if a.limit:
        items = items[:a.limit]

    stat = defaultdict(Counter)
    t0 = time.time()
    rows = []
    for n, it in enumerate(items, 1):
        res = kb.search(it["question"], mode="hybrid", k=a.k)
        cands = res["results"]
        if not cands:
            stat[it["type"]]["n"] += 1
            continue
        import re as _re
        if not a.force_ce and _re.search(r"(?:Table|TABLE|表)\s*[0-9]+[A-Za-z]?", it["question"]):
            order = cands          # table questions: vector-ranked rows already restricted
        else:
            scores = ce.score(it["question"], [c.get("text") or "" for c in cands])
            order = [c for _, c in sorted(zip(scores, cands), key=lambda x: -x[0])]
        ids = []
        for c in order:
            if c.get("card_id"):
                ids.append(c["card_id"])
            elif c.get("chunk_id"):
                ids.append((kb.by_id.get(c["chunk_id"]) or {}).get("parent_id"))
        exp = it["expected"].get("card_id")
        stat[it["type"]]["n"] += 1
        stat[it["type"]]["top5"] += int(exp in ids[:5])
        stat[it["type"]]["top10"] += int(exp in ids[:10])
        rows.append({"item_id": it["item_id"], "type": it["type"], "expected": exp,
                     "top": ids[:5], "hit5": exp in ids[:5]})
        if n % 20 == 0:
            print("items", n, "elapsed %.0fs" % (time.time() - t0), flush=True)
    out = {t: dict(c) for t, c in stat.items()}
    print(json.dumps(out, ensure_ascii=False))
    Path("qa2/results_dev_crossencoder.json").write_text(
        json.dumps({"arm": "crossencoder", "k": a.k, "stats": out, "items": rows},
                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
