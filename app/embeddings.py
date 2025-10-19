import hashlib
import numpy as np
from .config import settings

_model = None

def _lazy_load_model():
    global _model
    if _model is not None:
        return _model
    # Load only if asked for real model
    if settings.EMBEDDING_BACKEND == "model":
        from sentence_transformers import SentenceTransformer  # heavy import gated
        _model = SentenceTransformer(settings.EMBEDDING_MODEL_NAME)
    else:
        _model = "mock"
    return _model

def embed_text(text: str) -> np.ndarray:
    """
    Returns a 1-D np.ndarray embedding vector.
    - 'model' => sentence-transformers
    - 'mock'  => deterministic pseudo-random vector (stable for same text)
    """
    mdl = _lazy_load_model()
    if mdl == "mock":
        # Deterministic: seed from SHA1(text); produce unit-normalized vector
        h = hashlib.sha1(text.encode("utf-8")).digest()
        seed = int.from_bytes(h[:8], "big") & 0x7FFF_FFFF
        rng = np.random.default_rng(seed)
        v = rng.normal(size=(settings.EMBEDDING_DIM,)).astype(np.float32)
        v /= (np.linalg.norm(v) + 1e-12)
        return v
    # Real model path
    v = _model.encode([text], convert_to_numpy=True)[0].astype(np.float32)
    v /= (np.linalg.norm(v) + 1e-12)
    return v
