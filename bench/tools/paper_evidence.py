"""把论文入库、限定检索和原文页读取绑定到一次 Bench 运行。"""

from contextlib import redirect_stdout
import os
from pathlib import Path
import sys

from bench.tools.runtime import PROJECT_ROOT


class PaperEvidence:
    """记录本轮入库的论文和从它实际召回的证据。"""

    def __init__(self, path: str, doi: str, title: str, *, database_url: str | None = None):
        """绑定题目允许的项目内 PDF 和出版信息。"""
        self.path = (PROJECT_ROOT / path).resolve()
        self.doi = doi
        self.title = title
        self._database_url = database_url
        self._kb = None
        self.document = None
        self.evidence_pages: dict[str, list[int]] = {}
        self.returned_evidence: dict[str, dict] = {}
        self.opened_pages: set[int] = set()
        self.ingest_attempts = 0
        self.search_attempts = 0
        self.completed_searches = 0

    def ingest(self, path: str) -> dict:
        """以题面给定的路径调用现有入库接口，记录文档 ID 和快照。"""
        self.ingest_attempts += 1
        if not isinstance(path, str) or (PROJECT_ROOT / path).resolve() != self.path:
            raise ValueError("请提交题面给定的 PDF 路径。")
        with redirect_stdout(sys.stderr):
            self._connect()
            try:
                document = self._kb.ingest_pdf(self.path, kind="paper", doi=self.doi, title=self.title,
                                               table_number=os.environ.get("BENCH_PAPER_OXR_TABLE") or None,
                                               formulas=os.environ.get("BENCH_PAPER_OXR_FORMULAS") == "1")
            except (Exception, SystemExit) as error:
                raise RuntimeError(f"论文入库失败（{type(error).__name__}），请检查 PDF、PostgreSQL 和嵌入模型。") from error
        if self.document and document["snapshot_id"] != self.document["snapshot_id"]:
            self.evidence_pages.clear()
            self.returned_evidence.clear()
            self.opened_pages.clear()
            self.completed_searches = 0
        if not self.document or self.document["snapshot_id"] != document["snapshot_id"] or document["action"] == "publish":
            self.document = document
        fields = ("doc_id", "snapshot_id", "action", "chunks", "sha256", "formulas_indexed", "formulas_held")
        return {field: document[field] for field in fields if field in document}

    def search(self, doc_id: str, query: str, k: int = 5) -> dict:
        """查询已入库的指定论文，返回证据 ID、页码和检索文本。"""
        self.search_attempts += 1
        if self.document is None or doc_id != self.document["doc_id"]:
            raise ValueError("请先入库并使用工具返回的 doc_id。")
        result = self.search_document(doc_id, self.document["snapshot_id"], query, k)
        self.completed_searches += 1
        self.evidence_pages.update((row["evidence_id"], row["pdf_pages"]) for row in result["results"])
        self.returned_evidence.update((row["evidence_id"], row) for row in result["results"])
        return result

    def _connect(self) -> None:
        """为同一评测库的论文和手册召回复用检索客户端。"""
        if self._kb is None:
            from bench.tools.pdf_ingest import PdfIngestion
            try:
                self._kb = PdfIngestion(database_url=self._database_url or os.environ.get("BENCH_PAPER_DATABASE_URL"))
            except SystemExit:
                raise RuntimeError("无法加载 PostgreSQL 配置。") from None

    def search_document(self, doc_id: str, snapshot_id: int, query: str, k: int = 5) -> dict:
        """检索受信任的已登记文档并核对其快照。"""
        if not isinstance(query, str) or not query.strip() or len(query) > 1000 or type(k) is not int or not 1 <= k <= 8:
            raise ValueError("query 须为 1 到 1000 个字符，k 须为 1 到 8 的整数。")
        with redirect_stdout(sys.stderr):
            try:
                self._connect()
                result = self._kb.search(query, doc_id, k=k)
                if self._kb.status(doc_id)["snapshot_id"] != snapshot_id:
                    raise ValueError("文档快照已变更。")
            except (Exception, SystemExit) as error:
                raise RuntimeError(f"论文检索失败（{type(error).__name__}）。") from error
        evidence = []
        for item in result["results"]:
            evidence_id = item["chunk_id"] or item["card_id"]
            if evidence_id:
                pages = item["pdf_pages"]
                evidence.append({"evidence_id": evidence_id, "pdf_pages": pages,
                                 "section_path": item["section_path"], "text": item["text"][:8000],
                                 **{kind: item[kind] for kind in ("table", "formula") if kind in item}})
        return {"doc_id": doc_id, "results": evidence}

    def indexed_evidence(self) -> list[dict]:
        """读取实际数据库中的可检索证据，诊断报告使用。"""
        if self.document is None:
            return []
        try:
            return self._kb.indexed_evidence(self.document["doc_id"], self.document["snapshot_id"])
        except Exception as error:
            raise RuntimeError(f"入库覆盖率审计失败（{type(error).__name__}）。") from error

    def read_page(self, evidence_id: str, page: int) -> dict:
        """根据已召回的证据打开原 PDF 页，保留表格的文本排列。"""
        if (not isinstance(evidence_id, str) or type(page) is not int or page < 1
                or page not in self.evidence_pages.get(evidence_id, [])):
            raise ValueError("请使用本轮检索结果里配对的证据 ID 和 PDF 页码。")
        import pymupdf
        with pymupdf.open(Path(self.document["source_path"])) as pdf:
            if page > len(pdf):
                raise ValueError("证据页码超出当前 PDF 的页数。")
            text = pdf[page - 1].get_text(sort=True)
        self.opened_pages.add(page)
        return {"evidence_id": evidence_id, "pdf_page": page, "text": text[:10000]}

    def close(self) -> None:
        """关闭检索会话，保留供评分读取的入库和召回记录。"""
        if self._kb is not None:
            self._kb.close()
