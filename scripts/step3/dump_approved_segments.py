"""Print the approved segments of one document, for question authoring (3D).

Usage (from the corpus root):

    .venv-step2/Scripts/python.exe -I -X utf8 scripts/step3/dump_approved_segments.py doc_xxxx [--max-chars N] [--kind body_text,caption]

Reads step1/review_round4 (approved segments + decisions) and step1/corpus_v1 (verbatim text).
Read-only.
"""
import json
import sys
from pathlib import Path

ROOT = Path(".")


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def main():
    doc = sys.argv[1]
    max_chars, kinds = 400, None
    if "--max-chars" in sys.argv:
        max_chars = int(sys.argv[sys.argv.index("--max-chars") + 1])
    if "--kind" in sys.argv:
        kinds = set(sys.argv[sys.argv.index("--kind") + 1].split(","))
    approved = {r["segment_id"]: r for r in read_jsonl(ROOT / "step1/review_round4/approved_segments.jsonl")
                if r["doc_id"] == doc}
    segs = {s["segment_id"]: s for s in read_jsonl(ROOT / "step1/corpus_v1/documents" / doc / "segments.jsonl")}
    for sid in sorted(approved, key=lambda x: (segs[x]["pdf_page"], segs[x]["bbox"][1], segs[x]["bbox"][0])):
        a, s = approved[sid], segs[sid]
        if kinds and a["content_kind"] not in kinds:
            continue
        text = " ".join(s["text"].split())[:max_chars]
        print("%s | p%03d | %s | %s" % (sid, s["pdf_page"], a["content_kind"], text))


if __name__ == "__main__":
    main()
