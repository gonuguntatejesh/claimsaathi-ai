# Development Status — ClaimSaathi AI

> Update this file after every work session.

---

## Completed Work

| Phase | Task | Status | Tested? |
|-------|------|--------|---------|
| 1 | Folder skeleton, placeholder files, .gitignore | ✅ Done | ✅ Yes |
| 1 | Python 3.13, Git, .venv, Streamlit 1.67.0 installed | ✅ Done | ✅ Yes |
| 1 | GitHub repo created (private) | ✅ Done | ✅ Yes |
| 2 | Blue-green theme in .streamlit/config.toml | ✅ Done | ✅ Yes |
| 2 | Homepage: hero banner, "How it works", 6 category cards, disclaimer | ✅ Done | ✅ Yes |
| 2 | Health card opens intake page (policyholder, claim type, language form) | ✅ Done | ✅ Yes |
| 2 | Upload page: multi-file uploader, document type labels, summary (interface only, nothing saved) | ✅ Done | ✅ Yes |
| 2 | Language switcher (EN/HI/TA/TE), `app/components/language.py` (`t(key)`), i18n JSON files, session memory for intake & upload labels, placeholder pages (Analysis, Readiness, Ask with disabled mic button, Action Plan), full translation of visible text | ✅ Done | ✅ Yes |
| 3 | `core/documents/pdf_reader.py` (`extract_pages`) and PDF text preview on Upload page | ✅ Done | ✅ Yes (1-page digital PDF) |
| 3 | `core/documents/chunker.py` (`chunk_pages`, ~800 chars, ~100 overlap) and chunk preview on Upload page | ✅ Done | ✅ Yes (1-page digital PDF) |
| 3 | Fix: `sys.path` so the Upload page can import from `core/` | ✅ Done | ✅ Yes |
| 3 | `requirements.txt`: `streamlit`, `pymupdf` | ✅ Done | ✅ Yes |

**Phase 1: ✅ Complete**
**Phase 2: ✅ Complete**
**Phase 3: 🔧 About 60%**
**Phase 4: ⏳ Not started**

GitHub: https://github.com/gonuguntatejesh/claimsaathi-ai (private)

---

## Decisions

- **Budget:** All tools must be free (Rs 0).
- **Proposed providers (awaiting approval, not installed yet):**
  - LLM: Gemini free tier (backup: Groq free plan)
  - Embeddings: BGE-M3 running locally (fallback: `multilingual-e5-small`)
- **Free-tier rule:** Use only blank or fake documents, never real personal records, because free-tier prompts may be used by the provider to improve products.
- **Frontend:** Streamlit with custom HTML/CSS. AI logic stays in `core/`, separate from the UI.
- **Languages:** English, Hindi, Tamil, Telugu. Voice assistant in Phase 6.
- **Run command:** `.\.venv\Scripts\python.exe -m streamlit run app/main.py`

---

## Open risks

- Python 3.13 may cause package compatibility problems later. **Fallback:** install Python 3.12.
- BGE-M3 needs PyTorch; not yet checked on Python 3.13. **Fallback:** Python 3.12 or `multilingual-e5-small`.
- Free-tier limits change often; check the live limits in your own account.
- Hindi, Tamil, and Telugu text are drafts that need native-speaker review.
- Remember to activate `.venv` in every new terminal.

---

## Pending Work

- [ ] Approve provider choice, then get a Gemini API key and put it ONLY in `.env`
- [ ] Test: multi-page PDF, scanned PDF, broken or password-protected PDF
- [ ] OCR for scans and photos
- [ ] Sidebar label "main" → "Home"
- [ ] Phase 4: embeddings, ChromaDB, Ask page with page citations

---

## Next Step

Approve provider choice, then get a Gemini API key and put it ONLY in `.env`.

---

## Handoff for a new chat

- **Project:** ClaimSaathi AI (multilingual AI-powered insurance claim assistance platform, starting with Health Insurance)
- **Current phase:** Phase 2 complete, Phase 3 about 60%, Phase 4 not started
- **How to run the app:** `.\.venv\Scripts\python.exe -m streamlit run app/main.py`
- **Exact next step:** Approve provider choice (Gemini free tier + local BGE-M3), then get a Gemini API key and put it ONLY in `.env`.
