"""Model-assisted relation extraction with a verbatim-quote constraint (plan W3, v2).

For each card the model proposes entities and relations, but every proposal must carry a
quote copied verbatim from the card. The script then enforces, mechanically:

  * the quote is a substring of the card text (whitespace-normalised);
  * both ends of the relation appear inside that quote;
  * kinds and relation names come from a fixed whitelist.

Per-card results are appended to kg/llm_cards.jsonl as they arrive, so a network failure
does not restart the run; the aggregation step rebuilds nodes/edges from that log.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/graph/extract_relations_llm.py . --limit 40
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/graph/extract_relations_llm.py . --all
Outputs: kg/nodes_llm.jsonl, kg/edges_llm.jsonl, kg/llm_extract_summary.json
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "kg"

KINDS = {"system", "method", "software", "threshold", "result"}
GENERIC = {"framework", "frameworks", "species", "system", "systems", "material", "materials",
           "structure", "structures", "molecule", "molecules", "compound", "compounds",
           "solid", "solids", "surface", "surfaces", "catalyst", "catalysts", "phase",
           "phases", "property", "properties", "value", "values", "data", "dataset", "datasets",
           "model", "models", "method", "methods", "approach", "approaches", "simulation",
           "simulations", "calculation", "calculations", "experiment", "experiments",
           "result", "results", "different species", "percentage occupancy"}
RELS = {"uses", "reports", "studies"}
PROMPT = (
    "从这段论文卡片中抽取实体和关系。只抽取作者本人明确陈述的内容；"
    "提到别人的工作、举例、数学概念（如 Gaussian kernel / Gaussian process）不算。"
    "只输出 JSON："
    "{\"entities\": [{\"name\": \"...\", \"kind\": \"system|method|software|threshold|result\"}], "
    "\"relations\": [{\"head\": \"...\", \"head_kind\": \"...\", \"relation\": \"uses|reports|studies\", "
    "\"tail\": \"...\", \"tail_kind\": \"...\", \"quote\": \"逐字原句\"}]}。"
    "quote 必须逐字复制卡片中的一句话，并且这句话里必须同时出现 head 和 tail；不满足就不要输出该关系。"
    "software 的 name 写软件名（可带版本），threshold 的 name 写成 \"参数=数值单位\"。"
    "最多 8 条关系。没有就输出空数组。"
)
WS = re.compile(r"\s+")


def norm(s):
    return WS.sub(" ", (s or "")).strip()


def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return {}
    try:
        return json.loads(m.group(0))
    except ValueError:
        return {}


def load_cards():
    cards = []
    for line in (OUT / "cards_table.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            c = json.loads(line)
            cards.append({"card_id": c["card_id"], "doc_id": c["doc_id"], "page": c["pdf_page"],
                          "bbox": c.get("bbox"), "text": c["text"], "source": "table_row"})
    for line in (ROOT / "step2/kb_v2/paragraphs.jsonl").read_text(encoding="utf-8").splitlines():
        p = json.loads(line)
        if p.get("unit_kind") == "body_text" and p.get("text"):
            cards.append({"card_id": p["parent_id"], "doc_id": p["doc_id"],
                          "page": (p.get("pdf_pages") or [None])[0], "bbox": None,
                          "text": p["text"], "source": "method_paragraph"})
    return cards


def validate_record(rec, card, nodes, edges, stats):
    text = norm(card["text"])
    for e in rec.get("entities") or []:
        name, kind = norm(e.get("name")), e.get("kind")
        if not name or kind not in KINDS:
            stats["entity_rejected"] += 1
            continue
        if name.lower() in GENERIC:
            stats["entity_rejected_generic"] += 1
            continue
        key = "%s:%s" % (kind, name.lower())
        nodes.setdefault(key, {"node_id": key, "kind": kind, "name": name})
        stats["entity_ok"] += 1
    for r in rec.get("relations") or []:
        head, tail = norm(r.get("head")), norm(r.get("tail"))
        rel, q = r.get("relation"), norm(r.get("quote"))
        if rel not in RELS or not head or not tail or not q:
            stats["rel_rejected_format"] += 1
            continue
        if q not in text:
            stats["rel_rejected_quote_not_verbatim"] += 1
            continue
        if head.lower() not in q.lower() or tail.lower() not in q.lower():
            stats["rel_rejected_ends_not_in_quote"] += 1
            continue
        hk, tk = r.get("head_kind"), r.get("tail_kind")
        if hk not in KINDS or tk not in KINDS:
            stats["rel_rejected_kind"] += 1
            continue
        hkey = "%s:%s" % (hk, head.lower())
        tkey = "%s:%s" % (tk, tail.lower())
        nodes.setdefault(hkey, {"node_id": hkey, "kind": hk, "name": head})
        nodes.setdefault(tkey, {"node_id": tkey, "kind": tk, "name": tail})
        edges.append({"source": hkey, "target": tkey, "relation": rel,
                      "card_id": card["card_id"], "doc_id": card["doc_id"],
                      "page": card["page"], "bbox": card.get("bbox"), "quote": q})
        stats["rel_ok"] += 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import generate as G

    env = G.load_env()
    cards = load_cards()
    if a.limit and not a.all:
        cards = cards[:a.limit]

    cardlog = OUT / "llm_cards.jsonl"
    done = set()
    if cardlog.is_file():
        for line in cardlog.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["card_id"])
    remaining = [c for c in cards if c["card_id"] not in done]
    print("todo", len(remaining), "of", len(cards), flush=True)

    with cardlog.open("a", encoding="utf-8") as fh:
        for i, c in enumerate(remaining, 1):
            out = G._post(env, [{"role": "system", "content": PROMPT},
                                {"role": "user", "content": "卡片原文：\n" + norm(c["text"])[:4000]}],
                          max_tokens=3000)
            obj = parse(out["text"])
            fh.write(json.dumps({"card_id": c["card_id"], "ok": bool(obj),
                                 "entities": obj.get("entities") or [],
                                 "relations": obj.get("relations") or []},
                                ensure_ascii=False) + "\n")
            fh.flush()
            if i % 20 == 0:
                print("cards", i, flush=True)

    nodes, edges, stats = {}, [], Counter()
    by_id = {c["card_id"]: c for c in cards}
    for line in cardlog.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        card = by_id.get(rec["card_id"])
        if card is None:
            continue
        validate_record(rec, card, nodes, edges, stats)

    (OUT / "nodes_llm.jsonl").write_text(
        "".join(json.dumps(n, ensure_ascii=False) + "\n" for n in nodes.values()), encoding="utf-8")
    (OUT / "edges_llm.jsonl").write_text(
        "".join(json.dumps(e, ensure_ascii=False) + "\n" for e in edges), encoding="utf-8")
    summary = {"cards": len(cards), "nodes": len(nodes), "edges": len(edges),
               "node_kinds": dict(Counter(n["kind"] for n in nodes.values())),
               "relations": dict(Counter(e["relation"] for e in edges)),
               "validation": dict(stats)}
    (OUT / "llm_extract_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
