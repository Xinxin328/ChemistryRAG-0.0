"""用作者稿第 3 页的内容特征审计铜复现题的入库和召回。"""

import re
import unicodedata
from decimal import Decimal, InvalidOperation


METHOD_PATTERNS = {
    "structure": r"\bfcc\s+copper\b",
    "ensemble": r"\bnpt\b",
    "atom_count": r"\b4[ ,]?000\s+(?:copper\s+)?atoms\b",
    "timestep_fs": r"\b1(?:\.0+)?\s*fs\b",
    "pressure_bar": r"\b(?:zero pressure|0\s*(?:bar|pa))\b",
    "potential_family": r"\b(?:eam|embedded atom method)\b",
    "potential_parameterization": r"\bmishin\b",
}


def normalize_formula(text: str) -> str:
    """统一题面指定的符号、常见排版差异和希腊字母。"""
    text = unicodedata.normalize("NFKC", text).casefold().translate(str.maketrans({
        "ρ": "rho", "φ": "phi", "ϕ": "phi", "≠": "!=", "′": "'", "∂": "d",
        "∑": "sum", "⋅": "*", "×": "*", "⁄": "/", "−": "-", "’": "'",
    }))
    text = text.replace(r"\neq", "!=").replace(r"\ne", "!=")
    return re.sub(r"[\s_{}\\]", "", text)


def _formula_hits(text: str) -> set[str]:
    """要求一个证据单元内同时出现公式的主要项、系数或求和范围。"""
    # Handle the OXR notation for nested subscripts, derivative fractions and primes.
    text = re.sub(r"\\mathbf\{([^{}]+)\}", r"\1", text)
    argument = r"([^{}]*(?:\{[^{}]*\}[^{}]*)*)"
    text = re.sub(r"\\frac\{" + argument + r"\}\{" + argument + r"\}", r"\1/\2", text)
    text = re.sub(r"\^\s*\{?\s*(['′])\s*\}?", r"\1", text)
    text = text.replace(r"\partial", "∂").replace(r"\left", "").replace(r"\right", "")
    formula = normalize_formula(text)
    matched = set()
    if (all(token in formula for token in ("etot", "v(rij)", "f(rhoi)"))
            and any(token in formula for token in ("1/2", "0.5", "frac12"))
            and "j!=i" in formula):
        matched.add("equation.2.1")
    if all(token in formula for token in ("rhoi=", "phi(rij)", "j!=i")):
        matched.add("equation.2.2")
    if (re.search(r"detot/drk=\s*sumi!=k", formula)
            and "v'(rik)+[f'(rhoi)+f'(rhok)]phi'(rik)rik/rik" in formula):
        matched.add("equation.2.3")
    return matched


def _target_matches(text: str, reference: dict, temperatures: tuple[int, ...]) -> set[str]:
    """找到方法字段、完整公式特征和同一行内含两个值的表格记录。"""
    hits = {f"method.{key}" for key, pattern in METHOD_PATTERNS.items() if re.search(pattern, text, re.IGNORECASE)}
    hits.update(_formula_hits(text))
    for temperature in temperatures:
        key = str(temperature)
        lattice = re.escape(f"{reference['lattice_A_by_temperature_K'][key]:.3f}")
        expansion = re.escape(f"{reference['thermal_expansion_1e5_by_temperature_K'][key]:.3f}")
        if re.search(rf"(?m)^[ \t|]*{key}[ \t|,]+{lattice}0*[ \t|,]+{expansion}0*(?![\d.])", text):
            hits.add(f"table.{key}")
    return hits


def _verified_table_matches(table: dict, reference: dict, temperatures: tuple[int, ...]) -> set[str]:
    """用表号、语义列和单位核对行值，不依赖表行字符串排版。"""
    if str(table.get("table_number")) != "1":
        return set()
    columns = {col["name"]: col for col in table.get("columns", [])}
    units = {"temperature": "K", "lattice_constant": "Å", "thermal_expansion": "10^-5 K^-1"}
    if any(columns.get(name, {}).get("unit") != unit for name, unit in units.items()):
        return set()
    try:
        temperature, lattice, expansion = (Decimal(columns[name]["value"]) for name in units)
    except (InvalidOperation, TypeError, KeyError):
        return set()
    return {
        f"table.{t}" for t in temperatures if temperature == t
        and lattice == Decimal(str(reference["lattice_A_by_temperature_K"][str(t)]))
        and expansion == Decimal(str(reference["thermal_expansion_1e5_by_temperature_K"][str(t)]))
    }


def audit_cu_evidence(indexed: list[dict] | None, returned: list[dict], reference: dict,
                      temperatures: tuple[int, ...], *, search_attempts: int, completed_searches: int) -> dict:
    """逐项区分索引缺失、检索未执行、检索报错、未召回和召回成功。"""
    targets = [*(f"method.{key}" for key in reference["paper_method"]),
               *(f"equation.{key}" for key in reference["paper_equations"]),
               *(f"table.{temperature}" for temperature in temperatures)]
    stored_ids = {key: [] for key in targets}
    returned_ids = {key: [] for key in targets}
    for rows, matches in ((indexed or [], stored_ids), (returned, returned_ids)):
        for row in rows:
            if reference["pdf_page"] not in row["pdf_pages"]:
                continue
            hits = (_verified_table_matches(row["table"], reference, temperatures) if row.get("table")
                    else _target_matches(row["text"], reference, temperatures))
            for key in hits:
                matches[key].append(row["evidence_id"])

    diagnostics = {}
    for key in targets:
        if returned_ids[key]:
            state = "retrieved"
        elif indexed is None:
            state = "index_unverified"
        elif not stored_ids[key]:
            state = "missing_from_index"
        elif not search_attempts:
            state = "search_not_attempted"
        elif not completed_searches:
            state = "search_failed"
        else:
            state = "retrieval_miss"
        diagnostics[key] = {"status": state, "indexed_ids": stored_ids[key], "retrieved_ids": returned_ids[key]}
    return {
        "search_attempts": search_attempts, "completed_searches": completed_searches,
        "indexed_records": len(indexed) if indexed is not None else None,
        "vectorized_records": sum(row["has_vector"] for row in indexed) if indexed is not None else None,
        "indexed_targets": sum(bool(ids) for ids in stored_ids.values()) if indexed is not None else None,
        "retrieved_targets": sum(bool(ids) for ids in returned_ids.values()),
        "total_targets": len(targets), "targets": diagnostics,
    }
