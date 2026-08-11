from __future__ import annotations

import io
from pathlib import Path

from pypdf import PdfReader


class SlideExtractError(Exception):
    pass


MAX_SLIDE_CHARS = 12_000
MAX_SLIDE_PAGES = 25


def extract_pdf_text(pdf_bytes: bytes) -> str:
    if not pdf_bytes:
        raise SlideExtractError("The uploaded file is empty.")

    try:
        reader = PdfReader(io.BytesIO(pdf_bytes))
    except Exception as exc:
        raise SlideExtractError(f"Could not read PDF: {exc}") from exc

    if not reader.pages:
        raise SlideExtractError("The PDF has no pages.")

    chunks: list[str] = []
    for index, page in enumerate(reader.pages[:MAX_SLIDE_PAGES], start=1):
        text = (page.extract_text() or "").strip()
        if text:
            chunks.append(f"[Slide {index}]\n{text}")

    if not chunks:
        raise SlideExtractError(
            "No text found in this PDF. It may be scanned images only — "
            "try a PDF with selectable text or type your topic manually."
        )

    combined = "\n\n".join(chunks)
    if len(combined) > MAX_SLIDE_CHARS:
        combined = combined[:MAX_SLIDE_CHARS] + "\n\n[... truncated for length ...]"
    return combined


def save_upload(job_dir: Path, pdf_bytes: bytes, filename: str = "upload.pdf") -> Path:
    safe_name = Path(filename).name or "upload.pdf"
    dest = job_dir / safe_name
    dest.write_bytes(pdf_bytes)
    return dest
