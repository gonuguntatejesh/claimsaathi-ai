"""
Plain-Python text chunker for extracted PDF pages.

Splits each page's text into overlapping chunks so it is ready for
search and AI analysis in later phases.
"""


def _find_cut_point(text: str, start: int, max_end: int) -> int:
    """Find a clean cut point before max_end, preferring paragraphs or sentences."""
    min_cut = start + (max_end - start) // 2

    # 1. Prefer a paragraph break
    para_break = text.rfind("\n\n", min_cut, max_end)
    if para_break != -1:
        return para_break + 2

    # 2. Next prefer a single line break
    line_break = text.rfind("\n", min_cut, max_end)
    if line_break != -1:
        return line_break + 1

    # 3. Next prefer a sentence ending
    best_sentence = -1
    for ending in (". ", "? ", "! "):
        pos = text.rfind(ending, min_cut, max_end)
        if pos > best_sentence:
            best_sentence = pos
    if best_sentence != -1:
        return best_sentence + 1

    # 4. Next prefer a space between words
    space = text.rfind(" ", min_cut, max_end)
    if space != -1:
        return space + 1

    # 5. Fallback: cut right at max_end
    return max_end


def chunk_pages(
    pages: list[dict],
    source_name: str,
    chunk_size: int = 800,
    overlap: int = 100,
) -> list[dict]:
    """
    Split extracted PDF pages into overlapping text chunks.

    Args:
        pages: List of page dicts from extract_pages().
        source_name: Original file name of the PDF.
        chunk_size: Target maximum length of each chunk in characters.
        overlap: Number of characters to overlap between consecutive chunks.

    Returns:
        List of chunk dicts:
        {
            "source": source_name,
            "page_number": 1-based page number,
            "chunk_id": running number starting at 1,
            "text": chunk text,
        }
    """
    chunks = []
    chunk_id = 1

    for page in pages:
        if not page.get("has_text"):
            continue

        text = page.get("text", "").strip()
        if not text:
            continue

        page_number = page["page_number"]
        start = 0

        while start < len(text):
            if start + chunk_size >= len(text):
                chunk_text = text[start:].strip()
                if chunk_text:
                    chunks.append({
                        "source": source_name,
                        "page_number": page_number,
                        "chunk_id": chunk_id,
                        "text": chunk_text,
                    })
                    chunk_id += 1
                break

            cut = _find_cut_point(text, start, start + chunk_size)
            chunk_text = text[start:cut].strip()
            if chunk_text:
                chunks.append({
                    "source": source_name,
                    "page_number": page_number,
                    "chunk_id": chunk_id,
                    "text": chunk_text,
                })
                chunk_id += 1

            next_start = cut - overlap
            if next_start <= start:
                next_start = cut
            start = next_start

    return chunks
