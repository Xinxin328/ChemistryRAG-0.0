"""Run the QA evaluation set end to end and score it.

numeric items are scored by value within tolerance (+ unit presence); factual items by a
judge that only sees the reference answer; no_answer items by whether the system refused.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/run_qa_eval.py . --split dev
Writes step4/qa/results_<split>.json and step4/logs/qa_runs_<split>.jsonl.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(".")
NUM = re.compile(r"[-−]?\d+(?:\.\d+)?(?:[eE×xX]?10\^?[-−]?\d+|e[-+]?\d+)?")

JUDGE = (
    "你是评分器。给定问题、参考答案、候选答案，判断候选答案是否正确。只输出 JSON："
    "{\"verdict\": \"correct|partial|wrong\", \"reason\": \"一句话\"}。"
    "只依据参考答案判断，不要用你自己的知识补充。"
)


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def parse_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except ValueError:
            pass
    v = re.search(r"correct|partial|wrong", text.lower())
    return {"verdict": v.group(0) if v else "unparseable", "reason": text[:60]}


def numbers_in(text):
    out = []
    for tok in NUM.findall(text):
        t = tok.replace("−", "-")
        try:
            if "10^" in t or "x10" in t.lower() or "×10" in t:
                out.append(float(re.sub(r"[^0-9eE+.\-]", "", t.split("10")[0] or "1") or 1) *
                           (10 ** int(re.search(r"10[\^]?([-+]?\d+)", t).group(1))))
            else:
                out.append(float(t))
        except (ValueError, AttributeError):
            continue
    return out


def score_numeric(item, answer):
    val = item["answer"]["value"]
    tol = (item["answer"].get("tolerance") or {}).get("value", 0.01)
    got = numbers_in(answer)
    hit = any(abs(x - val) <= abs(val) * tol + 1e-12 for x in got)
    unit_ok = True
    unit = (item["answer"].get("unit") or "").strip()
    if hit and unit:
        core = re.split(r"[\s/]", unit)[0].rstrip("0123456789-")
        unit_ok = (core.lower() in answer.lower()) if core else True
    return ("correct" if hit and unit_ok else "partial" if hit else "wrong"), got[:6]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--split", default="dev")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--type", default="")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/step2"))
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import pipeline as P
    import generate as G

    env = G.load_env()
    kb, cfg = P.load_kb("scripts/step2/step2_config_v3.json", "step2/kb_v2")
    items = [r for r in read_jsonl(ROOT / "step4/qa/qa_items.jsonl") if r["split"] == a.split]
    if a.type:
        items = [r for r in items if r["qa_type"] == a.type]

    rows = []
    log = ROOT / ("step4/logs/qa_runs_%s_k%d%s.jsonl" % (a.split, a.k, ("_" + a.type) if a.type else ""))
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("w", encoding="utf-8") as fh:
        for it in items:
            res = kb.search(it["question"], mode="hybrid", k=a.k)
            pkg = P.assemble(kb, res["results"])
            rule = P.refusal_decision(it["question"], pkg)
            suff = None
            if not rule["refuse"]:
                suff = G.sufficiency(env, it["question"], pkg)
            refused = rule["refuse"] or (suff is not None and suff.get("sufficient") is False)
            answer = None if refused else G.answer(env, it["question"], pkg)["text"]

            verdict, detail = None, None
            if it["qa_type"] == "no_answer":
                verdict = "correct" if refused else "wrong"
            elif refused:
                verdict, detail = "wrong", "refused"
            elif it["qa_type"] == "numeric":
                verdict, detail = score_numeric(it, answer or "")
            else:
                out = G._post(env, [{"role": "system", "content": JUDGE},
                                    {"role": "user", "content": "问题：%s\n\n参考答案：%s\n\n候选答案：%s"
                                     % (it["question"], it["reference"], answer)}], max_tokens=800)
                obj = parse_json(out["text"])
                verdict, detail = obj.get("verdict"), obj.get("reason")
            row = {"qa_id": it["qa_id"], "qa_type": it["qa_type"], "doc_ids": it["doc_ids"],
                   "question": it["question"], "verdict": verdict, "detail": detail,
                   "refused": refused, "refusal_reason": rule.get("reason") or (suff or {}).get("reason"),
                   "answer": answer, "n_evidence": len(pkg)}
            rows.append(row)
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(it["qa_id"], it["qa_type"], verdict)

    summary = {"split": a.split, "n": len(rows)}
    for t in ("numeric", "factual", "no_answer"):
        sub = [r for r in rows if r["qa_type"] == t]
        summary[t] = {"n": len(sub), "verdicts": dict(Counter(r["verdict"] for r in sub))}
    out = ROOT / ("step4/qa/results_%s_k%d%s.json" % (a.split, a.k, ("_" + a.type) if a.type else ""))
    out.write_text(json.dumps({"summary": summary, "items": rows}, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
