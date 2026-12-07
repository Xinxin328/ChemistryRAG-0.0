# 模块二 RAG 知识库：使用说明

面向第一次接触本仓库的人：按顺序做，能在本机跑起来；每一步都给出可复制的命令和常见错误。

- 设计与构建过程：`plan.md`、`PROCESS.md`
- 交付指标与限制：`step4/DELIVERY_MODULE2.md`
- 手册层说明：`文献库/软件手册/README.md`

所有题目、答案、评分均为 **AI 辅助草稿**。项目方 2026-11-18 决定本阶段不指定人类审核人。

---

## 1. 这个项目是什么

20 篇计算化学论文 + 16 个软件手册的检索与问答系统：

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

当前版本的关键数字：

| 项 | 值 |
|---|---|
| 语料 | 20 篇论文，2738 个批准 segment |
| 检索块 | 1394 块 / 1176 父单元（`step2/kb_v2`） |
| 卡片 | 3496 张（方法段落 980、表行 182、公式 206、手册小节 2128） |
| 手册层 | 16 个软件、83 页 HTML + 3 个 PDF、2128 节 |
| 论文 dev 检索 | 表格 Hit@5 95.3%，关系 91.2% |
| 手册 47 题 | Hit@1 95.7%，Hit@5 100% |
| 冻结 test | 检索混合 Hit@5 87.5%；答案级严格 14/17 |

---

## 2. 环境准备

### 2.1 Python 环境

主环境是仓库根目录的 `.venv-step2`（Python 3.9，基于本机 Anaconda 的 torch/CUDA）：

```bash
.venv-step2/Scripts/python.exe -I -X utf8 -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```

下文命令用 `$PY` 表示 `.venv-step2/Scripts/python.exe`；PowerShell 中调用时要写 `& $PY`。

没有这个环境时重建（需要本机已有 torch；没有时先按 PyTorch 官网装 CPU 版或 CUDA 版）：

```bash
python -m venv .venv-step2 --system-site-packages
.venv-step2/Scripts/pip install -r scripts/step2/requirements-step2.txt
```

模型权重不随仓库分发。按 `models/README.md` 的"下载与校验"把两个模型放到 `models/`：

```bash
pip install -U huggingface_hub
export HF_ENDPOINT=https://hf-mirror.com
hf download Qwen/Qwen3-Embedding-0.6B --revision 97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3 --local-dir models/Qwen3-Embedding-0.6B
hf download BAAI/bge-reranker-v2-m3 --local-dir models/bge-reranker-v2-m3
# 旧版 huggingface_hub 没有 hf 命令时，把 hf download 换成 huggingface-cli download
```

`models/` 清单与哈希见 `models/README.md`，包含：

- `Qwen3-Embedding-0.6B`：检索向量（1024 维）
- `bge-reranker-v2-m3`：cross-encoder 重排（fp16，约 2.3 GB）

### 2.2 数据库（PostgreSQL + pgvector）

手册路由、卡片检索、`--retrieval pg` 都依赖它。

```bash
# 首次：启动容器（镜像走 daocloud；Docker Hub 直连不可用）
docker run -d --name pg-kg \
  -e POSTGRES_PASSWORD=<自定密码> -e POSTGRES_DB=compchem \
  -p 55432:5432 -v pg-kg-data:/var/lib/postgresql/data \
  docker.m.daocloud.io/pgvector/pgvector:pg17

# 以后每次使用
docker start pg-kg
docker exec pg-kg pg_isready -U postgres   # 输出 accepting connections 即可
```

连接串放在 `step4/.env.db.local`（**不要提交**）。从模板复制：

```bash
cp step4/.env.db.example step4/.env.db.local
```

内容：

```
DATABASE_URL=postgresql://postgres:<密码>@localhost:55432/compchem
```

首次建表并导入（约几分钟）。`psql` 只在 Git Bash/WSL 下可用，且需要先把连接串导出：

```bash
export DATABASE_URL=postgresql://postgres:<密码>@localhost:55432/compchem
psql "$DATABASE_URL" -f scripts/db/schema.sql
$PY -I -X utf8 scripts/db/import_kg.py .                     # 论文卡片/块/实体/关系
$PY -I -X utf8 scripts/manuals/import_manual_cards.py 文献库/软件手册        # 手册卡片（自动发现子目录）
$PY -I -X utf8 scripts/db/index_cards.py .                   # 卡片向量
```

Windows 没有 `psql` 时，可在容器里执行：

```bash
# Git Bash
docker exec -i pg-kg psql -U postgres -d compchem < scripts/db/schema.sql
```

```powershell
# PowerShell 不支持 < 重定向
Get-Content scripts/db/schema.sql | docker exec -i pg-kg psql -U postgres -d compchem
```

### 2.3 生成模型凭据

`step4/.env.local`（**不要提交、不要贴进文档**）。从模板复制：

```bash
cp step4/.env.example step4/.env.local
```

内容：

```
STEP4_API_KEY=<组内 API 密钥>
STEP4_API_BASE=https://api.deepseek.com/anthropic
STEP4_MODEL=deepseek-flash
```

接口是 Anthropic 兼容的 Messages API。调用生成时证据片段会外发（项目方提供密钥即视为授权）。
只要检索、不生成答案时不需要这个文件。

### 2.4 OXR（可选）

只有重新解析论文表格/公式时才需要。凭据在 `step1/.env.oxr.local`：

```
STEP4_OXR_KEY=<key>
STEP4_OXR_BASE=https://somark.cn/api/v1
```

---

## 3. 快速开始

以下命令都在仓库根目录执行。**PowerShell 与 Git Bash 写法不同**，先选一种。

```bash
# Git Bash
PY=.venv-step2/Scripts/python.exe
$PY -I -X utf8 ...
```

```powershell
# PowerShell：$PY 前必须有调用运算符 &
$PY = ".venv-step2/Scripts/python.exe"
& $PY -I -X utf8 ...
```

> PowerShell 最常见的错误就是漏掉 `&`，报 `意外的标记 "-X"`。

### 3.1 只查证据（本地，不联网，约 1–3 秒）

```bash
$PY -I -X utf8 scripts/step2/retrieve.py scripts/step2/step2_config_v3.json step2/kb_v2 "VASP 的 PAW 截断能是多少"
```

返回 top-5 原文块，每条带题名、DOI、PDF 页码、章节、软件/版本、`segment_id`。
这条路**不生成答案、不拒答**：库里没有也会返回最近的 5 条。

数据库版（块 + 卡片 + 路由 + cross-encoder）：

```bash
$PY -I -X utf8 scripts/db/pg_retrieve.py scripts/step2/step2_config_v3.json step2/kb_v2 "CP2K CUTOFF 默认值"
```

### 3.2 要带引用的答案（外部 API，约 5–15 秒）

```bash
$PY -I -X utf8 scripts/step4/pipeline.py "CP2K 平面波截断能 CUTOFF 的默认值是多少？" \
    --retrieval pg --generate
```

- 需要数据库与 `step4/.env.local`；
- 答案里的 `[seg:...]` 会被机器检查：引用必须存在、数字必须在引用片段中；
- 每次运行写入 `step4/logs/pipeline_runs.jsonl`（含路由判定 `route`）。

去掉 `--generate` 时使用 stub 生成器（只截取证据首句），用于离线跑通链路。

手册问题直接问即可：

```bash
$PY -I -X utf8 scripts/step4/pipeline.py "LAMMPS 的 units 命令支持哪些单位制？" --retrieval pg --generate
$PY -I -X utf8 scripts/step4/pipeline.py "GROMACS 控温怎么设置？" --retrieval pg --generate
$PY -I -X utf8 scripts/step4/pipeline.py "Multiwfn 的 RESP 电荷怎么设置？" --retrieval pg --generate
```

### 3.3 常用参数

| 想要 | 加什么 |
|---|---|
| 多看几条证据 | `--k 10` |
| 只走关键词 / 只走向量 | `--mode bm25` / `--mode vector` |
| 限定某篇论文 | `--doc doc_777432b5efaa`（可重复） |
| 限定软件 | `--software VASP` |
| 标注版本是否吻合 | `--version 5.4.4`（只标注不过滤） |
| 附父段落上下文 | `--context` |
| 机器可读输出 | `--json` |

### 3.4 整批问题

```bash
$PY -I -X utf8 scripts/step4/pipeline.py --questions step3/questions.jsonl --split dev --generate --retrieval pg
```

---

## 4. 目录

| 路径 | 内容 |
|---|---|
| `step1/corpus_v1/` | 20 篇 PDF 的解析快照（只读输入） |
| `step1/review_round4/` | 试点 + 扩容的审核记录（2738 段） |
| `step1/oxr_v1/` | OXR 结构解析产物（表格/公式源） |
| `step2/kb_v2/` | 检索库（块、向量、BM25 索引） |
| `step2/logs/` | 检索日志 |
| `step3/questions.jsonl`、`reports/` | 检索诊断题与评测报告 |
| `step4/` | 生成管线、拒答、QA 集与结果；交付报告 `DELIVERY_MODULE2.md` |
| `qa2/` | 模块二口径的题库与结果（`manual` split 等） |
| `kg/` | 卡片与实体/关系 JSONL |
| `文献库/` | 原始 PDF；`软件手册/` 是 16 个软件的手册层，测试题在 `test_sets/` |
| `scripts/` | 各阶段脚本：`review/`、`step2/`、`step3/`、`step4/`、`db/`、`manuals/`、`parse/`、`graph/` |
| `models/` | 本地模型（清单见 `models/README.md`） |
| `docs/` | 流程图与设计说明 |

---

## 5. 评测

### 5.1 手册层（47 题）

```bash
# 从 test_sets/test_questions*.jsonl 重新汇总题库（改题后）
$PY -I -X utf8 scripts/qa2/build_manual_items.py
# 检索评测：路由 + 词法门控 + 窗口重排；同时报告论文题的手册泄漏
$PY -I -X utf8 scripts/qa2/eval_manual.py --k 5
```

结果：`qa2/results_manual.json`（当前 Hit@1 95.7%、Hit@5 100%）。

### 5.2 缺参拒答（11 题）

```bash
$PY -I -X utf8 scripts/qa2/eval_absent.py --split all
```

结果：`qa2/results_absent.json`。**当前真正缺参的 9 题只拒答 4 题**，其余会生成无支撑答案，使用时注意。

### 5.3 论文 QA

```bash
$PY -I -X utf8 scripts/step4/run_qa_eval.py . --split dev     # 或 --split test（只跑一次）
$PY -I -X utf8 scripts/step4/rescore_qa.py . --split dev      # 只重算评分，不调用模型
```

结果：`step4/qa/results_<split>.json`，逐题日志 `step4/logs/qa_runs_<split>_k5.jsonl`。

### 5.4 检索评测（论文）

必须显式给交付配置与 kb，否则会用默认的旧 `kb_v1`：

```bash
$PY -I -X utf8 scripts/step3/evaluate_retrieval.py . \
    --config scripts/step2/step2_config_v3.json --kb step2/kb_v2 --backend pgvector --split dev
```

`--split test --allow-frozen-test` 只在配置冻结后使用；test 集已用过两次，再调参会转为开发数据。

---

## 6. 重建

### 6.1 检索库

```bash
$PY -I -X utf8 scripts/step2/build_v2_inputs.py .
$PY -I -X utf8 scripts/step2/build_chunks.py scripts/step2/step2_config_v3.json step2/kb_v2
$PY -I -X utf8 scripts/step2/build_indexes.py scripts/step2/step2_config_v3.json step2/kb_v2
$PY -I -X utf8 scripts/step2/validate_kb.py scripts/step2/step2_config_v3.json step2/kb_v2
```

输出目录必须不存在或为空；构建是确定性的。换嵌入模型、改切块或改 BM25 分词时，必须新建 kb 目录全量重建。

### 6.2 手册层

```bash
# 抓取（每个软件一个 manifest；通配符只在 Git Bash/WSL 下展开，PowerShell 请逐个列出）
$PY -I -X utf8 scripts/manuals/fetch_manuals.py 文献库/软件手册/*/*/manifest.json
# HTML 切分
$PY -I -X utf8 scripts/manuals/extract_sections_multi.py 文献库/软件手册/<software>/<version> ...
# PDF 切分（有书签的优先用 TOC 脚本）
$PY -I -X utf8 scripts/manuals/extract_pdf_toc_manual.py 文献库/软件手册/amber/25 ...
# 入库 + 重建卡片向量
$PY -I -X utf8 scripts/manuals/import_manual_cards.py 文献库/软件手册
$PY -I -X utf8 scripts/db/index_cards.py .
```

详细覆盖、许可和限制见 `文献库/软件手册/README.md`。

---

## 7. 常见问题

| 现象 | 原因 / 处理 |
|---|---|
| PowerShell 报 `意外的标记 "-X"` | `$PY` 前漏了 `&` |
| `connection to server at localhost:55432 failed` | 容器没起：`docker start pg-kg`；Docker Desktop 未运行也会这样 |
| `` `torch_dtype` is deprecated `` | transformers 的弃用提示，不影响结果；可把 `crossencoder.py` 的 `torch_dtype=` 改成 `dtype=` |
| 首次查询很慢 | 要加载嵌入与重排模型（约 10–20 秒），之后单次约 1–3 秒 |
| 拒答 | 证据不足，或问的是手册/输入文件类问题而库里没有对应小节；不代表文献没有 |
| 答案里的数字 | 以引用片段为准；引用检查通过才说明数字在片段中出现 |
| Docker Hub 拉镜像失败 | 使用 `docker.m.daocloud.io` 镜像前缀 |

---

## 8. 把项目交给别人

**不要直接发整个工作区**。它约 4 GB，里面有平台相关的虚拟环境、3.3 GB 模型和 3 个密钥文件；
数据库数据也不在工作区里（在 Docker 卷 `pg-kg-data`）。

### 9.1 必须排除

| 路径 | 原因 |
|---|---|
| `.venv-step2/` | 平台相关，对方应按 §2.1 重建 |
| `step4/.env.local`、`step4/.env.db.local`、`step1/.env.oxr.local`、`step4/.pgpass.local` | 真实密钥；只发同目录的 `.env*.example` |
| `models/` | 3.3 GB；单独传或让对方按 `models/README.md` 下载并校验 sha256 |
| Docker 卷 `pg-kg-data` | 不在工作区；对方按 §2.2 建库导入 |
| `__pycache__/`、`*.pyc` | 缓存 |

### 9.2 建议打包

仓库自带脚本会生成两份目录：

```bash
.venv-step2/Scripts/python.exe -I -X utf8 scripts/package/build_release.py
```

- `package/release/`：可发送副本（约 450 MB，不含模型权重、虚拟环境、日志和密钥）；
- `package/local_only/README.md`：留在本地的项与原因。

也可以手动 tar：

Git Bash / Windows 自带 tar：

```bash
tar -czf corpus-rag-code.tar.gz   --exclude=.venv-step2 --exclude=models   --exclude='*/__pycache__' --exclude='*.pyc'   --exclude='step4/.env.local' --exclude='step4/.env.db.local'   --exclude='step1/.env.oxr.local' --exclude='step4/.pgpass.local'   .
```

这样约 500 MB（含 20 篇论文、解析快照、kb_v2、卡片与手册原文）。
若对方只需要代码和题库，可以再排除 `文献库/` 与 `step1/oxr_v1/`，体积降到几十 MB。

模型单独打包（约 3.3 GB），或让对方按 `models/README.md` 的地址下载并用 sha256 校验。

### 9.3 数据库怎么给对方

推荐让对方按 §2.2 从 `kg/` 与 `step2/kb_v2/` 重建，确定性且不携带环境差异。

若要原样迁移：

```bash
docker exec pg-kg pg_dump -U postgres -Fc compchem > pg-kg.dump

# 对方：
docker exec -i pg-kg pg_restore -U postgres -d compchem < pg-kg.dump
```

### 9.4 发送前检查

- 搜一遍有没有真实密钥：`grep -rn "sk-" --exclude-dir=.venv-step2 --exclude="*.env*" .`
- 确认 `step4/.env.local` 等没有被压缩进去；
- 如已误发密钥，立即在服务端轮换，而不是只删文件；
- `文献库/` 的论文 PDF 与手册有版权/许可限制（NAMD、AMBER、FHI-aims、Multiwfn 等），
  只在授权范围内传递。

## 9. 已知限制（使用前必读）

1. **不是人工审核的答案**：题目、答案、评分均为 AI 草稿，评分器与作答模型同族。
2. **语料覆盖有限**：15 篇扩容文档只做文本层审核；公式/表格经 OXR 入库但未逐项目视核对。
3. **test 已二次使用**：检索与 QA test 在 2026-11-20、2026-12-07 各跑过一次，不能再当作完全 held-out。
4. **缺参拒答不自洽**：11 道 `absent` 题中 5 题拒答、1 题由手册回答、5 题无支撑仍作答；真正缺参的 9 题拒答率 44%。
5. **手册许可**：NAMD、AMBER、FHI-aims 再分发需授权；Multiwfn 条款待确认；Gaussian 手册不公开。
6. **外部调用**：生成阶段会把证据片段发往组内 API；重建 OXR 产物会上传论文。
7. **页图不可视**：本环境无法渲染大于约 16 KB 的图片，因此没有目视核对；曾用的 OCR 数值交叉核对已随模型移除，历史结果保留在 `step1/review_work/expand/ocr_crosscheck.json`。
