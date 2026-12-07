"""Offline, conservative PDF corpus preparation. Run with python -I.

Only selection.csv-listed PDFs enter the corpus. Source files are read-only.
An output directory must not exist: each run is a separate, inspectable snapshot.
"""
import argparse
import csv
import hashlib
import json
import math
import platform
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pymupdf

VERSION = "step1-1.0"
LIGATURES = str.maketrans({"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"})
SECTION_RE = re.compile(
    r"^(?:(?:[IVX]+|\d+(?:\.\d+)*)[.\s]+)?"
    r"(abstract|introduction|results(?: and discussion)?|discussion|conclusions?|"
    r"methods|materials and methods|computational (?:details|methods)|"
    r"simulation details|molecular simulations|molecular dynamics simulations|"
    r"ML-MD Computational details|DFT calculation conditions|"
    r"data availability|code availability|references|supplementary references|"
    r"acknowledg(?:e)?ments?|author contributions|competing interests|"
    r"additional information|supplementary (?:materials|methods|tables|figures))\.?$", re.I)
BACK_MATTER = {"references", "supplementary references", "acknowledgement", "acknowledgments",
               "acknowledgements", "author contributions", "competing interests", "additional information"}
SOFTWARE = {
    "VASP": r"\bVASP\b|Vienna ab initio simulation package",
    "CP2K": r"\bCP2K\b", "Quantum ESPRESSO": r"Quantum[\s-]*ESPRESSO",
    "Gaussian": r"\bGaussian\s+(?:09|16|03|98)\b",
    "GROMACS": r"\bGROMACS\b", "LAMMPS": r"\bLAMMPS\b", "PLUMED": r"\bPLUMED\b",
    "AMBER": r"\bAMBER\b", "CHARMM": r"\bCHARMM\b", "NAMD": r"\bNAMD\b",
    "OpenMolcas": r"\bOpenMolcas\b", "Molcas": r"\bMOLCAS\b", "FHI-aims": r"\bFHI[- ]aims\b",
    "GPAW": r"\bGPAW\b", "ASE": r"\bASE\b|Atomic Simulation Environment",
    "DeePMD": r"\bDeePMD(?:-kit)?\b", "Psi4": r"\bPsi4\b", "Wannier90": r"\bWannier90\b",
    "Multiwfn": r"\bMultiwfn\b", "AiiDA": r"\bAiiDA\b", "Phonopy": r"\bPhonopy\b",
    "FLARE": r"\bFLARE\b", "i-PI": r"\bi-PI\b", "librascal": r"\blibrascal\b",
    "TenSOAP": r"\bTenSOAP\b", "ioChem-BD": r"\bioChem-BD\b", "Martini": r"\bMartini\b",
}


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def csv_safe(value):
    if isinstance(value, (dict, list)):
        value = json.dumps(value, ensure_ascii=False)
    value = "" if value is None else str(value)
    return "'" + value if value.startswith(("=", "+", "-", "@", "\t", "\r")) else value


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: csv_safe(row.get(k)) for k in fields})


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for part in iter(lambda: f.read(1024 * 1024), b""):
            h.update(part)
    return h.hexdigest()


def doc_id_for(doi):
    return "doc_" + hashlib.sha256(doi.strip().lower().encode("utf-8")).hexdigest()[:12]


def clean_text(raw):
    # Keep line breaks and hyphens: ambiguous dehyphenation can alter chemical names.
    text = raw.translate(LIGATURES).replace(" ", " ")
    text = "\n".join(line.rstrip() for line in text.split("\n")).strip()
    edits = []
    if text != raw.strip():
        edits.append("ligatures_nbsp_trailing_whitespace")
    return text, edits


def margin_key(text):
    return re.sub(r"\s+", " ", re.sub(r"\d+", "#", text)).strip().lower()


def is_margin(block, width, height):
    x0, y0, x1, y1 = block["bbox"]
    return y1 < height * .055 or y0 > height * .94 or x1 < width * .045


def extraction_flags(text, lines):
    flags = []
    if any(ord(c) < 32 and c not in "\n\r\t" for c in text) or "�" in text:
        flags.append("unmapped_glyph_or_control")
    if re.search(r"[A-Za-z]-\n[a-z]", text):
        flags.append("ambiguous_line_end_hyphen")
    nonempty = [s.strip() for s in text.splitlines() if s.strip()]
    if len(nonempty) >= 5 and sum(len(s) <= 10 for s in nonempty) / len(nonempty) > .5:
        flags.append("fragmented_formula_table_or_figure")
    if any(abs(line["dir"][1]) > .1 for line in lines):
        flags.append("rotated_text")
    return flags


def layout_blocks(page):
    data = page.get_text("dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)
    blocks = []
    for b in data["blocks"]:
        if b["type"] != 0:
            continue
        lines = []
        for line in b["lines"]:
            spans = [{k: s[k] for k in ("text", "bbox", "size", "font", "flags", "origin")} for s in line["spans"]]
            lines.append({"bbox": line["bbox"], "dir": line["dir"], "spans": spans,
                          "text": "".join(s["text"] for s in spans)})
        raw = "\n".join(line["text"] for line in lines)
        blocks.append({"source_block_index": b["number"], "bbox": b["bbox"], "lines": lines, "raw_text": raw})
    return blocks


def reading_order(blocks, width):
    # Wide blocks divide the page into bands; read left then right within each band.
    mid = width / 2
    left = [b for b in blocks if b["bbox"][2] <= mid + 4]
    right = [b for b in blocks if b["bbox"][0] >= mid - 4]
    two_col = (sum(len(b["raw_text"]) for b in left) > 250 and
               sum(len(b["raw_text"]) for b in right) > 250)
    if not two_col:
        return sorted(blocks, key=lambda b: (b["bbox"][1], b["bbox"][0])), "single_column_or_native_bands"
    wide = [b for b in blocks if b["bbox"][0] < mid - 4 and b["bbox"][2] > mid + 4]
    wide.sort(key=lambda b: b["bbox"][1])
    narrow = [b for b in blocks if b not in wide]
    ordered = []
    for band in wide:
        before = [b for b in narrow if (b["bbox"][1] + b["bbox"][3]) / 2 < band["bbox"][1]]
        narrow = [b for b in narrow if b not in before]
        ordered.extend(sorted(before, key=lambda b: (b["bbox"][0] >= mid - 4, b["bbox"][1], b["bbox"][0])))
        ordered.append(band)
    ordered.extend(sorted(narrow, key=lambda b: (b["bbox"][0] >= mid - 4, b["bbox"][1], b["bbox"][0])))
    return ordered, "two_column_band_heuristic"


def section_heading(block):
    lines = [line for line in block["lines"] if line["text"].strip()]
    if not lines:
        return None
    text = lines[0]["text"].translate(LIGATURES).strip()
    if SECTION_RE.fullmatch(text):
        return text.rstrip(".")
    if text.rstrip(".").isdigit() and len(lines) > 1 and SECTION_RE.fullmatch(lines[1]["text"].strip()):
        return text + " " + lines[1]["text"].strip()
    # Conservatively recognise a short bold heading, not a full bold caption/paragraph.
    spans = [s for s in lines[0]["spans"] if s["text"].strip()]
    if (3 < len(text) <= 90 and spans and all(s["flags"] & 16 for s in spans)
            and not re.match(r"^(?:Fig|Table|Supplementary Table)\b", text, re.I)
            and not re.search(r"[,;=]", text) and not text.endswith(".")):
        return text
    return None


def printed_candidates(blocks, width, height):
    found = []
    for b in blocks:
        if not is_margin(b, width, height):
            continue
        for line in b["lines"]:
            value = line["text"].strip()
            if re.fullmatch(r"(?:S)?\d{1,5}(?:-\d{1,3})?", value):
                found.append({"text": value, "bbox": line["bbox"], "status": "candidate_not_verified"})
    return found


def overlap_fraction(box, area):
    a, b = pymupdf.Rect(box), pymupdf.Rect(area)
    intersection = a & b
    return max(0, intersection.width) * max(0, intersection.height) / max(a.width * a.height, 1)


def table_candidates(page):
    try:
        finder = page.find_tables(strategy="lines_strict")
        tables = [{"bbox": list(t.bbox), "rows": t.extract(), "row_count": t.row_count,
                   "column_count": t.col_count, "status": "unverified_detection"} for t in finder.tables]
        return tables, None
    except Exception as exc:
        return [], f"{type(exc).__name__}: {exc}"


def process_pdf(path, doc_id, out, override, review_pages):
    page_records, segments, removals, tables, issues, software_mentions = [], [], [], [], [], []
    raw_dir = out / "raw" / doc_id
    raw_dir.mkdir(parents=True)
    document = pymupdf.open(path)
    try:
        if document.needs_pass:
            raise ValueError("PDF needs a password; extraction skipped")
        all_blocks = [layout_blocks(page) for page in document]
        repeated = Counter()
        for page, blocks in zip(document, all_blocks):
            repeated.update(set(margin_key(b["raw_text"]) for b in blocks
                                if is_margin(b, page.rect.width, page.rect.height)))
        repeat_threshold = max(3, math.ceil(len(document) * .3))
        section, in_references, component = None, False, "article"
        clean_parts, clean_offset = [], 0
        embedded_start = override.get("embedded_supplement_start_page")
        cover_pages = override.get("cover_pages", [])
        for page_idx, (page, blocks) in enumerate(zip(document, all_blocks)):
            page_no = page_idx + 1
            if embedded_start and page_no == embedded_start:
                component, section, in_references = "embedded_supplement", None, False
            page_component = "repository_cover" if page_no in cover_pages else component
            width, height = page.rect.width, page.rect.height
            raw_page = page.get_text("text", sort=False)
            (raw_dir / f"page-{page_no:03d}.txt").write_text(raw_page, encoding="utf-8")
            write_json(raw_dir / f"page-{page_no:03d}.layout.json", {"width": width, "height": height, "blocks": blocks})
            detected, table_error = table_candidates(page)
            if table_error:
                issues.append({"doc_id": doc_id, "pdf_page": page_no, "type": "table_detection_error", "detail": table_error})
            for i, table in enumerate(detected):
                tables.append({"doc_id": doc_id, "pdf_page": page_no, "table_id": f"{doc_id}:p{page_no:03d}:t{i:02d}", **table})
            kept = []
            for b in blocks:
                text = b["raw_text"].strip()
                key = margin_key(text)
                reason = None
                if is_margin(b, width, height):
                    if re.fullmatch(r"(?:S)?\d{1,5}(?:-\d{1,3})?", text):
                        reason = "margin_page_number"
                    elif re.fullmatch(r"[\d():,;\s]+", text):
                        reason = "publisher_margin_artifact"
                    elif repeated[key] >= repeat_threshold:
                        reason = "repeated_margin_block"
                if reason:
                    removals.append({"doc_id": doc_id, "pdf_page": page_no, "reason": reason, "bbox": b["bbox"],
                                     "source_block_index": b["source_block_index"], "raw_text": b["raw_text"]})
                else:
                    kept.append(b)
            ordered, layout = reading_order(kept, width)
            page_flags = []
            if len(raw_page.strip()) < 100:
                page_flags.append("low_text_page_check_image_or_scan")
            if detected:
                page_flags.append("table_candidates_need_visual_review")
            if "two_column" in layout:
                page_flags.append("heuristic_reading_order_not_human_verified")
            if "�" in raw_page or any(ord(c) < 32 and c not in "\n\r\t" for c in raw_page):
                page_flags.append("unmapped_glyph_or_control")
            page_start = clean_offset
            for order, block in enumerate(ordered):
                text, transformations = clean_text(block["raw_text"])
                if not text:
                    continue
                heading = section_heading(block)
                if heading and page_component != "repository_cover":
                    section = heading
                    canonical = re.sub(r"^(?:[IVX]+|\d+(?:\.\d+)*)[.\s]+", "", heading).lower()
                    if canonical in {"references", "supplementary references"}:
                        in_references = True
                    elif canonical in BACK_MATTER or canonical in {"data availability", "code availability"}:
                        in_references = False
                flags = extraction_flags(text, block["lines"])
                table_ids = [t["table_id"] for t in tables if t["pdf_page"] == page_no and overlap_fraction(block["bbox"], t["bbox"]) > .25]
                if table_ids:
                    flags.append("overlaps_unverified_table")
                canonical = re.sub(r"^(?:[IVX]+|\d+(?:\.\d+)*)[.\s]+", "", section or "").lower()
                role = "body_candidate"
                if page_component == "repository_cover":
                    role = "repository_cover"
                elif in_references:
                    role = "references_candidate"
                elif canonical in BACK_MATTER:
                    role = "back_matter_candidate"
                elif re.match(r"^(?:Fig(?:ure)?\.?\s*\d|Table\s*\d|Supplementary (?:Fig|Table))", text, re.I):
                    role = "caption_candidate"
                elif table_ids:
                    role = "table_candidate"
                sid = f"{doc_id}:p{page_no:03d}:b{block['source_block_index']:03d}"
                seg = {"segment_id": sid, "doc_id": doc_id, "pdf_page": page_no, "pdf_page_index": page_idx,
                       "source_block_index": block["source_block_index"], "bbox": block["bbox"], "reading_order": order,
                       "component": page_component, "section_path": [section] if section else [],
                       "section_status": "heuristic_not_verified" if section else "unknown",
                       "content_role": role, "raw_text": block["raw_text"], "text": text,
                       "clean_char_start": clean_offset, "clean_char_end": clean_offset + len(text),
                       "transformations": transformations, "quality_flags": flags, "table_ids": table_ids,
                       "human_review_status": "pending",
                       "index_eligibility": "hold" if role in {"repository_cover", "references_candidate", "back_matter_candidate", "table_candidate"}
                       or any(f in flags for f in ("unmapped_glyph_or_control", "fragmented_formula_table_or_figure", "rotated_text", "overlaps_unverified_table"))
                       else "candidate_not_approved"}
                segments.append(seg)
                clean_parts.append(text + "\n\n")
                clean_offset += len(text) + 2
                for name, pattern in SOFTWARE.items():
                    match = re.search(pattern, text, re.I)
                    if match:
                        software_mentions.append({"doc_id": doc_id, "software_or_resource": name, "segment_id": sid,
                                                  "pdf_page": page_no, "content_role": role,
                                                  "quote": text[max(0, match.start()-100):match.end()+200],
                                                  "status": "mention_only_not_proof_of_use", "version": None})
                for flag in flags:
                    issues.append({"doc_id": doc_id, "pdf_page": page_no, "segment_id": sid, "type": flag,
                                   "detail": "Retained in raw/layout; review before use as scientific evidence."})
            if page_no in review_pages:
                image_path = out / "review_images" / f"{doc_id}-p{page_no:03d}.png"
                image_path.parent.mkdir(parents=True, exist_ok=True)
                page.get_pixmap(dpi=120).save(image_path)
            page_records.append({"doc_id": doc_id, "pdf_page": page_no, "pdf_page_index": page_idx,
                                 "pdf_metadata_page_label": page.get_label() or None,
                                 "printed_page_candidates": printed_candidates(blocks, width, height),
                                 "component": page_component, "width": width, "height": height,
                                 "clean_char_start": page_start, "clean_char_end": clean_offset,
                                 "layout_method": layout, "quality_flags": page_flags,
                                 "raw_text_file": f"raw/{doc_id}/page-{page_no:03d}.txt",
                                 "raw_layout_file": f"raw/{doc_id}/page-{page_no:03d}.layout.json"})
            for flag in page_flags:
                issues.append({"doc_id": doc_id, "pdf_page": page_no, "type": flag, "detail": "Page-level automated warning; not a confirmed error."})
        clean = "".join(clean_parts)
        doc_dir = out / "documents" / doc_id
        doc_dir.mkdir(parents=True)
        # Explicit newlines keep character offsets consistent on Windows.
        with (doc_dir / "clean.txt").open("w", encoding="utf-8", newline="\n") as f:
            f.write(clean)
        write_jsonl(doc_dir / "segments.jsonl", segments)
        write_jsonl(doc_dir / "pages.jsonl", page_records)
        write_jsonl(doc_dir / "tables.jsonl", tables)
        md = [f"# {doc_id}\n", "> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。\n"]
        for p in page_records:
            md.append(f"\n## PDF第{p['pdf_page']}页 · {p['component']}\n")
            for seg in segments:
                if seg["pdf_page"] == p["pdf_page"]:
                    md.append(f"\n<!-- {seg['segment_id']} | {seg['content_role']} | {seg['index_eligibility']} -->\n")
                    md.append(seg["text"] + "\n")
        (doc_dir / "review.md").write_text("\n".join(md), encoding="utf-8")
        return {"page_count": len(document), "raw_chars": sum(len((raw_dir / f"page-{i+1:03d}.txt").read_text(encoding="utf-8")) for i in range(len(document))),
                "clean_chars": len(clean), "segment_count": len(segments), "table_candidate_count": len(tables),
                "held_segments": sum(s["index_eligibility"] == "hold" for s in segments),
                "candidate_segments": sum(s["index_eligibility"] == "candidate_not_approved" for s in segments),
                "warning_counts": dict(Counter(i["type"] for i in issues)), "status": "parsed_pending_review"}, issues, removals, software_mentions
    finally:
        document.close()


def prepare(root, out, config, pilot_only=False):
    library = root / "文献库"
    with (library / "selection.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len({r["doi"].lower() for r in rows}) != len(rows):
        raise ValueError("Duplicate DOI in selection.csv; resolve before processing")
    if pilot_only:
        rows = [r for r in rows if r["doi"].lower() in config["pilots"]]
    # Validate the allowlist before creating outputs; never follow CSV paths outside the library.
    paths = []
    for row in rows:
        folder = (library / row["category"] / row["folder"]).resolve()
        if library.resolve() not in folder.parents:
            raise ValueError(f"Path escapes library: {folder}")
        paths.append(folder)
    out.mkdir(parents=True, exist_ok=False)
    timestamp = datetime.now(timezone.utc).isoformat()
    documents, assets, gaps, issues, removals, mentions = [], [], [], [], [], []
    seen_hashes = defaultdict(list)
    for n, (row, folder) in enumerate(zip(rows, paths), 1):
        doi = row["doi"].strip().lower()
        did = doc_id_for(doi)
        pdf = folder / "paper.pdf"
        meta_path = folder / "meta.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
        upstream = meta.get("row", {})
        check_path = folder / "INPUT_CHECK.json"
        upstream_check = json.loads(check_path.read_text(encoding="utf-8")) if check_path.is_file() else {}
        override = config.get("document_overrides", {}).get(doi, {})
        entry = {"doc_id": did, "doi": doi, "title": row["title"], "authors_as_provided": row["authors"],
                 "authors_status": "upstream_abbreviated_not_complete", "year": int(row["year"]),
                 "journal": row["journal"], "document_type": "research_paper", "source_url": "https://doi.org/" + doi,
                 "source_path": pdf.relative_to(root).as_posix(), "category_as_provided": row["category"],
                 "tasks_as_provided": [s.strip() for s in upstream.get("tasks", "").split(";") if s.strip()],
                 "software_as_provided": [s.strip() for s in row["software"].split(";") if s.strip()],
                 "software_versions": {}, "label_source": "selection.csv + meta.json; inherited, unverified",
                 "label_review_status": "pending", "license_status": "unverified_do_not_assume_redistribution",
                 "downloaded_at": None, "inventoried_at": timestamp,
                 "pilot": doi in config["pilots"], "page_structure_override": override,
                 "upstream_data_file_count_not_local": meta.get("download", {}).get("data_files"),
                 "upstream_input_check_verdict_not_local": upstream_check.get("verdict"),
                 "metadata_sources": [p.relative_to(root).as_posix() for p in (meta_path, check_path) if p.is_file()]}
        local_extra = sorted(p.relative_to(root).as_posix() for p in folder.rglob("*") if p.is_file() and p.name not in {"paper.pdf", "meta.json", "INPUT_CHECK.json", ".DS_Store"})
        entry["local_extra_assets"] = local_extra
        for original in (pdf, meta_path, check_path):
            if original.is_file():
                digest = sha256(original)
                assets.append({"doc_id": did, "path": original.relative_to(root).as_posix(), "bytes": original.stat().st_size,
                               "sha256": digest, "role": "article_pdf" if original == pdf else "upstream_metadata_not_evidence"})
                if original == pdf:
                    entry["sha256"] = digest
                    seen_hashes[digest].append(did)
        embedded = override.get("embedded_supplement_start_page")
        entry["supplement_status"] = "embedded_range_identified_separate_files_not_local" if embedded else "separate_files_not_local_completeness_unverified"
        gaps.extend([
            {"doc_id": did, "doi": doi, "kind": "supplement", "status": entry["supplement_status"],
             "detail": f"内嵌SI从PDF第{embedded}页开始；独立si/仍待同步并核查完整性。" if embedded else "资料包README称si/留在NAS；需同步并核查，不能仅凭链接视为已获得。",
             "source_hints": upstream.get("si_nonpdf_files", "") or upstream.get("acs_si_components", "")},
            {"doc_id": did, "doi": doi, "kind": "calculation_data", "status": "not_locally_verified",
             "detail": "INPUT_CHECK和download计数来自上游资料包，不证明本地存在输入/输出。",
             "source_hints": upstream.get("datasets", "") + " | " + upstream.get("repo_links", "")},
            {"doc_id": did, "doi": doi, "kind": "software_version_and_license", "status": "review_needed",
             "detail": "版本、实际使用的软件及资料再分发权限需要证据核验。", "source_hints": upstream.get("url", "")},
        ])
        try:
            stats, doc_issues, doc_removals, doc_mentions = process_pdf(pdf, did, out, override, config["pilots"].get(doi, {}).get("review_pages", []))
            entry.update(stats)
            issues.extend(doc_issues)
            removals.extend(doc_removals)
            mentions.extend(doc_mentions)
        except Exception as exc:
            entry["status"] = "failed"
            entry["error"] = f"{type(exc).__name__}: {exc}"
            issues.append({"doc_id": did, "type": "document_failed", "detail": entry["error"]})
        documents.append(entry)
        print(f"[{n}/{len(rows)}] {doi}: {entry['status']} ({entry.get('page_count', 0)} pages)", flush=True)
    duplicates = [{"sha256": h, "doc_ids": ids} for h, ids in seen_hashes.items() if len(ids) > 1]
    write_jsonl(out / "manifest.jsonl", documents)
    write_csv(out / "manifest.csv", documents, ["doc_id", "title", "doi", "year", "journal", "authors_as_provided", "source_path", "category_as_provided", "tasks_as_provided", "software_as_provided", "software_versions", "page_count", "segment_count", "held_segments", "pilot", "supplement_status", "status", "sha256"])
    write_csv(out / "source_assets.csv", assets, ["doc_id", "path", "role", "bytes", "sha256"])
    write_csv(out / "missing_resources.csv", gaps, ["doc_id", "doi", "kind", "status", "detail", "source_hints"])
    write_json(out / "duplicates.json", duplicates)
    write_jsonl(out / "quality_issues.jsonl", issues)
    write_jsonl(out / "cleaning_log.jsonl", removals)
    write_jsonl(out / "software_mentions.jsonl", mentions)
    excluded = [p for p in root.glob("*.pdf")]
    write_json(out / "excluded_root_documents.json", [{"path": p.relative_to(root).as_posix(), "sha256": sha256(p), "reason": "not_in_selection_allowlist_project_or_benchmark_reference"} for p in excluded])
    unchanged = all(sha256(root / a["path"]) == a["sha256"] for a in assets)
    report = {"pipeline_version": VERSION, "created_at": timestamp, "python": platform.python_version(),
              "pymupdf": pymupdf.VersionBind, "source_root": str(root), "selection_sha256": sha256(library / "selection.csv"),
              "script_sha256": sha256(Path(__file__)), "config": config, "pilot_only": pilot_only,
              "document_count": len(documents), "parsed_count": sum(d["status"] != "failed" for d in documents),
              "page_count": sum(d.get("page_count", 0) for d in documents),
              "segment_count": sum(d.get("segment_count", 0) for d in documents),
              "held_segment_count": sum(d.get("held_segments", 0) for d in documents),
              "warning_counts": dict(Counter(i["type"] for i in issues)),
              "duplicate_pdf_groups": len(duplicates), "original_assets_unchanged": unchanged,
              "external_api_calls": 0, "human_review_completed": False, "step1_acceptance": "pending_review_and_missing_resources"}
    write_json(out / "run_summary.json", report)
    return report


def validate(root, out):
    docs = [json.loads(line) for line in (out / "manifest.jsonl").read_text(encoding="utf-8").splitlines()]
    total, errors = 0, []
    for doc in docs:
        did = doc["doc_id"]
        if doc["status"] == "failed":
            errors.append(f"{did}: extraction failed")
            continue
        if sha256(root / doc["source_path"]) != doc["sha256"]:
            errors.append(f"{did}: source checksum changed")
        clean = (out / "documents" / did / "clean.txt").read_text(encoding="utf-8")
        pages = [json.loads(x) for x in (out / "documents" / did / "pages.jsonl").read_text(encoding="utf-8").splitlines()]
        segments = [json.loads(x) for x in (out / "documents" / did / "segments.jsonl").read_text(encoding="utf-8").splitlines()]
        ids = set()
        for page in pages:
            layout = json.loads((out / page["raw_layout_file"]).read_text(encoding="utf-8"))
            by_index = {b["source_block_index"]: b for b in layout["blocks"]}
            for seg in (s for s in segments if s["pdf_page"] == page["pdf_page"]):
                total += 1
                sid = seg["segment_id"]
                if sid in ids or clean[seg["clean_char_start"]:seg["clean_char_end"]] != seg["text"]:
                    errors.append(f"{sid}: ID or offset mismatch")
                ids.add(sid)
                original = by_index.get(seg["source_block_index"])
                if not original or original["raw_text"] != seg["raw_text"] or original["bbox"] != seg["bbox"]:
                    errors.append(f"{sid}: source layout mismatch")
        if len(pages) != doc["page_count"] or len(segments) != doc["segment_count"]:
            errors.append(f"{did}: count mismatch")
    result = {"documents_checked": len(docs), "segments_checked": total, "errors": errors,
              "passed": not errors, "scope": "checksums + IDs + text offsets + page/block/bbox mapping; NOT scientific accuracy"}
    write_json(out / "validation.json", result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--pilot-only", action="store_true")
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    root, out = args.root.resolve(), args.output.resolve()
    if out == root or root / "文献库" == out or root / "文献库" in out.parents:
        parser.error("Output must not be the project root or inside the original corpus")
    if args.validate_only:
        result = validate(root, out)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["passed"] else 1
    if not args.config:
        parser.error("--config is required for extraction")
    config = json.loads(args.config.read_text(encoding="utf-8"))
    result = prepare(root, out, config, args.pilot_only)
    check = validate(root, out)
    print(json.dumps({"run": result, "validation": check}, ensure_ascii=False, indent=2))
    return 0 if check["passed"] and result["original_assets_unchanged"] else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
