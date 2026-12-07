"""Evaluate the `absent` items: does the system refuse when the corpus lacks the answer?

Eleven qa2 items were written as "the paper does not state this". Two of them are software-
manual questions (CP2K FORCE_EVAL, VASP ISMEAR); those became answerable when the manual
layer was added, so they are reported separately instead of counting as refusal failures.

For every item: retrieval -> sufficiency self-check -> answer. Classification:
  refused                 self-check said insufficient (desired for genuinely absent items)
  answered_by_manual      manual evidence exists and an answer was produced (expected now)
  answered_without_support no manual evidence, self-check passed -> risk of fabrication

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_absent.py --split all
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="all", choices=["all", "dev", "test"])
    ap.add_argument("--out", default="qa2/results_absent.json")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/db"))
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    from retrieval_service import RetrievalService
    import generate as genmod

    svc, env = RetrievalService(), genmod.load_env()
    items = [i for i in read_jsonl(ROOT / "qa2/items.jsonl") if i["type"] == "absent"]
    if a.split != "all":
        items = [i for i in items if i["split"] == a.split]

    rows, counts = [], Counter()
    for it in items:
        res = svc.search(it["question"], k=5)
        package = res["results"]
        has_manual = any(c.get("kind") == "manual_section" for c in package)
        suff = genmod.sufficiency(env, it["question"], package)
        if suff.get("sufficient") is False:
            verdict, answer = "refused", None
        else:
            out = genmod.answer(env, it["question"], package)
            answer = out["text"]
            verdict = "answered_by_manual" if has_manual else "answered_without_support"
        counts[verdict] += 1
        rows.append({"item_id": it["item_id"], "split": it["split"],
                     "question": it["question"], "verdict": verdict,
                     "has_manual": has_manual, "route": (res.get("route") or {}).get("mode"),
                     "sufficiency": suff.get("sufficient"),
                     "reason": suff.get("reason"), "answer": answer})
        print("%-9s %-6s %-24s route=%-14s %s" % (it["item_id"], it["split"], verdict,
                                                  (res.get("route") or {}).get("mode"),
                                                  it["question"][:50]))

    summary = {"n": len(items), "split": a.split, "verdicts": dict(counts)}
    print(json.dumps(summary, ensure_ascii=False))
    Path(a.out).write_text(json.dumps({"summary": summary, "items": rows},
                                      ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("written", a.out)


if __name__ == "__main__":
    main()
