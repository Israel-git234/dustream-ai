from __future__ import annotations

import json
import uuid
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from pipeline import alignment, animation, assembly, curriculum, slides, voice
from pipeline.config import OUTPUT_DIR, JobResult, Lesson
from pipeline.lesson_modes import LessonMode


StageCallback = Callable[[str], None]


@dataclass
class LessonRequest:
    mode: LessonMode
    topic: str = ""
    problem: str = ""
    pdf_bytes: bytes | None = None
    pdf_filename: str | None = None
    student_note: str = ""


def _noop_callback(message: str) -> None:
    pass


def create_job_dir() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    job_id = uuid.uuid4().hex[:8]
    job_dir = OUTPUT_DIR / f"{stamp}_{job_id}"
    job_dir.mkdir(parents=True, exist_ok=True)
    return job_dir


def _save_lesson(lesson: Lesson, job_dir: Path, request: LessonRequest) -> None:
    payload = {
        "mode": request.mode.value,
        "title": lesson.title,
        "script": lesson.script,
        "keywords": lesson.keywords,
        "manim_code": lesson.manim_code,
        "topic": request.topic,
        "problem": request.problem,
        "student_note": request.student_note,
        "pdf_filename": request.pdf_filename,
    }
    (job_dir / "lesson.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")


def generate_lesson(request: LessonRequest, on_stage: StageCallback | None = None) -> JobResult:
    notify = on_stage or _noop_callback
    job_dir = create_job_dir()

    if request.pdf_bytes:
        slides.save_upload(job_dir, request.pdf_bytes, request.pdf_filename or "upload.pdf")

    notify("Writing curriculum with Gemini...")
    lesson = curriculum.generate(
        mode=request.mode,
        topic=request.topic,
        problem=request.problem,
        pdf_bytes=request.pdf_bytes,
        pdf_filename=request.pdf_filename,
        student_note=request.student_note,
    )
    _save_lesson(lesson, job_dir, request)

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
