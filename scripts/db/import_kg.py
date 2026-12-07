"""Load cards, chunks, vectors, entities and edges into PostgreSQL (plan W4).

Reads only project artifacts:
  step1/corpus_v1/manifest.jsonl           -> originals
  kg/cards_table.jsonl, cards_formula.jsonl, step2/kb_v2/paragraphs.jsonl(body_text) -> cards
  step2/kb_v2/{chunks.jsonl,chunk_ids.json,vectors.npy} -> chunks + chunk_vectors
  kg/nodes_final.jsonl, edges_final.jsonl  -> entities + edges

Connection string comes from step4/.env.db.local (DATABASE_URL); it is never printed.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/db/import_kg.py .
"""
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np
import psycopg2
from psycopg2.extras import execute_values, Json

ROOT = Path(".")


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def env_db():
    for line in (ROOT / "step4/.env.db.local").read_text(encoding="utf-8").splitlines():
        if line.startswith("DATABASE_URL="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("DATABASE_URL missing in step4/.env.db.local")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    url = env_db()
    conn = psycopg2.connect(url)
    cur = conn.cursor()

    manifest = read_jsonl(ROOT / "step1/corpus_v1/manifest.jsonl")
    originals = []
    for m in manifest:
        p = ROOT / m["source_path"]
        originals.append((m["doc_id"], str(p), sha256_file(p) if p.is_file() else None,
                          m.get("source_url"), None, m.get("licence_status")))
    execute_values(cur, "INSERT INTO originals(doc_id,path,sha256,source_url,fetched_at,licence) VALUES %s",
                   originals, page_size=100)

    cards = []
    for name, ctype in (("cards_table.jsonl", "table_row"), ("cards_formula.jsonl", "formula")):
        p = ROOT / "kg" / name
        if not p.is_file():
            continue
        for c in read_jsonl(p):
            payload = {k: v for k, v in c.items()
                       if k not in ("card_id", "doc_id", "pdf_page", "bbox", "text")}
            cards.append((c["card_id"], c["doc_id"], ctype, c.get("text") or c.get("latex") or "",
                          Json(payload), c.get("pdf_page"), c.get("bbox"),
                          (c.get("review") or {}).get("status", "ai_assisted_draft_pending_project_review"),
                          (c.get("review") or {}).get("card_review", "not_reviewed")))
    for p in read_jsonl(ROOT / "step2/kb_v2/paragraphs.jsonl"):
        if p.get("unit_kind") != "body_text":
            continue
        cards.append((p["parent_id"], p["doc_id"], "method_paragraph", p.get("text", ""),
                      Json({"section_path": p.get("section_path"), "chunk_ids": p.get("chunk_ids")}),
                      (p.get("pdf_pages") or [None])[0], None,
                      "ai_assisted_draft_pending_project_review", "not_reviewed"))
    execute_values(cur,
                   """INSERT INTO cards(card_id,doc_id,card_type,text,payload,page,bbox,review_status,card_review)
                      VALUES %s ON CONFLICT (card_id) DO NOTHING""", cards, page_size=200)

    chunks = read_jsonl(ROOT / "step2/kb_v2/chunks.jsonl")
    rows = [(c["chunk_id"], c["doc_id"], c.get("parent_id"), c["text"], c["index_text"],
             c.get("section_path") or [], c.get("pdf_pages") or [],
             [l["segment_id"] for l in c.get("locations", [])], c.get("caveats") or [],
             bool(c.get("held_segments_in_parent"))) for c in chunks]
    execute_values(cur, """INSERT INTO chunks(chunk_id,doc_id,parent_id,text,index_text,
                         section_path,pdf_pages,segment_ids,caveats,held_nearby)
                         VALUES %s ON CONFLICT (chunk_id) DO NOTHING""", rows, page_size=200)

    ids = json.loads((ROOT / "step2/kb_v2/chunk_ids.json").read_text(encoding="utf-8"))
    vecs = np.load(ROOT / "step2/kb_v2/vectors.npy", allow_pickle=False)
    assert len(ids) == vecs.shape[0], (len(ids), vecs.shape)
    vrows = [(ids[i], vecs[i].astype(float).tolist()) for i in range(len(ids))]
    execute_values(cur, "INSERT INTO chunk_vectors(chunk_id,embedding) VALUES %s ON CONFLICT DO NOTHING",
                   vrows, page_size=200)

    nodes = read_jsonl(ROOT / "kg/nodes_final.jsonl")
    execute_values(cur, "INSERT INTO entities(node_id,kind,name) VALUES %s ON CONFLICT DO NOTHING",
                   [(n["node_id"], n["kind"], n["name"]) for n in nodes], page_size=200)

    edges = read_jsonl(ROOT / "kg/edges_final.jsonl")
    execute_values(cur, """INSERT INTO edges(source,target,relation,card_id,doc_id,page,bbox,quote,review)
                           VALUES %s""",
                   [(e["source"], e["target"], e["relation"], e.get("card_id"), e.get("doc_id"),
                     e.get("page"), e.get("bbox"), e.get("quote"), Json(e.get("review")))
                    for e in edges], page_size=200)

    counts = {"originals": len(originals), "cards": len(cards), "chunks": len(rows),
              "vectors": len(vrows), "entities": len(nodes), "edges": len(edges)}
    cur.execute("""INSERT INTO build_records(kind,inputs_sha256,counts)
                   VALUES ('kg_import', %s, %s)""",
                (Json({"chunks_jsonl": sha256_file(ROOT / "step2/kb_v2/chunks.jsonl"),
                       "edges_final": sha256_file(ROOT / "kg/edges_final.jsonl")}),
                 Json(counts)))
    conn.commit()
    cur.close()
    conn.close()
    print(json.dumps(counts, ensure_ascii=False))


if __name__ == "__main__":
    main()
