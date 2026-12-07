# 从这里开始

这是可发送的项目副本。完整说明见 `README.md`，下面是拿到后最短的上手路径。

## 1. 环境

```bash
python -m venv .venv-step2 --system-site-packages
.venv-step2/Scripts/pip install -r scripts/step2/requirements-step2.txt
# 需要本机已有 torch；没有时先按 PyTorch 官网安装 CPU 或 CUDA 版
```

## 2. 模型

`models/` 只有清单，没有权重。按 `models/README.md` 下载：

- `Qwen3-Embedding-0.6B`（约 1.2 GB）
- `bge-reranker-v2-m3`（约 2.3 GB）

放到 `models/` 对应目录，并用清单里的 sha256 校验。缺模型时检索无法启动。

## 3. 凭据与数据库

```bash
cp step4/.env.example step4/.env.local        # 填生成 API key
cp step4/.env.db.example step4/.env.db.local  # 填数据库密码
```

启动 PostgreSQL（详见 README §2.2）：

```bash
docker run -d --name pg-kg -e POSTGRES_PASSWORD=<密码> -e POSTGRES_DB=compchem \
  -p 55432:5432 -v pg-kg-data:/var/lib/postgresql/data \
  docker.m.daocloud.io/pgvector/pgvector:pg17
docker start pg-kg
```

```bash
export DATABASE_URL=postgresql://postgres:<密码>@localhost:55432/compchem
psql "$DATABASE_URL" -f scripts/db/schema.sql
# PowerShell 没有 psql 时：
# Get-Content scripts/db/schema.sql | docker exec -i pg-kg psql -U postgres -d compchem
.venv-step2/Scripts/python.exe -I -X utf8 scripts/db/import_kg.py .
.venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/import_manual_cards.py 文献库/软件手册
.venv-step2/Scripts/python.exe -I -X utf8 scripts/db/index_cards.py .
```

## 4. 试一条查询

```bash
.venv-step2/Scripts/python.exe -I -X utf8 scripts/step2/retrieve.py \
  scripts/step2/step2_config_v3.json step2/kb_v2 "VASP 的 PAW 截断能是多少"
```

```bash
.venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/pipeline.py \
  "LAMMPS 的 units 命令支持哪些单位制？" --retrieval pg --generate
```

PowerShell 下 `$PY` 前要加 `&`，详见 README §3。

## 5. 校验

```bash
.venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_manual.py --k 5
```

预期：47 题 Hit@1 95.7%、Hit@5 100%（模型、语料与配置一致时）。
