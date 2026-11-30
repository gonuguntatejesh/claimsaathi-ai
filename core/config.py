"""
Configuration loader for ClaimSaathi AI.

Loads environment variables from the .env file without ever printing secrets.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the project root folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "").strip()

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please add GEMINI_API_KEY=your_key to your .env file."
    )

if not GEMINI_MODEL:
    raise ValueError(
        "GEMINI_MODEL is missing. Please add GEMINI_MODEL=your_model to your .env file."
    )
