"""LAMMPS 可执行文件及其调用约定。"""

from pathlib import Path

from bench.tools.runtime import PROJECT_ROOT, run_process


LAMMPS_EXE = PROJECT_ROOT / "software/lammps/30Sep2026_update1/bin/lmp.exe"
RUNS_DIR = PROJECT_ROOT / ".cache/lammps/runs"
TIMEOUT_SECONDS = 30


def run_lammps(args: list[str], work_dir: Path, *, timeout_seconds: int = TIMEOUT_SECONDS) -> str:
    """使用给定参数在已有的 work_dir 下启动本地 LAMMPS。

    相对输入和输出路径以该目录为基准。成功时返回标准输出，超时或异常退出时抛出 RuntimeError。
    """
    result = run_process(LAMMPS_EXE, args, work_dir, timeout_seconds=timeout_seconds,
                         env_overrides={"OMP_NUM_THREADS": "1"})
    if result.timed_out:
        raise RuntimeError(f"LAMMPS exceeded {timeout_seconds} seconds. Run directory: {work_dir}")
    if not result.ok:
        detail = (result.stderr.strip() or result.stdout.strip())[-1500:]
        raise RuntimeError(f"LAMMPS exited with code {result.exit_code}. Run directory: {work_dir}\n{detail}")
    return result.stdout


def get_version() -> dict:
    """运行本地 LAMMPS 的 -h，返回解析出的版本和可执行文件路径。"""
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    output = run_lammps(["-h"], RUNS_DIR)
    prefix = "Large-scale Atomic/Molecular Massively Parallel Simulator - "
    version = next((line.removeprefix(prefix).strip() for line in output.splitlines()
                    if line.startswith(prefix)), None)
    if not version:
        raise RuntimeError("LAMMPS help output did not report a version.")
    return {"version": version, "executable": str(LAMMPS_EXE)}
