# 本地模型清单

所有模型都由本项目脚本直接加载本地文件，不依赖运行时下载。

## 下载与校验

权重不随代码仓库分发。接收方按下面的命令放到 `models/`：

```bash
pip install -U huggingface_hub
export HF_ENDPOINT=https://hf-mirror.com

hf download Qwen/Qwen3-Embedding-0.6B   --revision 97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3   --local-dir models/Qwen3-Embedding-0.6B

hf download BAAI/bge-reranker-v2-m3   --local-dir models/bge-reranker-v2-m3
```

校验：

```bash
sha256sum models/Qwen3-Embedding-0.6B/model.safetensors   # 0437e45c...e23fd
sha256sum models/bge-reranker-v2-m3/model.safetensors     # d9e3e081...b5286
```

哈希不一致时不要启动检索：嵌入模型的哈希会在加载时强制校验，重排模型只在文件存在性上检查。

## Qwen3-Embedding-0.6B（检索用）

| 项 | 值 |
|---|---|
| 路径 | `models/Qwen3-Embedding-0.6B/`（约 1.2 GB） |
| 来源 | hf-mirror.com（huggingface.co 镜像），`Qwen/Qwen3-Embedding-0.6B` |
| revision | `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3` |
| 许可 | Apache-2.0 |
| 权重 sha256 | `0437e45c94563b09e13cb7a64478fc406947a93cb34a7e05870fc8dcd48e23fd` |
| 使用者 | `scripts/step2/build_indexes.py`、`scripts/step2/retrieve.py` |

加载时会校验权重与 tokenizer 的 sha256（见 `scripts/step2/step2_config_v3.json` 的 `embedding` 段）。

## bge-reranker-v2-m3（cross-encoder 重排）

| 项 | 值 |
|---|---|
| 路径 | `models/bge-reranker-v2-m3/`（约 2.3 GB） |
| 来源 | hf-mirror.com（huggingface.co 镜像），`BAAI/bge-reranker-v2-m3` |
| 许可 | Apache-2.0（以模型卡为准） |
| 权重 sha256 | `d9e3e081faff1eefb84019509b2f5558fd74c1a05a2c7db22f74174fcedb5286` |
| 使用者 | `scripts/db/crossencoder.py`、`scripts/db/retrieval_service.py` |
| 运行方式 | safetensors，fp16，512 token 截断；长卡按 1800 字窗口取最高分 |

加载顺序注意：先加载 reranker、再加载嵌入模型；反过来在本机会间歇性 `access violation`。
