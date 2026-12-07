"""Hybrid retrieval over a Step 2 knowledge base: BM25 + vector, fused with RRF. Run with python -I.

Usage (from the corpus root, inside .venv-step2):
  .venv-step2/Scripts/python.exe -I -X utf8 scripts/step2/retrieve.py scripts/step2/step2_config.json \
      step2/kb_v1 "Which DFT settings were used for the slab calculations?" \
      [--software VASP] [--version 5.4.4] [--doc doc_8e13fbc56035] [--mode hybrid|bm25|vector] \
      [--k 5] [--context] [--json] [--no-log]

  --queries FILE   one query per line (or JSONL with a "query" field) instead of a single query

Returns verbatim chunk text with title, DOI link, PDF page / printed page, section path, segment ids,
software / version labels and caveats. Scores are rank-fusion scores, not answer probabilities;
the retriever never claims that the corpus has no answer.
Every query is appended to the retrieval log named in the config (unless --no-log).
"""
import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kb_common import BM25, Embedder, bm25_tokens, read_jsonl, sha256_file  # noqa: E402

SCOPE_NOTE = ("Corpus: 5 pilot research papers (Step 1 approved segments only). No software manuals; "
              "held formulas/tables are not indexed; supplements and data files are recorded gaps.")


class KnowledgeBase:
    def __init__(self, cfg, kb_dir, root, need_vectors=True):
        self.cfg, self.dir = cfg, Path(kb_dir)
        build = json.loads((self.dir / "index_build.json").read_text(encoding="utf-8"))
        if sha256_file(self.dir / "chunks.jsonl") != build["chunks_sha256"]:
            raise SystemExit("chunks.jsonl changed since the indexes were built; rebuild indexes")
        if build["vectors"]["revision"] != cfg["embedding"]["revision"] or \
                build["vectors"]["query_task"] != cfg["embedding"]["query_task"]:
            raise SystemExit("embedding configuration differs from the one used to build vectors.npy")
        self.build = build
        self.chunks = read_jsonl(self.dir / "chunks.jsonl")
        self.ids = json.loads((self.dir / "chunk_ids.json").read_text(encoding="utf-8"))
        if self.ids != [c["chunk_id"] for c in self.chunks]:
            raise SystemExit("chunk_ids.json does not match chunks.jsonl order")
        self.by_id = {c["chunk_id"]: c for c in self.chunks}
        self.parents = {p["parent_id"]: p for p in read_jsonl(self.dir / "paragraphs.jsonl")}
        data = json.loads((self.dir / "bm25_index.json").read_text(encoding="utf-8"))
        self.bm25 = BM25(data["k1"], data["b"], data=data)
        self.index = self.embedder = None
        if need_vectors:
            import faiss
            vectors = np.load(self.dir / "vectors.npy", allow_pickle=False)
            self.index = faiss.IndexFlatIP(vectors.shape[1])
            self.index.add(vectors)
            self.embedder = Embedder(cfg["embedding"], root)

    # ---- filters -------------------------------------------------------------------------------
    def allowed(self, doc=None, software=None, version=None):
        """Boolean mask of chunks the user scoped the search to. Software / version filters only use
        rule labels; chunks whose version is unknown are kept but marked (never treated as matching)."""
        mask = np.ones(len(self.chunks), dtype=bool)
        for i, c in enumerate(self.chunks):
            if doc and c["doc_id"] not in doc:
                mask[i] = False
            if software:
                names = {s["name"].lower() for s in c["software"]}
                if software.lower() not in names:
                    mask[i] = False
        return mask

    # ---- retrieval -----------------------------------------------------------------------------
    def bm25_rank(self, query, mask, n):
        scores = self.bm25.scores(bm25_tokens(query))
        scores[~mask] = -np.inf
        order = [i for i in np.argsort(-scores, kind="stable") if scores[i] > 0][:n]
        return [(self.ids[i], float(scores[i])) for i in order]

    def vector_rank(self, query, mask, n):
        q = self.embedder.queries([query])
        sims, idx = self.index.search(q, len(self.chunks))
        out = []
        for s, i in zip(sims[0], idx[0]):
            if i >= 0 and mask[i]:
                out.append((self.ids[i], float(s)))
                if len(out) == n:
                    break
        return out

    def rrf(self, ranked_lists):
        k = self.cfg["retrieval"]["rrf_k"]
        weights = self.cfg["retrieval"].get("fusion_weights") or {}
        fused = {}
        for name, ranking in ranked_lists.items():
            w = float(weights.get(name, 1.0))
            if w <= 0:
                continue
            for r, (cid, _) in enumerate(ranking, start=1):
                fused.setdefault(cid, dict(score=0.0, ranks={}))
                fused[cid]["score"] += w / (k + r)
                fused[cid]["ranks"][name] = r
        return sorted(fused.items(), key=lambda kv: (-kv[1]["score"], kv[0]))

    def rerank_late_interaction(self, query, fused, pool):
        """ColBERT-style late interaction with the existing embedding model (no new weights).

        For each of the top-`pool` fused candidates: score = mean over query tokens of the
        maximum cosine to any chunk token. Candidates outside the pool keep their RRF order
        and are appended after the rescored ones, so a reranker can never remove evidence
        from the candidate pool — only reorder it.
        """
        head, tail = fused[:pool], fused[pool:]
        if not head:
            return fused
        q = self.embedder.token_embeddings([query])[0]
        texts = [self.by_id[cid]["text"] for cid, _ in head]
        embs = self.embedder.token_embeddings(texts)
        scored = []
        for (cid, info), e in zip(head, embs):
            sim = q @ e.T                        # (Lq, Lc)
            scored.append((cid, info, float(sim.max(axis=1).sum() / max(1, q.shape[0]))))
        scored.sort(key=lambda x: (-x[2], x[0]))
        out = []
        for cid, info, s in scored:
            info = dict(info)
            info["late_score"] = round(s, 4)
            out.append((cid, info))
        return out + tail

    def overlaps(self, a, b):
        """Fraction of the shorter chunk's segment characters shared with the other (same parent)."""
        if a["parent_id"] != b["parent_id"]:
            return 0.0
        spans_a = {(l["segment_id"], l["clean_char_start"], l["clean_char_end"]) for l in a["locations"]}
        spans_b = {(l["segment_id"], l["clean_char_start"], l["clean_char_end"]) for l in b["locations"]}
        def chars(spans):
            return {(sid, x) for sid, s, e in spans for x in range(s, e)}
        ca, cb = chars(spans_a), chars(spans_b)
        return len(ca & cb) / max(1, min(len(ca), len(cb)))

    def search(self, query, mode="hybrid", k=None, doc=None, software=None, version=None, context=False):
        rcfg = self.cfg["retrieval"]
        k = k or rcfg["final_k"]
        mask = self.allowed(doc, software, version)
        t0 = time.perf_counter()
        lists, timing = {}, {}
        if mode in ("hybrid", "bm25"):
            t = time.perf_counter()
            lists["bm25"] = self.bm25_rank(query, mask, rcfg["bm25_candidates"])
            timing["bm25_ms"] = round(1000 * (time.perf_counter() - t), 1)
        if mode in ("hybrid", "vector"):
            t = time.perf_counter()
            lists["vector"] = self.vector_rank(query, mask, rcfg["vector_candidates"])
            timing["vector_ms"] = round(1000 * (time.perf_counter() - t), 1)
        fused = self.rrf(lists)
        rerank_cfg = rcfg.get("rerank") or {}
        if rerank_cfg.get("method") == "late_interaction" and mode in ("hybrid", "vector"):
            fused = self.rerank_late_interaction(query, fused, int(rerank_cfg.get("pool", 20)))
        results, dropped = [], []
        for cid, info in fused:
            c = self.by_id[cid]
            dup = next((r["chunk_id"] for r in results
                        if self.overlaps(c, self.by_id[r["chunk_id"]]) >= rcfg["dedupe_overlap_ratio"]), None)
            if dup:
                dropped.append(dict(chunk_id=cid, overlaps=dup))
                continue
            results.append(self.evidence(c, info, version, context, rank=len(results) + 1))
            if len(results) == k:
                break
        timing["total_ms"] = round(1000 * (time.perf_counter() - t0), 1)
        return dict(query=query, mode=mode, filters=dict(doc=doc, software=software, version=version),
                    candidates={n: [dict(chunk_id=c, score=round(s, 4), rank=r) for r, (c, s) in enumerate(l, 1)]
                                for n, l in lists.items()},
                    deduplicated=dropped, results=results, timing=timing, scope_note=SCOPE_NOTE)

    def evidence(self, c, info, version, context, rank):
        sw = []
        for s in c["software"]:
            v = s["version"]
            entry = dict(name=s["name"], version=v, version_source=s["version_source"])
            if version:
                entry["version_match"] = ("matches_requested" if v == version else
                                          "version_unknown_not_evidence_for_requested" if v == "unknown_not_stated"
                                          else "different_version")
            sw.append(entry)
        out = dict(
            rank=rank, chunk_id=c["chunk_id"], rrf_score=round(info["score"], 5), ranks=info["ranks"],
            text=c["text"],
            source=dict(doc_id=c["doc_id"], title=c["doc"]["title"], doi=c["doc"]["doi"],
                        url=c["doc"]["source_url"], year=c["doc"]["year"], journal=c["doc"]["journal"],
                        pdf_pages=c["pdf_pages"], printed_pages=c["printed_pages"],
                        section_path=c["section_path"], component=c["component"], table_ref=c["table_ref"],
                        segment_ids=[l["segment_id"] for l in c["locations"]]),
            content_type=c["content_type"], software=sw, caveats=c["caveats"],
            held_content_nearby=bool(c["held_segments_in_parent"]),
            review=c["review"],
        )
        if context:
            p = self.parents[c["parent_id"]]
            out["parent_context"] = dict(parent_id=p["parent_id"], text=p["text"], pdf_pages=p["pdf_pages"])
        return out


def log(cfg, root, kb, record, build):
    path = root / cfg["retrieval"]["log_path"]
    path.parent.mkdir(parents=True, exist_ok=True)
    row = dict(timestamp=datetime.now(timezone.utc).isoformat(), kb=str(kb).replace("\\", "/"),
               chunks_sha256=build["chunks_sha256"], vectors_sha256=build["vectors"]["sha256"],
               config_version=cfg["version"], chunk_version=cfg["chunking"]["chunk_version"],
               embedding=dict(model_id=cfg["embedding"]["model_id"], revision=cfg["embedding"]["revision"]),
               retrieval=dict((k, v) for k, v in cfg["retrieval"].items() if k != "log_path"),
               query=record["query"], mode=record["mode"], filters=record["filters"],
               candidates=record["candidates"], deduplicated=record["deduplicated"],
               results=[dict(rank=r["rank"], chunk_id=r["chunk_id"], rrf_score=r["rrf_score"], ranks=r["ranks"])
                        for r in record["results"]],
               timing=record["timing"])
    with path.open("a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def show(record):
    f = record["filters"]
    print("=" * 100)
    print("Q: %s   [mode=%s%s]" % (record["query"], record["mode"],
                                  "".join(", %s=%s" % (k, v) for k, v in f.items() if v)))
    for r in record["results"]:
        s = r["source"]
        pages = ", ".join("p%d%s" % (p["pdf_page"], "" if str(p["printed_page"]) == str(p["pdf_page"])
                                     else " (printed %s)" % p["printed_page"]) for p in s["printed_pages"])
        print("-" * 100)
        print("#%d  %s   rrf=%.4f  ranks=%s" % (r["rank"], r["chunk_id"], r["rrf_score"], r["ranks"]))
        print("    %s (%s, %s)  https://doi.org/%s" % (s["title"], s["journal"], s["year"], s["doi"]))
        print("    PDF %s | section: %s%s" % (pages, " > ".join(s["section_path"]) or "-",
                                             " | " + s["table_ref"] if s["table_ref"] else ""))
        if r["software"]:
            print("    software: " + "; ".join("%s %s%s" % (x["name"], x["version"],
                                                          " [%s]" % x["version_match"] if "version_match" in x else "")
                                             for x in r["software"]))
        if r["caveats"] or r["held_content_nearby"]:
            print("    caveats: %s%s" % (", ".join(r["caveats"]) or "-",
                                       " | held formula/table nearby, not indexed" if r["held_content_nearby"] else ""))
        text = r["text"].strip()
        print("    " + (text[:700] + (" ..." if len(text) > 700 else "")).replace("\n", "\n    "))
    print("-" * 100)
    print("timing: %s" % record["timing"])
    print(record["scope_note"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config")
    ap.add_argument("kb")
    ap.add_argument("query", nargs="?")
    ap.add_argument("--queries")
    ap.add_argument("--mode", default="hybrid", choices=["hybrid", "bm25", "vector"])
    ap.add_argument("--k", type=int)
    ap.add_argument("--doc", action="append")
    ap.add_argument("--software")
    ap.add_argument("--version")
    ap.add_argument("--context", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-log", action="store_true")
    a = ap.parse_args()
    if not a.query and not a.queries:
        ap.error("give a query or --queries FILE")
    root = Path.cwd()
    cfg = json.loads(Path(a.config).read_text(encoding="utf-8"))
    kb = KnowledgeBase(cfg, a.kb, root, need_vectors=a.mode != "bm25")
    queries = [a.query] if a.query else []
    if a.queries:
        for line in Path(a.queries).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                queries.append(json.loads(line)["query"] if line.startswith("{") else line)
    for q in queries:
        rec = kb.search(q, a.mode, a.k, a.doc, a.software, a.version, a.context)
        if not a.no_log:
            log(cfg, root, a.kb, rec, kb.build)
        print(json.dumps(rec, ensure_ascii=False, indent=1)) if a.json else show(rec)


if __name__ == "__main__":
    main()
