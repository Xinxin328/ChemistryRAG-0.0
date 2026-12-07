"""Step 3C experiment E: reranking / fusion weighting on a fixed corpus (kb_v2).

First arm of experiment E: rank-level fusion weights. The candidate lists are unchanged
(BM25 20 + vector 20, RRF k=60); only how much each list contributes to the fused score
varies. This needs no new model and no re-index — it is the cheapest test of whether the
"evidence at rank 6" failure can be fixed by reordering rather than by new representations.

Usage (from the corpus root, inside .venv-step2):

    .venv-step2/Scripts/python.exe -I -X utf8 scripts/step3/sweep_experiment_e.py .

Writes step3/reports/experiment_e.json and experiment_e.md.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SETTINGS = [("1:1", 1.0, 1.0), ("1:2", 1.0, 2.0), ("1:3", 1.0, 3.0),
            ("2:1", 2.0, 1.0), ("1:0.5", 1.0, 0.5), ("0.5:1", 0.5, 1.0)]
CONFIG = "scripts/step2/step2_config_v2.json"
KB = "step2/kb_v2"
METRICS = ["hit@1", "hit@5", "hit@20", "recall@5", "recall@20", "complete@5", "mrr@5"]


def mean(rows, key):
    vals = [r[key] for r in rows if r.get("answerability") == "answerable"]
    return sum(vals) / len(vals) if vals else 0.0


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(".").resolve()
    base = json.loads((root / CONFIG).read_text(encoding="utf-8"))
    results, tmpdir = [], Path(tempfile.mkdtemp())
    for label, wb, wv in SETTINGS:
        cfg = json.loads(json.dumps(base))
        cfg["retrieval"]["fusion_weights"] = {"bm25": wb, "vector": wv}
        cpath = tmpdir / ("cfg_%s.json" % label.replace(":", "_").replace(".", "p"))
        cpath.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
        tag = "_expE_" + label.replace(":", "_").replace(".", "p")
        cmd = [str(root / ".venv-step2/Scripts/python.exe"), "-I", "-X", "utf8",
               "scripts/step3/evaluate_retrieval.py", ".", "--config", str(cpath),
               "--kb", KB, "--tag", tag, "--modes", "hybrid"]
        out = subprocess.run(cmd, cwd=str(root), capture_output=True, text=True, encoding="utf-8")
        if out.returncode != 0:
            print(out.stdout[-600:], out.stderr[-600:])
            raise SystemExit("run failed for %s" % label)
        rep = json.loads((root / "step3/reports" / ("baseline_dev%s.json" % tag)).read_text(encoding="utf-8"))
        rows = rep["per_question"]["hybrid"]
        results.append({"bm25_weight": wb, "vector_weight": wv, "label": label,
                        "n": sum(1 for r in rows if r.get("answerability") == "answerable"),
                        **{m: round(mean(rows, m), 4) for m in METRICS}})
        print(json.dumps(results[-1], ensure_ascii=False))
    out = {"experiment": "3C-E (fusion weights)", "corpus": KB, "config": CONFIG, "split": "dev",
           "fixed": {"candidates": [base["retrieval"]["bm25_candidates"], base["retrieval"]["vector_candidates"]],
                     "rrf_k": base["retrieval"]["rrf_k"],
                     "embedding": base["embedding"]["model_id"]},
           "settings": results}
    (root / "step3/reports/experiment_e.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# 3C 实验 E：融合权重（kb_v2，dev 集）", "",
             "候选数（BM25 20 + 向量 20）、RRF k=60、语料与题目集全部固定，只改两路在融合中的权重。",
             "",
             "| BM25:向量 权重 | n | Hit@1 | Hit@5 | Hit@20 | Recall@5 | Recall@20 | Complete@5 | MRR@5 |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in results:
        lines.append("| %s | %d | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %.1f%% | %.3f |"
                     % (r["label"], r["n"], 100 * r["hit@1"], 100 * r["hit@5"], 100 * r["hit@20"],
                        100 * r["recall@5"], 100 * r["recall@20"], 100 * r["complete@5"], r["mrr@5"]))
    (root / "step3/reports/experiment_e.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote step3/reports/experiment_e.{json,md}")


if __name__ == "__main__":
    main()
