import numpy as np
from faster_whisper import WhisperModel

_MODEL = WhisperModel("small", device="cpu", compute_type="int8")


def _to_float32_mono(audio: np.ndarray) -> np.ndarray:
    if audio is None:
        return np.zeros((0,), dtype=np.float32)

    a = np.asarray(audio)
    if a.ndim == 2:
        a = a[:, 0]

    if a.dtype == np.int16:
        a = a.astype(np.float32) / 32768.0
    else:
        a = a.astype(np.float32)

    a = np.clip(a, -1.0, 1.0)
    return a


def transcribe_audio_chunk(
    audio: np.ndarray,
    samplerate: int = 16000,
    language: str = "id",
) -> str:
    a = _to_float32_mono(audio)
    if a.size == 0:
        return ""

    segments, _info = _MODEL.transcribe(
        a,
        language=language,
        task="transcribe",
        beam_size=1,
        temperature=0.0,
        vad_filter=False,
        condition_on_previous_text=False,
    )

    return " ".join(seg.text.strip() for seg in segments).strip()