"""Bench 的通用指标、算例判分及离线报告汇总入口。"""

import argparse
import json
import math
from pathlib import Path
from statistics import fmean
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bench.scoring.cu_evidence import normalize_formula
from bench.tools.lammps.outputs import read_custom_dump, read_thermo
from bench.tools.runtime import PROJECT_ROOT


CASE_ID = "lammps_lj_nvt_nve_001"
REFERENCE_FILE = PROJECT_ROOT / "bench/reference/cu_thermal_expansion_table1.json"
THERMO_COLUMNS = "Step Atoms Temp PotEng KinEng TotEng Press Volume Time Dt".split()

# LJ 参考协议。NVT 和 NVE 各 2000 步，以全局步号记录，两段共享切换点。
ATOM_COUNT = 256
NUMBER_DENSITY = 0.8442  # 约化数密度，按 Atoms / Volume 复算。
TIMESTEP = 0.002         # LJ 约化时间，日志时间应等于全局步号乘以步长。
NVT_STEPS = range(0, 2001, 100)       # 每 100 步一行，含首尾。
NVE_STEPS = range(2000, 4001, 100)    # 每 100 步一行，含首尾。
FRAME_STEPS = range(2000, 4001, 200)  # 只保留生产段轨迹，含首尾共 11 帧。

# 运行产物使用绝对容差。漂移阈值适用于 NVE 段每粒子的最大总能偏差。
TIMESTEP_ATOL = 1e-12
TIME_ATOL = 1e-9
DENSITY_ATOL = 1e-6
CONTINUITY_ATOL = 1e-7
ENERGY_SUM_ATOL = 1e-7
DRIFT_LIMIT = 0.001  # 从生产段首行起算，单位为 LJ 约化能量/粒子。

# 答案与本次产物独立重算的数值比对，单位同题面。零容差要求计数精确相等。
ANSWER_ABS_TOLERANCES = {
    "atom_count": 0,
    "nvt_steps": 0,
    "nve_steps": 0,
    "production_time": 1e-9,
    "mean_production_temperature": 1e-4,
    "max_energy_deviation_per_atom": 1e-7,
    "trajectory_frame_count": 0,
}
NUMERIC_FIELDS = tuple(ANSWER_ABS_TOLERANCES)
CITATION_TOPICS = ("lattice", "damping", "integration", "energy")

# 论文复现题从表 1 选三个温度点。Å 容差区分论文读数、日志汇报与物理复现偏差。
CU_PAPER_TEMPERATURES = (100, 500, 900)
CU_TABLE_ATOL = 5e-7  # 用于表中两个列的报值，采用各自的表头单位。
CU_REPORT_ATOL_A = 1e-6
CU_REPRODUCTION_ATOL_A = 0.003


def exact_match(actual: object, expected: object) -> bool:
    """使用同类型、原值相等判定精确匹配。文本的空白和大小写均保留。"""
    return type(actual) is type(expected) and actual == expected


def _finite_number(value: object) -> bool:
    """识别可判分的整数和有限浮点数，排除布尔值、字符串、NaN 与无穷。"""
    return type(value) is int or (type(value) is float and math.isfinite(value))


def numeric_match(actual: object, expected: object, *, abs_tol: float = 0,
                  rel_tol: float = 0) -> bool:
    """比较数值，容许误差取绝对容差和相对容差乘较大数值幅度中的较大者。"""
    if any(not _finite_number(tol) or tol < 0 for tol in (abs_tol, rel_tol)):
        raise ValueError("Numeric tolerances must be finite and non-negative.")
    if not (_finite_number(actual) and _finite_number(expected)):
        return False
    if actual == expected:
        return True
    if abs_tol == 0 and rel_tol == 0:
        return False
    return math.isclose(actual, expected, abs_tol=abs_tol, rel_tol=rel_tol)


def pass_at_k(n: int, c: int, k: int) -> float:
    """HumanEval 估计量。每题从 n 次独立尝试中选 k 次，估计至少一次通过的概率。

    n 是总尝试数，c 是通过数，k 是抽取次数。要求 0 <= c <= n 且 1 <= k <= n。
    """
    if any(type(value) is not int for value in (n, c, k)) or not (0 <= c <= n and 1 <= k <= n):
        raise ValueError("pass@k requires integer counts with 0 <= c <= n and 1 <= k <= n.")
    total = math.comb(n, k)
    # 先用整数减去全败组合，再做除法，保留很小的非零通过概率。
    return (total - math.comb(n - c, k)) / total


def summarize_pass_at_k(reports: list[dict], ks: list[int]) -> dict:
    """按题统计同一系统的 Agent 报告，再对各题的 pass@k 等权求平均。"""
    if not reports or not ks:
        raise ValueError("Provide at least one Agent report and one k.")
    system_fields = ("backend", "requested_model", "rag")
    case_counts: dict[str, list[int]] = {}
    seen_runs = set()
    system = {}
    for report in reports:
        if not isinstance(report, dict):
            raise ValueError("Each Agent report must be a JSON object.")
        current = {key: report.get(key) for key in system_fields}
        case_id, run_dir = report.get("case_id"), report.get("run_dir")
        passed = report.get("automatic_checks_passed")
        if (not all(isinstance(value, str) and value for value in
                    (current["backend"], current["requested_model"], case_id, run_dir))
                or type(current["rag"]) is not bool or type(passed) is not bool):
            raise ValueError("Expected Agent reports with run identity, backend, model, rag and automatic_checks_passed.")
        if not system:
            system = current
        elif current != system:
            raise ValueError("Aggregate one backend, requested model and RAG setting at a time.")
        run_path = Path(run_dir).resolve()
        if run_path in seen_runs:
            raise ValueError(f"Duplicate Agent run: {run_dir}")
        seen_runs.add(run_path)
        counts = case_counts.setdefault(case_id, [0, 0])
        counts[0] += 1
        counts[1] += passed

    cases = {}
    for case_id, (n, c) in sorted(case_counts.items()):
        scores = {}
        for k in ks:
            if type(k) is int and k > n:
                raise ValueError(f"{case_id} has {n} samples, fewer than k={k}.")
            scores[f"pass@{k}"] = pass_at_k(n, c, k)
        cases[case_id] = {"n": n, "c": c, **scores}
    return {**system, "cases": cases, **{
        f"pass@{k}": fmean(case[f"pass@{k}"] for case in cases.values()) for k in ks
    }}


def read_frames(path: Path) -> list[tuple[int, list[tuple[float, ...]]]]:
    """用共用轨迹解析器读取帧，并检查本题要求的原子类型和顺序。"""
    frames = []
    for frame in read_custom_dump(path):
        if (len(frame.rows) != ATOM_COUNT or frame.boundary != ("pp", "pp", "pp") or
                frame.columns != ("id", "type", "x", "y", "z")):
            raise ValueError("Unexpected trajectory atom count, boundary or columns for this case.")
        positions = []
        for atom_id, fields in enumerate(frame.rows, start=1):
            if fields[:2] != (str(atom_id), "1"):
                raise ValueError("Expected one row per atom in ascending id order, all type 1.")
            xyz = tuple(map(float, fields[2:]))
            if not all(map(math.isfinite, xyz)):
                raise ValueError("Trajectory coordinates must be finite.")
            positions.append(xyz)
        frames.append((frame.step, positions))
    return frames


def judge_artifacts(folder: Path) -> dict:
    """独立核验 LJ 算例的日志和轨迹，并用实际产物重算七项汇总值。"""
    nvt = read_thermo(folder / "nvt.log", THERMO_COLUMNS)
    nve = read_thermo(folder / "nve.log", THERMO_COLUMNS)
    if not nvt or not nve:
        raise ValueError("Both thermo tables must contain data.")
    frames = read_frames(folder / "traj.lammpstrj")
    drift = max(abs(row["TotEng"] - nve[0]["TotEng"]) for row in nve) / ATOM_COUNT
    rows = nvt + nve
    checks = {
        "thermo_steps": exact_match([r["Step"] for r in nvt], list(NVT_STEPS))
                        and exact_match([r["Step"] for r in nve], list(NVE_STEPS)),
        "timestep_and_time": all(
            numeric_match(r["Dt"], TIMESTEP, abs_tol=TIMESTEP_ATOL)
            and numeric_match(r["Time"], r["Step"] * r["Dt"], abs_tol=TIME_ATOL)
            for r in rows
        ),
        "atom_count_and_density": all(
            r["Atoms"] == ATOM_COUNT and r["Volume"] > 0
            and numeric_match(r["Atoms"] / r["Volume"], NUMBER_DENSITY, abs_tol=DENSITY_ATOL)
            for r in rows
        ),
        "state_continuity": all(numeric_match(nvt[-1][col], nve[0][col], abs_tol=CONTINUITY_ATOL)
                                for col in THERMO_COLUMNS[2:]),
        "total_energy_consistency": all(
            numeric_match(r["PotEng"] + r["KinEng"], r["TotEng"], abs_tol=ENERGY_SUM_ATOL) for r in rows
        ),
        "trajectory_frames_and_motion": exact_match([f[0] for f in frames], list(FRAME_STEPS))
                                        and frames[0][1] != frames[-1][1],
        "nve_energy_conservation": drift <= DRIFT_LIMIT,
    }
    return {
        "execution_checks_passed": all(checks.values()),
        "execution_checks": checks,
        "summary": {
            "atom_count": int(nve[0]["Atoms"]),
            "nvt_steps": int(nvt[-1]["Step"] - nvt[0]["Step"]),
            "nve_steps": int(nve[-1]["Step"] - nve[0]["Step"]),
            "production_time": nve[-1]["Time"] - nve[0]["Time"],
            "mean_production_temperature": fmean(r["Temp"] for r in nve),
            "max_energy_deviation_per_atom": drift,
            "trajectory_frame_count": len(frames),
        },
    }


def judge_answer(answer: dict, observed: dict) -> dict[str, bool]:
    """对照本次产物重算值判断各字段是否在对应容差内。"""
    return {key: numeric_match(answer.get(key), value, abs_tol=ANSWER_ABS_TOLERANCES.get(key, 0))
            for key, value in observed.items()}


def score_lammps(folder: Path | None, answer: dict | None = None, *,
                 evidence_ids: set[str] | None = None) -> dict:
    """给 Agent 和 CLI 提供同一套 LJ 评分，可额外核对引用 ID 的来源。"""
    score = {"execution_checks_passed": False, "numeric_match": {}, "automatic_checks_passed": False}
    if evidence_ids is not None:
        citations = answer.get("citations", []) if answer else []
        score["citation_ids_seen_by_topic"] = {
            topic: any(citation["topic"] == topic and bool(citation["evidence_ids"])
                       and set(citation["evidence_ids"]) <= evidence_ids
                       for citation in citations)
            for topic in CITATION_TOPICS
        }
    if folder is None:
        return {**score, "grading_error": "当前输入没有成功运行的产物。"}
    try:
        result = judge_artifacts(folder)
        matches = judge_answer(answer, result["summary"]) if answer is not None else {}
    except (OSError, ValueError, OverflowError) as error:
        return {**score, "grading_error": str(error)}
    # 产物检查和全部数值字段均通过时计为 Agent 自动通过，引用语义按题面人工核查。
    return {**score, **result, "numeric_match": matches,
            "automatic_checks_passed": result["execution_checks_passed"] and bool(matches) and all(matches.values())}


def compare_to_table1(measured_points: list[dict]) -> dict:
    """按温度与论文表 1 对照纯铜晶格常数，报告偏差和相对增幅。"""
    reference = json.loads(REFERENCE_FILE.read_text(encoding="utf-8"))["lattice_A_by_temperature_K"]
    points = []
    for measured in measured_points:
        temperature = measured["target_temperature_K"]
        if str(temperature) not in reference:
            raise ValueError(f"Table 1 has no reference value at {temperature} K.")
        paper_lattice = reference[str(temperature)]
        point = dict(measured)
        count = point.pop("sample_count")
        point.update(paper_lattice_A=paper_lattice, difference_A=point["lattice_A"] - paper_lattice,
                     sample_count=count)
        points.append(point)
    if not points:
        raise ValueError("Provide at least one measured temperature.")
    # 纯铜算例记录偏差（Å），基准未设二值通过阈值。
    result = {"points": points, "max_abs_difference_A": max(abs(p["difference_A"]) for p in points)}
    if len(points) > 1:
        low, high = points[0], points[-1]
        result["lattice_increase_pct"] = 100 * (high["lattice_A"] / low["lattice_A"] - 1)
        result["paper_lattice_increase_pct"] = 100 * (high["paper_lattice_A"] / low["paper_lattice_A"] - 1)
    return result


def _paper_fields(submitted: dict, reference: dict, *, formula: bool = False) -> dict:
    """逐字段对照原文，缺失答案记为 null。"""
    matches = {}
    for key, expected in reference.items():
        actual = submitted.get(key)
        if actual is None:
            matches[key] = None
        elif isinstance(expected, str):
            matches[key] = isinstance(actual, str) and (
                normalize_formula(actual) == normalize_formula(expected) if formula
                else actual.strip().casefold() == expected.casefold()
            )
        else:
            matches[key] = numeric_match(actual, expected)
    return matches


def _cu_rubric(checks: dict, retrieval: dict, method: dict, formulas: dict, table: dict,
               manual: dict | None) -> dict:
    """100 分制，按各阶段的有效产物和独立核验结果给分。"""
    required = retrieval["total_targets"]
    components = {
        "ingestion": {
            "fresh_snapshot": (10 * checks["fresh_ingestion_tested"], 10),
            "indexed_coverage": (15 * (retrieval["indexed_targets"] or 0) / required, 15),
        },
        "retrieval": {"evidence_recalled": (25 * retrieval["retrieved_targets"] / required, 25)},
        "source_extraction": {
            "method": (9 * fmean(bool(value) for value in method.values()), 9),
            "equations": (9 * fmean(fmean(bool(value) for value in fields.values())
                                   for fields in formulas.values()), 9),
            "table": (9 * fmean(bool(value) for column in table.values() for value in column.values()), 9),
            "citations": (3 * checks["citations_from_run"], 3),
        },
        "simulation": {
            "valid_logs": (5 * checks["simulation_completed"], 5),
            "protocol": (5 * bool(checks["simulation_protocol"]), 5),
            "reported_measurements": (5 * bool(checks["reported_measurements"]), 5),
            "reproduction_tolerance": (5 * bool(checks["reproduction_tolerance"]), 5),
        },
    }
    if manual is not None:
        total = manual["total_targets"]
        components["retrieval"] = {
            "paper_evidence_recalled": (15 * retrieval["retrieved_targets"] / required, 15),
            "manual_sections_recalled": (8 * manual["retrieved_targets"] / total, 8),
            "manual_sections_cited": (2 * manual["cited_targets"] / total, 2),
        }
    stages = {}
    for name, items in components.items():
        scored = {key: {"points": round(earned, 2), "max_points": maximum}
                  for key, (earned, maximum) in items.items()}
        stages[name] = {"points": round(sum(item["points"] for item in scored.values()), 2),
                        "max_points": sum(item["max_points"] for item in scored.values()), "items": scored}
    return {"total": round(sum(stage["points"] for stage in stages.values()), 2), "max_total": 100,
            "stages": stages}


def score_cu_reproduction(measured: dict | None, answer: dict | None, *, reference: dict,
                          ingestion: dict, retrieval: dict, evidence_pages: dict[str, list[int]],
                          opened_pages: set[int], manual: dict | None = None) -> dict:
    """分别核验入库、检索、原文提取和复现，允许提交部分结果。"""
    submitted = answer or {}
    cited = submitted.get("evidence_ids", [])
    temperatures = CU_PAPER_TEMPERATURES
    method = _paper_fields(submitted.get("paper_method") or {}, reference["paper_method"])
    formulas = {
        number: _paper_fields((submitted.get("paper_equations") or {}).get(number) or {}, expected, formula=True)
        for number, expected in reference["paper_equations"].items()
    }
    table = {}
    for key, ref_field in (("paper_lattice_A", "lattice_A_by_temperature_K"),
                           ("paper_thermal_expansion_1e5", "thermal_expansion_1e5_by_temperature_K")):
        values = submitted.get(key) or {}
        table[key] = {
            str(t): None if values.get(str(t)) is None else
            numeric_match(values[str(t)], reference[ref_field][str(t)], abs_tol=CU_TABLE_ATOL)
            for t in temperatures
        }
    target_page = reference["pdf_page"]
    paper_method = reference["paper_method"]
    checks = {
        "pdf_ingested": ingestion["status"] in ("published", "reused"),
        "fresh_ingestion_tested": ingestion["status"] == "published",
        "index_complete": retrieval["indexed_targets"] == retrieval["total_targets"],
        "retrieval_complete": retrieval["retrieved_targets"] == retrieval["total_targets"],
        "citations_from_run": bool(cited) and all(key in evidence_pages for key in cited)
                              and any(target_page in evidence_pages[key] for key in cited),
        "paper_method": all(method.values()),
        "paper_equations": all(all(fields.values()) for fields in formulas.values()),
        "paper_table": all(all(fields.values()) for fields in table.values()),
        "simulation_completed": False,
        "simulation_protocol": None,
        "reported_measurements": None,
        "reproduction_tolerance": None,
    }
    result = {"automatic_checks_passed": False, "paper_reproduction_checks": checks,
              "ingestion": ingestion, "retrieval": retrieval,
              "source_extraction": {"method": method, "equations": formulas, "table": table,
                                    "pdf_fallback_used": target_page in opened_pages}}
    if manual is not None:
        result["manual_retrieval"] = manual
        checks["manual_retrieval_complete"] = manual["retrieved_targets"] == manual["total_targets"]
        checks["manual_citations_complete"] = manual["cited_targets"] == manual["total_targets"]
    if measured is not None:
        compared = compare_to_table1(measured["points"])
        result["comparison"] = compared
        points = {point["target_temperature_K"]: point for point in compared["points"]}
        checks["simulation_completed"] = sorted(points) == list(temperatures)
        protocols = measured.get("protocols") or {"shared": measured}
        checks["simulation_protocol"] = checks["simulation_completed"] and all(
            protocol["atoms"] == paper_method["atom_count"]
            and numeric_match(protocol["timestep_ps"], paper_method["timestep_fs"] / 1000, abs_tol=1e-12)
            and numeric_match(protocol["target_pressure_bar"], paper_method["pressure_bar"], abs_tol=1e-9)
            and protocol["potential"] == "Cu_mishin1.eam.alloy"
            for protocol in protocols.values()
        )
        if checks["simulation_completed"]:
            reported = submitted.get("measured_lattice_A") or {}
            if reported:
                checks["reported_measurements"] = all(
                    numeric_match(reported.get(str(t)), points[t]["lattice_A"], abs_tol=CU_REPORT_ATOL_A)
                    for t in temperatures
                )
            checks["reproduction_tolerance"] = compared["max_abs_difference_A"] <= CU_REPRODUCTION_ATOL_A
    result["score"] = _cu_rubric(checks, retrieval, method, formulas, table, manual)
    result["automatic_checks_passed"] = all(checks.values())
    return result


def _read_json(path: Path):
    """读取调用方指定的本地 JSON 文件，兼容 UTF-8 BOM。"""
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _lammps_result(artifacts: Path, answer_path: Path | None) -> tuple[dict, bool]:
    """生成与原 bench/run.py 一致的结果字段和通过条件。"""
    answer = _read_json(answer_path) if answer_path is not None else None
    if answer_path is not None and not isinstance(answer, dict):
        raise ValueError("The answer must be a JSON object.")
    result = score_lammps(artifacts, answer)
    if "grading_error" in result:
        raise ValueError(result["grading_error"])
    passed = result.pop("automatic_checks_passed")
    matches = result.pop("numeric_match")
    if answer_path is None:
        passed = result["execution_checks_passed"]
    else:
        result["numeric_match"] = matches
    return {"case_id": CASE_ID, **result}, passed


def main(argv: list[str] | None = None, *, lammps_only: bool = False) -> int:
    """统一命令行入口，按子命令核验产物、对照论文数据或汇总 Agent 报告。"""
    parser = argparse.ArgumentParser(description=__doc__)
    if lammps_only:
        lammps = parser
        lammps.set_defaults(command="lammps")
    else:
        commands = parser.add_subparsers(dest="command", required=True)
        lammps = commands.add_parser("lammps", help="score LJ benchmark artifacts and optional answer")
        cu = commands.add_parser("cu", help="compare measured Cu lattice constants with Table 1")
        cu.add_argument("--measurements", type=Path, required=True, help="JSON array of points or a report containing points")
        aggregate = commands.add_parser("pass-at-k", help="summarize independent Agent report.json samples")
        aggregate.add_argument("reports", nargs="+", type=Path)
        aggregate.add_argument("--k", action="append", type=int, help="sample count for one metric, repeat for more (default 1)")
    lammps.add_argument("--artifacts", type=Path, required=True, help="directory containing two logs and the trajectory")
    lammps.add_argument("--answer", type=Path, help="JSON answer with the seven summary fields")
    args = parser.parse_args(argv)
    try:
        passed = True
        if args.command == "lammps":
            result, passed = _lammps_result(args.artifacts, args.answer)
        elif args.command == "cu":
            data = _read_json(args.measurements)
            points = data.get("points") if isinstance(data, dict) else data
            if not isinstance(points, list):
                raise ValueError("Provide a JSON array of measured points or a report with points.")
            result = compare_to_table1(points)
        else:
            result = summarize_pass_at_k([_read_json(path) for path in args.reports], args.k or [1])
    except (OSError, ValueError, OverflowError, KeyError, TypeError) as error:
        result = {"error": str(error)}
        if args.command == "lammps":
            result = {"case_id": CASE_ID, "execution_checks_passed": False, **result}
        print(json.dumps(result))
        return 1
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
