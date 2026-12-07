# 3C 实验 C：嵌入模型（kb_v2，dev 集）

日期：2026-11-18　语料：`step2/kb_v2`（1394 块）　题目：dev 集 29 题（可答 20），纯中文子集 6 题

## 结论先说

**本轮不换嵌入模型。** 依据不是"Qwen3 已经够好"，而是两条可核查的事实：

1. 纯中文子集唯一的未命中题，证据排在**第 6 名**——模型已经把它召回，只是没排进前 5。
   这是排序问题，换模型不解决；
2. 在当前语料上改查询提示（去掉指令、改用裸问题）**没有一条路径更好**（见下表）。
   说明向量路径对提示不敏感，瓶颈不在表示层。

## 纯中文子集基线（6 题，answerable）

| 模式 | Hit@5 | MRR@5 |
|---|---:|---:|
| BM25 | 0.0% | 0.000 |
| 向量 | 83.3% | 0.589 |
| 混合 | 83.3% | 0.589 |

BM25 为 0 是结构性的：这些题不含任何拉丁字母或阿拉伯数字，英文索引里没有可匹配的词元。
逐题看，`s3_dev_021`—`026` 里只有 **`s3_dev_025`** 未进前 5，`first_hit_rank = 6`，
失败阶段为 `ranked_below_top5`（不是 `not_recalled`）。

## 查询模板消融（同一批 6 题，仅向量模式）

| 查询模板 | Hit@5 | MRR@5 |
|---|---:|---:|
| `Instruct: {task}\nQuery:{query}`（现行） | **83.3%** | 0.589 |
| `Query:{query}`（无指令） | 66.7% | 0.583 |
| `{query}`（裸问题） | 66.7% | **0.667** |

6 道题时 16.7 个百分点 = 1 道题，所以上表只能当方向参考：现行模板在前 5 命中上最好，
裸问题在 MRR 上略高但少命中一道。**没有一组值得替换。**

## 为什么没有做真正的模型对比

| 候选 | 状态 |
|---|---|
| `BAAI/bge-m3` | hf-mirror 上只有 `pytorch_model.bin`（pickle），按 plan 2C 禁止加载 → **不可用** |
| `intfloat/multilingual-e5-large` | 有 safetensors、MIT 许可，技术上可用；但需要改池化方式（mean vs last-token）与前后缀，且诊断显示瓶颈不在表示层，下载 2.2 GB 不划算。已下载的 543 MB 半成品已移入回收站 |
| Qwen3-Embedding 更大档位（4B/8B） | 8 GB 显存不可行 |

因此本轮把实验 C 改写为"**先诊断再决定**"，并保留了触发条件：

> 若后续在 dev 集上出现**证据完全不在候选池**（`not_recalled`）的纯中文题，再启动模型对比；
> 届时优先用 e5-base（约 1.1 GB）验证方向，而不是直接上大模型。

## 复现

```
PY=.venv-step2/Scripts/python.exe
$PY -I -X utf8 scripts/step3/evaluate_retrieval.py . --config scripts/step2/step2_config_v2.json \
    --kb step2/kb_v2 --questions step3/questions_cjk_dev.jsonl
# 模板消融：复制配置，改 embedding.query_template 后以同一命令运行（--modes vector）
```
