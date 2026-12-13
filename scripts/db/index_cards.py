"""Embed the kg cards and store them in card_vectors (plan W4/W5 support).

The retrieval blocks (chunks) predate the card layer and do not contain table/formula text,
so table-value and formula questions cannot be answered through the chunk index. This script
gives cards their own dense index in the same database.

Long cards are embedded from an index text (counts as one vector per card, no schema change):
keyword + section path + the head and tail of the body. The tail matters because answers at
the end of a paragraph were previously invisible to the vector (measured: rank 13 -> 2 on
qa2/longcard_pilot.json). `cards.text` is untouched; generation and citation still use the
verbatim original.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/db/index_cards.py .
"""
import json, sys
from pathlib import Path
import numpy as np, psycopg2
from psycopg2.extras import execute_values

ROOT = Path(".")
sys.path.insert(0, str(ROOT / "scripts/step2"))
from kb_common import Embedder

LONG_CHARS = 1800
HEAD_CHARS = 400
TAIL_CHARS = 1200
FORMULA_INDEX_VERSION = "section_context_latex_v1"


def db_url():
    for l in (ROOT / "step4/.env.db.local").read_text(encoding="utf-8").splitlines():
        if l.startswith("DATABASE_URL="):
            return l.split("=", 1)[1].strip()


def index_text(text, ctype, payload):
    """拼装送进嵌入模型的检索文本。数据库中的卡片正文由导入脚本保存。"""
    payload = payload or {}
    prefix = ""
    suffix = ""
    if ctype == "formula":
        context = "\n".join(value for value in (
            " > ".join(payload.get("section_path") or []),
            (payload.get("context") or "")[-400:],
        ) if value)
        if context:
            prefix = context + "\n"
        if payload.get("context_after"):
            suffix = "\n" + payload["context_after"][:400]
    elif ctype == "manual_section":
        prefix = "%s %s\n" % (payload.get("keyword", ""),
                              " > ".join(payload.get("section_path") or []))
    elif payload.get("section_path"):
        prefix = " > ".join(payload["section_path"]) + "\n"
    if len(text) <= LONG_CHARS:
        return prefix + text + suffix
    # 一张卡对应一个向量。长卡送入关键词、章节和首尾正文。
    return prefix + text[:HEAD_CHARS] + "\n...\n" + text[-TAIL_CHARS:] + suffix


def main():
    cfg = json.loads((ROOT / "scripts/step2/step2_config_v3.json").read_text(encoding="utf-8"))
    emb = Embedder(cfg["embedding"], str(ROOT))
    conn = psycopg2.connect(db_url()); cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS card_vectors(card_id text PRIMARY KEY REFERENCES cards(card_id) ON DELETE CASCADE, embedding vector(1024) NOT NULL)")
    cur.execute("CREATE INDEX IF NOT EXISTS card_vectors_hnsw ON card_vectors USING hnsw (embedding vector_cosine_ops) WITH (m=16, ef_construction=200)")
    cur.execute("""SELECT card_id, text, card_type, payload FROM cards
                   WHERE length(text) >= 20 ORDER BY card_id""")
    rows = cur.fetchall()
    texts = [index_text(text, ctype, payload) for _cid, text, ctype, payload in rows]
    vecs = emb.documents(texts, 2048)
    data = [(rows[i][0], vecs[i].astype(float).tolist()) for i in range(len(rows))]
    execute_values(cur, "INSERT INTO card_vectors(card_id,embedding) VALUES %s ON CONFLICT (card_id) DO UPDATE SET embedding=EXCLUDED.embedding", data, page_size=200)
    conn.commit()
    cur.execute("SELECT count(*) FROM card_vectors"); print("card_vectors", cur.fetchone()[0])
    conn.close()


if __name__ == "__main__":
    main()
