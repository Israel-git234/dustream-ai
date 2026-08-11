from __future__ import annotations

import json
import re
from pathlib import Path

from google import genai

from pipeline.config import GEMINI_API_KEY, GEMINI_MODEL, PROJECT_ROOT, PROMPTS_DIR, Lesson

SCHEMAS_DIR = PROJECT_ROOT / "schemas"


class CurriculumError(Exception):
    pass


def _load_prompt(topic: str) -> str:
    template = (PROMPTS_DIR / "curriculum.txt").read_text(encoding="utf-8")
    return template.replace("{topic}", topic.strip())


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


def generate(topic: str) -> Lesson:
    if not GEMINI_API_KEY:
        raise CurriculumError(
            "GEMINI_API_KEY is not set. Copy .env.example to .env and add your key."
        )

    client = genai.Client(api_key=GEMINI_API_KEY)
    prompt = _load_prompt(topic)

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

    if interaction.status not in (None, "completed"):
        raise CurriculumError(f"Gemini interaction failed with status: {interaction.status}")

    raw = interaction.output_text or ""
    if not raw.strip():
        raise CurriculumError("Gemini returned an empty response.")

    try:
        data = _extract_json(raw)
    except json.JSONDecodeError as exc:
        raise CurriculumError(f"Failed to parse Gemini JSON: {exc}") from exc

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
