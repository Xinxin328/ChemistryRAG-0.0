"""SoMark OXR document-parsing client (async API, multipart).

Submits a PDF to POST /parse/async, polls POST /parse/async_check, and stores the raw
response plus Markdown under step1/oxr_v1/<doc_id>/.

Credentials: step1/.env.oxr.local (STEP4_OXR_KEY, STEP4_OXR_BASE). Never logged.

Usage (from the corpus root):
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/parse/oxr_client.py \
        --pdf 文献库/....pdf --doc-id doc_xxx [--timeout 900]

Writes: <out>/response.json, <out>/document.md, <out>/meta.json
"""
import argparse
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(".")
ENV = ROOT / "step1/.env.oxr.local"
OUT = ROOT / "step1/oxr_v1"

FORMAT = ["json", "markdown"]


def load_env():
    env = {}
    for line in ENV.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    for k in ("STEP4_OXR_KEY", "STEP4_OXR_BASE"):
        if not env.get(k):
            raise SystemExit("missing %s in %s" % (k, ENV))
    return env


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--doc-id", required=True)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--poll", type=int, default=4)
    a = ap.parse_args()

    env = load_env()
    base = env["STEP4_OXR_BASE"].rstrip("/")
    key = env["STEP4_OXR_KEY"]
    pdf = Path(a.pdf)
    if not pdf.is_file():
        raise SystemExit("no such file: %s" % pdf)

    out = OUT / a.doc_id
    out.mkdir(parents=True, exist_ok=True)
    meta = {"doc_id": a.doc_id, "pdf": str(pdf), "pdf_sha256": sha256(pdf),
            "submitted_at": datetime.now(timezone.utc).isoformat(), "base": base}

    with pdf.open("rb") as fh:
        r = requests.post(base + "/parse/async",
                          files={"file": (pdf.name, fh, "application/pdf")},
                          data={"api_key": key, "output_formats": FORMAT,
                                "element_formats[table]": "html",
                                "element_formats[formula]": "latex",
                                "feature_config[enable_text_cross_page]": "true",
                                "feature_config[enable_table_cross_page]": "true",
                                "feature_config[enable_title_level_recognition]": "true"},
                          timeout=180)
    r.raise_for_status()
    sub = r.json()
    if sub.get("code") not in (0, None):
        raise SystemExit("submit failed: %s" % json.dumps(sub)[:400])
    task_id = (sub.get("data") or {}).get("task_id") or sub.get("task_id")
    if not task_id:
        raise SystemExit("no task_id in response: %s" % json.dumps(sub)[:400])
    meta["task_id"] = task_id
    print("submitted", task_id)

    deadline = time.time() + a.timeout
    last = None
    while time.time() < deadline:
        time.sleep(a.poll)
        q = requests.post(base + "/parse/async_check",
                          data={"api_key": key, "task_id": task_id}, timeout=120)
        q.raise_for_status()
        data = q.json()
        status = ((data.get("data") or {}).get("status") or data.get("status") or "").upper()
        if status != last:
            print("status", status)
            last = status
        if status == "SUCCESS":
            meta["status"] = status
            meta["result"] = data.get("data", data)
            (out / "response.json").write_text(
                json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            res = (data.get("data") or {}).get("result") or {}
            outs = res.get("outputs") or {}
            md = outs.get("markdown")
            if md:
                (out / "document.md").write_text(md, encoding="utf-8")
            break
        if status in ("FAILED", "ERROR"):
            meta["status"] = status
            meta["error"] = data
            (out / "response.json").write_text(
                json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            break
    else:
        meta["status"] = "TIMEOUT"
    meta["finished_at"] = datetime.now(timezone.utc).isoformat()
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n",
                                   encoding="utf-8")
    print("status", meta.get("status"), "->", out)


if __name__ == "__main__":
    main()
