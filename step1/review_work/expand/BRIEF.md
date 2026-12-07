# 语料扩充页审手册（Step 1 round 4）

本轮把语料从 5 篇试点论文扩充到 20 篇。新增的 15 篇共 239 页、3838 个 segment，
分成 25 个批次 E01—E25（每批 ≤14 页，见 `expand_batch.py batches`）。
你负责其中一个批次：把每一页的页面图与解析文本逐 segment 对照。

## 关于本轮审核人身份（必须如实记录）

试点轮（round 3）的审核决定由项目方在 2026-11-01 指定的专家模型 `claude-opus-5-5`
（`ai_designated_expert`）做出，那份指定的范围**只覆盖试点 5 篇**。
本轮扩充没有取得项目方对新增 15 篇的同等指定。因此：

- 本轮记录**不得**填写 `domain_expert` 或 `expert_confirmed`；
- 汇总脚本会为本轮结果写入 `reviewer_role = "ai_assistant"`、
  `review_authority = "ai_assistant_expansion_not_designated"`。
  **不要**在记录里写具体的模型版本号：本轮由多个审核助手分头完成，逐批的实际模型没有
  被逐条核实，写一个精确的模型名就是编造来源。可核实的是"由 AI 助手在无项目指定下按本手册审核"。
- 任何对外报告在引用 kb_v2 时必须同时说明：试点部分是项目指定的 AI 专家批准，
  扩充部分是 AI 助手在无项目指定下按同一手册批准的，两者权威性不同。

这不是形式问题：审核决定决定哪些内容可以进索引。如实标注是这一轮的唯一合规底线。

## 工作目录与命令

工作目录：`d:/Corpus Knowledge Base`（bash）。Python 一律用 `-I -X utf8`。

```
PY=.venv-step2/Scripts/python.exe
$PY -I -X utf8 scripts/review/expand_batch.py batches               # 全部批次
$PY -I -X utf8 scripts/review/expand_batch.py template <BATCH> <page>
$PY -I -X utf8 scripts/review/expand_batch.py dump     <BATCH> <page>
$PY -I -X utf8 scripts/review/expand_batch.py crop     <BATCH> <page> x0 y0 x1 y1 [dpi]   # 本轮不用：页图与 crop 不可见
$PY -I -X utf8 scripts/review/expand_batch.py check    <BATCH>
```

## 本轮是文本层审核（2026-11-17 变更），不再看页图

**判断依据只有文本层证据**：`dump` 给出的 segment 文本、`bbox`、`ro` 顺序、`corpus_v1` 的
role/flags/table 候选，以及 `corpus_v1/documents/<doc>/tables.jsonl` 的表格结构。

变更原因：本环境的 Read 工具对大于约 16 KB 的图片只返回 base64 字节，页图（449 KB）和
300 dpi crop（20—460 KB）**实际不可见**。此前记录里"裁图核对""与图一致"一类声明无法成立，
按"假核对"处理。因此：

- **不得声称看过图**：`basis`、`page_findings`、`visual_anchor` 里不得出现"与图/页图一致"
  "裁图核对""图上可见""看图确认"之类表述。`check` 会拒收这些词。
- `basis` 只写文本层证据：某个数值在 `text` 里逐字出现（引一小段）、bbox 之间的包含或先后
  关系、`ro` 是否单调、表格行列能否按 `tables.jsonl` 对齐。
- `visual_anchor` 改称**版面锚点**：只允许由 bbox 与 `ro` 推出的事实
  （例："b002 的 bbox 横跨两栏宽度、ro=4，其后 b003/b004 分居左右栏"），不得写只有看图
  才知道的内容。
- 每页记录带 `review_mode: "text_layer_only"`。
- **表格与公式按保守规则判**：看不到图就无法确认单元格数值与符号。
  表格只有在 `tables.jsonl` 给出完整行列、`dump` 里单元格文本逐字齐全时才可整表 `approved`；
  否则整表 `hold` / `table_content`，带 `table_incomplete` 或 `table_structure_broken`。
  公式段一律 `hold` / `formula`（沿用原规则），本环境无法转写公式。

`template` 生成的 `pNNN.json` 里 segment id 已预填、`decision` 为 `null`。
`check` 会校验：segment 齐全无重复、决策与 content_kind 组合合法、
approved 不得带缺陷也不得含控制字符、hold 必须给出至少一个缺陷、
整表只能全批或全否、每页 page 字段齐全、`visual_anchor` 非空、`basis` 非空、
不得出现图像核对表述、`review_mode` 必须为 `text_layer_only`。

## 你可以动什么

- **只写** `step1/review_work/expand/<BATCH>/pNNN.json`。本轮不生成 crop。
- 可以读 `step1/corpus_v1/`（含原始 PDF，路径见 `corpus_v1/manifest.jsonl` 的 `source_path`）
  和 `step1/pilot_v3/`、`step1/review_v1/`。
- **不得修改** `pilot_v3`、`corpus_v1`、`review_v1`、`kb_v1` 或任何脚本。
- **不得改文本。** 记录里只描述缺陷，绝不写入更正后的文本。
- **不得用外部知识补缺**（不许写"这里本该有个负号"）。只有页面上看得见的东西算数。

## 上下文纪律（先读这一节）

本轮改文本层后，读图不再是消耗项，但整文件读取仍要避免：

- **一次只处理一页。** 做完一页写一页的文件，再进入下一页。
- 判断依据来自 `dump`（segment 文本 + bbox + ro + flags）与 `tables.jsonl`。
  `tables.jsonl` 只读与本页相关的条目，不整读大文件。
- **绝不整文件读取。** 不读 `segments.jsonl`、`clean.txt`、`layout.json`、`manifest.jsonl`，
  也不读其它批次的记录文件。
- 不确定时宁可 `hold`：文本层判不了的（公式、单元格数值）按缺证处理，不要猜。
- 如果发现自己在反复读同一处文本而仍无法确定，停下来，判 `hold` 并写清缺什么。

## 每页流程

1. `template` → `dump`（文本、bbox、ro、flags）→ 需要时查 `tables.jsonl` 对应条目。
2. 填 `page`：
   - `printed_page`：能从文本里读到印出页码就写，否则 `null`（arXiv 版式通常为 `null`）。
   - `layout`：由 bbox 宽度与分布推断，如 `single_column`、`two_column`；推断不出写 `unknown`。
   - `visual_anchor`：**版面锚点**，只写由 bbox 与 `ro` 可确定的事实，不得留空、不得声称看过图。
   - `reading_order_ok`：按 `ro` 序列与 bbox 的栏位判断；无法判断写 `null` 并在 page_findings 说明。
   - `page_findings`：后续读者必须知道的短句（页眉页脚、跨页续表、文本缺失等）。
   - `tables`：`{"table_ref", "segments", "complete", "structure_ok", "values_match_image": false, "note"}`，
     `values_match_image` 本轮一律 `false`（无图像核对），表格能否批准只依据文本与 `tables.jsonl` 结构。
   - `formulas`：`{"label", "segments", "defects", "note"}`。
   - `software_versions`：`{"software", "version", "segment_id", "quote"}`，
     只登记**本页逐字印出**的版本号。
   - `license_statements`：本页逐字印出的许可声明，否则 `[]`。
   - `resource_pointers`：数据/代码/补充材料可用性语句（URL、DOI、仓库名），
     `{"kind": "data|code|supplement", "pointer", "segment_id"}`。
   - `proposed_corrections`：值得单独立案的缺陷（角色判错、漏标的公式/表格、正负号丢失）。
     `{"kind", "segments", "finding"}`。
3. 填完每个 segment 行，跑 `check`。

## segment 决策规则

每个 segment 恰好一个 `decision` 和一个 `content_kind`。

| decision | 允许的 content_kind | 含义 |
|---|---|---|
| `approved` | `body_text`, `heading`, `caption`, `table_content` | 文本忠实反映页面，可安全入索引 |
| `hold` | `body_text`, `heading`, `caption`, `table_content`, `formula` | 是真内容，但有阻断性缺陷，原样入索引不安全 |
| `excluded` | `figure_text`, `front_matter`, `back_matter`, `references`, `page_artifact`, `cover` | 不是索引所需的知识内容 |

### 可以批准的情况

segment 的词、数字、单位、符号、化学式与本块在页面上的样子一致。
良性的、系统性的差异允许，但**必须登记在 `caveats`**：

- `line_end_hyphen_retained`——如 "tem- perature"。
- `superscript_citation_merged`——引文号粘在词上（"technique92"）。
- `sub_superscript_flattened`——"BaTiO3"、"R2"、"kB"，且含义无歧义。
- `angstrom_glyph_split`——Å 写成 "˚A"。
- `ligature_or_spacing`——"cutoffradius"、异常空格。
- `glyph_map:ð=(,Þ=),¼==,þ=+`——行内文本的数学字体替换，映射明确且无符号/数字丢失
  （把实际看到的映射写进去）。
- `inline_math_garbled`——短行内符号被弄乱，但该句的科学论断不依赖它（依赖则 hold）。
- `reading_order_page_level`——页面上块顺序异常，但本块自身完整。
- `author_text_quirk`——页面本身就有的怪处。
- `embedded_supplement`——任何位于内嵌补充材料中的 segment 都要加这条。

标题、图注、不含致谢的作者/单位行按同样标准判。图注与图像一致即可批准
（图注描述图；图本身不进索引）。

### 必须 hold 的情况（把所有适用的 `defects` 都列出来）

- `minus_sign_lost`、`sign_or_symbol_lost`——任何负号、±、≤、≈、× 缺失或被改。
- `digits_or_units_wrong`、`exponent_lost`——如 10^-5 变成 "10 5"。
- `text_missing`、`text_extra_or_interleaved`——块被截断、与另一栏合并、
  或混入了图/表文字。
- `math_glyph_unresolved`——字形替换的映射不明确。
  **文本含控制字符的 segment（`dump` 显示 `<0x02>` 之类）永远不能批准**：
  这批 PDF 里数学字体的负号或算符被存成控制字符，符号在图上存在但不可读。
  以 `math_glyph_unresolved` hold；若图上该处确实是负号，再加 `minus_sign_lost`。
- `formula_not_transcribed`——**每一个独立公式 segment 都是 `hold` / `formula`**，
  包括被拆开的片段、孤立的公式编号行、以及实际上是公式一部分的行内数学密集行。
  不要试图修补或转写。
- `table_structure_broken`、`table_incomplete`——见下。

### 表格

- 表格**只能整表批准**：同一 `table_ref` 的每个单元格 segment 都是 `table_content`、
  全部 `approved`，且 `tables.jsonl` 给出完整行列、`dump` 里每个单元格文本逐字齐全、
  列归属无歧义。**本轮看不到图，所以"与图一致"不能作为批准理由**；
  任何一处单元格缺文本、行序可疑或含控制字符，整表 `hold`。
- 否则该表所有单元格 segment 一律 `hold` / `table_content`，带
  `table_structure_broken` 和/或 `table_incomplete`。
- 表注是 `caption`，按它自己的文本判。
- 图内部的文字（坐标轴标签、面板字母 "a"、"b"、图例词、图上数字）是
  `excluded` / `figure_text`。

### 排除

- `references`——参考文献条目、参考文献列表标题。
- `back_matter`——致谢、作者贡献、利益冲突、资助、"Received/Accepted" 行、
  出版方说明、ORCID/邮箱脚注、转载与许可样板。
  **例外：** 数据可用性与代码可用性声明是知识内容，按 `body_text` 判。
- `front_matter`——期刊页眉页脚、arXiv 侧边戳、目录导航条目、
  不带内容的 "Supplementary Materials" 型首页行。
  文章标题、作者、单位行：与图一致则 `approved` / `heading`（是有用的出处），
  只有乱码或重复时才 `excluded` / `front_matter`。
- `page_artifact`——孤立的页码、散落标点、行号、下载水印戳。
- `cover`——仓储封面页。

**不要相信 `content_role`**（如 `body_candidate`、`references_candidate`），已知会判错。
**也不要因为 `quality_flags` 没标就以为没问题**，漏标的公式和表格是已知情况。
反过来，`flags` 里出现 `ambiguous_line_end_hyphen`、`rotated_text` 等是在提示你去核对。

### basis

每个 segment 一到两句：你比对了什么、看到了什么。批准正文时要点出一个与图核对过的
具体细节（数字、单位、软件名、化学式）。hold 时写明到底哪里不对。不要贴长引文。

## 回报格式

`check` 通过后，回复中给出：
- 批次号、页码范围、按 decision/content_kind 的计数（从 `check` 复制）；
- 最重要的发现：提出的更正、正文里的正负号/数字丢失、表格批准或 hold 及原因、角色判错；
- 任何你无法决定的内容。

**回复控制在 400 字以内**，细节都写在页面文件里。
