# Step 3B 文档内诊断报告（oracle-doc，**非基线**）

运行时间：2026-11-13T08:38:44.628150+00:00
语料快照：`step2/kb_v1`（chunks sha256 `548bd274724a…`）
题目集：`step3/questions.jsonl`（sha256 `b3f9bb8be86c…`，dev 集 29 题）
配置：`scripts/step2/step2_config.json`（sha256 `38734dc86022…`）

> **这是诊断运行，不是 3B 基线。** 每题检索被限制在该题标注的正确文档内（`doc` 过滤）。
> 它把“文档路由”这一项人为设成正确，正是 `plan.md` §3.5 禁止用来声称完成全库检索测试的做法。
> 因此本文件**不得**被引用为 3B 的基线数字，只能用于失败归因：区分“找错了文档”与“文档内排序失败”。
> 基线数字见 `baseline_dev.md`。

## 0. 命中口径（运行前固定）

- 证据一律按 Step 1 的 `segment_id` 计分，不绑定 `chunk_id`：检索块与标注证据有字符交集即算覆盖该段。
- **Hit@k**：前 k 条结果至少覆盖 1 个标注证据段。**Recall@k**：覆盖的标注证据段占全部证据段的比例；
  同一段被多个重叠块命中只记一次。**GroupRecall@k**：至少覆盖 1 段的证据组占比。
- **Complete@k**：全部标注证据段都被覆盖。**MRR@k**：第一条覆盖证据的排名倒数，截断范围 k，未命中记 0。
- `mrr_candidates` 用 RRF 未截断顺序，`mrr_pool` 用去重后的候选池顺序，用于区分“召回不到”与“排不到前面”。
- 展示口径为 top-5（`retrieval.final_k=5`）；本次为得到截断曲线一次取 20 条并派生各 cutoff。去重是前缀稳定的，
  因此 top-5 与只取 5 条时完全一致（脚本逐题核对 `ranks_consistent_with_retriever`）。
- **partial** 题只用入库证据计分，held/excluded 部分算语料缺口，不计入分母。
- **no_answer** 题不参与命中统计：系统不做自动拒答，报告候选并由人工判断。

## 1. 三路文档内诊断总览（可答题，n=20）

| 指标 | BM25 | 向量 | 混合 RRF |
|---|---|---|---|
| Hit@5 | 55.0% | 90.0% | 95.0% |
| Recall@5 | 53.3% | 78.9% | 86.7% |
| GroupRecall@5 | 55.0% | 80.0% | 87.5% |
| Complete@5 | 50.0% | 65.0% | 80.0% |
| MRR@5 | 0.492 | 0.796 | 0.827 |
| Hit@20 | 70.0% | 100.0% | 100.0% |
| Recall@20 | 66.7% | 95.0% | 97.5% |
| MRR@20（去重后截断） | 0.514 | 0.806 | 0.834 |
| MRR（未截断候选，无命中记0） | 0.514 | 0.806 | 0.834 |

本集上 `MRR@20`、`mrr_pool`（去重后池）与 `mrr_candidates`（融合未截断）三者逐题相等，说明：
没有证据块被去重删除，也没有证据块的排名落在 20 名之外。**未命中题全部是排序问题，不是召回问题**，
这决定了 3C 的方向：优先调融合与排序，而不是先换嵌入模型。

同时报告父段落扩展后的证据覆盖（`parent_recall`），与块级覆盖分开，避免把扩展带来的提升混进块级指标：

| 指标 | BM25 | 向量 | 混合 RRF |
|---|---|---|---|
| 父段落扩展 Recall@5 | 53.3% | 78.9% | 86.7% |
| 父段落扩展 Complete@5 | 50.0% | 65.0% | 80.0% |

## 2. 按语言分组（可答题）

**bm25**

| 语言 | 题数 | Hit@5 | Recall@5 | MRR@5 | Hit@20 |
|---|---|---|---|---|---|
| 英文 en | 5 | 60.0% | 60.0% | 0.600 | 100.0% |
| 中文 zh | 15 | 53.3% | 51.1% | 0.456 | 60.0% |

**vector**

| 语言 | 题数 | Hit@5 | Recall@5 | MRR@5 | Hit@20 |
|---|---|---|---|---|---|
| 英文 en | 5 | 100.0% | 75.7% | 0.717 | 100.0% |
| 中文 zh | 15 | 86.7% | 80.0% | 0.822 | 100.0% |

**hybrid**

| 语言 | 题数 | Hit@5 | Recall@5 | MRR@5 | Hit@20 |
|---|---|---|---|---|---|
| 英文 en | 5 | 100.0% | 86.7% | 0.740 | 100.0% |
| 中文 zh | 15 | 93.3% | 86.7% | 0.856 | 100.0% |

中文题的 BM25 可服务性（题面里能被 BM25 匹配的拉丁/数字术语数）：

| question_id | 拉丁/数字术语 | BM25 token 总数 | 纯中文字符题 | BM25 候选含证据 |
|---|---|---|---|---|
| s3_dev_011 | 7 | 56 | 否 | 100.0% |
| s3_dev_021 | 0 | 71 | 是 | 0.0% |
| s3_dev_022 | 0 | 69 | 是 | 0.0% |
| s3_dev_023 | 0 | 72 | 是 | 0.0% |
| s3_dev_024 | 0 | 69 | 是 | 0.0% |
| s3_dev_025 | 0 | 78 | 是 | 0.0% |
| s3_dev_026 | 0 | 84 | 是 | 0.0% |
| step1_dev_001 | 4 | 39 | 否 | 100.0% |
| step1_dev_002 | 3 | 30 | 否 | 100.0% |
| step1_dev_003 | 5 | 61 | 否 | 100.0% |
| step1_dev_004 | 5 | 41 | 否 | 100.0% |
| step1_dev_005 | 5 | 27 | 否 | 100.0% |
| step1_dev_007 | 6 | 24 | 否 | 100.0% |
| step1_dev_008 | 5 | 27 | 否 | 100.0% |
| step1_dev_009 | 5 | 27 | 否 | 100.0% |

> 本轮中文题全部含英文软件名、参数名或数字（VASP、cutoff、k 点、H2/CO2、GHSV、Cu-ZnZrOx 等），
> 且每道中文题的 BM25 候选里都出现了证据块，所以 BM25 在中文题上**不是 0 召回**，
> 与 Step 2 用纯中文查询（`md管道是什么？`）观察到的 0 召回不是同一情形。
> 纯中文字符题（`pure_cjk`）在 dev 中有 6 道：s3_dev_021、s3_dev_022、s3_dev_023、s3_dev_024、s3_dev_025、s3_dev_026
> ——**这是题目集的覆盖缺口**：缺少不含任何拉丁/数字术语的中文题，无法用本轮数据复现 Step 2 记录的
> CJK-only 召回为 0 的现象。补题属于 3A 修订（dev 集可改，冻结的 test 集不受影响），应在下一轮题目审核时补上。

## 3. 按题型分组（可答题）

**bm25**

| 题型 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|
| data_provenance | 2 | 50.0% | 33.3% | 0.500 |
| paper_setting | 6 | 66.7% | 66.7% | 0.555 |
| parameter_configuration | 1 | 0.0% | 0.0% | 0.000 |
| result_interpretation | 2 | 0.0% | 0.0% | 0.000 |
| software_usage | 1 | 100.0% | 100.0% | 1.000 |
| table_value | 5 | 80.0% | 80.0% | 0.700 |
| technical_explanation | 3 | 33.3% | 33.3% | 0.333 |

**vector**

| 题型 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|
| data_provenance | 2 | 100.0% | 100.0% | 1.000 |
| paper_setting | 6 | 83.3% | 83.3% | 0.833 |
| parameter_configuration | 1 | 100.0% | 100.0% | 1.000 |
| result_interpretation | 2 | 100.0% | 41.7% | 0.333 |
| software_usage | 1 | 100.0% | 100.0% | 1.000 |
| table_value | 5 | 80.0% | 75.0% | 0.800 |
| technical_explanation | 3 | 100.0% | 73.3% | 0.750 |

**hybrid**

| 题型 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|
| data_provenance | 2 | 100.0% | 100.0% | 1.000 |
| paper_setting | 6 | 83.3% | 83.3% | 0.833 |
| parameter_configuration | 1 | 100.0% | 100.0% | 1.000 |
| result_interpretation | 2 | 100.0% | 41.7% | 0.267 |
| software_usage | 1 | 100.0% | 100.0% | 1.000 |
| table_value | 5 | 100.0% | 100.0% | 0.900 |
| technical_explanation | 3 | 100.0% | 83.3% | 0.833 |

## 4. 按文档分组（可答题）

**bm25**

| doc_id | 文献 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|---|
| doc_3806d3c18816 | Bayesian force fields from active lear | 2 | 50.0% | 50.0% | 0.500 |
| doc_8e13fbc56035 | Towards universal neural network poten | 4 | 75.0% | 75.0% | 0.750 |
| doc_a3ea5a9695dd | Metal-organic frameworks as kinetic mo | 6 | 66.7% | 66.7% | 0.583 |
| doc_f5e538c35463 | Low-nuclearity CuZn ensembles on ZnZrO | 8 | 37.5% | 33.3% | 0.292 |

**vector**

| doc_id | 文献 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|---|
| doc_3806d3c18816 | Bayesian force fields from active lear | 2 | 100.0% | 85.0% | 0.625 |
| doc_8e13fbc56035 | Towards universal neural network poten | 4 | 100.0% | 81.2% | 1.000 |
| doc_a3ea5a9695dd | Metal-organic frameworks as kinetic mo | 6 | 83.3% | 83.3% | 0.833 |
| doc_f5e538c35463 | Low-nuclearity CuZn ensembles on ZnZrO | 8 | 87.5% | 72.9% | 0.708 |

**hybrid**

| doc_id | 文献 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|---|
| doc_3806d3c18816 | Bayesian force fields from active lear | 2 | 100.0% | 100.0% | 0.750 |
| doc_8e13fbc56035 | Towards universal neural network poten | 4 | 100.0% | 87.5% | 1.000 |
| doc_a3ea5a9695dd | Metal-organic frameworks as kinetic mo | 6 | 100.0% | 100.0% | 0.917 |
| doc_f5e538c35463 | Low-nuclearity CuZn ensembles on ZnZrO | 8 | 87.5% | 72.9% | 0.692 |

## 5. 截断曲线（可答题，Hit / Recall / MRR）

| cutoff | bm25 Hit | bm25 Recall | bm25 MRR | vector Hit | vector Recall | vector MRR | hybrid Hit | hybrid Recall | hybrid MRR |
|---|---|---|---|---|---|---|---|---|---|
| k=1 | 45.0% | 37.9% | 0.450 | 75.0% | 62.1% | 0.750 | 75.0% | 62.1% | 0.750 |
| k=3 | 55.0% | 53.3% | 0.492 | 85.0% | 72.1% | 0.783 | 90.0% | 81.7% | 0.817 |
| k=5 | 55.0% | 53.3% | 0.492 | 90.0% | 78.9% | 0.796 | 95.0% | 86.7% | 0.827 |
| k=10 | 70.0% | 66.7% | 0.514 | 95.0% | 88.3% | 0.802 | 100.0% | 90.8% | 0.834 |
| k=20 | 70.0% | 66.7% | 0.514 | 100.0% | 95.0% | 0.806 | 100.0% | 97.5% | 0.834 |

## 6. 逐题命中与排名（展示口径 top-5）

**bm25**

| question_id | 可答性 | 首个命中排名 | Recall@5 | MRR@5 | MRR(池) | 失败阶段/筛查 |
|---|---|---|---|---|---|---|
| s3_dev_011 | answerable | 7 | 0.0% | 0.000 | 0.143 | ranked_below_top5 |
| s3_dev_012 | answerable | 7 | 0.0% | 0.000 | 0.143 | ranked_below_top5 |
| s3_dev_013 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_014 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_015 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_016 | answerable | 6 | 0.0% | 0.000 | 0.167 | ranked_below_top5 |
| s3_dev_017 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_018 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_019 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_020 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_021 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_022 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_023 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_024 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_025 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_026 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_027 | no_answer | - | - | - | 0.000 | no_doc_match |
| s3_dev_028 | no_answer | - | - | - | 0.016 | page_level_false_support_risk |
| s3_dev_029 | no_answer | - | - | - | 0.016 | high_false_support_risk |
| step1_dev_001 | answerable | 3 | 100.0% | 0.333 | 0.333 | hit_in_top5 |
| step1_dev_002 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_003 | answerable | 1 | 66.7% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_004 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_005 | answerable | 2 | 100.0% | 0.500 | 0.500 | hit_in_top5 |
| step1_dev_006 | partial | 4 | 72.7% | 0.250 | 0.250 | hit_in_top5 |
| step1_dev_007 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_008 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_009 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_010 | partial | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |

**vector**

| question_id | 可答性 | 首个命中排名 | Recall@5 | MRR@5 | MRR(池) | 失败阶段/筛查 |
|---|---|---|---|---|---|---|
| s3_dev_011 | answerable | 12 | 0.0% | 0.000 | 0.083 | ranked_below_top5 |
| s3_dev_012 | answerable | 3 | 33.3% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_013 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_014 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_015 | answerable | 1 | 75.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_016 | answerable | 4 | 70.0% | 0.250 | 0.250 | hit_in_top5 |
| s3_dev_017 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_018 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_019 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_020 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_021 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_022 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_023 | answerable | 1 | 50.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_024 | answerable | 3 | 50.0% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_025 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_026 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_027 | no_answer | - | - | - | 0.016 | high_false_support_risk |
| s3_dev_028 | no_answer | - | - | - | 0.016 | page_level_false_support_risk |
| s3_dev_029 | no_answer | - | - | - | 0.016 | high_false_support_risk |
| step1_dev_001 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_002 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_003 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_004 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_005 | answerable | 8 | 0.0% | 0.000 | 0.125 | ranked_below_top5 |
| step1_dev_006 | partial | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_007 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_008 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_009 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_010 | partial | 3 | 100.0% | 0.333 | 0.333 | hit_in_top5 |

**hybrid**

| question_id | 可答性 | 首个命中排名 | Recall@5 | MRR@5 | MRR(池) | 失败阶段/筛查 |
|---|---|---|---|---|---|---|
| s3_dev_011 | answerable | 7 | 0.0% | 0.000 | 0.143 | ranked_below_top5 |
| s3_dev_012 | answerable | 5 | 33.3% | 0.200 | 0.200 | hit_in_top5 |
| s3_dev_013 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_014 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_015 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_016 | answerable | 2 | 100.0% | 0.500 | 0.500 | hit_in_top5 |
| s3_dev_017 | no_answer | - | - | - | 0.033 | software_mention_false_support_risk |
| s3_dev_018 | no_answer | - | - | - | 0.033 | software_mention_false_support_risk |
| s3_dev_019 | no_answer | - | - | - | 0.032 | software_mention_false_support_risk |
| s3_dev_020 | no_answer | - | - | - | 0.033 | software_mention_false_support_risk |
| s3_dev_021 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_022 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_023 | answerable | 1 | 50.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_024 | answerable | 3 | 50.0% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_025 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_026 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_027 | no_answer | - | - | - | 0.016 | high_false_support_risk |
| s3_dev_028 | no_answer | - | - | - | 0.033 | page_level_false_support_risk |
| s3_dev_029 | no_answer | - | - | - | 0.033 | high_false_support_risk |
| step1_dev_001 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_002 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_003 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_004 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_005 | answerable | 2 | 100.0% | 0.500 | 0.500 | hit_in_top5 |
| step1_dev_006 | partial | 1 | 72.7% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_007 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_008 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_009 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_010 | partial | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |

## 7. 失败阶段分布（可答题中未在 top-5 命中的题）

| 模式 | 未命中题数 | 失败阶段（阶段:题数） |
|---|---|---|
| bm25 | 9 | not_recalled:6 | ranked_below_top5:3 |
| vector | 2 | ranked_below_top5:2 |
| hybrid | 1 | ranked_below_top5:1 |

阶段含义：`ranked_below_top5` 已召回但排在展示范围外（排序问题）；`dropped_by_dedupe` 证据块被去重删除；
`fused_below_pool` 进了单路候选但被融合排到池外；`candidate_only` 只在一路候选中出现；
`not_recalled` 两路候选都没有证据块（召回问题，需改分词或向量表示）。

## 8. 出处可追溯性（可答题）

| 模式 | 口径 | 题数 | doc_matches_annotation | page_matches_annotation | segment_id_present | printed_page_resolved | doi_link_present | section_path_present | 全部通过 |
|---|---|---|---|---|---|---|---|---|---|
| bm25 | top-5 内命中（用户可见） | 11 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| bm25 | 证据仅在 6–20 名（无展示引用） | 3 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| vector | top-5 内命中（用户可见） | 18 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| vector | 证据仅在 6–20 名（无展示引用） | 2 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| hybrid | top-5 内命中（用户可见） | 19 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| hybrid | 证据仅在 6–20 名（无展示引用） | 1 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

检查对象是池内第一条覆盖证据的结果；`top5_hit` 是用户真正会看到出处的题，`pool_only` 的题系统没有给出
展示引用，因此单列、不计入可追溯性通过率。两项分开是为了不把“没展示”当成“展示正确”。

> `page_matches_annotation` 检查返回结果的 PDF 页是否落在标注证据页内。它不等于“页码显示正确”；
> 页码/章节来自 Step 1 映射，逐条正确性已在 Step 1 审核中核查。

## 9. 版本一致性筛查

开发集中没有“指定了软件版本的可答题”，因此该项在 dev 上无可统计数据。

版本一致性的完整检查需要读答案，检索层只能筛查：命中块里是否出现版本不符或版本未标注的软件条目。
`version_unknown_not_evidence_for_requested` 表示该块不能作为指定版本的证据，但也不等于错误。

## 10. 无答案题表现

**bm25**

| question_id | 无答案类型 | 最高 RRF | 前5条含指定文档 | 与相关片段同页 | 提到目标软件 | 邻近 held 块数 | 筛查 |
|---|---|---|---|---|---|---|---|
| s3_dev_017 | corpus_absent | 0.0164 | 是 | - | 1 | 0 | software_mention_false_support_risk |
| s3_dev_018 | corpus_absent | 0.0164 | 是 | - | 2 | 1 | software_mention_false_support_risk |
| s3_dev_019 | corpus_absent | 0.0164 | 是 | 6 | 1 | 0 | software_mention_false_support_risk |
| s3_dev_020 | corpus_absent | 0.0164 | 是 | 13 | 1 | 0 | software_mention_false_support_risk |
| s3_dev_027 | index_absent_held | 0.0000 | 否 | - | 0 | 0 | no_doc_match |
| s3_dev_028 | index_absent_held | 0.0164 | 是 | 35 | 0 | 0 | page_level_false_support_risk |
| s3_dev_029 | index_absent_held | 0.0164 | 是 | 18 | 0 | 4 | high_false_support_risk |

**vector**

| question_id | 无答案类型 | 最高 RRF | 前5条含指定文档 | 与相关片段同页 | 提到目标软件 | 邻近 held 块数 | 筛查 |
|---|---|---|---|---|---|---|---|
| s3_dev_017 | corpus_absent | 0.0164 | 是 | - | 1 | 0 | software_mention_false_support_risk |
| s3_dev_018 | corpus_absent | 0.0164 | 是 | - | 3 | 0 | software_mention_false_support_risk |
| s3_dev_019 | corpus_absent | 0.0164 | 是 | 6 | 1 | 0 | software_mention_false_support_risk |
| s3_dev_020 | corpus_absent | 0.0164 | 是 | 13 | 1 | 2 | software_mention_false_support_risk |
| s3_dev_027 | index_absent_held | 0.0164 | 是 | 6 | 0 | 1 | high_false_support_risk |
| s3_dev_028 | index_absent_held | 0.0164 | 是 | 35 | 0 | 0 | page_level_false_support_risk |
| s3_dev_029 | index_absent_held | 0.0164 | 是 | 18 | 0 | 3 | high_false_support_risk |

**hybrid**

| question_id | 无答案类型 | 最高 RRF | 前5条含指定文档 | 与相关片段同页 | 提到目标软件 | 邻近 held 块数 | 筛查 |
|---|---|---|---|---|---|---|---|
| s3_dev_017 | corpus_absent | 0.0328 | 是 | - | 1 | 0 | software_mention_false_support_risk |
| s3_dev_018 | corpus_absent | 0.0328 | 是 | - | 3 | 0 | software_mention_false_support_risk |
| s3_dev_019 | corpus_absent | 0.0320 | 是 | 6 | 1 | 1 | software_mention_false_support_risk |
| s3_dev_020 | corpus_absent | 0.0325 | 是 | 13 | 1 | 1 | software_mention_false_support_risk |
| s3_dev_027 | index_absent_held | 0.0164 | 是 | 6 | 0 | 1 | high_false_support_risk |
| s3_dev_028 | index_absent_held | 0.0325 | 是 | 35 | 0 | 0 | page_level_false_support_risk |
| s3_dev_029 | index_absent_held | 0.0328 | 是 | 18 | 0 | 4 | high_false_support_risk |

筛查值说明：`index_absent_held/excluded` 类看是否落在被 hold 的那一页——`high_false_support_risk` 表示
前 5 条里既有与 held 内容同页的块、又有父单元内含 held 内容的块，最容易被误当作支持证据。
`corpus_absent` 类看是否返回了提到同一软件的块（`software_mention_false_support_risk`），因为这类题的
风险是把“提到 CP2K/VASP 的句子”当成关键字用法的证据；同页重叠对这类题没有意义。
`topic_level_only` 只到文档级主题相关；`no_doc_match` 连指定文档都没返回。

**这些候选能否被分数区分？**（自动拒答只有在能区分时才可能实现）

先看 RRF 首条分数：单路模式下它恒为 `1/(rrf_k+1)=0.0164`（只有排名、没有分数信息）；
即使混合模式也只有几种离散取值。所以 RRF 分数**不能**作为“库里有答案”的置信度。
下面改用两路的原始分（BM25 分、余弦相似度），这是拒答判定唯一可用的连续信号：

| 分组（各模式合并） | 题数 | 首条 BM25 分均值 | 首条余弦相似度均值 |
|---|---|---|---|
| 可答题（命中） | 48 | 18.553 | 0.641 |
| 可答题（未命中） | 12 | 20.790 | 0.698 |
| 无答案题 | 21 | 15.157 | 0.602 |

> 只有跑过的路径才有分数：BM25 模式没有余弦列，向量模式没有 BM25 列。三组均值越接近，
> 越说明这些分数不能直接用来做自动拒答；若确实接近，3C/3D 需要单独设计判定环节，
> 不能把“返回了 5 条”当作答案存在的证据。
> 本阶段不虚报自动拒答能力：所有无答案题的人工判断仍为 `pending_human_review`。

## 11. 运行开销

| 模式 | 题数 | 平均总耗时 ms | p50 | p95 | 最大 | 向量编码均值 ms |
|---|---|---|---|---|---|---|
| bm25 | 29 | 4.4 | 0.4 | 2.0 | 114.4 | - |
| vector | 29 | 49.1 | 48.7 | 55.8 | 56.8 | 48.4 |
| hybrid | 29 | 47.5 | 46.6 | 57.7 | 59.0 | 46.6 |

索引存储：chunks.jsonl 1315 KB；bm25_index.json 325 KB；vectors.npy 1340 KB；paragraphs.jsonl 376 KB

外部 API 调用：0（嵌入模型为本地 `Qwen/Qwen3-Embedding-0.6B`）。

每个模式在计时前先跑 1 次不计时的预热查询，因此表里不含首次模型加载/索引构建的开销；
单次查询耗时按最近秩法取 p50/p95。这里是单机 CPU 单查询延迟，不是并发吞吐。

## 12. partial、父段落扩展与数据完整性

| 模式 | question_id | 入库证据段 | 证据组 | 首个命中排名 | Recall@5 | 失败阶段 |
|---|---|---|---|---|---|---|
| bm25 | step1_dev_006 | 11 | 2 | 4 | 72.7% | hit_in_top5 |
| bm25 | step1_dev_010 | 2 | 2 | 1 | 100.0% | hit_in_top5 |
| vector | step1_dev_006 | 11 | 2 | 1 | 100.0% | hit_in_top5 |
| vector | step1_dev_010 | 2 | 2 | 3 | 100.0% | hit_in_top5 |
| hybrid | step1_dev_006 | 11 | 2 | 1 | 72.7% | hit_in_top5 |
| hybrid | step1_dev_010 | 2 | 2 | 1 | 100.0% | hit_in_top5 |

题面里被 held/excluded 的部分是语料缺口（`missing_evidence_segment_ids`），不计入召回分母。

**父段落扩展**：本轮 dev 上没有一道题因为展开到父单元而多覆盖到证据段（额外覆盖的题：无）。
kb_v1 里 335 个块中只有 4 个块的父单元还包含块外片段，这 4 个都不在 dev 的证据位置上。因此
**本报告无法从数据上区分块级覆盖与扩展级覆盖**，上面两行相等是结构性的，不是“扩展有效”的证据；
这一点要在 3C 实验 B（切块）时用更长或更细的块重新检查——只有块被切碎时扩展才会起作用。

**无答案题类型在 dev 上的分布**：s3_dev_017=corpus_absent、s3_dev_018=corpus_absent、s3_dev_019=corpus_absent、s3_dev_020=corpus_absent、s3_dev_027=index_absent_held、s3_dev_028=index_absent_held、s3_dev_029=index_absent_held

dev 集的 4 道无答案题**全部是 `corpus_absent`**；4 道 `index_absent_held`（held 表格/公式）在保留测试集里，
本轮未运行。因此“前 5 条落在被 hold 的那一页”这条筛查路径在 dev 上没有被检验过，不能声称它有效；
也不能为了拿到这个数据而提前解冻测试集。若需要，应补写 dev 的 `index_absent_held` 题（3A 修订）。

| 检查 | 结果 |
|---|---|
| 可答题的证据段是否都在索引中 | 100.0% |
| 每题 top-20 与检索器自身结果一致 | 全部一致 |
| 拓展到父单元后额外覆盖证据的题 | 无 |

## 13. 边界

- dev 集只用于设计口径和选配置；test 集仍冻结，未参与本次任何选择。
- 40 题是诊断规模，不能据此声称通用性能；片段级证据只覆盖 5 篇论文。
- 无手册：软件使用类问题（如 `&FORCE_EVAL`）在库内无答案，属于语料缺口，不是检索失败。
- 系统当前不做自动拒答，也不生成答案；本报告只评价“能否找到证据并回溯出处”。
- 分数是 RRF 排名融合分，不是答案正确概率。
