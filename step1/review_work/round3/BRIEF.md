# Round-3 page review brief

You are one of nine reviewers. Each reviewer takes one batch (a page range of one
document) and compares every page image against the parsed text, segment by segment.
The project owner designated the model `claude-opus-5-5` as the expert reviewer for this
pilot. Your decisions become `approved` (indexable) records, so be strict: when unsure,
hold.

Working directory for every command: `C:/Users/77/Desktop/Corpus Knowledge Base`
(bash). Always run Python as `python -I -X utf8`.

## What you may touch

- Write **only** `step1/review_work/round3/<BATCH>/pNNN.json` (one file per page) and
  crops under `step1/review_work/round3/crops/` (made by the tool).
- Read anything under `step1/pilot_v3/`, `step1/review_work/round3/round2_baseline/`, and the
  source PDFs listed in `step1/pilot_v3/manifest.jsonl`.
- Do not modify `pilot_v3`, `step1/review_v1`, the round-2 baseline, or any script.
- Do not fix text. Never write corrected text into the records; describe defects only.
- Do not use outside knowledge to fill gaps (no "the minus sign must have been there").
  Only what is visible on the page counts.

## Tool

```
python -I -X utf8 scripts/review/round3_batch.py template <BATCH> <page>   # create pNNN.json, ids prefilled
python -I -X utf8 scripts/review/round3_batch.py dump     <BATCH> <page>   # full segment text + flags + round-2 decision
python -I -X utf8 scripts/review/round3_batch.py crop     <BATCH> <page> x0 y0 x1 y1 [dpi]   # PDF-point rect at 300 dpi
python -I -X utf8 scripts/review/round3_batch.py check    <BATCH>          # validate all your page files
```

The page image (dpi 120) is `step1/pilot_v3/review_images/<doc>-pNNN.png`. Open it with
the Read tool. Segment `bbox` values are PDF points (x0, y0, x1, y1, origin top-left);
the image scale is 1.667 px per point. Use `crop` (300 dpi) for every formula, table,
inline math, number-dense sentence or small superscript before you decide; at dpi 120 a
minus sign or a decimal point can be invisible. Record crops you used in `crops_used`.

## Procedure per page

1. `template`, then `dump`, then Read the page image.
2. Fill `page`:
   - `printed_page`: the page number printed on the page, or `null` if none is printed.
   - `layout`: e.g. `two_column`, `single_column`, `two_column_with_full_width_figure`.
   - `visual_anchor`: one concrete thing you can only know by looking at the image (e.g.
     "Fig. 4 schematic top full width; Table 1 left column bottom"). Never leave empty.
   - `reading_order_ok`: true if the segment `ro` order follows the page's reading order.
   - `page_findings`: short strings, anything a later reader must know.
   - `tables`: one object per table on the page:
     `{"table_ref": "Table 1", "segments": [...], "complete": bool, "structure_ok": bool,
       "values_match_image": bool, "note": "..."}`.
   - `formulas`: one object per display equation:
     `{"label": "Eq.1", "segments": [...], "defects": [...], "note": "..."}`.
   - `software_versions`: `{"software": ..., "version": ..., "segment_id": ..., "quote": ...}`
     only for versions literally printed on this page.
   - `license_statements`: `{"text": ..., "segment_id": ...}` literally printed, else `[]`.
   - `resource_pointers`: data/code/SI availability statements as printed (URL, DOI,
     repository name), `{"kind": "data|code|supplement", "pointer": ..., "segment_id": ...}`.
   - `proposed_corrections`: defects worth a correction record, e.g. parse role errors,
     unflagged formulas/tables, sign loss: `{"kind": ..., "segments": [...], "finding": ...}`.
3. Fill every segment row (see below). Then `check`.

## Segment decision rules

Every segment gets exactly one `decision` and one `content_kind`.

| decision | content_kind allowed | meaning |
|---|---|---|
| `approved` | `body_text`, `heading`, `caption`, `table_content` | text faithfully represents the page; safe to index |
| `hold` | `body_text`, `heading`, `caption`, `table_content`, `formula` | real content, but a blocking defect makes it unsafe to index as-is |
| `excluded` | `figure_text`, `front_matter`, `back_matter`, `references`, `page_artifact`, `cover` | not knowledge content for the index |

### Approve when

The words, numbers, units, signs and chemical formulas in the segment match the image
for this block. Benign, systematic artifacts are allowed **and must be listed in
`caveats`**:

- `line_end_hyphen_retained` — e.g. "tem- perature".
- `superscript_citation_merged` — reference number glued to a word ("technique92").
- `sub_superscript_flattened` — "BaTiO3", "R2", "kB" where meaning is unambiguous.
- `angstrom_glyph_split` — "˚A" for Å.
- `ligature_or_spacing` — "cutoffradius", odd spaces.
- `glyph_map:ð=(,Þ=),¼==,þ=+` — math-font substitution in inline text where the mapping
  is unambiguous and no sign/number is lost (write the actual mapping you saw).
- `inline_math_garbled` — a short inline symbol is mangled but the sentence's
  scientific claim does not depend on it (if it does, hold).
- `reading_order_page_level` — block order on page is odd but this block is complete.
- `author_text_quirk` — the page itself contains the oddity (e.g. "Mg, Co, Ni and Mg").
- `embedded_supplement` — always add this for any segment in an embedded supplement
  (3806 PDF 31–44).

Headings, captions, acknowledgements-free author/affiliation lines are judged the same
way. Captions are approved if they match the image (captions describe figures; the
figure itself is not in the index).

### Hold when (list every applicable `defects` value)

- `minus_sign_lost`, `sign_or_symbol_lost` — any minus, ±, ≤, ≈, × etc. missing/changed.
- `digits_or_units_wrong`, `exponent_lost` — e.g. 10^-5 rendered as "10 5".
- `text_missing`, `text_extra_or_interleaved` — block truncated, merged with another
  column, or containing interleaved figure/table text.
- `math_glyph_unresolved` — glyph substitution where the mapping is not clear.
  **Any segment whose text contains a control character (`dump` shows `<0x02>` etc.)
  is never approvable**: in these PDFs a math-font minus or operator is stored as a
  control character, so the sign is present but unreadable. Hold it with
  `math_glyph_unresolved`, plus `minus_sign_lost` if the image shows a minus there.
- `formula_not_transcribed` — **every display equation segment is `hold` /
  `formula`**, including split fragments, lone equation numbers belonging to an
  equation, and inline-math-heavy lines that are really part of a display equation.
  Do not attempt to repair or transcribe.
- `table_structure_broken`, `table_incomplete` — see tables.

### Tables

- A table is approved **only as a whole**: every cell segment `table_content` with the
  same `table_ref`, all `approved`, and only if the cells together are complete, each
  row is one segment or a clean row sequence, columns are unambiguous, and every value
  (including ±, signs, decimals, units in header) matches the image at 300 dpi.
- Otherwise every cell segment of that table is `hold` / `table_content` with
  `table_structure_broken` and/or `table_incomplete`.
- Table captions are `caption` and judged on their own text.
- Text inside figures (axis labels, panel letters "a", "b", legend words, plot numbers)
  is `excluded` / `figure_text`.

### Exclude

- `references` — bibliography entries, reference list headings.
- `back_matter` — acknowledgements, author contributions, competing interests,
  funding, "Received/Accepted" lines, publisher notes, ORCID/email footnotes,
  reprint/permissions boilerplate. **Exception:** Data availability and Code
  availability statements are knowledge content: judge them as `body_text`.
- `front_matter` — journal running headers/footers, arXiv side stamps, table-of-contents
  navigation entries, "Supplementary Materials" style title-page lines that carry no
  content. Title, author and affiliation lines of the article: `approved` / `heading`
  if they match (they are useful provenance), `excluded` / `front_matter` only if
  garbled or duplicated.
- `page_artifact` — lone page numbers, stray punctuation, line numbers.
- `cover` — repository cover pages.

Do **not** trust `content_role` from pilot_v3: it is known to be wrong. In particular,
3806 PDF 31–44 is the embedded arXiv supplement and pilot_v3 labelled most of it
`references_candidate`; only its actual "SUPPLEMENTARY REFERENCES" list is
`references`. Do not trust absent `quality_flags` either: unflagged formulas and
tables are known (round-2 corrections C-01, C-02, C-03).

### basis

One or two sentences per segment: what you compared and what you saw. For approved
body text, name one concrete detail you verified against the image (a number, unit,
software name). For hold, say exactly what is wrong. Do not paste long quotes.

## Report

When `check` passes for your batch, reply with:
- batch id, pages, counts by decision/content_kind (copy from `check`);
- the most important findings: proposed corrections, any minus/number loss in prose,
  tables approved or held and why, role errors;
- anything you could not decide.

Keep the reply under 400 words. All detail belongs in the page files.
