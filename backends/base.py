from abc import ABC, abstractmethod


class AIBackend(ABC):
    """Every backend (Gemini, OpenRouter, future ones) implements this."""

    name: str = "base"

    @abstractmethod
    def generate(self, prompt: str, history: list[dict] | None = None) -> str:
        """Send a prompt (+ optional conversation history) and return the reply text."""
        raise NotImplementedError
