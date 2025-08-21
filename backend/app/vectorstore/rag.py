from typing import List, Tuple
import numpy as np

# Minimal in-memory vector store with cosine similarity for demo purposes

class SimpleVectorStore:
    def __init__(self):
        self.docs: List[str] = []
        self.vecs: np.ndarray | None = None

    def _embed(self, text: str) -> np.ndarray:
        # deterministic toy embedding: bag of char codes
        v = np.zeros(128, dtype=float)
        for ch in text.lower():
            idx = ord(ch) % 128
            v[idx] += 1.0
        # normalize
        n = np.linalg.norm(v) or 1.0
        return v / n

    def add(self, texts: List[str]):
        new_vecs = np.vstack([self._embed(t) for t in texts]) if texts else np.zeros((0, 128))
        self.docs.extend(texts)
        if self.vecs is None:
            self.vecs = new_vecs
        else:
            self.vecs = np.vstack([self.vecs, new_vecs])

    def search(self, query: str, k: int = 3) -> List[Tuple[str, float]]:
        if self.vecs is None or not len(self.docs):
            return []
        q = self._embed(query)
        sims = (self.vecs @ q) / (np.linalg.norm(self.vecs, axis=1) + 1e-8)
        idxs = np.argsort(-sims)[:k]
        return [(self.docs[i], float(sims[i])) for i in idxs]
