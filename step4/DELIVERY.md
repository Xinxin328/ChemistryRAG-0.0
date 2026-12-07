# Step 4 交付说明：带引用与拒答的 RAG 问答（2026-11-20）

> 状态：**AI 辅助草稿，无人工审核人**（项目方 2026-11-18 决定本阶段不指定人类审核人）。
> 本文所有数字均为该口径；不得表述为"经人工审核"。

## 1. 固定版本

| 项 | 版本 / 路径 |
|---|---|
| 语料 | `step1/review_round4`（20 篇、2738 个批准 segment；15 篇为文本层审核） |
| 索引 | `step2/kb_v2`（1394 块 / 1176 父单元） |
| 检索配置 | `scripts/step2/step2_config_v3.json`（BM25 40 + 向量 40 + RRF k=60 + late-interaction 重排 pool 40） |
| 嵌入模型 | Qwen3-Embedding-0.6B，revision `97b0c614…` |
| 生成模型 | `deepseek-flash`，外部服务 `https://api.deepseek.com/anthropic`（Anthropic Messages API） |
| 提示词 | `scripts/step4/generate.py`：`ANSWER_SYSTEM` / `SUFFICIENCY_SYSTEM` |
| 题目集 | `step3/questions.jsonl`（79 题，检索诊断）+ `step4/qa/qa_items.jsonl`（68 题，QA 测评集） |
| 评测脚本 | `scripts/step4/{pipeline,given_evidence_run,score_answers,audit_sentences,calibrate_selfcheck}.py` |

## 2. 运行方法

```
PY=.venv-step2/Scripts/python.exe
$PY -I -X utf8 scripts/step4/pipeline.py "问题" --kb step2/kb_v2 --generate
$PY -I -X utf8 scripts/step4/pipeline.py --questions step3/questions.jsonl --split test --kb step2/kb_v2 --generate
```

密钥与端点从 `step4/.env.local` 读取，不写入日志或报告。重建索引见 `scripts/step2/build_v2_inputs.py` →
`build_chunks.py` → `build_indexes.py` → `validate_kb.py`。

## 3. 三条评测线

### 线 ①：检索（`step3/reports/baseline_dev_expanded_4040_rr.md`、`baseline_test_delivery_test.md`）

| 指标 | dev（n=50） | test（n=16） |
|---|---:|---:|
| Hit@5 | 96.0% | 87.5% |
| Recall@5 | 84.5% | — |
| Complete@5 | 72.0% | — |
| MRR@5 | 0.794 | 0.797 |
| Hit@20 | 100% | — |

### 线 ②：给定证据（证据固定为标注 segment）

| 指标 | dev（n=52） | test（n=16） |
|---|---:|---:|
| correct | 15（29%） | 4（25%） |
| partial | 31（60%） | 12（75%） |
| 平均要点覆盖率 | 0.646 | 0.672 |
| 含无依据断言 | 17 | 6 |

### 线 ③：端到端

| 指标 | dev（n=52） | test（n=14） |
|---|---:|---:|
| correct | 11（21%） | 3（21%） |
| partial | 38（73%） | 10（71%） |
| 平均要点覆盖率 | 0.645 | 0.643 |
| 含无依据断言 | 24 | 5 |
| 引用机器初筛通过 | 44/52 | 9/14 |

### 拒答

| | dev | test |
|---|---:|---:|
| 无答案题正确拒答 | 7/7 | 4/4 |
| 可答题误拒 | 0/52 | **2/16（12.5%）** |

拒答由生成层的"证据是否足够"自检决定（不使用 RRF/余弦分数）。在 dev 上校准后采用 `balanced` 判据；
**test 上出现 2 道误拒，说明该判据在 dev 上有轻微过拟合**。按冻结规则，未据此回头修改提示词。

### 逐句支持性审计（dev 端到端）

102 个带引用的句子：supported 94（92%）、partial 4、unsupported 4（其中 2 条是分句产物、
1 条是模型正确的"未找到证据"表述，实质越界 1 条）。

### QA 测评集（68 题，2026-11-20 新建）

形式参考 QCBench（定量化学题 + 容差判定），但答案必须绑原文证据。构成：numeric 40 / factual 20 /
no_answer 8，覆盖 20 篇文档；按整篇文档划分 dev 51 / test 17（`test_sha256 = 1e056773…`）。

| 类型 | dev | test |
|---|---:|---:|
| numeric correct | 25/30（83%） | 9/10（90%） |
| factual correct | 14/15（93%） | 5/5（100%） |
| no_answer correct | 6/6（100%） | 2/2（100%） |

数值题的失败集中在**检索未把含数值的证据送进 top-5**（4 道在 top-20 内但不在 top-5，
2 道未进 top-20），不是模型算错；k=10 对照无净收益。详见 `step4/qa/README.md`。

## 4. 引用与拒答规则

1. **引用**：答案每句必须带 `[seg:<segment_id>]`；机器初筛要求被引 segment 在证据包内、
   且句中数字能在被引文本中找到（问题里复述的数字除外）。机器初筛**不是通过依据**，需复核。
2. **证据包**：随答案返回原文、segment id、PDF/印刷页码、DOI、章节、软件版本标签、`caveats`、
   `held_content_nearby`。
3. **拒答**：题型规则（手册/输入文件类直接拒答、空证据包拒答）+ 生成层自检；自检判据见
   `generate.py: SUFFICIENCY_SYSTEM`，校准记录见 `step4/README.md` §6。

## 7. 冻结后 test 结果（2026-12-07）

配置：`scripts/step2/step2_config_v3.json` + `step2/kb_v2` + `RetrievalService`（路由/别名/窗口重排）。

检索 test（step3 20 题，16 可答，pgvector）：

| 臂 | Hit@5 | MRR@5 |
|---|---|---|
| BM25 | 81.2% | 0.667 |
| 向量 | 87.5% | 0.797 |
| 混合 | **87.5%** | **0.797** |

答案级 test（qa2 17 题，k=5）：

| 类型 | 题数 | correct | partial | wrong |
|---|---|---|---|---|
| numeric | 10 | 8 | 1 | 1（拒答） |
| factual | 5 | 4 | 1 | 0 |
| no_answer | 2 | 2 | 0 | 0 |

严格 correct 14/17（82.4%），含 partial 16/17。结果文件：`step4/qa/results_test_k5.json`、
`step3/reports/baseline_test_test_frozen.md`。

**注意**：该 test 集在 2026-11-20 已用过一次（`step4/qa/results_test.json`），本次是第二次；
因此这次结果不能再当作完全未见的 held-out 估计，只能作为冻结配置下的回归参考。

## 5. 已知局限（必须随交付一起说明）

1. **无人工审核**：题目、答案、评分均为 AI 草稿；评分器与作答模型同族。
2. **语料未经目视核对**：15 篇扩容文档只有文本层审核；公式与表格基本不在索引里，
   相关问题的正确行为是拒答，不能表述为"文献没有"。
3. **test 集覆盖不足**：20 题全部来自 5 篇试点论文，不代表 20 篇语料整体。
4. **test 已用尽且已重复使用**：2026-11-20 与 2026-12-07 各跑过一次；若再据其结果改配置，该集正式转为开发数据，需重写保留题。
5. **拒答校准样本小**：无答案题 dev 7 条、test 4 条。
6. **未完成**：token/费用汇总尚未归一（`usage` 字段口径待核）；无延迟 SLA 承诺
   （端到端中位 7.2 s、p90 15.5 s，供参考）。
7. **外发**：证据片段会发送到外部服务，项目方 2026-11-18 提供密钥即视为授权。

## 6. 复现

```
PY=.venv-step2/Scripts/python.exe
$PY -I -X utf8 scripts/step4/calibrate_selfcheck.py .        # 拒答判据校准（dev）
$PY -I -X utf8 scripts/step4/pipeline.py --questions step3/questions.jsonl --split dev --kb step2/kb_v2 --generate
$PY -I -X utf8 scripts/step4/given_evidence_run.py . --split dev
$PY -I -X utf8 scripts/step4/score_answers.py . --split dev
$PY -I -X utf8 scripts/step4/audit_sentences.py .
```
