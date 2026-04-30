from enum import Enum

from pydantic import BaseModel, Field


class LayoutType(str, Enum):
    COVER = "cover"
    CONTENT = "content"
    CASE_STUDY = "case_study"
    TABLE = "table"
    SUMMARY = "summary"
    QNA = "qna"
    TRANSITION = "transition"
    SECTION = "section"


class SlideData(BaseModel):
    page_num: int = Field(ge=1)
    layout_type: LayoutType = LayoutType.CONTENT
    title: str = ""
    subtitle: str = ""
    section_tag: str = ""
    body_lines: list[str] = Field(default_factory=list)
    quote: str = ""
    metrics: list[dict[str, str]] = Field(default_factory=list)
    table_data: list[list[str]] = Field(default_factory=list)
    pain_points: list[str] = Field(default_factory=list)
    solution_steps: list[str] = Field(default_factory=list)
    accent_color: str = ""
    speaker_notes: str = ""


class PresentationConfig(BaseModel):
    title: str = "Untitled Presentation"
    author: str = ""
    date: str = ""
    theme: str = "memphis"
    slide_width_inches: float = 13.333
    slide_height_inches: float = 7.5


class PresentationData(BaseModel):
    config: PresentationConfig
    slides: list[SlideData] = Field(default_factory=list)
