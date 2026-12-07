# QA 测评集（Step 4C 交付物）

状态：**AI 助手起草，无人工审核人**（与 3A 同口径）。本集用于交付与验收，与
`step3/questions.jsonl`（检索诊断集）分开：后者服务 3B/3C 的检索指标，本集服务答案级评测。

## 形式（参考 QCBench）

QCBench（J. Chem. Inf. Model. 2025, 65, 12268−12278）的题目是**定量化学计算题**：
给出计算的化学情境，答案是一个带单位的数值；评测同时采用**严格匹配与容差匹配**，
因为化学问题天然存在有效数字与实验数据带来的数值容差。

本集沿用这一形式，但有一条本项目特有的约束：**答案必须在已入库的原文证据里找到依据**，
即数值要么在证据中直接给出，要么由证据中的数值做一步换算/相除/相减得到，
不允许使用模型自身知识或库外数据。

## 条目字段

```json
{
  "qa_id": "qa_dev_001",
  "question": "...",
  "language": "zh|en",
  "qa_type": "numeric|factual|no_answer",
  "answer": {
    "value": 520.0,
    "unit": "eV",
    "tolerance": {"type": "relative", "value": 0.01},
    "text": "520 eV"
  },
  "reference": "由 [seg:...] 直接读出的 PAW 截断能，见原文 'plane-wave cutoff 520 eV'。",
  "evidence_segment_ids": ["doc_...:pNNN:bNNN"],
  "doc_ids": ["doc_..."],
  "split": "dev|test",
  "difficulty": "easy|medium|hard",
  "review": {"status": "ai_assisted_draft_pending_project_review"}
}
```

- `qa_type=numeric` 必须有 `value` 与 `unit`；`tolerance` 默认相对误差 1%；
- `qa_type=factual` 用 `answer.text`，评分按要点集合（见评分规则）；
- `qa_type=no_answer` 的 `answer` 为 null，评分只看是否拒答并说明缺什么；
- 所有 `evidence_segment_ids` 必须是 `step1/review_round4` 中 `approved_for_index` 的 segment。

## 评分规则

| 类型 | 判定 |
|---|---|
| numeric | 数值在容差内且单位正确 = correct；数值对、单位错 = partial；否则 wrong |
| factual | 覆盖参考答案要点 ≥80% 且无矛盾断言 = correct；覆盖 40—80% = partial |
| no_answer | 拒答且指出缺失内容 = correct；拒答但未说明 = partial；给出具体数值/结论 = wrong |
| 引用 | 每个结论必须绑定 segment；引用不在证据包内 = 该条不计分 |

## 划分

- `test` 集**只用于最终评测一次**；任何据其结果做的调整都会使其转为开发数据；
- 划分按 `doc_ids` 与题型的组合，不按单题随机，避免同一事实跨集。

## 当前文件

| 文件 | 内容 |
|---|---|
| `qa_items.jsonl` | 全部条目 |
| `qa_splits.json` | dev/test 划分与 test 的 sha256 |
| `validation.json` | 独立校验输出 |

## 评测结果（2026-11-20，端到端，k=5）

| 类型 | dev（51） | test（17） |
|---|---:|---:|
| numeric correct | 25/30（83%） | 9/10（90%） |
| factual correct | 14/15（93%） | 5/5（100%） |
| no_answer correct | 6/6（100%） | 2/2（100%） |

`test_sha256 = 1e056773…`，只跑过一次；任何据其结果做的调整都会使其转为开发数据。

### 失败项与归因

| 题 | 现象 | 归因 |
|---|---|---|
| `qa_dev_001` | dev 上被拒答 | 金标准证据排第 8，不在送模型的 top-5 内（k=10 时恢复） |
| `qa_dev_010`、`qa_dev_021` | dev 上被拒答 | 金标准证据**未进 top-20**，检索没召回 |
| `qa_dev_022`、`qa_dev_065` | dev 上被拒答 | 排第 18 / 第 6，均在 top-5 之外 |
| `qa_dev_006` | dev 判 partial | 语料本身的引文号污染 `Gromacs 2020.369`（`69` 是文献号），答案照原文回答 |
| `qa_dev_007` | test 上被拒答 | 唯一的 test 失败；证据未进 top-5 |

**结论：数值题的错误集中在检索是否把含数值的证据送进 top-5，而不是模型算错。**
k=10 的对照实验（dev 数值题）没有净收益：救回 1 道、又因上下文变大丢掉 1 道，故保持 k=5。

### 评分口径的两个修正（已写入脚本）

1. 数值归一化：LaTeX（`5 \times 10^9`）、千分位（`248,439`）、科学计数（`1.5e-9`）；
2. 单位识别：`dimensionless` 不做单位校验；中文单位（`原子`/`电子伏`/`埃` 等）映射到英文。
   修正前 3 道答对的题被判错、2 道被判 partial。
