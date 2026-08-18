import os
import httpx
from fastapi import HTTPException

from app.shared.services.llm.base import LLMStrategy


class AnthropicStrategy(LLMStrategy):
    """Anthropic Claude API integration."""

    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY", "")
        self.url = "https://api.anthropic.com/v1/messages"

    async def generate_text(self, prompt: str) -> str:
        if not self.api_key:
            raise HTTPException(
                status_code=503,
                detail="ANTHROPIC_API_KEY not configured",
            )

        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.post(
                self.url,
                headers={
                    "x-api-key": self.api_key,
                    "anthropic-version": "2023-06-01",
                    "content-type": "application/json",
                },
                json={
                    "model": "claude-3-5-sonnet-20241022",
                    "max_tokens": 200,
                    "messages": [{"role": "user", "content": prompt}],
                },
            )
            response.raise_for_status()
            data = response.json()

            return "".join(
                block.get("text", "")
                for block in data.get("content", [])
                if block.get("type") == "text"
            ).strip()