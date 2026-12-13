"""Bench 算例适配器的接口，由通用 Agent 执行器调用。"""

from collections.abc import Callable
from pathlib import Path
from typing import Protocol


class BenchmarkAdapter(Protocol):
    """定义一题的模型输入、每次运行的工具和提交评分。"""

    system_prompt: str
    tool_definitions: list[dict]
    tool_handlers: dict[str, Callable[..., dict]]

    def __init__(self, directory: Path, *, use_rag: bool):
        """在本次运行目录下绑定工具状态，按评测设置启用检索。"""

    @staticmethod
    def load_prompt() -> str:
        """从题库载入直接交给模型的题面。"""

    def parse_answer(self, text: str) -> dict:
        """将模型的最终消息校验为可保存的提交，格式无效时抛出 ValueError。"""

    def judge(self, answer: dict | None) -> dict:
        """按题目规则核验产物与提交，返回含 automatic_checks_passed 的报告字段。"""

    def close(self) -> None:
        """结束工具调用并释放连接。保留评分所需的产物及引用记录。"""
