# Step 1 试点质量报告（review_v1 第三轮）

日期：2026-11-01
输入快照：`step1/pilot_v3`（未修改）
审核叠加层：`step1/review_v1`
审核者：`claude-opus-5-5`，`ai_designated_expert`（项目方指定，AI 模型，非人类专家）

## 1. 结论

`step1_acceptance = passed_with_ai_designated_expert_review_and_recorded_gaps`

96 页、2021 个 segment 全部逐页审核：

| 决定 | 数量 | 含义 |
|---|---:|---|
| `approved_for_index` | 971 | 页图与文本一致，可进入 Step 2 索引 |
| `hold` | 239 | 真实内容，但有阻断性缺陷，不入索引 |
| `excluded` | 811 | 非知识内容（图内文字、参考文献、版面信息等） |

结构校验与四项机械审计全部通过。资源缺口按项目方 2026-11-01 确认的口径“已记录”即满足。

范围说明：试点 5 篇全部是研究论文，没有软件手册。`plan.md` 要求试点含“一部分手册”，
本地无任何手册文件，已作为语料级缺口补记。第三轮初版结论漏了这一项，现已更正。
本次通过只适用于论文语料。

## 2. 结构与审核完整性校验

```bash
python -I -X utf8 scripts/review/validate_review_round3.py . step1/pilot_v3 step1/review_v1
```

结果见 `validation_round3.json`：`passed = true`，0 错误、0 警告。检查项：

1. 5 份 PDF 的 SHA-256 与 manifest、source_assets 一致；
2. 2021 个 segment 的 clean offset、bbox 与 layout 块一致；
3. 2021 条决定、96 页审核记录全覆盖，每页页图存在且有视觉锚点；
4. 每个批准 segment 都有审核人、角色、日期、页图、依据；
   不带阻断缺陷；文本不含控制字符；表格只能整表批准；
5. 补充材料防护（C-10）：除 3806 PDF 44 的参考文献表外，内嵌补充材料不得以“参考文献”排除；
6. 标签 DOI 与证据指针、开发问题证据全部可解析，开发问题全部 `is_final_test=false`；
7. 16 项资源缺口全部 `gap_recorded_not_closed`；试点无手册时必须有语料级 `software_manual` 缺口行；
8. 不存在 `domain_expert` / `expert_confirmed` 声明。

校验脚本的有效性：在临时副本中注入 3 类违规（批准含控制字符的公式、把补充材料表格排除为参考文献、
伪造 `domain_expert`），全部被检出且 `passed = false`。

## 3. 批准内容的机械审计

审核者的判断之外，对 971 个批准 segment 直接读取源 PDF 做了四项独立审计：

| 审计 | 检测对象 | 结果 | 阳性对照 |
|---|---|---:|---|
| 控制字符 | 数学字体负号/运算符被存为 U+0001–U+001F | 0 | fea p7 Eq.1（U+0002） |
| 白色隐藏文字 | 页面不可见但被抽取的文字（color 0xFFFFFF） | 0 | f5 p7 图内隐藏刻度 |
| 上标并入 “10” | 10⁶ 被抽成 “106” 的字体/基线特征 | 0 | f5 p11、3806 p3、3806 p15 |
| 上划线丢失 | 段内短水平线（F̄43m、P1̄ 一类） | 0 | 8e p7 F̄43m |

每项审计都先在已知阳性样本上确认能检出，再用于批准集合。复现命令：

```bash
python -I -X utf8 scripts/review/audit_approved_round3.py step1/pilot_v3 step1/review_v1
```

脚本同时运行四个阳性对照，任一对照未触发或批准集合中出现命中都会返回非零退出码。

## 4. 与第二轮的对照

第二轮的 43 个候选在第三轮的结果：31 批准，9 排除，3 hold。

- 9 排除：3806 p31 的标题/作者/机构行与正文 p1 逐字重复，
  “Supplementary Materials” 标题行无内容，fea p15 收稿日期行属后置信息；
- 3 hold：
  - 8e p7 b002 “~6 × 104 GPU days”：10⁴ 的指数丢失，第二轮漏检；
  - 8e p7 b001 “F43m”：上划线丢失，名称变成另一个空间群，第二轮漏检；
  - f5 p12 b016：Eq.7 的大括号碎片，第二轮误判为正文。

第二轮的“参考文献类排除”449 个中，270 个是 3806 内嵌补充材料的表格、图注与方法正文（C-10）。
本轮按页图重判：其中 Supplementary Table 1、2、4 整表批准，Table 3 hold。

## 5. hold 的原因

| 缺陷 | segment 数 | 说明 |
|---|---:|---|
| `formula_not_transcribed` | 134 | 全部陈列公式片段；不转录、不重建 |
| `math_glyph_unresolved` | 106 | 控制字符或无法确定的数学字体替换 |
| `table_structure_broken` | 48 | 5 张表的单元格归属不可还原 |
| `exponent_lost` | 32 | 10ⁿ、R^{3N×3N} 等上标被拍平 |
| `sign_or_symbol_lost` | 18 | 上划线、分数线、⊗ 等丢失 |
| `minus_sign_lost` | 14 | 页图有负号、文本为控制字符 |
| `table_incomplete` | 7 | a3 Table 3 烯烃结构列为图形 |
| 其他 | 8 | 文本缺失、数字/单位错、跨栏混排 |

一个 segment 可带多个缺陷，故合计大于 239。

**正文中的负号：** 在可读文本中没有发现负号丢失。正文里的负号要么是 U+2212，
要么是 en dash（U+2013）。en dash 的情况按 `glyph_map:–=−` 批准，并记录 caveat。
负号丢失只出现在两处：陈列公式，以及含控制字符的行内记号。

## 6. 批准内容的 caveats

971 个批准中 509 个无 caveat。其余带有允许的系统性差异（一个 segment 可多项）：

| caveat | 数量 | 含义 |
|---|---:|---|
| `sub_superscript_flattened` | 206 | BaTiO3、R2、kB 等，含义无歧义 |
| `embedded_supplement` | 189 | 3806 内嵌 arXiv 补充材料 |
| `line_end_hyphen_retained` | 129 | 行末断词保留 |
| `superscript_citation_merged` | 78 | 引文号粘在词尾 |
| `ligature_or_spacing` | 67 | “cutoffradius” 等 |
| `inline_math_garbled` | 34 | 行内记号受损但句子主张不依赖它 |
| `author_text_quirk` | 20 | 原文自身的笔误/重复，原样保留 |
| `glyph_map:*` | 15 | ð=(、Þ=)、–=−、║=∥ 等确定映射 |
| `angstrom_glyph_split` | 13 | “˚A” 表示 Å |
| `reading_order_page_level` | 9 | 页内块序异常但本段完整 |

`inline_math_garbled`（34）是本轮最主观的一类：3806 Methods p19–24 共 19 段、3806 内嵌 SI 5 段、
fea 7 段、f5 3 段。批准标准是句子提及而非定义受损记号；定义性句子一律 hold。
Step 2 若要更保守，可直接把这 34 段降为 hold，不影响其他批准。

## 7. 缺陷记录（corrections.jsonl）

共 153 条：第二轮 C-01…C-09，第三轮 C-10…C-153。按 `category` 归并：

| 类别 | 第二轮 | 第三轮 | 典型 |
|---|---:|---:|---|
| 角色 / 阅读顺序 / 分段 | 5 | 76 | 图注后半段标为正文、标题并入正文、首字下沉拆段、页码角色错 |
| 符号 / 负号 / 指数丢失 | 0 | 32 | C-11 控制字符；指数、上划线、分数线丢失 |
| 表格检测 / 结构 | 1 | 19 | 3 篇 `tables.jsonl` 为空却有真表；多处图面板被误检为表 |
| 未标记公式 | 2 | 17 | 公式碎片无 quality flag |
| 其他 | 1 | 0 | C-05 页码偏移 |

关键流程性结论：
- **`quality_flags` 和 `content_role` 不能作为入库依据。** 未标记的公式碎片、
  未检出的表格、角色错误在 5 篇中都出现；
- **检测器层面的修复应放到 pilot_v4。** 这些问题包括：控制字符映射、上标识别、
  表格检测、图注跨栏合并。本轮按规则只记录、不静默修改 pilot_v3。

## 8. 验收门槛

| 门槛 | 结果 | 说明 |
|---|---|---|
| 资料清单与稳定 doc_id | 通过 | 5 篇与 manifest 一致 |
| 原始文件完整性 | 通过 | SHA-256 三方一致 |
| 页/块/bbox/clean offset 映射 | 通过 | 2021 个 segment 无结构错误 |
| 全量页面核对 | 通过 | 96/96 页，2021/2021 segment |
| 公式 / 表格核验 | 通过（以隔离方式） | 公式全部 hold；12 张表中 7 张整表批准、5 张 hold |
| 专家审核 | 通过（AI 指定专家） | `claude-opus-5-5`，项目方指定；非人类专家 |
| `approved_for_index` | 971 | 每条带页图、审核人、日期 |
| 补充材料 / 计算资产 | 通过（已记录缺口） | 15 项逐篇缺口 `gap_recorded_not_closed` |
| 软件手册 | 通过（已记录缺口） | 试点无手册；1 项语料级缺口，2026-11-01 补记 |
| 软件版本与许可证 | 通过（已记录） | 5 条版本、8 条许可声明逐字记录；3806 许可 `unknown` |
| 开发问题隔离 | 通过 | 10/10 `is_final_test=false` |
