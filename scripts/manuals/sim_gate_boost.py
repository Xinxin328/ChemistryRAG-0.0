"""Feasibility simulation: payload exact-match gate and rule boost on top of the cross-encoder.

No schema change and no reindex: candidates come from the current card/chunk retrieval, the
cross-encoder scores them as in production, and the two rules are applied in memory.

  gate   drop manual_section cards unless the question names their keyword verbatim
  boost  add a fixed score to the matching cards instead of dropping the rest

Questions: the 14 manual questions and the first N dev paper questions.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/sim_gate_boost.py \
        --questions 文献库/软件手册/test_sets/test_questions.jsonl --paper-limit 20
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


def keyword_map():
    out = {}
    for f in ("文献库/软件手册/cp2k/2023.1/sections.jsonl",
              "文献库/软件手册/vasp/wiki/sections.jsonl"):
        for s in read_jsonl(f):
            out[s["cite_id"]] = s["keyword"]
    return out


def mentions(query, kw):
    return bool(re.search(r"(?<![A-Za-z0-9])" + re.escape(kw) + r"(?![A-Za-z0-9])", query, re.I))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", default="文献库/软件手册/test_sets/test_questions.jsonl")
    ap.add_argument("--paper-questions", default="step3/questions.jsonl")
    ap.add_argument("--paper-limit", type=int, default=20)
    ap.add_argument("--candidates", type=int, default=40)
    ap.add_argument("--k", type=int, default=5)
    a = ap.parse_args()

    sys.path.insert(0, str(ROOT / "scripts/db"))
    from retrieval_service import RetrievalService
    svc = RetrievalService()
    kw_of = keyword_map()

    def ranked(query):
        res = svc.kb.search(query, mode="hybrid", k=a.candidates)
        cands = res["results"]
        if not cands:
            return [], []
        texts = [c.get("text") or "" for c in cands]
        scores = list(svc.ce.score(query, texts))
        matched = {cid for cid, kw in kw_of.items() if mentions(query, kw)}
        return cands, list(zip(cands, scores)), matched

    def order(pairs):
        return [c.get("card_id") or c.get("chunk_id")
                for c, _ in sorted(pairs, key=lambda x: -x[1])]

    INTENT = ("默认", "缺省", "单位", "手册", "怎么写", "如何写", "怎么设置", "如何设置",
              "keyword", "default", "manual", "input file", "incar")
    def intent(query):
        ql = query.lower()
        return any(w in ql for w in INTENT)

    def software_of(card_id, query):
        # manual card ids start with cp2k_/vasp_; a question naming one software should not
        # receive the other software's cards
        ql = query.lower()
        if card_id.startswith("cp2k_") and "cp2k" in ql:
            return True
        if card_id.startswith("vasp_") and "vasp" in ql:
            return True
        return not ("cp2k" in ql or "vasp" in ql)

    def keep(card_id, query, matched):
        if card_id not in kw_of:
            return True
        if card_id in matched:
            return True
        if matched:
            return False          # a keyword was named: other manual cards are noise
        if not intent(query):
            return False
        return software_of(card_id, query)

    manual_qs = read_jsonl(a.questions)
    variants = ["baseline", "gate", "gate_i", "gate_s", "boost1", "gs_b1",
                "route", "route_b1"]
    stats = {v: {"h1": 0, "h3": 0, "n": 0} for v in variants}
    detail = []
    for q in manual_qs:
        want = re.sub(r"[^A-Za-z0-9_]", "_", q["expected_section"])
        cands, pairs, matched = ranked(q["query"])
        if not pairs:
            continue
        base = order(pairs)
        # gate: drop manual cards that are neither named nor asked for in manual terms
        gated = order([(c, s) for c, s in pairs
                       if not (c.get("card_id") in kw_of and c["card_id"] not in matched)])
        gated_i = order([(c, s) for c, s in pairs
                         if not (c.get("card_id") in kw_of and c["card_id"] not in matched
                                 and not intent(q["query"]))])
        row = {"qid": q["qid"], "baseline": base.index(want) + 1 if want in base else None,
               "gate": gated.index(want) + 1 if want in gated else None,
               "gate_i": gated_i.index(want) + 1 if want in gated_i else None,
               "matched": sorted(matched), "intent": intent(q["query"])}
        gs = order([(c, s) for c, s in pairs
                    if keep(c.get("card_id"), q["query"], matched)])
        row["gate_s"] = gs.index(want) + 1 if want in gs else None
        # structural route: manual intent + a named keyword -> manuals decide, papers are noise
        if matched:
            route_pairs = [(c, s) for c, s in pairs if c.get("card_id") in matched]
        else:
            route_pairs = [(c, s) for c, s in pairs if keep(c.get("card_id"), q["query"], matched)]
        route = order(route_pairs)
        row["route"] = route.index(want) + 1 if want in route else None
        route_b = order([(c, s + (1.0 if c.get("card_id") in matched else 0.0)) for c, s in route_pairs])
        row["route_b1"] = route_b.index(want) + 1 if want in route_b else None
        for w in (0.5, 1.0, 2.0):
            gi = order([(c, s + (w if c.get("card_id") in matched else 0.0)) for c, s in pairs
                        if not (c.get("card_id") in kw_of and c["card_id"] not in matched
                                and not intent(q["query"]))])
            row["gi_b%s" % w] = gi.index(want) + 1 if want in gi else None
            gsb = order([(c, s + (w if c.get("card_id") in matched else 0.0)) for c, s in pairs
                         if keep(c.get("card_id"), q["query"], matched)])
            row["gs_b%s" % w] = gsb.index(want) + 1 if want in gsb else None
            boosted = order([(c, s + (w if c.get("card_id") in matched else 0.0))
                             for c, s in pairs])
            row["boost%s" % w] = boosted.index(want) + 1 if want in boosted else None
        detail.append(row)
        for v, key in (("baseline", "baseline"), ("gate", "gate"), ("gate_i", "gate_i"),
                       ("boost1", "boost1.0"), ("gate_s", "gate_s"),
                       ("gs_b1", "gs_b1.0"), ("route", "route"), ("route_b1", "route_b1")):
            r = row[key]
            stats[v]["n"] += 1
            stats[v]["h1"] += r == 1
            stats[v]["h3"] += bool(r and r <= 3)
        print("%-8s base=%-4s gate=%-4s gate_i=%-4s b0.5=%-4s b1=%-4s b2=%-4s matched=%d intent=%s" % (
            row["qid"], row["baseline"], row["gate"], row["gate_i"], row["boost0.5"],
            row["boost1.0"], row["boost2.0"], len(matched), row["intent"]))

    print("\nmanual questions")
    for v in variants:
        s = stats[v]
        print("  %-9s Hit@1 %.3f  Hit@3 %.3f" % (v, s["h1"] / s["n"], s["h3"] / s["n"]))

    paper = [q for q in read_jsonl(a.paper_questions) if q.get("split") == "dev"][:a.paper_limit]
    leak_base = leak_gate = leak_gi = 0
    leak_base_1 = leak_gate_1 = leak_gi_1 = 0
    leak_route = leak_route_1 = 0
    for q in paper:
        cands, pairs, matched = ranked(q["question"])
        if not pairs:
            continue
        top = order(pairs)[:a.k]
        gated = order([(c, s) for c, s in pairs
                       if not (c.get("card_id") in kw_of and c["card_id"] not in matched)])[:a.k]
        man_base = [i for i in top if i in kw_of]
        man_gate = [i for i in gated if i in kw_of]
        gated_i = order([(c, s) for c, s in pairs
                         if keep(c.get("card_id"), q["question"], matched)])[:a.k]
        man_gi = [i for i in gated_i if i in kw_of]
        rp = ([(c, s) for c, s in pairs if c.get("card_id") in matched]
              if matched else [(c, s) for c, s in pairs if keep(c.get("card_id"), q["question"], matched)])
        leak_base += bool(man_base)
        leak_gate += bool(man_gate)
        leak_gi += bool(man_gi)
        leak_base_1 += len(man_base)
        leak_gate_1 += len(man_gate)
        leak_gi_1 += len(man_gi)
        top_route = order(rp)[:a.k]
        mr = [i for i in top_route if i in kw_of]
        leak_route += bool(mr)
        leak_route_1 += len(mr)
    print("\npaper questions (%d): with a manual card in top-%d" % (len(paper), a.k))
    print("  baseline %.0f%%, gate %.0f%%, gate_i %.0f%%" % (
        100.0 * leak_base / len(paper), 100.0 * leak_gate / len(paper), 100.0 * leak_gi / len(paper)))
    print("  manual items: baseline %d, gate %d, gate_i %d" % (leak_base_1, leak_gate_1, leak_gi_1))
    print("  route variant: %.0f%%, items %d" % (100.0 * leak_route / len(paper), leak_route_1))
    print(json.dumps({"manual": detail}, ensure_ascii=False))


if __name__ == "__main__":
    main()
