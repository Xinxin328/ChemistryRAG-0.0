"""Render page images for review, same settings as prepare_step1.py (dpi=120).

Usage: python -I render_review_pages.py <pilot_root> <corpus_root>
Renders every page of every manifest document that has no image yet in
<pilot_root>/review_images. Existing images are never overwritten.
"""
import json
import sys
from pathlib import Path

import fitz


def main(argv):
    pilot = Path(argv[1])
    corpus = Path(argv[2])
    out = pilot / "review_images"
    out.mkdir(exist_ok=True)
    made = 0
    for line in (pilot / "manifest.jsonl").open(encoding="utf-8"):
        if not line.strip():
            continue
        d = json.loads(line)
        pdf = fitz.open(corpus / d["source_path"])
        for idx, page in enumerate(pdf):
            png = out / f"{d['doc_id']}-p{idx + 1:03d}.png"
            if png.exists():
                continue
            page.get_pixmap(dpi=120).save(png)
            made += 1
    print(json.dumps({"rendered": made, "total_images": len(list(out.glob("*.png")))}))


if __name__ == "__main__":
    main(sys.argv)
