# A 级核心包抽取 · 20 篇（不含已入 bench 的文章）

来源：NAS `团队文件-组内共享/计算化学可复现文献库/1_核心包_A级`

抽取规则：从 5 个领域的 51 篇 A 级文章里，剔除所有已成为 CompChemWorld / compchembench bench case 的论文后，按领域各取若干篇。
每篇只复制了 `paper.pdf` + `meta.json` + `INPUT_CHECK.json`；原始文件夹里的 `data/`、`si/` 仍在 NAS 上。

| # | 领域 | 年份 | 期刊 | 题目 | 第一作者 | 软件 |
|---|---|---|---|---|---|---|
| 1 | 分子量子化学 | 2024 | Nature Communications | Low-nuclearity CuZn ensembles on ZnZrOx catalyze methanol synthesis from CO2 | Thaylan Pinheiro Araújo | ioChem-BD |
| 2 | 周期性DFT_AIMD | 2022 | The Journal of Physical Chemistry C | A Machine Learning Model of Chemical Shifts for Chemically and Structurally Diverse Molecular Solids | Manuel Cordova | QuantumESPRESSO |
| 3 | 周期性DFT_AIMD | 2020 | Nature Communications | Metal-organic frameworks as kinetic modulators for branched selectivity in hydroformylation | Gerald Bauer | CP2K; OpenMolcas |
| 4 | 周期性DFT_AIMD | 2024 | Journal of Chemical Theory and Computation | Orbital-Resolved DFT +U for Molecules and Solids | Eric Macke | Gaussian; QuantumESPRESSO |
| 5 | 周期性DFT_AIMD | 2021 | Science | Biphenylene network: A nonbenzenoid carbon allotrope | Qitang Fan | FHI-aims; Gaussian |
| 6 | 周期性DFT_AIMD | 2018 | Nature Communications | Large thermoelectric power factor from crystal symmetry-protected non-bonding orbital in half-Heuslers | Jiawei Zhou | GAP/NEP; OpenMolcas; QuantumESPRESSO; Wannier90 |
| 7 | 经典MD | 2025 | Nature Communications | AlphaFold prediction of structural ensembles of disordered proteins | Z. Faidon Brotzakis | GROMACS; NAMD/CHARMM; PLUMED |
| 8 | 经典MD | 2020 | Physical Review X | Unified Approach to Enhanced Sampling | Michele Invernizzi | GROMACS; LAMMPS; PLUMED |
| 9 | 经典MD | 2024 | Nature Communications | Activation and friction in enzymatic loop opening and closing dynamics | Kirill Zinovjev | AMBER; LAMMPS |
| 10 | 经典MD | 2025 | Nature Communications | Structural insights into lipid chain-length selectivity and allosteric regulation of FFA2 | Mai Kugawa | LAMMPS; NAMD/CHARMM |
| 11 | 经典MD | 2021 | npj Computational Materials | Bayesian force fields from active learning for simulation of inter-dimensional transformation of stanene | Yu Xie | Gaussian; LAMMPS |
| 12 | 机器学习势 | 2022 | Nature Communications | Towards universal neural network potential for material discovery applicable to arbitrary combination of 45 elements | So Takamoto | GPAW/ASE; LAMMPS; VASP |
| 13 | 机器学习势 | 2024 | Nature Communications | A Euclidean transformer for fast and stable machine learned force fields | J. Thorben Frank | GPAW/ASE; LAMMPS |
| 14 | 机器学习势 | 2024 | Chemical Science | Machine learning potential for modelling H 2 adsorption/diffusion in MOFs with open metal sites | Shan-Ping Liu | DeePMD; LAMMPS; VASP |
| 15 | 机器学习势 | 2024 | Nature Communications | Machine learning the electric field response of condensed phase systems using perturbed neural network potentials | Kit Joll | CP2K |
| 16 | 机器学习势 | 2024 | Nature Communications | A reactive neural network framework for water-loaded acidic zeolites | Andreas Erlebach | GPAW/ASE; GROMACS; LAMMPS; NAMD/CHARMM; OpenMolcas; PLUMED; Psi4; VASP |
| 17 | 跨尺度 | 2025 | Nature Communications | Unraveling the molecular mechanism of polysaccharide lyases for efficient alginate degradation | José Pablo Rivas-Fernández | AMBER; CP2K; Multiwfn; NAMD/CHARMM; PLUMED |
| 18 | 跨尺度 | 2021 | The Journal of Physical Chemistry A | Multiscale Reweighted Stochastic Embedding: Deep Learning of Collective Variables for Enhanced Sampling | Jakub Rydzewski | GROMACS; PLUMED |
| 19 | 跨尺度 | 2024 | Nature Communications | Rescaling protein-protein interactions improves Martini 3 for flexible proteins in solution | F. Emil Thomasen | GROMACS; Martini |
| 20 | 跨尺度 | 2022 | npj Computational Materials | Thermodynamics and dielectric response of BaTiO3 by data-driven modeling | Lorenzo Gigli | AiiDA; PLUMED; Phonopy |

---

软件手册（外部文档层）不在这 20 篇里，单独放在 `软件手册/`，见 [软件手册/README.md](软件手册/README.md)。
