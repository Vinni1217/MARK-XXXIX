import os
import google.generativeai as genai
from .base import AIBackend


class GeminiBackend(AIBackend):
    name = "Gemini"

    def __init__(self, model: str = "gemini-1.5-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY not set. Add it to your .env file.")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)
        self.chat = self.model.start_chat(history=[])

    def generate(self, prompt: str, history: list[dict] | None = None) -> str:
        response = self.chat.send_message(prompt)
        return response.text
