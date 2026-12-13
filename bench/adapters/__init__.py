"""按题号注册 Bench 适配器，供模型无关的执行器选择。"""

from bench.adapters.base import BenchmarkAdapter
from bench.adapters.cu_paper_reproduction import CASE_ID as CU_PAPER_CASE_ID, CopperPaperAdapter
from bench.adapters.cu_paper_with_manual import CASE_ID as CU_MANUAL_CASE_ID, CopperManualAdapter
from bench.adapters.lammps_lj import CASE_ID as DEFAULT_CASE_ID, LammpsLJAdapter


ADAPTERS: dict[str, type[BenchmarkAdapter]] = {
    DEFAULT_CASE_ID: LammpsLJAdapter,
    CU_PAPER_CASE_ID: CopperPaperAdapter,
    CU_MANUAL_CASE_ID: CopperManualAdapter,
}


def get_adapter(case_id: str) -> type[BenchmarkAdapter]:
    """获取题号对应的适配器类型。未知题号时列出可用题目。"""
    if case_id not in ADAPTERS:
        raise ValueError(f"不支持题目 {case_id}。可用题目：{', '.join(ADAPTERS)}。")
    return ADAPTERS[case_id]
