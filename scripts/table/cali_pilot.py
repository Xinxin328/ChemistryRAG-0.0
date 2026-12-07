"""Offline feasibility test: Cell-Aware Late Interaction (CALI) on our table cards.

Reference: Topo-RAG, arXiv 2601.10215. Each table cell is serialized with its column header and
row label ("[COL: x] [ROW: y] [VAL: z]") and keeps its own vector; a query is scored against a
row by, for every query token, taking the best-matching cell in that row and summing:

    S(row) = sum_t max_{c in row} (q_t . v_c)

That is compared with (a) the current cross-encoder ranking (read from qa2 results) and
(b) a single-vector cell baseline (cosine of the query vector with the best cell).

Nothing is written to the database; this only decides whether CALI is worth indexing.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/table/cali_pilot.py
"""
import json
import sys
from collections import OrderedDict
from pathlib import Path

import numpy as np

ROOT = Path(".")
sys.path.insert(0, str(ROOT / "scripts/step2"))
from kb_common import Embedder  # noqa: E402


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def cell_texts(card):
    headers = card.get("headers") or []
    cells = card.get("cells") or []
    row_label = cells[0] if cells else ""
    out = []
    for j, val in enumerate(cells):
        col = headers[j] if j < len(headers) else ""
        # a few cells are whole sentences or LaTeX; cap them like the paper's cell pruning
        out.append(("[COL: %s] [ROW: %s] [VAL: %s]" % (col, row_label, val))[:800])
    return out


def main():
    cards = read_jsonl(ROOT / "kg/cards_table.jsonl")
    rows = OrderedDict()
    texts, owner = [], []
    for c in cards:
        rows[c["card_id"]] = c
        for t in cell_texts(c):
            texts.append(t)
            owner.append(c["card_id"])
    owner = np.array(owner)
    print("rows %d, cells %d" % (len(rows), len(texts)))

    cfg = json.loads((ROOT / "scripts/step2/step2_config_v3.json").read_text(encoding="utf-8"))
    emb = Embedder(cfg["embedding"], ROOT)
    cell_vecs = emb.documents(texts, max_tokens=512)
    print("cell vectors", cell_vecs.shape)
    # faithful-ish late interaction: keep every cell's token vectors, same encoder for query
    cell_tok = emb.token_embeddings(texts, max_tokens=512)
    row_tok = {}
    for cid, vec in zip(owner, cell_tok):
        row_tok.setdefault(cid, []).append(vec)
    row_tok = {cid: np.concatenate(v, axis=0) for cid, v in row_tok.items()}
    print("row token matrices", len(row_tok), "avg tokens %.1f" % (sum(len(v) for v in row_tok.values()) / len(row_tok)))

    ce = json.loads((ROOT / "qa2/results_dev_crossencoder.json").read_text(encoding="utf-8"))
    ce_rank = {it["item_id"]: (it["top"].index(it["expected"]) + 1 if it["expected"] in it["top"] else None)
               for it in ce["items"]}
    items = [i for i in read_jsonl(ROOT / "qa2/items.jsonl")
             if i["type"] == "table_value" and i["split"] == "dev"]
    print("table_value dev items", len(items))

    stats = {"ce": [0, 0], "cali": [0, 0], "cell_dense": [0, 0], "cali_tok": [0, 0],
             "rrf_tok": [0, 0], "rrf_dense": [0, 0]}

    def rrf(lists, k=60):
        sc = {}
        for lst in lists:
            for r, cid in enumerate(lst[:10], start=1):
                sc[cid] = sc.get(cid, 0.0) + 1.0 / (k + r)
        return [c for c, _ in sorted(sc.items(), key=lambda kv: (-kv[1], kv[0]))]
    detail = []
    for it in items:
        q = it["question"]
        expected = it["expected"]["card_id"]
        qv = emb.queries([q])[0]
        qt = emb.token_embeddings([q])[0]
        # dense: one query vector against each cell, best cell per row
        dense_cell = cell_vecs @ qv
        # CALI: for every query token, best cell in the row; sum over tokens
        sim = qt @ cell_vecs.T                      # tokens x cells
        best = np.full(len(rows), -1e9, dtype=np.float32)
        row_index = {cid: i for i, cid in enumerate(rows)}
        # aggregate per row: max over that row's cells for each token, then sum
        tok_best = np.full((sim.shape[0], len(rows)), -1e9, dtype=np.float32)
        for j, cid in enumerate(owner):
            ri = row_index[cid]
            np.maximum(tok_best[:, ri], sim[:, j], out=tok_best[:, ri])
        cali = tok_best.sum(axis=0)
        row_dense = np.full(len(rows), -1e9, dtype=np.float32)
        for j, cid in enumerate(owner):
            ri = row_index[cid]
            row_dense[ri] = max(row_dense[ri], dense_cell[j])
        # query token vs each row's cell-token matryoshka (same encoder on both sides)
        ids = list(rows)
        tok_scores = np.array([float((qt @ row_tok[cid].T).max(axis=1).sum()) for cid in ids])
        calc_tok_order = [ids[i] for i in np.argsort(-tok_scores)]
        cali_order = [ids[i] for i in np.argsort(-cali)]
        dense_order = [ids[i] for i in np.argsort(-row_dense)]
        cr = ce_rank.get(it["item_id"])
        kr = cali_order.index(expected) + 1 if expected in cali_order[:10] else None
        dr = dense_order.index(expected) + 1 if expected in dense_order[:10] else None
        tr = calc_tok_order.index(expected) + 1 if expected in calc_tok_order[:10] else None
        stats["ce"][0] += bool(cr and cr <= 5); stats["ce"][1] += bool(cr and cr <= 10)
        stats["cali"][0] += bool(kr and kr <= 5); stats["cali"][1] += bool(kr and kr <= 10)
        stats["cell_dense"][0] += bool(dr and dr <= 5); stats["cell_dense"][1] += bool(dr and dr <= 10)
        stats["cali_tok"][0] += bool(tr and tr <= 5); stats["cali_tok"][1] += bool(tr and tr <= 10)
        ce_top = next((x["top"] for x in ce["items"] if x["item_id"] == it["item_id"]), [])
        fr_tok = rrf([ce_top, calc_tok_order])
        fr_dense = rrf([ce_top, dense_order])
        rr1 = fr_tok.index(expected) + 1 if expected in fr_tok[:10] else None
        rr2 = fr_dense.index(expected) + 1 if expected in fr_dense[:10] else None
        stats["rrf_tok"][0] += bool(rr1 and rr1 <= 5); stats["rrf_tok"][1] += bool(rr1 and rr1 <= 10)
        stats["rrf_dense"][0] += bool(rr2 and rr2 <= 5); stats["rrf_dense"][1] += bool(rr2 and rr2 <= 10)
        detail.append({"item_id": it["item_id"], "ce": cr, "cali": kr, "cell_dense": dr,
                       "cali_tok": tr, "rrf_tok": rr1, "rrf_dense": rr2})
        if (not cr or cr > 5) and kr and kr <= 5:
            print("recovered by CALI:", it["item_id"], "ce=%s cali=%s" % (cr, kr))

    n = len(items)
    for k, (h5, h10) in stats.items():
        print("%-10s Hit@5 %d/%d (%.1f%%)  Hit@10 %d/%d (%.1f%%)"
              % (k, h5, n, 100.0 * h5 / n, h10, n, 100.0 * h10 / n))
    out = ROOT / "qa2/cali_pilot_dev.json"
    out.write_text(json.dumps({"n": n, "stats": stats, "items": detail}, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    print("written", out)


if __name__ == "__main__":
    main()
