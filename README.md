# MARK-XXXIX

A JARVIS-style AI desktop assistant. Phase 1: HUD UI + text/voice chat with a switchable Gemini/OpenRouter backend.

## Setup

1. Install Python 3.12 if you don't have it.
2. Open a terminal in this folder and create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and add your free API keys:
   - Gemini: https://aistudio.google.com/apikey (free tier)
   - OpenRouter: https://openrouter.ai/keys (free models available)
5. Run it:
   ```
   python main.py
   ```

## What's here (Phase 1)

- `ui/hud.html` — the arc-reactor HUD, rendered via QWebEngineView
- `ui/main_window.py` — the PyQt6 window: HUD on top, chat + mic controls below
- `backends/` — Gemini and OpenRouter, swappable from a dropdown in the app
- `voice/stt.py` — mic recording + Whisper transcription (local, free)
- `voice/tts.py` — pyttsx3 offline text-to-speech (free, upgrade to Piper later for a better voice)

## Save your progress (do this after every session!)

```
git add .
git commit -m "describe what you changed"
git push
```

## Roadmap

- [x] Phase 1: HUD + text/voice chat, backend switching
- [ ] Phase 2: PC control (open apps, files, system info)
- [ ] Phase 3: Wireless phone bridge (Flutter + WebSockets)
- [ ] Phase 4: Email + messaging (Gmail API, Telegram Bot API)
- [ ] Phase 5: Multi-step autonomous tasks
