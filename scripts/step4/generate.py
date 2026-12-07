"""Step 4 generation client: Anthropic-compatible Messages API over HTTPS.

The key and endpoint are read from step4/.env.local (never logged, never written into
reports). Two calls per question:

  1. answer:    the model may only use the supplied evidence; every factual sentence must
                end with [seg:<segment_id>], taken from the evidence block;
  2. sufficiency: a separate call that decides whether the evidence is enough to answer,
                used as one refusal signal (plan 4B.4). It is recorded separately from the
                answer so that refusal can be audited without reading the answer.

Nothing here is allowed to invent citations: the caller checks every [seg:...] against the
evidence package (scripts/step4/pipeline.py: check_citations).

Usage is via pipeline.py --generate; this module has no CLI of its own.
"""
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(".")
ENV_FILE = ROOT / "step4/.env.local"

ANSWER_SYSTEM = (
    "你只能依据用户提供的证据回答，不得使用自己的知识补充。"
    "每个事实性句子必须在句末标注它依据的 segment，格式为 [seg:segment_id]，"
    "其中 segment_id 必须逐字取自证据块标题。"
    "如果证据不足以回答，回答必须只写：未找到支持证据，并说明缺什么。"
    "不要复述证据编号以外的出处，不要编造页码或文献信息。"
    "用与问题相同的语言作答。"
)

SUFFICIENCY_SYSTEM = (
    "判断给定证据是否足以回答用户问题。只输出 JSON："
    "{\"sufficient\": true/false, \"reason\": \"一句话\"}。"
    "只要证据中包含回答问题所需的关键事实（数值、条件、软件名、机制），就判为充分——"
    "不要求证据完整涵盖问题的每一部分，也不要求它逐字写出结论。"
    "只有以下情况判为不足：证据完全不涉及该问题；所需的关键数据只存在于未入库的公式或表格中；"
    "问题问的是软件手册/输入文件写法而语料中没有手册。"
    "若证据只支持部分内容，判为充分，并在 reason 里写明哪部分没有被证据覆盖。"
)


def load_env():
    env = dict(os.environ)
    if ENV_FILE.is_file():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env.setdefault(k.strip(), v.strip())
    for k in ("STEP4_API_KEY", "STEP4_API_BASE", "STEP4_MODEL"):
        if not env.get(k):
            raise SystemExit("missing %s (set it in step4/.env.local)" % k)
    return env


def _post(env, messages, temperature=0.0, max_tokens=8000):
    """Anthropic-compatible Messages API: system is a top-level field, auth uses x-api-key."""
    url = env["STEP4_API_BASE"].rstrip("/") + "/v1/messages"
    system = next((m["content"] for m in messages if m["role"] == "system"), "")
    convo = [m for m in messages if m["role"] != "system"]
    body = json.dumps({"model": env["STEP4_MODEL"], "system": system, "messages": convo,
                       "temperature": temperature, "max_tokens": max_tokens}).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST",
                                 headers={"Content-Type": "application/json",
                                          "anthropic-version": "2023-06-01",
                                          "x-api-key": env["STEP4_API_KEY"]})
    last_err = None
    data = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                data = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:400]
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                last_err = "HTTP %s" % e.code
                time.sleep(5 * (attempt + 1))
                continue
            raise SystemExit("HTTP %s from model endpoint: %s" % (e.code, detail))
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last_err = str(getattr(e, "reason", e))
            if attempt < 3:
                time.sleep(5 * (attempt + 1))
                continue
            raise SystemExit("cannot reach model endpoint after retries: %s" % last_err)
    if data is None:
        raise SystemExit("model endpoint failed: %s" % last_err)
    parts = [b.get("text", "") for b in data.get("content", []) if b.get("type") == "text"]
    return {"text": "".join(parts), "usage": data.get("usage", {}), "model": data.get("model"),
            "stop_reason": data.get("stop_reason")}


def evidence_block(package):
    parts = []
    for i, p in enumerate(package, start=1):
        head = "[E%d] seg=%s | %s | %s | p%s | %s" % (
            i, ",".join(p["segment_ids"]), p["doc"]["title"], p["doc"]["doi"],
            ",".join(str(x) for x in p["pdf_pages"]), " > ".join(p.get("section_path") or []))
        notes = []
        if p.get("caveats"):
            notes.append("caveats: " + ", ".join(p["caveats"]))
        if p.get("held_content_nearby"):
            notes.append("本块所在父单元含未入库的公式或表格，不可推断")
        parts.append(head + ("\n(" + "; ".join(notes) + ")" if notes else "") + "\n" + p["text"])
    return "\n\n".join(parts)


def answer(env, question, package):
    user = "问题：%s\n\n证据：\n%s" % (question, evidence_block(package))
    return _post(env, [{"role": "system", "content": ANSWER_SYSTEM},
                       {"role": "user", "content": user}])


def sufficiency(env, question, package):
    user = "问题：%s\n\n证据：\n%s" % (question, evidence_block(package))
    out = _post(env, [{"role": "system", "content": SUFFICIENCY_SYSTEM},
                      {"role": "user", "content": user}], max_tokens=800)
    text = out["text"].strip()
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            obj = json.loads(m.group(0))
            return {"sufficient": bool(obj.get("sufficient")), "reason": str(obj.get("reason", "")),
                    "raw": text, "usage": out["usage"]}
        except ValueError:
            pass
    return {"sufficient": None, "reason": "unparseable", "raw": text, "usage": out["usage"]}
