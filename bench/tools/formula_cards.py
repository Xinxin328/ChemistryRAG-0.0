"""Build citable draft formula cards from OXR and the local PDF."""

import json
import re

import pymupdf


PIPELINE = "oxr_formula_v1"
_NUMBER = re.compile(r"\((\d+(?:\.\d+)*[a-z]?)\)|\\tag\{(\d+(?:\.\d+)*[a-z]?)\}", re.I)
_SYMBOLS = dict(zip(
    "alpha beta gamma delta epsilon theta lambda mu nu xi rho sigma tau phi psi omega".split(),
    "α β γ δ ε θ λ μ ν ξ ρ σ τ φ ψ ω".split(),
))
_GLYPHS = str.maketrans("ϵϑϱςϕ", "εθρσφ")
_CONTEXT_LIMIT = 180


def _adjacent_text(blocks, *, before):
    """Use the nearest prose block within the section on the same page."""
    for block in blocks:
        if block["type"] in {"title", "table", "figure"}:
            break
        if block["type"] == "text":
            text = " ".join(block["content"].split())
            return text[-_CONTEXT_LIMIT:] if before else text[:_CONTEXT_LIMIT]
    return ""


def _source_location(page, page_size, block, latex):
    """Locate the formula in PDF coordinates and check printed labels and Greek symbols."""
    bbox = block.get("bbox")
    if not bbox or len(bbox) != 4:
        raise ValueError("OXR 式块缺少坐标")
    width, height = page_size["w"], page_size["h"]
    x0, y0, x1, y1 = bbox
    if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
        raise ValueError("OXR 式块坐标超出页面")
    rect = page.rect
    area = pymupdf.Rect(rect.x0 + x0 * rect.width / width, rect.y0 + y0 * rect.height / height,
                        rect.x0 + x1 * rect.width / width, rect.y0 + y1 * rect.height / height)
    clip = area + (-3, -3, 3, 3)
    source = page.get_text(clip=clip * page.derotation_matrix, sort=True)
    if not source.strip():
        raise ValueError("PDF 对应区域没有可核对的文本")
    numbers = {next(value for value in match if value).casefold() for match in _NUMBER.findall(latex)}
    printed = "".join(source.split()).casefold()
    matches = {number for number in numbers if f"({number})" in printed}
    if numbers and len(matches) != 1:
        raise ValueError("公式编号与原页区域不一致或存在歧义")
    names = set(re.findall(r"\\(?:var)?([a-z]+)", latex))
    supported = set(_SYMBOLS.values())
    expected = {glyph for name, glyph in _SYMBOLS.items() if name in names}
    expected.update(set(latex.translate(_GLYPHS)) & supported)
    actual = set(source.translate(_GLYPHS)) & supported
    if expected != actual:
        raise ValueError("OXR 与原页区域的希腊字母不一致")
    # Use the PDF's unrotated coordinate space for citations.
    return list(area * page.derotation_matrix), next(iter(matches), None)


def formula_cards(doc_id, pdf, blocks_path):
    """Keep localized formula drafts with compact context and report held candidates."""
    oxr_pages = json.loads(blocks_path.read_text(encoding="utf-8"))["pages"]
    cards, held = [], []
    section = []
    with pymupdf.open(pdf) as document:
        if len(oxr_pages) != len(document):
            raise ValueError("OXR 与原 PDF 页数不一致")
        for page_index, oxr_page in enumerate(oxr_pages):
            if oxr_page["page_num"] != page_index:
                raise ValueError("OXR 页序与原 PDF 不一致")
            page_number = page_index + 1
            blocks = oxr_page["blocks"]
            for i, block in enumerate(blocks):
                if block["type"] == "title":
                    section = [" ".join(block["content"].split())[:180]]
                if block["type"] != "equation":
                    continue
                try:
                    latex = (block.get("content") or "").strip()
                    if block.get("format") != "latex" or not latex or block["idx"] is None:
                        raise ValueError("OXR 未返回可定位的 LaTeX")
                    bbox, number = _source_location(document[page_index], oxr_page["page_size"], block, latex)
                except (KeyError, TypeError, ValueError) as error:
                    held.append({"pdf_page": page_number, "oxr_block_idx": block.get("idx"), "reason": str(error)})
                    continue
                context = _adjacent_text(reversed(blocks[:i]), before=True)
                following = _adjacent_text(blocks[i + 1:], before=False)
                cards.append({
                    "card_id": f"{doc_id}:p{page_number:03d}:oxr-eq{block['idx']:02d}",
                    "doc_id": doc_id, "card_type": "formula", "text": latex,
                    "page": page_number, "bbox": bbox,
                    "review_status": "ai_assisted_draft_pending_project_review", "card_review": "not_reviewed",
                    "payload": {"formula_extraction": PIPELINE, "latex": latex, "equation_number": number,
                                "section_path": section, "context": context, "context_after": following,
                                "oxr_block_idx": block["idx"], "oxr_bbox": block["bbox"],
                                "caveats": ["oxr_formula_not_reviewed"]},
                })
    return cards, {"candidates": len(cards) + len(held), "accepted": len(cards), "held": held}
