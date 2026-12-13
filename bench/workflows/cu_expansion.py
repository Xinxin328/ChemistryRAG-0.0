"""编排 Anciaux 等人（2012）表 1 的纯铜算例。"""

from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
from statistics import fmean
import sys
import tempfile

from bench.metrics import compare_to_table1
from bench.tools.analysis import cubic_lattice_stats
from bench.tools.lammps.engine import LAMMPS_EXE, RUNS_DIR, get_version, run_lammps
from bench.tools.lammps.inputs import FccNptSpec, render_fcc_npt
from bench.tools.lammps.outputs import read_thermo


WORK_ROOT = RUNS_DIR / "cu-expansion"
# 固定随包 EAM1 的文件和哈希，避免换成同名或相近的铜势后仍与论文数值比较。
POTENTIAL = LAMMPS_EXE.parent.parent / "Potentials/Cu_mishin1.eam.alloy"
POTENTIAL_SHA256 = "16cf6f37be9a51510e0496831d9fac00fca3f2d90c03652250b085cba1de8345"
PAPER_DOI = "10.1016/j.cma.2011.01.012"
TEMPERATURES_K = tuple(range(100, 901, 100))
CELLS_PER_AXIS = 10
ATOM_COUNT = 4 * CELLS_PER_AXIS**3
INITIAL_LATTICE_A = 3.615
# metal 单位使用 ps、Å、K 和 bar。0.001 ps 对应论文给出的 1 fs 步长。
STEP_PS = 0.001
SAMPLE_INTERVAL = 100  # 以步计，生产段每 0.1 ps 记录一次。
# 温压阻尼来自本项目的复现设置，随运行清单保存。
TDAMP_PS = 0.1
PDAMP_PS = 1.0
THERMO_COLUMNS = "Step Atoms Temp Press Lx Ly Lz Volume".split()


def _write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def _temperature_dir(work_dir: Path, temperature: int) -> Path:
    return work_dir / f"T{temperature:04d}K"


def _measure_temperature(temperature: int, manifest: dict, work_dir: Path) -> dict:
    """验证单温度的两段日志，并按生产段体积统计晶格常数。"""
    folder = _temperature_dir(work_dir, temperature)
    start, steps = manifest["equilibration_steps"], manifest["production_steps"]
    interval = manifest["sampling_interval_steps"]
    columns = manifest.get("thermo_columns", THERMO_COLUMNS)
    equil = read_thermo(folder / "equilibration.log", columns)
    production = read_thermo(folder / "production.log", columns)
    if ([r["Step"] for r in equil] != list(range(0, start + 1, interval)) or
            [r["Step"] for r in production] != list(range(start, start + steps + 1, interval))):
        raise ValueError(f"Equilibration or production steps do not match the protocol at {temperature} K.")
    if any(r["Atoms"] != manifest["atoms"] or r["Lx"] <= 0 or r["Volume"] <= 0 or r["Temp"] <= 0 or
           not math.isclose(r["Lx"], r["Ly"], rel_tol=1e-9) or not math.isclose(r["Lx"], r["Lz"], rel_tol=1e-9) or
           not math.isclose(r["Lx"] * r["Ly"] * r["Lz"], r["Volume"], rel_tol=1e-9) for r in equil + production):
        raise ValueError(f"Thermo samples contain an invalid atom count, temperature, or box at {temperature} K.")
    # 生产段首行与平衡段末行是同一状态，去掉后再统计生产采样。
    rows = production[1:]
    return {
        "target_temperature_K": temperature,
        "mean_temperature_K": fmean(r["Temp"] for r in rows),
        "mean_pressure_bar": fmean(r["Press"] for r in rows),
        **cubic_lattice_stats((r["Volume"] for r in rows), cells_per_axis=manifest["cells_per_axis"]),
    }


def read_copper_run(work_dir: Path) -> dict:
    """复核运行清单和日志，返回实测值供 Agent 或评测器使用。"""
    manifest = json.loads((work_dir / "run.json").read_text(encoding="utf-8"))
    protocols = manifest.get("protocols")
    measured = [_measure_temperature(t, protocols[str(t)] if protocols else manifest, work_dir)
                for t in manifest["temperatures_K"]]
    return {**manifest, "run_dir": str(work_dir), "points": measured}


def analyze(work_dir: Path) -> dict:
    """从已有日志重算对照结果，在原运行目录写出 comparison.json 和 CSV。"""
    work_dir = work_dir.resolve()
    if work_dir.parent != WORK_ROOT.resolve():
        raise ValueError(f"Run directory must be directly under {WORK_ROOT}.")
    measured = read_copper_run(work_dir)
    report = {**measured, **compare_to_table1(measured["points"])}
    _write_json(work_dir / "comparison.json", report)
    with (work_dir / "comparison.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(report["points"][0]))
        writer.writeheader()
        writer.writerows(report["points"])
    return report


def run_copper(temperatures: list[int], equilibration_ps: int, production_ps: int, jobs: int = 1, *,
               cells_per_axis: int = CELLS_PER_AXIS, timestep_ps: float = STEP_PS,
               pressure_bar: float = 0, work_root: Path = WORK_ROOT) -> Path:
    """按显式参数运行纯铜 FCC NPT，保留生成的输入和日志。"""
    temperatures = sorted(set(temperatures))
    if not temperatures or any(t not in TEMPERATURES_K for t in temperatures):
        raise ValueError("Choose at least one temperature at 100 K increments from 100 to 900 K.")
    if equilibration_ps < 1 or production_ps < 1 or not (1 <= jobs <= (os.cpu_count() or 1)):
        raise ValueError("Run durations must be positive, and jobs must be between 1 and the logical CPU count.")
    if type(cells_per_axis) is not int or cells_per_axis < 1 or not math.isfinite(timestep_ps) or timestep_ps <= 0:
        raise ValueError("Cell count and timestep must be positive.")
    if not math.isfinite(pressure_bar):
        raise ValueError("Pressure must be finite.")
    equil_steps = round(equilibration_ps / timestep_ps)
    production_steps = round(production_ps / timestep_ps)
    if any(steps < 2 * SAMPLE_INTERVAL or steps % SAMPLE_INTERVAL for steps in (equil_steps, production_steps)):
        raise ValueError("Simulation durations must align with the thermo sampling interval.")
    with POTENTIAL.open("rb") as handle:
        digest = hashlib.file_digest(handle, "sha256").hexdigest()
    if digest != POTENTIAL_SHA256:
        raise ValueError(f"The bundled Mishin EAM1 file has an unexpected SHA256: {digest}")

    # 本次扫描只复制一份势文件，子任务用相对路径读取，输入和日志各自分开。
    work_root.mkdir(parents=True, exist_ok=True)
    work_dir = Path(tempfile.mkdtemp(prefix="run-", dir=work_root))
    shutil.copyfile(POTENTIAL, work_dir / POTENTIAL.name)
    manifest = {
        "paper_doi": PAPER_DOI, "target": "Section 2, Table 1: lattice constants of FCC copper",
        "lammps": get_version(), "potential": POTENTIAL.name, "potential_sha256": digest,
        "temperatures_K": temperatures, "atoms": 4 * cells_per_axis**3, "cells_per_axis": cells_per_axis,
        "initial_lattice_A": INITIAL_LATTICE_A, "target_pressure_bar": pressure_bar, "timestep_ps": timestep_ps,
        "temperature_damping_ps": TDAMP_PS, "pressure_damping_ps": PDAMP_PS,
        "equilibration_steps": equil_steps, "production_steps": production_steps,
        "sampling_interval_steps": SAMPLE_INTERVAL, "seed_rule": "87287 + temperature_K",
        "concurrent_jobs": min(jobs, len(temperatures)),
    }
    _write_json(work_dir / "run.json", manifest)

    def simulate(temperature: int) -> int:
        folder = _temperature_dir(work_dir, temperature)
        folder.mkdir()
        spec = FccNptSpec(
            element="Cu", potential_file=POTENTIAL.name, cells_per_axis=cells_per_axis,
            initial_lattice_A=INITIAL_LATTICE_A, temperature_K=temperature, pressure_bar=pressure_bar,
            timestep_ps=timestep_ps, temperature_damping_ps=TDAMP_PS, pressure_damping_ps=PDAMP_PS,
            seed=87287 + temperature, equilibration_steps=equil_steps, production_steps=production_steps,
            sampling_interval_steps=SAMPLE_INTERVAL,
        )
        (folder / "in.cu").write_text(render_fcc_npt(spec), encoding="ascii")
        run_lammps(["-in", "in.cu", "-log", "none", "-screen", "screen.txt", "-nocite"],
                   folder, timeout_seconds=900)
        return temperature

    # 进度写标准错误，标准输出仅用于返回 JSON，便于工具调用方读取。
    print(f"Run directory: {work_dir}", file=sys.stderr, flush=True)
    with ThreadPoolExecutor(max_workers=manifest["concurrent_jobs"]) as executor:
        running = [executor.submit(simulate, temperature) for temperature in temperatures]
        for future in as_completed(running):
            print(f"Completed {future.result()} K", file=sys.stderr, flush=True)
    return work_dir


def reproduce(temperatures: list[int], equilibration_ps: int, production_ps: int, jobs: int = 1) -> dict:
    """执行既有的零压复现设置并与论文表 1 对照。"""
    return analyze(run_copper(temperatures, equilibration_ps, production_ps, jobs))
