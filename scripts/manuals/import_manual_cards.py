"""Import manual keyword sections into PostgreSQL as manual_section cards (W6 test).

Cards land in the same tables as the paper cards, so the existing card vector route and the
cross-encoder rank them without a second retrieval stack:

  originals  one row per manual (doc_id manual_<software>_<version>, path = HTML directory)
  cards      card_type='manual_section'; card_id = the citation-safe section id
             payload keeps keyword, section path, source URL + anchor, default value/unit,
             type, page checksum and licence

The text stored in cards.text is the verbatim section text; keyword and path are only added
when building the embedding (scripts/db/index_cards.py).

Usage:
    .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/import_manual_cards.py \
        文献库/软件手册/cp2k/2023.1 文献库/软件手册/vasp/wiki
"""
import json
import sys
from datetime import date
from pathlib import Path

import psycopg2
from psycopg2.extras import Json, execute_values

ROOT = Path(".")


def db_url():
    for line in (ROOT / "step4/.env.db.local").read_text(encoding="utf-8").splitlines():
        if line.startswith("DATABASE_URL="):
            return line.split("=", 1)[1].strip()
    raise SystemExit("DATABASE_URL missing in step4/.env.db.local")


def doc_id_for(meta):
    return "manual_%s_%s" % (meta["software"].lower(),
                             str(meta["version"]).replace(".", "_"))


def discover(args):
    """Accept directories, a parent directory, or shell globs (PowerShell does not expand)."""
    import glob
    dirs = []
    for arg in args:
        if any(ch in arg for ch in "*?["):
            dirs.extend(Path(x) for x in glob.glob(arg))
            continue
        p = Path(arg)
        if (p / "meta.json").is_file() and (p / "sections.jsonl").is_file():
            dirs.append(p)
        elif p.is_dir():
            # 文献库/软件手册/<software>/<version>/ ; recurse so a parent directory works
            dirs.extend(d.parent for d in sorted(p.rglob("meta.json"))
                        if (d.parent / "sections.jsonl").is_file())
    return dirs


def main():
    dirs = discover(sys.argv[1:])
    if not dirs:
        raise SystemExit("no manual directories found (need meta.json + sections.jsonl)")
    conn = psycopg2.connect(db_url())
    cur = conn.cursor()
    # the original CHECK constraint predates this card type
    cur.execute("""SELECT conname FROM pg_constraint
                   WHERE conrelid='cards'::regclass AND contype='c'
                     AND pg_get_constraintdef(oid) LIKE '%card_type%'""")
    names = [r[0] for r in cur.fetchall()]
    for n in names:
        cur.execute("ALTER TABLE cards DROP CONSTRAINT %s" % n)
    cur.execute("""ALTER TABLE cards ADD CONSTRAINT cards_card_type_check
                   CHECK (card_type IN ('table_row','formula','method_paragraph','manual_section'))""")

    originals, cards = [], []
    for d in dirs:
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        doc_id = doc_id_for(meta)
        title = "%s %s manual" % (meta["software"], meta["version"])
        originals.append((doc_id, str(d), None, meta.get("base_url"),
                          date.fromisoformat(meta["fetched_at"][:10]), meta.get("licence")))
        sections = [json.loads(l) for l in (d / "sections.jsonl").open(encoding="utf-8")
                    if l.strip()]
        for s in sections:
            payload = {
                "keyword": s["keyword"], "section_path": s.get("section_path"),
                "source_url": s["source_url"], "anchor": s.get("anchor"),
                "default_value": s.get("default_value"), "default_unit": s.get("default_unit"),
                "value_type": s.get("value_type"), "software": s["software"],
                "version": s["version"], "page_id": s["page_id"],
                "sha256_page": s.get("sha256_page"), "licence": s.get("licence"),
                "segment_ids_on_page": [s["cite_id"]], "manual_title": title,
                "alt_keywords": s.get("alt_keywords") or [],
            }
            cards.append((s["cite_id"], doc_id, "manual_section", s["text"], Json(payload),
                          s.get("page"), s.get("bbox"),
                          "fetched_verbatim_pending_project_review", "not_reviewed"))
        print("%s: %d sections" % (title, len(sections)))

    execute_values(cur, """INSERT INTO originals(doc_id,path,sha256,source_url,fetched_at,licence)
                           VALUES %s ON CONFLICT (doc_id) DO UPDATE
                           SET path=EXCLUDED.path, source_url=EXCLUDED.source_url,
                               fetched_at=EXCLUDED.fetched_at, licence=EXCLUDED.licence""",
                   originals, page_size=50)
    execute_values(cur, """INSERT INTO cards(card_id,doc_id,card_type,text,payload,page,bbox,
                                             review_status,card_review)
                           VALUES %s ON CONFLICT (card_id) DO UPDATE
                           SET text=EXCLUDED.text, payload=EXCLUDED.payload,
                               review_status=EXCLUDED.review_status""", cards, page_size=100)
    conn.commit()
    cur.execute("SELECT card_type, count(*) FROM cards GROUP BY card_type ORDER BY 1")
    for r in cur.fetchall():
        print("  %-18s %d" % r)
    cur.close()
    conn.close()
    print("imported %d manual cards" % len(cards))


if __name__ == "__main__":
    main()
