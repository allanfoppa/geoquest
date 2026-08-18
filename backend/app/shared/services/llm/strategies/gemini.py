import os
import httpx
from fastapi import HTTPException

from app.shared.services.llm.base import LLMStrategy


class GeminiStrategy(LLMStrategy):
    """Google Gemini API integration."""

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY", "")
        self.url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

    async def generate_text(self, prompt: str) -> str:
        if not self.api_key:
            raise HTTPException(
                status_code=503,
                detail="GEMINI_API_KEY not configured",
            )

        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.post(
                f"{self.url}?key={self.api_key}",
                headers={"content-type": "application/json"},
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"maxOutputTokens": 200},
                },
            )
            response.raise_for_status()
            data = response.json()

            try:
                candidates = data.get("candidates", [])
                parts = candidates[0].get("content", {}).get("parts", [])
                return "".join(part.get("text", "") for part in parts).strip()
            except (IndexError, KeyError, AttributeError):
                return ""