"""Step 3C experiment B: chunk size and overlap on the fixed 20-document corpus.

Each variant rebuilds chunks + indexes into its own kb directory (chunking changes the
retrieval units, so indexes cannot be shared). Everything else is held fixed: corpus,
approved segments, embedding model, candidate counts, RRF k, questions, scoring.

Usage (from the corpus root, inside .venv-step2):

    .venv-step2/Scripts/python.exe -I -X utf8 scripts/step3/sweep_experiment_b.py .

Writes step3/reports/experiment_b.json and experiment_b.md.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

VARIANTS = [("250/40", 250, 40), ("300/40", 300, 40), ("400/40 (base)", 400, 40), ("400/0", 400, 0)]
BASE_CONFIG = "scripts/step2/step2_config_v2.json"
METRICS = ["hit@1", "hit@5", "hit@20", "recall@5", "recall@20", "complete@5", "mrr@5"]


def mean(rows, key):
    vals = [r[key] for r in rows if r.get("answerability") == "answerable"]
    return sum(vals) / len(vals) if vals else 0.0


def run(cmd, root):
    r = subprocess.run(cmd, cwd=str(root), capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print(r.stdout[-800:], r.stderr[-800:])
        raise SystemExit("command failed: %s" % " ".join(cmd[:4]))
    return r.stdout


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(".").resolve()
    py = str(root / ".venv-step2/Scripts/python.exe")
    base = json.loads((root / BASE_CONFIG).read_text(encoding="utf-8"))
    tmpdir = Path(tempfile.mkdtemp())
    results = []
    for label, target, overlap in VARIANTS:
        kb_rel = "step2/kb_expB_%d_%d" % (target, overlap)
        kb = root / kb_rel
        if kb.exists():
            print("reusing existing %s" % kb_rel)
        cfg = json.loads(json.dumps(base))
        cfg["chunking"]["target_tokens"] = target
        cfg["chunking"]["overlap_tokens"] = overlap
        cfg["output_dir"] = kb_rel
        cpath = tmpdir / ("cfg_%d_%d.json" % (target, overlap))
        cpath.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
        if not kb.exists():
            run([py, "-I", "-X", "utf8", "scripts/step2/build_chunks.py", str(cpath), kb_rel], root)
            run([py, "-I", "-X", "utf8", "scripts/step2/build_indexes.py", str(cpath), kb_rel], root)
        tag = "_expB_%d_%d" % (target, overlap)
        run([py, "-I", "-X", "utf8", "scripts/step3/evaluate_retrieval.py", ".", "--config",
             str(cpath), "--kb", kb_rel, "--tag", tag], root)
        rep = json.loads((root / "step3/reports" / ("baseline_dev%s.json" % tag)).read_text(encoding="utf-8"))
        rows = rep["per_question"]["hybrid"]
        build = json.loads((kb / "chunk_build.json").read_text(encoding="utf-8"))
        results.append({"variant": label, "target_tokens": target, "overlap_tokens": overlap,
                        "kb": kb_rel, "chunks": build["counts"]["chunks"],
                        "parents": build["counts"]["parents"],
                        "split_parents": build["counts"]["split_parents"],
                        "n": sum(1 for r in rows if r.get("answerability") == "answerable"),
                        **{m: round(mean(rows, m), 4) for m in METRICS}})
        print(json.dumps(results[-1], ensure_ascii=False))
    out = {"experiment": "3C-B (chunking)", "corpus_docs": 20, "split": "dev",
           "fixed": {"embedding": base["embedding"]["model_id"],
                     "candidates": [base["retrieval"]["bm25_candidates"], base["retrieval"]["vector_candidates"]],
                     "rrf_k": base["retrieval"]["rrf_k"]},
           "settings": results}
    (root / "step3/reports/experiment_b.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# 3C 实验 B：切块长度与重叠（20 篇语料，dev 集）", "",
             "语料、批准 segment、嵌入模型、候选数、RRF k、题目集与评分口径全部固定，只改切块。", "",
             "| 目标/重叠 | 块数 | 父单元 | 被切分的父单元 | Hit@5 | Recall@5 | Complete@5 | MRR@5 | Hit@20 |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in results:
        lines.append("| %s | %d | %d | %d | %.1f%% | %.1f%% | %.1f%% | %.3f | %.1f%% |"
                     % (r["variant"], r["chunks"], r["parents"], r["split_parents"],
                        100 * r["hit@5"], 100 * r["recall@5"], 100 * r["complete@5"], r["mrr@5"],
                        100 * r["hit@20"]))
    (root / "step3/reports/experiment_b.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote step3/reports/experiment_b.{json,md}")


if __name__ == "__main__":
    main()
