# 模块二 RAG 交付报告（2026-12-07）

范围：20 篇计算化学论文 + 16 个软件手册，按《自主科研Agent-项目总览》模块二口径交付：
五类卡片、五类关系、PostgreSQL+pgvector、按位置评测、不用大模型判分。
所有题目、答案、评分均为 **AI 辅助草稿**；项目方 2026-11-18 决定本阶段不指定人类审核人。

---

## 1. 架构

```
论文 PDF ── PyMuPDF 文本层（segment，页/bbox，引用权威）
        └─ SoMark OXR（表格 HTML、公式 LaTeX）→ 表行/公式卡片
软件手册 ── HTML（CP2K/VASP/LAMMPS/…）或 PDF（书签切分）→ 手册小节卡片
                    ↓
        PostgreSQL：originals / cards / chunks / vectors / entities / edges
                    ↓
检索：BM25(块) + pgvector(块) + 卡片向量 → RRF → 路由过滤 → bge-reranker-v2-m3 重排
                    ↓
生成：证据包 → 充分性自检（不足则拒答）→ 作答 → 逐句引用机器校验 → 日志
```

- 卡片嵌入：Qwen3-Embedding-0.6B（1024 维）；长卡用"关键字/节路径 + 首 400 + 末 1200 字"，
  重排时按 1800 字窗口取最高分。
- 手册路由：关键字/别名 + 意图词 + 软件名；论文指代或 `Table N` 强制走论文；
  意图型问题里的手册卡需通过词法门控。
- 引用：答案中的 `[seg:…]` 必须存在于证据包，数字须在引用片段或题录元数据中出现。

## 2. 卡片与关系

| 卡片类型 | 数量 | 来源 |
|---|---|---|
| method_paragraph | 980 | 论文正文段落 |
| table_row | 182 | OXR 表格（28 张表） |
| formula | 206 | OXR 公式（LaTeX） |
| manual_section | 2128 | 16 个软件手册 |
| input_setting | 0 | **缺项目方输入文件样本（W2）** |
| log_fix | 0 | **缺 681 条清洗对话（W6.3）** |

关系：1112 个实体、418 条边（uses/reports/studies），LLM 抽取 + 原文引文机械校验，
抽样复核精确率 88%。边只在同一张卡内成立。

## 3. 指标

### 3.1 论文检索（qa2 dev）

| 类型 | 题数 | Hit@5 | 备注 |
|---|---|---|---|
| table_value | 86 | 82（95.3%） | 卡片索引；块索引为 0（表在 Step 1 被 hold） |
| relation | 330 | 301（91.2%） | 卡片 + CE |

### 3.2 手册层（qa2 manual split，47 题）

| 指标 | 结果 |
|---|---|
| Hit@1 | 45/47（95.7%） |
| Hit@3 / Hit@5 | 47/47（100%） |
| 论文 dev 题混入手册卡 | 1/20（该题本身是手册型问题） |

覆盖 16 个软件：CP2K、VASP、LAMMPS、GROMACS、PLUMED、Quantum ESPRESSO、NAMD、GPAW、
OpenMolcas、Psi4、Phonopy、AiiDA、GPUMD、AMBER、Multiwfn、FHI-aims；
83 页 HTML + 3 个 PDF（按书签切），共 2128 节。

### 3.3 存储后端一致性（dev，交付配置）

| 指标 | BM25 | 向量 | 混合 |
|---|---|---|---|
| pgvector Hit@5 | 62.0% | 94.0% | 96.0% |
| faiss Hit@5 | 62.0% | 94.0% | 96.0% |

Complete@5：52/70/72%；Hit@20：74/98/100%。两后端逐项一致。

### 3.4 冻结后 test（2026-12-07，第二次使用）

检索（20 题 / 16 可答）：BM25 81.2%、向量 87.5%、混合 **87.5%**，MRR 0.797。

答案级（17 题）：严格 correct **14/17（82.4%）**，含 partial 16/17；
numeric 8/10、factual 4/5、no_answer 2/2。

### 3.5 缺参拒答（absent，11 题）

| 判定 | 题数 |
|---|---|
| 拒答 | 5 |
| 由手册正确回答（ISMEAR） | 1 |
| **无支撑证据仍作答** | **5** |

剔除 2 道现已可由手册回答的题后，真正缺参的 9 题中拒答 4 题（44%），
另有 5 题（补充表、公式、数据集规模）在证据不足时仍生成了答案——**这是当前最大的质量风险**，
需在交付说明中明确，不能把答案当作论文事实。

## 4. 已知限制

1. **无人工审核**：题目、答案、评分均 AI 草稿；评分器与作答模型同族。
2. **拒答不自洽**：缺参题仅 44% 拒答，5 题无支撑作答；CP2K FORCE_EVAL 题反而被拒。
3. **test 已二次使用**：2026-11-20、2026-12-07 各一次；不能当作完全 held-out。
4. **语料未目视核对**：扩容文档仅文本层审核；公式/表格主要靠 OXR，手册 PDF 靠书签启发式。
5. **手册许可**：NAMD、AMBER、FHI-aims 再分发需授权；Multiwfn 条款待确认；Gaussian 不公开。
6. **手册入口缺失**：ASE、DeePMD、Martini 未找到可抓页面；手册覆盖仍以核心作答链为主。
7. **两题非第 1**：OpenMolcas Gateway 输入、Multiwfn RESP 均第 2（前 5 内）。
8. **外部调用**：生成与 OXR 会把论文/证据发送到外部服务（已获授权）。

## 5. 项目方待决

| 事项 | 需要什么 | 影响 |
|---|---|---|
| 输入设置卡（W2） | 输入文件样本（INCAR/CP2K input 等） | 五类卡片缺一类 |
| 日志修复卡（W6.3） | 681 条清洗对话 | 五类卡片缺一类 |
| 手册许可 | NAMD/AMBER/FHI-aims/Multiwfn 再分发授权 | 决定手册层能否随交付分发 |
| 人类审核 | 是否指定审核人 | 当前记录为豁免 |
| 手册补充 | ASE/DeePMD/Martini 文档入口 | 3 个软件无手册 |

## 6. 复现与文件

| 内容 | 文件 |
|---|---|
| 交付指标 | `step4/DELIVERY_MODULE2.md`（本文） |
| 手册层 | `文献库/软件手册/README.md`、`qa2/results_manual.json` |
| 论文检索 | `qa2/results_dev_crossencoder.json`、`step3/reports/baseline_dev_{pgfix,faissfix}.md` |
| test | `step3/reports/baseline_test_test_frozen.md`、`step4/qa/results_test_k5.json` |
| 缺参 | `qa2/results_absent.json` |
| 数据库 | `scripts/db/schema.sql`、`scripts/db/import_kg.py` |
| 检索服务 | `scripts/db/retrieval_service.py` |
| 手册抓取/切分 | `scripts/manuals/` |

关键命令见根 `README.md` §3。配置与语料哈希记录在 `step3/reports/baseline_test_test_frozen.json`。
