import os

class Settings:
    API_NAME: str = "HealthSearch"
    API_VERSION: str = "1.0.0"
    API_KEY: str = os.getenv("HEALTHSEARCH_API_KEY", "super-secret-demo-key")

    # Embedding backend: "model" uses sentence-transformers; "mock" uses deterministic random vectors
    EMBEDDING_BACKEND: str = os.getenv("EMBEDDING_BACKEND", "mock")
    EMBEDDING_MODEL_NAME: str = os.getenv("EMBEDDING_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")
    EMBEDDING_DIM: int = int(os.getenv("EMBEDDING_DIM", "384"))  # used by mock

    # Safety / limits
    MAX_NOTE_LEN: int = int(os.getenv("MAX_NOTE_LEN", "5000"))
    TOP_K: int = int(os.getenv("TOP_K", "3"))

settings = Settings()
