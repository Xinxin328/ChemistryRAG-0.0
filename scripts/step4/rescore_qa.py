"""Re-score stored QA answers without calling the model again.

The first pass mis-scored answers written with LaTeX (`5 \\times 10^9`), thousands separators
(`248,439`) and scientific notation (`1.5e-9`). This script normalises those forms and
recomputes the numeric verdicts from step4/logs/qa_runs_<split>.jsonl.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/rescore_qa.py . --split dev
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def normalise(text):
    t = text or ""
    t = (t.replace("\\times", "×").replace("\\cdot", "×").replace("\\,", " ")
           .replace("\\mathrm", "").replace("\\varepsilon", "e").replace("{", "").replace("}", ""))
    t = t.replace("−", "-").replace("–", "-").replace("²", "2").replace("³", "3").replace("⁻", "-")
    t = re.sub(r"(?<=\d),(?=\d{3}(\D|$))", "", t)          # 248,439 -> 248439
    t = re.sub(r"\s*\^\s*", "^", t)
    return t


def numbers_in(text):
    t = normalise(text)
    out = []
    for m in re.finditer(r"(-?\d+(?:\.\d+)?)\s*[×x]\s*10\^?(-?\d+)", t):
        out.append(float(m.group(1)) * (10 ** int(m.group(2))))
    for m in re.finditer(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?", t):
        try:
            out.append(float(m.group(0)))
        except ValueError:
            pass
    return out


CN_UNITS = {"atom": "原子", "atoms": "原子", "ev": "电子伏", "k": "开尔文", "å": "埃",
            "nm": "纳米", "fs": "飞秒", "ps": "皮秒", "ns": "纳秒", "μs": "微秒"}


def score_numeric(item, answer):
    val = item["answer"]["value"]
    tol = (item["answer"].get("tolerance") or {}).get("value", 0.01)
    got = numbers_in(answer)
    hit = any(abs(x - val) <= abs(val) * tol + 1e-12 for x in got)
    unit = (item["answer"].get("unit") or "").strip()
    unit_ok = True
    if hit and unit.lower() not in ("dimensionless", "1", "-", "none"):
        core = re.split(r"[\s/]", unit)[0].rstrip("0123456789-")
        norm = normalise(answer).lower()
        unit_ok = (core.lower() in norm) or (CN_UNITS.get(core.lower(), "") in answer) if core else True
    return ("correct" if hit and unit_ok else "partial" if hit else "wrong"), got[:6]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--split", default="dev")
    a = ap.parse_args()
    items = {r["qa_id"]: r for r in read_jsonl(ROOT / "step4/qa/qa_items.jsonl")}
    log_path = ROOT / ("step4/logs/qa_runs_%s_k5.jsonl" % a.split)
    if not log_path.is_file():
        log_path = ROOT / ("step4/logs/qa_runs_%s.jsonl" % a.split)
    runs = read_jsonl(log_path)
    changed = 0
    for r in runs:
        if r["qa_type"] != "numeric" or r["refused"]:
            continue
        verdict, detail = score_numeric(items[r["qa_id"]], r["answer"] or "")
        if verdict != r["verdict"]:
            changed += 1
            print(r["qa_id"], r["verdict"], "->", verdict, "|", (r["answer"] or "")[:80])
        r["verdict"], r["detail"] = verdict, detail
    log_path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in runs), encoding="utf-8")
    summary = {"split": a.split, "n": len(runs)}
    for t in ("numeric", "factual", "no_answer"):
        sub = [r for r in runs if r["qa_type"] == t]
        summary[t] = {"n": len(sub), "verdicts": dict(Counter(r["verdict"] for r in sub))}
    (ROOT / ("step4/qa/results_%s.json" % a.split)).write_text(
        json.dumps({"summary": summary, "items": runs}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print("changed", changed)
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
