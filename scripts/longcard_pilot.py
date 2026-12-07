"""Pilot: does index_text + windowed cross-encoder help questions about card tails?

Five questions whose answer sits beyond the first ~1800 characters of a long card:

  manual (VASP): IBRION's 11/12 restart modes, PREC=High convergence guarantee,
                 KPOINTS' production-mesh advice
  paper paragraphs: par0314 (PNNP / APT conclusion), par0935 (loop diffusion 1.18e-2)

Conditions per question:
  vec_current   rank by the vector actually indexed today (manual: keyword+path+first 6000)
  vec_index     rank by an index_text built from keyword + section path + head + tail
  ce_current    cross-encoder on the card text as-is (truncates at 512 tokens)
  ce_window     cross-encoder over 1800-char windows, best window score
Candidate pool: VASP manual cards for manual questions; for paragraphs the union of the two
vector top-30 lists (a production-like recall stage).

This is a direction check, not a benchmark: five questions, one model, no database.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/longcard_pilot.py
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(".")
sys.path.insert(0, str(ROOT / "scripts/step2"))
sys.path.insert(0, str(ROOT / "scripts/db"))
from kb_common import Embedder  # noqa: E402
from crossencoder import CrossEncoder  # noqa: E402

WINDOW, OVERLAP = 1800, 200


def read_jsonl(p):
    with Path(p).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def windows(text):
    out, start = [], 0
    while start < len(text):
        out.append(text[start:start + WINDOW])
        if start + WINDOW >= len(text):
            break
        start += WINDOW - OVERLAP
    return out or [text]


def head_tail(text, head=300, tail=800):
    return text[:head] + "\n...\n" + text[-tail:] if len(text) > head + tail else text


def main():
    cfg = json.loads((ROOT / "scripts/step2/step2_config_v3.json").read_text(encoding="utf-8"))
    # reranker first: loading it after the embedding model segfaults on this machine
    ce = CrossEncoder(ROOT / "models/bge-reranker-v2-m3")
    emb = Embedder(cfg["embedding"], ROOT)

    manuals = [read_jsonl(ROOT / "文献库/软件手册/cp2k/2023.1/sections.jsonl"),
               read_jsonl(ROOT / "文献库/软件手册/vasp/wiki/sections.jsonl")]
    manuals = [s for group in manuals for s in group]
    vasp_manual = [s for s in manuals if s["software"].lower() == "vasp"]

    paras = [p for p in read_jsonl(ROOT / "step2/kb_v2/paragraphs.jsonl")
             if p.get("unit_kind") == "body_text"]

    manual_qs = [
        {"q": "VASP 中如果想在重启计算时给下一步提供新的结构，有哪些方式？",
         "target": "vasp_wiki_IBRION"},
        {"q": "VASP 中哪个精度设置能保证绝对能量收敛到几 meV、应力收敛到几 kBar？",
         "target": "vasp_wiki_PREC"},
        {"q": "VASP 做生产计算时，为什么建议显式写出 k 点网格尺寸？",
         "target": "vasp_wiki_KPOINTS"},
    ]
    para_qs = [
        {"q": "论文提出的 PNNP 方法用来做什么？关键组件 APT 的作用是什么？",
         "target": "doc_2cfa1cc47f52:par0314"},
        {"q": "PTP1B 的 loop 扩散系数是多少？按纯扩散估算开环需要多久？",
         "target": "doc_e4345168e5cb:par0935"},
    ]

    def run_question(pool, target, query, current_text, index_text):
        ids = [x["id"] for x in pool]
        cur_vecs = emb.documents([current_text[x] for x in ids], max_tokens=2048)
        idx_vecs = emb.documents([index_text[x] for x in ids], max_tokens=512)
        qv = emb.queries([query])[0]
        cur_order = [ids[i] for i in np.argsort(-(cur_vecs @ qv))]
        idx_order = [ids[i] for i in np.argsort(-(idx_vecs @ qv))]
        cand = list(dict.fromkeys(cur_order[:30] + idx_order[:30]))
        texts = [current_text[c] for c in cand]
        ce_cur = ce.score(query, texts)
        ce_win = ce.score(query, [w for t in texts for w in windows(t)])
        # regroup window scores per candidate
        grouped, k = [], 0
        for t in texts:
            n = len(windows(t))
            grouped.append(max(ce_win[k:k + n]))
            k += n
        cur_ce_order = [c for _, c in sorted(zip(ce_cur, cand), key=lambda x: -x[0])]
        win_ce_order = [c for _, c in sorted(zip(grouped, cand), key=lambda x: -x[0])]
        def rank(order):
            return order.index(target) + 1 if target in order else None
        return {"vec_current": rank(cur_order), "vec_index": rank(idx_order),
                "ce_current": rank(cur_ce_order), "ce_window": rank(win_ce_order),
                "pool": len(ids)}

    # production embeds manual cards as keyword+path+first 6000 chars; mirror that here
    manual_text = {s["cite_id"]: s["text"][:6000] for s in vasp_manual}
    manual_index = {s["cite_id"]: "%s %s\n%s" % (s["keyword"], " > ".join(s.get("section_path") or []),
                                                head_tail(s["text"])) for s in vasp_manual}
    para_text = {p["parent_id"]: p["text"] for p in paras}
    para_index = {p["parent_id"]: "%s\n%s" % (" > ".join(p.get("section_path") or []),
                                             head_tail(p["text"])) for p in paras}

    rows = []
    for q in manual_qs:
        pool = [{"id": s["cite_id"]} for s in vasp_manual]
        r = run_question(pool, q["target"], q["q"], manual_text, manual_index)
        r.update(qid=q["target"], kind="manual")
        rows.append(r)
    for q in para_qs:
        pool = [{"id": p["parent_id"]} for p in paras]
        r = run_question(pool, q["target"], q["q"], para_text, para_index)
        r.update(qid=q["target"], kind="paragraph")
        rows.append(r)

    print("%-28s %-10s %6s %6s %6s %6s" % ("target", "kind", "vec", "index", "ce", "ce_win"))
    for r in rows:
        print("%-28s %-10s %6s %6s %6s %6s" % (r["qid"][-28:], r["kind"], r["vec_current"],
                                               r["vec_index"], r["ce_current"], r["ce_window"]))
    out = ROOT / "qa2/longcard_pilot.json"
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("written", out)


if __name__ == "__main__":
    main()
