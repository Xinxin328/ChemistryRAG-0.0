"""从明确的科学参数生成 LAMMPS 输入文本。"""

from dataclasses import dataclass
import math
import re


@dataclass(frozen=True)
class FccNptSpec:
    """单元素立方 FCC 超胞的两阶段 EAM NPT 参数。

    使用 LAMMPS metal 单位，晶格常数为 Å，温度为 K，压力为 bar，时间为 ps。
    cells_per_axis 指每条边上的晶胞数，采样间隔和平衡、生产阶段的长度均以步数表示。
    """

    element: str
    potential_file: str
    cells_per_axis: int
    initial_lattice_A: float
    temperature_K: float
    pressure_bar: float
    timestep_ps: float
    temperature_damping_ps: float
    pressure_damping_ps: float
    seed: int
    equilibration_steps: int
    production_steps: int
    sampling_interval_steps: int


def render_fcc_npt(spec: FccNptSpec) -> str:
    """校验参数并返回 LAMMPS 输入文本，包含 NPT 平衡和生产两个阶段。

    输入脚本通过 ../ 引用 EAM 势文件。运行后在工作目录生成 equilibration.log 和 production.log。
    """
    if not re.fullmatch(r"[A-Z][a-z]?", spec.element) or not re.fullmatch(r"[A-Za-z0-9_.-]+\.eam\.alloy", spec.potential_file):
        raise ValueError("Expected an element symbol and a local .eam.alloy filename.")
    integer_fields = (spec.cells_per_axis, spec.seed, spec.equilibration_steps,
                      spec.production_steps, spec.sampling_interval_steps)
    if any(type(value) is not int or value <= 0 for value in integer_fields):
        raise ValueError("Cell count, seed and step counts must be positive integers.")
    positive = (spec.initial_lattice_A, spec.temperature_K, spec.timestep_ps,
                spec.temperature_damping_ps, spec.pressure_damping_ps)
    if not all(math.isfinite(value) and value > 0 for value in positive) or not math.isfinite(spec.pressure_bar):
        raise ValueError("FCC NPT sizes, temperature and time settings must be finite and positive. Pressure must be finite.")
    # 两个 run 共用同一个 fix，切换日志时沿用平衡段结束的状态。
    return f"""units metal
dimension 3
atom_style atomic
boundary p p p
lattice fcc {spec.initial_lattice_A}
region bulk block 0 {spec.cells_per_axis} 0 {spec.cells_per_axis} 0 {spec.cells_per_axis} units lattice
create_box 1 bulk
create_atoms 1 box
pair_style eam/alloy
pair_coeff * * ../{spec.potential_file} {spec.element}
timestep {spec.timestep_ps}
velocity all create {spec.temperature_K} {spec.seed} mom yes rot no dist gaussian
fix npt_{spec.element.lower()} all npt temp {spec.temperature_K} {spec.temperature_K} {spec.temperature_damping_ps} iso {spec.pressure_bar:g} {spec.pressure_bar:g} {spec.pressure_damping_ps}
thermo {spec.sampling_interval_steps}
thermo_style custom step atoms temp press lx ly lz vol
thermo_modify format float %.12g flush yes
log equilibration.log
run {spec.equilibration_steps}
log production.log
run {spec.production_steps}
"""


def render_lj_pair(*, units: str, distance: float, epsilon: float, sigma: float, cutoff: float) -> str:
    """生成非周期双粒子体系的 LAMMPS 输入文本。

    units 为 lj，各数值使用约化单位。distance 为两粒子间距，epsilon 为能量参数，
    sigma 为长度参数，cutoff 为截断半径。脚本在第零步输出初始构型的总势能。
    """
    if units != "lj":
        raise ValueError("This tool uses reduced Lennard-Jones units. Set units to 'lj'.")
    for name, value in dict(distance=distance, epsilon=epsilon, sigma=sigma, cutoff=cutoff).items():
        if not math.isfinite(value) or value <= 0:
            raise ValueError(f"{name} must be a positive finite number.")
    x_max = distance + max(distance, 1.0)
    if not math.isfinite(x_max):
        raise ValueError("distance is too large to construct the simulation box.")
    return f"""units lj
atom_style atomic
boundary f f f
region box block -1 {x_max:.17g} -1 1 -1 1 units box
create_box 1 box
create_atoms 1 single 0 0 0 units box
create_atoms 1 single {distance:.17g} 0 0 units box
mass 1 1.0
pair_style lj/cut {cutoff:.17g}
pair_coeff 1 1 {epsilon:.17g} {sigma:.17g}
pair_modify shift no tail no
neighbor 0.3 nsq
thermo_style custom step atoms pe
thermo_modify norm no format float %.17g
run 0
"""
