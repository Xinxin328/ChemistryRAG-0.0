"""Cross-encoder reranker (BGE-Reranker-v2-m3) for heterogeneous candidates.

A cross-encoder reads (query, candidate) jointly, so chunk text and short table/formula
cards are judged on the same scale — which late-interaction cannot do (short texts win on
MaxSim). Weights are safetensors; no pickle is loaded.

Usage as a module:
    ce = CrossEncoder(ROOT / "models/bge-reranker-v2-m3")
    scores = ce.score("query", ["candidate 1", "candidate 2"])
"""
from pathlib import Path

import numpy as np


class CrossEncoder:
    def __init__(self, model_dir, max_length=512, batch_size=16, dtype="float16"):
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer
        self.torch = torch
        self.max_length = max_length
        self.batch_size = batch_size
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        weights = Path(model_dir) / "model.safetensors"
        if not weights.is_file():
            raise SystemExit("missing %s (safetensors only)" % weights)
        self.tok = AutoTokenizer.from_pretrained(str(model_dir), local_files_only=True)
        torch_dtype = getattr(torch, dtype) if self.device == "cuda" else torch.float32
        self.model = AutoModelForSequenceClassification.from_pretrained(
            str(model_dir), use_safetensors=True, local_files_only=True,
            torch_dtype=torch_dtype).to(self.device).eval()

    def score(self, query, texts):
        if not texts:
            return []
        out = []
        with self.torch.no_grad():
            for i in range(0, len(texts), self.batch_size):
                batch = texts[i:i + self.batch_size]
                enc = self.tok([query] * len(batch), batch, padding=True, truncation=True,
                               max_length=self.max_length, return_tensors="pt").to(self.device)
                logits = self.model(**enc).logits.view(-1).float().cpu().numpy()
                out.extend(float(x) for x in logits)
        return out
