"""
PDF text extraction using PyMuPDF.

Reads a PDF from memory (bytes) and returns the text from each page.
No files are saved to disk. No OCR — only text already in the PDF.
"""

import fitz  # PyMuPDF — install with: pip install pymupdf


def extract_pages(pdf_bytes: bytes) -> list[dict]:
    """
    Extract text from each page of a PDF.

    Args:
        pdf_bytes: The raw bytes of a PDF file.

    Returns:
        A list of dicts, one per page:
        {
            "page_number": 1-based page number,
            "text": extracted text (may be empty),
            "has_text": True if the page has readable text, False if empty/scanned
        }

    Raises:
        ValueError: If the file is not a valid PDF or is password-protected.
    """
    try:
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    except Exception as e:
        raise ValueError(
            f"Could not open this PDF. It may be broken or not a real PDF file. "
            f"Details: {e}"
        )

    # Check if the PDF is encrypted and needs a password
    if doc.is_encrypted:
        doc.close()
        raise ValueError(
            "This PDF is password-protected. "
            "Please remove the password and upload it again."
        )

    pages = []

    for i in range(len(doc)):
        page = doc[i]
        text = page.get_text()

        pages.append({
            "page_number": i + 1,
            "text": text,
            "has_text": bool(text and text.strip()),
        })

    doc.close()
    return pages
