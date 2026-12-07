"""Audit a sample of draft edges against the card text (plan W3, precision check).

Stratified sample over the three relation types. For each edge the model is asked whether
the card really states that relation, and to quote the supporting text. This is a screening
audit (AI), not human review; every verdict keeps the quote so it can be checked by hand.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/graph/audit_edges.py . --n 50
Writes kg/edge_audit.json and prints precision by relation type.
"""
import argparse
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "kg"

PROMPT = (
    "你是审校器。给定一段论文卡片原文、一个实体和一种关系类型，判断原文是否真的陈述了该关系。"
    "只输出 JSON：{\"verdict\": \"supported|unsupported\", \"quote\": \"支持该关系的中文/英文原句（逐字）\", "
    "\"reason\": \"一句话\"}。"
    "supported 要求：原文明确说明作者使用了该软件 / 报告了该数值 / 研究了这个体系；"
    "如果只是提到别人的工作、综述性列举、或数值属于其他对象，判 unsupported。"
    "quote 必须逐字取自卡片原文。"
)


def read_jsonl(p):
    with p.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def parse(text):
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except ValueError:
            pass
    v = re.search(r"supported|unsupported", text.lower())
    return {"verdict": v.group(0) if v else "unparseable", "quote": "", "reason": text[:60]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--edges", default="edges_llm.jsonl")
    a = ap.parse_args()
    sys.path.insert(0, str(ROOT / "scripts/step4"))
    import generate as G

    env = G.load_env()
    edges = read_jsonl(OUT / a.edges)
    nodes = {n["node_id"]: n for n in read_jsonl(OUT / "nodes.jsonl")}
    for n in read_jsonl(OUT / "nodes_llm.jsonl"):
        nodes.setdefault(n["node_id"], n)
    cards = {}
    for c in read_jsonl(OUT / "cards_table.jsonl"):
        cards[c["card_id"]] = c["text"]
    for p in read_jsonl(ROOT / "step2/kb_v2/paragraphs.jsonl"):
        cards[p["parent_id"]] = p.get("text", "")

    by_rel = defaultdict(list)
    for e in edges:
        by_rel[e["relation"]].append(e)
    total = sum(len(v) for v in by_rel.values())
    random.seed(0)
    sample = []
    for rel, items in by_rel.items():
        k = max(1, round(a.n * len(items) / total))
        sample += random.sample(items, min(k, len(items)))

    rows = []
    for e in sample:
        # rule-based edges stored the card id in `source`; LLM edges keep it in `card_id`
        card = cards.get(e.get("card_id") or e["source"], "")
        node = nodes.get(e["target"], {"name": e["target"]})
        user = ("关系：%s\n实体：%s\n\n卡片原文：\n%s" % (e["relation"], node.get("name", e["target"]),
                                                       card[:2500]))
        out = G._post(env, [{"role": "system", "content": PROMPT},
                            {"role": "user", "content": user}], max_tokens=800)
        obj = parse(out["text"])
        print(e.get("card_id"), e["relation"], obj.get("verdict"), flush=True)
        rows.append({"edge": e, "entity": node.get("name"), "verdict": obj.get("verdict"),
                     "quote": obj.get("quote", ""), "reason": obj.get("reason", "")})
        print(e["relation"], node.get("name"), obj.get("verdict"))

    stat = defaultdict(lambda: Counter())
    for r in rows:
        stat[r["edge"]["relation"]][r["verdict"]] += 1
    summary = {rel: dict(c) for rel, c in stat.items()}
    ok = sum(c.get("supported", 0) for c in stat.values())
    (OUT / "edge_audit.json").write_text(
        json.dumps({"n": len(rows), "supported": ok, "summary": summary, "rows": rows},
                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"n": len(rows), "supported": ok,
                      "precision": round(ok / len(rows), 3) if rows else None,
                      "by_relation": summary}, ensure_ascii=False))


if __name__ == "__main__":
    main()
