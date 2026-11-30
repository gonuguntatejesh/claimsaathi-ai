"""
ChromaDB vector store for ClaimSaathi AI.

Persists chunk embeddings in data/chroma/ (git-ignored).
One collection per claim_id.
"""

from pathlib import Path
import chromadb
from chromadb.errors import NotFoundError

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CHROMA_PATH = str(PROJECT_ROOT / "data" / "chroma")

_client = None


def _get_client() -> chromadb.ClientAPI:
    """Get or create a persistent ChromaDB client."""
    global _client
    if _client is None:
        _client = chromadb.PersistentClient(path=CHROMA_PATH)
    return _client


def _get_collection(claim_id: str):
    """Get or create a collection for this claim."""
    client = _get_client()
    return client.get_or_create_collection(
        name=claim_id,
        metadata={"hnsw:space": "cosine"},
    )


def add_chunks(
    claim_id: str,
    chunks: list[dict],
    embeddings: list[list[float]],
) -> int:
    """
    Store chunks and their embeddings in ChromaDB.

    Args:
        claim_id: Unique ID for this claim session.
        chunks: List of chunk dicts with keys:
            source, page_number, chunk_id, text, document_type
        embeddings: Matching list of embedding vectors.

    Returns:
        Number of chunks stored.
    """
    if not chunks or not embeddings:
        return 0

    collection = _get_collection(claim_id)

    ids = [f"{claim_id}_{idx}" for idx in range(1, len(chunks) + 1)]
    documents = [c["text"] for c in chunks]
    metadatas = [
        {
            "source": c.get("source", ""),
            "page_number": c.get("page_number", 0),
            "chunk_id": c.get("chunk_id", 0),
            "document_type": c.get("document_type", "other"),
        }
        for c in chunks
    ]

    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas,
    )
    return len(ids)


def search(
    claim_id: str,
    query_embedding: list[float],
    k: int = 6,
) -> list[dict]:
    """
    Search for the most similar chunks to a query embedding.

    Returns a list of dicts:
    {
        "text": chunk text,
        "source": source file name,
        "page_number": page number,
        "chunk_id": chunk id,
        "document_type": document type,
        "similarity": float 0-1 (higher is better),
    }
    """
    collection = _get_collection(claim_id)

    if collection.count() == 0:
        return []

    actual_k = min(k, collection.count())
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=actual_k,
        include=["documents", "metadatas", "distances"],
    )

    output = []
    for i in range(len(results["ids"][0])):
        distance = results["distances"][0][i]
        similarity = 1.0 - distance  # cosine distance -> similarity

        meta = results["metadatas"][0][i]
        output.append({
            "text": results["documents"][0][i],
            "source": meta.get("source", ""),
            "page_number": meta.get("page_number", 0),
            "chunk_id": meta.get("chunk_id", 0),
            "document_type": meta.get("document_type", "other"),
            "similarity": round(similarity, 4),
        })

    return output


def delete_claim(claim_id: str) -> None:
    """Delete the entire collection for a claim if it exists."""
    client = _get_client()
    existing_names = {getattr(col, "name", col) for col in client.list_collections()}
    if claim_id not in existing_names:
        return

    try:
        client.delete_collection(name=claim_id)
    except (NotFoundError, ValueError):
        pass  # Collection does not exist — nothing to delete
