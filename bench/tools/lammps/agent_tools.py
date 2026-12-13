"""供 LJ Bench Agent 使用的手册检索、LAMMPS 执行和产物读取接口。"""

from contextlib import redirect_stdout
from pathlib import Path
import re
from statistics import fmean
import sys

from bench.tools.lammps.engine import run_lammps
from bench.tools.lammps.outputs import read_custom_dump, read_thermo


MANUAL_ID = "manual_lammps_30Sep2026_update1"
THERMO_COLUMNS = "Step Atoms Temp PotEng KinEng TotEng Press Volume Time Dt".split()
ARTIFACTS = ("nvt.log", "nve.log", "traj.lammpstrj")
# 这些指令只处理算例内部数据。涉及输入样式、规模或文件的指令在下方逐项校验。
ORDINARY = {
    "dimension", "atom_style", "boundary", "mass", "pair_coeff", "pair_modify",
    "velocity", "timestep", "thermo_style",
}
FLOAT_FORMAT = re.compile(r"%[-+0]?\d{0,2}(?:\.\d{1,2})?[eEfFgG]")


def _is_count(value: str, minimum: int, maximum: int) -> bool:
    """判断输入标记是否为范围内的十进制整数。"""
    return value.isdecimal() and len(value) <= 8 and minimum <= int(value) <= maximum


def _allowed_options(tokens: list[str], options: set[str]) -> bool:
    """检查键值对选项，避免引入未登记的 LAMMPS 子命令。"""
    return bool(tokens) and len(tokens) % 2 == 0 and set(tokens[::2]) <= options


def _valid_command(command: str, args: list[str]) -> bool:
    """检查首题需要的 LJ 指令及其受限参数。"""
    match command:
        case "units":
            return args == ["lj"]
        case "lattice":
            return len(args) == 2 and args[0] == "fcc" and 0.1 <= float(args[1]) <= 2
        case "region":
            if len(args) not in (8, 10) or args[1] != "block":
                return False
            bounds = list(map(float, args[2:8]))
            return (args[8:] in ([], ["units", "lattice"], ["units", "box"])
                    and all(-16 <= lo < hi <= 16 and hi - lo <= 8
                            for lo, hi in zip(bounds[::2], bounds[1::2])))
        case "create_box":
            return len(args) == 2 and _is_count(args[0], 1, 4)
        case "create_atoms":
            return ((len(args) == 2 and args[1] == "box")
                    or (len(args) == 3 and args[1] == "region"))
        case "pair_style":
            return len(args) == 2 and args[0] == "lj/cut" and 0 < float(args[1]) <= 5
        case "neighbor":
            return len(args) == 2 and 0 <= float(args[0]) <= 2 and args[1] in {"bin", "nsq"}
        case "neigh_modify":
            return _allowed_options(args, {"delay", "every", "check"})
        case "thermo":
            return len(args) == 1 and _is_count(args[0], 1, 10000)
        case "thermo_modify":
            while args:
                if args[:2] == ["format", "float"] and len(args) >= 3 and FLOAT_FORMAT.fullmatch(args[2]):
                    args = args[3:]
                elif len(args) >= 2 and args[0] in {"norm", "flush"} and args[1] in {"yes", "no"}:
                    args = args[2:]
                else:
                    return False
            return True
        case "log":
            return len(args) == 1 and args[0] in {"nvt.log", "nve.log", "none"}
        case "fix":
            return len(args) >= 3 and args[2] in {"nvt", "nve"}
        case "unfix" | "undump":
            return len(args) == 1
        case "run":
            return len(args) == 1 and _is_count(args[0], 0, 10000)
        case "dump":
            return (len(args) >= 6 and args[2] == "custom"
                    and _is_count(args[3], 10, 10000) and args[4] == "traj.lammpstrj"
                    and set(args[5:]) <= {"id", "type", "x", "y", "z"})
        case "dump_modify":
            return len(args) >= 3 and _allowed_options(args[1:], {"sort", "first", "flush", "pbc"})
        case _:
            return command in ORDINARY and bool(args)


def validate_input(content: str) -> str:
    """校验并规范化将交给 LAMMPS 的文本，文件名和计算规模限制在本题范围内。"""
    if not isinstance(content, str) or not content.strip() or len(content) > 12000:
        raise ValueError("content 必须是最多 12000 字符的非空 LAMMPS 输入。")
    lines = []
    seen = set()
    steps = 0
    for index, raw in enumerate(content.splitlines(), 1):
        line = raw.partition("#")[0].strip()
        if not line:
            continue
        if not re.fullmatch(r"[A-Za-z0-9_.*+/% \t-]+", line):
            raise ValueError(f"第 {index} 行含不支持的字符。每行一条指令，使用常量参数。")
        command, *args = line.split()
        try:
            valid = _valid_command(command, args)
        except ValueError:
            valid = False
        if not valid:
            raise ValueError(f"第 {index} 行的 {command} 指令或参数超出本工具支持范围。")
        if command in {"create_box", "create_atoms", "dump"} and command in seen:
            raise ValueError(f"{command} 在本题输入中只可出现一次。")
        if command == "run":
            steps += int(args[0])
        seen.add(command)
        lines.append(line)
    if not {"units", "lattice", "region", "create_box", "create_atoms", "run"} <= seen:
        raise ValueError("请提交完整的 LJ 输入，包括建模和 run 指令。")
    if steps > 10000:
        raise ValueError("本工具单次执行的总步数上限为 10000。")
    return "\n".join(lines) + "\n"


def _definition(name: str, description: str, properties: dict, required: list[str]) -> dict:
    """构造模型后端使用的函数工具定义。"""
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties,
                       "required": required, "additionalProperties": False},
    }}


TOOL_DEFINITIONS = [
    _definition("search_manual", "检索题目对应版本的 LAMMPS 手册。返回证据 ID、页码和摘录。",
                {"query": {"type": "string"}, "k": {"type": "integer", "minimum": 1, "maximum": 5}}, ["query"]),
    _definition("write_lammps_input", "提交完整 LAMMPS 输入。每行一条指令，参数用常量，"
                "工作目录和输入文件名由工具管理。输出文件使用题目指定的三个名称。",
                {"content": {"type": "string"}}, ["content"]),
    _definition("run_lammps_input", "执行本轮最近提交的输入，返回产物位置、LAMMPS 警告或错误。",
                {}, []),
    _definition("read_lammps_results", "读取最近一次成功运行的两段 thermo 日志和轨迹，返回汇总和轨迹步号。",
                {}, []),
]


class LammpsAgentTools:
    """管理一次评测的手册来源、输入与独立的 LAMMPS 运行尝试。"""

    def __init__(self, directory: Path, *, use_rag: bool):
        """只在请求检索时加载数据库和检索模型。"""
        self.directory = directory
        self.input_path = directory / "in.lmp"
        self.artifacts: Path | None = None
        self.warnings: list[str] = []
        self._attempts = 0
        self._retriever = None
        self.evidence_ids: set[str] = set()
        self.handlers = {
            "write_lammps_input": self.write_lammps_input,
            "run_lammps_input": self.run_lammps_input,
            "read_lammps_results": self.read_lammps_results,
        }
        if use_rag:
            self.handlers["search_manual"] = self.search_manual
        self.definitions = [tool for tool in TOOL_DEFINITIONS if tool["function"]["name"] in self.handlers]

    def search_manual(self, query: str, k: int = 3) -> dict:
        """检索固定版本手册，记录已经交给模型的证据 ID。"""
        if not isinstance(query, str) or not query.strip() or len(query) > 1000 or type(k) is not int or not 1 <= k <= 5:
            raise ValueError("query 须为非空字符串且不超过 1000 字符，k 须为 1 到 5 的整数。")
        try:
            with redirect_stdout(sys.stderr):
                if self._retriever is None:
                    from bench.tools.pdf_ingest import PdfIngestion
                    self._retriever = PdfIngestion()
                result = self._retriever.search(query.strip(), MANUAL_ID, k=k)
        except (Exception, SystemExit) as error:
            raise RuntimeError(f"手册检索失败（{type(error).__name__}）。请检查 PostgreSQL 和本地检索模型。") from None

        evidence = []
        for item in result["results"]:
            evidence_id = item["card_id"] or item["chunk_id"]
            self.evidence_ids.add(evidence_id)
            body = item["text"]
            evidence.append({"evidence_id": evidence_id, "section_path": item["section_path"],
                             "pdf_pages": item["pdf_pages"], "text": body[:8000],
                             "truncated": len(body) > 8000})
        return {"doc_id": MANUAL_ID, "results": evidence}

    def write_lammps_input(self, content: str) -> dict:
        """保存经过校验的输入，新输入需要重新运行才能读取和评分。"""
        validated = validate_input(content)
        self.input_path.write_text(validated, encoding="ascii")
        self.artifacts = None
        self.warnings = []
        return {"input_file": self.input_path.name}

    def run_lammps_input(self) -> dict:
        """在独立尝试目录中执行最近提交的输入，保留成功和失败的产物。"""
        if not self.input_path.is_file():
            raise ValueError("请先调用 write_lammps_input。")
        if self._attempts >= 5:
            raise ValueError("本次评测达到 5 次 LAMMPS 执行上限。")
        self._attempts += 1
        directory = self.directory / f"attempt-{self._attempts:02d}"
        self.artifacts = None
        self.warnings = []
        directory.mkdir()
        deck = validate_input(self.input_path.read_text(encoding="ascii"))
        (directory / self.input_path.name).write_text(deck, encoding="ascii")
        try:
            stdout = run_lammps(["-in", self.input_path.name, "-log", "none", "-nocite"],
                                directory, timeout_seconds=30)
        except RuntimeError as error:
            (directory / "run_error.txt").write_text(str(error), encoding="utf-8")
            raise RuntimeError(f"{directory.name} 运行失败。{str(error)[-1500:]}") from None
        (directory / "screen.txt").write_text(stdout, encoding="utf-8")
        self.warnings = list(dict.fromkeys(
            line.strip() for line in stdout.splitlines() if line.lstrip().startswith("WARNING:")
        ))[:20]
        missing = [name for name in ARTIFACTS if not (directory / name).is_file()]
        if missing:
            raise ValueError(f"{directory.name} 缺少产物：{', '.join(missing)}")
        self.artifacts = directory
        return {"artifact_dir": directory.name,
                "files": [self.input_path.name, *ARTIFACTS], "warnings": self.warnings}

    def read_lammps_results(self) -> dict:
        """从实际日志和轨迹计算提交所需的统计量。"""
        if self.artifacts is None:
            raise ValueError("请先成功运行当前的 LAMMPS 输入。")
        nvt = read_thermo(self.artifacts / ARTIFACTS[0], THERMO_COLUMNS)
        nve = read_thermo(self.artifacts / ARTIFACTS[1], THERMO_COLUMNS)
        frame_steps = [frame.step for frame in read_custom_dump(self.artifacts / ARTIFACTS[2])]
        if not nvt or not nve or nve[0]["Atoms"] <= 0:
            raise ValueError("日志缺少有效的 thermo 数据。")
        atoms = int(nve[0]["Atoms"])
        return {
            "atom_count": atoms,
            "nvt_steps": int(nvt[-1]["Step"] - nvt[0]["Step"]),
            "nve_steps": int(nve[-1]["Step"] - nve[0]["Step"]),
            "production_time": nve[-1]["Time"] - nve[0]["Time"],
            "mean_production_temperature": fmean(row["Temp"] for row in nve),
            "max_energy_deviation_per_atom": max(abs(row["TotEng"] - nve[0]["TotEng"]) for row in nve) / atoms,
            "trajectory_frame_count": len(frame_steps),
            "frame_steps": frame_steps,
        }

    def close(self):
        """释放手册检索使用的数据库连接和模型。"""
        if self._retriever is not None:
            self._retriever.close()
