from __future__ import annotations

import base64
import json
import re
from pathlib import Path

from google import genai

from pipeline.config import (
    GEMINI_API_KEY,
    GEMINI_MODEL,
    MAX_SCRIPT_WORDS,
    PROJECT_ROOT,
    PROMPTS_DIR,
    TARGET_LESSON_SECONDS,
    Lesson,
)
from pipeline.lesson_modes import LessonMode
from pipeline.slides import extract_pdf_text

SCHEMAS_DIR = PROJECT_ROOT / "schemas"


class CurriculumError(Exception):
    pass


def _load_prompt(
    mode: LessonMode,
    *,
    topic: str = "",
    problem: str = "",
    slide_text: str = "",
    student_note: str = "",
) -> str:
    template = (PROMPTS_DIR / mode.prompt_file).read_text(encoding="utf-8")
    replacements = {
        "{max_script_words}": str(MAX_SCRIPT_WORDS),
        "{target_lesson_seconds}": str(TARGET_LESSON_SECONDS),
        "{topic}": topic.strip(),
        "{problem}": problem.strip(),
        "{slide_text}": slide_text.strip(),
        "{student_note}": student_note.strip() or "None — explain the full deck.",
    }
    for key, value in replacements.items():
        template = template.replace(key, value)
    return template


def _load_lesson_schema() -> dict:
    schema = json.loads((SCHEMAS_DIR / "lesson.json").read_text(encoding="utf-8"))
    schema.pop("$schema", None)
    return schema


def _extract_json(text: str) -> dict:
    cleaned = text.strip()
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned)
    if fence_match:
        cleaned = fence_match.group(1).strip()
    return json.loads(cleaned)


def _build_input(
    mode: LessonMode,
    prompt: str,
    pdf_bytes: bytes | None,
) -> str | list[dict]:
    if mode != LessonMode.SLIDES or not pdf_bytes:
        return prompt

    pdf_b64 = base64.b64encode(pdf_bytes).decode("utf-8")
    return [
        {"type": "text", "text": prompt},
        {
            "type": "document",
            "mime_type": "application/pdf",
            "data": pdf_b64,
        },
    ]


def _parse_lesson(data: dict) -> Lesson:
    required = ("title", "script", "keywords", "manim_code")
    missing = [key for key in required if key not in data]
    if missing:
        raise CurriculumError(f"Gemini JSON missing fields: {', '.join(missing)}")

    return Lesson(
        title=str(data["title"]),
        script=str(data["script"]),
        keywords=[str(k) for k in data["keywords"]],
        manim_code=str(data["manim_code"]),
    )


def generate(
    *,
    mode: LessonMode = LessonMode.TOPIC,
    topic: str = "",
    problem: str = "",
    pdf_bytes: bytes | None = None,
    pdf_filename: str | None = None,
    student_note: str = "",
) -> Lesson:
    if not GEMINI_API_KEY:
        raise CurriculumError(
            "GEMINI_API_KEY is not set. Copy .env.example to .env and add your key."
        )

    slide_text = ""
    if mode == LessonMode.SLIDES:
        if not pdf_bytes:
            raise CurriculumError("Upload a PDF to use Slides mode.")
        slide_text = extract_pdf_text(pdf_bytes)

    prompt = _load_prompt(
        mode,
        topic=topic,
        problem=problem,
        slide_text=slide_text,
        student_note=student_note,
    )

    client = genai.Client(api_key=GEMINI_API_KEY)
    interaction_input = _build_input(mode, prompt, pdf_bytes)

    try:
        interaction = client.interactions.create(
            model=GEMINI_MODEL,
            input=interaction_input,
            store=False,
            response_format=[
                {
                    "type": "text",
                    "mime_type": "application/json",
                    "schema": _load_lesson_schema(),
                }
            ],
        )
    except Exception as exc:
        if mode == LessonMode.SLIDES and pdf_bytes and interaction_input != prompt:
            interaction = client.interactions.create(
                model=GEMINI_MODEL,
                input=prompt,
                store=False,
                response_format=[
                    {
                        "type": "text",
                        "mime_type": "application/json",
                        "schema": _load_lesson_schema(),
                    }
                ],
            )
        else:
            raise CurriculumError(f"Gemini request failed: {exc}") from exc

    if interaction.status not in (None, "completed"):
        raise CurriculumError(f"Gemini interaction failed with status: {interaction.status}")

    raw = interaction.output_text or ""
    if not raw.strip():
        raise CurriculumError("Gemini returned an empty response.")

    try:
        data = _extract_json(raw)
    except json.JSONDecodeError as exc:
        raise CurriculumError(f"Failed to parse Gemini JSON: {exc}") from exc

    return _parse_lesson(data)
