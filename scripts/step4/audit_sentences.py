"""Sentence-level support audit for end-to-end answers (step 4, citation review).

For every sentence that carries a citation, ask a separate pass whether the cited evidence
supports it, and require a verbatim quote from the evidence as justification. This is a
screening tool, not human review: it is recorded as an AI draft and its verdicts are
reported with the quote so that a reader can check them.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/audit_sentences.py .
Writes step4/logs/sentence_audit.json.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(".")
CITE = re.compile(r"\[seg[:=：]\s*([A-Za-z0-9_:]+(?:\s*,\s*[A-Za-z0-9_:]+)*)\s*\]")

AUDIT = (
    "给定一句话和它所引用的证据原文，判断证据是否支持这句话。只输出 JSON："
    "{\"verdict\": \"supported|partial|unsupported\", \"quote\": \"证据中支持该句的原文字句\", "
    "\"reason\": \"一句话\"}。"
    "supported = 证据中有原文直接支持该句的全部事实性内容；"
    "partial = 只有部分内容被支持；unsupported = 证据中找不到依据。"
    "不要用你自己的知识判断。quote 必须逐字取自证据。"
)


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def sentences(text):
    out = []
    for line in text.splitlines():
        for s in re.split(r"(?<=[.!?。；;])\s+", line):
            if s.strip():
                out.append(s.strip())
    return out


def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except ValueError:
            pass
    return {"verdict": "unparseable", "quote": "", "reason": text[:80]}


def main():
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import generate as G
    import pipeline as P

    env = G.load_env()
    kb, cfg = P.load_kb("scripts/step2/step2_config_v3.json", "step2/kb_v2")
    latest = {}
    for r in read_jsonl(ROOT / "step4/logs/pipeline_runs.jsonl"):
        latest[r["query"]] = r

    rows = []
    for q, run in latest.items():
        if run["refusal"]["refuse"] or not run["answer"]:
            continue
        pkg = P.assemble(kb, [{"chunk_id": c["chunk_id"]} for c in run["package"]])
        seg_text = {sid: p["text"] for p in pkg for sid in p["segment_ids"]}
        for s in sentences(run["answer"]):
            cites = [x.strip() for g in CITE.findall(s) for x in g.split(",")]
            cites = [c for c in cites if c in seg_text]
            if not cites:
                continue
            evidence = "\n\n".join("[%s] %s" % (c, seg_text[c]) for c in cites)
            out = G._post(env, [{"role": "system", "content": AUDIT},
                                {"role": "user", "content": "句子：%s\n\n证据：\n%s" % (s, evidence)}],
                          max_tokens=600)
            obj = parse(out["text"])
            rows.append({"query": q[:40], "sentence": s[:200], "cites": cites, **obj})
    counts = Counter(r["verdict"] for r in rows)
    (ROOT / "step4/logs/sentence_audit.json").write_text(
        json.dumps({"verdict_counts": dict(counts), "sentences": rows}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print(json.dumps(dict(counts), ensure_ascii=False), "sentences:", len(rows))
    for r in rows:
        if r["verdict"] in ("unsupported", "partial"):
            print("[%s] %s" % (r["verdict"], r["sentence"][:110]))
            if r.get("reason"):
                print("     ", r["reason"][:110])


if __name__ == "__main__":
    main()
