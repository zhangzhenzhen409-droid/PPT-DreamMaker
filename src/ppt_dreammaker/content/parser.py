"""Markdown/JSON outline parser -> PresentationData."""

from __future__ import annotations

import json
import re
from pathlib import Path

from ..core.models import LayoutType, PresentationConfig, PresentationData, SlideData


def parse_outline(source: str | Path) -> PresentationData:
    path = Path(source) if isinstance(source, str) else source
    text = path.read_text(encoding="utf-8") if path.exists() else str(source)

    if text.strip().startswith("{"):
        return _parse_json(text)
    return _parse_markdown(text)


def _parse_json(text: str) -> PresentationData:
    data = json.loads(text)
    config_data = data.get("config", {})
    config = PresentationConfig(
        title=config_data.get("title", "Untitled"),
        author=config_data.get("author", ""),
        date=config_data.get("date", ""),
        theme=config_data.get("theme", "memphis"),
        slide_width_inches=config_data.get("slide_width_inches", 13.333),
        slide_height_inches=config_data.get("slide_height_inches", 7.5),
    )
    slides = []
    for raw in data.get("slides", []):
        raw.setdefault("layout_type", "content")
        raw["layout_type"] = _ensure_layout(raw["layout_type"])
        slides.append(SlideData(**raw))
    return PresentationData(config=config, slides=slides)


def _ensure_layout(val: str) -> LayoutType:
    val = val.lower().replace("-", "_").replace(" ", "_")
    for lt in LayoutType:
        if lt.value == val:
            return lt
    return LayoutType.CONTENT


def _parse_markdown(text: str) -> PresentationData:
    # Split frontmatter
    parts = text.split("---", 2)
    if len(parts) >= 3:
        fm_text, body = parts[1], parts[2]
        config = _parse_frontmatter(fm_text)
    else:
        body = text
        config = PresentationConfig()

    # Split into slide blocks by ## Slide N: headers
    blocks = re.split(r"(?=^## Slide \d+)", body, flags=re.MULTILINE)
    slides = []
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        slide = _parse_slide_block(block)
        if slide:
            slides.append(slide)

    config.theme = config.theme or "memphis"
    return PresentationData(config=config, slides=slides)


def _parse_frontmatter(fm: str) -> PresentationConfig:
    cfg = PresentationConfig()
    for line in fm.strip().splitlines():
        line = line.strip()
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        key = key.strip().lower()
        val = val.strip().strip("\"'")
        if key == "title":
            cfg.title = val
        elif key == "author":
            cfg.author = val
        elif key == "date":
            cfg.date = val
        elif key == "theme":
            cfg.theme = val
    return cfg


def _parse_slide_block(block: str) -> SlideData | None:
    lines = block.splitlines()
    if not lines:
        return None

    # Parse header: ## Slide N: Title
    header_match = re.match(r"^##\s+Slide\s+(\d+)(?::\s*(.+))?", lines[0], re.IGNORECASE)
    if not header_match:
        return None

    page_num = int(header_match.group(1))
    title = header_match.group(2) or ""

    sd = SlideData(page_num=page_num, title=title.strip())

    # Parse remaining lines
    current_section = None  # Track which ### section we're in
    in_table = False
    table_rows: list[list[str]] = []
    bullet_lines: list[str] = []
    solution_lines: list[str] = []

    for line in lines[1:]:
        stripped = line.strip()

        # Metadata line: > layout: case_study
        meta_match = re.match(r"^>\s*(\w+):\s*(.+)$", stripped)
        if meta_match and not stripped.startswith("> \""):
            key = meta_match.group(1).lower()
            val = meta_match.group(2).strip()
            if key == "layout":
                sd.layout_type = _ensure_layout(val)
            elif key == "section_tag":
                sd.section_tag = val
            elif key == "subtitle":
                sd.subtitle = val
            elif key == "accent":
                sd.accent_color = val
            elif key == "notes":
                sd.speaker_notes = val
            continue

        # ### Section headers
        section_match = re.match(r"^###\s+(.+)$", stripped)
        if section_match:
            # Flush previous bullets
            if current_section == "solution" and solution_lines:
                sd.solution_steps = solution_lines
                solution_lines = []
            elif current_section in ("body", None) and bullet_lines:
                sd.body_lines.extend(bullet_lines)
                bullet_lines = []

            section_name = section_match.group(1).strip()
            normalized = section_name.replace(" ", "").lower()
            if "痛点" in section_name or normalized == "pain_points":
                current_section = "pain_points"
            elif "做法" in section_name or "方案" in section_name or normalized == "solution":
                current_section = "solution"
            elif "关键认知" in section_name or normalized == "key_insight":
                current_section = "quote"
            elif "数据" in section_name or normalized == "metrics":
                current_section = "metrics"
            elif "建议" in section_name or "步骤" in section_name or normalized == "steps":
                current_section = "solution"
            else:
                current_section = "body"
            continue

        # Table row
        if "|" in stripped and not stripped.startswith(">"):
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if cells and not all(c.replace("-", "").strip() == "" for c in cells):
                table_rows.append(cells)
            in_table = True
            continue

        # End of table
        if in_table and not stripped.startswith("|"):
            if table_rows:
                sd.table_data = table_rows
                table_rows = []
            in_table = False

        # Numbered list item: 1. xxx
        num_match = re.match(r"^(\d+)[.)]\s+(.+)$", stripped)
        if num_match:
            if current_section == "solution" or section_name_if_contains(lines, "做法", "方案"):
                solution_lines.append(num_match.group(2))
            else:
                bullet_lines.append(num_match.group(2))
            continue

        # Bullet item: - xxx or * xxx
        bullet_match = re.match(r"^[-*]\s+(.+)$", stripped)
        if bullet_match:
            text = bullet_match.group(1)
            # Check for metric pattern: "label: value" or "label — value"
            metric_kv = re.match(r"^(.+?)[:：]\s*(.+)$", text)
            if current_section == "metrics" and metric_kv:
                sd.metrics.append({"label": metric_kv.group(1).strip(),
                                  "value": metric_kv.group(2).strip()})
            elif current_section == "pain_points":
                sd.pain_points.append(text)
            elif current_section == "solution":
                solution_lines.append(text)
            else:
                bullet_lines.append(text)
            continue

        # Quoted text
        if stripped.startswith(">"):
            quote_text = stripped.lstrip(">").strip().strip("\"'")
            if current_section == "quote":
                sd.quote = quote_text
            elif quote_text and not quote_text.startswith("layout") and not quote_text.startswith("section"):
                sd.quote = quote_text
            continue

        # Plain text (continuation of current section)
        if stripped and not stripped.startswith("---"):
            if current_section == "quote":
                sd.quote = (sd.quote + " " + stripped).strip() if sd.quote else stripped
            elif current_section == "solution":
                solution_lines.append(stripped)
            else:
                bullet_lines.append(stripped)

    # Flush remaining
    if solution_lines:
        sd.solution_steps = solution_lines
    if bullet_lines:
        sd.body_lines.extend(bullet_lines)
    if table_rows:
        sd.table_data = table_rows

    return sd


def section_name_if_contains(lines, *keywords):
    return False
