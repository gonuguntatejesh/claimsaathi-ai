"""
Retriever: embeds a question and searches ChromaDB for matching chunks.
"""

from core.rag.embedder import embed_query
from core.rag.vector_store import search


def retrieve(
    claim_id: str,
    question: str,
    k: int = 6,
) -> list[dict]:
    """
    Retrieve the top-k most relevant chunks for a question.

    Returns a list of dicts with:
        text, source, page_number, chunk_id, document_type, similarity
    Sorted by similarity (highest first).
    """
    query_embedding = embed_query(question)
    results = search(claim_id, query_embedding, k=k)
    results.sort(key=lambda r: r["similarity"], reverse=True)
    return results
