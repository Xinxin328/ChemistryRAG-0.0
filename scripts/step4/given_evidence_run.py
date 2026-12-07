"""Step 4C line 2: given-evidence answer evaluation.

For each dev question the evidence is fixed to the annotated (gold) segments, so retrieval
error is removed from the number. The model answers from exactly those segments; the answer
is then scored separately by score_answers.py.

Usage (from the corpus root):
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/given_evidence_run.py .
Writes step4/logs/given_evidence_runs.jsonl.
"""
import json
import sys
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--split", default="dev")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import generate as G

    env = G.load_env()
    qs = [q for q in read_jsonl(ROOT / "step3/questions.jsonl") if q["split"] == a.split]
    approved = {r["segment_id"]: r for r in read_jsonl(ROOT / "step1/review_round4/approved_segments.jsonl")}
    manifest = {m["doc_id"]: m for m in read_jsonl(ROOT / "step1/corpus_v1/manifest.jsonl")}
    seg_text = {}
    for doc_id in manifest:
        for s in read_jsonl(ROOT / "step1/corpus_v1/documents" / doc_id / "segments.jsonl"):
            seg_text[s["segment_id"]] = s

    out = ROOT / ("step4/logs/given_evidence_runs_%s.jsonl" % a.split)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as fh:
        for q in qs:
            if q["answerability"] == "no_answer":
                continue
            ids = [s for s in q["evidence_segment_ids"] if s in approved]
            if not ids:
                continue
            package = []
            for sid in ids:
                a, s = approved[sid], seg_text[sid]
                m = manifest[a["doc_id"]]
                package.append({
                    "segment_ids": [sid],
                    "doc": {"title": m["title"], "doi": m["doi"], "year": m.get("year"),
                            "journal": m.get("journal")},
                    "pdf_pages": [a["pdf_page"]],
                    "section_path": a.get("section_path") or [],
                    "software": [],
                    "caveats": a.get("caveats", []),
                    "held_gaps": [],
                    "held_content_nearby": False,
                    "text": s["text"],
                })
            ans = G.answer(env, q["question"], package)
            row = {"question_id": q["question_id"], "question": q["question"],
                   "answerability": q["answerability"], "language": q["language"],
                   "evidence_segment_ids": ids, "answer": ans["text"],
                   "stop_reason": ans.get("stop_reason"), "usage": ans.get("usage"),
                   "answer_points": q["answer_points"]}
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            print(q["question_id"], "answered", len(ans["text"]), "chars")


if __name__ == "__main__":
    main()
