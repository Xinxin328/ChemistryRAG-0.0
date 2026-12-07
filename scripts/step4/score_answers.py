"""Step 4C: score answers against the reference points, for both reporting lines.

  line 2 (given evidence): step4/logs/given_evidence_runs.jsonl
  line 3 (end to end):     step4/logs/pipeline_runs.jsonl (latest run per question)

The judge is the same model family and is therefore an AI draft, not human review; the
result is labelled as such. It only compares the answer with the reference points, it is
not asked whether the answer is true in general.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/score_answers.py .
Writes step4/logs/answer_scores.json and prints a summary table.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")

JUDGE = (
    "你是一个评分器。给定问题、参考答案要点、候选答案，判断候选答案覆盖了多少要点。"
    "只依据参考答案要点判断，不要用你自己的知识补充。只输出 JSON："
    "{\"verdict\": \"correct|partial|wrong\", \"covered\": [被覆盖要点的序号], "
    "\"unsupported_claims\": [候选答案中没有参考依据的事实性断言的简短描述], \"reason\": \"一句话\"}。"
    "correct = 覆盖全部要点且没有与要点矛盾的陈述；partial = 覆盖部分要点；wrong = 没有覆盖或与要点矛盾。"
)


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return {"verdict": "unparseable", "covered": [], "unsupported_claims": [], "reason": text[:80]}
    try:
        return json.loads(m.group(0))
    except ValueError:
        return {"verdict": "unparseable", "covered": [], "unsupported_claims": [], "reason": text[:80]}


def judge(gen, env, question, points, answer):
    pts = "\n".join("%d. %s" % (i + 1, p) for i, p in enumerate(points))
    user = "问题：%s\n\n参考答案要点：\n%s\n\n候选答案：\n%s" % (question, pts, answer)
    out = gen._post(env, [{"role": "system", "content": JUDGE},
                          {"role": "user", "content": user}], max_tokens=800)
    obj = parse(out["text"])
    obj["_usage"] = out.get("usage")
    return obj


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--split", default="dev")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import generate as G
    env = G.load_env()

    allq = read_jsonl(ROOT / "step3/questions.jsonl")
    qmeta = {q["question_id"]: q for q in allq if q["split"] == a.split}

    # line 2: given evidence
    given_path = ROOT / ("step4/logs/given_evidence_runs_%s.jsonl" % a.split)
    if not given_path.is_file():
        given_path = ROOT / "step4/logs/given_evidence_runs.jsonl"
    given = [r for r in read_jsonl(given_path) if r["question_id"] in qmeta]
    given_scores = []
    for row in given:
        obj = judge(G, env, row["question"], row["answer_points"], row["answer"])
        given_scores.append({"question_id": row["question_id"], **obj})
        print("given", row["question_id"], obj.get("verdict"))

    # line 3: end to end (latest row per question)
    latest = {}
    for r in read_jsonl(ROOT / "step4/logs/pipeline_runs.jsonl"):
        latest[r["query"]] = r
    e2e = []
    for r in latest.values():
        q = next((x for x in qmeta.values() if x["question"] == r["query"]), None)
        if not q or q["answerability"] == "no_answer" or r["refusal"]["refuse"] or not r["answer"]:
            continue
        obj = judge(G, env, q["question"], q["answer_points"], r["answer"])
        e2e.append({"question_id": q["question_id"], "citation_passed": r["citation_check"]["passed"],
                    **obj})
        print("e2e", q["question_id"], obj.get("verdict"))

    def summary(rows):
        v = Counter(r.get("verdict") for r in rows)
        cov = [(len(r.get("covered") or []),
                len(qmeta[r["question_id"]]["answer_points"])) for r in rows if r.get("covered") is not None]
        cov_rate = sum(a / b for a, b in cov) / len(cov) if cov else 0.0
        return {"n": len(rows), "verdicts": dict(v), "mean_point_coverage": round(cov_rate, 3),
                "with_unsupported_claims": sum(1 for r in rows if r.get("unsupported_claims"))}

    out = {"judge_model": env["STEP4_MODEL"], "status": "ai_assisted_draft_no_human_reviewer",
           "given_evidence": {"summary": summary(given_scores), "per_question": given_scores},
           "end_to_end": {"summary": summary(e2e), "per_question": e2e}}
    (ROOT / ("step4/logs/answer_scores_%s.json" % a.split)).write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("\ngiven:", json.dumps(out["given_evidence"]["summary"], ensure_ascii=False))
    print("e2e  :", json.dumps(out["end_to_end"]["summary"], ensure_ascii=False))
    print("wrote step4/logs/answer_scores.json")


if __name__ == "__main__":
    main()
