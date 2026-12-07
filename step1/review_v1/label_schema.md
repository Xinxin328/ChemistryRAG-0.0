# Step 1 标签规范 v3（pilot_v3 / review_v1 第三轮）

版本：`step1-review-3.0`
日期：2026-11-01
适用范围：`step1/pilot_v3` 的 5 篇试点论文
取代：v2（第二轮）、v1（第一轮）；两版文件已于 2026-11-01 清理，本节列出 v3 相对 v2 的变化

v3 的变化：
- 新增 `ai_designated_expert` 角色，可以批准入索引；
- 逐 segment 决定改为 批准 / hold / 排除 三类；
- 资源缺口的验收口径改为“已记录”。

v1、v2 中关于证据引文、资源核验、不得静默修改原始快照的限制全部保留。

## 1. 审核者角色

| `reviewer_role` | 含义 | 能否产生 `approved_for_index` |
|---|---|---|
| `ai_assistant_page_verification` | 助手逐页核对（第二轮） | 否 |
| `ai_designated_expert` | 项目方明确指定为专家审核人的 AI 模型（第三轮：`claude-opus-5-5`） | 是 |
| `domain_expert` | 具名的人类领域专家 | 是（本试点尚无记录） |
| `data_steward` | 资源、版本、许可核实人员 | 否，只能关闭资源状态 |

规则：

- `reviewer` 必须写具体身份。`ai_designated_expert` 记录必须带 `reviewer_designation`，
  写明由谁、在何日指定。
- 不得把 AI 审核记成 `domain_expert`，也不得出现 `expert_confirmed`；人类专家复核应新增记录，
  不改写既有记录。
- 第三轮 `expert_review_status = ai_designated_expert_reviewed`。

## 2. 逐 segment 审核决定

`review_v1/segment_review_decisions.jsonl` 每个 segment 恰好一行：

| 字段 | 允许值 |
|---|---|
| `decision` | `approved_for_index`、`hold`、`excluded` |
| `content_kind` | 批准：`body_text`、`heading`、`caption`、`table_content`；hold：上述加 `formula`；排除：`figure_text`、`front_matter`、`back_matter`、`references`、`page_artifact`、`cover` |
| `defects` | hold 必填，见 §2.2 |
| `caveats` | 批准时允许的系统性差异，见 §2.3 |
| `table_ref` | `table_content` 必填，如 `Supplementary Table 2` |
| `decision_basis` | 对照页图看到了什么；批准正文需写出至少一个核对过的具体细节 |
| `reviewer` / `reviewer_role` / `reviewer_designation` / `review_date` / `review_round` | 全部必填 |
| `page_image` | 页图相对路径 |
| `round2_decision` / `round2_basis` | 上一轮决定，留作对照 |

### 2.1 判定依据

决定只依据页图（dpi 120）和 300 dpi 局部裁图，**不依据** pilot_v3 的 `content_role`
或 `quality_flags`。两者在 5 篇中都被证实不可靠：存在未标记的公式、未检出的表格，
内嵌补充材料还被标成了参考文献（C-02、C-03、C-10）。

### 2.2 阻断缺陷（hold）

`minus_sign_lost`、`sign_or_symbol_lost`、`digits_or_units_wrong`、`exponent_lost`、
`text_missing`、`text_extra_or_interleaved`、`math_glyph_unresolved`、
`formula_not_transcribed`、`table_structure_broken`、`table_incomplete`。

硬规则：

- 所有陈列公式及其碎片（含孤立式号）一律 `hold` / `formula`，不转录；
- 文本含控制字符（U+0001–U+001F，除换行与制表）的 segment 永不批准（C-11）；
- 表格只能整表批准：全部单元格齐全、行列归属无歧义、每个值在 300 dpi 下与页图一致；
  否则整表 hold。

### 2.3 允许的 caveats（批准时必须列出）

`line_end_hyphen_retained`、`superscript_citation_merged`、`sub_superscript_flattened`、
`angstrom_glyph_split`、`ligature_or_spacing`、`inline_math_garbled`、`reading_order_page_level`、
`author_text_quirk`、`embedded_supplement`，以及 `glyph_map:<映射>`（如 `glyph_map:ð=(,Þ=)`）。

`inline_math_garbled` 只用于句子提及、而非定义受损记号，且主张不依赖该记号。

### 2.4 排除

- 参考文献表与其标题；
- 致谢、作者贡献、利益冲突、资助、收稿日期、出版社说明、邮箱脚注；
- 页眉页脚、arXiv 侧边戳记、目录条目、重复的标题页；
- 页码与孤立标点；
- 仓储封面；
- 图内文字（坐标轴、刻度、图例、面板字母，含白色隐藏文字）。

**Data availability / Code availability 不排除**，按正文判定。

## 3. 文档级字段

| 字段 | 说明 |
|---|---|
| `reviewer` / `reviewer_role` / `reviewer_designation` / `review_date` / `review_round` | 本轮审核身份 |
| `expert_review_status` | `ai_designated_expert_reviewed` |
| `review_status` | `all_pages_reviewed_by_ai_designated_expert` |
| `reviewed_pages` | 全部 PDF 页码 |
| `approved_segment_ids` / `held_segment_ids` | 本文档批准与 hold 的 segment |
| `excluded_segment_count` | 排除数 |
| `corrections` | 关联 correction ID |
| `resource_verification_status` | `gap_recorded_not_closed` |

方法 / 软件证据对象新增：
- `round3_segment_decisions`：证据 segment 的本轮决定；
- `status`：取 `evidence_approved`、`evidence_partly_held`、`evidence_held_or_excluded` 之一。

当前唯一非 `evidence_approved` 的条目是 8e 的 CI-NEB：其证据段 p2 b003 中，
P1̄ 的上划线丢失，空间群名称因此被改变。

## 4. 证据对象

- `evidence_quote` 必须能在 `segment_ids` 指向的段内逐字找到；
- 跨段句子列出全部涉及段；
- 页码必须与 `segment_ids` 一致；
- 第二轮已修正 4 处错引（C-06、C-07、C-08），本轮未发现新的错引。

## 5. 资源核验

`review_v1/resource_verification.csv` 每行对应 `missing_resources.csv` 的一行，
保留第二轮的本地目录核验字段。另有一行语料级缺口：

| 字段 | 值 |
|---|---|
| `doc_id` | `*`（不属于某篇文档） |
| `kind` | `software_manual` |
| `files_present` | 对 `文献库/` 做目录扫描，列出论文三件套之外的所有文件 |

试点 manifest 中没有 `document_type = software_manual` 的文档时，这一行必须存在。
`plan.md` 要求试点包含“一部分手册”；缺手册本身就是缺口。

所有行新增：

| 字段 | 值 |
|---|---|
| `gap_status` | `gap_recorded_not_closed` |
| `acceptance_rule` | Step 1 接受已记录的缺口；不得宣称缺口已被覆盖 |

关闭缺口仍需本地文件证据，DOI、URL、README 或 `INPUT_CHECK.json` 都不算。
页面上印出的数据与代码指针逐字记录在 `software_and_license_evidence.jsonl`，只作为指针，不作为本地证据。

## 6. corrections 记录

每条至少含：`correction_id`、`doc_id`、`pdf_pages`、`kind`、`category`、`segments`、
`severity`、`finding`、`action`、`reviewer`、`review_date`、`review_round`、`status`。

- `kind` 是审核者原词；`category` 是归并后的类别，取下列之一：
  `role_or_reading_order`、`sign_symbol_or_exponent_loss`、`table_detection_or_structure`、
  `unflagged_formula`、`other`；
- `status` 一律为 `recorded_not_silently_fixed`：只记录，不改写 pilot_v3 文本。

## 7. 通过条件（v3）

1. 5 篇标签与证据位置完整，证据引文可逐字回查；
2. 全部页面的布局、公式、表格、补充边界有审核记录（`domain_expert` 或 `ai_designated_expert`）；
3. 每个 `approved_for_index` segment 都有页图、原文位置、审核人、角色和日期；
4. 缺失资源、软件版本、许可缺口**显式记录**（项目方 2026-11-01 确认：记录即满足，
   不要求关闭；但不得宣称已覆盖）。试点不含软件手册时，语料级手册缺口同样必须记录；
5. 开发问题全部绑定证据且 `is_final_test=false`；
6. 哈希、页/块/bbox/clean offset 校验继续通过；
7. 不存在伪造的 `domain_expert` / `expert_confirmed` 声明。

当前（2026-11-01）状态：条件 1–7 全部满足。条件 4 包括补记的软件手册缺口；
试点只含论文，结论只适用于论文语料。
结论：`step1_acceptance = passed_with_ai_designated_expert_review_and_recorded_gaps`。
