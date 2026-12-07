"""Fetch software-manual pages as raw HTML originals (plan W6, test batch).

One manifest describes one software version:

    {
      "software": "CP2K",
      "version": "2023.1",
      "base_url": "https://manual.cp2k.org/cp2k-2023_1-branch/",
      "source": "CP2K input reference, branch cp2k-2023_1",
      "licence": "not stated on the pages; manual ships with CP2K (GPLv2)",
      "terms_url": "https://www.cp2k.org/",
      "pages": [{"page_id": "SCF", "url": "...", "note": "SCF section incl. OT/DIIS"}]
    }

Output is written next to the manifest:

    pages/<page_id>.html   raw bytes exactly as served, never edited
    index.json             per page: url, final_url, status, bytes, sha256, title
    sha256.txt             "<sha256>  pages/<page_id>.html"
    meta.json              software, version, licence, fetched_at, tool, counts

Nothing is converted to text here: section/card extraction is a later stage and must be
able to fall back to the untouched original.

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/fetch_manuals.py \
        文献库/软件手册/cp2k/2023.1/manifest.json [more manifests] [--force]
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

UA = ("compchem-rag-manual-fetcher/0.1 (research corpus; contact: project maintainer)")
SLEEP_S = 1.0
RETRIES = 3
SAFE_ID = re.compile(r"^[A-Za-z0-9_.-]+$")
CURL = os.environ.get("CURL", "curl")


def http_get(url):
    """Fetch with curl.

    Python's own TLS stack fails against these hosts from this network (handshake reset,
    urllib errno 2), while curl succeeds; the project already uses curl for such downloads.
    """
    last = None
    for attempt in range(RETRIES):
        fd, tmp = tempfile.mkstemp(suffix=".part")
        os.close(fd)
        try:
            out = subprocess.run(
                [CURL, "-sS", "-L", "--max-time", "60", "-A", UA,
                 "-H", "Accept: text/html,application/xhtml+xml,*/*;q=0.8",
                 "-o", tmp, "-w", "%{http_code}\\t%{url_effective}\\t%{content_type}", url],
                capture_output=True, text=True, timeout=120)
            if out.returncode != 0:
                last = out.stderr.strip() or "curl exit %d" % out.returncode
            else:
                status_s, final_url, ctype = (out.stdout.strip().split("\t") + ["", ""])[:3]
                status = int(status_s or 0)
                raw = Path(tmp).read_bytes()
                if status == 200:
                    return status, final_url, ctype, raw
                if 400 <= status < 500 and status != 429:
                    return status, final_url, ctype, raw
                last = "http %s" % status
        finally:
            try:
                os.unlink(tmp)
            except OSError:
                pass
        time.sleep(2 * (attempt + 1))
    raise SystemExit("fetch failed for %s: %s" % (url, last))


def html_title(raw):
    m = re.search(rb"<title[^>]*>(.*?)</title>", raw, re.S | re.I)
    if not m:
        return ""
    text = m.group(1).decode("utf-8", "replace")
    return " ".join(re.sub(r"<[^>]+>", " ", text).split())


def fetch_manifest(manifest_path, force=False):
    mp = Path(manifest_path)
    man = json.loads(mp.read_text(encoding="utf-8"))
    out_dir = mp.parent
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    if not man.get("software") or not man.get("version"):
        raise SystemExit("%s: software/version missing" % mp)
    if not man.get("pages"):
        raise SystemExit("%s: no pages listed" % mp)

    fetched_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entries = []
    for i, page in enumerate(man["pages"]):
        pid, url = page["page_id"], page["url"]
        if not SAFE_ID.match(pid):
            raise SystemExit("%s: unsafe page_id %r" % (mp, pid))
        target = pages_dir / (pid + ".html")
        entry = {"page_id": pid, "url": url, "note": page.get("note", "")}
        if target.is_file() and not force:
            raw = target.read_bytes()
            entry.update(status="kept", final_url=url, bytes=len(raw),
                         sha256=hashlib.sha256(raw).hexdigest(), title=html_title(raw))
            print("keep  %-12s %8d B" % (pid, len(raw)))
            entries.append(entry)
            continue
        status, final_url, ctype, raw = http_get(url)
        entry.update(status=status, final_url=final_url,
                     content_type=ctype, bytes=len(raw))
        if status == 200 and raw:
            target.write_bytes(raw)
            entry.update(sha256=hashlib.sha256(raw).hexdigest(), title=html_title(raw))
            print("fetch %-12s %8d B  %s" % (pid, len(raw), entry["title"][:60]))
        else:
            entry["error"] = "http_%s_or_empty" % status
            print("FAIL  %-12s http %s" % (pid, status))
        entries.append(entry)
        if i + 1 < len(man["pages"]):
            time.sleep(SLEEP_S)

    index = {"software": man["software"], "version": man["version"],
             "base_url": man.get("base_url"), "fetched_at": fetched_at, "pages": entries}
    (out_dir / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n",
                                        encoding="utf-8")
    lines = ["%s  pages/%s.html" % (e["sha256"], e["page_id"])
             for e in entries if e.get("sha256")]
    (out_dir / "sha256.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    meta = {k: man.get(k) for k in ("software", "version", "base_url", "source",
                                    "licence", "terms_url")}
    meta.update({"fetched_at": fetched_at, "n_pages_requested": len(entries),
                 "n_pages_ok": sum(1 for e in entries if e.get("sha256")),
                 "fetcher": "scripts/manuals/fetch_manuals.py", "user_agent": UA})
    (out_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n",
                                       encoding="utf-8")
    missing = [e["page_id"] for e in entries if not e.get("sha256")]
    print("%s %s: %d/%d ok -> %s" % (man["software"], man["version"],
                                     meta["n_pages_ok"], len(entries), out_dir))
    if missing:
        print("  failed: %s" % ", ".join(missing))
    return meta["n_pages_ok"], len(entries)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifests", nargs="+")
    ap.add_argument("--force", action="store_true", help="re-download pages already on disk")
    a = ap.parse_args()
    ok = total = 0
    for m in a.manifests:
        o, t = fetch_manifest(m, a.force)
        ok += o
        total += t
    print("total %d/%d" % (ok, total))
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
