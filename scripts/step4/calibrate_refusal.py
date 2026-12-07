"""Calibrate the refusal signal on the dev split (no generation model involved).

The lexical gate in pipeline.py refuses 12 of 50 answerable questions, almost all of them
because a Chinese query shares no Latin words with the English passage. This script tests a
language-agnostic alternative: the late-interaction evidence strength (same mechanism as the
3C-E reranker) between the query and each retrieved passage.

It reports, for a sweep of thresholds, both error types separately:
  * 该拒未拒  (no_answer question above threshold)
  * 不该拒却拒 (answerable question below threshold)

Usage:  .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/calibrate_refusal.py .
Writes step4/logs/refusal_calibration.json and prints a table.
"""
import json
import sys
from pathlib import Path

ROOT = Path(".")
K = 5


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    sys.path.insert(0, str(ROOT / "scripts/step2"))
    import numpy as np
    import retrieve
    cfg = json.loads((ROOT / "scripts/step2/step2_config_v3.json").read_text(encoding="utf-8"))
    kb = retrieve.KnowledgeBase(cfg, "step2/kb_v2", ROOT)
    qs = [q for q in read_jsonl(ROOT / "step3/questions.jsonl") if q["split"] == "dev"]

    rows = []
    for q in qs:
        if q["answerability"] == "partial":
            continue
        res = kb.search(q["question"], mode="hybrid", k=K)
        chunks = [kb.by_id[r["chunk_id"]]["text"] for r in res["results"]]
        if not chunks:
            rows.append({"question_id": q["question_id"], "answerability": q["answerability"], "max_late": 0.0})
            continue
        qv = kb.embedder.token_embeddings([q["question"]])[0]
        ev = kb.embedder.token_embeddings(chunks)
        scores = [float((qv @ e.T).max(axis=1).sum() / max(1, qv.shape[0])) for e in ev]
        rows.append({"question_id": q["question_id"], "answerability": q["answerability"],
                     "max_late": round(max(scores), 4), "mean_late": round(sum(scores) / len(scores), 4)})

    ans = [r["max_late"] for r in rows if r["answerability"] == "answerable"]
    noa = [r["max_late"] for r in rows if r["answerability"] == "no_answer"]
    print("answerable n=%d  median %.4f  min %.4f  max %.4f" % (len(ans), np.median(ans), min(ans), max(ans)))
    print("no_answer  n=%d  median %.4f  min %.4f  max %.4f" % (len(noa), np.median(noa), min(noa), max(noa)))
    out = {"n_answerable": len(ans), "n_no_answer": len(noa), "per_question": rows, "thresholds": []}
    print("\nthr   refused_noans  false_refusals(answerable)")
    for thr in [x / 100 for x in range(40, 80, 2)]:
        tp = sum(1 for s in noa if s < thr)
        fp = sum(1 for s in ans if s < thr)
        out["thresholds"].append({"threshold": thr, "no_answer_refused": tp, "answerable_refused": fp})
        print("%.2f  %2d/%d            %2d/%d" % (thr, tp, len(noa), fp, len(ans)))
    (ROOT / "step4/logs").mkdir(parents=True, exist_ok=True)
    (ROOT / "step4/logs/refusal_calibration.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("\nwrote step4/logs/refusal_calibration.json")


if __name__ == "__main__":
    main()
