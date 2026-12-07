"""Shared pieces for the Step 2 indexes and retriever: BM25 tokenizer, BM25 scorer, embedder.

The same functions are used at build time and query time, so documents and queries are always
tokenised / encoded with one configuration. Nothing here is loaded from pickle: the BM25 index
is plain JSON, the vectors are a .npy array (allow_pickle=False) and the FAISS index is rebuilt
from that array at load time.
"""
import hashlib
import json
import math
import re
import unicodedata
from pathlib import Path

import numpy as np

BM25_TOKENIZER_VERSION = "step2-bm25-tok-1.0"
# Domain terms keep their internal hyphen / plus / digits as one token in addition to the parts,
# so 'CI-NEB', 'Zeo++', 'PBE0', '6-31G(d)', 'i-PI' and 'GGA+U' match exactly and partially.
WORD = r"[^\W_]+"           # letters (Latin, Greek, Å ...) and digits, no CJK (handled separately)
TERM = re.compile(r"%s(?:[-+./]%s)*\+*(?:\([a-z0-9,]+\))?" % (WORD, WORD))
NUMBER = re.compile(r"\d+(?:[.,]\d+)*")
CJK = re.compile(r"[㐀-䶿一-鿿]+")
STOP = {"the", "a", "an", "of", "and", "or", "in", "on", "for", "to", "with", "by", "is", "are", "was",
        "were", "be", "as", "at", "from", "that", "this", "which", "we", "it", "its", "these", "those",
        "can", "has", "have", "been", "into", "than", "also", "such", "using", "used", "our"}


def sha256_file(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_jsonl(path):
    with Path(path).open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def normalise(text):
    """NFKC, unify minus/dash glyphs and the split Angstrom ('˚A' -> 'Å'), lower-case."""
    text = text.replace("˚A", "Å").replace("˚ A", "Å")        # before NFKC, which splits U+02DA
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("−", "-").replace("–", "-").replace("‐", "-")
    return text.lower()


def bm25_tokens(text):
    """Latin/digit terms (whole term + its hyphen/plus parts), CJK character bigrams + unigrams."""
    text = normalise(text)
    out = []
    latin = CJK.sub(" ", text)
    for m in TERM.finditer(latin):
        term = m.group(0)
        if NUMBER.fullmatch(term):          # 5.4.4, 3.25, 520: keep whole, do not split into digits
            out.append(term)
            continue
        parts = [p for p in re.split(r"[-+./()]", term) if p]
        if len(parts) > 1 or term != (parts[0] if parts else term):
            out.append(term)
        for p in parts:
            if p not in STOP:
                out.append(p)
    for m in CJK.finditer(text):
        run = m.group(0)
        out.extend(run)
        out.extend(run[i:i + 2] for i in range(len(run) - 1))
    return out


class BM25:
    """Okapi BM25 over pre-tokenised documents; index serialised as JSON."""

    def __init__(self, k1, b, doc_tokens=None, data=None):
        self.k1, self.b = k1, b
        if data is not None:
            self.ids, self.lengths, self.postings = data["ids"], data["lengths"], data["postings"]
        else:
            self.ids = list(range(len(doc_tokens)))
            self.lengths = [len(t) for t in doc_tokens]
            self.postings = {}
            for i, toks in enumerate(doc_tokens):
                tf = {}
                for t in toks:
                    tf[t] = tf.get(t, 0) + 1
                for t, n in tf.items():
                    self.postings.setdefault(t, []).append([i, n])
        self.n = len(self.lengths)
        self.avgdl = sum(self.lengths) / max(1, self.n)

    def idf(self, term):
        df = len(self.postings.get(term, ()))
        return math.log(1 + (self.n - df + 0.5) / (df + 0.5))

    def scores(self, query_tokens):
        scores = np.zeros(self.n, dtype=np.float64)
        for term in set(query_tokens):
            plist = self.postings.get(term)
            if not plist:
                continue
            idf = self.idf(term)
            for i, tf in plist:
                denom = tf + self.k1 * (1 - self.b + self.b * self.lengths[i] / self.avgdl)
                scores[i] += idf * tf * (self.k1 + 1) / denom
        return scores

    def to_json(self):
        return dict(k1=self.k1, b=self.b, ids=self.ids, lengths=self.lengths, postings=self.postings,
                    tokenizer_version=BM25_TOKENIZER_VERSION)


class Embedder:
    """Embedding model wrapper. Pooling is configurable: Qwen3-Embedding uses last-token pooling
    and an instruction template; BGE-M3 uses CLS pooling and no prefix. Weights are loaded from
    safetensors only, and both weight and tokenizer hashes are checked against the config."""

    def __init__(self, emb_cfg, root):
        import torch
        from transformers import AutoModel, AutoTokenizer
        self.torch = torch
        model_dir = Path(root) / emb_cfg["model_dir"]
        weights = model_dir / "model.safetensors"
        if sha256_file(weights) != emb_cfg["weights_sha256"]:
            raise SystemExit("embedding weights sha256 mismatch: %s" % weights)
        if sha256_file(model_dir / "tokenizer.json") != emb_cfg["tokenizer_sha256"]:
            raise SystemExit("embedding tokenizer sha256 mismatch")
        self.cfg = emb_cfg
        # CLS pooling needs the CLS token at position 0 -> right padding; last-token pooling
        # needs the final real token at the end -> left padding (Qwen3 recipe).
        pad_side = "right" if (emb_cfg.get("pooling") or "").lower() == "cls" else "left"
        self.tok = AutoTokenizer.from_pretrained(str(model_dir), padding_side=pad_side, local_files_only=True)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        dtype = getattr(torch, emb_cfg["dtype"])
        self.model = AutoModel.from_pretrained(str(model_dir), dtype=dtype, use_safetensors=True,
                                               local_files_only=True).to(self.device).eval()

    def _encode(self, texts, max_tokens):
        torch = self.torch
        out = []
        bs = self.cfg["batch_size"]
        for i in range(0, len(texts), bs):
            batch = self.tok(texts[i:i + bs], padding=True, truncation=False, return_tensors="pt")
            if batch["input_ids"].shape[1] > max_tokens:
                raise SystemExit("input longer than %d tokens; refusing to truncate" % max_tokens)
            batch = batch.to(self.device)
            with torch.no_grad():
                hidden = self.model(**batch).last_hidden_state
            pooling = (self.cfg.get("pooling") or "last_token").lower()
            if pooling == "cls":
                vec = hidden[:, 0]
            else:
                vec = hidden[:, -1]                    # left padding: last position is the last token
            vec = torch.nn.functional.normalize(vec.float(), p=2, dim=1)
            out.append(vec.cpu().numpy().astype(np.float32))
        return np.concatenate(out, axis=0) if out else np.zeros((0, self.cfg["dimension"]), np.float32)

    def token_embeddings(self, texts, max_tokens=1024):
        """Per-token embeddings, L2-normalised. Used only by the 3C-E late-interaction
        reranker; nothing about the stored vectors changes."""
        torch = self.torch
        out = []
        bs = self.cfg["batch_size"]
        for i in range(0, len(texts), bs):
            batch = self.tok(texts[i:i + bs], padding=True, truncation=False, return_tensors="pt")
            if batch["input_ids"].shape[1] > max_tokens:
                raise SystemExit("input longer than %d tokens; refusing to truncate" % max_tokens)
            mask = batch["attention_mask"].to(self.device)
            batch = batch.to(self.device)
            with torch.no_grad():
                hidden = self.model(**batch).last_hidden_state.float()
            hidden = torch.nn.functional.normalize(hidden, p=2, dim=2)
            for row, m in zip(hidden, mask):
                out.append(row[m.bool()].cpu().numpy().astype(np.float32))
        return out

    def documents(self, texts, max_tokens):
        return self._encode([self.cfg["document_prefix"] + t for t in texts], max_tokens + 2)

    def queries(self, texts):
        tmpl, task = self.cfg["query_template"], self.cfg["query_task"]
        return self._encode([tmpl.format(task=task, query=q) for q in texts], 1024)
