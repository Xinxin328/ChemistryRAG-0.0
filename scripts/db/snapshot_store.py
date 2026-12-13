"""Transactional publication and history for document snapshots."""
from __future__ import annotations

import json
from pathlib import Path
from uuid import uuid4

import numpy as np
from psycopg2 import sql
from psycopg2.extras import Json, execute_values

from snapshot_inputs import default_embedding, embedding_info, empty_document, legacy_retrieval

MIGRATION = Path(__file__).with_name("snapshot_schema.sql")
LOCK_KEY = 178451027
ORIGINAL_COLUMNS = ("doc_id", "path", "sha256", "source_url", "fetched_at", "licence")
CARD_COLUMNS = ("card_id", "doc_id", "card_type", "text", "payload", "page", "bbox",
                "review_status", "card_review")
CHUNK_COLUMNS = ("chunk_id", "doc_id", "parent_id", "text", "index_text", "section_path",
                 "pdf_pages", "segment_ids", "caveats", "held_nearby")
NODE_COLUMNS = ("node_id", "kind", "name")
EDGE_COLUMNS = ("source", "target", "relation", "card_id", "doc_id", "page", "bbox", "quote", "review")


def migrate(conn):
    with conn, conn.cursor() as cur:
        cur.execute("SELECT pg_advisory_xact_lock(%s)", (LOCK_KEY,))
        cur.execute(MIGRATION.read_text(encoding="utf-8"))


def check_package(package, retired=False):
    doc_id, kind, state = (package[key] for key in ("doc_id", "kind", "state"))
    if not doc_id or kind not in ("manual", "paper") or (kind == "manual") != doc_id.startswith("manual_"):
        raise ValueError(f"Invalid document identity {doc_id!r} / {kind!r}")
    if state["original"] is None:
        if not retired or state != empty_document():
            raise ValueError(f"Empty document {doc_id}. Use the explicit retirement operation.")
        return
    if state["original"]["doc_id"] != doc_id or not (state["cards"] or state["chunks"]):
        raise ValueError(f"Invalid or empty document data for {doc_id}")
    cards, chunks = state["cards"], state["chunks"]
    if any(row["doc_id"] != doc_id for row in cards + chunks + state["edges"]):
        raise ValueError(f"Rows owned by another document in {doc_id}")
    card_ids = {row["card_id"] for row in cards}
    chunk_ids = {row["chunk_id"] for row in chunks}
    if len(card_ids) != len(cards) or len(chunk_ids) != len(chunks):
        raise ValueError(f"Duplicate card or chunk IDs in {doc_id}")
    if any((row["card_type"] == "manual_section") != (kind == "manual") for row in cards):
        raise ValueError(f"Wrong card type for {doc_id}")
    if kind == "manual" and (chunks or state["retrieval"] is not None):
        raise ValueError(f"Unexpected paper retrieval records for {doc_id}")
    if kind == "paper":
        retrieval = state["retrieval"]
        if retrieval is None or retrieval["manifest"]["doc_id"] != doc_id:
            raise ValueError(f"Missing paper retrieval records for {doc_id}")
        cached = {row["chunk_id"]: row for row in retrieval["chunks"]}
        if cached.keys() != chunk_ids or any(
            cached[row["chunk_id"]]["text"] != row["text"] or
            cached[row["chunk_id"]]["index_text"] != row["index_text"] or
            cached[row["chunk_id"]]["doc_id"] != doc_id for row in chunks
        ):
            raise ValueError(f"Paper chunks and retrieval text disagree for {doc_id}")
    node_ids = {row["node_id"] for row in state["entities"]}
    if len(node_ids) != len(state["entities"]) or any(
        edge["source"] not in node_ids or edge["target"] not in node_ids
        or (edge["card_id"] is not None and edge["card_id"] not in card_ids)
        for edge in state["edges"]
    ):
        raise ValueError(f"Invalid relationship dependencies for {doc_id}")
    for field, eligible in (
        ("card_vectors", {row["card_id"] for row in cards if len(row["text"]) >= 20
                          or (row["card_type"] == "formula" and row["payload"].get("formula_index"))}),
        ("chunk_vectors", chunk_ids),
    ):
        vectors = state[field]
        if set(vectors) != eligible:
            raise ValueError(f"{doc_id} has mismatched {field} IDs")
        for key, values in vectors.items():
            vec = np.asarray(values, dtype=np.float32)
            if vec.shape != (1024,) or not np.isfinite(vec).all():
                raise ValueError(f"Invalid {field} row {key}")
            vectors[key] = vec.tolist()
    for field, key in (("cards", "card_id"), ("chunks", "chunk_id"), ("entities", "node_id")):
        state[field].sort(key=lambda row: row[key])


def snapshot_row(cur, snapshot_id):
    cur.execute("""SELECT snapshot_id, doc_id, kind, inputs, embedding, state
                   FROM kb_document_snapshots WHERE snapshot_id=%s""", (snapshot_id,))
    row = cur.fetchone()
    if row is None:
        raise ValueError(f"Unknown snapshot {snapshot_id}")
    return dict(zip(("snapshot_id", "doc_id", "kind", "inputs", "embedding", "state"), row))


def current_snapshot(cur, doc_id):
    cur.execute("SELECT snapshot_id FROM kb_document_heads WHERE doc_id=%s", (doc_id,))
    head = cur.fetchone()
    return snapshot_row(cur, head[0]) if head else None


def document_rows(cur, table, order, doc_id):
    cur.execute(sql.SQL("SELECT to_jsonb(t) FROM {} t WHERE doc_id=%s ORDER BY {}").format(
        sql.Identifier(table), sql.Identifier(order)), (doc_id,))
    return [row[0] for row in cur.fetchall()]


def capture(cur, doc_id, retrieval):
    originals = document_rows(cur, "originals", "doc_id", doc_id)
    state = empty_document()
    if not originals:
        return state
    state.update(original=originals[0], retrieval=retrieval,
                 cards=document_rows(cur, "cards", "card_id", doc_id),
                 chunks=document_rows(cur, "chunks", "chunk_id", doc_id))
    for table, pk in (("cards", "card_id"), ("chunks", "chunk_id")):
        vectors = "card_vectors" if table == "cards" else "chunk_vectors"
        cur.execute(sql.SQL("""SELECT v.{pk}, v.embedding::text FROM {vectors} v
            JOIN {table} t USING ({pk}) WHERE t.doc_id=%s ORDER BY v.{pk}""").format(
            pk=sql.Identifier(pk), vectors=sql.Identifier(vectors), table=sql.Identifier(table)), (doc_id,))
        state[vectors] = {key: np.asarray(json.loads(text), dtype=np.float32).tolist()
                          for key, text in cur.fetchall()}
    cur.execute("""
        SELECT to_jsonb(e) - 'edge_id' FROM edges e LEFT JOIN cards c USING (card_id)
        WHERE e.doc_id=%s OR (e.doc_id IS NULL AND c.doc_id=%s) ORDER BY edge_id
    """, (doc_id, doc_id))
    state["edges"] = [row[0] for row in cur.fetchall()]
    endpoints = sorted({edge[key] for edge in state["edges"] for key in ("source", "target")})
    cur.execute("SELECT to_jsonb(e) FROM entities e WHERE node_id=ANY(%s) ORDER BY node_id", (endpoints,))
    state["entities"] = [row[0] for row in cur.fetchall()]
    return state


def archive(cur, package, batch, action, restored_from=None):
    cur.execute("""
        INSERT INTO kb_document_snapshots(doc_id,kind,batch_id,action,inputs,embedding,state,restored_from)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s) RETURNING snapshot_id
    """, (package["doc_id"], package["kind"], batch, action, Json(package["inputs"]),
          Json(package["embedding"]) if package["embedding"] else None, Json(package["state"]), restored_from))
    snapshot_id = cur.fetchone()[0]
    cur.execute("""INSERT INTO kb_document_heads(doc_id,snapshot_id) VALUES (%s,%s)
                   ON CONFLICT(doc_id) DO UPDATE SET snapshot_id=EXCLUDED.snapshot_id""",
                (package["doc_id"], snapshot_id))
    return snapshot_id


def write_rows(cur, table, columns, rows, key=None, shared=False):
    if not rows:
        return
    identifiers = sql.SQL(",").join(map(sql.Identifier, columns))
    query = sql.SQL("INSERT INTO {table} ({cols}) SELECT {cols} FROM jsonb_populate_recordset(NULL::{table}, %s)").format(
        table=sql.Identifier(table), cols=identifiers)
    if shared:
        query += sql.SQL(" ON CONFLICT DO NOTHING")
    elif key:
        assignments = sql.SQL(",").join(sql.SQL("{col}=EXCLUDED.{col}").format(col=sql.Identifier(col))
                                        for col in columns if col != key)
        query += sql.SQL(" ON CONFLICT ({key}) DO UPDATE SET {assign}").format(
            key=sql.Identifier(key), assign=assignments)
    cur.execute(query, (Json(rows),))


def update_items(cur, doc_id, before, after, table, pk, columns, vectors):
    prior_rows = {row[pk]: row for row in before[table]}
    new_rows = {row[pk]: row for row in after[table]}
    cur.execute(sql.SQL("SELECT {pk} FROM {table} WHERE {pk}=ANY(%s) AND doc_id<>%s LIMIT 1").format(
        pk=sql.Identifier(pk), table=sql.Identifier(table)), (list(new_rows), doc_id))
    collision = cur.fetchone()
    if collision:
        raise ValueError(f"ID {collision[0]} already belongs to another document")
    obsolete = sorted(prior_rows.keys() - new_rows.keys())
    cur.execute(sql.SQL("DELETE FROM {} WHERE {}=ANY(%s)").format(
        sql.Identifier(table), sql.Identifier(pk)), (obsolete,))
    write_rows(cur, table, columns, [row for key, row in new_rows.items() if row != prior_rows.get(key)], pk)

    prior_vectors, new_vectors = before[vectors], after[vectors]
    expired = sorted((prior_vectors.keys() & new_rows.keys()) - new_vectors.keys())
    cur.execute(sql.SQL("DELETE FROM {} WHERE {}=ANY(%s)").format(
        sql.Identifier(vectors), sql.Identifier(pk)), (expired,))
    changed = [(key, json.dumps(vec, separators=(",", ":"))) for key, vec in new_vectors.items()
               if vec != prior_vectors.get(key)]
    if changed:
        statement = sql.SQL("""INSERT INTO {table}({pk},embedding) VALUES %s
            ON CONFLICT ({pk}) DO UPDATE SET embedding=EXCLUDED.embedding""").format(
            table=sql.Identifier(vectors), pk=sql.Identifier(pk))
        execute_values(cur, statement, changed, template="(%s,%s::vector)", page_size=64)


def apply_document(cur, doc_id, before, after):
    original = after["original"]
    if original and original != before["original"]:
        write_rows(cur, "originals", ORIGINAL_COLUMNS, [original], "doc_id")

    edges_changed = before["edges"] != after["edges"]
    if edges_changed and before["edges"]:
        cur.execute("""DELETE FROM edges e WHERE e.doc_id=%s OR
                       (e.doc_id IS NULL AND e.card_id IN (SELECT card_id FROM cards WHERE doc_id=%s))""",
                    (doc_id, doc_id))
    update_items(cur, doc_id, before, after, "cards", "card_id", CARD_COLUMNS, "card_vectors")
    update_items(cur, doc_id, before, after, "chunks", "chunk_id", CHUNK_COLUMNS, "chunk_vectors")
    if after["edges"] and (edges_changed or before["entities"] != after["entities"]):
        nodes = {row["node_id"]: row for row in after["entities"]}
        write_rows(cur, "entities", NODE_COLUMNS, list(nodes.values()), shared=True)
        cur.execute("SELECT to_jsonb(e) FROM entities e WHERE node_id=ANY(%s)", (list(nodes),))
        if any(nodes[row["node_id"]] != row for (row,) in cur.fetchall()):
            raise ValueError(f"Conflicting shared entity definition for {doc_id}")
        if edges_changed:
            write_rows(cur, "edges", EDGE_COLUMNS, after["edges"])
    if original is None and before["original"]:
        cur.execute("DELETE FROM originals WHERE doc_id=%s", (doc_id,))


def publish(conn, packages, retire=(), restores=(), *, insert_only=False, expected_heads=None):
    """Publish each requested change together, including history and active heads."""
    operations = [(item, "publish", None) for item in packages]
    model = embedding_info(default_embedding())
    for item, _, _ in operations:
        check_package(item)
        if item["embedding"] != model:
            raise ValueError(f"Embedding model differs from retrieval configuration for {item['doc_id']}")
    for doc_id in retire:
        item = dict(doc_id=doc_id, kind="manual" if doc_id.startswith("manual_") else "paper",
                    inputs={}, embedding=None, state=empty_document())
        operations.append((item, "retire", None))
    batch = str(uuid4())
    results = []
    with conn, conn.cursor() as cur:
        cur.execute("SELECT pg_advisory_xact_lock(%s)", (LOCK_KEY,))
        for rev in restores:
            item = snapshot_row(cur, rev)
            if item["embedding"] and item["embedding"] != model:
                raise ValueError(f"Snapshot {rev} uses a different embedding model")
            operations.append((item, "restore", rev))
        doc_ids = [item["doc_id"] for item, _, _ in operations]
        if not doc_ids or len(doc_ids) != len(set(doc_ids)):
            raise ValueError("Choose one operation per document in a nonempty publication")
        # Serialize legacy writers as well. SELECTs can continue during the short publish transaction.
        cur.execute("""LOCK TABLE originals, cards, chunks, card_vectors, chunk_vectors, entities, edges
                       IN SHARE ROW EXCLUSIVE MODE""")
        for item, action, restored_from in operations:
            doc_id, kind = item["doc_id"], item["kind"]
            head = current_snapshot(cur, doc_id)
            if expected_heads is not None and doc_id in expected_heads:
                if (head["snapshot_id"] if head else None) != expected_heads[doc_id]:
                    raise ValueError(f"Active snapshot for {doc_id} changed before publication.")
            prior_retrieval = head["state"]["retrieval"] if head else None
            before = capture(cur, doc_id, prior_retrieval)
            if insert_only and action == "publish" and before["original"]:
                if before["original"]["sha256"] != item["state"]["original"]["sha256"]:
                    raise ValueError(f"{doc_id} already names another PDF. Use snapshot publication to replace it.")
                results.append((doc_id, head["snapshot_id"] if head else None, "unchanged"))
                continue
            if kind == "paper" and before["original"] and prior_retrieval is None:
                before["retrieval"] = legacy_retrieval(doc_id, before["chunks"])
            if head and before != head["state"]:
                raise ValueError(f"Active data for {doc_id} changed outside snapshot maintenance")
            if action == "retire" and before["original"] is None:
                if head:
                    results.append((doc_id, head["snapshot_id"], "unchanged"))
                    continue
                raise ValueError(f"Cannot retire absent document {doc_id}")
            if not head:
                # Archive the empty baseline as well, so one restore can undo a mixed
                # release that creates a new document and retires an older edition.
                baseline = dict(doc_id=doc_id, kind=kind, state=before, inputs={"source": "database"}, embedding=None)
                archive(cur, baseline, batch, "baseline")
            after = item["state"]
            if head and action == "publish" and all(head[k] == item[k] for k in ("state", "inputs", "embedding")):
                results.append((doc_id, head["snapshot_id"], "unchanged"))
                continue
            apply_document(cur, doc_id, before, after)
            # Archive the committed representation, including PostgreSQL's vector precision.
            actual = capture(cur, doc_id, after["retrieval"])
            revision = archive(cur, {**item, "state": actual}, batch, action, restored_from)
            results.append((doc_id, revision, action))
    return batch, results
