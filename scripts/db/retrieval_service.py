"""Production retrieval: chunks + cards, routed, then reranked by a cross-encoder.

Recall: BM25 (chunks) + dense (chunks, pgvector) + dense (cards, pgvector), fused by RRF.
Route: manual cards are an external layer (plan W6.2) and only join when the question is a
        manual question. The decision uses exact signals, not scores:

          named tag + manual intent   -> manual cards for that software only (papers excluded)
          named tag, no intent        -> hybrid, only the named manual cards stay eligible
          manual intent, no tag       -> hybrid, manual cards of the named software stay eligible
          paper reference / neither   -> manual cards are dropped entirely

        "manual intent" is a short word list (default/unit/how to/...); "paper reference"
        (paper/authors/论文/文献) overrides a tag match, so "what ENCUT did the paper use"
        still goes to the papers.
Rank:   BGE-Reranker-v2-m3 scores every remaining candidate jointly.
Output: evidence records shaped like step4/pipeline.py:assemble(), with segment ids, pages,
        document metadata and the route decision, so citation binding and refusal keep working.

Usage (module): svc = RetrievalService(); svc.search("问题", k=5)
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(".")

# long cards: the cross-encoder truncates at 512 tokens, so a card is scored by its best
# window instead of its first 512 tokens (measured: tail question rank 31 -> 1)
WINDOW_CHARS, WINDOW_OVERLAP, MAX_WINDOWS, LONG_CARD = 1800, 200, 8, 1800


def windows(text):
    out, start = [], 0
    while start < len(text) and len(out) < MAX_WINDOWS:
        out.append(text[start:start + WINDOW_CHARS])
        if start + WINDOW_CHARS >= len(text):
            break
        start += WINDOW_CHARS - WINDOW_OVERLAP
    return out or [text]

# words that mean "this is about using the software", not "what a paper did"
INTENT = ("默认", "缺省", "单位", "手册", "怎么写", "如何写", "怎么设置", "如何设置",
          "怎么调", "不收敛", "报错", "关键字", "选项", "可选值", "取值", "输入文件", "依赖",
          "做什么", "干什么", "有什么用",
          "keyword", "default", "manual", "how to", "input file", "incar", "tag")
# words that mark a question as being about a paper's setup, even if it names a tag
PAPER_HINTS = ("论文", "文献", "作者", "该文", "这篇文章", "文中", "该研究", "文章",
               "paper", "authors", "they used", "the study")
SOFTWARE = (("cp2k", "cp2k"), ("vasp", "vasp"), ("lammps", "lammps"),
            ("gromacs", "gromacs"), ("plumed", "plumed"), ("namd", "namd"),
            ("quantum espresso", "quantum espresso"), ("gpaw", "gpaw"),
            ("openmolcas", "openmolcas"), ("molcas", "openmolcas"),
            ("psi4", "psi4"), ("phonopy", "phonopy"), ("aiida", "aiida"),
            ("gpumd", "gpumd"), ("amber", "amber"),
            ("multiwfn", "multiwfn"), ("fhi-aims", "fhi-aims"), ("fhi aims", "fhi-aims"))
# keywords too generic to route on: they occur in ordinary questions about papers
ROUTE_STOP = {"include", "define", "title", "calculation", "verbosity", "table",
              # generic section headings from OpenMolcas/GPAW docs
              "description", "dependencies", "files", "input", "output", "input files",
              "output files", "limitations", "input example", "input examples", "keywords",
              "core", "api", "help", "user’s guide", "user's guide"}
# a question that names a table belongs to the papers even if it also names a tag
TABLE_REF = re.compile(r"(?:Table|TABLE|表)\s*[0-9]+")
# Chinese concept -> the tags that implement it. Only used when the question has manual
# intent (or names a software together with one of these phrases), so a paper question
# about a cutoff is not pulled into the manual layer.
ALIASES = (
    ("截断能", ("cutoff", "encut", "ecutwfc")),
    ("截断半径", ("rvdw", "rcoulomb", "rlist", "neighbor")),
    ("时间步", ("dt", "timestep")),
    ("步长", ("dt", "timestep")),
    ("收敛阈值", ("eps_scf", "conv_thr", "ediff", "convergence stabilization")),
    ("收敛标准", ("eps_scf", "conv_thr", "ediff", "convergence stabilization")),
    ("收敛判据", ("eps_scf", "conv_thr", "ediff", "convergence stabilization")),
    ("控温", ("tcoupl", "fix_nh", "fix_langevin")),
    ("恒温", ("tcoupl", "fix_nh", "fix_langevin")),
    ("控压", ("pcoupl", "fix_nh")),
    ("恒压", ("pcoupl", "fix_nh")),
    ("混合参数", ("mixing_beta", "broyden_beta")),
    ("自洽混合", ("mixing_beta", "broyden_beta")),
    ("k点", ("kpoints", "kpoint", "scheme")),
    ("k 点", ("kpoints", "kpoint", "scheme")),
    ("结构优化", ("ibrion", "nsw", "minimize", "minimizer")),
    ("长程静电", ("kspace_style", "coulombtype")),
    ("增强采样", ("metad", "opes")),
    ("偏置", ("metad", "opes", "restraint")),
    ("ipea", ("keywords",)),
    ("gateway", ("input",)),
)
ALIAS_MAP = dict(ALIASES)


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


class RetrievalService:
    def __init__(self, config_path="scripts/step2/step2_config_norank.json",
                 kb_dir="step2/kb_v2", ce_dir="models/bge-reranker-v2-m3"):
        sys.path.insert(0, str(ROOT / "scripts/db"))
        import pg_retrieve
        from crossencoder import CrossEncoder
        # the reranker loads first: loading it into a GPU that already holds the embedding
        # model segfaults intermittently during shard load (see crossencoder.py)
        self.ce = CrossEncoder(ROOT / ce_dir)
        self.kb = pg_retrieve.PgKnowledgeBase(config_path, kb_dir, ROOT)
        self.manifest = {m["doc_id"]: m for m in read_jsonl(ROOT / "step1/corpus_v1/manifest.jsonl")}
        # manuals are not in corpus_v1; take their identity from the originals table
        self.kb.cur.execute("SELECT doc_id, path, source_url FROM originals WHERE doc_id LIKE 'manual\\_%'")
        self.manuals = {}
        for doc_id, path, source_url in self.kb.cur.fetchall():
            parts = Path(path).parts
            software, version = (parts[-2], parts[-1]) if len(parts) >= 2 else (path, "")
            self.manuals[doc_id] = {"title": "%s %s manual" % (software.upper(), version),
                                    "doi": source_url, "year": version, "journal": "software manual"}
        # keyword table for the route: manual card id -> (keyword, software, regex)
        self.kb.cur.execute("""SELECT card_id, text, payload FROM cards
                               WHERE card_type='manual_section'""")
        self.manual_cards, self._kw, self.manual_text, self.manual_sw = {}, [], {}, {}
        self._kw_by_name, self._names_by_cid = {}, {}
        for cid, text, payload in self.kb.cur.fetchall():
            payload = payload or {}
            self.manual_text[cid] = text or ""
            self.manual_sw[cid] = (payload.get("software") or "").lower()
            self.manual_cards[cid] = payload
            kw = (payload.get("keyword") or "").strip()
            if not kw:
                continue
            self._kw_by_name.setdefault(kw.lower(), []).append(cid)
            if len(kw) < 2 or kw.lower() in ROUTE_STOP:
                continue
            names = [kw] + list(payload.get("alt_keywords") or [])
            for name in names:
                if not name or len(name) < 2 or name.lower() in ROUTE_STOP:
                    continue
                self._names_by_cid.setdefault(cid, []).append(name.lower())
                self._kw.append((cid, name.lower(), self.manual_sw[cid],
                                 re.compile(r"(?<![A-Za-z0-9_])" + re.escape(name) +
                                            r"(?![A-Za-z0-9_])", re.I)))
        # lexical leg over the manual layer: exact tag text, including the tails of long cards
        from kb_common import BM25, bm25_tokens
        self._bm25_tokens = bm25_tokens
        self.manual_ids = list(self.manual_text)
        bcfg = self.kb.cfg.get("bm25") or {}
        self.manual_bm25 = BM25(bcfg.get("k1", 0.9), bcfg.get("b", 0.4),
                                doc_tokens=[bm25_tokens(self.manual_text[c]) for c in self.manual_ids])
        self.backend = "postgres+cards+route+lex+crossencoder"

    def _doc(self, doc_id):
        if doc_id in self.manuals:
            return self.manuals[doc_id]
        m = self.manifest.get(doc_id) or {}
        return {"title": m.get("title"), "doi": m.get("doi"), "year": m.get("year"),
                "journal": m.get("journal")}

    # ---- route --------------------------------------------------------------
    def route(self, query):
        ql = query.lower()
        matched = [cid for cid, _kw, _sw, pat in self._kw if pat.search(query)]
        intent_words = any(w in ql for w in INTENT)
        paper = any(w in ql for w in PAPER_HINTS)
        sw = next((canon for token, canon in SOFTWARE if token in ql), None)
        alias_hits = [phrase for phrase, _kws in ALIASES if phrase in ql]
        intent = intent_words
        # alias expansion only when the question names no tag itself: a named tag is more
        # specific than the concept, and expanding it would let a sibling card outrank it
        if intent and alias_hits and not matched:
            for phrase in alias_hits:
                for kw in ALIAS_MAP[phrase]:
                    matched.extend(self._kw_by_name.get(kw, []))
            matched = list(dict.fromkeys(matched))
        if matched:
            # a short tag can name a family: PBSA vs "pbsa in sander and NAB". Longer
            # siblings of the same software are candidates too; the cross-encoder ranks them.
            name_sw = {}
            for cid in matched:
                for n in self._names_by_cid.get(cid, []):
                    name_sw.setdefault(n, self.manual_sw.get(cid))
            extra = []
            for cid, name, csw, _pat in self._kw:
                if cid in matched or csw not in name_sw.values():
                    continue
                if any(name != n and name_sw.get(n) == csw and
                       re.search(r"(?<![A-Za-z0-9_])" + re.escape(n) + r"(?![A-Za-z0-9_])",
                                 name, re.I)
                       for n in name_sw):
                    extra.append(cid)
            matched = list(dict.fromkeys(matched + extra))
        if paper or TABLE_REF.search(query):
            mode = "paper"
        elif matched and intent:
            mode = "manual"
        elif matched:
            mode = "hybrid_matched"
        elif intent:
            mode = "hybrid_intent"
        else:
            mode = "paper"
        return {"mode": mode, "matched": matched, "software": sw,
                "intent": intent, "paper_hint": paper, "aliases": alias_hits}

    def _software_ok(self, cid, sw):
        if not sw:
            return True
        return (self.manual_cards.get(cid, {}).get("software") or "").lower() == sw

    def _allowed(self, cid, dec):
        """Manual cards pass only in the modes that asked for them."""
        if not cid or cid not in self.manual_cards:
            return True
        mode = dec["mode"]
        if mode == "paper":
            return False
        if mode in ("manual", "hybrid_matched"):
            return cid in dec["matched"] and self._software_ok(cid, dec["software"])
        if mode == "hybrid_intent":
            return self._software_ok(cid, dec["software"])
        return True

    def _manual_lexical(self, query, sw, n=20):
        """BM25 over the manual cards; exact tags match even in a long card's tail."""
        scores = self.manual_bm25.scores(self._bm25_tokens(query))
        out = []
        for i in np.argsort(-scores):
            if scores[i] <= 0:
                break
            cid = self.manual_ids[i]
            if sw and self.manual_sw.get(cid) != sw:
                continue
            out.append(cid)
            if len(out) >= n:
                break
        return out

    # ---- evidence records ---------------------------------------------------
    def _card_item(self, card_id):
        row = self.kb.card_text(card_id)
        text, page, doc_id, bbox, ctype = row if row else ("", None, None, None, None)
        payload = self.manual_cards.get(card_id)
        if payload is None:
            self.kb.cur.execute("SELECT payload FROM cards WHERE card_id=%s", (card_id,))
            payload = self.kb.cur.fetchone()[0] or {}
        sw = payload.get("software")
        return {
            "card_id": card_id, "chunk_id": None, "kind": ctype or "card",
            "segment_ids": payload.get("segment_ids_on_page") or [],
            "pdf_pages": [page] if page else [], "printed_pages": [],
            "doc": self._doc(doc_id),
            "section_path": payload.get("section_path") or [],
            "software": [sw + " " + str(payload.get("version", ""))] if sw else [],
            "caveats": payload.get("caveats") or [],
            "held_gaps": [], "held_content_nearby": False,
            "text": text, "table_ref": payload.get("table_ref"),
        }

    def _chunk_item(self, chunk):
        return {
            "card_id": None, "chunk_id": chunk["chunk_id"], "kind": "chunk",
            "segment_ids": [l["segment_id"] for l in chunk.get("locations", [])],
            "pdf_pages": chunk.get("pdf_pages") or [], "printed_pages": chunk.get("printed_pages") or [],
            "doc": self._doc(chunk["doc_id"]), "section_path": chunk.get("section_path") or [],
            "software": chunk.get("software") or [], "caveats": chunk.get("caveats") or [],
            "held_gaps": chunk.get("held_gaps") or [],
            "held_content_nearby": bool(chunk.get("held_segments_in_parent")),
            "text": chunk.get("text", ""), "table_ref": chunk.get("table_ref"),
        }

    # ---- rerank -------------------------------------------------------------
    def _score(self, query, texts):
        """CE score per card; long cards take their best window."""
        scores = [0.0] * len(texts)
        short_idx = [i for i, t in enumerate(texts) if len(t) <= LONG_CARD]
        if short_idx:
            sc = self.ce.score(query, [texts[i] for i in short_idx])
            for i, s in zip(short_idx, sc):
                scores[i] = s
        for i, t in enumerate(texts):
            if len(t) > LONG_CARD:
                scores[i] = max(self.ce.score(query, windows(t)))
        return scores

    # ---- search -------------------------------------------------------------
    def search(self, query, k=5, candidates=40, doc=None):
        dec = self.route(query)
        if dec["mode"] == "manual":
            ids = [c for c in dec["matched"] if self._software_ok(c, dec["software"])]
            if ids:
                items = [self._card_item(c) for c in ids]
                items = [i for i in items if i and i["text"]]
                scores = self._score(query, [i["text"] for i in items])
                out = [i for _, i in sorted(zip(scores, items), key=lambda x: -x[0])][:k]
                return {"query": query, "results": out, "timing": {}, "route": dec}
            # keyword matched only the other software's manual: fall back to hybrid
            dec = dict(dec, mode="hybrid_intent")
        res = self.kb.search(query, mode="hybrid", k=candidates, doc=doc, include_manual=True)
        cands = [c for c in res["results"] if self._allowed(c.get("card_id"), dec)]
        if dec["mode"] == "hybrid_intent":
            # lexical gate: an intent-only question keeps a manual card only when the card
            # text shares at least one term with the question (drops dense near-misses)
            lex = dict(zip(self.manual_ids, self.manual_bm25.scores(self._bm25_tokens(query))))
            cands = [c for c in cands
                     if not (c.get("card_id") in self.manual_text and lex.get(c.get("card_id"), 0.0) <= 0)]
        if not cands:
            return {"query": query, "results": [], "timing": res.get("timing", {}), "route": dec}
        scores = self._score(query, [c.get("text") or "" for c in cands])
        order = [c for _, c in sorted(zip(scores, cands), key=lambda x: -x[0])]
        out = []
        for c in order[:k]:
            if c.get("card_id"):
                out.append(self._card_item(c["card_id"]))
            else:
                out.append(self._chunk_item(self.kb.by_id[c["chunk_id"]]))
        return {"query": query, "results": out, "timing": res.get("timing", {}), "route": dec}
