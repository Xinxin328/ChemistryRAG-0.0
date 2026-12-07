# 软件手册（外部文档层）

这一层不属于论文语料，回答的是"这个关键字怎么写、默认值是多少、收敛不了怎么调"这类
问题——论文里没有，手册里有。手册卡片是 plan.md 阶段六的外部依赖，目前覆盖文献库里出现频率
最高的 16 个软件（CP2K、VASP、LAMMPS、GROMACS、PLUMED、Quantum ESPRESSO、NAMD、GPAW、
OpenMolcas、Psi4、Phonopy、AiiDA、GPUMD、AMBER、Multiwfn、FHI-aims）。

## 目录结构

```
文献库/软件手册/
  <software>/<version>/
    manifest.json   抓取清单（源站、页面列表、许可），重抓的依据
    pages/*.html    原始 HTML，逐字节保存，不改写
    index.json      每页的 URL、HTTP 状态、字节数、sha256、<title>
    sha256.txt      sha256  相对路径
    meta.json       软件、版本、来源、许可、抓取时间、成功页数
```

抓取脚本：`scripts/manuals/fetch_manuals.py`（走 curl；本网络下 Python 自带 TLS 握手会被重置）。

```bash
.venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/fetch_manuals.py \
    文献库/软件手册/cp2k/2023.1/manifest.json 文献库/软件手册/vasp/wiki/manifest.json
# 加 --force 重抓；默认已存在的页面跳过
```

## 当前批次

| 软件 | 版本 | 页数 | 小节数 | 许可 |
|---|---|---|---|---|
| CP2K | 2023.1 | 10 | 121 | 页面未声明；手册随 CP2K 分发（GPLv2） |
| VASP | wiki | 8 | 8 | GNU FDL 1.2（站点页脚，除另有说明） |
| LAMMPS | stable | 12 | 12 | GPL-2.0（文档随源码分发） |
| GROMACS | 2024.5 | 5 | 314 | 代码 LGPL-2.1；手册页未单独声明 |
| PLUMED | 2.9 | 11 | 11 | 代码 LGPL-3.0；文档页未单独声明 |
| Quantum ESPRESSO | 7.4 | 1 | 314 | GPL-2.0 |
| NAMD | 2.14 | 8 | 43 | User's Guide 版权归 UIUC；内部使用，再分发需授权 |
| GPAW | wiki | 6 | 29 | 代码 GPL-3.0；文档页未单独声明 |
| OpenMolcas | 26.10 | 6 | 69 | 代码 LGPL-2.1；文档页未单独声明 |
| Psi4 | master | 5 | 37 | 代码 LGPL-3.0；文档页未单独声明 |
| Phonopy | latest | 3 | 98 | BSD-3-Clause |
| AiiDA | latest | 4 | 50 | MIT |
| GPUMD | latest | 4 | 15 | GPL-3.0 |
| AMBER | 25 | 1 个 PDF（1061 页） | 276 | 版权归 UCSF；公开下载，再分发需授权 |
| Multiwfn | 2026.11 | 1 个 PDF（1173 页） | 537 | 作者田泺；公开下载，再分发条款待确认 |
| FHI-aims | 2026.10 | 1 个 PDF（802 页） | 194 | 版权归 FHI；公开下载，再分发需授权 |

抓取时间 2026-12-03 至 2026-12-05，86 个文档（83 页 HTML + 3 个 PDF，共 3036 页 PDF）全部成功，共 2128 个小节。

选页原则：按文献库里的软件出现频次排序（LAMMPS 8 篇、PLUMED 6、GROMACS 5、NAMD 4、
QE/CP2K/GPAW 各 3、VASP 3、AMBER 2），每个软件覆盖一条完整作答链——能量截断、SCF/收敛与混合、
结构优化/系综与控温、k 点/长程静电。AMBER（手册为 PDF）与 Psi4（文档域名当时无法解析）未抓；
Gaussian 手册不公开分发。

## 各源的结构差异（影响抽卡）

- **CP2K**：关键字不是独立页面，而是节页面里的锚点（`CP2K_INPUT/FORCE_EVAL/DFT/MGRID.html#CUTOFF`）。
  每页 HTML 内 `id="desc_<KEYWORD>"` 到下一个关键字之间就是该关键字的完整说明，可机械切分。
- **VASP wiki**：一个关键字一页，正文含默认值、版本注记、`[math]` 内嵌 LaTeX 公式与表格；
  没有语义化版本号，版本记为 `wiki`，引用时需带抓取日期。
- **LAMMPS / PLUMED / NAMD**：一个关键字或一个主题一页，整页作为一个小节（NAMD 按 h2/h3 再切）。
- **GROMACS**：`mdp-options` 一页包含全部运行参数，按 `<dt id="mdp-X">` 切分；枚举值
  （`mdp-value-*`）并入所属参数，不单独成节。
- **Quantum ESPRESSO**：`INPUT_PW.html` 一页包含全部变量，按
  `<a name="idN"></a><a name="VAR"></a>` 双锚点切分，一间变量一节。

### PDF 手册（AMBER / Multiwfn / FHI-aims）

三本 PDF 都自带完整书签，最终采用 **PDF outline（书签）切分**：`extract_pdf_toc_manual.py`
按目录项拿到标题、层级和起始页，取相邻目录项之间的正文；同一页的多个目录项按标题位置切。
字号启发式的 `extract_pdf_manual.py` 保留作为没有书签时的后备：

- 跳过目录页（连续点引导线）；
- 标题判定：编号标题、短粗体行、全大写行，并要求字号高于正文中位数；
- 超过 4000 字符的小节按页边界切开，避免一个标题吞掉几十页；
- 卡片保留**页码与 bbox**，引用可以定位到 PDF 页。

| 软件 | 页数 | 小节 | 说明 |
|---|---|---|---|
| AMBER 25 | 1061 | 276 | 284 条书签；GB/SA、pbsa-in-sander 均第 1 |
| Multiwfn 2026.11 | 1173 | 537 | 650 条书签；ESP 第 1、RESP 第 2，端到端答案带引用 |
| FHI-aims 2026.10 | 802 | 194 | 198 条书签；章节层级完整，测试题第 1 |

限制：书签只覆盖到目录层级，未进入目录的细标签（如 FHI-aims 的 `constrain_relaxation`）
仍会落在上级小节里；书签缺页或页码错位时退回字号启发式。没有 OCR。

## 切分结果

`scripts/manuals/extract_sections.py` 把两套手册切成关键字小节，写入各自的 `sections.jsonl`：

| 软件 | 小节数 | 声明默认值 | 说明 |
|---|---|---|---|
| CP2K 2023.1 | 121 | 116 | 小节 id 形如 `cp2k-2023.1:MGRID/CUTOFF`，另存引用安全 id `cp2k_2023_1_MGRID_CUTOFF`（`[seg:...]` 不接受点、横线、斜杠） |
| VASP wiki | 8 | 6 | `vasp-wiki:ENCUT`；KPOINTS 页是按文件组织的，无单一句子式默认值 |

## 能不能用：四层测试

测试题在 `test_sets/`（`test_questions.jsonl` 第一批 14 题，8 CP2K / 6 VASP，中英混合，每题带期望小节与期望事实）。

**① 抓取**：18/18 页 HTTP 200，`sha256.txt` 可逐页校验。

**② 切分**：129 个小节，其中 122 个带默认值或明确默认来源；CP2K 的 5 个未声明默认值的小节是输入文件类关键字（如 `KPOINT`），符合预期。

**③ 离线检索**（`scripts/manuals/test_manual_sections.py`，BM25 全文 + Qwen3 向量 + RRF，不调 API）：

| 臂 | Hit@1 | Hit@3 |
|---|---|---|
| BM25 | 42.9% | 85.7% |
| 向量 | 85.7% | 100% |
| 混合 RRF | 71.4% | 100% |

`fact_in_top1` 71.4%，`fact_in_top3` 92.9%：排名对了但首条不是答案的那几题，都是同族关键字（`SCF/MAX_SCF` vs `MAX_SCF_HISTORY`、`MGRID/CUTOFF` vs `XC/TAU_CUTOFF`）。

**④ 生产链路**（导入 PostgreSQL `cards`，`manual_section` 类型；`RetrievalService` + 路由 + cross-encoder；`eval_manual_pg.py`）：

路由按四个精确信号决定手册卡片是否参与（实现见 `scripts/db/retrieval_service.py`）：

| 信号组合 | 路由 | 候选 |
|---|---|---|
| 关键字 + 意图词（默认值/单位/手册/how to…） | `manual` | 只留命中关键字的手册卡（按软件过滤），论文不参与 |
| 关键字、无意图词 | `hybrid_matched` | 混合检索，只留命中的手册卡 |
| 意图词、无关键字 | `hybrid_intent` | 混合检索，留指定软件的手册卡 |
| 论文指代（论文/文献/作者/paper/authors）或两者都无 | `paper` | 手册卡全部剔除 |

结果（14 原有 + 10 扩批 + 8 中文别名 + 6 第二批 + 4 第三批 + 5 PDF 批 / 20 道论文 dev 题）：

- 手册题：六批共 47 题，45 题 Hit@1（95.7%）、47 题 Hit@5（100%）。
  - 原有 14 题、扩批 10 题、别名 8 题：全部 Hit@1。
  - 第二批 6 题（NAMD 2、OpenMolcas 3、GPAW 1）：5 题第 1，OpenMolcas 的 "Gateway 输入怎么设置"
    排第 2（第 1 是 RASSCF 的 Input 小节，同为 `Input` 关键字）。
  - 第三批 4 题（Psi4、Phonopy、AiiDA、GPUMD）：AiiDA/GPUMD/Phonopy 第 1；Psi4 未进前 5
    （`Convergence Stabilization` 输给同页 `Stability Analysis`）。Phonopy 已按 `<li><code>--option`
    重切，53→98 节，并把 `--mp`/`--mesh` 这类同义写法作为别名。
  - PDF 批 5 题（AMBER 2、Multiwfn 2、FHI-aims 1），按书签重切后：AMBER 两题、Multiwfn ESP、
    FHI-aims 均第 1；Multiwfn RESP 第 2（第 1 是同一节的示例小节）。
- 别名题覆盖 CP2K/VASP 截断能、GROMACS 时间步/控温/控压、QE 收敛阈值、LAMMPS 结构优化/长程静电。
- 扩批 10 题覆盖 LAMMPS、GROMACS、PLUMED、QE，其中 3 题走 `hybrid_matched`（问法不含
  "默认/单位" 这类意图词），其余走 `manual`。
- 论文题 top-5 出现手册卡片的只有 1/20（5%），且那是 dev 集里本身就属于手册型的问题（问 VASP ISMEAR 默认值）。
- 端到端：`pipeline.py --retrieval pg --generate` 的手册题答案带 `[seg:...]`、引用检查通过；
  "VASP 的 PAW 截断能是多少" 路由为 `paper`，答案只引论文；带 "in the paper" 的 ISMEAR 题也路由为
  `paper`，生成层因证据不足拒答。路由判定写进 `step4/logs/pipeline_runs.jsonl` 的 `route` 字段。

短标签→长标签扩展：查询命中 `PBSA` 这类短标签时，同一软件下以该词开头的更长标签
（如 `pbsa in sander and NAB`）也进入候选，由 CE 排序。

路由的防误判措施：`Table N` 表号强制走论文；`include/define/title/calculation/verbosity/table`
等通用关键字和单字母关键字（QE 的 A/B/C）不参与路由匹配。

中文概念别名（只在问题含意图词时展开）：截断能→CUTOFF/ENCUT/ecutwfc、时间步/步长→dt/timestep、
收敛阈值/标准/判据→EPS_SCF/conv_thr/EDIFF、控温/恒温→tcoupl/fix_nh/fix_langevin、控压/恒压→pcoupl、
混合参数/自洽混合→mixing_beta/BROYDEN_BETA、k 点→KPOINTS/KPOINT/SCHEME、结构优化→IBRION/NSW/
minimize/minimizer、长程静电→kspace_style/coulombtype、增强采样/偏置→METAD/OPES/RESTRAINT。

意图型问题（无精确关键字）里的手册卡还要通过词法门控：卡片正文必须与问题至少共享一个词面 token
（BM25>0），否则剔除。这一条拦掉了"CP2K 的 &FORCE_EVAL 输入段怎么写"这类问题里被向量带进来的
无关手册卡。

### 长卡：`index_text` + 窗口重排

卡片仍是一张卡一个向量，改动只在索引文本和重排：

- 超过 1800 字符的卡，嵌入"关键字/节路径 + 首 400 字 + 末 1200 字"（`scripts/db/index_cards.py`）；
- 重排时对超过 1800 字符的候选按 1800 字窗口打分取最高（`RetrievalService._score`）。

用 8 道只问卡片尾部的问题测（`qa2/longcard_pilot*.json`）：

| 目标 | 向量：现状 → index_text | CE：现状 → 窗口 |
|---|---|---|
| 论文 par0314（PNNP/APT 结论句） | 7 → 6 | 7 → 3 |
| 论文 par0935（扩散系数、开环时间） | 13 → 2 | 31 → 1 |
| VASP IBRION（11/12 重启方式） | 2 → 1 | 2 → 1 |
| VASP PREC（High 的收敛保证） | 1 → 1 | 2 → 1 |
| VASP KPOINTS（生产网格建议） | 11 → 9 | 1 → 1 |

qa2 dev 指标不变（表格 82/86、关系 301/330），说明现有题集不触发长卡尾部，改动没有引入回归。

复现：

```bash
# 抓取（每个目录一个 manifest，--force 重抓）
.venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/fetch_manuals.py \
    文献库/软件手册/*/*/manifest.json
# 切分：CP2K/VASP 用专用脚本，其余用多模式脚本
.venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/extract_sections.py \
    文献库/软件手册/cp2k/2023.1 文献库/软件手册/vasp/wiki
.venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/extract_sections_multi.py \
    文献库/软件手册/lammps/stable 文献库/软件手册/gromacs/2024.5 \
    文献库/软件手册/plumed/2.9 文献库/软件手册/quantum-espresso/7.4 \
    文献库/软件手册/namd/2.14 文献库/软件手册/gpaw/wiki 文献库/软件手册/openmolcas/26.10
# 入库 + 重建卡片向量
.venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/import_manual_cards.py \
    文献库/软件手册/*/*/
.venv-step2/Scripts/python.exe -I -X utf8 scripts/db/index_cards.py .
# 回归（七批）
for f in test_sets/test_questions test_sets/test_questions_v2 \
         test_sets/test_questions_v3 test_sets/test_questions_v4 \
         test_sets/test_questions_v5 test_sets/test_questions_v6 \
         test_sets/test_questions_v7; do
  .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/eval_manual_pg.py \
      --questions 文献库/软件手册/$f.jsonl --k 5
done
```

## 已知限制

1. 覆盖 9 个软件、67 页、921 节，仍不是"完整手册"：每个软件只选了核心作答链，
   CP2K 只覆盖 DFT 主链（能量截断、SCF、OT、混合、k 点），泛函子节（PBE、BLYP 等）未抓；
   GROMACS/QE 虽然小节多，但只来自 5 页/1 页；GPAW 的核心参数页只按 h2 切。
2. 许可未逐页核实：CP2K 页面无许可声明，VASP 页面写 FDL 1.2 "unless otherwise noted"；
   NAMD User's Guide 版权归 UIUC、再分发需授权。正式入库前需要项目方确认可分发范围
   （当前只保存原文，未改写、未外发）。
3. 页面未经文本层审核，也未做表格/公式的 OXR 解析；抽卡时沿用论文层的规则（原文引用 + 版本 + 节号）。
4. 抓取只保存 HTML，没有保存 CSS/图片；离线阅读会缺样式，但正文与代码块完整。
5. 切分质量按源不同：GROMACS 的 `<dt>` 干净（314 个 mdp 参数），NAMD 参数页按 `<li>` 切到 43 节；
   但 QE 的变量说明含表格与 LaTeX，纯文本化后公式会变成符号串，OpenMolcas 的小节标题是
   Description/Dependencies/Keywords 这类通用词，细粒度不够。语义化问题（如 "IPEA shift 有什么作用"）
   缺少意图词时不会进手册层，会走论文并拒答；已用 `ipea`/`gateway` 别名部分补偿。
6. 路由规则是**词表驱动**的：意图词、论文指代、软件名、中文别名都是手写列表；规则变化需要
   重跑 47 题手册回归 + 20 题论文泄漏检查。
7. 手册卡有 BM25 词法腿，但只用于意图型问题的门控（卡片须与问题共享词面 token），不参与最终排序；
   长页向量嵌入"首 400 + 末 1200 字"，不是全文。
8. `--backend pgvector` 的检索评测脚本目前跑不通（`Scorer.fused_order` 期望候选 id 列表，
   `PgKnowledgeBase.search` 返回的是各臂计数），这是论文评测侧的旧问题，与手册路由无关，尚未修。
