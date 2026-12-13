"""解析 LAMMPS 常用文本产物。算例判分规则由调用方提供。"""

from collections.abc import Iterator, Sequence
from dataclasses import dataclass
import math
from pathlib import Path


def read_thermo(path: Path, columns: Sequence[str]) -> list[dict[str, float]]:
    """从指定日志读取与 columns 按顺序匹配的首张 thermo 表。

    每行返回一个从列名到浮点数的字典，以 Loop time 行判定表已写完。
    表头缺失、数据行无效或表未结束时抛出 ValueError。
    """
    expected = list(columns)
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if line.split() == expected:
                break
        else:
            raise ValueError(f"Thermo header not found in {path}: {expected}")
        rows = []
        for line in handle:
            if line.lstrip().startswith("Loop time"):
                return rows
            try:
                values = [float(value) for value in line.split()]
            except ValueError as error:
                raise ValueError(f"Invalid thermo row in {path}: {line.strip()}") from error
            if len(values) != len(expected) or not all(map(math.isfinite, values)):
                raise ValueError(f"Invalid thermo row in {path}: {line.strip()}")
            rows.append(dict(zip(expected, values)))
    raise ValueError(f"No completed thermo table in {path}.")


@dataclass(frozen=True)
class DumpFrame:
    """保存单帧步数、三轴边界条件与盒子范围，以及原子表的列名和逐行文本。"""

    step: int
    boundary: tuple[str, ...]
    bounds: tuple[tuple[float, float], ...]
    columns: tuple[str, ...]
    rows: tuple[tuple[str, ...], ...]


def read_custom_dump(path: Path) -> Iterator[DumpFrame]:
    """从 path 逐帧读取正交盒的 LAMMPS custom dump。

    每次产出一个 DumpFrame，原子数据保留为字符串，由调用方按列名解释。
    帧头、边界或原子行无效时抛出 ValueError。
    """
    with path.open(encoding="utf-8") as handle:
        for start in handle:
            step_text = handle.readline()
            count_header = handle.readline()
            count_text = handle.readline()
            box_header = handle.readline().split()
            if (start.strip() != "ITEM: TIMESTEP" or count_header.strip() != "ITEM: NUMBER OF ATOMS" or
                    len(box_header) != 6 or box_header[:3] != ["ITEM:", "BOX", "BOUNDS"]):
                raise ValueError(f"Invalid orthogonal trajectory frame header in {path}.")
            atom_count = int(count_text)
            if atom_count < 0:
                raise ValueError(f"Invalid atom count in {path}.")
            bounds = []
            for _ in range(3):
                lo, hi = map(float, handle.readline().split())
                if not (math.isfinite(lo) and math.isfinite(hi) and hi > lo):
                    raise ValueError(f"Invalid trajectory bounds in {path}.")
                bounds.append((lo, hi))
            atom_header = handle.readline().split()
            columns = tuple(atom_header[2:])
            if atom_header[:2] != ["ITEM:", "ATOMS"] or not columns:
                raise ValueError(f"Missing atom columns in {path}.")
            rows = []
            for _ in range(atom_count):
                row = tuple(handle.readline().split())
                if len(row) != len(columns):
                    raise ValueError(f"Incomplete atom rows in {path}.")
                rows.append(row)
            yield DumpFrame(int(step_text), tuple(box_header[3:]), tuple(bounds), columns, tuple(rows))
