"""Step 4 skeleton: retrieval -> evidence package -> (generation) -> citation check.

Nothing here calls a generation model. It builds and tests the parts that must be right
before any model is connected:

  * context assembly: verbatim text, segment ids, pages, DOI, section, software labels,
    caveats and held-gap markers travel with the evidence;
  * refusal gate: a separate, rule-based step that never looks at RRF or cosine scores;
  * citation binding: every factual sentence must carry a segment id that exists in the
    evidence package, and a machine pre-check compares the numbers in the sentence with
    the numbers in that segment (paragraph 4C.5 requires machine screening + human review,
    never model self-assessment);
  * logging: query, package, decision, citations, timing -- one JSONL row per query.

Usage (from the corpus root):

    PY=.venv-step2/Scripts/python.exe
    $PY -I -X utf8 scripts/step4/pipeline.py "问题" --kb step2/kb_v2
    $PY -I -X utf8 scripts/step4/pipeline.py --questions step3/questions.jsonl --split dev

Generation is a stub: it returns the first sentence of the top evidence chunk and cites
that segment. That is enough to exercise citation checking; it is NOT an answer system.
"""
import argparse
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(".")
K = 5
MANUAL_HINTS = ("手册", "怎么写", "如何写", "输入文件", "&force_eval", "incar", "input file",
                "keyword", "tag ", "manual", "how do i write")
DIGITS = re.compile(r"(?<![A-Za-z\d])\d+(?:\.\d+)?(?![A-Za-z])")
CITE = re.compile(r"\[seg[:=：]\s*([A-Za-z0-9_:]+(?:\s*,\s*[A-Za-z0-9_:]+)*)\s*\]")


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def load_kb(cfg_path, kb_dir, backend="faiss"):
    cfg = json.loads((ROOT / cfg_path).read_text(encoding="utf-8"))
    if backend == "pg":
        sys.path.insert(0, str(ROOT / "scripts/db"))
        from retrieval_service import RetrievalService
        return RetrievalService(), cfg
    sys.path.insert(0, str(ROOT / "scripts/step2"))
    import retrieve  # noqa: E402
    return retrieve.KnowledgeBase(cfg, kb_dir, ROOT), cfg


def assemble(kb, hits):
    """Evidence package: what the generator is allowed to cite (full chunk records)."""
    package = []
    for h in hits:
        c = kb.by_id[h["chunk_id"]]
        locs = c["locations"]
        package.append({
            "chunk_id": h["chunk_id"],
            "segment_ids": [l["segment_id"] for l in locs],
            "pdf_pages": c["pdf_pages"],
            "printed_pages": c.get("printed_pages", []),
            "doc": {"title": c["doc"]["title"], "doi": c["doc"]["doi"], "year": c["doc"]["year"],
                    "journal": c["doc"]["journal"]},
            "section_path": c.get("section_path", []),
            "software": c.get("software", []),
            "caveats": c.get("caveats", []),
            "held_gaps": c.get("held_gaps", []),
            "held_content_nearby": bool(c.get("held_segments_in_parent")),
            "text": c["text"],
        })
    return package


def refusal_decision(query, package):
    """Independent gate. Deliberately does not read rrf_score / cosine.

    Only rules that do not depend on token overlap are kept:

      1. question-type gate: a manual / input-file question is refused *unless* a manual
         section is actually in the evidence package. Until W6 the corpus had no manuals, so
         this type was refused unconditionally; manual_section cards now exist, and the
         package (not the query wording) decides;
      2. emptiness gate: no evidence at all -> refuse.

    2026-11-18: a third rule ("query words must appear in the passage") was measured on dev
    and removed. It refused 12 of 50 answerable questions, all Chinese, because a Chinese
    query shares no Latin words with the English passage. Lexical gating cannot work on a
    cross-lingual corpus; the remaining decision is deferred to the generation model's
    evidence-sufficiency self-check (plan 4B.4), to be calibrated once the API is connected.
    """
    q = query.lower()
    has_manual = any(p.get("kind") == "manual_section" for p in package)
    if any(h in q for h in MANUAL_HINTS) and not has_manual:
        return {"refuse": True, "reason": "question_type_no_support: no manual section in evidence"}
    if not package:
        return {"refuse": True, "reason": "empty_package"}
    return {"refuse": False, "reason": "defer_to_generation_selfcheck"}


def stub_generate(query, package):
    """Placeholder generator: first sentence of the top chunk, citing its first segment.

    It exists only to exercise citation checking end to end; do not read its answers as
    system output.
    """
    top = package[0]
    seg = top["segment_ids"][0]
    sentence = re.split(r"(?<=[.!?])\s+", top["text"].strip())[0][:300]
    return "STUB> %s [seg:%s]" % (sentence, seg)


def check_citations(answer, package, query=""):
    """Machine pre-check: cited segment must be in the package and support the sentence."""
    # several cards can share the same page-level segment ids; accumulate their text instead
    # of letting the last one overwrite the others
    seg_text, seg_meta = {}, {}
    for _p in package:
        _meta = " ".join(str(x) for x in [_p["doc"].get("title"), _p["doc"].get("year"),
                                          " ".join(_p.get("section_path") or [])])
        for _sid in _p["segment_ids"]:
            seg_text[_sid] = (seg_text.get(_sid, "") + chr(10) + _p["text"]).strip()
            # title/year/section are citation metadata: an answer may name the manual version
            # or the section without that string being inside the verbatim passage
            seg_meta[_sid] = (seg_meta.get(_sid, "") + " " + _meta).strip()
    findings, ok = [], True
    sentences = []
    for _line in answer.splitlines():
        for _s in re.split(r"(?<=[.!?。；;])\s+", _line):
            if _s.strip():
                sentences.append(_s.strip())
    for s in sentences:
        if s.startswith("STUB>"):
            s = s[len("STUB>"):].strip()
        cites = [x.strip() for group in CITE.findall(s) for x in group.split(",")]
        if not cites:
            if len(s.split()) >= 4:
                findings.append({"sentence": s[:120], "issue": "no_citation"})
                ok = False
            continue
        # numbers are compared against the union of the cited segments, after removing the
        # citation markers themselves (otherwise the ids inside [seg:...] look like numbers)
        clean = CITE.sub("", s)
        cited_text = " ".join(seg_text[c] + " " + seg_meta.get(c, "") for c in cites if c in seg_text)
        for c in cites:
            sid = c
            if sid not in seg_text:
                findings.append({"sentence": s[:120], "issue": "cited_segment_not_in_package", "segment": sid})
                ok = False
        if any(c not in seg_text for c in cites):
            continue
        qnums = set(DIGITS.findall(query))
        a = sorted(n for n in set(DIGITS.findall(clean)) if n not in qnums)
        b = sorted(set(DIGITS.findall(cited_text)))

        def same_number(x, y):
            if x == y:
                return True
            try:
                fx, fy = float(x.replace(",", "")), float(y.replace(",", ""))
            except ValueError:
                return False
            return abs(fx - fy) <= max(1e-9, 1e-6 * max(abs(fx), abs(fy)))

        missing = [x for x in a if not any(same_number(x, y) for y in b)]
        if missing:
            findings.append({"sentence": s[:120], "issue": "numbers_not_in_cited_segments",
                             "segments": [c for c in cites], "numbers": missing})
            ok = False
    return {"passed": ok, "findings": findings}


def run_one(kb, query, cfg, log_fh, gen=None):
    t0 = time.perf_counter()
    if getattr(kb, "backend", "").startswith("postgres"):
        res = kb.search(query, k=K)
        package = res["results"]
    else:
        res = kb.search(query, mode=cfg["retrieval"].get("_mode", "hybrid"), k=K)
        package = assemble(kb, res["results"])
    decision = refusal_decision(query, package)
    suff = None
    if gen is not None and not decision["refuse"]:
        import generate as genmod
        suff = gen["mod"].sufficiency(gen["env"], query, package)
        if suff.get("sufficient") is False:
            decision = {"refuse": True, "reason": "generation_selfcheck: " + suff.get("reason", "")}
    stop_reason = None
    if decision["refuse"]:
        answer = None
    elif gen is not None:
        out = gen["mod"].answer(gen["env"], query, package)
        answer, stop_reason = out["text"], out.get("stop_reason")
    else:
        answer = stub_generate(query, package)
    check = check_citations(answer, package, query) if answer else {"passed": None, "findings": []}
    row = {"run_at": datetime.now(timezone.utc).isoformat(), "query": query,
           "sufficiency": suff, "route": res.get("route"),
           "kb": str(getattr(kb, "dir", getattr(kb, "backend", "pg"))),
           "retrieval_ms": (res.get("timing") or {}).get("total_ms"),
           "n_evidence": len(package), "refusal": decision,
           "answer": answer, "answer_stop_reason": stop_reason, "citation_check": check,
           "package": [{"chunk_id": p["chunk_id"], "segment_ids": p["segment_ids"],
                        "pdf_pages": p["pdf_pages"], "doc_doi": p["doc"]["doi"],
                        "caveats": p["caveats"], "held_content_nearby": p["held_content_nearby"]}
                       for p in package],
           "total_ms": round(1000 * (time.perf_counter() - t0), 1)}
    log_fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", nargs="?")
    ap.add_argument("--config", default="scripts/step2/step2_config_v3.json")
    ap.add_argument("--kb", default="step2/kb_v2")
    ap.add_argument("--retrieval", default="faiss", choices=["faiss", "pg"],
                    help="pg = PostgreSQL chunks+cards with cross-encoder rerank")
    ap.add_argument("--questions")
    ap.add_argument("--split", default="dev")
    ap.add_argument("--log", default="step4/logs/pipeline_runs.jsonl")
    ap.add_argument("--generate", action="store_true",
                    help="call the model (step4/.env.local) instead of the stub generator")
    a = ap.parse_args()

    kb, cfg = load_kb(a.config, a.kb, a.retrieval)
    log_path = ROOT / a.log
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as fh:
        if a.questions:
            qs = [q for q in read_jsonl(ROOT / a.questions) if q["split"] == a.split]
        else:
            qs = [{"question": a.query}]
        gen = None
        if a.generate:
            sys.path.insert(0, str(ROOT / "scripts/step4"))
            import generate as genmod
            gen = {"mod": genmod, "env": genmod.load_env()}
        for q in qs:
            row = run_one(kb, q["question"], cfg, fh, gen)
            print("=" * 90)
            print("Q: %s" % q["question"])
            if row["refusal"]["refuse"]:
                print("[拒答] %s" % row["refusal"]["reason"])
            else:
                print(row["answer"])
                chk = row["citation_check"]
                print("[引用检查] %s（发现 %d 处）"
                      % ("通过" if chk["passed"] else "有发现", len(chk["findings"])))
                for f in chk["findings"][:3]:
                    print("  - %s: %s" % (f["issue"], f["sentence"][:80]))
            print("[证据 %d 条 | 耗时 %.1f s | 明细见 %s]"
                  % (row["n_evidence"], row["total_ms"] / 1000.0, a.log))
    print("logged to", a.log)


if __name__ == "__main__":
    main()
