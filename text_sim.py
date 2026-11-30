"""Semantic text similarity.
Backend 1 (pretrained): Sentence-Transformers (all-MiniLM-L6-v2 by default).
Backend 2 (fallback, NOT semantic): hashed character n-gram vectors. Used only when sentence-transformers
or its weights are unavailable, so that the app still runs. The active backend is shown in Admin > AI Status."""
import logging
import os

import numpy as np

log = logging.getLogger(__name__)
_model = None
_backend = None


def backend():
    global _model, _backend
    if _backend:
        return _backend
    if os.getenv("USE_SENTENCE_TRANSFORMERS", "1") == "1":
        try:
            from sentence_transformers import SentenceTransformer
            _model = SentenceTransformer(os.getenv("ST_MODEL", "sentence-transformers/all-MiniLM-L6-v2"))
            _backend = "sentence-transformers"
            return _backend
        except Exception as e:  # missing package, no weights, offline...
            log.warning("Sentence-Transformers unavailable (%s). Using hashed n-gram fallback.", e)
    _backend = "hashing-ngram-fallback"
    return _backend


def embed(texts):
    """Return an L2-normalised float matrix (n, d)."""
    texts = [t or "" for t in texts]
    if backend() == "sentence-transformers":
        return np.asarray(_model.encode(texts, normalize_embeddings=True, show_progress_bar=False))
    from sklearn.feature_extraction.text import HashingVectorizer
    hv = HashingVectorizer(n_features=2048, analyzer="char_wb", ngram_range=(3, 5), alternate_sign=False, norm="l2")
    return hv.transform([t.lower() for t in texts]).toarray()


def similarity(a, b):
    v = embed([a, b])
    return float(max(0.0, min(1.0, v[0] @ v[1])))


def rank(query, candidates):
    """Cosine similarity of query against list of texts -> numpy array."""
    if not candidates:
        return np.array([])
    v = embed([query] + list(candidates))
    return v[1:] @ v[0]
