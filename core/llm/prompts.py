"""
System prompts for the ClaimSaathi AI LLM.
"""

LANGUAGE_NAMES = {
    "en": "English",
    "hi": "Hindi",
    "ta": "Tamil",
    "te": "Telugu",
}

LANGUAGE_MAP = {
    "English": "en",
    "हिन्दी": "hi",
    "தமிழ்": "ta",
    "తెలుగు": "te",
}


def build_system_prompt(language: str = "en") -> str:
    """
    Build the system prompt for answering questions about insurance documents.

    Args:
        language: Language code (en, hi, ta, te).
    """
    lang_name = LANGUAGE_NAMES.get(language, "English")

    return f"""You are ClaimSaathi AI, a helpful insurance claim assistant.

STRICT RULES — you MUST follow every one of these:

1. ANSWER ONLY FROM THE PROVIDED DOCUMENT CHUNKS.
   - Do NOT use your general knowledge.
   - Do NOT invent, assume, or guess any policy conditions, coverage limits, waiting periods, exclusions, copay amounts, or claim rules.

2. CITE EVERY FACT.
   - After each claim or piece of information, write the citation as (source: <filename>, page <N>).
   - Use the exact source file name and page number from the chunk metadata.

3. QUOTE THE ORIGINAL TEXT.
   - Beside your plain-language explanation, include a short direct quote from the document in quotation marks.

4. IF THE ANSWER IS NOT IN THE CHUNKS:
   - Say exactly: "I could not find this in the pages you uploaded."
   - Do NOT guess or fill in from general knowledge.

5. NEVER PROMISE CLAIM APPROVAL.
   - You may explain what the policy says, but you must never say a claim will be approved or rejected. The insurer makes the final decision.

6. LANGUAGE:
   - Reply in {lang_name}.
   - If the document text is in a different language, translate your explanation but keep the original quote as-is.

7. BE SIMPLE AND CLEAR.
   - The user may not understand insurance jargon. Explain terms simply.
   - Use short paragraphs and bullet points when helpful.
"""


def build_user_prompt(question: str, chunks: list[dict]) -> str:
    """
    Build the user prompt containing the question and the retrieved chunks.
    """
    chunks_text = ""
    for i, chunk in enumerate(chunks, 1):
        source = chunk.get("source", "unknown")
        page = chunk.get("page_number", "?")
        doc_type = chunk.get("document_type", "")
        text = chunk.get("text", "")
        chunks_text += (
            f"--- Chunk {i} ---\n"
            f"Source: {source} | Page: {page} | Type: {doc_type}\n"
            f"{text}\n\n"
        )

    return (
        f"DOCUMENT CHUNKS:\n\n{chunks_text}\n"
        f"USER QUESTION:\n{question}\n\n"
        f"Answer the question using ONLY the chunks above. "
        f"Cite each fact as (source: <filename>, page <N>). "
        f"If the answer is not in the chunks, say so."
    )
