"""Prepare, publish, inspect and restore document snapshots from the project root."""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from contextlib import closing
from pathlib import Path

import psycopg2

sys.path.insert(0, str(Path(__file__).resolve().parent))
from index_cards import db_url
from snapshot_inputs import build_card_vectors, default_embedding, manual_snapshot, paper_snapshot
from snapshot_store import current_snapshot, migrate, publish


def write_package(path, packages):
    path.parent.mkdir(parents=True, exist_ok=True)
    draft = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as fh:
            draft = Path(fh.name)
            json.dump(packages, fh, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        os.replace(draft, path)
    finally:
        if draft is not None:
            draft.unlink(missing_ok=True)


def previous_versions(conn, packages):
    with conn, conn.cursor() as cur:
        cur.execute("SELECT to_regclass('kb_document_heads')")
        if not cur.fetchone()[0]:
            return []
        return [head for item in packages if (head := current_snapshot(cur, item["doc_id"]))]


def history(conn, doc_id):
    with conn, conn.cursor() as cur:
        cur.execute("SELECT to_regclass('kb_document_heads')")
        if not cur.fetchone()[0]:
            return []
        cur.execute("""SELECT s.snapshot_id,s.doc_id,s.kind,s.action,s.created_at,s.batch_id,
                       s.restored_from, h.snapshot_id=s.snapshot_id,
                       jsonb_array_length(s.state->'cards'), jsonb_array_length(s.state->'chunks')
                       FROM kb_document_snapshots s JOIN kb_document_heads h USING(doc_id)
                       WHERE (%s IS NULL OR s.doc_id=%s) ORDER BY s.snapshot_id DESC""",
                    (doc_id, doc_id))
        columns = ("snapshot_id", "doc_id", "kind", "action", "created_at", "batch_id", "restored_from",
                   "active", "cards", "chunks")
        return [dict(zip(columns, row)) for row in cur.fetchall()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    manual = commands.add_parser("prepare-manual", help="Encode cards into a package without publishing")
    manual.add_argument("directory", type=Path)
    manual.add_argument("--sections", type=Path, help="Path to a separately staged sections.jsonl")
    manual.add_argument("--out", required=True, type=Path)
    paper = commands.add_parser("prepare-paper", help="Package one paper from completed build artifacts")
    paper.add_argument("doc_id")
    paper.add_argument("--kb", type=Path, default=Path("step2/kb_v2"))
    paper.add_argument("--manifest", type=Path, default=Path("step1/corpus_v1/manifest.jsonl"))
    paper.add_argument("--kg", type=Path, default=Path("kg"))
    paper.add_argument("--out", required=True, type=Path)
    update = commands.add_parser("publish", help="Publish prepared packages and retire named documents atomically")
    update.add_argument("packages", type=Path, nargs="*")
    update.add_argument("--retire", action="append", default=[], metavar="DOC_ID")
    inspect = commands.add_parser("history", help="List archived and active revisions")
    inspect.add_argument("doc_id", nargs="?")
    restore = commands.add_parser("restore", help="Restore one or more revisions as a new publication")
    restore.add_argument("snapshot_ids", type=int, nargs="+")
    args = parser.parse_args()

    with closing(psycopg2.connect(db_url(), connect_timeout=5)) as conn:
        if args.command in ("prepare-manual", "prepare-paper"):
            settings = default_embedding()
            if args.command == "prepare-manual":
                item = manual_snapshot(args.directory, args.sections)
            else:
                item = paper_snapshot(args.doc_id, args.kb, args.manifest, args.kg, settings)
            packages = [item]
            build_card_vectors(packages, settings, previous_versions(conn, packages))
            write_package(args.out, packages)
            print(f"Prepared {item['doc_id']} in {args.out}")
        elif args.command == "history":
            print(json.dumps(history(conn, args.doc_id), ensure_ascii=False, indent=2, default=str))
        else:
            migrate(conn)
            if args.command == "publish":
                packages = [item for path in args.packages
                            for item in json.loads(path.read_text(encoding="utf-8"))]
                batch, changes = publish(conn, packages, retire=args.retire)
            else:
                batch, changes = publish(conn, [], restores=args.snapshot_ids)
            print(json.dumps({"batch_id": batch, "changes": changes}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
