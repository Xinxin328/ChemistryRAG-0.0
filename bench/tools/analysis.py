"""基础物理量的统计计算。"""

from collections.abc import Iterable
import math
from statistics import fmean, stdev


def cubic_lattice_stats(volumes_A3: Iterable[float], *, cells_per_axis: int) -> dict:
    """从立方超胞的逐帧体积计算晶格常数。

    volumes_A3 提供至少两帧的正体积，单位为 Å³。cells_per_axis 是超胞每条边上的晶胞数。
    将每帧体积的立方根除以晶胞数，返回晶格常数均值、样本标准差（单位均为 Å）和帧数。
    """
    volumes = list(volumes_A3)
    if cells_per_axis < 1 or len(volumes) < 2 or not all(math.isfinite(v) and v > 0 for v in volumes):
        raise ValueError("Lattice statistics require positive cubic volumes, at least two samples and a positive cell count.")
    lattice_A = [volume ** (1 / 3) / cells_per_axis for volume in volumes]
    return {"lattice_A": fmean(lattice_A), "sample_lattice_sd_A": stdev(lattice_A), "sample_count": len(volumes)}
