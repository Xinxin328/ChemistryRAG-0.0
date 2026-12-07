"""Assemble a sendable copy of the project under package/release/.

The live workspace keeps secrets, the platform-specific virtualenv, model weights and the
Docker volume; those must never be zipped. This script copies everything else into a clean
tree that can be handed to another machine, and writes package/local_only/README.md listing
what was deliberately left behind.

What is copied:
    README.md, plan.md, plan.md, PROCESS.md
    scripts/ (code)
    step1/ (parsed corpus, review records, OXR outputs)
    step2/ (chunks, vectors, BM25 index), step3/, step4/ (results, no logs), qa2/, kg/
    文献库/ (PDFs and software manuals), docs/
    models/README.md only (weights are downloaded by the receiver)
    *.example credential templates

What is excluded:
    .venv-step2/, models/ weights, package/, __pycache__, *.pyc
    step4/.env.local, step4/.env.db.local, step1/.env.oxr.local, step4/.pgpass.local
    step4/logs/, step2/logs/ (run logs; regenerated on use)
    Docker volume pg-kg-data (not in the workspace)

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/package/build_release.py
"""
import json
import os
import shutil
import stat
from pathlib import Path

ROOT = Path(".")
RELEASE = ROOT / "package/release"
LOCAL = ROOT / "package/local_only"

TOP_FILES = ["README.md", "plan.md", "plan.md", "PROCESS.md"]
TOP_DIRS = ["scripts", "step1", "step2", "step3", "step4", "qa2", "kg", "文献库", "docs"]
SKIP_DIR_NAMES = {"__pycache__", "logs", ".git"}
SKIP_FILE_NAMES = {".env.local", ".env.db.local", ".env.oxr.local", ".pgpass.local"}
KEEP_EXAMPLES = True


def ignore(dirpath, names):
    out = set()
    for name in names:
        p = Path(dirpath) / name
        if name in SKIP_DIR_NAMES and p.is_dir():
            out.add(name)
        elif name in SKIP_FILE_NAMES:
            out.add(name)
        elif name.endswith(".pyc"):
            out.add(name)
    return out


def main():
    def _force(func, path, _exc):
        os.chmod(path, stat.S_IWRITE)
        func(path)

    if RELEASE.exists():
        shutil.rmtree(RELEASE, onerror=_force)
    RELEASE.mkdir(parents=True)
    for name in TOP_FILES:
        shutil.copy2(ROOT / name, RELEASE / name)
    for name in TOP_DIRS:
        src = ROOT / name
        if src.exists():
            shutil.copytree(src, RELEASE / name, ignore=ignore)
    # model weights are not copied; keep the inventory so the receiver can fetch them
    (RELEASE / "models").mkdir()
    shutil.copy2(ROOT / "models/README.md", RELEASE / "models/README.md")
    # credential templates only
    for src in (ROOT / "step4").glob(".env*.example"):
        shutil.copy2(src, RELEASE / "step4" / src.name)
    for src in (ROOT / "step1").glob(".env*.example"):
        shutil.copy2(src, RELEASE / "step1" / src.name)

    LOCAL.mkdir(parents=True, exist_ok=True)
    local_md = """# 仅本地保存（不要打包发送）

以下内容留在原工作区，`package/release/` 中没有副本：

| 路径 | 原因 |
|---|---|
| `.venv-step2/` | 平台相关的 Python 环境，接收方按 README §2.1 重建 |
| `models/` 权重（Qwen3、bge-reranker） | 3.3 GB；单独传输或按 `models/README.md` 下载并校验 sha256 |
| `step4/.env.local` | 生成模型 API 密钥 |
| `step4/.env.db.local` | PostgreSQL 连接串（含密码） |
| `step1/.env.oxr.local` | OXR API 密钥 |
| `step4/.pgpass.local` | 数据库密码 |
| Docker 卷 `pg-kg-data` | 数据库数据；接收方按 README §2.2 重建，或用 pg_dump/pg_restore |
| `step4/logs/`、`step2/logs/` | 运行日志，使用时会重新生成 |
| `package/` | 打包产物本身 |

发送前检查：

```bash
grep -rn "sk-" --exclude-dir=.venv-step2 --exclude="*.env*" package/release
```

如果这些文件曾随压缩包外发，立即在服务端轮换密钥，而不是只删文件。
"""
    (LOCAL / "README.md").write_text(local_md, encoding="utf-8")

    start = """# 从这里开始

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
docker run -d --name pg-kg -e POSTGRES_PASSWORD=<密码> -e POSTGRES_DB=compchem \\
  -p 55432:5432 -v pg-kg-data:/var/lib/postgresql/data \\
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
.venv-step2/Scripts/python.exe -I -X utf8 scripts/step2/retrieve.py \\
  scripts/step2/step2_config_v3.json step2/kb_v2 "VASP 的 PAW 截断能是多少"
```

```bash
.venv-step2/Scripts/python.exe -I -X utf8 scripts/step4/pipeline.py \\
  "LAMMPS 的 units 命令支持哪些单位制？" --retrieval pg --generate
```

PowerShell 下 `$PY` 前要加 `&`，详见 README §3。

## 5. 校验

```bash
.venv-step2/Scripts/python.exe -I -X utf8 scripts/qa2/eval_manual.py --k 5
```

预期：47 题 Hit@1 95.7%、Hit@5 100%（模型、语料与配置一致时）。
"""
    (RELEASE / "START_HERE.md").write_text(start, encoding="utf-8")

    manifest = {"release": str(RELEASE), "top_files": TOP_FILES, "top_dirs": TOP_DIRS,
                "excluded_dirs": sorted(SKIP_DIR_NAMES), "excluded_files": sorted(SKIP_FILE_NAMES),
                "models": "weights excluded; see models/README.md"}
    (RELEASE / "PACKAGE_MANIFEST.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    total = sum(p.stat().st_size for p in RELEASE.rglob("*") if p.is_file())
    print("release: %s (%.0f MB, %d files)" % (RELEASE, total / 2**20,
                                               sum(1 for p in RELEASE.rglob("*") if p.is_file())))
    print("local-only list: %s" % (LOCAL / "README.md"))


if __name__ == "__main__":
    main()
