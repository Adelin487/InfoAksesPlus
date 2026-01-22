import asyncio
import os
import tempfile
import time

import edge_tts
import pygame

VOICE = "id-ID-ArdiNeural"  

pygame.mixer.init()

def speak(text: str):
    text = (text or "").strip()
    if not text:
        return

    async def _gen():
        fd, path = tempfile.mkstemp(suffix=".mp3")
        os.close(fd)
        await edge_tts.Communicate(
            text=text,
            voice=VOICE,
            rate="-25%",     # lebih lambat
            volume="+0%",
            pitch="+0Hz"
        ).save(path)

        return path

    path = asyncio.run(_gen())

    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.05)
    finally:
        try:
            pygame.mixer.music.unload()
        except Exception:
            pass
        try:
            os.remove(path)
        except OSError:
            pass
