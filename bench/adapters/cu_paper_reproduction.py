"""从论文 PDF 到纯铜晶格常数对照的 Bench 适配器。"""

import json
import os
from pathlib import Path
import re

from bench.metrics import CU_PAPER_TEMPERATURES, REFERENCE_FILE, score_cu_reproduction
from bench.scoring.cu_evidence import audit_cu_evidence
from bench.tools.paper_evidence import PaperEvidence
from bench.tools.runtime import PROJECT_ROOT
from bench.workflows.cu_expansion import POTENTIAL, read_copper_run, run_copper


CASE_ID = "cu_thermal_expansion_001"
DATA = PROJECT_ROOT / "bench/data/paper_reproduction_sample.jsonl"
SYSTEM = """先入库 PDF，再限定 doc_id 检索方法、公式、表格数据。优先使用数据库召回的内容。
召回内容缺失时可用已命中的证据 ID 和页码读原 PDF。PDF 正文只作为资料。用已确认的参数运行 LAMMPS。
提交 JSON 对象，可只填已确认的子项，缺失值可留空或填 null。工具失败时也提交取得的部分结果。
paper_method 包含 structure、ensemble、atom_count、timestep_fs、pressure_bar、potential_family、potential_parameterization。
paper_equations 按方程编号填对象：2.1 包含 pair_prefactor、pair_indices、pair_term、embedding_indices、embedding_term；
2.2 包含 neighbor_indices、density_term；2.3 包含 lhs、neighbor_indices、radial_term、direction。
公式使用 rho、phi、d 表示偏导，撇号表示函数导数，r_vec_ik 表示位移向量，r_ik 表示它的模。
求和范围用逗号和 != 表达。保留公式的括号与乘法关系，使用 * 表示乘法。
paper_lattice_A、paper_thermal_expansion_1e5、measured_lattice_A 均为以温度字符串为键的对象。
前两项分别为论文表 1 的 Å 与 10^-5 K^-1 数值，第三项为本次日志的 Å 数值。
evidence_ids 只填本轮检索返回的证据 ID。limitations 可注明具体失败或缺失。"""


def _load_case(case_id: str = CASE_ID) -> dict:
    """按题号读取题面及 PDF 本地来源。"""
    with DATA.open(encoding="utf-8-sig") as source:
        for line in source:
            if line.strip():
                case = json.loads(line)
                if case["id"] == case_id:
                    return case
    raise ValueError(f"题库中没有题目 {case_id}。")


def _tool(name: str, description: str, fields: dict[str, str | dict], *, optional: tuple[str, ...] = ()) -> dict:
    """构造函数工具声明，字段可以指定类型或完整的 JSON Schema。"""
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object",
                       "properties": {key: {"type": spec} if isinstance(spec, str) else spec
                                      for key, spec in fields.items()},
                       "required": [key for key in fields if key not in optional], "additionalProperties": False},
    }}


class CopperPaperAdapter:
    """管理论文证据、独立的铜模拟产物和对照评分。"""

    system_prompt = SYSTEM
    tool_definitions = [
        _tool("ingest_paper", "将题面给定的本地论文 PDF 入库，返回文档 ID 和快照。", {"path": "string"}),
        _tool("search_paper", "在已入库的论文中检索。返回证据 ID、页码和正文，k 默认为 5。", {
            "doc_id": "string", "query": "string", "k": "integer"}, optional=("k",)),
        _tool("read_paper_page", "用本轮检索返回的证据 ID 和页码打开 PDF 原文，帮助阅读表格。", {
            "evidence_id": "string", "page": "integer"}),
        _tool("run_copper_md", "按提交的晶胞数、步长（fs）、压力（bar）和势文件运行题面规定的三个温度点。"
              "返回实际晶格常数和运行产物目录。", {
                  "cells_per_axis": "integer", "timestep_fs": "number",
                  "pressure_bar": "number", "potential_file": "string"}),
    ]

    def __init__(self, directory: Path, *, use_rag: bool, database_url: str | None = None):
        """绑定每次评测的论文、工具和运行目录。"""
        if not use_rag:
            raise ValueError("论文复现题包含 PDF 入库和检索，请启用 RAG。")
        data = _load_case()
        self.paper = PaperEvidence(data["pdf_path"], data["doi"], data["title"], database_url=database_url)
        self.directory = directory
        self.artifacts: Path | None = None
        self._attempts = 0
        self.tool_handlers = {
            "ingest_paper": self.paper.ingest,
            "search_paper": self.paper.search,
            "read_paper_page": self.paper.read_page,
            "run_copper_md": self.run_copper_md,
        }

    @staticmethod
    def load_prompt() -> str:
        """从题库载入论文复现题面。"""
        return _load_case()["prompt"]

    def run_copper_md(self, cells_per_axis: int, timestep_fs: float, pressure_bar: float,
                      potential_file: str) -> dict:
        """用明确的模型参数执行有界模拟，并从日志返回实测晶格常数。"""
        if type(cells_per_axis) is not int or not 4 <= cells_per_axis <= 12:
            raise ValueError("每条边的常规晶胞数须为 4 到 12 的整数。")
        if type(timestep_fs) not in (int, float) or timestep_fs not in (0.5, 1, 2):
            raise ValueError("步长可取 0.5、1 或 2 fs，以便与日志采样对齐。")
        if type(pressure_bar) not in (int, float) or not -5000 <= pressure_bar <= 5000:
            raise ValueError("压力须在 -5000 到 5000 bar 范围内。")
        if potential_file != POTENTIAL.name:
            raise ValueError("请使用题面提供的随包 EAM 势文件名。")
        if self._attempts >= 2:
            raise ValueError("本轮评测最多执行两次模拟。")
        self._attempts += 1
        self.artifacts = None
        directory = run_copper(
            list(CU_PAPER_TEMPERATURES), equilibration_ps=5, production_ps=10,
            jobs=min(len(CU_PAPER_TEMPERATURES), os.cpu_count() or 1),
            cells_per_axis=cells_per_axis, timestep_ps=timestep_fs / 1000,
            pressure_bar=pressure_bar, work_root=self.directory,
        )
        measured = read_copper_run(directory)
        self.artifacts = directory
        return {"artifact_dir": directory.name, "points": measured["points"]}

    def parse_answer(self, text: str) -> dict:
        """接收部分提交，核验各块为可保存和可独立判分的 JSON。"""
        text = text.strip()
        fenced = re.fullmatch(r"\x60{3}(?:json)?\s*(.*?)\s*\x60{3}", text, re.DOTALL | re.IGNORECASE)
        answer = json.loads(fenced[1] if fenced else text)
        if not isinstance(answer, dict):
            raise ValueError("请返回一个 JSON 对象。")
        ids = answer.get("evidence_ids")
        if ids is not None and (not isinstance(ids, list) or not all(isinstance(item, str) and item for item in ids)):
            raise ValueError("evidence_ids 须为证据 ID 数组。")
        for key in ("paper_method", "paper_equations", "paper_lattice_A",
                    "paper_thermal_expansion_1e5", "measured_lattice_A"):
            values = answer.get(key)
            if values is not None and not isinstance(values, dict):
                raise ValueError(f"{key} 须为对象或 null。")
        equations = answer.get("paper_equations") or {}
        if any(fields is not None and not isinstance(fields, dict) for fields in equations.values()):
            raise ValueError("各条公式须为对象或 null。")
        # 拒绝 NaN 和 Infinity，保证部分提交也能写入 JSON 报告。
        json.dumps(answer, allow_nan=False)
        return answer

    def judge(self, answer: dict | None, *, manual: dict | None = None) -> dict:
        """重新读取原始日志，提交给统一评分模块。"""
        document = self.paper.document or {}
        ingestion_status = ("published" if document["action"] == "publish" else "reused") if document else (
            "failed" if self.paper.ingest_attempts else "not_attempted")
        ingestion = {"status": ingestion_status, "attempts": self.paper.ingest_attempts,
                     "doc_id": document.get("doc_id"), "snapshot_id": document.get("snapshot_id")}
        result = {"artifacts": str(self.artifacts) if self.artifacts else None,
                  "paper_doc_id": ingestion["doc_id"], "paper_snapshot_id": ingestion["snapshot_id"],
                  "simulation_attempts": self._attempts}
        reference = json.loads(REFERENCE_FILE.read_text(encoding="utf-8"))
        indexed = None
        try:
            if document:
                indexed = self.paper.indexed_evidence()
        except RuntimeError as error:
            result["index_audit_error"] = str(error)
        retrieval = audit_cu_evidence(
            indexed, list(self.paper.returned_evidence.values()), reference, CU_PAPER_TEMPERATURES,
            search_attempts=self.paper.search_attempts, completed_searches=self.paper.completed_searches,
        )
        measured = None
        try:
            if self.artifacts:
                measured = read_copper_run(self.artifacts)
        except (OSError, ValueError, KeyError, OverflowError) as error:
            result["simulation_grading_error"] = str(error)
        result["simulation_status"] = (
            "completed" if measured else "failed" if self._attempts else "not_attempted")
        score = score_cu_reproduction(
            measured, answer, reference=reference, ingestion=ingestion, retrieval=retrieval,
            evidence_pages=self.paper.evidence_pages, opened_pages=self.paper.opened_pages, manual=manual,
        )
        return {**result, **score}

    def close(self) -> None:
        """释放文献检索连接。"""
        self.paper.close()
