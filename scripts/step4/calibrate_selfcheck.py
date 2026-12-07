"""Calibrate the refusal decision on the dev split.

Refusal is decided by the generation model's evidence-sufficiency self-check (plan 4B.4),
not by retrieval scores. This script runs only that check over the dev questions, for
several prompt variants, and reports both error types separately:

  * 该拒未拒 : no_answer question judged sufficient
  * 不该拒却拒 : answerable (or partial) question judged insufficient

Usage:  .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/calibrate_selfcheck.py .
Writes step4/logs/selfcheck_calibration.json.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(".")
K = 5

VARIANTS = {
    "strict": (
        "判断给定证据是否足以回答用户问题。只输出 JSON："
        "{\"sufficient\": true/false, \"reason\": \"一句话\"}。"
        "以下情况判为不足：问题要求的数据/公式/表格不在证据中；问题要求软件手册或输入文件写法；"
        "证据只是提到相关主题但没有给出答案。"
    ),
    "balanced": (
        "判断给定证据是否足以回答用户问题。只输出 JSON："
        "{\"sufficient\": true/false, \"reason\": \"一句话\"}。"
        "只要证据中包含回答问题所需的关键事实（数值、条件、软件名、机制），就判为充分——"
        "不要求证据完整涵盖问题的每一部分，也不要求它逐字写出结论。"
        "只有以下情况判为不足：证据完全不涉及该问题；所需的关键数据只存在于未入库的公式或表格中；"
        "问题问的是软件手册/输入文件写法而语料中没有手册。"
        "若证据只支持部分内容，判为充分，并在 reason 里写明哪部分没有被证据覆盖。"
    ),
    "balanced_plus_software": (
        "判断给定证据是否足以回答用户问题。只输出 JSON："
        "{\"sufficient\": true/false, \"reason\": \"一句话\"}。"
        "证据包含关键事实即判充分，包括只支持部分内容的情形（在 reason 中注明未覆盖部分）。"
        "判为不足的情形仅限：证据完全不涉及问题；关键数据只在未入库的公式/表格里；"
        "问题明确要求软件手册或输入文件的写法。"
        "注意：如果问题问的是某篇论文使用了什么软件/版本/设置，而证据给出了这些信息，判充分。"
    ),
}


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            obj = json.loads(m.group(0))
            return bool(obj.get("sufficient")), str(obj.get("reason", ""))
        except ValueError:
            pass
    return None, "unparseable"


def main():
    sys.path.insert(0, str(ROOT / "scripts/step2"))
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import pipeline as P
    import generate as G

    kb, cfg = P.load_kb("scripts/step2/step2_config_v3.json", "step2/kb_v2")
    env = G.load_env()
    qs = [q for q in read_jsonl(ROOT / "step3/questions.jsonl") if q["split"] == "dev"]

    out = {"retrieval": "kb_v2 + delivery config", "model": env["STEP4_MODEL"], "variants": {}}
    print("%-24s %-14s %-18s" % ("variant", "no_answer拒", "answerable误拒"))
    for name, system in VARIANTS.items():
        rows = []
        for q in qs:
            if q["answerability"] == "no_answer" and q["question_type"] == "no_answer" \
                    and any(h in q["question"].lower() for h in P.MANUAL_HINTS):
                rows.append({"question_id": q["question_id"], "answerability": q["answerability"],
                             "sufficient": False, "reason": "question_type rule (no model call)"})
                continue
            res = kb.search(q["question"], mode="hybrid", k=K)
            pkg = P.assemble(kb, res["results"])
            r = G._post(env, [{"role": "system", "content": system},
                              {"role": "user", "content": "问题：%s\n\n证据：\n%s"
                               % (q["question"], G.evidence_block(pkg))}], max_tokens=800)
            suff, reason = parse(r["text"])
            rows.append({"question_id": q["question_id"], "answerability": q["answerability"],
                         "sufficient": suff, "reason": reason})
        miss = sum(1 for r in rows if r["answerability"] == "no_answer" and r["sufficient"] is not False)
        false_ref = sum(1 for r in rows if r["answerability"] in ("answerable", "partial")
                        and r["sufficient"] is False)
        n_noa = sum(1 for r in rows if r["answerability"] == "no_answer")
        n_ans = sum(1 for r in rows if r["answerability"] in ("answerable", "partial"))
        out["variants"][name] = {"missed_refusals": miss, "n_no_answer": n_noa,
                                 "false_refusals": false_ref, "n_answerable": n_ans, "rows": rows}
        print("%-24s %d/%-12d %d/%-16d" % (name, n_noa - miss, n_noa, false_ref, n_ans))

    (ROOT / "step4/logs").mkdir(parents=True, exist_ok=True)
    (ROOT / "step4/logs/selfcheck_calibration.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("\nwrote step4/logs/selfcheck_calibration.json")


if __name__ == "__main__":
    main()
