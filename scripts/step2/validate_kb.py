"""Validate a Step 2 knowledge base against Step 1 and its own build records. Run with python -I.

Usage (from the corpus root, inside .venv-step2):
  .venv-step2/Scripts/python.exe -I -X utf8 scripts/step2/validate_kb.py scripts/step2/step2_config.json step2/kb_v1

Checks, in order:
  1. Step 1 inputs still match the sha256 recorded in chunk_build.json;
  2. chunk_id unique; every chunk's parent exists and lists it;
  3. every location resolves: chunk text pieces equal clean.txt[clean_char_start:clean_char_end];
     page and bbox equal the pilot_v3 segment;
  4. only approved_for_index segments appear in chunks; every approved segment is in a chunk or in a
     parent recorded as not indexed;
  5. index_text = index_prefix + blank line + text, and is within max_index_tokens;
  6. software versions on chunks appear verbatim in the chunk text when version_source says
     printed_in_this_chunk; no version is set otherwise;
  7. chunk_ids.json, bm25_index.json and vectors.npy agree with chunks.jsonl (row count, ids, norms,
     sha256 in index_build.json); vectors were made with the configured model revision;
  8. no development-question text in any index_text;
  9. no record claims a human expert (expert_confirmed / domain_expert).
Exit code 0 only when all checks pass. Writes validation.json into the knowledge base.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kb_common import read_jsonl, sha256_file  # noqa: E402
from tokenizers import Tokenizer  # noqa: E402


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    config_path, kb = Path(sys.argv[1]), Path(sys.argv[2])
    root = Path.cwd()
    cfg = json.loads(config_path.read_text(encoding="utf-8"))
    errors, notes = [], {}
    build = json.loads((kb / "chunk_build.json").read_text(encoding="utf-8"))
    index_build = json.loads((kb / "index_build.json").read_text(encoding="utf-8"))

    # 1
    for name, rec in build["inputs"].items():
        if sha256_file(root / rec["path"]) != rec["sha256"]:
            errors.append("step1 input changed since build: %s" % rec["path"])

    chunks = read_jsonl(kb / "chunks.jsonl")
    parents = {p["parent_id"]: p for p in read_jsonl(kb / "paragraphs.jsonl")}
    approved = {r["segment_id"]: r for r in read_jsonl(root / cfg["corpus"]["approved_segments"])}
    docs_dir = root / cfg["corpus"]["documents_dir"]
    clean, segs = {}, {}
    for d in {c["doc_id"] for c in chunks}:
        clean[d] = (docs_dir / d / "clean.txt").read_text(encoding="utf-8")
        for s in read_jsonl(docs_dir / d / "segments.jsonl"):
            segs[s["segment_id"]] = s

    # 2
    ids = [c["chunk_id"] for c in chunks]
    if len(set(ids)) != len(ids):
        errors.append("duplicate chunk_id")
    for c in chunks:
        p = parents.get(c["parent_id"])
        if p is None or c["chunk_id"] not in p["chunk_ids"]:
            errors.append("parent link broken: %s" % c["chunk_id"])

    # 3, 4
    covered = set()
    for c in chunks:
        rebuilt = []
        for loc in c["locations"]:
            sid = loc["segment_id"]
            covered.add(sid)
            if sid not in approved:
                errors.append("non-approved segment %s in %s" % (sid, c["chunk_id"]))
                continue
            s = segs[sid]
            if loc["pdf_page"] != s["pdf_page"] or loc["bbox"] != s["bbox"]:
                errors.append("page/bbox mismatch %s in %s" % (sid, c["chunk_id"]))
            if not (s["clean_char_start"] <= loc["clean_char_start"] < loc["clean_char_end"] <= s["clean_char_end"]):
                errors.append("clean offsets outside segment %s in %s" % (sid, c["chunk_id"]))
            rebuilt.append(clean[c["doc_id"]][loc["clean_char_start"]:loc["clean_char_end"]])
        pos = 0
        for piece in rebuilt:
            j = c["text"].find(piece, pos)
            if j < 0 or c["text"][pos:j].strip():
                errors.append("chunk text not verbatim from clean.txt: %s" % c["chunk_id"])
                break
            pos = j + len(piece)
        if c["text"][pos:].strip():
            errors.append("chunk text has trailing non-source text: %s" % c["chunk_id"])
    unindexed = {sid for p in parents.values() if p.get("not_indexed_reason") for sid in p["segment_ids"]}
    missing = set(approved) - covered - unindexed
    if missing:
        errors.append("approved segments missing from chunks: %d" % len(missing))
    notes["approved_segments"] = len(approved)
    notes["approved_in_chunks"] = len(covered & set(approved))
    notes["approved_in_unindexed_headings"] = sorted(unindexed)

    # 5
    tok = Tokenizer.from_file(str(root / cfg["chunking"]["tokenizer"]))
    for c in chunks:
        if c["index_text"] != c["index_prefix"] + "\n\n" + c["text"]:
            errors.append("index_text is not prefix + text: %s" % c["chunk_id"])
        n = len(tok.encode(c["index_text"], add_special_tokens=False).ids)
        if n > cfg["chunking"]["max_index_tokens"] or n != c["tokens"]["index_text"]:
            errors.append("token count / limit: %s (%d)" % (c["chunk_id"], n))

    # 6
    for c in chunks:
        for s in c["software"]:
            v = s["version"]
            if s["version_source"] == "printed_in_this_chunk":
                if not isinstance(v, str) or v not in c["text"]:
                    errors.append("version %r not printed in %s" % (v, c["chunk_id"]))
            elif v != "unknown_not_stated":
                errors.append("version set without evidence in %s" % c["chunk_id"])

    # 7
    order = json.loads((kb / "chunk_ids.json").read_text(encoding="utf-8"))
    if order != ids:
        errors.append("chunk_ids.json order differs from chunks.jsonl")
    if sha256_file(kb / "chunks.jsonl") != index_build["chunks_sha256"]:
        errors.append("chunks.jsonl changed after indexing")
    if sha256_file(kb / "bm25_index.json") != index_build["bm25"]["sha256"]:
        errors.append("bm25_index.json sha256 differs from index_build.json")
    if sha256_file(kb / "vectors.npy") != index_build["vectors"]["sha256"]:
        errors.append("vectors.npy sha256 differs from index_build.json")
    vec = np.load(kb / "vectors.npy", allow_pickle=False)
    if vec.shape != (len(chunks), cfg["embedding"]["dimension"]) or vec.dtype != np.float32:
        errors.append("vectors shape/dtype %s %s" % (vec.shape, vec.dtype))
    if not np.allclose(np.linalg.norm(vec, axis=1), 1, atol=1e-4):
        errors.append("vectors not L2-normalised")
    if index_build["vectors"]["revision"] != cfg["embedding"]["revision"] or \
            index_build["vectors"]["weights_sha256"] != cfg["embedding"]["weights_sha256"]:
        errors.append("vectors built with a different model than configured")
    bm25 = json.loads((kb / "bm25_index.json").read_text(encoding="utf-8"))
    if len(bm25["lengths"]) != len(chunks):
        errors.append("bm25 document count differs")

    # 8
    for rel in cfg["corpus"]["contamination_check_only"]:
        for q in read_jsonl(root / rel):
            for c in chunks:
                if q["question"].strip() and q["question"].strip() in c["index_text"]:
                    errors.append("question %s in %s" % (q["question_id"], c["chunk_id"]))

    # 9
    for path in (kb / "chunks.jsonl", kb / "paragraphs.jsonl"):
        text = path.read_text(encoding="utf-8")
        for token in ("expert_confirmed", "domain_expert"):
            if token in text:
                errors.append("%s claims %s" % (path.name, token))

    result = dict(kb=str(kb).replace("\\", "/"), chunks=len(chunks), parents=len(parents), passed=not errors,
                  errors=errors, notes=notes)
    (kb / "validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(dict(passed=not errors, errors=errors[:20], chunks=len(chunks),
                          approved_in_chunks=notes["approved_in_chunks"],
                          unindexed_heading_segments=len(notes["approved_in_unindexed_headings"])), ensure_ascii=False))
    sys.exit(0 if not errors else 1)


if __name__ == "__main__":
    main()
