# Step 3B 检索基线报告（dev）

运行时间：2026-12-02T08:05:40.461158+00:00
语料快照：`step2/kb_v2`（chunks sha256 `1b71c89ebeec…`）
题目集：`step3/questions.jsonl`（sha256 `841d0a46301f…`，dev 集 59 题）
配置：`scripts/step2/step2_config_v3.json`（sha256 `56b425e671d2…`）

> 开发集运行：用于设计评分口径和选择配置。保留测试集未参与，仍处于冻结状态。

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

## 1. 三路基线总览（可答题，n=50）

| 指标 | BM25 | 向量 | 混合 RRF |
|---|---|---|---|
| Hit@5 | 62.0% | 94.0% | 96.0% |
| Recall@5 | 56.6% | 82.5% | 84.5% |
| GroupRecall@5 | 59.0% | 85.0% | 87.0% |
| Complete@5 | 52.0% | 70.0% | 72.0% |
| MRR@5 | 0.506 | 0.777 | 0.794 |
| Hit@20 | 74.0% | 98.0% | 100.0% |
| Recall@20 | 69.0% | 91.0% | 93.0% |
| MRR@20（去重后截断） | 0.519 | 0.781 | 0.798 |
| MRR（未截断候选，无命中记0） | 0.522 | 0.604 | 0.625 |

同时报告父段落扩展后的证据覆盖（`parent_recall`），与块级覆盖分开，避免把扩展带来的提升混进块级指标：

| 指标 | BM25 | 向量 | 混合 RRF |
|---|---|---|---|
| 父段落扩展 Recall@5 | 56.6% | 82.5% | 84.5% |
| 父段落扩展 Complete@5 | 52.0% | 70.0% | 72.0% |

## 2. 按语言分组（可答题）

**bm25**

| 语言 | 题数 | Hit@5 | Recall@5 | MRR@5 | Hit@20 |
|---|---|---|---|---|---|
| 英文 en | 19 | 89.5% | 79.7% | 0.785 | 100.0% |
| 中文 zh | 31 | 45.2% | 42.5% | 0.334 | 58.1% |

**vector**

| 语言 | 题数 | Hit@5 | Recall@5 | MRR@5 | Hit@20 |
|---|---|---|---|---|---|
| 英文 en | 19 | 94.7% | 81.1% | 0.818 | 100.0% |
| 中文 zh | 31 | 93.5% | 83.3% | 0.753 | 96.8% |

**hybrid**

| 语言 | 题数 | Hit@5 | Recall@5 | MRR@5 | Hit@20 |
|---|---|---|---|---|---|
| 英文 en | 19 | 94.7% | 81.1% | 0.818 | 100.0% |
| 中文 zh | 31 | 96.8% | 86.6% | 0.780 | 100.0% |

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
| s3_dev_030 | 0 | 52 | 是 | 0.0% |
| s3_dev_031 | 7 | 54 | 否 | 100.0% |
| s3_dev_032 | 4 | 85 | 否 | 100.0% |
| s3_dev_034 | 3 | 104 | 否 | 100.0% |
| s3_dev_036 | 4 | 54 | 否 | 100.0% |
| s3_dev_038 | 1 | 75 | 否 | 100.0% |
| s3_dev_040 | 1 | 93 | 否 | 100.0% |
| s3_dev_042 | 5 | 75 | 否 | 100.0% |
| s3_dev_044 | 1 | 76 | 否 | 0.0% |
| s3_dev_046 | 2 | 87 | 否 | 100.0% |
| s3_dev_048 | 2 | 60 | 否 | 0.0% |
| s3_dev_050 | 1 | 91 | 否 | 100.0% |
| s3_dev_052 | 3 | 68 | 否 | 0.0% |
| s3_dev_054 | 1 | 60 | 否 | 100.0% |
| s3_dev_056 | 3 | 67 | 否 | 100.0% |
| s3_dev_058 | 4 | 58 | 否 | 100.0% |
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
> 纯中文字符题（`pure_cjk`）在 dev 中有 7 道：s3_dev_021、s3_dev_022、s3_dev_023、s3_dev_024、s3_dev_025、s3_dev_026、s3_dev_030
> ——**这是题目集的覆盖缺口**：缺少不含任何拉丁/数字术语的中文题，无法用本轮数据复现 Step 2 记录的
> CJK-only 召回为 0 的现象。补题属于 3A 修订（dev 集可改，冻结的 test 集不受影响），应在下一轮题目审核时补上。

## 3. 按题型分组（可答题）

**bm25**

| 题型 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|
| data_provenance | 5 | 80.0% | 73.3% | 0.667 |
| paper_setting | 7 | 42.9% | 42.9% | 0.357 |
| parameter_configuration | 13 | 38.5% | 34.6% | 0.221 |
| result_interpretation | 3 | 33.3% | 33.3% | 0.333 |
| software_usage | 8 | 87.5% | 72.9% | 0.729 |
| table_value | 5 | 80.0% | 80.0% | 0.700 |
| technical_explanation | 7 | 71.4% | 61.4% | 0.607 |
| version_confusion | 2 | 100.0% | 100.0% | 1.000 |

**vector**

| 题型 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|
| data_provenance | 5 | 100.0% | 76.7% | 0.900 |
| paper_setting | 7 | 85.7% | 78.6% | 0.619 |
| parameter_configuration | 13 | 92.3% | 84.6% | 0.756 |
| result_interpretation | 3 | 100.0% | 61.1% | 0.511 |
| software_usage | 8 | 100.0% | 85.4% | 0.792 |
| table_value | 5 | 80.0% | 75.0% | 0.800 |
| technical_explanation | 7 | 100.0% | 92.9% | 0.905 |
| version_confusion | 2 | 100.0% | 100.0% | 1.000 |

**hybrid**

| 题型 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|
| data_provenance | 5 | 100.0% | 76.7% | 0.900 |
| paper_setting | 7 | 85.7% | 78.6% | 0.619 |
| parameter_configuration | 13 | 92.3% | 84.6% | 0.756 |
| result_interpretation | 3 | 100.0% | 61.1% | 0.511 |
| software_usage | 8 | 100.0% | 85.4% | 0.771 |
| table_value | 5 | 100.0% | 95.0% | 1.000 |
| technical_explanation | 7 | 100.0% | 92.9% | 0.905 |
| version_confusion | 2 | 100.0% | 100.0% | 1.000 |

## 4. 按文档分组（可答题）

**bm25**

| doc_id | 文献 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|---|
| doc_04a51f65cf76 |  | 2 | 50.0% | 50.0% | 0.167 |
| doc_0b7f41f5a422 |  | 2 | 0.0% | 0.0% | 0.000 |
| doc_13b0ef8e9a95 |  | 2 | 100.0% | 100.0% | 0.667 |
| doc_2a0fe3065ac8 |  | 2 | 100.0% | 100.0% | 0.600 |
| doc_2cfa1cc47f52 |  | 2 | 100.0% | 75.0% | 1.000 |
| doc_315048085506 |  | 2 | 50.0% | 50.0% | 0.500 |
| doc_3806d3c18816 | Bayesian force fields from active lear | 2 | 100.0% | 65.0% | 0.625 |
| doc_618654a6094b |  | 2 | 50.0% | 16.7% | 0.500 |
| doc_777432b5efaa |  | 2 | 50.0% | 50.0% | 0.167 |
| doc_7ed5f0ce8489 |  | 2 | 50.0% | 50.0% | 0.500 |
| doc_8e13fbc56035 | Towards universal neural network poten | 4 | 75.0% | 75.0% | 0.750 |
| doc_a3ea5a9695dd | Metal-organic frameworks as kinetic mo | 6 | 66.7% | 66.7% | 0.583 |
| doc_b7cf3959b951 |  | 2 | 100.0% | 75.0% | 0.750 |
| doc_d23e7f8ece71 |  | 2 | 50.0% | 50.0% | 0.500 |
| doc_db88ead959ff |  | 2 | 100.0% | 100.0% | 0.667 |
| doc_e4345168e5cb |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_f5e538c35463 | Low-nuclearity CuZn ensembles on ZnZrO | 8 | 25.0% | 20.8% | 0.188 |
| doc_f893717d17f7 |  | 2 | 50.0% | 50.0% | 0.500 |
| doc_fc5c14ec43a2 |  | 2 | 50.0% | 50.0% | 0.500 |

**vector**

| doc_id | 文献 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|---|
| doc_04a51f65cf76 |  | 2 | 50.0% | 50.0% | 0.167 |
| doc_0b7f41f5a422 |  | 2 | 100.0% | 75.0% | 0.417 |
| doc_13b0ef8e9a95 |  | 2 | 100.0% | 100.0% | 0.750 |
| doc_2a0fe3065ac8 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_2cfa1cc47f52 |  | 2 | 100.0% | 75.0% | 0.667 |
| doc_315048085506 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_3806d3c18816 | Bayesian force fields from active lear | 2 | 100.0% | 100.0% | 1.000 |
| doc_618654a6094b |  | 2 | 100.0% | 66.7% | 0.750 |
| doc_777432b5efaa |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_7ed5f0ce8489 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_8e13fbc56035 | Towards universal neural network poten | 4 | 100.0% | 81.2% | 1.000 |
| doc_a3ea5a9695dd | Metal-organic frameworks as kinetic mo | 6 | 83.3% | 83.3% | 0.639 |
| doc_b7cf3959b951 |  | 2 | 100.0% | 50.0% | 0.750 |
| doc_d23e7f8ece71 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_db88ead959ff |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_e4345168e5cb |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_f5e538c35463 | Low-nuclearity CuZn ensembles on ZnZrO | 8 | 100.0% | 70.8% | 0.692 |
| doc_f893717d17f7 |  | 2 | 100.0% | 100.0% | 0.750 |
| doc_fc5c14ec43a2 |  | 2 | 50.0% | 50.0% | 0.500 |

**hybrid**

| doc_id | 文献 | 题数 | Hit@5 | Recall@5 | MRR@5 |
|---|---|---|---|---|---|
| doc_04a51f65cf76 |  | 2 | 50.0% | 50.0% | 0.167 |
| doc_0b7f41f5a422 |  | 2 | 100.0% | 75.0% | 0.417 |
| doc_13b0ef8e9a95 |  | 2 | 100.0% | 100.0% | 0.750 |
| doc_2a0fe3065ac8 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_2cfa1cc47f52 |  | 2 | 100.0% | 75.0% | 0.667 |
| doc_315048085506 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_3806d3c18816 | Bayesian force fields from active lear | 2 | 100.0% | 100.0% | 1.000 |
| doc_618654a6094b |  | 2 | 100.0% | 66.7% | 0.750 |
| doc_777432b5efaa |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_7ed5f0ce8489 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_8e13fbc56035 | Towards universal neural network poten | 4 | 100.0% | 81.2% | 1.000 |
| doc_a3ea5a9695dd | Metal-organic frameworks as kinetic mo | 6 | 100.0% | 100.0% | 0.805 |
| doc_b7cf3959b951 |  | 2 | 100.0% | 50.0% | 0.667 |
| doc_d23e7f8ece71 |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_db88ead959ff |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_e4345168e5cb |  | 2 | 100.0% | 100.0% | 1.000 |
| doc_f5e538c35463 | Low-nuclearity CuZn ensembles on ZnZrO | 8 | 100.0% | 70.8% | 0.692 |
| doc_f893717d17f7 |  | 2 | 100.0% | 100.0% | 0.750 |
| doc_fc5c14ec43a2 |  | 2 | 50.0% | 50.0% | 0.500 |

## 5. 截断曲线（可答题，Hit / Recall / MRR）

| cutoff | bm25 Hit | bm25 Recall | bm25 MRR | vector Hit | vector Recall | vector MRR | hybrid Hit | hybrid Recall | hybrid MRR |
|---|---|---|---|---|---|---|---|---|---|
| k=1 | 44.0% | 36.8% | 0.440 | 66.0% | 55.2% | 0.660 | 68.0% | 57.2% | 0.680 |
| k=3 | 58.0% | 51.5% | 0.497 | 92.0% | 80.2% | 0.773 | 94.0% | 82.2% | 0.790 |
| k=5 | 62.0% | 56.6% | 0.506 | 94.0% | 82.5% | 0.777 | 96.0% | 84.5% | 0.794 |
| k=10 | 70.0% | 66.0% | 0.516 | 96.0% | 87.5% | 0.780 | 98.0% | 89.5% | 0.797 |
| k=20 | 74.0% | 69.0% | 0.519 | 98.0% | 91.0% | 0.781 | 100.0% | 93.0% | 0.798 |

## 6. 逐题命中与排名（展示口径 top-5）

**bm25**

| question_id | 可答性 | 首个命中排名 | Recall@5 | MRR@5 | MRR(池) | 失败阶段/筛查 |
|---|---|---|---|---|---|---|
| s3_dev_011 | answerable | 7 | 0.0% | 0.000 | 0.143 | ranked_below_top5 |
| s3_dev_012 | answerable | 7 | 0.0% | 0.000 | 0.143 | ranked_below_top5 |
| s3_dev_013 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_014 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_015 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_016 | answerable | 4 | 30.0% | 0.250 | 0.250 | hit_in_top5 |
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
| s3_dev_030 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_031 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_032 | answerable | - | 0.0% | 0.000 | 0.043 | fused_below_pool |
| s3_dev_033 | answerable | 3 | 100.0% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_034 | answerable | 11 | 0.0% | 0.000 | 0.091 | ranked_below_top5 |
| s3_dev_035 | answerable | 9 | 0.0% | 0.000 | 0.111 | ranked_below_top5 |
| s3_dev_036 | answerable | 3 | 100.0% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_037 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_038 | answerable | 5 | 100.0% | 0.200 | 0.200 | hit_in_top5 |
| s3_dev_039 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_040 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_041 | answerable | 1 | 50.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_042 | answerable | 8 | 0.0% | 0.000 | 0.125 | ranked_below_top5 |
| s3_dev_043 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_044 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_045 | answerable | 1 | 33.3% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_046 | answerable | - | 0.0% | 0.000 | 0.030 | fused_below_pool |
| s3_dev_047 | answerable | 3 | 100.0% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_048 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_049 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_050 | answerable | 2 | 50.0% | 0.500 | 0.500 | hit_in_top5 |
| s3_dev_051 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_052 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| s3_dev_053 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_054 | answerable | 3 | 100.0% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_055 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_056 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_057 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_058 | answerable | 13 | 0.0% | 0.000 | 0.077 | ranked_below_top5 |
| s3_dev_059 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_001 | answerable | - | 0.0% | 0.000 | 0.045 | fused_below_pool |
| step1_dev_002 | answerable | 2 | 100.0% | 0.500 | 0.500 | hit_in_top5 |
| step1_dev_003 | answerable | 1 | 66.7% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_004 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_005 | answerable | 2 | 100.0% | 0.500 | 0.500 | hit_in_top5 |
| step1_dev_006 | partial | - | 0.0% | 0.000 | 0.000 | not_recalled |
| step1_dev_007 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_008 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_009 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_010 | partial | 2 | 100.0% | 0.500 | 0.500 | hit_in_top5 |

**vector**

| question_id | 可答性 | 首个命中排名 | Recall@5 | MRR@5 | MRR(池) | 失败阶段/筛查 |
|---|---|---|---|---|---|---|
| s3_dev_011 | answerable | 2 | 50.0% | 0.500 | 0.083 | hit_in_top5 |
| s3_dev_012 | answerable | 5 | 33.3% | 0.200 | 0.333 | hit_in_top5 |
| s3_dev_013 | answerable | 2 | 100.0% | 0.500 | 1.000 | hit_in_top5 |
| s3_dev_014 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_015 | answerable | 1 | 75.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_016 | answerable | 1 | 100.0% | 1.000 | 0.250 | hit_in_top5 |
| s3_dev_017 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_018 | no_answer | - | - | - | 0.013 | software_mention_false_support_risk |
| s3_dev_019 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_020 | no_answer | - | - | - | 0.016 | software_mention_false_support_risk |
| s3_dev_021 | answerable | 1 | 100.0% | 1.000 | 0.200 | hit_in_top5 |
| s3_dev_022 | answerable | 3 | 100.0% | 0.333 | 1.000 | hit_in_top5 |
| s3_dev_023 | answerable | 1 | 50.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_024 | answerable | 1 | 50.0% | 1.000 | 0.333 | hit_in_top5 |
| s3_dev_025 | answerable | 2 | 66.7% | 0.500 | 0.167 | hit_in_top5 |
| s3_dev_026 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_027 | no_answer | - | - | - | 0.016 | high_false_support_risk |
| s3_dev_028 | no_answer | - | - | - | 0.016 | page_level_false_support_risk |
| s3_dev_029 | no_answer | - | - | - | 0.016 | high_false_support_risk |
| s3_dev_030 | answerable | 7 | 0.0% | 0.000 | 0.053 | ranked_below_top5 |
| s3_dev_031 | answerable | 1 | 100.0% | 1.000 | 0.333 | hit_in_top5 |
| s3_dev_032 | answerable | 3 | 100.0% | 0.333 | 0.500 | hit_in_top5 |
| s3_dev_033 | answerable | 15 | 0.0% | 0.000 | 0.067 | ranked_below_top5 |
| s3_dev_034 | answerable | 2 | 50.0% | 0.500 | 0.167 | hit_in_top5 |
| s3_dev_035 | answerable | 3 | 100.0% | 0.333 | 0.500 | hit_in_top5 |
| s3_dev_036 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_037 | answerable | 2 | 100.0% | 0.500 | 0.333 | hit_in_top5 |
| s3_dev_038 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_039 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_040 | answerable | 3 | 100.0% | 0.333 | 0.333 | hit_in_top5 |
| s3_dev_041 | answerable | 1 | 50.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_042 | answerable | 1 | 100.0% | 1.000 | 0.200 | hit_in_top5 |
| s3_dev_043 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_044 | answerable | 2 | 100.0% | 0.500 | 0.125 | hit_in_top5 |
| s3_dev_045 | answerable | 1 | 33.3% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_046 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_047 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_048 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_049 | answerable | 1 | 100.0% | 1.000 | 0.333 | hit_in_top5 |
| s3_dev_050 | answerable | 2 | 50.0% | 0.500 | 0.500 | hit_in_top5 |
| s3_dev_051 | answerable | 1 | 50.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_052 | answerable | 1 | 100.0% | 1.000 | 0.050 | hit_in_top5 |
| s3_dev_053 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_054 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_055 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_056 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_057 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_058 | answerable | 2 | 100.0% | 0.500 | 0.200 | hit_in_top5 |
| s3_dev_059 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_001 | answerable | 3 | 100.0% | 0.333 | 1.000 | hit_in_top5 |
| step1_dev_002 | answerable | 1 | 100.0% | 1.000 | 0.143 | hit_in_top5 |
| step1_dev_003 | answerable | 1 | 66.7% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_004 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_005 | answerable | - | 0.0% | 0.000 | 0.000 | not_recalled |
| step1_dev_006 | partial | 1 | 72.7% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_007 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_008 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_009 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_010 | partial | - | 0.0% | 0.000 | 0.000 | not_recalled |

**hybrid**

| question_id | 可答性 | 首个命中排名 | Recall@5 | MRR@5 | MRR(池) | 失败阶段/筛查 |
|---|---|---|---|---|---|---|
| s3_dev_011 | answerable | 2 | 50.0% | 0.500 | 0.143 | hit_in_top5 |
| s3_dev_012 | answerable | 5 | 33.3% | 0.200 | 0.200 | hit_in_top5 |
| s3_dev_013 | answerable | 2 | 100.0% | 0.500 | 1.000 | hit_in_top5 |
| s3_dev_014 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_015 | answerable | 1 | 75.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_016 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_017 | no_answer | - | - | - | 0.032 | software_mention_false_support_risk |
| s3_dev_018 | no_answer | - | - | - | 0.022 | software_mention_false_support_risk |
| s3_dev_019 | no_answer | - | - | - | 0.032 | software_mention_false_support_risk |
| s3_dev_020 | no_answer | - | - | - | 0.033 | software_mention_false_support_risk |
| s3_dev_021 | answerable | 1 | 100.0% | 1.000 | 0.200 | hit_in_top5 |
| s3_dev_022 | answerable | 3 | 100.0% | 0.333 | 1.000 | hit_in_top5 |
| s3_dev_023 | answerable | 1 | 50.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_024 | answerable | 1 | 50.0% | 1.000 | 0.333 | hit_in_top5 |
| s3_dev_025 | answerable | 2 | 66.7% | 0.500 | 0.167 | hit_in_top5 |
| s3_dev_026 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_027 | no_answer | - | - | - | 0.016 | high_false_support_risk |
| s3_dev_028 | no_answer | - | - | - | 0.033 | high_false_support_risk |
| s3_dev_029 | no_answer | - | - | - | 0.033 | high_false_support_risk |
| s3_dev_030 | answerable | 7 | 0.0% | 0.000 | 0.053 | ranked_below_top5 |
| s3_dev_031 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_032 | answerable | 3 | 100.0% | 0.333 | 0.111 | hit_in_top5 |
| s3_dev_033 | answerable | 17 | 0.0% | 0.000 | 0.200 | ranked_below_top5 |
| s3_dev_034 | answerable | 2 | 50.0% | 0.500 | 0.200 | hit_in_top5 |
| s3_dev_035 | answerable | 3 | 100.0% | 0.333 | 0.250 | hit_in_top5 |
| s3_dev_036 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_037 | answerable | 2 | 100.0% | 0.500 | 0.500 | hit_in_top5 |
| s3_dev_038 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_039 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_040 | answerable | 3 | 100.0% | 0.333 | 1.000 | hit_in_top5 |
| s3_dev_041 | answerable | 1 | 50.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_042 | answerable | 1 | 100.0% | 1.000 | 0.167 | hit_in_top5 |
| s3_dev_043 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_044 | answerable | 2 | 100.0% | 0.500 | 0.056 | hit_in_top5 |
| s3_dev_045 | answerable | 1 | 33.3% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_046 | answerable | 1 | 100.0% | 1.000 | 0.083 | hit_in_top5 |
| s3_dev_047 | answerable | 1 | 100.0% | 1.000 | 0.500 | hit_in_top5 |
| s3_dev_048 | answerable | 1 | 100.0% | 1.000 | 0.043 | hit_in_top5 |
| s3_dev_049 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_050 | answerable | 3 | 50.0% | 0.333 | 0.500 | hit_in_top5 |
| s3_dev_051 | answerable | 1 | 50.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_052 | answerable | 1 | 100.0% | 1.000 | 0.035 | hit_in_top5 |
| s3_dev_053 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_054 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_055 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_056 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_057 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| s3_dev_058 | answerable | 2 | 100.0% | 0.500 | 0.200 | hit_in_top5 |
| s3_dev_059 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_001 | answerable | 3 | 100.0% | 0.333 | 0.250 | hit_in_top5 |
| step1_dev_002 | answerable | 1 | 100.0% | 1.000 | 0.333 | hit_in_top5 |
| step1_dev_003 | answerable | 1 | 66.7% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_004 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_005 | answerable | 1 | 100.0% | 1.000 | 0.200 | hit_in_top5 |
| step1_dev_006 | partial | 1 | 72.7% | 1.000 | 0.200 | hit_in_top5 |
| step1_dev_007 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_008 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_009 | answerable | 1 | 100.0% | 1.000 | 1.000 | hit_in_top5 |
| step1_dev_010 | partial | 1 | 50.0% | 1.000 | 0.200 | hit_in_top5 |

## 7. 失败阶段分布（可答题中未在 top-5 命中的题）

| 模式 | 未命中题数 | 失败阶段（阶段:题数） |
|---|---|---|
| bm25 | 19 | fused_below_pool:3 | not_recalled:10 | ranked_below_top5:6 |
| vector | 3 | not_recalled:1 | ranked_below_top5:2 |
| hybrid | 2 | ranked_below_top5:2 |

阶段含义：`ranked_below_top5` 已召回但排在展示范围外（排序问题）；`dropped_by_dedupe` 证据块被去重删除；
`fused_below_pool` 进了单路候选但被融合排到池外；`candidate_only` 只在一路候选中出现；
`not_recalled` 两路候选都没有证据块（召回问题，需改分词或向量表示）。

## 8. 出处可追溯性（可答题）

| 模式 | 口径 | 题数 | doc_matches_annotation | page_matches_annotation | segment_id_present | printed_page_resolved | doi_link_present | section_path_present | 全部通过 |
|---|---|---|---|---|---|---|---|---|---|
| bm25 | top-5 内命中（用户可见） | 31 | 100.0% | 100.0% | 100.0% | 38.7% | 100.0% | 96.8% | 38.7% |
| bm25 | 证据仅在 6–20 名（无展示引用） | 6 | 100.0% | 100.0% | 100.0% | 33.3% | 100.0% | 83.3% | 33.3% |
| vector | top-5 内命中（用户可见） | 47 | 100.0% | 100.0% | 100.0% | 44.7% | 100.0% | 95.7% | 44.7% |
| vector | 证据仅在 6–20 名（无展示引用） | 2 | 100.0% | 100.0% | 100.0% | 0.0% | 100.0% | 50.0% | 0.0% |
| hybrid | top-5 内命中（用户可见） | 48 | 100.0% | 100.0% | 100.0% | 45.8% | 100.0% | 95.8% | 45.8% |
| hybrid | 证据仅在 6–20 名（无展示引用） | 2 | 100.0% | 100.0% | 100.0% | 0.0% | 100.0% | 50.0% | 0.0% |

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
| s3_dev_017 | corpus_absent | 0.0164 | 是 | - | 3 | 0 | software_mention_false_support_risk |
| s3_dev_018 | corpus_absent | 0.0164 | 是 | - | 1 | 1 | software_mention_false_support_risk |
| s3_dev_019 | corpus_absent | 0.0164 | 是 | 6 | 1 | 0 | software_mention_false_support_risk |
| s3_dev_020 | corpus_absent | 0.0164 | 是 | 13 | 3 | 0 | software_mention_false_support_risk |
| s3_dev_027 | index_absent_held | 0.0000 | 否 | - | 0 | 0 | no_doc_match |
| s3_dev_028 | index_absent_held | 0.0164 | 是 | 35 | 0 | 0 | page_level_false_support_risk |
| s3_dev_029 | index_absent_held | 0.0164 | 是 | 18 | 0 | 4 | high_false_support_risk |

**vector**

| question_id | 无答案类型 | 最高 RRF | 前5条含指定文档 | 与相关片段同页 | 提到目标软件 | 邻近 held 块数 | 筛查 |
|---|---|---|---|---|---|---|---|
| s3_dev_017 | corpus_absent | 0.0164 | 是 | - | 1 | 1 | software_mention_false_support_risk |
| s3_dev_018 | corpus_absent | 0.0128 | 是 | - | 1 | 1 | software_mention_false_support_risk |
| s3_dev_019 | corpus_absent | 0.0156 | 是 | 6 | 1 | 0 | software_mention_false_support_risk |
| s3_dev_020 | corpus_absent | 0.0164 | 是 | 13 | 3 | 0 | software_mention_false_support_risk |
| s3_dev_027 | index_absent_held | 0.0161 | 是 | 6 | 0 | 2 | high_false_support_risk |
| s3_dev_028 | index_absent_held | 0.0164 | 是 | 35 | 0 | 0 | page_level_false_support_risk |
| s3_dev_029 | index_absent_held | 0.0161 | 是 | 18 | 0 | 4 | high_false_support_risk |

**hybrid**

| question_id | 无答案类型 | 最高 RRF | 前5条含指定文档 | 与相关片段同页 | 提到目标软件 | 邻近 held 块数 | 筛查 |
|---|---|---|---|---|---|---|---|
| s3_dev_017 | corpus_absent | 0.0323 | 是 | - | 2 | 0 | software_mention_false_support_risk |
| s3_dev_018 | corpus_absent | 0.0217 | 是 | - | 2 | 1 | software_mention_false_support_risk |
| s3_dev_019 | corpus_absent | 0.0320 | 是 | 6 | 1 | 0 | software_mention_false_support_risk |
| s3_dev_020 | corpus_absent | 0.0325 | 是 | 13 | 4 | 0 | software_mention_false_support_risk |
| s3_dev_027 | index_absent_held | 0.0161 | 是 | 6 | 0 | 2 | high_false_support_risk |
| s3_dev_028 | index_absent_held | 0.0325 | 是 | 35 | 0 | 1 | high_false_support_risk |
| s3_dev_029 | index_absent_held | 0.0325 | 是 | 18 | 0 | 4 | high_false_support_risk |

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
| 可答题（命中） | 126 | 23.769 | 0.674 |
| 可答题（未命中） | 24 | 18.308 | 0.618 |
| 无答案题 | 21 | 19.541 | 0.620 |

> 只有跑过的路径才有分数：BM25 模式没有余弦列，向量模式没有 BM25 列。三组均值越接近，
> 越说明这些分数不能直接用来做自动拒答；若确实接近，3C/3D 需要单独设计判定环节，
> 不能把“返回了 5 条”当作答案存在的证据。
> 本阶段不虚报自动拒答能力：所有无答案题的人工判断仍为 `pending_human_review`。

## 11. 运行开销

| 模式 | 题数 | 平均总耗时 ms | p50 | p95 | 最大 | 向量编码均值 ms |
|---|---|---|---|---|---|---|
| bm25 | 59 | 0.8 | 0.8 | 1.6 | 2.6 | - |
| vector | 59 | 2529.2 | 2577.1 | 2843.7 | 2964.2 | 92.6 |
| hybrid | 59 | 2721.3 | 2799.4 | 2950.5 | 2979.7 | 94.0 |

索引存储：chunks.jsonl 5090 KB；bm25_index.json 1284 KB；vectors.npy 5576 KB；paragraphs.jsonl 1519 KB

外部 API 调用：0（嵌入模型为本地 `Qwen/Qwen3-Embedding-0.6B`）。

每个模式在计时前先跑 1 次不计时的预热查询，因此表里不含首次模型加载/索引构建的开销；
单次查询耗时按最近秩法取 p50/p95。这里是单机 CPU 单查询延迟，不是并发吞吐。

## 12. partial、父段落扩展与数据完整性

| 模式 | question_id | 入库证据段 | 证据组 | 首个命中排名 | Recall@5 | 失败阶段 |
|---|---|---|---|---|---|---|
| bm25 | step1_dev_006 | 11 | 2 | - | 0.0% | not_recalled |
| bm25 | step1_dev_010 | 2 | 2 | 2 | 100.0% | hit_in_top5 |
| vector | step1_dev_006 | 11 | 2 | 1 | 72.7% | hit_in_top5 |
| vector | step1_dev_010 | 2 | 2 | - | 0.0% | not_recalled |
| hybrid | step1_dev_006 | 11 | 2 | 1 | 72.7% | hit_in_top5 |
| hybrid | step1_dev_010 | 2 | 2 | 1 | 50.0% | hit_in_top5 |

题面里被 held/excluded 的部分是语料缺口（`missing_evidence_segment_ids`），不计入召回分母。

**父段落扩展**：本轮 dev 上没有一道题因为展开到父单元而多覆盖到证据段（额外覆盖的题：无）。
本轮语料里父单元包含块外片段的情况见 `chunk_build.json`；若扩展级覆盖与块级覆盖相等，
**本报告无法从数据上区分块级覆盖与扩展级覆盖**，上面两行相等是结构性的，不是“扩展有效”的证据；
这一点要在 3C 实验 B（切块）时用更长或更细的块重新检查——只有块被切碎时扩展才会起作用。

**无答案题类型在 dev 上的分布**：s3_dev_017=corpus_absent、s3_dev_018=corpus_absent、s3_dev_019=corpus_absent、s3_dev_020=corpus_absent、s3_dev_027=index_absent_held、s3_dev_028=index_absent_held、s3_dev_029=index_absent_held

dev 集的 4 道无答案题**全部是 `corpus_absent`**；4 道 `index_absent_held`（held 表格/公式）在保留测试集里，
本轮未运行。因此“前 5 条落在被 hold 的那一页”这条筛查路径在 dev 上没有被检验过，不能声称它有效；
也不能为了拿到这个数据而提前解冻测试集。若需要，应补写 dev 的 `index_absent_held` 题（3A 修订）。

| 检查 | 结果 |
|---|---|
| 可答题的证据段是否都在索引中 | 100.0% |
| 每题 top-20 与检索器自身结果一致 | **存在不一致** |
| 拓展到父单元后额外覆盖证据的题 | 无 |

## 13. 边界

- dev 集只用于设计口径和选配置；test 集仍冻结，未参与本次任何选择。
- 40 题是诊断规模，不能据此声称通用性能；片段级证据只覆盖 5 篇论文。
- 无手册：软件使用类问题（如 `&FORCE_EVAL`）在库内无答案，属于语料缺口，不是检索失败。
- 系统当前不做自动拒答，也不生成答案；本报告只评价“能否找到证据并回溯出处”。
- 分数是 RRF 排名融合分，不是答案正确概率。
