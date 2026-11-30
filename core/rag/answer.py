"""
Answer pipeline: retrieves chunks, calls the LLM, returns answer with citations.
"""

from core.llm.gemini_client import ask_gemini
from core.llm.prompts import build_system_prompt, build_user_prompt, LANGUAGE_MAP
from core.rag.retriever import retrieve

# Minimum similarity score — chunks below this are ignored
MIN_SIMILARITY = 0.30


def answer_question(
    claim_id: str,
    question: str,
    language: str = "English",
) -> dict:
    """
    Answer a question about uploaded insurance documents.

    Args:
        claim_id: The claim session ID.
        question: The user's question.
        language: Display language name (English, हिन्दी, தமிழ், తెలుగు).

    Returns:
        {
            "answer": str,
            "citations": [{"source": str, "page_number": int, "text": str}],
            "found": bool,
        }
    """
    # 1. Retrieve relevant chunks
    chunks = retrieve(claim_id, question, k=6)

    # 2. Filter by minimum similarity
    good_chunks = [c for c in chunks if c["similarity"] >= MIN_SIMILARITY]

    if not good_chunks:
        return {
            "answer": "",
            "citations": [],
            "found": False,
        }

    # 3. Build prompts
    lang_code = LANGUAGE_MAP.get(language, "en")
    system_prompt = build_system_prompt(lang_code)
    user_prompt = build_user_prompt(question, good_chunks)

    # 4. Call the LLM
    answer_text = ask_gemini(user_prompt, system_prompt=system_prompt)

    # 5. Build citations from the chunks that were provided
    citations = [
        {
            "source": c["source"],
            "page_number": c["page_number"],
            "text": c["text"],
        }
        for c in good_chunks
    ]

    return {
        "answer": answer_text,
        "citations": citations,
        "found": True,
    }
