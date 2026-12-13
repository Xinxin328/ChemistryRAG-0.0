"""Prepare snapshot payloads from the project's existing extraction artifacts."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/manuals"))
from import_kg import read_jsonl, sha256_file
from import_manual_cards import manual_records
from index_cards import FORMULA_INDEX_VERSION, Embedder, index_text


def empty_document():
    return dict(original=None, cards=[], card_vectors={}, chunks=[], chunk_vectors={},
                entities=[], edges=[], retrieval=None)


def embedding_info(settings):
    """Record the model settings that determine stored vectors."""
    return {key: settings[key] for key in
            ("model_id", "revision", "weights_sha256", "tokenizer_sha256",
             "dimension", "dtype", "pooling", "padding_side", "normalize", "document_prefix")}


def default_embedding():
    path = ROOT / "scripts/step2/step2_config_v3.json"
    return json.loads(path.read_text(encoding="utf-8"))["embedding"]


def manual_snapshot(directory, sections_path=None):
    sections_path = sections_path or directory / "sections.jsonl"
    original, cards = manual_records(directory, sections_path)
    if not cards:
        raise ValueError(f"Empty manual sections in {sections_path}")
    pdf = directory / "manual.pdf"
    inputs = {"sections.jsonl": sha256_file(sections_path),
              "meta.json": sha256_file(directory / "meta.json")}
    if pdf.is_file():
        original["sha256"] = sha256_file(pdf)
        inputs["manual.pdf"] = original["sha256"]
        if any(c["payload"]["sha256_page"] != original["sha256"] for c in cards):
            raise ValueError(f"Sections do not reference the PDF in {directory}")
    state = empty_document()
    state.update(original=original, cards=cards)
    return dict(doc_id=original["doc_id"], kind="manual", inputs=inputs,
                embedding=None, state=state)


def paper_retrieval(manifest, chunks, parents):
    doc_id = manifest["doc_id"]
    return dict(manifest=manifest, chunks=[c for c in chunks if c["doc_id"] == doc_id],
                parents=[p for p in parents if p["doc_id"] == doc_id])


def chunk_record(chunk):
    """Project a retrieval block onto the live PostgreSQL chunk columns."""
    return dict(
        chunk_id=chunk["chunk_id"], doc_id=chunk["doc_id"], parent_id=chunk.get("parent_id"),
        text=chunk["text"], index_text=chunk["index_text"], section_path=chunk.get("section_path") or [],
        pdf_pages=chunk.get("pdf_pages") or [], segment_ids=[loc["segment_id"] for loc in chunk["locations"]],
        caveats=chunk.get("caveats") or [], held_nearby=bool(chunk.get("held_segments_in_parent")),
    )


def legacy_retrieval(doc_id, stored_chunks):
    """Attach the original KB's citation metadata when archiving an existing paper."""
    manifest = ROOT / "step1/corpus_v1/manifest.jsonl"
    kb = ROOT / "step2/kb_v2"
    document = next((m for m in read_jsonl(manifest) if m["doc_id"] == doc_id), None)
    if document is None:
        raise ValueError(f"Cannot archive legacy paper without its original manifest: {doc_id}")
    retrieval = paper_retrieval(document, read_jsonl(kb / "chunks.jsonl"),
                                read_jsonl(kb / "paragraphs.jsonl"))
    def bodies(chunks):
        return {c["chunk_id"]: (c["text"], c["index_text"]) for c in chunks}
    if bodies(retrieval["chunks"]) != bodies(stored_chunks):
        raise ValueError(f"Legacy KB files do not match stored chunks for {doc_id}")
    return retrieval


def paper_snapshot(doc_id, kb, manifest_file, kg, settings):
    manifests = [m for m in read_jsonl(manifest_file) if m["doc_id"] == doc_id]
    if len(manifests) != 1:
        raise ValueError(f"Expected exactly one manifest entry for {doc_id}")
    manifest = manifests[0]
    hashes = {name: sha256_file(kb / name) for name in
              ("chunks.jsonl", "paragraphs.jsonl", "vectors.npy", "chunk_ids.json", "index_build.json")}
    build = json.loads((kb / "index_build.json").read_text(encoding="utf-8"))
    if (hashes["chunks.jsonl"] != build["chunks_sha256"] or
            hashes["vectors.npy"] != build["vectors"]["sha256"] or
            build["vectors"]["revision"] != settings["revision"] or
            build["vectors"]["query_task"] != settings["query_task"]):
        raise ValueError("Paper KB files and embedding configuration disagree")
    chunks = read_jsonl(kb / "chunks.jsonl")
    ids = json.loads((kb / "chunk_ids.json").read_text(encoding="utf-8"))
    vectors = np.load(kb / "vectors.npy", allow_pickle=False)
    if (ids != [c["chunk_id"] for c in chunks] or len(ids) != len(set(ids)) or
            vectors.shape != (len(ids), settings["dimension"])):
        raise ValueError("Chunk vectors and IDs do not align")
    retrieval = paper_retrieval(manifest, chunks, read_jsonl(kb / "paragraphs.jsonl"))
    pdf = Path(manifest["source_path"])
    source_hash = sha256_file(ROOT / pdf) if (ROOT / pdf).is_file() else None
    original = dict(doc_id=doc_id, path=str(pdf), sha256=source_hash,
                    source_url=manifest.get("source_url"), fetched_at=None, licence=manifest.get("licence_status"))
    state = empty_document()
    state.update(original=original, retrieval=retrieval,
                 chunks=[chunk_record(chunk) for chunk in retrieval["chunks"]])
    owned_ids = {c["chunk_id"] for c in state["chunks"]}
    state["chunk_vectors"] = {cid: v.tolist() for cid, v in zip(ids, vectors) if cid in owned_ids}

    for filename, kind in (("cards_table.jsonl", "table_row"), ("cards_formula.jsonl", "formula")):
        path = kg / filename
        if path.is_file():
            hashes[filename] = sha256_file(path)
            for card in read_jsonl(path):
                if card["doc_id"] != doc_id:
                    continue
                payload = {k: v for k, v in card.items() if k not in
                           {"card_id", "doc_id", "pdf_page", "bbox", "text"}}
                review = card.get("review") or {}
                state["cards"].append(dict(
                    card_id=card["card_id"], doc_id=doc_id, card_type=kind,
                    text=card.get("text") or card.get("latex") or "", payload=payload,
                    page=card.get("pdf_page"), bbox=card.get("bbox"),
                    review_status=review.get("status", "ai_assisted_draft_pending_project_review"),
                    card_review=review.get("card_review", "not_reviewed"),
                ))
    for parent in retrieval["parents"]:
        if parent.get("unit_kind") == "body_text":
            state["cards"].append(dict(
                card_id=parent["parent_id"], doc_id=doc_id, card_type="method_paragraph",
                text=parent.get("text", ""), payload=dict(section_path=parent.get("section_path"),
                                                          chunk_ids=parent.get("chunk_ids")),
                page=(parent.get("pdf_pages") or [None])[0], bbox=None,
                review_status="ai_assisted_draft_pending_project_review", card_review="not_reviewed",
            ))
    hashes["manifest.jsonl"] = sha256_file(manifest_file)
    for name in ("edges_final.jsonl", "nodes_final.jsonl"):
        hashes[name] = sha256_file(kg / name)
    for edge in read_jsonl(kg / "edges_final.jsonl"):
        if edge.get("doc_id") == doc_id:
            state["edges"].append({key: edge.get(key) for key in
                                   ("source", "target", "relation", "card_id", "doc_id", "page", "bbox", "quote", "review")})
    endpoints = {edge[k] for edge in state["edges"] for k in ("source", "target")}
    state["entities"] = [node for node in read_jsonl(kg / "nodes_final.jsonl") if node["node_id"] in endpoints]
    return dict(doc_id=doc_id, kind="paper", inputs=hashes, embedding=None, state=state)


def build_card_vectors(snapshots, settings, previous=()):
    """Reuse identical embedding inputs and encode the remaining cards in short batches."""
    model = embedding_info(settings)
    saved = {}
    for snapshot in previous:
        if snapshot["embedding"] != model:
            continue
        state = snapshot["state"]
        for card in state["cards"]:
            cid = card["card_id"]
            if card["card_type"] == "formula" and card["payload"].get("formula_index") != FORMULA_INDEX_VERSION:
                continue
            if cid in state["card_vectors"]:
                text = index_text(card["text"], card["card_type"], card["payload"])
                saved[text] = state["card_vectors"][cid]

    pending = {}
    reused = 0
    for snapshot in snapshots:
        snapshot["embedding"] = model
        state = snapshot["state"]
        for card in state["cards"]:
            if card["card_type"] == "formula" and card["text"].strip():
                card["payload"]["formula_index"] = FORMULA_INDEX_VERSION
            elif len(card["text"]) < 20:
                continue
            cid = card["card_id"]
            text = index_text(card["text"], card["card_type"], card["payload"])
            if text in saved:
                state["card_vectors"][cid] = saved[text]
                reused += 1
            else:
                pending.setdefault(text, []).append((state["card_vectors"], cid))
    print(f"Reused {reused} card vectors; {len(pending)} distinct texts to encode.", flush=True)
    if not pending:
        return
    embedder = Embedder(settings, str(ROOT))
    texts = list(pending)
    # Batch together texts of similar size to limit padding on CPU and GPU.
    texts.sort(key=len)
    print(f"Embedding on {embedder.device}", flush=True)
    for start in range(0, len(texts), 64):
        batch = texts[start:start + 64]
        vectors = embedder.documents(batch, 2048)
        if not np.isfinite(vectors).all() or not np.allclose(np.linalg.norm(vectors, axis=1), 1, atol=1e-5):
            raise ValueError("Embedding produced a non-finite or non-normalized vector")
        for text, vector in zip(batch, vectors.tolist()):
            for destination, cid in pending[text]:
                destination[cid] = vector
        print(f"Encoded {start + len(batch)}/{len(texts)}", flush=True)
