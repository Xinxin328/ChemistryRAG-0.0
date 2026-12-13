"""把纯铜复现结果 JSON 绘成晶格常数与偏差曲线，输出同名 PNG。"""

import argparse
import json
import os
from pathlib import Path


def main() -> None:
    """从传入路径读取纯铜对比报告，把 PNG 写到报告旁边并打印图像的绝对路径。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("comparison", type=Path, help="comparison.json produced by the LAMMPS tool")
    args = parser.parse_args()

    # 在导入 Matplotlib 前设置字体等缓存路径，保证绘图缓存留在项目目录。
    cache = Path(__file__).resolve().parents[3] / ".cache/matplotlib"
    cache.mkdir(parents=True, exist_ok=True)
    os.environ["MPLCONFIGDIR"] = str(cache)
    import matplotlib

    matplotlib.use("Agg")  # 直接写图像文件，适合终端和自动评测使用。
    import matplotlib.pyplot as plt

    report = json.loads(args.comparison.read_text(encoding="utf-8-sig"))
    points = sorted(report["points"], key=lambda point: point["target_temperature_K"])
    temperatures = [point["target_temperature_K"] for point in points]
    fig, (curve, residual) = plt.subplots(
        2, 1, sharex=True, figsize=(8, 6), height_ratios=(2.5, 1), layout="constrained"
    )
    curve.plot(temperatures, [p["paper_lattice_A"] for p in points], "s--", color="#505860",
               label="Anciaux et al. (2012), Table 1")
    curve.plot(temperatures, [p["lattice_A"] for p in points], "o-", color="#156d8a",
               label="LAMMPS reproduction")
    curve.set(title="Thermal expansion of FCC copper at zero pressure", ylabel="Lattice constant (Å)")
    curve.legend(loc="upper left", frameon=False)
    # 两条曲线接近时用下图放大差异。原报告以 Å 保存，图上换算为 mÅ。
    residual.axhline(0, color="#505860", linewidth=0.8)
    residual.plot(temperatures, [1_000 * p["difference_A"] for p in points], "o-", color="#156d8a")
    residual.set(xlabel="Target temperature (K)", ylabel="MD − paper (mÅ)", xticks=temperatures)
    for axis in (curve, residual):
        axis.grid(axis="y", alpha=0.25)

    output = args.comparison.with_suffix(".png")
    fig.savefig(output, dpi=200)
    plt.close(fig)
    print(output.resolve())


if __name__ == "__main__":
    main()
