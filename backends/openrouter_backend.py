import os
import requests
from .base import AIBackend


class OpenRouterBackend(AIBackend):
    name = "OpenRouter"

    def __init__(self, model: str = "meta-llama/llama-3.1-8b-instruct:free"):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            raise RuntimeError("OPENROUTER_API_KEY not set. Add it to your .env file.")
        self.model = model
        self.history: list[dict] = []

    def generate(self, prompt: str, history: list[dict] | None = None) -> str:
        self.history.append({"role": "user", "content": prompt})
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={"model": self.model, "messages": self.history},
            timeout=60,
        )
        response.raise_for_status()
        reply = response.json()["choices"][0]["message"]["content"]
        self.history.append({"role": "assistant", "content": reply})
        return reply
