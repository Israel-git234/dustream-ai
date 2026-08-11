from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "output"
PROMPTS_DIR = PROJECT_ROOT / "prompts"

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")
TTS_VOICE = os.getenv("TTS_VOICE", "en-US-GuyNeural")
MAX_SCRIPT_WORDS = int(os.getenv("MAX_SCRIPT_WORDS", "130"))
TARGET_LESSON_SECONDS = int(os.getenv("TARGET_LESSON_SECONDS", "75"))
MANIM_QUALITY = os.getenv("MANIM_QUALITY", "l")  # l=480p, m=720p
MANIM_TIMEOUT_SEC = int(os.getenv("MANIM_TIMEOUT_SEC", "180"))


@dataclass
class Lesson:
    title: str
    script: str
    keywords: list[str]
    manim_code: str


@dataclass
class AlignmentResult:
    duration_sec: float
    words: list[dict] = field(default_factory=list)


@dataclass
class JobResult:
    job_dir: Path
    lesson: Lesson
    audio_path: Path
    video_path: Path
    final_path: Path
    alignment: AlignmentResult
