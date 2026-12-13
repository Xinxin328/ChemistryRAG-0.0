"""执行模型生成的纯铜 LAMMPS 输入，并记录从输入读取的协议。"""

from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import tempfile

from bench.metrics import CU_PAPER_TEMPERATURES
from bench.tools.lammps.engine import run_lammps
from bench.workflows.cu_expansion import POTENTIAL, POTENTIAL_SHA256, THERMO_COLUMNS, read_copper_run


_THERMO_LABELS = dict(zip("step atoms temp press lx ly lz vol".split(), THERMO_COLUMNS, strict=True))
_STATIC = {
    "units": ["metal"], "dimension": ["3"], "atom_style": ["atomic"],
    "boundary": ["p", "p", "p"], "pair_style": ["eam/alloy"],
    "pair_coeff": ["*", "*", POTENTIAL.name, "Cu"], "create_atoms": ["1", "box"],
}
_PARAMETERIZED = {"lattice", "region", "create_box", "mass", "velocity", "timestep", "fix", "thermo",
                  "thermo_style", "thermo_modify", "neighbor", "neigh_modify"}
_REQUIRED = {*_STATIC, "lattice", "region", "create_box", "velocity", "timestep", "fix", "thermo", "thermo_style"}
_REQUIRED.difference_update({"dimension", "atom_style", "boundary"})  # LAMMPS 的三个相关默认值。


def _real(word: str, lo: float, hi: float) -> float:
    """解析并约束 LAMMPS 数字常量。"""
    value = float(word)
    if not lo <= value <= hi:
        raise ValueError(f"数字须位于 {lo} 到 {hi} 之间。")
    return value


def _options(args: list[str], supported: dict[str, set[str]]) -> bool:
    """检查仅由受支持的键、值组成的一组开关。"""
    return len(args) % 2 == 0 and all(value in supported.get(key, set())
                                      for key, value in zip(args[::2], args[1::2], strict=True))


def _validate_thermo_modify(args: list[str]) -> None:
    """允许有限的输出格式和刷新开关。"""
    while args:
        if args[:2] == ["format", "float"] and len(args) >= 3 and re.fullmatch(r"%[-+0]?\d{0,2}(?:\.\d{1,2})?[eEfFgG]", args[2]):
            args = args[3:]
        elif len(args) >= 2 and _options(args[:2], {"flush": {"yes", "no"}, "norm": {"yes", "no"}}):
            args = args[2:]
        else:
            raise ValueError("thermo_modify 使用了不支持的选项。")


def _read_setup(commands: dict[str, list[str]], phase_steps: list[int], temperature: int) -> dict:
    """核对可执行的设置，并从模型提交中提取独立验收要用的参数。"""
    if _REQUIRED - commands.keys():
        raise ValueError(f"输入缺少命令：{', '.join(sorted(_REQUIRED - commands.keys()))}。")
    lattice, region, fix, velocity = (commands[name] for name in ("lattice", "region", "fix", "velocity"))
    if len(lattice) != 2 or lattice[0] != "fcc":
        raise ValueError("此执行器支持立方 FCC 单元素晶格。")
    _real(lattice[1], 2.5, 5)
    if len(region) not in (8, 10) or region[1] != "block" or region[8:] not in ([], ["units", "lattice"]):
        raise ValueError("region 须给出以晶格为单位的 block。")
    coords = [_real(word, -16, 16) for word in region[2:8]]
    widths = [hi - lo for lo, hi in zip(coords[::2], coords[1::2], strict=True)]
    if len(set(widths)) != 1 or not widths[0].is_integer() or not 4 <= widths[0] <= 12:
        raise ValueError("盒子须为每边 4 到 12 个晶胞的立方体。")
    cells = int(widths[0])
    if commands["create_box"] != ["1", region[0]]:
        raise ValueError("create_box 须使用已定义的区域和一个原子类型。")
    if (len(fix) != 11 or fix[1:4] != ["all", "npt", "temp"] or fix[7] != "iso"):
        raise ValueError("执行器支持一个全体系等温、等压 NPT fix。")
    if any(_real(word, 1, 1500) != temperature for word in fix[4:6]):
        raise ValueError("NPT 的目标温度须与该输入在工具参数中对应的温度一致。")
    pressure = _real(fix[8], -5000, 5000)
    if _real(fix[9], -5000, 5000) != pressure:
        raise ValueError("此执行器只支持恒定目标压力。")
    for word in (fix[6], fix[10]):
        _real(word, 0.001, 100)
    if (len(velocity) < 4 or velocity[:2] != ["all", "create"]
            or not _options(velocity[4:], {"mom": {"yes", "no"}, "rot": {"yes", "no"},
                                           "dist": {"gaussian", "uniform"}, "loop": {"all", "local", "geom"}})):
        raise ValueError("velocity 须使用全体系 create 及受支持的开关。")
    _real(velocity[2], 1, 1500)
    if not 1 <= int(velocity[3]) < 2**31:
        raise ValueError("velocity 随机种子超出范围。")

    interval = int(commands["thermo"][0])
    if not 10 <= interval <= 10000 or any(steps % interval or steps < 2 * interval for steps in phase_steps):
        raise ValueError("两段 run 步数须与 thermo 间隔对齐，且每段至少有两次采样。")
    if len(commands["timestep"]) != 1 or len(commands["thermo"]) != 1:
        raise ValueError("timestep 与 thermo 各须一个参数。")
    thermo = commands["thermo_style"]
    if thermo[:1] != ["custom"] or len(thermo[1:]) != len(_THERMO_LABELS) or set(thermo[1:]) != set(_THERMO_LABELS):
        raise ValueError("thermo_style 须记录步数、原子数、温压、三轴边长和体积。")
    if "mass" in commands:
        mass = commands["mass"]
        if len(mass) != 2 or mass[0] != "1":
            raise ValueError("mass 只支持单一原子类型。")
        _real(mass[1], 1, 300)
    if "neighbor" in commands:
        neighbor = commands["neighbor"]
        if len(neighbor) != 2 or neighbor[1] != "bin":
            raise ValueError("neighbor 只支持 bin。")
        _real(neighbor[0], 0.1, 3)
    if "neigh_modify" in commands:
        if not _options(commands["neigh_modify"], {"delay": {"0", "5", "10"}, "every": {"1", "2", "5"},
                                                  "check": {"yes", "no"}}):
            raise ValueError("neigh_modify 使用了不支持的选项。")
    if "thermo_modify" in commands:
        _validate_thermo_modify(commands["thermo_modify"])
    return {
        "atoms": 4 * cells**3, "cells_per_axis": cells, "potential": POTENTIAL.name,
        "timestep_ps": _real(commands["timestep"][0], 0.00025, 0.004), "target_pressure_bar": pressure,
        "equilibration_steps": phase_steps[0], "production_steps": phase_steps[1],
        "sampling_interval_steps": interval, "thermo_columns": [_THERMO_LABELS[key] for key in thermo[1:]],
    }


def validate_copper_deck(content: str, temperature: int) -> tuple[str, dict]:
    """只允许铜算例所需的有限语法，返回将实际执行的输入和协议。"""
    if not isinstance(content, str) or not content.strip() or len(content) > 12000:
        raise ValueError("输入须为非空文本且不超过 12000 字符。")
    commands = {}
    lines = []
    phases = []
    steps = []
    for index, raw in enumerate(content.splitlines(), 1):
        line = raw.partition("#")[0].strip()
        if not line:
            continue
        if not re.fullmatch(r"[A-Za-z0-9_.*+/% \t-]+", line):
            raise ValueError(f"第 {index} 行包含不支持的字符。每行只接受一条命令和常量参数。")
        name, *args = line.split()
        if name == "log" and len(args) == 1 and args[0] in {"equilibration.log", "production.log"}:
            phases.append(args[0])
        elif name == "run" and len(args) == 1 and re.fullmatch(r"\d{1,5}", args[0]):
            phases.append("run")
            steps.append(int(args[0]))
        elif (not steps and name not in commands and args
              and ((name in _STATIC and args == _STATIC[name]) or name in _PARAMETERIZED)):
            commands[name] = args
        else:
            raise ValueError(f"第 {index} 行的 {name} 命令或参数超出本执行器支持范围。")
        lines.append(" ".join((name, *args)))
    if phases != ["equilibration.log", "run", "production.log", "run"] or sum(steps) > 30000:
        raise ValueError("请按顺序写平衡日志和生产日志，分别执行一次 run，总步数最多 30000。")
    return "\n".join(lines) + "\n", _read_setup(commands, steps, temperature)


def run_copper_decks(inputs: dict[str, str], directory: Path) -> dict:
    """写入模型自己生成的三份输入，使用固定的 LAMMPS 程序执行并复核日志。"""
    temperatures = CU_PAPER_TEMPERATURES
    if not isinstance(inputs, dict) or set(inputs) != {str(t) for t in temperatures}:
        raise ValueError("请提交以 100、500、900 为键的三个独立输入。")
    decks, protocols = {}, {}
    for t in temperatures:
        try:
            decks[t], protocols[str(t)] = validate_copper_deck(inputs[str(t)], t)
        except (ValueError, IndexError, OverflowError) as error:
            raise ValueError(f"{t} K 输入校验失败：{error}") from error
    if hashlib.sha256(POTENTIAL.read_bytes()).hexdigest() != POTENTIAL_SHA256:
        raise ValueError("随包的 EAM 势文件校验失败。")
    folder = Path(tempfile.mkdtemp(prefix="decks-", dir=directory))
    (folder / "run.json").write_text(json.dumps({
        "temperatures_K": temperatures, "protocols": protocols,
    }, indent=2) + "\n", encoding="utf-8")

    def simulate(temperature: int) -> None:
        work = folder / f"T{temperature:04d}K"
        work.mkdir()
        shutil.copyfile(POTENTIAL, work / POTENTIAL.name)
        (work / "in.cu").write_text(decks[temperature], encoding="ascii")
        try:
            screen = run_lammps(["-in", "in.cu", "-log", "none", "-nocite"], work, timeout_seconds=300)
        except RuntimeError as error:
            (work / "run_error.txt").write_text(str(error), encoding="utf-8")
            raise
        (work / "screen.txt").write_text(screen, encoding="utf-8")

    with ThreadPoolExecutor(max_workers=len(temperatures)) as pool:
        list(pool.map(simulate, temperatures))
    return read_copper_run(folder)
