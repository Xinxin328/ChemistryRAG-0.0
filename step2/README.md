# Step 2 知识块与检索原型（kb_v1，试点）

日期：2026-11-02
输入：`step1/review_v1/approved_segments.jsonl`（971 个已批准 segment）+ `step1/pilot_v3`（只读）
范围：5 篇试点论文。**没有软件手册**；hold 的公式和表格不入库；补充材料与计算数据仍是已记录缺口。

本目录对应 `plan.md` Step 2 的 2A—2D。“完成”只表示流程可用、可重建、可回查，
**不表示检索质量已达标**：质量要由 Step 3 用独立标注的问题—证据集来评估。

## 1. 产物

| 文件 | 内容 |
|---|---|
| `kb_v1/chunks.jsonl` | 335 个检索块：原文、索引文本、位置、标签、caveats |
| `kb_v1/paragraphs.jsonl` | 284 个父单元（段落 / 整表 / 标题块），用于扩展上下文 |
| `kb_v1/bm25_index.json` | BM25 倒排索引（JSON，非 pickle） |
| `kb_v1/vectors.npy` | 335 × 1024 float32 向量，L2 归一化；FAISS `IndexFlatIP` 在加载时由此重建 |
| `kb_v1/chunk_ids.json` | 向量行号 / BM25 文档号 → `chunk_id` |
| `kb_v1/chunk_build.json` | 输入文件 sha256、配置与脚本 sha256、计数、token 统计 |
| `kb_v1/index_build.json` | 模型、revision、权重 sha256、环境版本、耗时、污染检查 |
| `kb_v1/validation.json` | 校验脚本输出 |
| `logs/retrieval_log.jsonl` | 每次查询：配置、两路候选排名、融合结果、耗时、所用索引的 sha256 |
| `smoke/` | 8 条冒烟查询及 hybrid / bm25 / vector 三种模式的输出（流程检查，不是评估） |

脚本在 `scripts/step2/`：`build_chunks.py`、`build_indexes.py`、`retrieve.py`、`validate_kb.py`、
`kb_common.py`，配置为 `step2_config.json`，依赖版本见 `requirements-step2.txt`。

## 2. 怎样使用

在语料根目录、使用 `.venv-step2` 环境运行：

```bash
PY=.venv-step2/Scripts/python.exe
CFG=scripts/step2/step2_config.json

# 混合检索（默认 BM25 20 + 向量 20 → RRF → 展示 5 条）
$PY -I -X utf8 scripts/step2/retrieve.py $CFG step2/kb_v1 "GP kernel cutoff 7.2 hyperparameters"

# 中文提问、限定软件、标注版本是否吻合、附父段落上下文、输出 JSON
$PY -I -X utf8 scripts/step2/retrieve.py $CFG step2/kb_v1 "分子数据集用了什么泛函和基组？" \
    --software Gaussian --version 16 --context --json

# 单路检索（Step 3 实验 A 用）；限定文档；批量查询
$PY -I -X utf8 scripts/step2/retrieve.py $CFG step2/kb_v1 "..." --mode bm25 --doc doc_8e13fbc56035
$PY -I -X utf8 scripts/step2/retrieve.py $CFG step2/kb_v1 --queries questions.jsonl --mode vector --json
```

每条结果包含：原文（逐字取自 clean.txt）、题名、期刊、年份、DOI 链接、PDF 页码与印刷页码
（不一致时另行标出）、章节路径、表号、segment id、软件与版本标签、caveats、
`held_content_nearby`（同一父单元中有未入库的公式或表格）以及审核信息。

参数 `--no-log` 可关闭日志。分数是排名融合分数，**不是答案正确概率**；
系统不会做“库内无答案”的判定，任何查询都会返回最近的若干块（见 §6 例子）。

## 3. 重建

```bash
$PY -I -X utf8 scripts/step2/build_chunks.py  $CFG step2/kb_v1   # 输出目录必须不存在
$PY -I -X utf8 scripts/step2/build_indexes.py $CFG step2/kb_v1
$PY -I -X utf8 scripts/step2/validate_kb.py   $CFG step2/kb_v1
```

已验证可复现：两次独立构建的 `chunks.jsonl`、`paragraphs.jsonl`、`bm25_index.json`、`chunk_ids.json`、
`vectors.npy` 逐字节相同（GPU 编码，float32）。
更换嵌入模型、改切块或改 BM25 分词时，必须新建一个知识库目录并重建全部索引；
`retrieve.py` 若发现 `chunks.jsonl` 或嵌入配置与建库时不同会拒绝运行。

## 4. 设计与依据

### 4.1 切块（plan 2A；参考 [R2] §3.1.1 后半、[R4] §4.4）

- **只用批准 segment。** hold 与 excluded 的文本不进入任何块；
  跨过 hold 内容时在块上记录 `held_gaps`，不插入替代文字。
- **先按结构，再按长度。**
  - 期刊 PDF：一个正文块就是一个段落。
  - arXiv 版式（3806，按行存储）：按缩进、短行加句末标点、编号列表、悬挂缩进把行拼回段落。
  - 跨栏拆开的图注合并为一个单元。
- **表格整表成块。** 7 张已批准的表各成一块，表注、SI 小节标题和脚注都在同一块里，
  不从中间切开。若表格超过 512 tokens，构建会报错，要求改为按行组拆分；目前没有这种情况。
- **长段落递归切分。** 目标约 400 tokens，相邻窗口在句子边界重叠不超过 40 tokens，
  只重叠完整句子。按 Qwen3 自带的 tokenizer 计数。超长句按词切分，从不截断。
- **原文与索引文本分开保存。** `text` 为逐字原文；`index_text` = 题名 + 章节路径 + 表号 + 原文，
  不用模型摘要。
- **短标题前置。** 160 字符以内的标题并入其后的段落；
  后面没有批准内容的孤立标题（2 个 SI 标题）保留为父单元，不单独作为检索块。

统计：335 块；`index_text` token 数最小 29、中位 190、最大 430；43 个父单元被切成多个窗口；
45 个 segment 出现在多于一个块中（都是重叠或长段切分）。

### 4.2 块级标签（plan 2B）

| 字段 | 来源 | 状态 |
|---|---|---|
| `content_type` | 规则（heading / caption / table / data_code_availability / computational_setup / body） | `rule_unreviewed`，只用于展示和辅助排序，不用于排除证据 |
| `software[].name` | 别名正则；允许名称后紧跟并入的引文号（如 `i-PI133`）；单独的 “Gaussian” 不算 | `rule_mention_unreviewed`；提及不等于证明使用 |
| `software[].version` | 只有 Step 1 在**本块所含的已批准 segment** 中逐字记录过版本时才填写，否则 `unknown_not_stated` | 目前只有 VASP 5.4.4（2 块）、Gaussian 16、Bruker OPUS 8.2 |
| `caveats` | Step 1 批准时登记的系统性差异，逐 segment 汇总 | 随检索结果返回 |
| `section_path` | pilot_v3 的启发式章节识别 | `heuristic_not_verified` |
| `doc.licence_from_page` | `software_and_license_evidence.jsonl` 中页面印出的许可声明 | 附证据页码 |
| `review` | segment 级为 `approved_for_index`（`claude-opus-5-5`，`ai_designated_expert`） | 块级 `chunk_review = not_reviewed` |

### 4.3 索引（plan 2C；参考 [R3] §4 Retrievers、[R1] Embedder.py）

- **BM25**：k1 = 0.9，b = 0.4。分词器 `step2-bm25-tok-1.0` 的处理规则：
  - 带连字符或加号的术语同时保留整体和各部分（`ci-neb`/`ci`/`neb`、`zeo++`、`gga+u`）；
  - 版本号与数值不拆开（`5.4.4`、`3.25`）；
  - 保留希腊字母（`ωb97x`）；
  - 统一 `˚A` → `Å` 和各种减号；
  - 中文按单字加双字切分。
- **向量**：Qwen/Qwen3-Embedding-0.6B，revision `97b0c614…`，Apache-2.0，1024 维，float32。
  - 编码方式：左填充，取最后一个 token，L2 归一化，内积检索。
  - 文档不加前缀，查询使用英文指令模板（见配置 `query_task`）。
  - 本地运行（RTX 4060），无外部 API 调用；建库编码约 27 s。
- **选型理由**：需要中文问题检索英文论文，且只能本地运行。BGE-M3 主分支只提供 pickle 格式的 `.bin` 和 ONNX，
  按 plan 2C“不直接加载不可信的序列化文件”的要求，选择提供官方 safetensors 的 Qwen3-Embedding。
  - 13 个模型文件均与上游 sha256 / git oid 核对一致，权重加载前会再次校验。
  - 模型从 hf-mirror.com 下载。
  - 加载后复现了模型卡的参考相似度（误差约 1e-6）。
  - BGE-M3、multilingual-e5-large 等留给 Step 3 实验 C 比较。

### 4.4 混合检索（plan 2D；参考 [R3] §4 RRF）

- 两路各取 20 个候选，用 RRF（k = 60）融合，展示 5 条。这些是起始参数，不是最优值。
- **去重**：同一父单元内、共享字符超过较短块 50% 的结果只保留排名高的一个，被去掉的记入日志。
- **`--software` 过滤**：只依据规则标签。**`--version` 不做过滤，只做标注**：
  - `matches_requested`：与指定版本一致；
  - `different_version`：印出的版本不同；
  - `version_unknown_not_evidence_for_requested`：版本未说明，不当作指定版本的证据。

## 5. 校验

`validate_kb.py` 检查：
1. Step 1 输入的 sha256 与建库时一致；
2. 块编号唯一、父子关系一致；
3. 每块原文能从 clean.txt 按偏移逐字重组，页码与 bbox 和 pilot_v3 一致；
4. 只含批准 segment，且全部批准 segment 都有着落（969 个在块中，2 个在不入库的标题中）；
5. `index_text` 结构正确且不超过 512 tokens；
6. 填写的版本号必须在本块原文中逐字出现；
7. BM25 索引、向量与块文件一一对应，sha256 与建库记录一致；
8. 开发问题文本不出现在索引中（plan §3.5）；
9. 不存在 `domain_expert` / `expert_confirmed` 声明。

负例验证：把某块中的 “520 eV” 改成 “500 eV”，或往块里塞入一个 hold segment，校验都会失败。

## 6. 冒烟检查（不是评估）

`smoke/` 里的 8 条查询是工程自测，没有使用 Step 1 的 10 个开发问题（那些留给 Step 3 开发集）。
观察结果：

| 查询 | 现象 |
|---|---|
| 计算锂离子扩散活化能时用了哪些方法，结果是多少？ | 向量检索第 1 名即 8e Table 1（p4）。**BM25 对纯中文问题返回 0 条**，混合结果完全来自向量这一路 |
| VASP 5.4.4 PAW 520 eV GGA+U | 前 2 名为 8e p7 的 DFT 条件段，带版本标签 5.4.4 |
| Zeo++ pore volume | BM25 第 1 名是正确段落（a3 p6），**向量检索把 8e 晶格参数段排在第 1**，融合后正确段落只排第 2；加 `--software Zeo++` 后为第 1 |
| GP kernel cutoff 7.2 hyperparameters / Hubbard U values for Co and Ni | 三种模式第 1 名都是对应整表 |
| CP2K 的 &FORCE_EVAL 输入段怎么写？ | 手册类问题，库内没有支持证据；系统照样返回 5 条（第 1 名只是“用了 CP2K”的方法段）。这是预期行为，也是 Step 3 无答案题的现成例子 |

查询延迟：首个查询约 220 ms（含 GPU 预热），之后每条 35–60 ms；BM25 每条不到 1 ms。

## 7. 已知局限与交给 Step 3 的事项

1. **软件配置类问题完全不覆盖**（试点没有手册）。原型上的任何结论只适用于论文语料。
2. **BM25 无法处理中文对英文的检索**，跨语种完全依赖向量；Step 3 实验 A 应按语言分组报告。
3. 参数块、表格和公式附近的块有 60 个带 `held_content_nearby`，其中一些只是公式前的引导句
   （例：fea p8 “…as follows:”），单独看不完整。展示时会标出，但不会补写公式。
4. 段落边界依赖 pilot_v3：若 Step 1 的一个 segment 本身跨了两个段落（例：3806 p11 b004），切块不会在 segment 内部再切。
5. `content_type` 与软件标签是未经审核的规则标签；块级内容没有逐块人工核查，
   只抽查了 7 张表、9 个标题块、30 处参数段落切分边界和随机样例。
6. 起始参数（400/40 tokens、20+20 候选、RRF k = 60、top-5、BM25 k1/b）均未调优，按 plan 3C 用开发集比较后再定。
7. 开发问题 005、006、008、010 的部分证据是 hold 或 excluded，Step 3 应按“部分可答”计分。

## 8. 发现的 Step 1 不一致（已于 2026-11-02 修复）

原 `document_labels.jsonl` 中 f5（`doc_f5e538c35463`）和 8e（`doc_8e13fbc56035`）的 `license_status` 是 `unknown`，
与 `software_and_license_evidence.jsonl` 记录的页面 CC BY 4.0 声明（f5 p15、8e p11）不一致。

修复：`build_review_round3.py` 改为按本轮页面许可证据设定 `license_status`，并新增
`license_evidence_segment_ids`；`validate_review_round3.py` 增加一致性检查（修复前在旧文件上报错，修复后通过）。
Step 1 重建后只有 `document_labels.jsonl` 变化。随后重建 kb_v1：只有 f5、8e 共 116 个块的
`step1_license_status` 由 `unknown` 变为 `license_stated_in_pdf`；`vectors.npy`、`bm25_index.json`、
`paragraphs.jsonl`、`chunk_ids.json` 字节不变，检索结果不受影响。3806 全文无许可声明，仍为 `unknown`（C-09）。
