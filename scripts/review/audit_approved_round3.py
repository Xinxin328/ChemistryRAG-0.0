"""Mechanical audits of approved segments against the source PDFs.

Usage (from the corpus root):
  python -I -X utf8 scripts/review/audit_approved_round3.py step1/pilot_v3 step1/review_v1

Independent of the reviewer's judgement, reads every approved segment's bbox in the
source PDF and reports:
  control      text contains a control character (math-font sign stored as U+0001..U+001F)
  white_text   white (0xFFFFFF) text spans inside the segment: invisible on the page
  exponent     a smaller, raised all-digit span directly after a span ending in "10"
               (10^6 extracted as "106")
  overbar      a short thin drawn line inside the segment (F-43m, P-1 overbars)

Positive controls: run with --controls to check each audit fires on known held
segments before trusting a zero.
"""
import json
import sys
from pathlib import Path

import fitz

CONTROLS = {
    "control": "doc_feaec166d7fc:p007:b001",
    "white_text": "doc_f5e538c35463:p007:b008",
    "exponent": "doc_f5e538c35463:p011:b001",
    "overbar": "doc_8e13fbc56035:p007:b001",
}


def read_jsonl(path):
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def audit(seg, page):
    found = set()
    if any(ord(c) < 32 and c not in "\n\r\t" for c in seg["text"]):
        found.add("control")
    box = fitz.Rect(seg["bbox"])
    for blk in page.get_text("dict", clip=box)["blocks"]:
        for line in blk.get("lines", []):
            spans = line["spans"]
            for i, sp in enumerate(spans):
                if sp["text"].strip() and sp["color"] == 0xFFFFFF:
                    found.add("white_text")
                if i == 0:
                    continue
                prev, cur = spans[i - 1], sp["text"].strip()
                if (cur and cur.lstrip("−-–").isdigit() and prev["text"].rstrip().endswith("10")
                        and sp["size"] < prev["size"] * 0.85 and sp["bbox"][3] < prev["bbox"][3] - 1):
                    found.add("exponent")
    for dr in page.get_drawings():
        r = dr["rect"]
        if r.height < 1.2 and 1.5 < r.width < 14 and box.contains(r):
            found.add("overbar")
    return found


def main(argv):
    pilot, review = Path(argv[1]), Path(argv[2])
    manifest = {d["doc_id"]: d for d in read_jsonl(pilot / "manifest.jsonl")}
    segs = {}
    for doc in manifest:
        for s in read_jsonl(pilot / "documents" / doc / "segments.jsonl"):
            segs[s["segment_id"]] = s
    pdfs = {doc: fitz.open(d["source_path"]) for doc, d in manifest.items()}

    def run(sid):
        s = segs[sid]
        return audit(s, pdfs[s["doc_id"]][s["pdf_page"] - 1])

    controls = {name: name in run(sid) for name, sid in CONTROLS.items()}
    approved = [r["segment_id"] for r in read_jsonl(review / "approved_segments.jsonl")]
    hits = {name: [] for name in CONTROLS}
    for sid in approved:
        for name in run(sid):
            hits[name].append(sid)
    result = {
        "approved_checked": len(approved),
        "positive_controls_fire": controls,
        "hits": {k: len(v) for k, v in hits.items()},
        "hit_segments": {k: v[:20] for k, v in hits.items() if v},
        "passed": all(controls.values()) and not any(hits.values()),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
