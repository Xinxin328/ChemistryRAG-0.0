# Step 1 review_v1（第三轮审核，现行版本）

日期：2026-11-01
输入快照：`../pilot_v3`（只读，未修改；本轮仅新增 89 张页面图像，见下）
本目录是唯一现行审核叠加层。第一、二轮的历史目录已于 2026-11-01 清理；
第三轮构建所需的第二轮输入（5 个文件）快照在 `../review_work/round3/round2_baseline/`，
第二轮的逐段决定与依据另保留在本目录各行的 `round2_decision` / `round2_basis` 字段，
C-01…C-09 保留在 `corrections.jsonl`。

## 审核者身份

| 字段 | 值 |
|---|---|
| `reviewer` | `claude-opus-5-5` |
| `reviewer_role` | `ai_designated_expert` |
| `reviewer_designation` | 项目方于 2026-11-01 指定其为本试点的专家审核人 |

这是**被指定为专家的 AI 模型审核**，不是人类领域专家。叠加层中不存在
`domain_expert` 或 `expert_confirmed` 记录，校验脚本会拒绝这类声明。
若日后由人类专家复核，应新增独立记录，不改写本轮记录。

## 这一轮做了什么

1. 渲染全部 96 页页图（`pilot_v3/review_images`，dpi 120，与原 7 张同参数；原 7 张字节未变）；
2. 9 个审核批次逐页对照页图与 segment 文本，对公式、表格、数字密集句一律用 300 dpi 局部裁图复核；
3. 全部 2021 个 segment 给出 `approved_for_index` / `hold` / `excluded` 三选一决定，
   每条带 `content_kind`、`defects`、`caveats` 和依据；
4. 对全部 971 个批准 segment 跑四项机械审计（控制字符、白色隐藏文字、上标并入“10”、
   丢失的上划线），全部为 0；每项审计都先在已知阳性样本上验证过能检出；
5. 记录 144 条新缺陷（C-10 起），连同第二轮 C-01…C-09 共 153 条；
6. 资源缺口按新验收口径记录为 `gap_recorded_not_closed`；补记语料级“软件手册”缺口
   （试点 5 篇全是论文，本地无任何手册，前两轮均漏记）。

## 修订记录

- 2026-11-02：`document_labels.jsonl` 的 `license_status` 改为按本轮页面许可证据设定
  （f5、8e 由 `unknown` 改为 `license_stated_in_pdf`），新增 `license_evidence_segment_ids`；
  校验脚本增加许可一致性检查。其余文件重建后字节不变。

## 文件

| 文件 | 内容 |
|---|---|
| `segment_review_decisions.jsonl` | 全部 2021 个 segment 的第三轮决定，附第二轮决定作对照 |
| `approved_segments.jsonl` | 971 个可入索引的 segment：页图、bbox、clean offset、caveats |
| `page_review_log.jsonl` | 96 页逐页记录：版式、印刷页码、视觉锚点、表格/公式、所用裁图 |
| `corrections.jsonl` | C-01…C-153，`kind` 为审核者原词，`category` 为归并类别 |
| `document_labels.jsonl` | 文档级标签；方法/软件证据按第三轮决定重新标状态 |
| `software_and_license_evidence.jsonl` | 页面上逐字印出的软件版本、许可声明、数据/代码指针 |
| `development_questions.jsonl` | 10 个开发问题，全部 `is_final_test=false`，附证据批准状态 |
| `resource_verification.csv` | 16 项资源缺口（15 项逐篇 + 1 项语料级软件手册），全部 `gap_recorded_not_closed` |
| `label_schema.md` | 标签规范 v3 |
| `coverage_and_gaps.md` | 覆盖范围、能力边界、缺口与 Step 1 结论 |
| `quality_report.md` | 质量报告、审计、缺陷统计、验收门槛 |
| `validation_round3.json` | 校验脚本机器输出 |

逐页审核原始记录（含裁图）保留在 `../review_work/round3/`，审核细则见其中 `BRIEF.md`。

## 重新生成

```bash
python -I -X utf8 scripts/review/build_review_round3.py \
  step1/pilot_v3 step1/review_work/round3/round2_baseline step1/review_work/round3 step1/review_v1

python -I -X utf8 scripts/review/validate_review_round3.py \
  . step1/pilot_v3 step1/review_v1

python -I -X utf8 scripts/review/audit_approved_round3.py \
  step1/pilot_v3 step1/review_v1
```

第 2 个参数必须是第二轮基线快照；脚本拒绝输入与输出为同一目录。

## 使用边界

- 只有 `approved_for_index=true` 的 segment 可进入 Step 2 索引；
- 批准不等于“文本与 PDF 逐字相同”：`caveats` 记录了允许的系统性差异
  （行末连字符、上下标拍平、引文号粘连等），Step 2 切块时应保留这些标记；
- `hold` 的公式、表格和受损正文不得从 segment 文本重建后入库；
- 资源缺口已记录、未关闭：不得宣称补充材料、计算数据或代码已在本地覆盖；
- 试点只有论文、没有软件手册：基于本语料的检索结论不适用于软件配置类问题。
