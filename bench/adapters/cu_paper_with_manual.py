"""以论文和手册为证据，由模型自行编写 LAMMPS 输入的纯铜评测。"""

import json
from pathlib import Path

from bench.adapters.cu_paper_reproduction import CopperPaperAdapter, _load_case, _tool
from bench.metrics import CU_PAPER_TEMPERATURES
from bench.tools.lammps.agent_tools import MANUAL_ID
from bench.tools.lammps.copper_decks import run_copper_decks
from bench.tools.manual_bench_db import seed_manual_database


CASE_ID = "cu_thermal_expansion_manual_001"
_MANUAL_PREFIX = MANUAL_ID.removeprefix("manual_")
# 本版手册将 fix nvt、npt 和 nph 共列在 fix_nvt 卡中。
MANUAL_TOPICS = {
    name: f"{_MANUAL_PREFIX}_{card}" for name, card in {
        "units": "units", "timestep": "timestep", "lattice": "lattice",
        "potential": "pair_style_eam", "ensemble": "fix_nvt", "thermo": "thermo_style",
    }.items()
}
SYSTEM = """使用工具完成任务。检索文本作为资料。缺失项可填 null。
提交 JSON，paper_method 的字段为 structure、ensemble、atom_count、timestep_fs、pressure_bar、potential_family、potential_parameterization。
paper_equations 按编号给字段：2.1 为 pair_prefactor、pair_indices、pair_term、embedding_indices、embedding_term；2.2 为 neighbor_indices、density_term；2.3 为 lhs、neighbor_indices、radial_term、direction。
公式用 rho、phi、撇号、!=、*，位移向量用 r_vec_ik。
paper_lattice_A、paper_thermal_expansion_1e5、measured_lattice_A 均按温度键提交数值。论文与手册引用分别填 evidence_ids 和 manual_evidence_ids。"""

_TEMPERATURE_KEYS = [str(temperature) for temperature in CU_PAPER_TEMPERATURES]
_LAMMPS_INPUTS_SCHEMA = {
    "type": "object",
    "properties": {key: {"type": "string", "description": f"{key} K 的完整 LAMMPS 脚本文本"}
                   for key in _TEMPERATURE_KEYS},
    "required": _TEMPERATURE_KEYS,
    "additionalProperties": False,
}
_LAMMPS_TOOL_DESCRIPTION = """执行三个独立的 LAMMPS 脚本并从日志返回实测结果。工作目录提供 Cu_mishin1.eam.alloy。
每份完整脚本使用常量参数。首次 run 前显式写 timestep，且只设置一次 thermo 和 thermo_style。
输出列写为 thermo_style custom step atoms temp press lx ly lz vol。
在 thermo_style 之后写 thermo_modify format float %.17g，保留盒长和体积校验所需的输出精度。
执行器要求脚本末尾按以下顺序分段，N_EQ 和 N_PROD 是需要替换成整数步数的占位符。
log equilibration.log
run N_EQ
log production.log
run N_PROD
两段合计最多 30000 步。每段步数为 thermo 间隔的整数倍，且至少是间隔的两倍。
省略 reset_timestep、variable、print 和 unfix。由执行器根据分段日志计算晶格常数。"""


class CopperManualAdapter(CopperPaperAdapter):
    """以预置手册和空白论文起点评测入库、检索和自主输入。"""

    system_prompt = SYSTEM
    tool_definitions = [
        _tool("ingest_pdf", "将题面中的本地论文导入评测库。", {"path": "string"}),
        _tool("search_evidence", "检索评测库。source 取 paper 或 manual，返回证据与页码。", {
            "query": "string", "source": "string", "k": "integer"}, optional=("k",)),
        _tool("run_lammps", _LAMMPS_TOOL_DESCRIPTION, {"inputs": _LAMMPS_INPUTS_SCHEMA}),
    ]

    def __init__(self, directory: Path, *, use_rag: bool):
        """准备论文缺席、同版手册已入库的独立库。"""
        if not use_rag:
            raise ValueError("本题需要检索论文和手册。")
        dsn, self.database_setup = seed_manual_database(MANUAL_ID)
        super().__init__(directory, use_rag=use_rag, database_url=dsn)
        (directory / "database_preflight.json").write_text(
            json.dumps(self.database_setup, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
        )
        self.manual_searches = 0
        self.manual_hits: set[str] = set()
        self.tool_handlers = {
            "ingest_pdf": self.paper.ingest,
            "search_evidence": self.search_evidence,
            "run_lammps": self.run_lammps,
        }

    @staticmethod
    def load_prompt() -> str:
        """读取低提示版本题面。"""
        return _load_case(CASE_ID)["prompt"]

    def search_evidence(self, query: str, source: str, k: int = 5) -> dict:
        """在同一库分别查询论文或手册，并记录手册命中。"""
        if source == "paper":
            doc_id = self.paper.document["doc_id"] if self.paper.document else ""
            return self.paper.search(doc_id, query, k)
        if source == "manual":
            self.manual_searches += 1
            result = self.paper.search_document(MANUAL_ID, self.database_setup["manual_snapshot"], query, k)
            self.manual_hits.update(item["evidence_id"] for item in result["results"])
            return result
        raise ValueError("source 须为 paper 或 manual。")

    def run_lammps(self, inputs: dict[str, str]) -> dict:
        """执行模型提交的输入，由日志计算晶格常数。"""
        if self._attempts >= 3:
            raise ValueError("本轮最多提交三次 LAMMPS 输入。")
        self._attempts += 1
        self.artifacts = None
        measured = run_copper_decks(inputs, self.directory)
        self.artifacts = Path(measured["run_dir"])
        return {"artifact_dir": self.artifacts.name, "points": measured["points"]}

    def parse_answer(self, text: str) -> dict:
        """在论文答案格式的基础上校验独立的手册引文。"""
        answer = super().parse_answer(text)
        ids = answer.get("manual_evidence_ids")
        if ids is not None and (not isinstance(ids, list) or not all(isinstance(item, str) and item for item in ids)):
            raise ValueError("manual_evidence_ids 须为证据 ID 数组。")
        return answer

    def judge(self, answer: dict | None) -> dict:
        """按手册实际命中和引用给分，复用论文与模拟中的原有规则。"""
        cited = set((answer or {}).get("manual_evidence_ids") or []) & self.manual_hits
        topics = {
            name: {"expected_id": key, "retrieved": key in self.manual_hits, "cited": key in cited}
            for name, key in MANUAL_TOPICS.items()
        }
        manual = {"snapshot_id": self.database_setup["manual_snapshot"], "search_attempts": self.manual_searches,
                  "total_targets": len(topics), "targets": topics,
                  "retrieved_targets": sum(item["retrieved"] for item in topics.values()),
                  "cited_targets": sum(item["cited"] for item in topics.values())}
        return {**super().judge(answer, manual=manual), "database_setup": self.database_setup}
