"""AI-based outline optimization."""

from __future__ import annotations

import json

from .provider import TextProvider
from .prompts import OUTLINE_GENERATION_PROMPT, OUTLINE_REFINEMENT_PROMPT
from ..core.models import PresentationData


def optimize_outline(raw_text: str, provider: TextProvider, theme: str = "memphis") -> PresentationData:
    prompt = OUTLINE_GENERATION_PROMPT.format(topic=raw_text, theme=theme)
    result = provider.generate(prompt)
    # Try to extract JSON from the response
    result = result.strip()
    if result.startswith("```"):
        lines = result.split("\n")
        lines = [l for l in lines if not l.strip().startswith("```")]
        result = "\n".join(lines)
    data = json.loads(result)
    return PresentationData(**data)


def refine_outline(outline_text: str, provider: TextProvider) -> PresentationData:
    prompt = OUTLINE_REFINEMENT_PROMPT.format(outline=outline_text)
    result = provider.generate(prompt)
    result = result.strip()
    if result.startswith("```"):
        lines = result.split("\n")
        lines = [l for l in lines if not l.strip().startswith("```")]
        result = "\n".join(lines)
    data = json.loads(result)
    return PresentationData(**data)
