"""交叉核对 OXR 和本地 PDF 表格，然后生成单篇论文的表行卡。"""

from decimal import Decimal
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unicodedata


PIPELINE = "oxr_pdf_verified_table_v1"
_TABLE_NUMBER = re.compile(r"^\s*(?:Table\s*|表\s*)(\d+[A-Za-z]?)\b", re.IGNORECASE)
_DECIMAL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")


class _TableHTML(HTMLParser):
    """读取单层矩形表，保留单元格文字和换行。"""

    def __init__(self):
        super().__init__()
        self.rows = []
        self._row = None
        self._cell = None
        self._tables = 0

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self._tables += 1
            if self._tables != 1:
                raise ValueError("多个 HTML 表或嵌套表需要核验。")
        elif tag == "tr":
            if self._row is not None:
                raise ValueError("HTML 表行未正确闭合。")
            self._row = []
        elif tag in {"td", "th"}:
            if self._row is None or self._cell is not None:
                raise ValueError("HTML 单元格不在有效表行内。")
            if any(key in {"rowspan", "colspan"} and value != "1" for key, value in attrs):
                raise ValueError("合并单元格需要核验。")
            self._cell = []
        elif tag == "br" and self._cell is not None:
            self._cell.append("\n")
        elif tag == "sup" and self._cell is not None:
            self._cell.append("^")

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag):
        if tag in {"td", "th"} and self._cell is not None:
            self._row.append("".join(self._cell).strip())
            self._cell = None
        elif tag == "tr" and self._row is not None:
            if self._cell is not None:
                raise ValueError("HTML 单元格未正确闭合。")
            self.rows.append(self._row)
            self._row = None


def _plain(value: str) -> str:
    """统一排版符号用于比较，原始单元格另行保留。"""
    value = unicodedata.normalize("NFKC", str(value)).replace("−", "-").replace(r"\AA", "Å")
    value = re.sub(r"\\(?:mathrm|text)\b", "", value)
    return re.sub(r"\s+", " ", re.sub(r"[$\{\}\^]", "", value)).strip()


def _column(header: str) -> dict:
    """识别常见表头的列名和单位，未知列沿用原表头比较。"""
    plain = _plain(header)
    small = plain.casefold()
    compact = small.replace(" ", "")
    if small.startswith("temperature") and ("kelvin" in small or re.search(r"\bk\b", small)):
        name, unit = "temperature", "K"
    elif small.startswith("lattice constant") and "å" in small:
        name, unit = "lattice_constant", "Å"
    elif small.startswith("thermal expansion") and re.search(r"(?:10-5|1e-5)k-1", compact):
        name, unit = "thermal_expansion", "10^-5 K^-1"
    else:
        name, unit = small, None
    return {"name": name, "unit": unit, "raw_header": header}


def _value(cell: str):
    """Compare decimal values exactly while keeping display precision in the card."""
    plain = _plain(cell)
    return Decimal(plain) if _DECIMAL.fullmatch(plain) else plain.casefold()


def _grid(rows: list) -> tuple[list[dict], list[list[str]]]:
    """展开各列等长且全为数值的换行单元格。"""
    if len(rows) < 2 or not rows[0]:
        raise ValueError("候选表缺少表头或数据。")
    headers = [_column(value) for value in rows[0]]
    if any(not header["name"] for header in headers) or len({header["name"] for header in headers}) != len(headers):
        raise ValueError("候选表存在空表头或重名列。")
    body = []
    for row in rows[1:]:
        if len(row) != len(headers):
            raise ValueError("候选表列数不一致。")
        cells = [str(value).strip() if value is not None else "" for value in row]
        parts = [[part.strip() for part in cell.splitlines() if part.strip()] or [""] for cell in cells]
        if any(len(column) > 1 for column in parts):
            if len({len(column) for column in parts}) != 1 or not all(
                isinstance(_value(part), Decimal) for column in parts for part in column
            ):
                raise ValueError("多行单元格无法确定行对应。")
            body.extend(map(list, zip(*parts, strict=True)))
        else:
            body.append(cells)
    return headers, body


def _signature(columns, rows):
    return ([(col["name"], col["unit"]) for col in columns], [[_value(cell) for cell in row] for row in rows])


def _jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def verified_table_rows(doc_id: str, table_number: str, oxr_blocks: Path, source: Path) -> tuple[list[dict], dict]:
    """只给与本地表逐格相符、且能定位到明确页和表号的 OXR 表生成卡片。"""
    pages = json.loads(oxr_blocks.read_text(encoding="utf-8"))["pages"]
    local_tables = _jsonl(source / "tables.jsonl")
    segments = _jsonl(source / "segments.jsonl")
    matches = []
    for page_num, page in enumerate(pages, 1):
        named = [b for b in page["blocks"] if b["type"] == "table_caption"
                 and (match := _TABLE_NUMBER.match(_plain(b.get("content") or "")))
                 and match[1].casefold() == table_number.casefold()]
        if not named:
            continue
        tables = [b for b in page["blocks"] if b["type"] == "table"]
        candidates = [t for t in local_tables if t["pdf_page"] == page_num]
        local_captions = [seg for seg in segments if seg["pdf_page"] == page_num
                          and seg["content_role"] == "caption_candidate"
                          and (match := _TABLE_NUMBER.match(seg["text"]))
                          and match[1].casefold() == table_number.casefold()]
        if len(named) != 1 or len(tables) != 1 or len(candidates) != 1 or len(local_captions) != 1:
            raise ValueError(f"Table {table_number} 第 {page_num} 页存在多重或缺失的表格匹配，需核验。")
        matches.append((page_num, named[0], tables[0], candidates[0], local_captions[0]))
    if len(matches) != 1:
        raise ValueError(f"Table {table_number} 无法在 OXR 与本地解析中唯一定位。")
    page, caption, oxr, local, segment = matches[0]
    reader = _TableHTML()
    reader.feed(oxr["content"])
    reader.close()
    oxr_columns, oxr_rows = _grid(reader.rows)
    local_columns, local_rows = _grid(local["rows"])
    if _signature(oxr_columns, oxr_rows) != _signature(local_columns, local_rows):
        raise ValueError(f"Table {table_number} 的 OXR 和本地 PDF 表头或单元格读数不一致。")

    title = segment["text"]
    table_ref = f"Table {table_number}"
    cards = []
    for index, (oxr_row, local_row) in enumerate(zip(oxr_rows, local_rows, strict=True), 1):
        columns = [
            {**column, "local_header": local_column["raw_header"], "raw": cell, "local_raw": local_cell,
             "value": str(value) if isinstance((value := _value(local_cell)), Decimal) else _plain(local_cell)}
            for column, local_column, cell, local_cell in
            zip(oxr_columns, local_columns, oxr_row, local_row, strict=True)
        ]
        keys = {}
        for column in columns:
            if column["name"] == "temperature" and isinstance((value := _value(column["local_raw"])), Decimal):
                keys["temperature_K"] = format(value.normalize(), "f")
        table = {"table_number": table_number, "row_index": index, "columns": columns, "keys": keys}
        text = f"{title} | " + " | ".join(f"{c['local_header']}: {c['value']}" for c in columns)
        cards.append({
            "card_id": f"{doc_id}:p{page:03d}:table{table_number}:row{index:03d}",
            "doc_id": doc_id, "card_type": "table_row", "text": text, "page": page, "bbox": local["bbox"],
            "payload": {"structured_table": table, "table_ref": table_ref, "caption": title,
                        "headers": [c["local_header"] for c in columns], "cells": local_row,
                        "pdf_pages": [page], "section_path": segment["section_path"],
                        "segment_ids_on_page": [segment["segment_id"]],
                        "oxr_block_idx": oxr.get("idx"), "oxr_bbox": oxr.get("bbox"),
                        "oxr_caption": _plain(caption["content"]), "local_table_id": local["table_id"],
                        "table_extraction": PIPELINE, "validation": "cross_checked_pdf_text",
                        "caveats": ["not_manually_reviewed"]},
            "review_status": "ai_assisted_draft_pending_project_review", "card_review": "not_reviewed",
        })
    return cards, {"table_number": table_number, "pdf_page": page, "rows": len(cards),
                   "columns": len(oxr_columns), "local_table_id": local["table_id"],
                   "status": "cross_checked_pdf_text"}
