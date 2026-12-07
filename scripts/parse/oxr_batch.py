"""Batch-submit the 20-document corpus to SoMark OXR and store per-document outputs.

Uses curl for the upload (the Python requests upload was reset by the server on multi-MB
files) and polls /parse/async_check until SUCCESS. Skips documents that already have a
SUCCESS meta.json.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/parse/oxr_batch.py [--limit N]
Writes step1/oxr_v1/<doc_id>/{document.md,blocks.json,response.json,meta.json}
and step1/oxr_v1/batch_log.jsonl.
"""
import argparse
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(".")
ENV = ROOT / "step1/.env.oxr.local"
OUT = ROOT / "step1/oxr_v1"
BASE = "https://somark.cn/api/v1"


def load_env():
    env = {}
    for line in ENV.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def curl(*args):
    r = subprocess.run(["curl", "-s", "--max-time", "600"] + list(args),
                       capture_output=True, text=True, encoding="utf-8")
    return r.stdout


def submit(pdf, key):
    out = curl("-X", "POST", BASE + "/parse/async",
               "-F", "api_key=" + key,
               "-F", "file=@" + str(pdf) + ";type=application/pdf",
               "-F", "output_formats=json",
               "-F", "output_formats=markdown",
               "-F", "element_formats[table]=html",
               "-F", "element_formats[formula]=latex",
               "-F", "feature_config[enable_text_cross_page]=true",
               "-F", "feature_config[enable_table_cross_page]=true",
               "-F", "feature_config[enable_title_level_recognition]=true")
    return json.loads(out)


def check(task_id, key):
    out = curl("-X", "POST", BASE + "/parse/async_check",
               "-F", "api_key=" + key, "-F", "task_id=" + task_id)
    return json.loads(out)


def save(doc_id, data):
    out = OUT / doc_id
    out.mkdir(parents=True, exist_ok=True)
    res = (data.get("data") or {}).get("result") or {}
    outs = res.get("outputs") or {}
    (out / "response.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n",
                                       encoding="utf-8")
    (out / "document.md").write_text(outs.get("markdown", ""), encoding="utf-8")
    (out / "blocks.json").write_text(json.dumps(outs.get("json", {}), ensure_ascii=False, indent=1) + "\n",
                                     encoding="utf-8")
    (out / "meta.json").write_text(json.dumps(
        {"doc_id": doc_id, "task_id": (data.get("data") or {}).get("task_id"),
         "status": (data.get("data") or {}).get("status"),
         "metadata": (data.get("data") or {}).get("metadata"),
         "saved_at": datetime.now(timezone.utc).isoformat()}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--timeout", type=int, default=900)
    a = ap.parse_args()
    env = load_env()
    key = env["STEP4_OXR_KEY"]
    manifest = [json.loads(l) for l in open("step1/corpus_v1/manifest.jsonl", encoding="utf-8")]
    log = OPEN = OUT / "batch_log.jsonl"
    OUT.mkdir(parents=True, exist_ok=True)
    done = 0
    with log.open("a", encoding="utf-8") as fh:
        for m in manifest:
            doc = m["doc_id"]
            meta = OUT / doc / "meta.json"
            if meta.is_file():
                st = json.loads(meta.read_text(encoding="utf-8")).get("status")
                if st == "SUCCESS":
                    continue
            if a.limit and done >= a.limit:
                break
            pdf = Path(m["source_path"])
            if not pdf.is_file():
                fh.write(json.dumps({"doc_id": doc, "event": "missing_pdf", "path": str(pdf)},
                                    ensure_ascii=False) + "\n")
                continue
            sub = submit(pdf, key)
            tid = (sub.get("data") or {}).get("task_id")
            pages = (sub.get("data") or {}).get("metadata", {}).get("page_num")
            print("submit", doc, "pages", pages, "task", tid, flush=True)
            if not tid:
                fh.write(json.dumps({"doc_id": doc, "event": "submit_failed", "resp": sub},
                                    ensure_ascii=False) + "\n")
                continue
            deadline = time.time() + a.timeout
            data = None
            while time.time() < deadline:
                time.sleep(5)
                data = check(tid, key)
                status = ((data.get("data") or {}).get("status") or "").upper()
                if status in ("SUCCESS", "FAILED"):
                    break
            status = ((data or {}).get("data") or {}).get("status")
            print("  ->", status, flush=True)
            if status == "SUCCESS":
                save(doc, data)
                done += 1
            fh.write(json.dumps({"doc_id": doc, "event": "parsed", "status": status,
                                 "task_id": tid, "pages": pages,
                                 "at": datetime.now(timezone.utc).isoformat()},
                                ensure_ascii=False) + "\n")
            fh.flush()
    print("done", done)


if __name__ == "__main__":
    main()
