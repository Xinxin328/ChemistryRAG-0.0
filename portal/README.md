# ChemistryRAG Portal

本地 Portal 可以浏览 PostgreSQL 中的论文、手册与证据卡，追踪卡片和文本块，并查看混合检索的候选、融合与重排过程。PDF 上传使用同一套文档入库接口，发布后可按文档查询。

## 启动

1. 按[项目启动说明](../START_HERE.md)准备 Python 3.11 环境、PostgreSQL 与 pgvector，初始化数据库并配置 `step4/.env.db.local`。
2. 按[模型清单](../models/README.md)准备 Qwen3-Embedding-0.6B 和 BGE-Reranker-v2-m3。混合检索会在首次查询时加载本地模型。
3. 在项目根目录运行 `start-portal.cmd`，然后在浏览器打开 `http://127.0.0.1:8765/`。

也可以从项目根目录用 PowerShell 启动。

```powershell
& '.\.venv-step2\Scripts\python.exe' -I -B -X utf8 portal/server.py
```

页面的快速检索和证据追踪依赖数据库连接。混合检索还依赖 `step2/kb_v2` 的索引输入和本地模型。演示问题见 [qa.md](qa.md)。示例缓存 `examples.json` 可在准备好本地语料后，用同一 Python 解释器运行 `portal/flow.py` 生成。

## 入库与版本维护

- Portal 上传表单支持论文正文和带书签或可识别标题的 PDF 手册。
- [单篇 PDF 入库工具](../bench/tools/pdf_ingest.py)提供 `ingest`、`status` 和 `search`。论文可在命令行用 `--table` 或 `--formulas` 启用 OXR 增强。配置 OXR 时在本地环境或 `key.env` 中提供凭据。
- [快照命令](../scripts/db/snapshots.py)提供文档准备、发布、历史查询与恢复。

分发内容以源码为主。运行需要已有索引和数据库。模型权重、凭据、数据库文件、生成的示例缓存和运行产物由各自的部署环境提供。
