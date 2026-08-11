from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

from pipeline.config import MANIM_QUALITY, MANIM_TIMEOUT_SEC, Lesson
from pipeline.fallback_scene import FALLBACK_SCENE


class AnimationError(Exception):
    pass


_LATEX_REPLACEMENTS = (
    (r"\\sqrt\{([^}]*)\}", r"sqrt(\1)"),
    (r"\\frac\{([^}]*)\}\{([^}]*)\}", r"\1/\2"),
    (r"\\Delta", "delta"),
    (r"\\pi", "pi"),
    (r"\\theta", "theta"),
    (r"\\_", ""),
    (r"\^\{([^}]*)\}", r"\1"),
    (r"\^2", "2"),
    (r"\^", "^"),
    (r"\\,", " "),
    (r"\\;", " "),
    (r"\\!", ""),
    (r"\\text\{([^}]*)\}", r"\1"),
    (r"\\cdot", "*"),
    (r"\\times", "x"),
    (r"\\left", ""),
    (r"\\right", ""),
    (r"\\", ""),
)


def _write_scene(code: str, scene_path: Path) -> None:
    scene_path.write_text(code, encoding="utf-8")


def _sanitize_latex_in_code(code: str) -> str:
    """Convert MathTex/Tex usage to Text and strip LaTeX escapes for a retry render."""
    sanitized = code.replace("MathTex", "Text").replace("Tex(", "Text(")
    for pattern, repl in _LATEX_REPLACEMENTS:
        sanitized = re.sub(pattern, repl, sanitized)
    return sanitized


def _build_fallback(lesson: Lesson) -> str:
    title = lesson.title.replace('"', "'")[:60]
    caption = lesson.script[:80].replace('"', "'")
    keywords = lesson.keywords[:3] if lesson.keywords else ["Concept", "Visual", "Example"]
    while len(keywords) < 3:
        keywords.append("STEM")

    kw = [k.replace('"', "'")[:30] for k in keywords[:3]]
    return FALLBACK_SCENE.format(title=title, kw1=kw[0], kw2=kw[1], kw3=kw[2], caption=caption)


def _find_rendered_video(job_dir: Path, scene_stem: str) -> Path | None:
    media_root = job_dir / "media" / "videos" / scene_stem
    if not media_root.exists():
        return None
    candidates = sorted(media_root.rglob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0] if candidates else None


def _run_manim(scene_path: Path, job_dir: Path) -> Path:
    scene_path = scene_path.resolve()
    job_dir = job_dir.resolve()
    media_dir = job_dir / "media"

    cmd = [
        sys.executable,
        "-m",
        "manim",
        "render",
        f"-q{MANIM_QUALITY}",
        scene_path.name,
        "LessonScene",
        "--media_dir",
        str(media_dir),
        "--disable_caching",
    ]
    result = subprocess.run(
        cmd,
        cwd=str(scene_path.parent),
        capture_output=True,
        text=True,
        timeout=MANIM_TIMEOUT_SEC,
    )
    if result.returncode != 0:
        raise AnimationError(result.stderr or result.stdout or "Manim render failed.")

    rendered = _find_rendered_video(job_dir, scene_path.stem)
    if rendered is None:
        raise AnimationError("Manim finished but no MP4 output was found.")
    return rendered


def render(lesson: Lesson, job_dir: Path) -> Path:
    job_dir = job_dir.resolve()
    job_dir.mkdir(parents=True, exist_ok=True)
    scene_path = job_dir / "lesson_scene.py"
    _write_scene(lesson.manim_code, scene_path)

    try:
        return _run_manim(scene_path, job_dir)
    except (AnimationError, subprocess.TimeoutExpired):
        pass

    # Retry without LaTeX (common failure on Windows without MiKTeX)
    sanitized_path = job_dir / "lesson_scene_sanitized.py"
    _write_scene(_sanitize_latex_in_code(lesson.manim_code), sanitized_path)
    try:
        return _run_manim(sanitized_path, job_dir)
    except (AnimationError, subprocess.TimeoutExpired):
        pass

    fallback_path = job_dir / "lesson_scene_fallback.py"
    _write_scene(_build_fallback(lesson), fallback_path)
    return _run_manim(fallback_path, job_dir)
