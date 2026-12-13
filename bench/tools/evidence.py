"""只读查询当前语料的文档元数据和已入索引的证据块。"""

import argparse
from collections.abc import Iterator
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from bench.tools.runtime import PROJECT_ROOT


DOCUMENTS = PROJECT_ROOT / "step1/review_round4/manifest.jsonl"
CHUNKS = PROJECT_ROOT / "step2/kb_v2/chunks.jsonl"


def _read_jsonl(path: Path) -> Iterator[dict]:
    """从给定路径逐行读取 JSON 对象，兼容 UTF-8 BOM 并跳过空行。"""
    with path.open(encoding="utf-8-sig") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def read_document(doc_id_or_doi: str) -> dict:
    """按文档 ID、DOI 或 doi.org 链接读取文献目录。

    返回完整的目录记录，包括记录中已有的 source_path 和 source_url。
    输入为空或没有匹配记录时抛出 ValueError。
    """
    key = doc_id_or_doi.strip().lower().removeprefix("https://doi.org/")
    if not key:
        raise ValueError("Document ID or DOI is required.")
    for document in _read_jsonl(DOCUMENTS):
        if key in (document["doc_id"].lower(), (document.get("doi") or "").lower()):
            return document
    raise ValueError(f"Document not found: {doc_id_or_doi}")


def read_evidence(chunk_or_segment_id: str) -> list[dict]:
    """按块 ID 或原文段 ID 从现有 chunks.jsonl 读取证据。

    一个原文段可能出现在多个块里，返回所有匹配块的正文、文档元数据、PDF 页码及引用位置。
    没有匹配块时抛出 ValueError。
    """
    identifier = chunk_or_segment_id.strip()
    results = []
    for chunk in _read_jsonl(CHUNKS):
        segment_ids = list(dict.fromkeys(location["segment_id"] for location in chunk["locations"]))
        if identifier != chunk["chunk_id"] and identifier not in segment_ids:
            continue
        results.append({
            "chunk_id": chunk["chunk_id"], "doc_id": chunk["doc_id"], "segment_ids": segment_ids,
            "text": chunk["text"], "source": chunk["doc"], "pdf_pages": chunk["pdf_pages"],
            "section_path": chunk["section_path"], "locations": chunk["locations"],
            "software": chunk["software"], "caveats": chunk["caveats"],
        })
    if not results:
        raise ValueError(f"No indexed evidence for ID: {chunk_or_segment_id}")
    return results


def main() -> int:
    """处理 document 或 evidence 子命令，输出 JSON，返回 0 表示成功或 1 表示查询失败。"""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("document", help="read a document by ID or DOI").add_argument("id")
    commands.add_parser("evidence", help="read evidence by chunk or segment ID").add_argument("id")
    args = parser.parse_args()
    try:
        if args.command == "document":
            result = {"document": read_document(args.id)}
        else:
            result = {"evidence": read_evidence(args.id)}
    except (OSError, ValueError) as error:
        print(json.dumps({"ok": False, "error": str(error)}))
        return 1
    print(json.dumps({"ok": True, **result}, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
