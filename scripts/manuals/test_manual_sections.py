"""Offline test: can the fetched manual sections answer real keyword questions?

This is the W6.1 acceptance test. It does not touch the paper KB, the database or the API:

  1. load sections.jsonl from one or more manual directories;
  2. index them with the production BM25 parameters and the production embedding model
     (same config as step2_config_v3.json), one document per keyword section;
  3. run the questions in test_questions.jsonl through bm25 / vector / hybrid(RRF);
  4. report Hit@1, Hit@3 and whether the top hit actually states the expected fact.

Long sections (the VASP KPOINTS file page is ~32k chars) are split into 1200-char windows
for the embedding leg only; a section's vector score is its best window. BM25 sees the whole
section. Whether production should do that split is a design question for W6.2, not decided
here.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/test_manual_sections.py \
        --config scripts/step2/step2_config_v3.json \
        --sections 文献库/软件手册/cp2k/2023.1/sections.jsonl \
                   文献库/软件手册/vasp/wiki/sections.jsonl \
        --questions 文献库/软件手册/test_sets/test_questions.jsonl \
        --out 文献库/软件手册/test_sets/test_results.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(".")
sys.path.insert(0, str(ROOT / "scripts/step2"))
from kb_common import BM25, Embedder, bm25_tokens  # noqa: E402

WINDOW = 1200
NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def windows(text, size=WINDOW):
    out, buf = [], ""
    for line in text.splitlines():
        if len(buf) + len(line) + 1 > size and buf:
            out.append(buf)
            buf = ""
        buf += line + "\n"
    if buf.strip():
        out.append(buf)
    return out or [text]


def doc_text(s):
    return " ".join([s["keyword"], " > ".join(s.get("section_path") or []), s["text"]])


def same_number(x, y):
    try:
        return abs(float(x) - float(y)) <= max(1e-12, 1e-6 * max(abs(float(x)), abs(float(y))))
    except ValueError:
        return x == y


def fact_hit(text, expected):
    """True if the expected fact is stated: numeric values compare numerically (280 vs
    2.8E+002), everything else is a case-insensitive substring test."""
    if expected is None:
        return None
    exp_nums = NUM.findall(expected)
    if exp_nums and expected.strip() == exp_nums[0]:
        return any(same_number(n, exp_nums[0]) for n in NUM.findall(text))
    return expected.lower() in text.lower()


def rrf(lists, k=60):
    scores = {}
    for name, ranked in lists.items():
        for rank, sid in enumerate(ranked, start=1):
            scores.setdefault(sid, {"score": 0.0, "ranks": {}})
            scores[sid]["score"] += 1.0 / (k + rank)
            scores[sid]["ranks"][name] = rank
    return sorted(scores.items(), key=lambda kv: (-kv[1]["score"], kv[0]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="scripts/step2/step2_config_v3.json")
    ap.add_argument("--sections", nargs="+", required=True)
    ap.add_argument("--questions", required=True)
    ap.add_argument("--out", default="")
    ap.add_argument("--topk", type=int, default=3)
    a = ap.parse_args()

    cfg = json.loads((ROOT / a.config).read_text(encoding="utf-8"))
    rcfg = cfg["retrieval"]
    sections = []
    for f in a.sections:
        sections.extend(read_jsonl(f))
    by_id = {s["section_id"]: s for s in sections}
    print("sections: %d (CP2K %d, VASP %d)" % (
        len(sections), sum(1 for s in sections if s["software"] == "CP2K"),
        sum(1 for s in sections if s["software"] == "VASP")))

    docs = [doc_text(s) for s in sections]
    bcfg = cfg.get("bm25") or {}
    bm25 = BM25(bcfg.get("k1", 0.9), bcfg.get("b", 0.4),
                doc_tokens=[bm25_tokens(d) for d in docs])
    print("bm25: avgdl=%.1f tokens" % bm25.avgdl)

    emb = Embedder(cfg["embedding"], ROOT)
    win_texts, win_owner = [], []
    for i, s in enumerate(sections):
        for w in windows(s["text"]):
            win_texts.append(s["keyword"] + "\n" + w)
            win_owner.append(i)
    vecs = emb.documents(win_texts, max_tokens=512)
    print("vectors: %d windows for %d sections (%d-d)" % (len(win_texts), len(sections), vecs.shape[1]))

    questions = read_jsonl(a.questions)
    rows = []
    for q in questions:
        qt = bm25_tokens(q["query"])
        b_scores = bm25.scores(qt)
        b_order = [sections[i]["section_id"] for i in np.argsort(-b_scores)]
        qv = emb.queries([q["query"]])[0]
        w_scores = vecs @ qv
        best = {}
        for j, owner in enumerate(win_owner):
            sid = sections[owner]["section_id"]
            best[sid] = max(best.get(sid, -1.0), float(w_scores[j]))
        v_order = [sid for sid, _ in sorted(best.items(), key=lambda kv: (-kv[1], kv[0]))]
        fused = rrf({"bm25": b_order[:20], "vector": v_order[:20]}, k=rcfg.get("rrf_k", 60))
        h_order = [sid for sid, _ in fused]
        arms = {"bm25": b_order, "vector": v_order, "hybrid": h_order}
        row = {"qid": q["qid"], "query": q["query"], "software": q["software"],
               "expected": q["expected_section"], "expected_fact": q.get("expected_fact"),
               "arms": {}, "top1_text": by_id[h_order[0]]["text"]}
        for name, order in arms.items():
            rank = order.index(q["expected_section"]) + 1 if q["expected_section"] in order else None
            row["arms"][name] = {"rank": rank,
                                 "hit1": rank == 1, "hit3": bool(rank and rank <= 3),
                                 "top1": order[0]}
        top1 = by_id[h_order[0]]
        row["fact_in_top1"] = fact_hit(top1["text"] + " " + (top1.get("default_value") or ""),
                                       q.get("expected_fact"))
        row["fact_in_top3"] = any(fact_hit(by_id[s]["text"] + " " + (by_id[s].get("default_value") or ""),
                                          q.get("expected_fact")) for s in h_order[:3])
        rows.append(row)
        print("%-8s %-30s bm25=%-4s vec=%-4s hyb=%-4s fact@1=%-5s %s" % (
            q["qid"], q["expected_section"][-30:],
            row["arms"]["bm25"]["rank"], row["arms"]["vector"]["rank"],
            row["arms"]["hybrid"]["rank"], row["fact_in_top1"],
            "" if row["arms"]["hybrid"]["hit1"] else "top1=" + h_order[0]))

    summary = {}
    for name in ("bm25", "vector", "hybrid"):
        n = len(rows)
        summary[name] = {"hit1": sum(r["arms"][name]["hit1"] for r in rows) / n,
                         "hit3": sum(r["arms"][name]["hit3"] for r in rows) / n}
    summary["fact_in_top1"] = sum(bool(r["fact_in_top1"]) for r in rows) / len(rows)
    summary["fact_in_top3"] = sum(bool(r["fact_in_top3"]) for r in rows) / len(rows)
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    result = {"sections": len(sections), "questions": len(rows), "summary": summary, "rows": rows}
    if a.out:
        Path(a.out).write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print("written", a.out)


if __name__ == "__main__":
    main()
