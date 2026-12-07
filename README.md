# ChemistryRAG

面向计算化学文献与软件手册的检索增强问答系统。输入自然语言问题，返回带原文位置引用的答案；
证据不足时拒答。检索层同时覆盖论文段落、表格行、公式和软件手册小节。

> 这是"模块二"知识库的代码与数据快照。所有题目、答案、评分为 AI 辅助草稿，不是人工审核结论。

---

## 1. 能做什么

- **论文事实**：某篇论文用了什么体系、方法、参数、结果；表格里的数值。
- **软件用法**：关键字含义、默认值、单位、收敛设置；例如 CP2K `CUTOFF`、VASP `ENCUT`、
  GROMACS `dt`、Multiwfn RESP。
- **带引用回答**：每个事实句带 `[seg:...]`，机器检查引用是否存在、数字是否在引用片段中。
- **拒答**：证据不足、或问题超出语料范围时明确说"没有"，而不是编造。

当前覆盖：

| 项 | 数量 |
|---|---|
| 论文 | 20 篇计算化学论文 |
| 检索块 | 1394 块 / 1176 父单元 |
| 卡片 | 3496 张（方法段落 980、表行 182、公式 206、手册小节 2128） |
| 软件手册 | 16 个软件、83 页 HTML + 3 个 PDF |
| 关系 | 1112 实体、418 条边（uses/reports/studies） |

---

## 2. 架构

```
论文 PDF ─ PyMuPDF 文本层（页码/bbox，引用权威）
        └ OXR（表格 HTML、公式 LaTeX）→ 表行/公式卡片
软件手册 ─ HTML 或 PDF（书签切分）→ 手册小节卡片
                    ↓
        PostgreSQL + pgvector：cards / chunks / vectors / entities / edges
                    ↓
检索：BM25 + 向量 + 卡片向量 → RRF → 手册路由 → cross-encoder 重排
                    ↓
生成：证据包 → 充分性自检（不足拒答）→ 作答 → 逐句引用检查 → 日志
```

关键设计：

- **双源**：论文回答"研究做了什么"，手册回答"软件怎么用"；路由按关键字/别名、意图词、
  软件名决定手册是否参与，论文指代或 `Table N` 强制走论文。
- **卡片化**：表格按行、公式按条、手册按关键字小节切成可引用单元；长卡用"首尾摘要"嵌入
  和窗口重排，避免只看到开头。
- **可评测**：所有评测按命中位置计算，不用大模型判分；dev/test 按整篇文档划分。

---

## 3. 快速开始

### 3.1 依赖

- Python 3.9（仓库开发环境），需要本机已安装 PyTorch（CPU 版即可运行，GPU 更快）
- Docker（PostgreSQL + pgvector）
- 约 4 GB 磁盘（模型 3.3 GB）

```bash
python -m venv .venv-step2 --system-site-packages
.venv-step2/Scripts/pip install -r scripts/step2/requirements-step2.txt
```

Windows PowerShell 中调用 Python 要加 `&`：

```powershell
$PY = ".venv-step2/Scripts/python.exe"
& $PY -I -X utf8 ...
```

### 3.2 模型

权重不随仓库分发，按 `models/README.md` 下载到 `models/`：

```bash
pip install -U huggingface_hub
export HF_ENDPOINT=https://hf-mirror.com
hf download Qwen/Qwen3-Embedding-0.6B \
  --revision 97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3 \
  --local-dir models/Qwen3-Embedding-0.6B
hf download BAAI/bge-reranker-v2-m3 \
  --local-dir models/bge-reranker-v2-m3
```

### 3.3 数据库

```bash
docker run -d --name pg-kg \
  -e POSTGRES_PASSWORD=<密码> -e POSTGRES_DB=compchem \
  -p 55432:5432 -v pg-kg-data:/var/lib/postgresql/data \
  docker.m.daocloud.io/pgvector/pgvector:pg17

docker start pg-kg
cp step4/.env.db.example step4/.env.db.local   # 填连接串
```

```bash
export DATABASE_URL=postgresql://postgres:<密码>@localhost:55432/compchem
psql "$DATABASE_URL" -f scripts/db/schema.sql
.venv-step2/Scripts/python.exe -I -X utf8 scripts/db/import_kg.py .
.venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/import_manual_cards.py 文献库/软件手册
.venv-step2/Scripts/python.exe -I -X utf8 scripts/db/index_cards.py .
```

### 3.4 生成模型（可选）

只有需要"一句话答案"时才配置；只查证据不需要。复制模板并填写：

```bash
cp step4/.env.example step4/.env.local
```

### 3.5 试一条查询

```bash
# 只查证据，本地，不联网
.venv-step2/Scripts/python.exe -I -X utf8 scripts/step2/retrieve.py \
  scripts/step2/step2_config_v3.json step2/kb_v2 "VASP 的 PAW 截断能是多少"
```

```bash
# 带引用的答案
.venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/pipeline.py \
  "LAMMPS 的 units 命令支持哪些单位制？" --retrieval pg --generate
```

更多参数、目录说明、常见问题见本目录的 `README_FULL.md`（完整操作手册）。

---

## 4. 评测

```bash
# 手册 47 题：Hit@1 95.7%、Hit@5 100%
.venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_manual.py --k 5

# 缺参拒答
.venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_absent.py --split all

# 论文 QA（dev）
.venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/run_qa_eval.py . --split dev
```

| 指标 | 结果 |
|---|---|
| 论文 dev 表格 Hit@5 | 95.3% |
| 论文 dev 关系 Hit@5 | 91.2% |
| 手册 47 题 Hit@1 / Hit@5 | 95.7% / 100% |
| 冻结 test 检索混合 Hit@5 | 87.5% |
| 冻结 test 答案级严格正确 | 14/17（82.4%） |
| 缺参题拒答率（真正缺参 9 题） | 4/9（44%） |

---

## 5. 目录

| 路径 | 内容 |
|---|---|
| `scripts/` | 建库、检索、手册抓取、评测、数据库 |
| `step1/` | PDF 解析快照、审核记录、OXR 产物 |
| `step2/kb_v2/` | 检索块、向量、BM25 索引 |
| `kg/` | 卡片、实体、关系 JSONL |
| `qa2/` | 模块二口径题库与结果 |
| `step3/`、`step4/` | 检索评测、生成与 QA |
| `文献库/` | 原始 PDF 与软件手册 |
| `models/` | 模型清单（权重需自行下载） |
| `plan.md`、`PROCESS.md` | 建设计划与调整记录 |
| `DELIVERY` 类文档 | 交付指标与已知限制 |

---

## 6. 已知限制

1. **AI 草稿**：题目、答案、评分为 AI 生成，不是人工审核结论。
2. **缺参拒答不自洽**：真正缺参的 9 题只拒答 4 题，5 题会在证据不足时作答。
3. **test 已二次使用**：只能作回归参考，不能再当完全 held-out。
4. **语料覆盖有限**：15 篇扩容文档只做文本层审核；公式/表格未逐项目视核对。
5. **手册许可**：NAMD、AMBER、FHI-aims 再分发需授权；Multiwfn 条款待确认；Gaussian 不公开。
6. **外部调用**：生成会把证据片段发往外部 API；重建 OXR 产物会上传论文。
