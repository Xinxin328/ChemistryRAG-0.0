# 模块二 RAG 知识库建设计划（合并版）

本文件把原 `plan.md`（Step 1–4）与 `plan2.md`（模块二对齐 W0–W6）合并为一条按阶段推进的
建设路线。每一步都写：**目的、作用、构建过程、产物、验收**。历史设计与决策记录仍见
`PROCESS.md`；交付指标见 `step4/DELIVERY_MODULE2.md`。

---

## 0. 目标与现状

**目标**：为"自主科研Agent"建设一个计算化学 RAG 知识库，回答两类问题：

1. 论文里写了什么（体系、方法、参数、结果、表里的数）；
2. 软件怎么用（关键字含义、默认值、单位、收敛设置）。

按模块二口径交付：五类卡片（方法段落、表行、输入设置、手册小节、日志修复）、
五类实体（体系/方法/软件/阈值/结果）与三类边（uses/reports/studies）、
PostgreSQL+pgvector、按位置评测、不用大模型判分。

**当前状态（2026-12-07）**：

| 层 | 结果 |
|---|---|
| 语料 | 20 篇论文，2738 个批准 segment |
| 检索块 | 1394 块 / 1176 父单元 |
| 卡片 | 3496 张（方法段落 980、表行 182、公式 206、手册小节 2128） |
| 关系 | 1112 实体、418 条边（抽样精确率 88%） |
| 论文 dev | 表格 Hit@5 95.3%，关系 91.2% |
| 手册 47 题 | Hit@1 95.7%，Hit@5 100% |
| 冻结 test | 检索混合 Hit@5 87.5%；答案级严格 14/17 |
| 缺参拒答 | 真正缺参的 9 题拒答 4 题（44%）——当前最大风险 |

---

## 1. 阶段一：语料整理与预处理（Step 1）

### 目的

把 20 篇 PDF 变成**可信、可定位**的文本单元：每一段都能回到页码与 bbox，并记录哪些内容
不可用（公式、表格、扫描件）。

### 作用

- 后续切块、卡片、引用都基于 segment；
- 审核决定决定"哪些内容允许进入索引"，是语料可信度的边界；
- 页码/bbox 是引用检查与人工回溯的基础。

### 构建过程

1. **PDF 解析**：`scripts/prepare_step1.py` 用 PyMuPDF 提取页块，按单栏/双栏启发式排序，
   生成 `step1/corpus_v1/`（20 篇）与试点 `step1/pilot_v3/`（5 篇）。
2. **逐页审核**：
   - 试点 5 篇：逐页对照页图，批准 971 段；
   - 扩容 15 篇：本环境无法渲染大图，改为**文本层审核**（`review_mode=text_layer_only`），
     239 页 / 3838 segment，批准 1767、hold 770、排除 1301；
   - 审核记录在 `step1/review_v1/`、`step1/review_round4/`，逐批日志在 `step1/review_work/`。
3. **文本层核对**：生成 `review_round4` 合并记录（2738 段）；对 770 个 hold 的公式/表格
   不强行入库。
4. **OCR 交叉核对（已移除）**：曾用 PP-OCRv6 对 239 页做数值第二通路，77 处差异全部归因于
   OCR 误读/bbox 重叠，未发现解析器改数；模型与脚本已于 2026-12-07 删除，结果保留在
   `step1/review_work/expand/ocr_crosscheck.json`。

### 产物

`step1/corpus_v1/`、`step1/pilot_v3/`、`step1/review_v1/`、`step1/review_round4/`、
`step1/review_work/`。

### 验收

- 2738 个批准 segment，页码/bbox 非空；
- 试点逐页审核、扩容文本层审核的差异在交付说明中声明；
- 机械审计（控制字符、隐藏文字、上标、上划线）在批准集合上为 0。

---

## 2. 阶段二：知识块与检索（Step 2）

### 目的

把 segment 切成适合检索的块，建立 BM25 + 向量两路召回和融合排序。

### 作用

- 块是检索的最小单位，父单元提供上下文；
- 混合检索解决"词面命中"和"语义命中"两类问题；
- 为后续卡片层提供同一套评测与融合机制。

### 构建过程

1. `build_v2_inputs.py` 合并审核记录，得到可索引 segment；
2. `build_chunks.py`：结构化段落 → 约 400 token 窗口、40 token 重叠；长段保留父单元；
3. `build_indexes.py`：
   - BM25（k1=0.9、b=0.4、自定义中英文分词）；
   - Qwen3-Embedding-0.6B（1024 维，last-token pooling，L2）；
4. `validate_kb.py` 校验块数、向量数、哈希与确定性。

### 产物

`step2/kb_v2/`：`chunks.jsonl`、`paragraphs.jsonl`、`vectors.npy`、`bm25_index.json`、
`chunk_ids.json`。

### 验收

- 1394 块 / 1176 父单元；
- 同配置两次构建逐字节一致；
- 块级检索 dev 指标达到阶段目标。

---

## 3. 阶段三：卡片层与结构解析（模块二 W0.5–W4）

### 目的

把"块里没有或结构丢失"的内容变成**可检索、可引用的卡片**：表格行、公式、方法段落，
并建立实体/关系层与数据库存储。

### 作用

- 表格在 Step 1 被 hold，块索引上表值题命中为 0；表行卡片把它提升到 95.3%；
- 公式卡片让公式可被检索与引用；
- 关系层支撑"体系—方法—软件—阈值—结果"的结构化查询；
- PostgreSQL+pgvector 把块、卡片、向量、实体、边放进同一存储。

### 构建过程

1. **OXR 结构解析**（W0.5）：`scripts/parse/oxr_client.py` 调用 SoMark OXR API，
   输出 `step1/oxr_v1/<doc>/blocks.json`（表格 HTML、公式 LaTeX、bbox）。
   只作结构层，引用仍以 PyMuPDF 原文为准。
2. **表行卡片**（W1）：`extract_table_cards.py` 把 HTML 表切成"一行一张卡"，
   182 张，保留表题、表头、单元格、页/bbox、可引用 segment。
3. **公式卡片**（W1b）：`extract_formula_cards.py` 生成 206 张 LaTeX 公式卡，带上下文。
4. **方法段落卡片**：从 `paragraphs.jsonl` 的 `body_text` 生成 980 张。
5. **实体与关系**（W3）：
   - `extract_relations_llm.py` 用 LLM 抽取 `uses/reports/studies`，要求原文引文；
   - 机械校验 + 抽样复核，418 条边，精确率 88%；
   - `nodes_final.jsonl` 1112 个实体。
6. **数据库**（W4）：`scripts/db/schema.sql` 建 originals/cards/chunks/vectors/entities/edges；
   `import_kg.py` 导入论文卡片与块，`index_cards.py` 建卡片向量（HNSW）。

### 产物

`kg/cards_table.jsonl`、`kg/cards_formula.jsonl`、`kg/nodes_final.jsonl`、
`kg/edges_final.jsonl`、PostgreSQL 表。

### 验收

- 表行 182、公式 206、方法段落 980、手册 2128；
- 表值题从 0% 提升到 95.3%；
- 关系题卡片索引 Hit@5 91.2%；
- pgvector 与 faiss 在 dev 上逐项一致（BM25 62%、向量 94%、混合 96%）。

---

## 4. 阶段四：检索评测与迭代（Step 3 / W5）

### 目的

用固定题集和位置命中指标，判断检索是否真的能找到证据，而不是"看起来相关"。

### 作用

- 79 道诊断题（dev 59 / test 20）驱动 3B 基线、3C 实验、3D 交付；
- 位置命中不受生成模型影响，可复现；
- 后续卡片/路由/手册改动都跑同一套回归。

### 构建过程

1. `build_question_set.py` 生成题目与证据位置；
2. `evaluate_retrieval.py` 跑 BM25 / 向量 / 混合三臂，输出 Hit@k、Recall、Complete、MRR；
3. 实验 A–E：切块参数、BM25 参数、嵌入模型（bge-m3 实测退步并回退）、候选数、late-interaction
   重排；最终交付配置 `step2_config_v3.json`；
4. 卡片层用 `qa2/`：表值 125、关系 418、缺参 11，按位置评测。

### 产物

`step3/questions.jsonl`、`step3/reports/`、`step3/logs/`、`qa2/items.jsonl`。

### 验收

- dev Hit@5 达到交付门槛；
- test 设计上只用一次并记录哈希；实际已二次使用，见 `step4/DELIVERY_MODULE2.md`；
- 表格与关系题分类型报告。

---

## 5. 阶段五：生成、拒答与引用（Step 4）

### 目的

在检索结果上生成一句话答案，并保证：**每个事实句都有引用、数字能在引用片段中找到、
证据不足时拒答**。

### 作用

- 把"检索到片段"变成"可交付的回答"；
- 拒答与引用检查是防止编造的两道闸；
- 日志让每次回答可回溯到证据与路由。

### 构建过程

1. `generate.py` 接 Anthropic 兼容 Messages API（deepseek-flash），两段调用：
   充分性自检 → 作答；
2. `pipeline.py`：检索 → 证据包 → 拒答规则 → 自检 → 作答 → 引用机器检查 → JSONL 日志；
3. 引用检查：`[seg:...]` 必须存在；数字与引用片段/题录元数据比对；
4. 校准与评测：`calibrate_selfcheck.py`、`audit_sentences.py`、`run_qa_eval.py`、
   `score_answers.py`；QA 集 68 题（dev 51 / test 17）。

### 产物

`step4/pipeline.py`、`step4/qa/qa_items.jsonl`、`step4/logs/pipeline_runs.jsonl`、
`step4/DELIVERY.md`、`step4/DELIVERY_MODULE2.md`。

### 验收

- 答案带引用，引用检查可复现；
- 冻结 test：严格 correct 14/17，含 partial 16/17；
- 缺参拒答如实报告（9 题中拒答 4 题）。

---

## 6. 阶段六：手册层（W6）

### 目的

回答"这个关键字怎么写、默认值是多少、收敛不了怎么调"——论文里没有、手册里有。

### 作用

- 手册卡片是模块二第五类卡片（手册小节）的实际落地；
- 路由保证手册只在手册型问题时参与，不污染论文检索；
- 书签/HTML 切分让 16 个软件有可引用的小节。

### 构建过程

1. **抓取**：`scripts/manuals/fetch_manuals.py` 按 manifest 下载 HTML，原文、sha256、
   许可逐目录保存；16 个软件，83 页 HTML + 3 个 PDF。
2. **切分**：
   - HTML：CP2K 锚点、VASP 一页一关键字、LAMMPS/PLUMED 整页、GROMACS `<dt>`、
     QE 双锚点、NAMD `<li>`、其余 h2/h3；
   - PDF：优先 `extract_pdf_toc_manual.py` 按书签切（AMBER 276、Multiwfn 537、FHI-aims 194）；
     无书签时用字号启发式。
3. **入库**：`import_manual_cards.py 文献库/软件手册` 自动发现目录，2128 张卡；
4. **检索**：`retrieval_service.py` 的关键字/别名 + 意图词 + 软件名路由；
   长卡用 `index_text` 嵌入 + 1800 字窗口重排。
5. **回归**：`qa2/manual_items.jsonl` 47 题，`eval_manual.py` 报 Hit、路由分布与论文泄漏。

### 产物

`文献库/软件手册/`、`qa2/manual_items.jsonl`、`qa2/results_manual.json`。

### 验收

- 47 题 Hit@1 95.7%、Hit@5 100%；
- 论文 dev 题手册泄漏 1/20（且该题本身是手册型问题）；
- 手册许可与来源逐目录记录。

---

## 7. 里程碑

| 阶段 | 内容 | 状态 |
|---|---|---|
| M0 | 模型评估（保留 Qwen3） | 完成 |
| M1 | Step 1 语料审核 | 完成（扩容为文本层） |
| M2 | Step 2 混合检索 | 完成 |
| M3 | 卡片 + 关系 + PostgreSQL | 完成 |
| M4 | 评测改写 + 手册层 | 完成 |
| M5 | 冻结 test 与交付报告 | 完成；输入设置/日志卡片待项目方数据 |

---

## 8. 依赖、决策点与风险

### 项目方待决

| 事项 | 需要 | 影响 |
|---|---|---|
| 输入设置卡（W2） | 输入文件样本 | 五类卡片缺一类 |
| 日志修复卡（W6.3） | 681 条清洗对话 | 五类卡片缺一类 |
| 手册许可 | NAMD/AMBER/FHI-aims/Multiwfn | 决定能否随交付分发 |
| 人类审核 | 是否指定审核人 | 当前记录为豁免 |

### 风险

- **缺参拒答不自洽**：9 题中 5 题无支撑仍作答（最大质量风险）；
- **test 已二次使用**：只能作回归参考，不能再当 held-out；
- **文本层审核**：扩容文档未目视核对；公式/表格依赖 OXR 与书签切分；
- **手册入口缺失**：ASE、DeePMD、Martini 未找到可抓页面；Gaussian 不公开；
- **外部服务**：生成与 OXR 会把论文/证据外发。

---

## 9. 明确不做

- 不训练/微调生成模型；
- 不做多智能体、自动执行计算；
- 不做全量 OCR（已移除）；
- 不用大模型判分，评测只看位置与数值比对；
- 不在本阶段补输入设置/日志卡片（缺外部数据）。

---

## 10. 复现入口

- 环境、建库、查询：根 `README.md`；
- 交付指标：`step4/DELIVERY_MODULE2.md`；
- 手册层：`文献库/软件手册/README.md`；
- 调整记录：`PROCESS.md`；
- 打包交接：`scripts/package/build_release.py`、`package/release/START_HERE.md`。
