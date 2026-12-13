"""Extract PDF manual sections from bookmark and heading positions.

Each section spans from its heading up to the next section's heading. LAMMPS
can place several command titles before one shared Syntax section, so those
titles become aliases of one section.

Usage: .venv-step2/Scripts/python.exe -I -X utf8 scripts/manuals/extract_pdf_toc_manual.py <manual-dir> [...]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import tempfile
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from math import inf
from pathlib import Path

import pymupdf

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from extract_sections import cite_id  # noqa: E402

# 前三级产生小节候选。更深的书签仍可参与判断，例如命令组后面的 Syntax。
MAX_LEVEL = 3
NEXT_PAGE_HEADING_LIMIT = 120
SKIP_TITLE = re.compile(r"^(contents|table of contents|index|references|bibliography)$", re.I)
SECTION_NUMBER = re.compile(r"^\d+(?:\.\d+)*\.?(?:\s+|$)")
COMMAND_TITLE = re.compile(r"(.+?)\s+command$", re.I)
ACCELERATOR_LIST = re.compile(
    r"Accelerator Variants:\s*[\w.+/-]+(?:\s*,\s*[\w.+/-]+)*", re.I
)
TEXT_FLAGS = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES


@dataclass(frozen=True)
class TextLine:
    """一行 PDF 正文及其文字框。bbox 的顺序为 (x0, y0, x1, y1)。"""

    text: str
    bbox: tuple

    @property
    def y(self):
        """返回文字框的上边缘坐标，用来和小节切分边界比较。"""
        return self.bbox[1]


@dataclass(frozen=True)
class Heading:
    """保存实际标题位置。page 从 1 开始，end_y 是标题最后一行的上边缘。"""

    page: int
    y: float
    bbox: tuple | None = None
    end_y: float | None = None

    @property
    def position(self):
        """返回按页码、页内纵坐标排序的位置。"""
        return self.page, self.y


def sha256(path):
    """分块计算整个 PDF 的校验值，供切出的卡片回溯来源。"""
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for data in iter(lambda: fh.read(1 << 20), b""):
            digest.update(data)
    return digest.hexdigest()


def page_lines(page):
    """提取页内文字行，先按纵坐标、再按横坐标排序。"""
    lines = []
    # A text block can contain both a heading and body text. Keep line positions
    # so a boundary can cut through that block without losing the surrounding text.
    for block in page.get_text("dict", flags=TEXT_FLAGS)["blocks"]:
        for line in block.get("lines", ()):
            text = "".join(span["text"] for span in line["spans"])
            # 去掉会妨碍写入 PostgreSQL 的控制字符，保留制表符和原有行边界。
            text = "".join(ch for ch in text if ch == "\t" or ord(ch) >= 32).strip()
            if text:
                lines.append(TextLine(text, tuple(line["bbox"])))
    return tuple(sorted(lines, key=lambda line: (line.y, line.bbox[0])))


def title_key(title):
    """标准化用于匹配的标题，输出卡片仍保留书签原名。"""
    title = SECTION_NUMBER.sub("", title.strip())
    return "".join(ch for ch in unicodedata.normalize("NFKC", title).casefold() if ch.isalnum())


def find_heading(lines, title, target_y):
    """查找与书签标题相符的单行或折行标题，优先选离书签位置最近的一处。"""
    want = title_key(title)
    if not want:
        return ()
    matches = []
    for i, line in enumerate(lines):
        got = title_key(line.text)
        if got == want:
            matches.append((line,))
        elif len(got) >= 12 and want.startswith(got):
            # A wrapped heading can occupy several consecutive lines.
            for j, continuation in enumerate(lines[i + 1:i + 3], start=i + 1):
                if continuation.y - lines[j - 1].y > 26:
                    break
                got += title_key(continuation.text)
                if got == want:
                    matches.append(lines[i:j + 1])
                    break
                if not want.startswith(got):
                    break
    return min(matches, key=lambda match: abs(match[0].y - target_y), default=())


def bookmark_y(page, destination):
    """把书签的纵坐标换算到文字框所在的坐标系，并限制在页面范围内。"""
    point = destination.get("to")
    if not isinstance(point, pymupdf.Point):
        return 0.0
    # Named destinations supplied by these PDFs use PDF coordinates.
    # Direct GoTo coordinates are already in PyMuPDF's page coordinate space.
    if destination.get("nameddest"):
        point = point * page.transformation_matrix
    return min(max(point.y, 0.0), page.rect.height)


def heading_position(doc, lines, title, pno, destination):
    """用实际标题校正书签位置，无法匹配时用书签位置作为边界。"""
    page = doc[pno - 1]
    target_y = bookmark_y(page, destination)
    match = find_heading(lines(pno), title, target_y)
    if not match and target_y > page.rect.height * 0.75 and pno < len(doc):
        # Some bookmarks are placed at a page break just before the printed title.
        # Only accept a matching heading near the top of the following page.
        following = tuple(line for line in lines(pno + 1) if line.y < NEXT_PAGE_HEADING_LIMIT)
        match = find_heading(following, title, 0.0)
        if match:
            pno += 1
    if match:
        box = pymupdf.Rect(match[0].bbox)
        for line in match[1:]:
            box.include_rect(line.bbox)
        return Heading(pno, match[0].y, tuple(box), match[-1].y)
    return Heading(pno, target_y)


def lines_between(lines, start, end):
    """依次产出两个边界之间的页码和文字行，包含起点并排除终点。"""
    # Use a half-open range in (page, y). On the final page, the text above
    # the next heading still belongs to this section.
    for pno in range(start.page, end.page + 1):
        lower = start.y if pno == start.page else 0.0
        upper = end.y if pno == end.page else inf
        for line in lines(pno):
            if lower <= line.y < upper:
                yield pno, line


def lammps_running_text(line, height):
    """识别 LAMMPS 页边的重复页眉、页码与章节页脚。"""
    text = line.text
    return (
        line.y < 64 and text.startswith("LAMMPS Documentation, Release ")
        or line.y > height - 60 and (
            text.isdecimal() or text.startswith("Chapter ") or COMMAND_TITLE.fullmatch(text) is not None
        )
    )


def command_name(title):
    """从 LAMMPS 的命令标题里取出供检索使用的命令名。"""
    match = COMMAND_TITLE.fullmatch(title)
    return match[1] if match else None


def section_entries(outline, resolve, lines, lammps):
    """从目录选出小节起点，并给共享正文的 LAMMPS 命令生成别名。"""
    indices = [
        i for i, (level, title, _, _) in enumerate(outline)
        if level <= MAX_LEVEL and not SKIP_TITLE.fullmatch(title)
    ]
    first_unused = 0  # 已并入前一张卡的命令标题在后续循环中跳过。
    for offset, index in enumerate(indices):
        if offset < first_unused:
            continue
        level, title, _, _ = outline[index]
        keyword = command_name(title) if lammps else None
        aliases = []
        if keyword:
            last = offset
            while last + 1 < len(indices):
                left, right = indices[last:last + 2]
                right_level, right_title, _, _ = outline[right]
                # 完整目录里的下级小节也是边界信号，例如某条命令自己的 Syntax。
                if right != left + 1 or right_level != level or not command_name(right_title):
                    break
                if not title_only_gap(lines, resolve(left), resolve(right)):
                    break
                last += 1
            # Confirm the group by looking for a shared Syntax heading
            # immediately after its last command title.
            after = indices[last] + 1
            if (last > offset and after < len(outline)
                    and outline[after][:2] == (level + 1, "Syntax")
                    and title_only_gap(lines, resolve(indices[last]), resolve(after))):
                aliases = list(dict.fromkeys(command_name(outline[i][1])
                                             for i in indices[offset + 1:last + 1]))
                first_unused = last + 1
        yield resolve(index), level, title, keyword or title, aliases


def title_only_gap(lines, start, end):
    """检查两段标题之间是否只有空白或加速版本列表。"""
    if start.bbox is None or end.bbox is None or start.position >= end.position:
        return False
    # If a command has real body text before the next title, keep it separate.
    text = " ".join(line.text for page, line in lines_between(lines, start, end)
                    if (page, line.y) > (start.page, start.end_y))
    return not text or ACCELERATOR_LIST.fullmatch(text) is not None


def extract_sections(doc, manifest, meta, pdf_hash):
    """切出手册卡片，附上引用 ID、章节路径、别名和实际覆盖页码。"""
    lammps = meta["software"].casefold() == "lammps"

    @lru_cache(maxsize=64)
    def lines(pno):
        """按物理页码缓存文本行，供标题查找和跨页切分复用。"""
        page = doc[pno - 1]
        items = page_lines(page)
        if lammps:
            items = tuple(line for line in items if not lammps_running_text(line, page.rect.height))
        return items

    outline = [(level, title.strip(), pno, dest) for level, title, pno, dest
               in doc.get_toc(simple=False) if 1 <= pno <= len(doc) and title.strip()]

    @lru_cache(maxsize=None)
    def resolve(index):
        """解析并缓存一个书签对应的实际标题位置。"""
        _, title, pno, dest = outline[index]
        return heading_position(doc, lines, title, pno, dest)

    starts = []
    for heading, level, title, keyword, aliases in section_entries(outline, resolve, lines, lammps):
        if starts and heading.position < starts[-1][0].position:
            # Keep boundaries in reading order when a bookmark points backwards.
            previous = starts[-1][0]
            heading = Heading(previous.page, previous.y)
        starts.append((heading, level, title, keyword, aliases))

    used_ids = set()
    prefix = f'{meta["software"].lower()}-{meta["version"]}:'
    parents = []
    for i, (heading, level, title, keyword, aliases) in enumerate(starts):
        # 栈里只保留当前章节的祖先标题，用它们重建 section_path。
        while parents and parents[-1][0] >= level:
            parents.pop()
        end = starts[i + 1][0] if i + 1 < len(starts) else Heading(len(doc), inf)
        source = list(lines_between(lines, heading, end))
        text = "\n".join(line.text for _, line in source)
        if len(text) < 20:
            # A chapter title can be followed immediately by a subheading.
            # Let the first child with body text retain that chapter keyword.
            parents.append((level, title, keyword))
            continue
        path = [parent_title for _, parent_title, _ in parents] + [title]
        names = [*aliases, *(alias for _, _, alias in parents if alias and alias != keyword)]
        parents = [(parent_level, parent_title, None) for parent_level, parent_title, _ in parents]
        parents.append((level, title, None))
        # 引用 ID 会把部分标点归一成下划线，按转换后的 ID 检查冲突。
        key, suffix = keyword, 1
        while cite_id(prefix + key) in used_ids:
            suffix += 1
            key = f"{keyword}#{suffix}"
        identifier = cite_id(prefix + key)
        used_ids.add(identifier)
        yield {
            "section_id": prefix + key, "cite_id": identifier,
            "software": meta["software"], "version": meta["version"],
            "keyword": keyword if lammps else key, "alt_keywords": list(dict.fromkeys(names)),
            "page_id": None, "section_path": path, "anchor": None,
            "source_url": manifest.get("pdf_url") or "",
            "page": heading.page, "pdf_pages": list(dict.fromkeys(page for page, _ in source)),
            "bbox": heading.bbox, "text": text, "sha256_page": pdf_hash,
            "licence": meta.get("licence"),
        }


def main():
    """读取手册目录并生成 JSONL，在完整切分成功后替换目标文件。"""
    for dirname in sys.argv[1:]:
        out_dir = Path(dirname)
        manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
        meta = json.loads((out_dir / "meta.json").read_text(encoding="utf-8"))
        pdf = out_dir / "manual.pdf"
        pdf_hash = sha256(pdf)
        target = out_dir / "sections.jsonl"
        with pymupdf.open(pdf) as doc:
            temp = None
            try:
                # Keep an existing JSONL usable if extraction fails midway.
                with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="\n",
                                                 dir=out_dir, delete=False) as fh:
                    temp = Path(fh.name)
                    count = 0
                    for section in extract_sections(doc, manifest, meta, pdf_hash):
                        fh.write(json.dumps(section, ensure_ascii=False) + "\n")
                        count += 1
                if not count:
                    raise ValueError(f"No bookmark sections extracted from {pdf}")
                temp.replace(target)
            finally:
                if temp is not None:
                    temp.unlink(missing_ok=True)
            print(f'{meta["software"]} {meta["version"]}: {count} TOC sections '
                  f'from {len(doc)} pages -> {target}')


if __name__ == "__main__":
    main()
