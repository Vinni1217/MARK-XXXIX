from .gemini_backend import GeminiBackend
from .openrouter_backend import OpenRouterBackend

AVAILABLE_BACKENDS = {
    "Gemini": GeminiBackend,
    "OpenRouter": OpenRouterBackend,
}


def get_backend(name: str):
    """Lazily instantiate the chosen backend (so a missing API key for
    the *other* one never blocks you from using this one)."""
    cls = AVAILABLE_BACKENDS[name]
    return cls()
