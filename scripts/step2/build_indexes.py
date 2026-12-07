"""Build the BM25 and vector indexes for a Step 2 chunk store. Run with python -I.

Usage (from the corpus root, inside .venv-step2):
  .venv-step2/Scripts/python.exe -I -X utf8 scripts/step2/build_indexes.py \
      scripts/step2/step2_config.json step2/kb_v1

Reads   <kb>/chunks.jsonl (from build_chunks.py)
Writes  <kb>/bm25_index.json      BM25 postings over index_text (JSON, no pickle)
        <kb>/vectors.npy          float32 [n_chunks, 1024], L2-normalised, row i = chunk_ids[i]
        <kb>/chunk_ids.json       row -> chunk_id mapping shared by both indexes
        <kb>/index_build.json     model, revision, hashes, timings, contamination check

Both indexes are built from the same index_text (title + section path + table label + verbatim
chunk text). The FAISS IndexFlatIP is rebuilt from vectors.npy at query time instead of loading a
serialised index. The build refuses to run if any development-question text appears in a chunk.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kb_common import BM25, BM25_TOKENIZER_VERSION, Embedder, bm25_tokens, read_jsonl, sha256_file  # noqa: E402

TOOL = "scripts/step2/build_indexes.py"


def contamination_check(root, cfg, chunks):
    """Evaluation questions must not be in the evidence index (plan.md §3.5)."""
    hits = []
    for rel in cfg["corpus"]["contamination_check_only"]:
        for q in read_jsonl(root / rel):
            text = q["question"].strip()
            for c in chunks:
                if text and text in c["index_text"]:
                    hits.append((q["question_id"], c["chunk_id"]))
    if hits:
        raise SystemExit("question text found in chunk index text: %s" % hits[:5])
    return dict(files=cfg["corpus"]["contamination_check_only"], question_text_in_index=0)


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    config_path, kb = Path(sys.argv[1]), Path(sys.argv[2])
    root = Path.cwd()
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    if cfg["bm25"]["tokenizer_version"] != BM25_TOKENIZER_VERSION:
        raise SystemExit("config BM25 tokenizer version differs from kb_common")
    for name in ("bm25_index.json", "vectors.npy", "chunk_ids.json", "index_build.json"):
        if (kb / name).exists():
            raise SystemExit("index file exists, build into a fresh chunk store: %s" % (kb / name))
    chunks = read_jsonl(kb / "chunks.jsonl")
    ids = [c["chunk_id"] for c in chunks]
    if len(set(ids)) != len(ids):
        raise SystemExit("duplicate chunk_id")
    contamination = contamination_check(root, cfg, chunks)

    t0 = time.time()
    bm25 = BM25(cfg["bm25"]["k1"], cfg["bm25"]["b"], [bm25_tokens(c["index_text"]) for c in chunks])
    (kb / "bm25_index.json").write_text(json.dumps(bm25.to_json(), ensure_ascii=False), encoding="utf-8")
    t_bm25 = time.time() - t0

    t0 = time.time()
    emb = Embedder(cfg["embedding"], root)
    vectors = emb.documents([c["index_text"] for c in chunks], cfg["chunking"]["max_index_tokens"])
    t_vec = time.time() - t0
    norms = np.linalg.norm(vectors, axis=1)
    if vectors.shape != (len(chunks), cfg["embedding"]["dimension"]) or not np.allclose(norms, 1, atol=1e-4):
        raise SystemExit("unexpected vector shape or norm: %s" % (vectors.shape,))
    np.save(kb / "vectors.npy", vectors, allow_pickle=False)
    (kb / "chunk_ids.json").write_text(json.dumps(ids) + "\n", encoding="utf-8")

    import faiss
    import torch
    import transformers
    summary = dict(
        tool=TOOL, config=str(config_path).replace("\\", "/"), config_sha256=sha256_file(config_path),
        script_sha256={p: sha256_file(root / p) for p in (TOOL, "scripts/step2/kb_common.py")},
        chunks_sha256=sha256_file(kb / "chunks.jsonl"), n_chunks=len(chunks),
        bm25=dict(k1=bm25.k1, b=bm25.b, tokenizer_version=BM25_TOKENIZER_VERSION, vocabulary=len(bm25.postings),
                  avg_doc_tokens=round(bm25.avgdl, 1), build_seconds=round(t_bm25, 2),
                  sha256=sha256_file(kb / "bm25_index.json")),
        vectors=dict(model_id=cfg["embedding"]["model_id"], revision=cfg["embedding"]["revision"],
                     weights_sha256=cfg["embedding"]["weights_sha256"], dimension=int(vectors.shape[1]),
                     dtype="float32", pooling=cfg["embedding"]["pooling"], normalize=cfg["embedding"]["normalize"],
                     document_prefix=cfg["embedding"]["document_prefix"],
                     query_template=cfg["embedding"]["query_template"], query_task=cfg["embedding"]["query_task"],
                     faiss_index="IndexFlatIP rebuilt from vectors.npy at load time",
                     device=emb.device, encode_seconds=round(t_vec, 2), sha256=sha256_file(kb / "vectors.npy")),
        environment=dict(python=sys.version.split()[0], torch=torch.__version__, transformers=transformers.__version__,
                         faiss=faiss.__version__, numpy=np.__version__,
                         gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None),
        contamination_check=contamination,
        external_api_calls=0,
    )
    (kb / "index_build.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(dict(n=len(chunks), vocab=len(bm25.postings), bm25_s=round(t_bm25, 2),
                          encode_s=round(t_vec, 2), device=emb.device)))


if __name__ == "__main__":
    main()
