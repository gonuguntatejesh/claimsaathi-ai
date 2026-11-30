"""
Quick test script to verify the Gemini API connection.
"""

import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parents[1])
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from core.llm.gemini_client import ask_gemini


def main() -> None:
    prompt = "Reply with one short sentence: what is health insurance?"
    reply = ask_gemini(prompt)
    print(reply)


if __name__ == "__main__":
    main()
