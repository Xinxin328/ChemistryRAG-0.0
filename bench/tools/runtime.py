"""本地进程执行约定，供软件适配层调用。"""

from dataclasses import dataclass
import os
from pathlib import Path
import subprocess
import time


PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class RunResult:
    """记录工作目录、退出码、耗时（秒）和标准输出、标准错误。超时的退出码为 None。"""

    work_dir: Path
    exit_code: int | None
    elapsed_seconds: float
    stdout: str
    stderr: str
    timed_out: bool = False

    @property
    def ok(self) -> bool:
        """进程在时限内以退出码 0 结束时返回 True。"""
        return not self.timed_out and self.exit_code == 0


def run_process(executable: Path, args: list[str], work_dir: Path, *,
                timeout_seconds: int, env_overrides: dict[str, str] | None = None) -> RunResult:
    """在已有的 work_dir 下运行指定可执行文件，按参数列表传参。

    在继承的环境上应用 env_overrides，并把子进程的 TEMP、TMP、TMPDIR 设为 work_dir。
    返回 RunResult。进程超时也会返回已捕获的输出，并将 timed_out 设为 True。
    """
    if not executable.is_file():
        raise FileNotFoundError(f"Executable not found: {executable}")
    env = os.environ.copy()
    env.update(env_overrides or {})
    env.update(TEMP=str(work_dir), TMP=str(work_dir), TMPDIR=str(work_dir))
    started = time.perf_counter()
    try:
        process = subprocess.run(
            [str(executable), *args], cwd=work_dir, env=env, stdin=subprocess.DEVNULL,
            capture_output=True, encoding="utf-8", errors="replace", timeout=timeout_seconds,
        )
    except subprocess.TimeoutExpired as error:
        # TimeoutExpired 的部分输出为字节串，即使正常输出已指定编码。
        stdout = (error.stdout or b"").decode("utf-8", errors="replace")
        stderr = (error.stderr or b"").decode("utf-8", errors="replace")
        return RunResult(work_dir, None, time.perf_counter() - started, stdout, stderr, timed_out=True)
    return RunResult(work_dir, process.returncode, time.perf_counter() - started, process.stdout, process.stderr)
