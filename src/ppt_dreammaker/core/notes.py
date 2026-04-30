"""Speaker notes generation -> markdown file."""

from __future__ import annotations

from pathlib import Path

from .models import PresentationData


def generate_speaker_notes(data: PresentationData, output_path: str) -> str:
    lines: list[str] = []
    lines.append(f"# 演讲备注：{data.config.title}")
    lines.append("")
    lines.append(f"> 分享人：{data.config.author or '(未填写)'}")
    lines.append(f"> 日期：{data.config.date or '(未填写)'}")
    lines.append(f"> 共 {len(data.slides)} 页")
    lines.append(f"> 风格：{data.config.theme}")
    lines.append("")
    lines.append("---")
    lines.append("")

    for slide in data.slides:
        lines.append(f"## Slide {slide.page_num} / {slide.title}")
        lines.append("")

        if slide.section_tag:
            lines.append(f"**分区：** {slide.section_tag}")
            lines.append("")

        if slide.subtitle:
            lines.append(f"**副标题：** {slide.subtitle}")
            lines.append("")

        if slide.speaker_notes:
            lines.append(slide.speaker_notes)
        elif slide.quote:
            lines.append(f"> {slide.quote}")
        elif slide.body_lines:
            lines.append("要点：")
            for bl in slide.body_lines:
                lines.append(f"- {bl}")
        elif slide.pain_points:
            lines.append("痛点：")
            for pp in slide.pain_points:
                lines.append(f"- {pp}")
            if slide.solution_steps:
                lines.append("")
                lines.append("做法：")
                for step in slide.solution_steps:
                    lines.append(f"{slide.solution_steps.index(step) + 1}. {step}")
        elif slide.layout_type.value == "qna":
            lines.append("(互动问答环节)")
        else:
            lines.append("*(请在此补充演讲要点)*")

        lines.append("")
        lines.append("---")
        lines.append("")

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    return str(path)
