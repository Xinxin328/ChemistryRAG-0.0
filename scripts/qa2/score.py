"""Score module-2 style items by source-location hit (plan W5).

No LLM judging: an item counts as a hit when one of the top-k retrieved chunks points at the
expected location — the expected card's parent id, or one of its segment ids.

Arms: bm25 (lexical only), vector (semantic only, pgvector), hybrid (RRF + rerank).

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/score.py . [--split dev] [--k 10]
Outputs: qa2/results_<split>.json
"""
import argparse, json, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with p.open(encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def hit(rows, expected, k):
    card = expected.get("card_id")
    segs = set(expected.get("segment_ids") or [])
    for r in rows[:k]:
        c = r.get("_chunk") or {}
        if card and (c.get("parent_id") == card or c.get("chunk_id") == card):
            return True
        csegs = {l["segment_id"] for l in (c.get("locations") or [])}
        if segs and csegs & segs:
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--split", default="dev")
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--arms", default="bm25,vector,hybrid,card")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/db"))
    import pg_retrieve
    kb = pg_retrieve.PgKnowledgeBase("scripts/step2/step2_config_v3.json", "step2/kb_v2", ROOT)
    items = [i for i in read_jsonl(ROOT / "qa2/items.jsonl")
             if i["split"] == a.split and i["type"] != "absent"]
    out = {}
    arms = [x.strip() for x in a.arms.split(",") if x.strip()]
    for mode in arms:
        stat = defaultdict(Counter)
        for it in items:
            if mode == "fused":
                res = kb.search(it["question"], mode="hybrid", k=a.k)
                ids = [r.get("card_id") for r in res["results"] if r.get("card_id")]
                h5 = it["expected"].get("card_id") in ids[:5]
                h10 = it["expected"].get("card_id") in ids
            elif mode == "card":
                q = kb.embedder.queries([it["question"]])[0].astype(float).tolist()
                kb.cur.execute("SELECT card_id FROM card_vectors ORDER BY embedding <=> %s::vector LIMIT %s",
                               (q, a.k))
                ids = [r[0] for r in kb.cur.fetchall()]
                h5 = it["expected"].get("card_id") in ids[:5]
                h10 = it["expected"].get("card_id") in ids
            else:
                res = kb.search(it["question"], mode=mode, k=a.k)
                rows = []
                for r in res["results"]:
                    r = dict(r); r["_chunk"] = kb.by_id[r["chunk_id"]]
                    rows.append(r)
                h5, h10 = hit(rows, it["expected"], 5), hit(rows, it["expected"], a.k)
            stat[it["type"]]["n"] += 1
            stat[it["type"]]["top5"] += int(h5)
            stat[it["type"]]["top%d" % a.k] += int(h10)
        out[mode] = {t: dict(c) for t, c in stat.items()}
        print(mode, json.dumps(out[mode], ensure_ascii=False))
    (ROOT / ("qa2/results_%s.json" % a.split)).write_text(
        json.dumps({"split": a.split, "k": a.k, "arms": out}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")


if __name__ == "__main__":
    main()
