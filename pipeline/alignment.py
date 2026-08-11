from __future__ import annotations

from pathlib import Path

from mutagen.mp3 import MP3

from pipeline.config import AlignmentResult


def align(audio_path: Path) -> AlignmentResult:
    """MVP stub: return audio duration only. Whisper word sync comes in Phase 2."""
    audio = MP3(str(audio_path))
    duration = float(audio.info.length) if audio.info else 0.0
    return AlignmentResult(duration_sec=duration, words=[])
