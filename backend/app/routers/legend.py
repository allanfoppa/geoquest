import os

import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/legend", tags=["legend"])

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"


class LegendRequest(BaseModel):
    treasure_name: str
    biome: str
    language: str = "en"  # Optional, defaults to English


class LegendResponse(BaseModel):
    legend: str


@router.post("/", response_model=LegendResponse)
async def generate_legend(payload: LegendRequest):
    """Generate a short flavor-text legend for a treasure using an LLM.

    This is a stand-in for the job posting's "AI/ML integration" bullet:
    a thin RESTful wrapper around a model call, decoupled from the map
    and hunting logic above.
    """
    if not ANTHROPIC_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="ANTHROPIC_API_KEY not configured — set it to enable this endpoint",
        )

    prompt = (
        f"Write a two-sentence, playful treasure-hunt legend for a treasure "
        f"called '{payload.treasure_name}' hidden in a {payload.biome} biome."
        f"The treasure-hunt legend should be in {payload.language}."
    )

    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.post(
            ANTHROPIC_URL,
            headers={
                "x-api-key": ANTHROPIC_API_KEY,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
            json={
                "model": "claude-sonnet-4-6",
                "max_tokens": 200,
                "messages": [{"role": "user", "content": prompt}],
            },
        )
    response.raise_for_status()
    data = response.json()
    legend_text = "".join(
        block.get("text", "") for block in data.get("content", []) if block.get("type") == "text"
    )
    return LegendResponse(legend=legend_text.strip())
