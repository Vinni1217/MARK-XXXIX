"""
Speech-to-text using local Whisper (free, runs offline after first model download).

First run downloads the 'base' model (~150MB) once, then it's cached locally forever.
"""
import numpy as np
import sounddevice as sd
import whisper

_model = None


def _get_model():
    global _model
    if _model is None:
        _model = whisper.load_model("base")
    return _model


def record_audio(seconds: int = 5, samplerate: int = 16000) -> np.ndarray:
    """Records from the default mic and returns a float32 numpy array."""
    audio = sd.rec(int(seconds * samplerate), samplerate=samplerate, channels=1, dtype="float32")
    sd.wait()
    return audio.flatten()


def transcribe(audio: np.ndarray) -> str:
    model = _get_model()
    result = model.transcribe(audio, fp16=False)
    return result["text"].strip()


def listen_and_transcribe(seconds: int = 5) -> str:
    audio = record_audio(seconds)
    return transcribe(audio)
