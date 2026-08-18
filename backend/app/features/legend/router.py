import os
from typing import Dict, Type
from fastapi import APIRouter, HTTPException

from app.features.legend.schemas import LegendRequest, LegendResponse
from app.shared.services.llm.base import LLMStrategy
from app.shared.services.llm.strategies.anthropic import AnthropicStrategy
from app.shared.services.llm.strategies.gemini import GeminiStrategy

router = APIRouter(prefix="/legend", tags=["legend"])

STRATEGIES: Dict[str, Type[LLMStrategy]] = {
    "anthropic": AnthropicStrategy,
    "gemini": GeminiStrategy,
}


@router.post("/", response_model=LegendResponse)
async def generate_legend(payload: LegendRequest):
    """Generate a short flavor-text legend for a treasure using the active LLM strategy."""
    provider = os.getenv("LLM_PROVIDER", "gemini").lower()
    strategy_class = STRATEGIES.get(provider)

    if not strategy_class:
        raise HTTPException(
            status_code=500,
            detail=f"Unsupported LLM provider: '{provider}'",
        )

    strategy: LLMStrategy = strategy_class()

    prompt = (
        f"Write a two-sentence, playful treasure-hunt legend for a treasure "
        f"called '{payload.treasure_name}' hidden in a {payload.biome} biome."
    )

    legend_text = await strategy.generate_text(prompt)

    return LegendResponse(legend=legend_text)