"""首道 LAMMPS Bench 的兼容评分入口。统一实现位于 bench/metrics.py。"""

from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bench.metrics import (
    ATOM_COUNT, CASE_ID, DRIFT_LIMIT, FRAME_STEPS, NVE_STEPS, NVT_STEPS, THERMO_COLUMNS,
    judge_answer, judge_artifacts, main as metrics_main, read_frames,
)


__all__ = [
    "ATOM_COUNT", "CASE_ID", "DRIFT_LIMIT", "FRAME_STEPS", "NVE_STEPS", "NVT_STEPS",
    "THERMO_COLUMNS", "judge_answer", "judge_artifacts", "read_frames", "main",
]


def main() -> int:
    """用原有参数调用统一评分入口中的 LAMMPS 子命令。"""
    return metrics_main(lammps_only=True)


if __name__ == "__main__":
    raise SystemExit(main())
