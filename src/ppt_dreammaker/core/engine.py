"""Core engine: PresentationData -> .pptx file + optional speaker notes."""

from __future__ import annotations

from pathlib import Path

from .models import PresentationData
from .notes import generate_speaker_notes
from ppt_dreammaker.themes import get_theme  # noqa: F401 - triggers theme registration


def generate_pptx(data: PresentationData, output_path: str) -> str:
    theme = get_theme(data.config.theme)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    theme.generate(data, str(path))
    return str(path)


def generate(
    data: PresentationData,
    output_path: str = "output.pptx",
    notes_path: str | None = None,
) -> tuple[str, str | None]:
    pptx_path = generate_pptx(data, output_path)

    notes_file = None
    if notes_path:
        notes_file = generate_speaker_notes(data, notes_path)

    return pptx_path, notes_file
