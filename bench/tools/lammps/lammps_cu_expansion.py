"""运行纯铜晶格常数复现流程，或从已有产物离线重算。"""

import argparse
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from bench.workflows.cu_expansion import TEMPERATURES_K, analyze, reproduce


def main() -> int:
    """运行纯铜复现，或传入已有 run_dir 重算结果。

    reproduce 生成 LAMMPS 产物并与论文表 1 对比。analyze 读取已有日志，
    在原运行目录重写 comparison.json 和 comparison.csv。
    两个子命令均输出 JSON，成功返回 0，处理失败返回 1。
    """
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("reproduce", help="prepare inputs, run LAMMPS, and compare with Table 1")
    run.add_argument("--temperatures", metavar="K", nargs="+", type=int, choices=TEMPERATURES_K,
                     default=list(TEMPERATURES_K))
    run.add_argument("--equilibration-ps", type=int, default=5)
    run.add_argument("--production-ps", type=int, default=10)
    run.add_argument("--jobs", type=int, default=1, help="independent temperature jobs in parallel")
    post = commands.add_parser("analyze", help="recompute results from a completed run directory")
    post.add_argument("run_dir", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "reproduce":
            result = reproduce(args.temperatures, args.equilibration_ps, args.production_ps, args.jobs)
        else:
            result = analyze(args.run_dir)
    except (OSError, RuntimeError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 1
    print(json.dumps({"ok": True, **result}, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
