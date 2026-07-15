"""
Text-to-speech using pyttsx3 - uses Windows' built-in SAPI5 voices.
Zero setup, zero cost, works offline immediately.

Upgrade path later: swap this for Piper TTS or Coqui TTS for a more
natural, less robotic "JARVIS" voice - same function signature.
"""
import pyttsx3

_engine = None


def _get_engine():
    global _engine
    if _engine is None:
        _engine = pyttsx3.init()
        _engine.setProperty("rate", 175)
    return _engine


def speak(text: str):
    engine = _get_engine()
    engine.say(text)
    engine.runAndWait()
