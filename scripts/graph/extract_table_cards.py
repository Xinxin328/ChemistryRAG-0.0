"""Build draft table-row cards from OXR's HTML tables (plan W1, steps W1.2/W1.4).

One card per data row. Each card carries the table caption, page and block bbox from OXR,
header cells, the row's cells, and a flattened `text` sentence that includes the header
wording so the row is readable and retrievable on its own.

LaTeX fragments from OXR (`$\\lambda _{PP}$`, `$\\AA$`, ...) are converted to the plain
form used in the PDF text layer, because retrieval matches against that form.

Draft status: cards are marked review=draft_ai and are NOT approved evidence.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/graph/extract_table_cards.py .
Outputs: kg/cards_table.jsonl, kg/table_cards_summary.json
"""
import io
import json
import os
import re
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(".")
OUT = ROOT / "kg"

GREEK = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε",
         "varepsilon": "ε", "zeta": "ζ", "eta": "η", "theta": "θ", "kappa": "κ",
         "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ",
         "sigma": "σ", "tau": "τ", "phi": "φ", "varphi": "φ", "chi": "χ", "psi": "ψ",
         "omega": "ω", "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ",
         "Xi": "Ξ", "Pi": "Π", "Sigma": "Σ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω"}
SYMBOLS = {"cdot": "·", "times": "×", "pm": "±", "mp": "∓", "approx": "≈", "leq": "≤",
           "geq": "≥", "neq": "≠", "infty": "∞", "AA": "Å", "circ": "°",
           "rightarrow": "→", "to": "→", "mathrm": "", "text": ""}


def clean_latex(text):
    """Convert OXR LaTeX fragments to the plain form used in the PDF text layer."""
    if text is None:
        return ""
    t = str(text)
    out = []
    i = 0
    n = len(t)
    while i < n:
        ch = t[i]
        if ch == "\\":
            j = i + 1
            if j < n and t[j].isalpha():
                k = j
                while k < n and t[k].isalpha():
                    k += 1
                name = t[j:k]
                out.append(GREEK.get(name) or SYMBOLS.get(name, ""))
                i = k
            else:
                i += 2                      # \, \; \! and escaped punctuation: drop
            continue
        if ch in "$^_{}":
            i += 1                          # drop math markers and braces, keep content
            continue
        out.append(ch)
        i += 1
    s = "".join(out)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def clean_cell(v):
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    return clean_latex(v)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    docs = sorted(d for d in os.listdir(ROOT / "step1/oxr_v1")
                  if d.startswith("doc_") and (ROOT / "step1/oxr_v1" / d / "blocks.json").is_file())
    cards = []
    summary = {"documents": 0, "tables": 0, "rows": 0, "empty_tables": 0, "by_doc": {}}
    for doc in docs:
        blocks = json.loads((ROOT / "step1/oxr_v1" / doc / "blocks.json").read_text(encoding="utf-8"))
        segs = {}
        segfile = ROOT / "step1/corpus_v1/documents" / doc / "segments.jsonl"
        if segfile.is_file():
            for s in read_jsonl(segfile):
                segs.setdefault(s["pdf_page"], []).append(s["segment_id"])
        summary["documents"] += 1
        ndoc_tables = ndoc_rows = 0
        for pi, page in enumerate(blocks.get("pages", []), start=1):
            caption = None
            for b in page["blocks"]:
                if b["type"] == "table_caption":
                    caption = clean_latex(re.sub(r"\s+", " ", b.get("content") or "")).strip()
            table_seq = 0
            for b in page["blocks"]:
                if b["type"] != "table":
                    continue
                ndoc_tables += 1
                tseq = table_seq
                table_seq += 1
                try:
                    frames = pd.read_html(io.StringIO(b["content"]))
                except ValueError:
                    summary["empty_tables"] += 1
                    continue
                for fi, df in enumerate(frames):
                    df = df.fillna("")
                    if df.shape[0] == 0:
                        summary["empty_tables"] += 1
                        continue
                    headers = [clean_cell(c) for c in df.columns]
                    rows = df.values.tolist()

                    def numericish(v):
                        v = clean_cell(v)
                        return bool(v) and not re.search(r"[A-Za-z]", v)

                    # pandas only fills `columns` when the table has <th>; otherwise the header
                    # sits in the first row. Pick the first row that looks like labels:
                    # mostly letters, and not a row of pure numbers.
                    def looks_like_header(vals):
                        cells = [clean_cell(v) for v in vals]
                        nonempty = [c for c in cells if c]
                        if not nonempty:
                            return False
                        with_letters = sum(1 for c in nonempty if re.search(r"[A-Za-z]", c))
                        return with_letters >= len(nonempty) * 0.6 and                             sum(numericish(c) for c in nonempty) <= len(nonempty) * 0.2

                    if rows and all(str(h).strip().isdigit() for h in headers) and looks_like_header(rows[0]):
                        headers = [clean_cell(v) for v in rows[0]]
                        rows = rows[1:]
                    elif len(rows) >= 2 and looks_like_header(rows[0]):
                        headers = [clean_cell(v) for v in rows[0]]
                        rows = rows[1:]
                    for ri, row in enumerate(rows):
                        cells = [clean_cell(v) for v in row]
                        if not any(cells):
                            continue
                        parts = []
                        for h, c in zip(headers, cells):
                            if c:
                                parts.append("%s: %s" % (h, c) if h else c)
                        text = "%s | %s" % (caption or "Table", " | ".join(parts))
                        caveats = []
                        for c in cells:
                            # "SCHNET9" / "PAINN37": a citation superscript merged into a name
                            if re.match(r"^[A-Za-z][A-Za-z\-\+]{2,}\d{1,2}$", c):
                                caveats.append("superscript_citation_merged")
                        cards.append({
                            "card_id": "%s:p%03d:t%d_%d:r%d" % (doc, pi, tseq, fi, ri),
                            "card_type": "table_row",
                            "doc_id": doc,
                            "table_ref": caption,
                            "pdf_page": pi,
                            "bbox": b.get("bbox"),
                            "oxr_block_idx": b.get("idx"),
                            "row_index": ri,
                            "headers": headers,
                            "cells": cells,
                            "text": text,
                            "segment_ids_on_page": segs.get(pi, []),
                            "caveats": sorted(set(caveats)),
                            "review": {"status": "ai_assisted_draft_pending_project_review",
                                       "card_review": "not_reviewed"},
                        })
                        ndoc_rows += 1
        summary["tables"] += ndoc_tables
        summary["rows"] += ndoc_rows
        summary["by_doc"][doc] = {"tables": ndoc_tables, "rows": ndoc_rows}
    (OUT / "cards_table.jsonl").write_text(
        "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cards), encoding="utf-8")
    summary["column_count_distribution"] = dict(sorted(Counter(len(c["cells"]) for c in cards).items()))
    (OUT / "table_cards_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "by_doc"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
