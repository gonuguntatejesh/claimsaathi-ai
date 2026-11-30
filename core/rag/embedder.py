"""
Local embedding model for multilingual text.

Uses sentence-transformers to load BAAI/bge-m3 (or a fallback model).
The model is loaded once and cached in memory.
"""

from sentence_transformers import SentenceTransformer

# ---- Model constant — change this to swap models ----
EMBEDDING_MODEL = "BAAI/bge-m3"
# Fallback (much smaller, ~470 MB): "intfloat/multilingual-e5-small"

_model = None


def _get_model() -> SentenceTransformer:
    """Load the embedding model once and cache it."""
    global _model
    if _model is None:
        print(
            f"Loading embedding model '{EMBEDDING_MODEL}' "
            f"(first run will download it — this may take a few minutes)..."
        )
        try:
            _model = SentenceTransformer(EMBEDDING_MODEL)
        except Exception as e:
            raise RuntimeError(
                f"Could not load embedding model '{EMBEDDING_MODEL}'. "
                f"Make sure sentence-transformers and torch are installed. "
                f"Details: {e}"
            )
        print("Embedding model loaded.")
    return _model


def embed_texts(texts: list[str]) -> list[list[float]]:
    """
    Embed a list of document texts.

    Returns a list of embedding vectors (each is a list of floats).
    """
    if not texts:
        return []
    model = _get_model()
    embeddings = model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
    return embeddings.tolist()


def embed_query(query: str) -> list[float]:
    """
    Embed a single search query.

    Returns one embedding vector as a list of floats.
    """
    model = _get_model()
    embedding = model.encode(query, normalize_embeddings=True, show_progress_bar=False)
    return embedding.tolist()
