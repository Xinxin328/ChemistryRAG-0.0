"""查询本地 LAMMPS 版本，或计算双粒子 Lennard-Jones 势能。"""

import argparse
import json
from pathlib import Path
import sys
import tempfile

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from bench.tools.lammps.engine import LAMMPS_EXE, RUNS_DIR, get_version, run_lammps
from bench.tools.lammps.inputs import render_lj_pair
from bench.tools.lammps.outputs import read_thermo


def run_lj_pair(*, units: str, distance: float, epsilon: float, sigma: float, cutoff: float) -> dict:
    """以 LJ 约化单位计算双粒子初始构型的总势能。

    在 .cache/lammps/runs 下分配独立工作目录，写入 in.lj 并运行 LAMMPS 生成 log.lammps。
    检查日志确实给出了第零步的双粒子结果，再返回计算参数、势能和两个文件的路径。
    """
    parameters = dict(units=units, distance=distance, epsilon=epsilon, sigma=sigma, cutoff=cutoff)
    deck = render_lj_pair(**parameters)
    # 每次计算使用独立目录，便于复核，也避免并行调用覆盖输入或日志。
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    run_dir = Path(tempfile.mkdtemp(prefix="lj-", dir=RUNS_DIR))
    input_path = run_dir / "in.lj"
    log_path = run_dir / "log.lammps"
    input_path.write_text(deck, encoding="ascii")
    run_lammps(["-in", input_path.name, "-log", log_path.name, "-nocite"], run_dir)
    rows = read_thermo(log_path, ("Step", "Atoms", "PotEng"))
    if len(rows) != 1 or rows[0]["Step"] != 0 or rows[0]["Atoms"] != 2:
        raise RuntimeError(f"Expected one thermo row at step zero for two particles. Log: {log_path}")
    return {
        "parameters": parameters,
        "step": 0,
        "atoms": 2,
        "potential_energy": rows[0]["PotEng"],
        "energy_units": "reduced LJ",
        "input_file": str(input_path),
        "log_file": str(log_path),
    }


def main() -> int:
    """提供 version 和 run-lj 子命令，输出 JSON，成功返回 0，处理失败返回 1。"""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("version", help="report the installed executable and version")
    pair = commands.add_parser("run-lj", help="compute the energy of two LJ particles at step zero")
    pair.add_argument("--units", choices=["lj"], required=True)
    pair.add_argument("--distance", type=float, required=True, help="separation between particles")
    pair.add_argument("--epsilon", type=float, required=True, help="Lennard-Jones energy parameter")
    pair.add_argument("--sigma", type=float, required=True, help="Lennard-Jones distance parameter")
    pair.add_argument("--cutoff", type=float, required=True, help="interaction cutoff distance")
    args = parser.parse_args()
    try:
        if args.command == "version":
            result = get_version()
        else:
            result = run_lj_pair(units=args.units, distance=args.distance, epsilon=args.epsilon,
                                 sigma=args.sigma, cutoff=args.cutoff)
    except (OSError, RuntimeError, ValueError) as error:
        print(json.dumps({"ok": False, "error": str(error)}))
        return 1
    print(json.dumps({"ok": True, **result}, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
