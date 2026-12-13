"""SoMark OXR document-parsing client (async API, multipart).

Submits one PDF, resumes an existing task when possible, and saves reusable outputs.

Credentials: key.env (oxr or STEP4_OXR_KEY), process environment, or the legacy OXR file.

Usage (from the corpus root):
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/parse/oxr_client.py \
        --pdf 文献库/....pdf --doc-id doc_xxx [--timeout 900]

Writes: <out>/response.json, <out>/blocks.json, <out>/document.md, <out>/meta.json
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "step1/oxr_v1"
BASE = "https://somark.cn/api/v1"
FORMAT = "oxr-html-table-latex-formula-v1"


def load_env(root=ROOT):
    """Read the project configuration without echoing credentials."""
    env = {}
    for path in (root / "key.env", root / "step1/.env.oxr.local"):
        if path.is_file():
            for line in path.read_text(encoding="utf-8-sig").splitlines():
                name, sep, value = line.strip().removeprefix("export ").partition("=")
                if sep and not name.startswith("#"):
                    env.setdefault(name.strip(), value.strip().strip("'\""))
    key = os.getenv("STEP4_OXR_KEY") or env.get("oxr") or env.get("STEP4_OXR_KEY")
    base = (os.getenv("STEP4_OXR_BASE") or env.get("STEP4_OXR_BASE") or BASE).rstrip("/")
    if not key:
        raise ValueError("OXR requires oxr or STEP4_OXR_KEY in the project configuration.")
    if not base.startswith("https://"):
        raise ValueError("The OXR base URL must use HTTPS.")
    return key, base


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _post(url, key, *args, timeout):
    """Use curl for the upload and pass the key on stdin."""
    proc = subprocess.run(
        ["curl.exe" if os.name == "nt" else "curl", "--silent", "--fail-with-body",
         "--max-time", str(timeout), "--config", "-", url, *args],
        input="form-string = " + json.dumps("api_key=" + key) + "\n",
        capture_output=True, encoding="utf-8", timeout=timeout + 5,
    )
    if proc.returncode:
        raise RuntimeError(f"OXR HTTP request failed (curl exit {proc.returncode}).")
    response = json.loads(proc.stdout)
    if not isinstance(response, dict) or response.get("code") not in (0, "0", None):
        code = response.get("code") if isinstance(response, dict) else None
        detail = f" (code {code})" if str(code).isdigit() else ""
        raise RuntimeError("OXR did not accept the request" + detail + ".")
    return response


def _save_text(path, value):
    """Publish a complete cache file so other readers do not see a partial write."""
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        handle.write(value)
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def _save_json(path, value):
    _save_text(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def parse_pdf(pdf, doc_id, *, out_root=OUT, timeout=900, poll=4):
    """Return the OXR cache directory for a PDF, reusing its matching task or result."""
    pdf = Path(pdf).resolve(strict=True)
    if not re.fullmatch(r"[A-Za-z0-9_-]+", doc_id) or not pdf.is_file() or pdf.suffix.lower() != ".pdf":
        raise ValueError("Expected a PDF file and a plain document ID.")
    if timeout <= 0 or poll <= 0:
        raise ValueError("Timeout and poll interval must be positive.")
    out = Path(out_root).resolve() / doc_id
    out.mkdir(parents=True, exist_ok=True)
    meta_path = out / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
    digest = sha256(pdf)
    if meta.get("pdf_sha256") != digest or meta.get("format") != FORMAT:
        meta = {}
    if meta.get("status") == "SUCCESS" and (out / "blocks.json").is_file():
        return out

    key, base = load_env()
    task_id = meta.get("task_id") if meta.get("base") == base else None
    if not task_id or meta.get("status") in {"FAILED", "ERROR", "SUCCESS"}:
        response = _post(
            base + "/parse/async", key, "-F", f'file=@"{pdf.as_posix()}";type=application/pdf',
            "-F", "output_formats=json", "-F", "output_formats=markdown",
            "-F", "element_formats[table]=html", "-F", "element_formats[formula]=latex",
            "-F", "feature_config[enable_text_cross_page]=true",
            "-F", "feature_config[enable_table_cross_page]=true",
            "-F", "feature_config[enable_title_level_recognition]=true", timeout=180,
        )
        task_id = (response.get("data") or {}).get("task_id") or response.get("task_id")
        if not isinstance(task_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", task_id):
            raise RuntimeError("OXR did not return a valid task ID.")
        meta = {"doc_id": doc_id, "pdf_sha256": digest, "format": FORMAT, "base": base,
                "task_id": task_id, "status": "SUBMITTED",
                "submitted_at": datetime.now(timezone.utc).isoformat()}
        _save_json(meta_path, meta)

    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        response = _post(base + "/parse/async_check", key, "--form-string", "task_id=" + task_id, timeout=60)
        task = response.get("data") or response
        status = str(task.get("status", "")).upper()
        if status in {"FAILED", "ERROR"}:
            _save_json(meta_path, {**meta, "status": status})
            raise RuntimeError(f"OXR parsing returned {status}.")
        if status == "SUCCESS":
            if sha256(pdf) != digest:
                raise ValueError("The PDF changed while OXR was parsing it.")
            outputs = (task.get("result") or {}).get("outputs") or {}
            blocks = outputs.get("json")
            if isinstance(blocks, str):
                blocks = json.loads(blocks)
            if not isinstance(blocks, dict) or not isinstance(blocks.get("pages"), list) or not blocks["pages"]:
                raise RuntimeError("The OXR result contains no structured pages.")
            # Do not persist a credential if an upstream service echoes it.
            if key in json.dumps(response, ensure_ascii=False):
                raise RuntimeError("The OXR result unexpectedly contained the credential.")
            _save_json(out / "response.json", response)
            _save_json(out / "blocks.json", blocks)
            _save_text(out / "document.md", outputs.get("markdown") or "")
            _save_json(meta_path, {**meta, "status": status, "pages": len(blocks["pages"]),
                                  "finished_at": datetime.now(timezone.utc).isoformat()})
            return out
        time.sleep(min(poll, max(0, deadline - time.monotonic())))
    raise TimeoutError("OXR parsing did not finish within the timeout; the task can be resumed.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pdf", type=Path, required=True)
    ap.add_argument("--doc-id", required=True)
    ap.add_argument("--out-root", type=Path, default=OUT)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--poll", type=int, default=4)
    a = ap.parse_args()
    try:
        out = parse_pdf(a.pdf, a.doc_id, out_root=a.out_root, timeout=a.timeout, poll=a.poll)
    except (ValueError, OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        raise SystemExit(str(error)) from None
    print(out)


if __name__ == "__main__":
    main()
