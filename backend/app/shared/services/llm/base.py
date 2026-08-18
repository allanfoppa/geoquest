from abc import ABC, abstractmethod


class LLMStrategy(ABC):
    """Abstract base class for LLM strategies."""

    @abstractmethod
    async def generate_text(self, prompt: str) -> str:
        """Generate text from a prompt."""
        pass