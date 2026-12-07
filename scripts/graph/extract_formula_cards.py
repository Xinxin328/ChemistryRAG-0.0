"""Build draft formula cards from OXR equation blocks (plan W1b).

Each card keeps the LaTeX OXR produced, its page and bbox, and the nearest text block
before it on the same page (context that tells what the formula is about). These are
drafts: the LaTeX has not been checked against the page.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/graph/extract_formula_cards.py .
Outputs: kg/cards_formula.jsonl, kg/formula_cards_summary.json
"""
import json
import os
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "kg"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    docs = sorted(d for d in os.listdir(ROOT / "step1/oxr_v1")
                  if d.startswith("doc_") and (ROOT / "step1/oxr_v1" / d / "blocks.json").is_file())
    cards = []
    summary = {"documents": 0, "equations": 0, "by_doc": {}}
    for doc in docs:
        blocks = json.loads((ROOT / "step1/oxr_v1" / doc / "blocks.json").read_text(encoding="utf-8"))
        summary["documents"] += 1
        n = 0
        for pi, page in enumerate(blocks.get("pages", []), start=1):
            prev_text = ""
            for b in page["blocks"]:
                if b["type"] in ("text", "title", "figure_caption", "table_caption"):
                    prev_text = " ".join((b.get("content") or "").split())[:400]
                if b["type"] != "equation":
                    continue
                latex = (b.get("content") or "").strip()
                if not latex:
                    continue
                cards.append({
                    "card_id": "%s:p%03d:eq%02d" % (doc, pi, b.get("idx", n)),
                    "card_type": "formula",
                    "doc_id": doc,
                    "pdf_page": pi,
                    "bbox": b.get("bbox"),
                    "oxr_block_idx": b.get("idx"),
                    "latex": latex,
                    "context": prev_text,
                    "review": {"status": "ai_assisted_draft_pending_project_review",
                               "card_review": "not_reviewed"},
                })
                n += 1
        summary["equations"] += n
        summary["by_doc"][doc] = n
    (OUT / "cards_formula.jsonl").write_text(
        "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cards), encoding="utf-8")
    (OUT / "formula_cards_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "by_doc"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
