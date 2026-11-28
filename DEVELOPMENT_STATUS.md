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

GitHub: https://github.com/gonuguntatejesh/claimsaathi-ai (private)

---

## Decisions

- **Frontend:** Streamlit with custom HTML/CSS. A React or HTML/CSS/JS frontend may be proposed later but needs approval first.
- **Languages:** English, Hindi, Tamil, Telugu (`en.json`, `hi.json`, `ta.json`, `te.json` in `app/i18n/`).
- **LLM, OCR, Speech providers:** NOT chosen yet. To be compared in the relevant phases.
- **Architecture:** AI logic stays in `core/`, separate from the UI.
- **Voice assistant:** Planned for Phase 6. Mic button placeholder in the UI earlier.

---

## Issues

- Python 3.13 may cause package compatibility problems later. **Fallback:** install Python 3.12.
- Remember to activate `.venv` in every new terminal.

---

## Pending Work

- [ ] Native-speaker review of Hindi and Tamil text (Telugu to be reviewed by Tejesh)
- [ ] Tests: multi-page PDF, scanned PDF, broken or password-protected PDF
- [ ] OCR for scans and photos (compare options first)
- [ ] Sidebar label "main" → "Home"
- [ ] Phase 4: Compare LLM and embedding providers, get approval, then build RAG

---

## Next Step

Get a sample health insurance policy PDF, then Phase 4 provider comparison.
