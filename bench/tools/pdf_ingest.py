"""本地 PDF 入库和限定文档检索，供 Bench 的模型工具调用。"""
from __future__ import annotations

import argparse
from contextlib import closing, redirect_stdout
from copy import deepcopy
from datetime import date
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace

import numpy as np
import psycopg2
import pymupdf

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from bench.tools.runtime import PROJECT_ROOT

for directory in ("db", "manuals", "step2", ""):
    sys.path.insert(0, str(PROJECT_ROOT / "scripts" / directory))

import build_chunks
from extract_pdf_toc_manual import extract_sections
from import_manual_cards import doc_id_for as manual_id
from pg_retrieve import db_url
from prepare_step1 import doc_id_for as doi_id, process_pdf, write_json, write_jsonl
from snapshot_inputs import (Embedder, build_card_vectors, chunk_record, default_embedding,
                             embedding_info, empty_document, manual_snapshot, paper_retrieval,
                             read_jsonl, sha256_file)
from snapshot_store import current_snapshot, migrate, publish

WORK_DIR = PROJECT_ROOT / ".cache/bench/pdf_ingest"
OXR_DIR = PROJECT_ROOT / ".cache/bench/oxr"
DRAFT = "automated_text_layer_unreviewed"


def _auto_paper(pdf, work, doc_id, title, doi, digest):
    """从工作目录中的论文 PDF 提取文本、切块并生成向量。

    doc_id、title、doi 和 digest 用于记录来源及文件校验值。
    在 work 下写出 chunks.jsonl、paragraphs.jsonl 和 parse_report.json，
    并返回待发布的快照数据。证据带有未经人工复核的文本层草稿标记。
    """
    parsed, *_ = process_pdf(pdf, doc_id, work, {}, set())
    source = work / "documents" / doc_id
    segments = read_jsonl(source / "segments.jsonl")
    eligible, decisions = {}, {}
    for segment in segments:
        sid = segment["segment_id"]
        if segment["index_eligibility"] != "candidate_not_approved":
            decisions[sid] = {"decision": "hold", "content_kind": segment["content_role"]}
            continue
        path = segment["section_path"]
        if segment["content_role"] == "caption_candidate":
            kind = "caption"
        elif path and segment["text"].strip() == path[-1].strip():
            kind = "heading"
        else:
            kind = "body_text"
        decisions[sid] = {"decision": DRAFT, "content_kind": kind}
        eligible[sid] = {"component": segment["component"],
                         "caveats": [DRAFT, *segment["quality_flags"]]}
    if not eligible:
        raise ValueError("PDF has no usable text layer. A scan requires separately verified OCR.")

    url = f"https://doi.org/{doi}" if doi else None
    relative = pdf.relative_to(PROJECT_ROOT).as_posix()
    manifest = dict(doc_id=doc_id, title=title, doi=doi, year=None, journal=None,
                    source_url=url, source_path=relative)
    page_rows = read_jsonl(source / "pages.jsonl")
    pages = {(doc_id, p["pdf_page"]): {"printed_page": p["pdf_metadata_page_label"], "tables": []}
             for p in page_rows}
    inputs = SimpleNamespace(
        segments={doc_id: segments}, approved=eligible, decisions=decisions, pages=pages,
        labels={doc_id: {"document_type": "paper_pdf", "license_status": "unknown"}},
        manifest={doc_id: manifest}, evidence=[], line_docs={},
    )
    cfg = json.loads((PROJECT_ROOT / "scripts/step2/step2_config_v3.json").read_text(encoding="utf-8"))
    cfg["_root"] = str(PROJECT_ROOT)
    parents, chunks = build_chunks.build_chunks(inputs, cfg, build_chunks.build_paragraphs(inputs, cfg))
    if not chunks:
        raise ValueError("No retrievable text blocks were created from this PDF.")
    for chunk in chunks:
        # The shared chunker calls its input set "approved"; this tool only selects
        # readable text for a draft and records that status on the returned evidence.
        chunk["review"]["segment_review"] = DRAFT
    write_jsonl(work / "chunks.jsonl", chunks)
    write_jsonl(work / "paragraphs.jsonl", parents)
    write_json(work / "parse_report.json", parsed)

    settings = cfg["embedding"]
    embedder = Embedder(settings, str(PROJECT_ROOT))
    state = empty_document()
    state.update(
        original=dict(doc_id=doc_id, path=relative, sha256=digest, source_url=url,
                      fetched_at=date.today().isoformat(), licence="unknown"),
        chunks=[chunk_record(chunk) for chunk in chunks],
        retrieval=paper_retrieval(manifest, chunks, parents),
    )
    for offset in range(0, len(chunks), 64):
        batch = chunks[offset:offset + 64]
        vectors = embedder.documents([c["index_text"] for c in batch], cfg["chunking"]["max_index_tokens"])
        if not np.isfinite(vectors).all() or not np.allclose(np.linalg.norm(vectors, axis=1), 1, atol=1e-5):
            raise ValueError("PDF text produced invalid vectors")
        state["chunk_vectors"].update((c["chunk_id"], v) for c, v in zip(batch, vectors.tolist(), strict=True))
    return dict(doc_id=doc_id, kind="paper", embedding=embedding_info(settings), state=state,
                inputs={"source.pdf": digest, "chunks.jsonl": sha256_file(work / "chunks.jsonl")})


def _add_table_rows(package, oxr, source, table_number):
    """核对既有正文解析与 OXR，向同一个文档快照添加表行及其向量。"""
    from bench.tools.table_rows import PIPELINE, verified_table_rows
    doc_id = package["doc_id"]
    cards, validation = verified_table_rows(doc_id, table_number, oxr / "blocks.json", source)
    destination = oxr / "tables" / f"table-{table_number}"
    destination.mkdir(parents=True, exist_ok=True)
    cards_path = destination / "table_cards.jsonl"
    write_jsonl(cards_path, cards)
    write_json(destination / "validation.json", validation)

    state = package["state"]
    keep = []
    for card in state["cards"]:
        payload = card["payload"]
        table = payload.get("structured_table") or {}
        if payload.get("table_extraction") == PIPELINE and table.get("table_number") == table_number:
            state["card_vectors"].pop(card["card_id"], None)
        else:
            keep.append(card)
    state["cards"] = keep + cards
    package["inputs"].update({
        f"Table {table_number} OXR blocks.json": sha256_file(oxr / "blocks.json"),
        f"Table {table_number} table_cards.jsonl": sha256_file(cards_path),
    })
    return {"table_cards": str(cards_path), "table_validation": str(destination / "validation.json")}


def _add_oxr_cards(package, pdf, source, table_number, formulas, previous=()):
    """复用一次 OXR 结果，在同一个论文快照内生成表行卡和公式卡。"""
    from scripts.parse.oxr_client import parse_pdf

    oxr = parse_pdf(pdf, package["doc_id"], out_root=OXR_DIR)
    extra = _add_table_rows(package, oxr, source, table_number) if table_number else {}
    if formulas:
        from bench.tools.formula_cards import PIPELINE, formula_cards

        cards, validation = formula_cards(package["doc_id"], pdf, oxr / "blocks.json")
        destination = oxr / "formulas"
        destination.mkdir(parents=True, exist_ok=True)
        cards_path, report_path = destination / "formula_cards.jsonl", destination / "validation.json"
        write_jsonl(cards_path, cards)
        write_json(report_path, validation)
        state = package["state"]
        keep = []
        for card in state["cards"]:
            if card["payload"].get("formula_extraction") == PIPELINE:
                state["card_vectors"].pop(card["card_id"], None)
            else:
                keep.append(card)
        state["cards"] = keep + cards
        package["inputs"].update({"Formula OXR blocks.json": sha256_file(oxr / "blocks.json"),
                                  "formula_cards.jsonl": sha256_file(cards_path)})
        extra.update(formula_cards=str(cards_path), formula_validation=str(report_path),
                     formulas_indexed=len(cards), formulas_held=len(validation["held"]))
    settings = default_embedding()
    if package["embedding"] != embedding_info(settings):
        raise ValueError("论文正文的嵌入配置与当前卡片嵌入配置不一致。")
    build_card_vectors([package], settings, previous)
    return extra


def _auto_manual(pdf, work, meta, manifest, digest):
    """为工作目录中的手册 PDF 构建卡片、向量和待发布快照。

    将版本元数据和来源清单写到 work。优先使用 PDF 书签切分，缺少书签时调用字号切分脚本。
    切分结果保存在 sections.jsonl，供手册快照流程构建检索卡片和向量。
    """
    write_json(work / "meta.json", meta)
    write_json(work / "manifest.json", manifest)
    with pymupdf.open(pdf) as doc:
        outlined = bool(doc.get_toc())
        if outlined:
            sections = list(extract_sections(doc, manifest, meta, digest))
            write_jsonl(work / "sections.jsonl", sections)
    if not outlined:
        script = PROJECT_ROOT / "scripts/manuals/extract_pdf_manual.py"
        subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(script), str(work)],
                       check=True, stdout=sys.stderr)
    package = manual_snapshot(work)
    package["state"]["original"]["path"] = work.relative_to(PROJECT_ROOT).as_posix()
    build_card_vectors([package], default_embedding())
    return package


class PdfIngestion:
    """从项目内 PDF 发布文档，通过返回的 doc_id 查询产物路径和检索证据。"""

    def __init__(self, *, database_url=None):
        """保存显式传入的 PostgreSQL 连接地址或项目默认配置，首次检索时再加载检索服务。"""
        self._dsn = database_url or db_url(PROJECT_ROOT)
        self._retriever = None

    def _connect(self):
        """打开连接等待上限为 5 秒的数据库会话，退出 with 块时关闭连接。"""
        return closing(psycopg2.connect(self._dsn, connect_timeout=5))

    @staticmethod
    def _sidecar(pdf, name):
        """查找 manual.pdf 同目录的指定 JSON 元数据文件。

        文件存在且实际位置在项目内时返回解析结果，其余情况返回空字典。
        """
        path = pdf.with_name(name)
        if pdf.name.casefold() == "manual.pdf" and path.is_file() and path.resolve().is_relative_to(PROJECT_ROOT):
            return json.loads(path.read_text(encoding="utf-8-sig"))
        return {}

    def ingest_pdf(self, path, *, kind="auto", title=None, doi=None, software=None, version=None,
                   table_number=None, formulas=False):
        """读取项目内的本地 PDF，构建向量并发布到 PostgreSQL。

        path 可以是绝对路径，也可以相对项目根目录。kind 可选 auto、paper 或 manual。
        title 和 doi 提供文献信息，手册的 software 和 version 可由参数或同目录的 meta.json 提供。
        工具在 .cache/bench/pdf_ingest 下分配产物目录，返回 doc_id、写入状态、产物路径和快照号。
        命中已有的同一份 PDF 时复用其入库记录。同一文档 ID 对应不同内容时须通过快照 CLI 更新。
        table_number 指定要核验并发布的表。已有同源论文时在当前快照基础上补入表行卡。
        formulas 为 True 时发布可定位并通过符号初筛的 OXR 公式草稿。
        """
        source = (PROJECT_ROOT / path).resolve(strict=True)
        if not source.is_relative_to(PROJECT_ROOT) or source.suffix.lower() != ".pdf" or not source.is_file():
            raise ValueError("Provide a local PDF inside the project directory.")
        meta = self._sidecar(source, "meta.json")
        if kind == "auto":
            kind = "manual" if software or version or (meta.get("software") and meta.get("version")) else "paper"
        if kind not in {"paper", "manual"}:
            raise ValueError("kind must be auto, paper or manual")
        if formulas and kind != "paper":
            raise ValueError("OXR 公式提取适用于论文 PDF。")
        if table_number is not None:
            if kind != "paper" or not re.fullmatch(r"\d+[A-Za-z]?", str(table_number), re.ASCII):
                raise ValueError("表号须是论文中的正整数表号或附有字母的表号。")
            table_number = str(table_number).casefold()
        with pymupdf.open(source) as doc:
            if not doc.is_pdf or doc.needs_pass or not len(doc):
                raise ValueError("Provide a readable, unencrypted PDF.")
            title = title or (doc.metadata or {}).get("title") or source.stem
        digest = sha256_file(source)
        if doi:
            doi = doi.strip().casefold().removeprefix("https://doi.org/")
            if not re.fullmatch(r"10\.\d{4,9}/\S+", doi):
                raise ValueError("Invalid DOI.")
        if kind == "manual":
            software, version = software or meta.get("software"), version or meta.get("version")
            if (not software or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 ._-]*", software)
                    or software != software.rstrip(" .")
                    or not version or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", str(version))
                    or str(version).endswith(".")):
                raise ValueError("Manual ingestion requires a software name and a version.")
            meta.update(software=software, version=str(version),
                        fetched_at=meta.get("fetched_at") or date.today().isoformat())
            doc_id = manual_id(meta)
        else:
            doc_id = doi_id(doi) if doi else f"doc_pdf_{digest[:24]}"

        with self._connect() as conn, conn.cursor() as cur:
            cur.execute("SELECT doc_id,sha256 FROM originals WHERE doc_id=%s", (doc_id,))
            prior = cur.fetchone()
            if prior is None and kind == "paper":
                cur.execute("""SELECT doc_id,sha256 FROM originals
                               WHERE sha256=%s AND doc_id NOT LIKE %s
                               ORDER BY doc_id LIMIT 1""", (digest, r"manual\_%"))
                prior = cur.fetchone()
        if prior:
            if prior[1] != digest:
                raise ValueError(f"{prior[0]} already names another PDF. Update it with the snapshot CLI.")
            if table_number or formulas:
                return self._enrich_oxr(prior[0], source, table_number, formulas)
            return {**self.status(prior[0]), "action": "unchanged"}

        # Free any query models before loading the encoder for a new document.
        self.close()
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        work = Path(tempfile.mkdtemp(prefix=f"{kind}-", dir=WORK_DIR))
        if kind == "manual":
            work = work / software.lower() / str(version)
            work.mkdir(parents=True)
        target = work / ("manual.pdf" if kind == "manual" else "source.pdf")
        shutil.copyfile(source, target)
        if sha256_file(target) != digest:
            raise ValueError("Source PDF changed while it was copied.")
        extra = {}
        if kind == "paper":
            package = _auto_paper(target, work, doc_id, title, doi, digest)
            if table_number or formulas:
                extra = _add_oxr_cards(package, target, work / "documents" / doc_id, table_number, formulas)
        else:
            package = _auto_manual(target, work, meta, self._sidecar(source, "manifest.json"), digest)
        with self._connect() as conn:
            migrate(conn)
            batch, changes = publish(conn, [package], insert_only=True)
        if (table_number or formulas) and changes[0][2] == "unchanged":
            return self._enrich_oxr(doc_id, source, table_number, formulas)
        return {**self.status(doc_id), **extra, "action": changes[0][2],
                "batch_id": batch if changes[0][2] == "publish" else None}

    def _enrich_oxr(self, doc_id, pdf, table_number, formulas):
        """在确认目标快照和 PDF 一致后发布 OXR 卡片变更。"""
        self.close()
        with self._connect() as conn, conn.cursor() as cur:
            previous = current_snapshot(cur, doc_id)
        if previous is None or previous["kind"] != "paper":
            raise ValueError("补入 OXR 卡需要一份已发布的论文快照。")
        original = previous["state"]["original"]
        if not original or original["sha256"] != sha256_file(pdf):
            raise ValueError("论文活动快照与指定 PDF 不一致。")
        source = (PROJECT_ROOT / original["path"]).parent / "documents" / doc_id
        package = deepcopy(previous)
        extra = _add_oxr_cards(package, pdf, source, table_number, formulas, previous=[previous])
        with self._connect() as conn:
            batch, changes = publish(conn, [package], expected_heads={doc_id: previous["snapshot_id"]})
        return {**self.status(doc_id), **extra, "action": changes[0][2],
                "batch_id": batch if changes[0][2] == "publish" else None}

    def status(self, doc_id):
        """按 doc_id 查询数据库中当前文档的来源和产物位置。

        source_path 和 artifact_dir 是解析后的绝对路径。
        artifacts 列出目录里实际存在的产物，如 sections.jsonl 和 chunks.jsonl。
        结果还包含源文件校验值、当前快照号和卡片、文本块数量。文档不存在时抛出 ValueError。
        """
        with self._connect() as conn, conn.cursor() as cur:
            conn.set_session(isolation_level="REPEATABLE READ", readonly=True)
            cur.execute("""SELECT path,sha256,(SELECT count(*) FROM cards c WHERE c.doc_id=o.doc_id),
                           (SELECT count(*) FROM chunks c WHERE c.doc_id=o.doc_id)
                           FROM originals o WHERE doc_id=%s""", (doc_id,))
            row = cur.fetchone()
            if row is None:
                raise ValueError(f"Document not found: {doc_id}")
            path, digest, cards, chunks = row
            cur.execute("SELECT to_regclass('kb_document_heads')")
            snapshot_id = None
            if cur.fetchone()[0] is not None:
                cur.execute("SELECT snapshot_id FROM kb_document_heads WHERE doc_id=%s", (doc_id,))
                snapshot = cur.fetchone()
                snapshot_id = snapshot[0] if snapshot else None
        source = (PROJECT_ROOT / path).resolve()
        directory = source if source.is_dir() else source.parent
        if source.is_dir() and (source / "manual.pdf").is_file():
            source = source / "manual.pdf"
        artifacts = {name: str(directory / name) for name in
                     ("sections.jsonl", "chunks.jsonl", "paragraphs.jsonl", "parse_report.json")
                     if (directory / name).is_file()}
        return dict(ok=True, doc_id=doc_id, snapshot_id=snapshot_id, source_path=str(source),
                    artifact_dir=str(directory), artifacts=artifacts, sha256=digest, cards=cards, chunks=chunks)

    def search(self, query, doc_id, *, k=5):
        """用自然语言 query 在 doc_id 指定的文档内检索。

        k 取 1 到 40。返回检索服务的结果，其中证据附有文本、证据 ID 和可用的 PDF 页码。
        """
        if not query.strip() or not 1 <= k <= 40:
            raise ValueError("Provide a query and a k between 1 and 40.")
        self.status(doc_id)
        if self._retriever is None:
            from retrieval_service import RetrievalService
            self._retriever = RetrievalService(root=PROJECT_ROOT, database_url=self._dsn)
        return {"ok": True, "doc_id": doc_id, **self._retriever.search(query, doc=[doc_id], k=k)}

    def indexed_evidence(self, doc_id, snapshot_id):
        """读回指定快照的活跃文本块和卡片，用于离线核验入库覆盖率。"""
        with self._connect() as conn, conn.cursor() as cur:
            conn.set_session(isolation_level="REPEATABLE READ", readonly=True)
            cur.execute("SELECT snapshot_id FROM kb_document_heads WHERE doc_id=%s", (doc_id,))
            head = cur.fetchone()
            if (head[0] if head else None) != snapshot_id:
                raise ValueError("文档快照已变更，无法核对同一次入库和召回。")
            cur.execute("""SELECT c.chunk_id, c.text, c.pdf_pages, v.chunk_id IS NOT NULL, NULL::jsonb
                           FROM chunks c LEFT JOIN chunk_vectors v USING (chunk_id)
                           WHERE c.doc_id=%s
                           UNION ALL
                           SELECT c.card_id, c.text, ARRAY[c.page], v.card_id IS NOT NULL, c.payload->'structured_table'
                           FROM cards c LEFT JOIN card_vectors v USING (card_id)
                           WHERE c.doc_id=%s ORDER BY 1""", (doc_id, doc_id))
            return [{"evidence_id": key, "text": body, "pdf_pages": pages or [], "has_vector": vector,
                     **({"table": table} if table is not None else {})}
                    for key, body, pages, vector, table in cur]

    def close(self):
        """关闭已初始化检索服务的数据库连接，并释放对该服务和模型的引用。"""
        if self._retriever is not None:
            self._retriever.kb.db.close()
            self._retriever = None


def main():
    """提供 ingest、status 和 search 子命令。

    标准输出保留给 JSON，处理过程中的日志写到标准错误。成功返回 0，处理失败返回 1。
    """
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    intake = commands.add_parser("ingest", help="从本地 PDF 发布一个文档快照")
    intake.add_argument("path", type=Path)
    intake.add_argument("--kind", choices=("auto", "paper", "manual"), default="auto")
    for name in ("title", "doi", "software", "version"):
        intake.add_argument(f"--{name}")
    intake.add_argument("--table", help="选择要通过 OXR 核验并入库的表号，例如 1")
    intake.add_argument("--formulas", action="store_true", help="通过 OXR 提取并入库公式卡")
    status = commands.add_parser("status", help="查看当前快照及产物")
    status.add_argument("doc_id")
    search = commands.add_parser("search", help="限定到一个文档查证据")
    search.add_argument("doc_id")
    search.add_argument("query")
    search.add_argument("--k", type=int, default=5)
    args = parser.parse_args()
    try:
        with closing(PdfIngestion(database_url=os.environ.get("BENCH_PAPER_DATABASE_URL"))) as tool, redirect_stdout(sys.stderr):
            if args.command == "ingest":
                result = tool.ingest_pdf(args.path, kind=args.kind, title=args.title, doi=args.doi,
                                         software=args.software, version=args.version, table_number=args.table,
                                         formulas=args.formulas)
            elif args.command == "status":
                result = tool.status(args.doc_id)
            else:
                result = tool.search(args.query, args.doc_id, k=args.k)
    except (ValueError, OSError, RuntimeError, psycopg2.Error, subprocess.CalledProcessError, SystemExit) as error:
        print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
