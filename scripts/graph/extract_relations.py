"""Draft entity/relation extraction from cards (plan W3, first rule-based pass).

Only edges whose two ends appear in the SAME card are emitted, and every edge carries the
card id plus its page. Three relation types in this pass:

    card --uses--> software            (software name + version when printed)
    card --reports--> threshold        (parameter keyword + number + unit)
    card --studies--> system           (chemical formula-like token)

Cards used: table rows (kg/cards_table.jsonl) and method paragraphs
(step2/kb_v2/paragraphs.jsonl, unit_kind=body_text). Everything is a draft: rules are
unreviewed and precision is not yet measured.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/graph/extract_relations.py .
Outputs: kg/nodes.jsonl, kg/edges.jsonl, kg/relations_summary.json
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "kg"

SOFTWARE = {
    "VASP": ["VASP", "Vienna Ab initio Simulation Package"],
    "CP2K": ["CP2K"],
    "Gaussian": ["Gaussian 16", "Gaussian 09", "Gaussian"],
    "GROMACS": ["GROMACS", "Gromacs"],
    "LAMMPS": ["LAMMPS"],
    "Quantum ESPRESSO": ["Quantum ESPRESSO", "Quantum Espresso"],
    "i-PI": ["i-PI"],
    "PLUMED": ["PLUMED"],
    "Zeo++": ["Zeo++"],
    "RASPA": ["RASPA"],
    "AiiDA": ["AiiDA"],
    "ioChem-BD": ["ioChem-BD"],
    "librascal": ["librascal"],
    "FLARE": ["FLARE"],
    "Amber": ["Amber", "AMBER"],
    "PyMOL": ["PyMOL"],
    "OpenMM": ["OpenMM"],
    "CP2K": ["CP2K"],
}
VERSION = r"(?:v?\.?\s*)?(\d+(?:\.\d+){1,3})"
USAGE_CUE = re.compile(r"(?:we\s+(?:used|use|performed|ran|carried)|"
                       r"simulations?\s+were|calculations?\s+were|"
                       r"implemented\s+in|performed\s+(?:with|using)|"
                       r"using\s+the\s+software|with\s+the\s+[A-Za-z]+\s+(?:code|package))", re.I)
AMBIGUOUS = {"Gaussian", "Amber", "FLARE", "PLUMED", "librascal", "AiiDA", "OpenMM",
             "PyMOL", "RASPA", "Zeo++", "Quantum ESPRESSO"}
PARAM = re.compile(r"\b(cutoff|cut-off|energy cutoff|time step|timestep|temperature|pressure|"
                   r"basis set|functional|U value|Ueff|k-point|k point|vacuum|RMSE|MAE)\b"
                   r"[^0-9]{0,25}(-?\d+(?:\.\d+)?)\s*(eV|meV|K|fs|ps|ns|kPa|MPa|GPa|bar|Å|A|%|"
                   r"meV/Å|eV/Å|g/cm3|nm)?", re.I)
FORMULA = re.compile(r"\b(?:[A-Z][a-z]?\d{0,3}){2,6}\b")
STOP_FORMULAS = {"USA", "DNA", "RNA", "PDF", "DOI", "SI", "CC", "MGP", "NNP", "MLP",
                 "DFT", "MD", "EXAFS", "XANES", "SAXS", "PRE", "GHSV", "STY", "FES"}


def add(node_map, key, kind, name, **extra):
    if key not in node_map:
        node_map[key] = {"node_id": key, "kind": kind, "name": name, **extra}
    return key


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cards = []
    for line in (OUT / "cards_table.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            cards.append({"card_id": c["card_id"], "doc_id": c["doc_id"], "page": c["pdf_page"],
                          "bbox": c.get("bbox"), "text": c["text"], "source": "table_row"})
    paras = Path("step2/kb_v2/paragraphs.jsonl")
    if paras.is_file():
        for line in paras.read_text(encoding="utf-8").splitlines():
            p = json.loads(line)
            if p.get("unit_kind") != "body_text":
                continue
            cards.append({"card_id": p["parent_id"], "doc_id": p["doc_id"],
                          "page": (p.get("pdf_pages") or [None])[0], "bbox": None,
                          "text": p.get("text", ""), "source": "method_paragraph"})

    nodes, edges = {}, []
    for c in cards:
        text = c["text"]
        # software + version (version must follow the name in the same card)
        for canon, aliases in SOFTWARE.items():
            m = None
            for a in aliases:
                m = re.search(re.escape(a), text)
                if m:
                    break
            if not m:
                continue
            tail = text[m.end():m.end() + 24]
            vm = re.search(VERSION, tail)
            # ambiguous names (Gaussian kernel / Amber force field / PLUMED cited as an
            # example) are only accepted when a printed version proves it is the software
            if canon in AMBIGUOUS and not vm:
                continue
            version = vm.group(1) if vm else None
            uncertain = False
            if version:
                parts = version.split(".")
                # "2020.369" is the known citation-superscript contamination
                if len(parts) >= 3 and int(parts[-1]) > 99:
                    uncertain = True
            key = "sw:%s%s" % (canon, (":" + version) if version else "")
            add(nodes, key, "software", canon, version=version,
                version_uncertain=uncertain)
            edges.append({"source": c["card_id"], "target": key, "relation": "uses",
                          "doc_id": c["doc_id"], "page": c["page"], "bbox": c.get("bbox")})
        # parameters
        for m in PARAM.finditer(text):
            name, value, unit = m.group(1).lower(), m.group(2), (m.group(3) or "")
            if not unit:
                continue
            # skip figure/table/reference numbers such as "Supplementary Fig. 9a" or "pressure 25a"
            after = text[m.end():m.end() + 2]
            before = text[max(0, m.start() - 24):m.start()]
            if re.match(r"[a-zA-Z]", after.strip()[:1] or "") or                     re.search(r"(?:Fig|Figure|Table|Ref|Supplementary|Eq)\W*$", before, re.I):
                continue
            key = "thr:%s:%s%s" % (name.replace(" ", "_"), value, unit)
            add(nodes, key, "threshold", "%s %s%s" % (name, value, unit),
                parameter=name, value=value, unit=unit)
            edges.append({"source": c["card_id"], "target": key, "relation": "reports",
                          "doc_id": c["doc_id"], "page": c["page"], "bbox": c.get("bbox")})
        # systems: require a material cue near the formula, so "DFT30"-style tokens and
        # figure/table references do not become nodes
        for m in FORMULA.finditer(text):
            tok = m.group(0)
            if tok in STOP_FORMULAS or not re.search(r"\d", tok):
                continue
            # a real formula has at least one two-letter element symbol (Zn, Si, Cu, Zr ...)
            if not re.search(r"[A-Z][a-z]", tok):
                continue
            # reject acronym+digit blends such as PyEMMA111 / MPNNs34 / MxCUBE358
            if re.search(r"[A-Z]{2}", tok):
                continue
            window = text[max(0, m.start() - 80):m.end() + 80]
            if c["source"] != "table_row" and not re.search(
                    r"(?:we\s+(?:study|studied|model|modelled|simulate|simulated|investigate|"
                    r"adsorb)|adsorption\s+on|surface\s+of|interaction\s+with)", window, re.I):
                continue
            if not re.search(r"(?:^|[^A-Za-z])(?:system|surface|slab|crystal|molecule|cluster|catalyst|"
                             r"adsorption|interface|bulk|phase|alloy|oxide)(?:[^A-Za-z]|$)", window, re.I):
                continue
            if re.search(r"(?:Fig|Figure|Table|Ref|Supplementary|Eq)\W*$",
                         text[max(0, m.start() - 20):m.start()], re.I):
                continue
            key = "sys:%s" % tok
            add(nodes, key, "system", tok)
            edges.append({"source": c["card_id"], "target": key, "relation": "studies",
                          "doc_id": c["doc_id"], "page": c["page"], "bbox": c.get("bbox")})

    (OUT / "nodes.jsonl").write_text(
        "".join(json.dumps(n, ensure_ascii=False) + "\n" for n in nodes.values()), encoding="utf-8")
    (OUT / "edges.jsonl").write_text(
        "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in edges), encoding="utf-8")
    summary = {"cards": len(cards), "nodes": len(nodes), "edges": len(edges),
               "node_kinds": dict(Counter(n["kind"] for n in nodes.values())),
               "relations": dict(Counter(e["relation"] for e in edges)),
               "by_source": dict(Counter(c["source"] for c in cards))}
    (OUT / "relations_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
