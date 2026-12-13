"""Retrieval with the vector leg served by PostgreSQL + pgvector (plan W4.4).

BM25, chunk metadata and the late-interaction rerank stay as they are; only the vector
candidate list comes from the database instead of vectors.npy/FAISS. This keeps the
retrieval behaviour comparable while moving the vector store into Postgres.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/db/pg_retrieve.py \
        scripts/step2/step2_config_v3.json step2/kb_v2 "VASP 的 PAW 截断能是多少" [--json]
"""
import json
import sys
from pathlib import Path

import psycopg2

ROOT = Path(".")
sys.path.insert(0, str(ROOT / "scripts/step2"))
import retrieve  # noqa: E402


def db_url(root=ROOT):
    for line in (Path(root) / "step4/.env.db.local").read_text(encoding="utf-8").splitlines():
        if line.startswith("DATABASE_URL="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("DATABASE_URL missing in step4/.env.db.local")


class PgKnowledgeBase(retrieve.KnowledgeBase):
    """Same interface as the file-based KB; vector candidates come from pgvector."""

    def __init__(self, config_path, kb_dir, root=".", *, database_url=None):
        cfg = json.loads((Path(root) / config_path).read_text(encoding="utf-8"))
        super().__init__(cfg, Path(root) / kb_dir, root, need_vectors=False)
        # need_vectors=False skips FAISS and the embedder; the vector leg still needs it
        from kb_common import Embedder
        self.embedder = Embedder(cfg["embedding"], root)
        self.db = psycopg2.connect(database_url or db_url(root))
        self.db.set_session(isolation_level="REPEATABLE READ", readonly=True, autocommit=True)
        self.cur = self.db.cursor()
        self.backend = "postgres+pgvector"
        self._base_chunks, self._base_parents, self._base_bm25 = self.chunks, self.parents, self.bm25
        self.snapshot_revision = None
        self.snapshot_papers = {}
        with self.db:
            self.refresh_snapshots()

    def refresh_snapshots(self):
        """Overlay the active paper chunks and citation metadata on the legacy file KB."""
        self.cur.execute("SELECT to_regclass('kb_document_heads')")
        has_history = self.cur.fetchone()[0] is not None
        revision = 0
        if has_history:
            self.cur.execute("SELECT coalesce(max(snapshot_id),0) FROM kb_document_heads")
            revision = self.cur.fetchone()[0]
        if revision == self.snapshot_revision:
            return False
        self.snapshot_papers = {}
        if has_history:
            self.cur.execute("""SELECT h.doc_id, s.state->'retrieval' FROM kb_document_heads h
                                JOIN kb_document_snapshots s USING (snapshot_id)
                                WHERE s.kind='paper' ORDER BY h.doc_id""")
            self.snapshot_papers = dict(self.cur.fetchall())
        if not self.snapshot_papers:
            self.chunks, self.parents, self.bm25 = self._base_chunks, self._base_parents, self._base_bm25
        else:
            # Preserve the baseline order for untouched documents and replace touched ones at
            # their first old position. New papers are appended in document order.
            pending = {doc_id: (item or {}).get("chunks", []) for doc_id, item in self.snapshot_papers.items()}
            self.chunks = []
            for chunk in self._base_chunks:
                doc_id = chunk["doc_id"]
                if doc_id in self.snapshot_papers:
                    self.chunks.extend(pending.pop(doc_id, []))
                else:
                    self.chunks.append(chunk)
            for chunks in pending.values():
                self.chunks.extend(chunks)
            self.parents = {pid: row for pid, row in self._base_parents.items()
                            if row["doc_id"] not in self.snapshot_papers}
            for item in self.snapshot_papers.values():
                if item:
                    self.parents.update((row["parent_id"], row) for row in item["parents"])
            bcfg = self.cfg["bm25"]
            self.bm25 = retrieve.BM25(bcfg["k1"], bcfg["b"], doc_tokens=[
                retrieve.bm25_tokens(chunk["index_text"]) for chunk in self.chunks
            ])
        self.ids = [chunk["chunk_id"] for chunk in self.chunks]
        self.by_id = {chunk["chunk_id"]: chunk for chunk in self.chunks}
        self.snapshot_revision = revision
        return True


    # ---- card route (third candidate list) --------------------------------
    def card_rank(self, query, n, doc=None, include_manual=False, *, observe=None):
        q = self.embedder.queries([query])[0].astype(float).tolist()
        # manuals are an external layer: they only join when the caller asks for them
        # psycopg2 treats a bare % in the SQL string as a placeholder; escape it
        cond = "TRUE" if include_manual else "c.doc_id NOT LIKE 'manual\\_%%'"
        if doc:
            docs = [doc] if isinstance(doc, str) else list(doc)
            cond += " AND c.doc_id = ANY(%s)"
            params = (q, docs, q, n)
        else:
            params = (q, q, n)
        sql = ("SELECT v.card_id, v.embedding <=> %s::vector AS dist "
               "FROM card_vectors v JOIN cards c USING (card_id) "
               "WHERE " + cond + " "
               "ORDER BY v.embedding <=> %s::vector LIMIT %s")
        self.cur.execute(sql, params)
        rows = self.cur.fetchall()
        if observe:
            observe("card", q, rows[:3])
        return [("card:" + cid, float(1.0 - dist)) for cid, dist in rows]

    def card_text(self, card_id):
        self.cur.execute("SELECT text, page, doc_id, bbox, card_type FROM cards WHERE card_id=%s", (card_id,))
        row = self.cur.fetchone()
        return row

    def _text_of(self, cid):
        if cid.startswith("card:"):
            row = self.card_text(cid[5:])
            return row[0] if row else ""
        return self.by_id[cid]["text"]

    def rerank_late_interaction(self, query, fused, pool):
        """Same late-interaction rerank, but card candidates are looked up in the database."""
        head, tail = fused[:pool], fused[pool:]
        if not head:
            return fused
        q = self.embedder.token_embeddings([query])[0]
        texts = [self._text_of(cid) for cid, _ in head]
        embs = self.embedder.token_embeddings(texts, 2048)
        scored = []
        for (cid, info), e in zip(head, embs):
            sim = q @ e.T
            scored.append((cid, info, float(sim.max(axis=1).sum() / max(1, q.shape[0]))))
        scored.sort(key=lambda x: (-x[2], x[0]))
        out = []
        for cid, info, s in scored:
            info = dict(info); info["late_score"] = round(s, 4)
            out.append((cid, info))
        return out + tail

    def search(self, query, mode="hybrid", k=None, doc=None, software=None, version=None,
               context=False, include_manual=False, observe=None):
        """Hybrid search with three candidate lists: bm25, chunk-vector, card-vector."""
        rcfg = self.cfg["retrieval"]
        k = k or rcfg["final_k"]
        mask = self.allowed(doc, software, version)
        lists, timing = {}, {}
        if mode in ("hybrid", "bm25"):
            lists["bm25"] = self.bm25_rank(query, mask, rcfg["bm25_candidates"])
        if mode in ("hybrid", "vector"):
            lists["vector"] = self.vector_rank(query, mask, rcfg["vector_candidates"], **({"observe": observe} if observe else {}))
        if mode == "hybrid" and rcfg.get("card_route", True):
            lists["card"] = self.card_rank(query, int(rcfg.get("card_candidates", 20)),
                                           doc=doc, include_manual=include_manual,
                                           **({"observe": observe} if observe else {}))
            if lists["card"] and rcfg.get("table_hard_route", True):
                import re as _re2
                if _re2.search(r"(?:Table|TABLE|表)\s*[0-9]+[A-Za-z]?", query):
                    # a question that names a table is answered by a table row, not by prose
                    lists = {"card": lists["card"]}
        fused = self.rrf(lists)
        rerank_cfg = rcfg.get("rerank") or {}
        if rerank_cfg.get("method") == "late_interaction" and mode in ("hybrid", "vector"):
            fused = self.rerank_late_interaction(query, fused, int(rerank_cfg.get("pool", 20)))

        results, dropped, seen = [], [], []
        for cid, info in fused:
            if cid.startswith("card:"):
                cid_real = cid[5:]
                row = self.card_text(cid_real)
                if not row:
                    continue
                text, page, cdoc, bbox, ctype = row
                key = " ".join(text.split())[:200]
                # table rows share the caption prefix and differ only in the last cells, so
                # text-prefix dedupe would collapse different rows of the same table
                if ctype != "table_row" and any(key == s for s in seen):
                    dropped.append({"card_id": cid_real, "duplicate_of": "same_text"})
                    continue
                seen.append(key)
                results.append({"rank": len(results) + 1, "card_id": cid_real, "chunk_id": None,
                                "text": text, "pdf_pages": [page], "doc_id": cdoc,
                                "rrf_score": round(info["score"], 5), "ranks": info["ranks"],
                                "kind": "card", "card_type": ctype})
            else:
                c = self.by_id[cid]
                key = " ".join(c["text"].split())[:200]
                if any(key == s for s in seen):
                    dropped.append({"chunk_id": cid, "duplicate_of": "same_text"})
                    continue
                seen.append(key)
                results.append(dict(self.evidence(c, info, version, context, rank=len(results) + 1),
                                    kind="chunk"))
            if len(results) == k:
                break
        return dict(query=query, mode=mode, candidates={n: len(v) for n, v in lists.items()},
                    # the evaluation scorer rebuilds RRF from id lists; card ids are not chunks
                    candidate_lists={n: [cid for cid, _ in v if not cid.startswith("card:")]
                                     for n, v in lists.items()},
                    deduplicated=dropped, results=results, timing=timing)

    def vector_rank(self, query, mask, n, *, observe=None):
        q = self.embedder.queries([query])[0].astype(float).tolist()
        allowed = [cid for cid, ok in zip(self.ids, mask) if ok]
        if not allowed:
            return []
        self.cur.execute(
            """SELECT chunk_id, embedding <=> %s::vector AS dist
               FROM chunk_vectors
               WHERE chunk_id = ANY(%s)
               ORDER BY embedding <=> %s::vector
               LIMIT %s""", (q, allowed, q, n))
        rows = self.cur.fetchall()
        if observe:
            observe("vector", q, rows[:3])
        return [(cid, float(1.0 - dist)) for cid, dist in rows]


def main():
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    cfg_path, kb, query = sys.argv[1], sys.argv[2], sys.argv[3]
    as_json = "--json" in sys.argv
    kb_obj = PgKnowledgeBase(cfg_path, kb)
    res = kb_obj.search(query, mode="hybrid", k=5)
    if as_json:
        print(json.dumps({"query": query, "results": [
            {"rank": r["rank"], "chunk_id": r["chunk_id"], "pages": r["pdf_pages"],
             "title": (r.get("source") or {}).get("title"), "rrf": r["rrf_score"]}
            for r in res["results"]],
            "timing": res["timing"]}, ensure_ascii=False, indent=1))
        return
    print("Q: %s   [backend=%s]" % (query, kb_obj.backend))
    for r in res["results"]:
        print("#%d %s  rrf=%.4f ranks=%s" % (r["rank"], r["chunk_id"], r["rrf_score"], r["ranks"]))
        src = r.get("source") or {}
        print("   %s | p%s" % (str(src.get("title"))[:70], r.get("pdf_pages")))
        print("   " + " ".join(r["text"].split())[:160])
    print("timing", res["timing"])


if __name__ == "__main__":
    main()
