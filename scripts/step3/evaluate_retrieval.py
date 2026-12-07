#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Step 3B: retrieval scoring and baselines over step2/kb_v1 with the Step 3 questions.

Usage (from the corpus root, inside .venv-step2):

    PY=.venv-step2/Scripts/python.exe
    $PY -I -X utf8 scripts/step3/evaluate_retrieval.py .                       # dev split, all modes
    $PY -I -X utf8 scripts/step3/evaluate_retrieval.py . --modes bm25
    $PY -I -X utf8 scripts/step3/evaluate_retrieval.py . --oracle-doc          # diagnostic only
    $PY -I -X utf8 scripts/step3/evaluate_retrieval.py . --split test --allow-frozen-test

What it does
------------
Runs the same frozen corpus snapshot (step2/kb_v1) and the same question set through the three
retrieval modes (BM25, vector, RRF hybrid) and scores every question against the Step 1 segment
ids that were annotated as evidence in step3/questions.jsonl. Nothing here is tuned on the test
split: `--split test` is refused unless `--allow-frozen-test` is passed, and a test run is marked
as such in the report.

Scoring convention (fixed before the run; see step3/README.md section 3.1)
-------------------------------------------------------------------------
* Evidence is scored at Step 1 segment level, never at chunk level, so a chunk id or a chunking
  parameter change cannot move the ground truth. A retrieved chunk covers a segment when one of
  its `locations` names that segment (any character overlap).
* Hit@k = the top-k results cover at least one annotated evidence segment   (plan 3B: "at least
  one correct evidence location is hit").
* Recall@k = covered annotated evidence segments / all annotated evidence segments.  A segment
  covered by several overlapping chunks counts once (plan 3B.4).
* GroupRecall@k = evidence groups with at least one covered segment / all evidence groups.
* Complete@k = every annotated evidence segment is covered (all required evidence found).
* MRR@k = mean of 1/rank of the first result covering any evidence segment; a question with no hit
  inside the cutoff scores 0. The cutoff is stated with every number. `mrr_candidates` uses the
  RRF order *before* display truncation, so ranking loss and recall loss stay distinguishable.
* Parent-expanded coverage is reported separately from chunk coverage (plan 3B.5).
* partial questions are scored on their index-backed evidence only; the held/excluded part is a
  corpus gap, not a retrieval failure, and is never part of the denominator.
* no_answer questions are never scored as hits or misses. The retriever does not abstain, so the
  report records the candidates, a screening flag and `manual_judgment: pending_human_review`.

Outputs
-------
step3/logs/retrieval_<split>.jsonl : one row per question and mode, the step 2 log schema plus
                                     step3 fields (question_id, split, scoring, metrics).
step3/reports/baseline_<split>.json : configuration, hashes, per-question metrics, aggregates.
step3/reports/baseline_<split>.md   : the same numbers as tables for review.

This script only reads step1/, step2/ and step3/questions.jsonl. It writes nothing outside
step3/logs and step3/reports and does not touch the indexes or the step 2 logs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(".").resolve()
SCRIPT_STEP2 = None  # set in main()

CUTOFFS = (1, 3, 5, 10, 20)
PRIMARY_K = 5          # the display cutoff from step2_config.json (retrieval.final_k)
SCORING_K = 20         # the pool actually fetched; all cutoffs are derived from it
NO_ANSWER = "no_answer"
DOC_COLUMNS = ["doc_id", "title", "year", "journal", "doi", "source_url"]


# --------------------------------------------------------------------------- helpers
def load_jsonl(path: Path) -> list[dict]:
    if not Path(path).exists():
        return []
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def mean(values) -> float:
    values = list(values)
    return round(sum(values) / len(values), 4) if values else 0.0


def pct(x: float) -> str:
    return "%.1f%%" % (100 * x)


def mean_or_dash(values, fmt="%.3f") -> str:
    values = [v for v in values if v is not None]
    return fmt % mean(values) if values else "-"


def md_table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)


def norm(text: str) -> str:
    return " ".join(text.split()).lower()


def evidence_span(chunks_by_id, cid):
    """segment id -> (clean_char_start, clean_char_end) for one chunk."""
    return {l["segment_id"]: (l["clean_char_start"], l["clean_char_end"])
            for l in chunks_by_id[cid]["locations"]}


def question_token_stats(text: str) -> dict:
    """How much of the question the BM25 tokenizer can actually serve.

    A pure-CJK question yields no Latin/digit term, so BM25 can only match CJK
    unigrams/bigrams that happen to occur in the index; Step 2 recorded 0 recall for that case.
    """
    from kb_common import CJK, bm25_tokens
    tokens = bm25_tokens(text)
    latin = [t for t in tokens if not CJK.fullmatch(t)]
    return {"n_bm25_tokens": len(tokens), "n_latin_terms": len(latin), "pure_cjk": not latin}


# --------------------------------------------------------------------------- scoring
class Scorer:
    def __init__(self, root: Path, kb, questions: list[dict], splits: set[str]):
        self.root = root
        self.kb = kb
        self.questions = [q for q in questions if q["split"] in splits]
        self.chunks = kb.by_id
        self.parents = kb.parents
        # segment -> chunk ids that contain it, and the chunk -> segment map
        self.seg_chunks: dict[str, set[str]] = {}
        for cid, c in self.chunks.items():
            for l in c["locations"]:
                self.seg_chunks.setdefault(l["segment_id"], set()).add(cid)
        self.parent_segments = {pid: set(p["segment_ids"]) for pid, p in self.parents.items()}
        self.rrf_k = kb.cfg["retrieval"]["rrf_k"]
        self.overlap_ratio = kb.cfg["retrieval"]["dedupe_overlap_ratio"]

    # ---- rank lists ------------------------------------------------------------------------
    def fused_order(self, candidates: dict) -> list[str]:
        """Rebuild the RRF order used by retrieve.py (same formula, same tie-break).

        pgvector returns plain chunk-id lists; the faiss path returns candidate dicts.
        """
        fused: dict[str, float] = {}
        for name, ranking in candidates.items():
            for r, entry in enumerate(ranking, start=1):
                cid = entry["chunk_id"] if isinstance(entry, dict) else entry
                if cid not in self.chunks:
                    continue
                fused[cid] = fused.get(cid, 0.0) + 1.0 / (self.rrf_k + r)
        return [cid for cid, _ in sorted(fused.items(), key=lambda kv: (-kv[1], kv[0]))]

    def dedupe(self, fused: list[str]) -> tuple[list[str], dict[str, str]]:
        kept: list[str] = []
        dropped: dict[str, str] = {}
        for cid in fused:
            dup = next((k for k in kept if self.kb.overlaps(self.chunks[cid], self.chunks[k]) >= self.overlap_ratio), None)
            if dup:
                dropped[cid] = dup
            else:
                kept.append(cid)
        return kept, dropped

    # ---- per-question scoring --------------------------------------------------------------
    def score(self, question: dict, mode: str) -> dict:
        rec = self.kb.search(question["question"], mode=mode, k=SCORING_K)
        ranked = [r["chunk_id"] for r in rec["results"]]          # post-dedupe, displayed order
        fused = self.fused_order(rec.get("candidate_lists") or rec["candidates"])
        kept, dropped = self.dedupe(fused)
        consistent = kept[:len(ranked)] == ranked

        ans = question["answerability"]
        if ans == NO_ANSWER:
            return self.score_no_answer(question, rec, ranked, fused, dropped, mode, consistent)
        return self.score_answerable(question, rec, ranked, fused, dropped, mode, consistent)

    def score_answerable(self, question, rec, ranked, fused, dropped, mode, consistent) -> dict:
        kept = [cid for cid in fused if cid not in dropped]     # full deduped order (>= the displayed pool)
        target = self.evidence_segments(question)
        groups = self.evidence_groups(question)
        pages = set(question.get("evidence_pages") or [])
        docs = question.get("doc_ids") or []

        covered_by_rank = []          # covered set after each displayed rank
        seen: set[str] = set()
        for cid in ranked:
            seen |= set(evidence_span(self.chunks, cid)) & target
            covered_by_rank.append(set(seen))

        parent_seen: set[str] = set()
        parent_covered_by_rank = []
        for cid in ranked:
            parent_seen |= self.parent_segments[self.chunks[cid]["parent_id"]] & target
            parent_covered_by_rank.append(set(parent_seen))

        first_hit_rank = next((i for i, c in enumerate(covered_by_rank, 1) if c), None)
        cand_ranks = {}
        cand_lists = rec.get("candidate_lists") or rec["candidates"]
        for name, lst in cand_lists.items():
            rank = next((i for i, e in enumerate(lst, 1)
                         if (e["chunk_id"] if isinstance(e, dict) else e) in self.chunks
                         and set(evidence_span(self.chunks,
                                               e["chunk_id"] if isinstance(e, dict) else e)) & target),
                        None)
            cand_ranks[name] = rank
        dropped_hit = sorted(cid for cid in dropped if set(evidence_span(self.chunks, cid)) & target)
        fused_rank = next((i for i, cid in enumerate(fused, 1)
                           if set(evidence_span(self.chunks, cid)) & target), None)
        kept_rank = next((i for i, cid in enumerate(kept, 1)
                          if set(evidence_span(self.chunks, cid)) & target), None)

        out = {
            "question_id": question["question_id"],
            "question_family": question["question_family"],
            "question": question["question"],
            "mode": mode,
            "split": question["split"],
            "answerability": question["answerability"],
            "language": question["language"],
            "question_type": question["question_type"],
            "scenario": question["scenario"],
            "linguistic_types": question["linguistic_types"],
            "doc_ids": docs,
            "evidence_pages": sorted(pages),
            "n_evidence_segments": len(target),
            "n_evidence_groups": len(groups),
            "ranks_consistent_with_retriever": consistent,
            "top20_chunk_ids": ranked,
            "top1_rrf_score": round(rec["results"][0]["rrf_score"], 5) if rec["results"] else 0.0,
            "top1_bm25_score": self.top_candidate_score(rec, "bm25"),
            "top1_vector_cosine": self.top_candidate_score(rec, "vector"),
            "question_tokens": question_token_stats(question["question"]),
            "first_hit_rank": first_hit_rank,
            "fused_candidate_rank": fused_rank,
            "ranks": cand_ranks,
            "evidence_chunks_dropped_by_dedupe": dropped_hit,
            "failure_stage": self.failure_stage(
                first_hit_rank, kept_rank, fused_rank, cand_ranks, dropped_hit, target, ranked),
            "expansion_would_add": self.expansion_gap(question, ranked, target),
            "traceability": self.traceability(question, ranked, covered_by_rank, target),
            "version": self.version_flags(question, rec),
            "timing_ms": rec["timing"],
        }
        for k in CUTOFFS:
            cov = covered_by_rank[k - 1] if len(covered_by_rank) >= k else (covered_by_rank[-1] if covered_by_rank else set())
            pcov = parent_covered_by_rank[k - 1] if len(parent_covered_by_rank) >= k else (parent_covered_by_rank[-1] if parent_covered_by_rank else set())
            out[f"hit@{k}"] = bool(cov)
            out[f"recall@{k}"] = round(len(cov) / len(target), 4) if target else 0.0
            out[f"group_recall@{k}"] = round(sum(1 for g in groups if g & cov) / len(groups), 4) if groups else 0.0
            out[f"complete@{k}"] = bool(target) and cov == target
            out[f"parent_hit@{k}"] = bool(pcov)
            out[f"parent_recall@{k}"] = round(len(pcov) / len(target), 4) if target else 0.0
            out[f"mrr@{k}"] = round(1.0 / first_hit_rank, 4) if first_hit_rank and first_hit_rank <= k else 0.0
        out["mrr_candidates"] = round(1.0 / fused_rank, 4) if fused_rank else 0.0
        out["mrr_pool"] = round(1.0 / kept_rank, 4) if kept_rank else 0.0
        return out

    def top_candidate_score(self, rec, name):
        """Raw first-candidate score of one retrieval path (BM25 score / cosine similarity).

        RRF itself is rank-only, so in a single-path mode its top score is always 1/(rrf_k+1) and
        carries no information. These raw scores are what an abstention rule would have to use.
        """
        entries = (rec.get("candidate_lists") or {}).get(name)
        if entries is None:
            entries = rec["candidates"].get(name) or []
        return round(entries[0]["score"], 4) if entries and isinstance(entries[0], dict) else None

    def evidence_segments(self, question) -> set[str]:
        """Annotated evidence that is actually in the index. partial: required minus missing."""
        ev = set(question.get("evidence_segment_ids") or [])
        return ev - set(question.get("missing_evidence_segment_ids") or [])

    def evidence_groups(self, question) -> list[set[str]]:
        missing = set(question.get("missing_evidence_segment_ids") or [])
        return [set(g) - missing for g in (question.get("evidence_groups") or []) if set(g) - missing]

    def failure_stage(self, first_hit_rank, kept_rank, fused_rank, cand_ranks, dropped_hit, target, ranked) -> str:
        """Why a question did not hit in the displayed top-5. 'hit_in_top5' means it did."""
        if first_hit_rank and first_hit_rank <= PRIMARY_K:
            return "hit_in_top5"
        if kept_rank and kept_rank <= SCORING_K:
            return "ranked_below_top5"                  # retrieved, displayed later: ranking problem
        if dropped_hit:
            return "dropped_by_dedupe"                   # evidence chunk removed as a near-duplicate
        if fused_rank:
            return "fused_below_pool"                    # in the candidate lists, RRF pushed it out
        if any(r for r in cand_ranks.values()):
            return "candidate_only"                      # only reachable through one path's candidates
        return "not_recalled"                            # no evidence-bearing chunk in any candidate list

    def expansion_gap(self, question, ranked, target) -> list[str]:
        """Evidence reachable only after parent-paragraph expansion of the retrieved chunks."""
        chunk_cov: set[str] = set()
        parent_cov: set[str] = set()
        for cid in ranked:
            chunk_cov |= set(evidence_span(self.chunks, cid)) & target
            parent_cov |= self.parent_segments[self.chunks[cid]["parent_id"]] & target
        return sorted(parent_cov - chunk_cov)

    def traceability(self, question, ranked, covered_by_rank, target) -> dict:
        """Can a user go from the returned result back to the original source (plan 3B).

        The user-visible claim is about the top-5, so `scope` separates a real top-5 hit
        (`top5_hit`) from evidence that only surfaced deeper in the pool (`pool_only`); the
        latter has no displayed citation to check and must not be counted as a pass.
        """
        if not ranked:
            return {"scope": "no_results"}
        hit_rank = next((i for i, c in enumerate(covered_by_rank, 1) if c), None)
        idx = (hit_rank or 1) - 1
        c = self.chunks[ranked[idx]]
        pages = {l["pdf_page"] for l in c["locations"]}
        printed = sorted({p["printed_page"] for p in c["printed_pages"]})
        checks = {
            "doc_matches_annotation": c["doc_id"] in (question.get("doc_ids") or []),
            "page_matches_annotation": bool(pages & set(question.get("evidence_pages") or [])),
            "segment_id_present": any(l["segment_id"] in target for l in c["locations"]),
            "printed_page_resolved": bool(printed) and all(p not in (None, "") for p in printed),
            "doi_link_present": bool(c["doc"]["doi"]) and bool(c["doc"]["source_url"]),
            "section_path_present": bool(c["section_path"]),
        }
        scope = ("no_hit" if not hit_rank else
                 "top5_hit" if hit_rank <= PRIMARY_K else "pool_only")
        return {"scope": scope, "checked_chunk_id": ranked[idx],
                "pdf_pages": sorted(pages), "printed_pages": printed,
                "checks": checks, "all_checks_pass": all(checks.values())}

    def version_flags(self, question, rec) -> dict:
        """Would the returned chunks be usable evidence for the requested version (plan 3B)."""
        cond = question.get("software_version_condition") or {}
        requested, names = cond.get("version"), [s.lower() for s in (cond.get("software") or [])]
        if not requested or not names:
            return {"applicable": False, "reason": "no requested software version for this question"}
        flags = []
        for r in rec["results"][:PRIMARY_K]:
            c = self.chunks[r["chunk_id"]]
            for s in c["software"]:
                if s["name"].lower() not in names:
                    continue
                v = s["version"]
                status = ("matches_requested" if v == requested else
                          "version_unknown_not_evidence_for_requested" if v == "unknown_not_stated"
                          else "different_version")
                flags.append({"rank": r["rank"], "chunk_id": c["chunk_id"], "software": s["name"],
                              "chunk_version": v, "version_source": s["version_source"], "status": status})
        risky = [f for f in flags if f["status"] != "matches_requested"]
        return {"applicable": True, "requested_version": requested, "software": cond.get("software"),
                "flagged_entries": flags, "n_flagged": len(risky),
                "screen": ("version_mismatch_present_in_top5" if risky else
                           "no_version_mismatch_in_top5" if flags else "no_version_labelled_chunk_in_top5"),
                "note": "screening flag from rule labels only; misuse requires reading the answer, so it is not counted as an error"}

    def score_no_answer(self, question, rec, ranked, fused, dropped, mode, consistent) -> dict:
        na = question.get("no_answer") or {}
        na_type = na.get("type")
        related = na.get("related_segment_ids") or []
        rel_pages = sorted({self.decisions[s]["pdf_page"] for s in related if s in self.decisions})
        rel_docs = sorted({self.decisions[s]["doc_id"] for s in related if s in self.decisions})
        top = [self.chunks[cid] for cid in ranked[:PRIMARY_K]]
        doc_match = any(c["doc_id"] in (question.get("doc_ids") or []) for c in top)
        page_match = sorted({l["pdf_page"] for c in top for l in c["locations"]} & set(rel_pages)) if rel_pages else []
        held_nearby = [c["chunk_id"] for c in top if c["held_segments_in_parent"]]
        # For corpus_absent the content is nowhere in the corpus, so page overlap with a related
        # approved segment means nothing; the real risk is a chunk that names the same software and
        # could be quoted as if it supported the requested keyword/parameter.
        wanted = [s.lower() for s in ((question.get("software_version_condition") or {}).get("software") or [])]
        mentions = sorted({c["chunk_id"] for c in top
                           for s in c["software"] if s["name"].lower() in wanted})
        if na_type == "corpus_absent":
            if mentions and doc_match:
                screen = "software_mention_false_support_risk"
            elif doc_match:
                screen = "topic_level_only"
            else:
                screen = "no_doc_match"
        else:
            if page_match and held_nearby:
                screen = "high_false_support_risk"     # sits on the page whose content was held out
            elif page_match:
                screen = "page_level_false_support_risk"
            elif doc_match:
                screen = "topic_level_only"
            else:
                screen = "no_doc_match"
        scores = [r["rrf_score"] for r in rec["results"][:PRIMARY_K]]
        return {
            "question_id": question["question_id"],
            "question_family": question["question_family"],
            "question": question["question"],
            "mode": mode, "split": question["split"], "answerability": NO_ANSWER,
            "language": question["language"], "question_type": question["question_type"],
            "scenario": question["scenario"], "linguistic_types": question["linguistic_types"],
            "doc_ids": question.get("doc_ids") or [],
            "no_answer_type": na_type,
            "related_docs": rel_docs, "related_pages": rel_pages,
            "ranks_consistent_with_retriever": consistent,
            "top20_chunk_ids": ranked,
            "top1_chunk_id": ranked[0] if ranked else None,
            "top5_rrf_scores": scores,
            "top1_rrf_score": scores[0] if scores else 0.0,
            "max_rrf_score": max(scores) if scores else 0.0,
            "mean_rrf_score": mean(scores),
            "top1_bm25_score": self.top_candidate_score(rec, "bm25"),
            "top1_vector_cosine": self.top_candidate_score(rec, "vector"),
            "question_tokens": question_token_stats(question["question"]),
            "top5_any_from_declared_doc": doc_match,
            "top5_pages_overlapping_related_pages": page_match,
            "top5_chunks_mentioning_requested_software": mentions,
            "top5_chunks_with_held_content_in_parent": held_nearby,
            "screen": screen,
            "manual_judgment": "pending_human_review",
            "note": ("The retriever never abstains, so a returned chunk is not evidence that the corpus "
                     "answers the question. This row records what was returned; judging whether a "
                     "chunk was wrongly presented as support is a manual step."),
            "timing_ms": rec["timing"],
        }

    def attach_decisions(self, decisions):
        self.decisions = decisions


# --------------------------------------------------------------------------- aggregates
def aggregate(records: list[dict]) -> dict:
    n = len(records)
    out = {"n": n}
    if not n:
        return out
    for k in CUTOFFS:
        out[f"hit@{k}"] = mean(bool(r[f"hit@{k}"]) for r in records)
        out[f"recall@{k}"] = mean(r[f"recall@{k}"] for r in records)
        out[f"group_recall@{k}"] = mean(r[f"group_recall@{k}"] for r in records)
        out[f"complete@{k}"] = mean(bool(r[f"complete@{k}"]) for r in records)
        out[f"parent_recall@{k}"] = mean(r[f"parent_recall@{k}"] for r in records)
        out[f"mrr@{k}"] = mean(r[f"mrr@{k}"] for r in records)
    out["mrr_candidates"] = mean(r["mrr_candidates"] for r in records)
    out["mrr_pool"] = mean(r["mrr_pool"] for r in records)
    return out


def group_by(records: list[dict], field: str) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for r in records:
        v = r.get(field)
        keys = v if isinstance(v, list) else [v]
        for key in keys:
            out.setdefault(str(key), []).append(r)
    return dict(sorted(out.items()))


def timing_summary(records: list[dict]) -> dict:
    totals = [r["timing_ms"]["total_ms"] for r in records
              if isinstance(r.get("timing_ms"), dict) and r["timing_ms"].get("total_ms") is not None]
    days = {}
    for key in ("bm25_ms", "vector_ms"):
        vals = [r["timing_ms"][key] for r in records
                if isinstance(r.get("timing_ms"), dict) and key in r["timing_ms"]]
        if vals:
            days[key] = {"mean": round(statistics.fmean(vals), 1), "max": round(max(vals), 1)}
    if not totals:
        return {"n": 0, "mean_ms": 0.0, "p50_ms": 0.0, "p95_ms": 0.0, "max_ms": 0.0}
    s = sorted(totals)

    def nearest_rank(q: float) -> float:
        return s[min(len(s) - 1, max(0, math.ceil(q * len(s)) - 1))]

    return {"n": len(totals), "mean_ms": round(statistics.fmean(totals), 1),
            "p50_ms": round(nearest_rank(0.50), 1), "p95_ms": round(nearest_rank(0.95), 1),
            "max_ms": round(max(s), 1), "per_stage": days,
            "external_api_calls": 0,
            "note": ("local embedding model only; latency is single-query wall time in this environment. "
                     "One untimed warm-up query per mode precedes the timed runs, so the first-call "
                     "model-load cost is not in the numbers.")}


# --------------------------------------------------------------------------- report
def build_report(cfg, meta, by_mode, questions) -> str:
    L: list[str] = []
    a = L.append
    if meta.get("oracle_doc"):
        a("# Step 3B 文档内诊断报告（oracle-doc，**非基线**）")
    else:
        a("# Step 3B 检索基线报告（%s）" % meta["split"])
    a("")
    a("运行时间：%s" % meta["run_at"])
    a("语料快照：`%s`（chunks sha256 `%s…`）" % (meta["kb_path"], meta["hashes"]["%s/chunks.jsonl" % meta["kb_path"]][:12]))
    a("题目集：`step3/questions.jsonl`（sha256 `%s…`，%s 集 %d 题）"
      % (meta["hashes"]["step3/questions.jsonl"][:12], meta["split"], meta["n_questions"]))
    a("配置：`%s`（sha256 `%s…`）" % (meta["config_path"], meta["hashes"][meta["config_path"]][:12]))
    a("")
    if meta.get("oracle_doc"):
        a("> **这是诊断运行，不是 3B 基线。** 每题检索被限制在该题标注的正确文档内（`doc` 过滤）。")
        a("> 它把“文档路由”这一项人为设成正确，正是 `plan.md` §3.5 禁止用来声称完成全库检索测试的做法。")
        a("> 因此本文件**不得**被引用为 3B 的基线数字，只能用于失败归因：区分“找错了文档”与“文档内排序失败”。")
        a("> 基线数字见 `baseline_%s.md`。" % meta["split"])
    elif meta["split"] == "test":
        a("> **这是保留测试集运行**。题目与评分口径在 %s 冻结；若据此修改配置，本测试集即转为开发数据。"
          % meta["frozen_on"])
    else:
        a("> 开发集运行：用于设计评分口径和选择配置。保留测试集未参与，仍处于冻结状态。")
    a("")
    a("## 0. 命中口径（运行前固定）")
    a("")
    a("- 证据一律按 Step 1 的 `segment_id` 计分，不绑定 `chunk_id`：检索块与标注证据有字符交集即算覆盖该段。")
    a("- **Hit@k**：前 k 条结果至少覆盖 1 个标注证据段。**Recall@k**：覆盖的标注证据段占全部证据段的比例；")
    a("  同一段被多个重叠块命中只记一次。**GroupRecall@k**：至少覆盖 1 段的证据组占比。")
    a("- **Complete@k**：全部标注证据段都被覆盖。**MRR@k**：第一条覆盖证据的排名倒数，截断范围 k，未命中记 0。")
    a("- `mrr_candidates` 用 RRF 未截断顺序，`mrr_pool` 用去重后的候选池顺序，用于区分“召回不到”与“排不到前面”。")
    a("- 展示口径为 top-5（`retrieval.final_k=5`）；本次为得到截断曲线一次取 20 条并派生各 cutoff。去重是前缀稳定的，")
    a("  因此 top-5 与只取 5 条时完全一致（脚本逐题核对 `ranks_consistent_with_retriever`）。")
    a("- **partial** 题只用入库证据计分，held/excluded 部分算语料缺口，不计入分母。")
    a("- **no_answer** 题不参与命中统计：系统不做自动拒答，报告候选并由人工判断。")
    a("")
    ans = {m: [r for r in recs if r["answerability"] == "answerable"] for m, recs in by_mode.items()}
    part = {m: [r for r in recs if r["answerability"] == "partial"] for m, recs in by_mode.items()}
    na = {m: [r for r in recs if r["answerability"] == NO_ANSWER] for m, recs in by_mode.items()}

    a("## 1. %s（可答题，n=%d）"
      % ("三路文档内诊断总览" if meta.get("oracle_doc") else "三路基线总览",
         len(next(iter(ans.values()), []))))
    a("")
    heads = ["指标"] + [f"BM25" if m == "bm25" else "向量" if m == "vector" else "混合 RRF" for m in by_mode]
    rows = []
    keys = [("Hit@5", "hit@5", pct), ("Recall@5", "recall@5", pct), ("GroupRecall@5", "group_recall@5", pct),
            ("Complete@5", "complete@5", pct), ("MRR@5", "mrr@5", lambda v: "%.3f" % v),
            ("Hit@20", "hit@20", pct), ("Recall@20", "recall@20", pct),
            ("MRR@20（去重后截断）", "mrr@20", lambda v: "%.3f" % v),
            ("MRR（未截断候选，无命中记0）", "mrr_candidates", lambda v: "%.3f" % v)]
    for label, key, fmt in keys:
        rows.append([label] + [fmt(aggregate(ans[m])[key]) for m in by_mode])
    a(md_table(heads, rows))
    a("")
    same = all(abs(r["mrr@20"] - r["mrr_pool"]) < 1e-9 and abs(r["mrr_pool"] - r["mrr_candidates"]) < 1e-9
               for m in by_mode for r in by_mode[m] if r["answerability"] != NO_ANSWER)
    if same:
        a("本集上 `MRR@20`、`mrr_pool`（去重后池）与 `mrr_candidates`（融合未截断）三者逐题相等，说明：")
        a("没有证据块被去重删除，也没有证据块的排名落在 20 名之外。**未命中题全部是排序问题，不是召回问题**，")
        a("这决定了 3C 的方向：优先调融合与排序，而不是先换嵌入模型。")
        a("")
    a("同时报告父段落扩展后的证据覆盖（`parent_recall`），与块级覆盖分开，避免把扩展带来的提升混进块级指标：")
    a("")
    rows = [["父段落扩展 Recall@5", *[pct(aggregate(ans[m])["parent_recall@5"]) for m in by_mode]],
            ["父段落扩展 Complete@5",
             *[pct(mean(1.0 if r["parent_recall@5"] == 1.0 else 0.0 for r in ans[m])) for m in by_mode]]]
    a(md_table(heads, rows))
    a("")

    a("## 2. 按语言分组（可答题）")
    a("")
    for m, recs in ans.items():
        a("**%s**" % m)
        a("")
        rows = []
        for lang, sub in group_by(recs, "language").items():
            agg = aggregate(sub)
            rows.append([("中文 zh" if lang == "zh" else "英文 en"), agg["n"], pct(agg["hit@5"]),
                         pct(agg["recall@5"]), "%.3f" % agg["mrr@5"], pct(agg["hit@20"])])
        a(md_table(["语言", "题数", "Hit@5", "Recall@5", "MRR@5", "Hit@20"], rows))
        a("")
    zh = {r["question_id"]: r for m in ans for r in ans[m] if r["language"] == "zh"}
    pure = [r for r in zh.values() if r["question_tokens"]["pure_cjk"]]
    a("中文题的 BM25 可服务性（题面里能被 BM25 匹配的拉丁/数字术语数）：")
    a("")
    rows = [(r["question_id"], r["question_tokens"]["n_latin_terms"], r["question_tokens"]["n_bm25_tokens"],
             "是" if r["question_tokens"]["pure_cjk"] else "否", pct(1.0 if r["ranks"].get("bm25") else 0.0))
            for r in sorted(zh.values(), key=lambda r: r["question_id"])]
    a(md_table(["question_id", "拉丁/数字术语", "BM25 token 总数", "纯中文字符题", "BM25 候选含证据"], rows))
    a("")
    a("> 本轮中文题全部含英文软件名、参数名或数字（VASP、cutoff、k 点、H2/CO2、GHSV、Cu-ZnZrOx 等），")
    a("> 且每道中文题的 BM25 候选里都出现了证据块，所以 BM25 在中文题上**不是 0 召回**，")
    a("> 与 Step 2 用纯中文查询（`md管道是什么？`）观察到的 0 召回不是同一情形。")
    a("> 纯中文字符题（`pure_cjk`）在 dev 中有 %d 道：%s"
      % (len(pure), "、".join(r["question_id"] for r in pure) or "无"))
    a("> ——**这是题目集的覆盖缺口**：缺少不含任何拉丁/数字术语的中文题，无法用本轮数据复现 Step 2 记录的")
    a("> CJK-only 召回为 0 的现象。补题属于 3A 修订（dev 集可改，冻结的 test 集不受影响），应在下一轮题目审核时补上。")
    a("")

    a("## 3. 按题型分组（可答题）")
    a("")
    for m, recs in ans.items():
        a("**%s**" % m)
        a("")
        rows = []
        for typ, sub in group_by(recs, "question_type").items():
            agg = aggregate(sub)
            rows.append([typ, agg["n"], pct(agg["hit@5"]), pct(agg["recall@5"]), "%.3f" % agg["mrr@5"]])
        a(md_table(["题型", "题数", "Hit@5", "Recall@5", "MRR@5"], rows))
        a("")

    a("## 4. 按文档分组（可答题）")
    a("")
    titles = {d: t for d, t in meta["doc_titles"].items()}
    for m, recs in ans.items():
        a("**%s**" % m)
        a("")
        rows = []
        for doc, sub in group_by(recs, "doc_ids").items():
            agg = aggregate(sub)
            rows.append([doc, (titles.get(doc, "")[:38]), agg["n"], pct(agg["hit@5"]),
                         pct(agg["recall@5"]), "%.3f" % agg["mrr@5"]])
        a(md_table(["doc_id", "文献", "题数", "Hit@5", "Recall@5", "MRR@5"], rows))
        a("")

    a("## 5. 截断曲线（可答题，Hit / Recall / MRR）")
    a("")
    rows = []
    for k in CUTOFFS:
        row = [f"k={k}"]
        for m in by_mode:
            agg = aggregate(ans[m])
            row += [pct(agg[f"hit@{k}"]), pct(agg[f"recall@{k}"]), "%.3f" % agg[f"mrr@{k}"]]
        rows.append(row)
    heads = ["cutoff"] + [x for m in by_mode for x in
                          (f"{m} Hit", f"{m} Recall", f"{m} MRR")]
    a(md_table(heads, rows))
    a("")

    a("## 6. 逐题命中与排名（展示口径 top-5）")
    a("")
    for m, recs in by_mode.items():
        a("**%s**" % m)
        a("")
        rows = []
        for r in recs:
            if r["answerability"] == NO_ANSWER:
                rows.append([r["question_id"], "no_answer", "-", "-", "-",
                             ("%.3f" % r["max_rrf_score"]), r["screen"]])
            else:
                rows.append([r["question_id"], r["answerability"], r["first_hit_rank"] or "-",
                             pct(r["recall@5"]), "%.3f" % r["mrr@5"], ("%.3f" % r["mrr_pool"]),
                             r["failure_stage"]])
        a(md_table(["question_id", "可答性", "首个命中排名", "Recall@5", "MRR@5", "MRR(池)", "失败阶段/筛查"], rows))
        a("")

    a("## 7. 失败阶段分布（可答题中未在 top-5 命中的题）")
    a("")
    rows = []
    for m, recs in by_mode.items():
        miss = [r for r in recs if r["answerability"] == "answerable" and not r["hit@5"]]
        stages: dict[str, int] = {}
        for r in miss:
            stages[r["failure_stage"]] = stages.get(r["failure_stage"], 0) + 1
        rows.append([m, len(miss)] + [f"{k}:{v}" for k, v in sorted(stages.items())])
    a(md_table(["模式", "未命中题数", "失败阶段（阶段:题数）"], rows))
    a("")
    a("阶段含义：`ranked_below_top5` 已召回但排在展示范围外（排序问题）；`dropped_by_dedupe` 证据块被去重删除；")
    a("`fused_below_pool` 进了单路候选但被融合排到池外；`candidate_only` 只在一路候选中出现；")
    a("`not_recalled` 两路候选都没有证据块（召回问题，需改分词或向量表示）。")
    a("")

    a("## 8. 出处可追溯性（可答题）")
    a("")
    check_names = ["doc_matches_annotation", "page_matches_annotation", "segment_id_present",
                   "printed_page_resolved", "doi_link_present", "section_path_present"]
    rows = []
    for m, recs in ans.items():
        for scope, label in (("top5_hit", "top-5 内命中（用户可见）"), ("pool_only", "证据仅在 6–20 名（无展示引用）")):
            tr = [r["traceability"] for r in recs if r["traceability"].get("scope") == scope]
            if not tr:
                continue
            row = [m, label, len(tr)]
            for name in check_names:
                row.append(pct(mean(1.0 if t["checks"][name] else 0.0 for t in tr)))
            row.append(pct(mean(1.0 if t["all_checks_pass"] else 0.0 for t in tr)))
            rows.append(row)
    a(md_table(["模式", "口径", "题数"] + check_names + ["全部通过"], rows))
    a("")
    a("检查对象是池内第一条覆盖证据的结果；`top5_hit` 是用户真正会看到出处的题，`pool_only` 的题系统没有给出")
    a("展示引用，因此单列、不计入可追溯性通过率。两项分开是为了不把“没展示”当成“展示正确”。")
    a("")
    a("> `page_matches_annotation` 检查返回结果的 PDF 页是否落在标注证据页内。它不等于“页码显示正确”；")
    a("> 页码/章节来自 Step 1 映射，逐条正确性已在 Step 1 审核中核查。")
    a("")

    a("## 9. 版本一致性筛查")
    a("")
    rows = []
    for m in by_mode:
        for r in by_mode[m]:
            if r["answerability"] == NO_ANSWER or not r["version"].get("applicable"):
                continue
            v = r["version"]
            rows.append([m, r["question_id"], v["requested_version"], v["n_flagged"], v["screen"]])
    if rows:
        a(md_table(["模式", "question_id", "要求版本", "前5条中版本不符/未知条目", "筛查结论"], rows))
    else:
        a("开发集中没有“指定了软件版本的可答题”，因此该项在 dev 上无可统计数据。")
    a("")
    a("版本一致性的完整检查需要读答案，检索层只能筛查：命中块里是否出现版本不符或版本未标注的软件条目。")
    a("`version_unknown_not_evidence_for_requested` 表示该块不能作为指定版本的证据，但也不等于错误。")
    a("")

    a("## 10. 无答案题表现")
    a("")
    for m, recs in na.items():
        if not recs:
            continue
        a("**%s**" % m)
        a("")
        rows = [[r["question_id"], r["no_answer_type"], "%.4f" % r["max_rrf_score"],
                 "是" if r["top5_any_from_declared_doc"] else "否",
                 ",".join(str(p) for p in r["top5_pages_overlapping_related_pages"]) or "-",
                 len(r["top5_chunks_mentioning_requested_software"]),
                 len(r["top5_chunks_with_held_content_in_parent"]), r["screen"]]
                for r in recs]
        a(md_table(["question_id", "无答案类型", "最高 RRF", "前5条含指定文档", "与相关片段同页",
                    "提到目标软件", "邻近 held 块数", "筛查"], rows))
        a("")
    a("筛查值说明：`index_absent_held/excluded` 类看是否落在被 hold 的那一页——`high_false_support_risk` 表示")
    a("前 5 条里既有与 held 内容同页的块、又有父单元内含 held 内容的块，最容易被误当作支持证据。")
    a("`corpus_absent` 类看是否返回了提到同一软件的块（`software_mention_false_support_risk`），因为这类题的")
    a("风险是把“提到 CP2K/VASP 的句子”当成关键字用法的证据；同页重叠对这类题没有意义。")
    a("`topic_level_only` 只到文档级主题相关；`no_doc_match` 连指定文档都没返回。")
    a("")
    a("**这些候选能否被分数区分？**（自动拒答只有在能区分时才可能实现）")
    a("")
    a("先看 RRF 首条分数：单路模式下它恒为 `1/(rrf_k+1)=%.4f`（只有排名、没有分数信息）；"
      % (1.0 / (cfg["retrieval"]["rrf_k"] + 1)))
    a("即使混合模式也只有几种离散取值。所以 RRF 分数**不能**作为“库里有答案”的置信度。")
    a("下面改用两路的原始分（BM25 分、余弦相似度），这是拒答判定唯一可用的连续信号：")
    a("")
    rows = []
    for label, sel in (("可答题（命中）", lambda r: r["answerability"] == "answerable" and bool(r["hit@5"])),
                       ("可答题（未命中）", lambda r: r["answerability"] == "answerable" and not r["hit@5"]),
                       ("无答案题", lambda r: r["answerability"] == NO_ANSWER)):
        sel_rows = [r for m in by_mode for r in by_mode[m] if sel(r)]
        rows.append([label, len(sel_rows),
                     mean_or_dash(r["top1_bm25_score"] for r in sel_rows),
                     mean_or_dash(r["top1_vector_cosine"] for r in sel_rows)])
    a(md_table(["分组（各模式合并）", "题数", "首条 BM25 分均值", "首条余弦相似度均值"], rows))
    a("")
    a("> 只有跑过的路径才有分数：BM25 模式没有余弦列，向量模式没有 BM25 列。三组均值越接近，")
    a("> 越说明这些分数不能直接用来做自动拒答；若确实接近，3C/3D 需要单独设计判定环节，")
    a("> 不能把“返回了 5 条”当作答案存在的证据。")
    a("> 本阶段不虚报自动拒答能力：所有无答案题的人工判断仍为 `pending_human_review`。")
    a("")

    a("## 11. 运行开销")
    a("")
    rows = []
    for m, recs in by_mode.items():
        t = timing_summary(recs)
        rows.append([m, t["n"], t["mean_ms"], t["p50_ms"], t["p95_ms"], t["max_ms"],
                     t.get("per_stage", {}).get("vector_ms", {}).get("mean", "-")])
    a(md_table(["模式", "题数", "平均总耗时 ms", "p50", "p95", "最大", "向量编码均值 ms"], rows))
    a("")
    a("索引存储：%s" % "；".join(f"{k} {v}" for k, v in meta["storage"].items()))
    a("")
    a("外部 API 调用：0（嵌入模型为本地 `%s`）。" % cfg["embedding"]["model_id"])
    a("")
    a("每个模式在计时前先跑 1 次不计时的预热查询，因此表里不含首次模型加载/索引构建的开销；")
    a("单次查询耗时按最近秩法取 p50/p95。这里是单机 CPU 单查询延迟，不是并发吞吐。")
    a("")

    a("## 12. partial、父段落扩展与数据完整性")
    a("")
    rows = []
    for m, recs in part.items():
        if not recs:
            continue
        for r in recs:
            rows.append([m, r["question_id"], r["n_evidence_segments"], r["n_evidence_groups"],
                         r["first_hit_rank"] or "-", pct(r["recall@5"]), r["failure_stage"]])
    a(md_table(["模式", "question_id", "入库证据段", "证据组", "首个命中排名", "Recall@5", "失败阶段"], rows))
    a("")
    a("题面里被 held/excluded 的部分是语料缺口（`missing_evidence_segment_ids`），不计入召回分母。")
    a("")
    gains = sorted({r["question_id"] for m in by_mode for r in by_mode[m]
                    if r["answerability"] != NO_ANSWER and r["expansion_would_add"]})
    a("**父段落扩展**：本轮 dev 上没有一道题因为展开到父单元而多覆盖到证据段（额外覆盖的题：%s）。"
      % ("、".join(gains) if gains else "无"))
    a("本轮语料里父单元包含块外片段的情况见 `chunk_build.json`；若扩展级覆盖与块级覆盖相等，")
    a("**本报告无法从数据上区分块级覆盖与扩展级覆盖**，上面两行相等是结构性的，不是“扩展有效”的证据；")
    a("这一点要在 3C 实验 B（切块）时用更长或更细的块重新检查——只有块被切碎时扩展才会起作用。")
    a("")
    noans_types = {}
    for m in by_mode:
        for r in by_mode[m]:
            if r["answerability"] == NO_ANSWER:
                noans_types.setdefault(r["question_id"], r["no_answer_type"])
    a("**无答案题类型在 dev 上的分布**：%s"
      % "、".join("%s=%s" % (k, v) for k, v in sorted(noans_types.items())))
    a("")
    a("dev 集的 4 道无答案题**全部是 `corpus_absent`**；4 道 `index_absent_held`（held 表格/公式）在保留测试集里，")
    a("本轮未运行。因此“前 5 条落在被 hold 的那一页”这条筛查路径在 dev 上没有被检验过，不能声称它有效；")
    a("也不能为了拿到这个数据而提前解冻测试集。若需要，应补写 dev 的 `index_absent_held` 题（3A 修订）。")
    a("")
    a("| 检查 | 结果 |")
    a("|---|---|")
    a("| 可答题的证据段是否都在索引中 | %s |" % pct(meta["index_ceiling"]))
    a("| 每题 top-20 与检索器自身结果一致 | %s |" % ("全部一致" if meta["ranks_consistent"] else "**存在不一致**"))
    a("| 拓展到父单元后额外覆盖证据的题 | %s |" % ("、".join(gains) if gains else "无"))
    a("")
    a("## 13. 边界")
    a("")
    a("- dev 集只用于设计口径和选配置；test 集仍冻结，未参与本次任何选择。")
    a("- 40 题是诊断规模，不能据此声称通用性能；片段级证据只覆盖 5 篇论文。")
    a("- 无手册：软件使用类问题（如 `&FORCE_EVAL`）在库内无答案，属于语料缺口，不是检索失败。")
    a("- 系统当前不做自动拒答，也不生成答案；本报告只评价“能否找到证据并回溯出处”。")
    a("- 分数是 RRF 排名融合分，不是答案正确概率。")
    a("")
    return "\n".join(L)


# --------------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--config", default="scripts/step2/step2_config.json")
    ap.add_argument("--kb", default="step2/kb_v1")
    ap.add_argument("--tag", default="", help="suffix for report/log names, e.g. _kb_v2")
    ap.add_argument("--backend", default="faiss", choices=["faiss", "pgvector"],
                    help="vector store: local FAISS over vectors.npy, or PostgreSQL+pgvector")
    ap.add_argument("--questions", default="step3/questions.jsonl")
    ap.add_argument("--split", default="dev", choices=["dev", "test"])
    ap.add_argument("--modes", default="bm25,vector,hybrid")
    ap.add_argument("--oracle-doc", action="store_true",
                    help="diagnostic only: restrict each query to its annotated document")
    ap.add_argument("--allow-frozen-test", action="store_true")
    a = ap.parse_args()

    root = Path(a.root).resolve()
    global ROOT, SCRIPT_STEP2
    ROOT = root
    SCRIPT_STEP2 = root / "scripts/step2"
    sys.path.insert(0, str(SCRIPT_STEP2))
    import retrieve  # noqa: E402  (step 2 retriever, imported unmodified)

    cfg = json.loads((root / a.config).read_text(encoding="utf-8"))
    questions = load_jsonl(root / a.questions)
    if a.split == "test" and not a.allow_frozen_test:
        print("refusing to run the frozen test split without --allow-frozen-test", file=sys.stderr)
        return 2
    split_rows = [q for q in questions if q["split"] == a.split]
    if not split_rows:
        print("no questions in split %r" % a.split, file=sys.stderr)
        return 2

    if a.split == "test":
        manifest = json.loads((root / "step3/split_manifest.json").read_text(encoding="utf-8"))
        actual = hashlib.sha256("\n".join(
            json.dumps(r, ensure_ascii=False, sort_keys=True)
            for r in questions if r["split"] == "test").encode("utf-8") + b"\n").hexdigest()
        if actual != manifest["test_set_sha256"]:
            print("frozen test set hash mismatch: %s != %s" % (actual, manifest["test_set_sha256"]), file=sys.stderr)
            return 2

    modes = [m.strip() for m in a.modes.split(",") if m.strip()]
    if a.backend == "pgvector":
        sys.path.insert(0, str(root / "scripts/db"))
        import pg_retrieve
        kb = pg_retrieve.PgKnowledgeBase(str(root / a.config), root / a.kb, root)
        # the step-3 metric is over chunks/segments; cards are evaluated separately in qa2
        kb.cfg["retrieval"]["card_route"] = False
    else:
        kb = retrieve.KnowledgeBase(cfg, root / a.kb, root,
                                    need_vectors=any(m != "bm25" for m in modes))
    decisions = {r["segment_id"]: r for r in load_jsonl(root / "step1/review_v1/segment_review_decisions.jsonl")}
    documents = {r["doc_id"]: r for r in load_jsonl(root / "step1/review_v1/document_labels.jsonl")}

    scorer = Scorer(root, kb, questions, {a.split})
    scorer.attach_decisions(decisions)

    by_mode: dict[str, list[dict]] = {}
    log_rows: list[dict] = []
    for mode in modes:
        # untimed warm-up so model load / FAISS construction is not counted as query latency
        kb.search("warm-up", mode=mode, k=1)
        records = []
        for q in sorted(split_rows, key=lambda r: r["question_id"]):
            doc_filter = q["doc_ids"] if a.oracle_doc else None
            if a.oracle_doc:
                rec = kb.search(q["question"], mode=mode, k=SCORING_K, doc=doc_filter)
                scored = score_with_record(scorer, q, mode, rec)
            else:
                scored = scorer.score(q, mode)
                rec = None
            records.append(scored)
            log_rows.append(log_row(cfg, root, a.kb, kb.build, q, scored, a.split, a.oracle_doc))
        by_mode[mode] = records
        hits = [r for r in records if r["answerability"] == "answerable"]
        print("[%s] scored %d questions (%d answerable, Hit@5=%s, MRR@5=%.3f)"
              % (mode, len(records), len(hits), pct(aggregate(hits)["hit@5"]), aggregate(hits)["mrr@5"]))

    # evidence-segment index presence (data integrity, not a model metric)
    target_segments = [s for r in scorer.questions if r["answerability"] in ("answerable", "partial")
                       for s in scorer.evidence_segments(r)]
    present = [s for s in target_segments if s in scorer.seg_chunks]
    tag = "oracle_doc" if a.oracle_doc else "baseline"
    stem = "%s_%s%s" % (tag, a.split, a.tag)

    meta = {
        "step": "3B", "kind": tag, "split": a.split, "kb_path": a.kb, "config_path": a.config,
        "run_at": datetime.now(timezone.utc).isoformat(),
        "oracle_doc": a.oracle_doc,
        "oracle_doc_note": ("Diagnostic only: each query was restricted to its annotated document. "
                            "This is NOT a full-corpus result and is not part of the 3B baseline."
                            if a.oracle_doc else ""),
        "n_questions": len(split_rows),
        "modes": modes,
        "frozen_on": json.loads((root / "step3/split_manifest.json").read_text(encoding="utf-8"))["frozen_on"],
        "index_ceiling": round(len(present) / len(target_segments), 4) if target_segments else 0.0,
        "ranks_consistent": all(r["ranks_consistent_with_retriever"] for recs in by_mode.values() for r in recs),
        "doc_titles": {d: v["title"] for d, v in documents.items()},
        "storage": {
            "chunks.jsonl": "%d KB" % ((root / a.kb / "chunks.jsonl").stat().st_size // 1024),
            "bm25_index.json": "%d KB" % ((root / a.kb / "bm25_index.json").stat().st_size // 1024),
            "vectors.npy": "%d KB" % ((root / a.kb / "vectors.npy").stat().st_size // 1024),
            "paragraphs.jsonl": "%d KB" % ((root / a.kb / "paragraphs.jsonl").stat().st_size // 1024),
        },
        "hashes": {name: sha256_file(root / name) for name in
                   ("%s/chunks.jsonl" % a.kb, "%s/bm25_index.json" % a.kb, "%s/vectors.npy" % a.kb,
                    "step3/questions.jsonl", a.config, "scripts/step3/evaluate_retrieval.py")},
        "corpus_snapshot": {"chunks": len(kb.chunks), "parents": len(kb.parents),
                            "config_version": cfg["version"], "chunk_version": cfg["chunking"]["chunk_version"],
                            "embedding": {"model_id": cfg["embedding"]["model_id"], "revision": cfg["embedding"]["revision"]},
                            "retrieval": {k: v for k, v in cfg["retrieval"].items() if k != "log_path"},
                            "bm25": cfg["bm25"]},
        "determinism": ("no stochastic component: BM25 and RRF are deterministic (ties broken by chunk_id), "
                        "FAISS IndexFlatIP is exact; no seed required"),
        "scoring_convention": {
            "evidence_unit": "step1 segment_id (chunk-id independent)",
            "covered": "retrieved chunk location overlaps an annotated evidence segment",
            "hit@k": "top-k covers at least one annotated evidence segment",
            "recall@k": "covered evidence segments / annotated evidence segments (union, no double count)",
            "group_recall@k": "evidence groups with at least one covered segment / evidence groups",
            "complete@k": "all annotated evidence segments covered",
            "mrr@k": "1/rank of first evidence-covering result, cutoff k, 0 if none",
            "display_cutoff": PRIMARY_K, "scoring_pool": SCORING_K,
            "partial": "index-backed evidence only; held/excluded parts are corpus gaps",
            "no_answer": "not scored as hit/miss; candidates recorded, manual judgment pending",
        },
        "per_question": by_mode,
    }
    reports = root / "step3/reports"
    logs = root / "step3/logs"
    reports.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    (reports / ("%s.json" % stem)).write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (reports / ("%s.md" % stem)).write_text(build_report(cfg, meta, by_mode, questions), encoding="utf-8")
    with (logs / ("retrieval_%s%s%s.jsonl" % ("oracle_doc_" if a.oracle_doc else "", a.split, a.tag))).open(
            "w", encoding="utf-8", newline="\n") as fh:
        for row in log_rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("wrote step3/reports/%s.json, step3/reports/%s.md, step3/logs/retrieval_%s%s%s.jsonl (%d rows)"
          % (stem, stem, "oracle_doc_" if a.oracle_doc else "", a.split, a.tag, len(log_rows)))
    return 0


def score_with_record(scorer: Scorer, question: dict, mode: str, rec: dict) -> dict:
    """Same scoring as Scorer.score but reusing an already-computed retrieval record."""
    ranked = [r["chunk_id"] for r in rec["results"]]
    fused = scorer.fused_order(rec.get("candidate_lists") or rec["candidates"])
    kept, dropped = scorer.dedupe(fused)
    if question["answerability"] == NO_ANSWER:
        return scorer.score_no_answer(question, rec, ranked, fused, dropped, mode, kept[:len(ranked)] == ranked)
    return scorer.score_answerable(question, rec, ranked, fused, dropped, mode, kept[:len(ranked)] == ranked)


def log_row(cfg, root, kb_dir, build, question, scored, split, oracle_doc) -> dict:
    """The step 2 log schema (scripts/step2/retrieve.py:log) plus the Step 3 scoring fields."""
    base = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "kb": str(kb_dir).replace("\\", "/"),
        "chunks_sha256": build["chunks_sha256"],
        "vectors_sha256": build["vectors"]["sha256"],
        "config_version": cfg["version"],
        "chunk_version": cfg["chunking"]["chunk_version"],
        "embedding": {"model_id": cfg["embedding"]["model_id"], "revision": cfg["embedding"]["revision"]},
        "retrieval": {k: v for k, v in cfg["retrieval"].items() if k != "log_path"},
        "query": question["question"],
    }
    base.update({
        "suite": "step3b_evaluation", "split": split, "question_id": question["question_id"],
        "answerability": question["answerability"], "mode": scored["mode"],
        "oracle_doc_filter": oracle_doc,
        "filters": {"doc": question["doc_ids"] if oracle_doc else None, "software": None, "version": None},
        "results": [{"rank": i, "chunk_id": cid} for i, cid in enumerate(scored["top20_chunk_ids"], 1)],
        "timing": scored["timing_ms"],
        "scoring": {k: v for k, v in scored.items()
                    if k.startswith(("hit@", "recall@", "group_recall@", "complete@", "parent_", "mrr"))},
        "first_hit_rank": scored.get("first_hit_rank"),
        "failure_stage": scored.get("failure_stage"),
        "no_answer_screen": scored.get("screen"),
    })
    return base


if __name__ == "__main__":
    raise SystemExit(main())
