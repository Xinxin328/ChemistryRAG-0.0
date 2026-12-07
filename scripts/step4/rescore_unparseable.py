"""Re-judge only the answers whose score could not be parsed, then update the summary.

The judge occasionally returns prose instead of JSON. This script retries those rows with a
stricter instruction and folds the results back into step4/logs/answer_scores.json.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/rescore_unparseable.py .
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(".")

STRICT = (
    "你是一个评分器。给定问题、参考答案要点、候选答案，判断候选答案覆盖了多少要点。"
    "只依据参考答案要点判断，不要用你自己的知识补充。"
    "你必须只输出一个 JSON 对象，不要输出任何其它文字、不要代码块："
    "{\"verdict\": \"correct|partial|wrong\", \"covered\": [序号], "
    "\"unsupported_claims\": [], \"reason\": \"一句话\"}"
)


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except ValueError:
            pass
    v = re.search(r"correct|partial|wrong", text.lower())
    return {"verdict": v.group(0) if v else "unparseable", "covered": [], "unsupported_claims": [],
            "reason": "lenient_parse"}


def main():
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import generate as G

    env = G.load_env()
    data = json.loads((ROOT / "step4/logs/answer_scores.json").read_text(encoding="utf-8"))
    given = {r["question_id"]: r for r in read_jsonl(ROOT / "step4/logs/given_evidence_runs.jsonl")}
    qmeta = {q["question_id"]: q for q in read_jsonl(ROOT / "step3/questions.jsonl")}
    latest = {}
    for r in read_jsonl(ROOT / "step4/logs/pipeline_runs.jsonl"):
        latest[r["query"]] = r

    fixed = 0
    for line, sources in (("given_evidence", given), ("end_to_end", None)):
        for row in data[line]["per_question"]:
            if row.get("verdict") != "unparseable":
                continue
            q = qmeta[row["question_id"]]
            if line == "given_evidence":
                answer = given[row["question_id"]]["answer"]
            else:
                answer = latest[q["question"]]["answer"]
            pts = "\n".join("%d. %s" % (i + 1, p) for i, p in enumerate(q["answer_points"]))
            out = G._post(env, [{"role": "system", "content": STRICT},
                                {"role": "user", "content": "问题：%s\n\n参考答案要点：\n%s\n\n候选答案：\n%s"
                                 % (q["question"], pts, answer)}], max_tokens=800)
            obj = parse(out["text"])
            row.update({k: obj.get(k) for k in ("verdict", "covered", "unsupported_claims", "reason")})
            fixed += 1
            print(row["question_id"], line, row["verdict"])

    def summary(rows):
        v = Counter(r.get("verdict") for r in rows)
        cov = [(len(r.get("covered") or []), len(qmeta[r["question_id"]]["answer_points"])) for r in rows]
        return {"n": len(rows), "verdicts": dict(v),
                "mean_point_coverage": round(sum(a / b for a, b in cov) / len(cov), 3),
                "with_unsupported_claims": sum(1 for r in rows if r.get("unsupported_claims"))}

    for line in ("given_evidence", "end_to_end"):
        data[line]["summary"] = summary(data[line]["per_question"])
    (ROOT / "step4/logs/answer_scores.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("fixed", fixed)
    print("given:", json.dumps(data["given_evidence"]["summary"], ensure_ascii=False))
    print("e2e  :", json.dumps(data["end_to_end"]["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
