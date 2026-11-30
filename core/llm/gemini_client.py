"""
Gemini API client with retry and backoff for rate-limit errors.
"""

import time
from google import genai
from google.genai import types as genai_types
from core.config import GEMINI_API_KEY, GEMINI_MODEL

MAX_RETRIES = 3
RETRY_DELAYS = [2, 5, 10]  # seconds


def ask_gemini(prompt: str, system_prompt: str = "") -> str:
    """
    Send a text prompt to Gemini and return the reply text.

    Args:
        prompt: The user message / question.
        system_prompt: Optional system instruction for the LLM.

    Retries on rate-limit errors with short backoff.
    Returns a friendly message on other errors instead of crashing.
    """
    client = genai.Client(api_key=GEMINI_API_KEY)

    config = None
    if system_prompt:
        config = genai_types.GenerateContentConfig(
            system_instruction=system_prompt,
        )

    for attempt in range(MAX_RETRIES):
        try:
            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
                config=config,
            )
            return response.text or "No reply text returned by Gemini."

        except Exception as e:
            msg = str(e).lower()

            # Rate limit — retry with backoff
            if any(kw in msg for kw in ["429", "quota", "rate", "resource_exhausted"]):
                if attempt < MAX_RETRIES - 1:
                    time.sleep(RETRY_DELAYS[attempt])
                    continue
                return (
                    "Gemini error: Free-tier rate limit or quota reached. "
                    "Please wait a moment and try again."
                )

            # Auth errors
            if any(kw in msg for kw in ["api_key", "api key", "401", "403", "permission"]):
                return (
                    "Gemini error: Your API key looks invalid or does not have permission. "
                    "Please check GEMINI_API_KEY in .env."
                )

            # Network errors
            if any(kw in msg for kw in ["connect", "network", "timeout", "dns", "getaddrinfo"]):
                return (
                    "Gemini error: Could not reach the internet. "
                    "Please check your connection and try again."
                )

            # Unknown error
            return f"Gemini error: Something went wrong ({type(e).__name__}). Please try again."

    return "Gemini error: Could not get a reply after multiple attempts."
