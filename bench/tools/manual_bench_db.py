"""为含手册的论文评测准备一份独立 PostgreSQL 库。"""

from contextlib import closing
from uuid import uuid4

from bench.tools.runtime import PROJECT_ROOT


def seed_manual_database(manual_id: str) -> tuple[str, dict]:
    """从项目库复制手册活动快照，核对新库文档范围和向量数量。"""
    import psycopg2
    from psycopg2 import sql
    from psycopg2.extensions import make_dsn, parse_dsn
    from bench.tools.pdf_ingest import db_url
    from snapshot_store import capture, current_snapshot, migrate, publish

    source_dsn = db_url(PROJECT_ROOT)
    if parse_dsn(source_dsn).get("host") not in {"127.0.0.1", "localhost", "::1"}:
        raise ValueError("自动建立含手册的评测库需要本机 PostgreSQL。")
    with closing(psycopg2.connect(source_dsn, connect_timeout=5)) as source:
        source.set_session(isolation_level="REPEATABLE READ", readonly=True)
        with source, source.cursor() as cur:
            manual = current_snapshot(cur, manual_id)
            if manual is None or manual["kind"] != "manual":
                raise ValueError(f"项目库没有目标手册的活动快照：{manual_id}")
            if capture(cur, manual_id, None) != manual["state"]:
                raise ValueError(f"目标手册的活动数据与快照不一致：{manual_id}")
        source.autocommit = True
        source.set_session(readonly=False)
        name = "bench_cu_manual_" + uuid4().hex[:12]
        with source.cursor() as cur:
            cur.execute(sql.SQL("CREATE DATABASE {} TEMPLATE template0").format(sql.Identifier(name)))

    dsn = make_dsn(source_dsn, dbname=name)
    with closing(psycopg2.connect(dsn, connect_timeout=5)) as target:
        with target, target.cursor() as cur:
            cur.execute("SELECT current_database(), to_regclass('originals')")
            if cur.fetchone() != (name, None):
                raise ValueError("新评测库的身份或初始状态异常。")
            schema = (PROJECT_ROOT / "scripts/db/schema.sql").read_text(encoding="utf-8")
            cur.execute("\n".join(line for line in schema.splitlines()
                                  if not line.lstrip().upper().startswith("DROP TABLE")))
        migrate(target)
        _, changes = publish(target, [manual], insert_only=True)
        with target, target.cursor() as cur:
            cur.execute("SELECT doc_id FROM originals ORDER BY doc_id")
            docs = [row[0] for row in cur]
            copied = capture(cur, manual_id, None)
            if changes[0][2] != "publish" or docs != [manual_id] or copied != manual["state"]:
                raise ValueError("评测库的手册快照复制不完整。")
    return dsn, {"database": name, "documents_before_agent": docs, "manual_doc_id": manual_id,
                 "source_snapshot": manual["snapshot_id"], "manual_snapshot": changes[0][1],
                 "manual_cards": len(copied["cards"]), "manual_vectors": len(copied["card_vectors"])}
