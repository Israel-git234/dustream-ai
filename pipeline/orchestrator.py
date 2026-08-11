from __future__ import annotations

import json
import uuid
from collections.abc import Callable
from datetime import datetime
from pathlib import Path

from pipeline import alignment, animation, assembly, curriculum, voice
from pipeline.config import OUTPUT_DIR, JobResult, Lesson


StageCallback = Callable[[str], None]


def _noop_callback(message: str) -> None:
    pass


def create_job_dir() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    job_id = uuid.uuid4().hex[:8]
    job_dir = OUTPUT_DIR / f"{stamp}_{job_id}"
    job_dir.mkdir(parents=True, exist_ok=True)
    return job_dir


def _save_lesson(lesson: Lesson, job_dir: Path) -> None:
    payload = {
        "title": lesson.title,
        "script": lesson.script,
        "keywords": lesson.keywords,
        "manim_code": lesson.manim_code,
    }
    (job_dir / "lesson.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")


def generate_lesson(topic: str, on_stage: StageCallback | None = None) -> JobResult:
    notify = on_stage or _noop_callback
    job_dir = create_job_dir()

    notify("Writing curriculum with Gemini...")
    lesson = curriculum.generate(topic)
    _save_lesson(lesson, job_dir)

    notify("Synthesizing voiceover...")
    audio_path = voice.synthesize(lesson.script, job_dir)

    notify("Analyzing audio duration...")
    alignment_result = alignment.align(audio_path)

    notify("Rendering Manim animation...")
    video_path = animation.render(lesson, job_dir)

    notify("Stitching final video...")
    final_path = assembly.merge(video_path, audio_path, job_dir)

    notify("Done!")
    return JobResult(
        job_dir=job_dir,
        lesson=lesson,
        audio_path=audio_path,
        video_path=video_path,
        final_path=final_path,
        alignment=alignment_result,
    )
