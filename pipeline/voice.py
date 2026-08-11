from __future__ import annotations

import asyncio
from pathlib import Path

import edge_tts

from pipeline.config import TTS_VOICE


async def _synthesize_async(text: str, output_path: Path, voice: str) -> Path:
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(str(output_path))
    return output_path


def synthesize(text: str, job_dir: Path, voice: str | None = None) -> Path:
    job_dir.mkdir(parents=True, exist_ok=True)
    output_path = job_dir / "voiceover.mp3"
    selected_voice = voice or TTS_VOICE
    asyncio.run(_synthesize_async(text, output_path, selected_voice))
    return output_path
