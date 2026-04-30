"""Hand-drawn Doodle (手绘涂鸦) style theme - warm, sketchy, notebook/paper textures."""

from __future__ import annotations

import random
from typing import Optional

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

from ..core.models import LayoutType, PresentationData, SlideData
from ..utils.pptx_helpers import (
    add_paragraph,
    add_rich_textbox,
    add_textbox,
    set_slide_bg,
)
from .base import ThemeBase
from .registry import register_theme


class D:
    """Doodle color palette - warm, textured, hand-drawn feel."""

    # Paper backgrounds - simulating different paper textures
    PAPER_WHITE = RGBColor(0xFA, 0xF7, 0xF0)
    PAPER_CREAM = RGBColor(0xF5, 0xED, 0xDA)
    PAPER_GRAY = RGBColor(0xF0, 0xEE, 0xE8)
    PAPER_BLUE = RGBColor(0xE8, 0xF0, 0xF8)
    PAPER_PINK = RGBColor(0xF8, 0xEA, 0xEC)
    PAPER_YELLOW = RGBColor(0xFD, 0xF6, 0xE0)
    PAPER_GREEN = RGBColor(0xEA, 0xF5, 0xE8)

    # Marker colors - simulating marker pen doodles
    MARKER_RED = RGBColor(0xE7, 0x4C, 0x3C)
    MARKER_BLUE = RGBColor(0x34, 0x98, 0xDB)
    MARKER_GREEN = RGBColor(0x27, 0xAE, 0x60)
    MARKER_ORANGE = RGBColor(0xF3, 0x9C, 0x12)
    MARKER_PURPLE = RGBColor(0x9B, 0x59, 0xB6)
    MARKER_PINK = RGBColor(0xE9, 0x1E, 0x63)
    MARKER_TEAL = RGBColor(0x1A, 0xBC, 0x9C)
    MARKER_DARK = RGBColor(0x2C, 0x3E, 0x50)

    # Crayon colors - low saturation, powdery feel
    CRAYON_YELLOW = RGBColor(0xF9, 0xCA, 0x24)
    CRAYON_PINK = RGBColor(0xF0, 0x8C, 0x9E)
    CRAYON_BLUE = RGBColor(0x7E, 0xB8, 0xDA)
    CRAYON_GREEN = RGBColor(0x82, 0xC9, 0x8A)
    CRAYON_ORANGE = RGBColor(0xF5, 0xA6, 0x23)
    CRAYON_PURPLE = RGBColor(0xB0, 0x7D, 0xC8)

    # Tape colors (semi-transparent feel)
    TAPE_YELLOW = RGBColor(0xFC, 0xF0, 0xAD)
    TAPE_BLUE = RGBColor(0xAD, 0xD8, 0xE6)
    TAPE_GREEN = RGBColor(0xC8, 0xE6, 0xC9)
    TAPE_PINK = RGBColor(0xF8, 0xBB, 0xD0)

    # Text colors
    TEXT_BLACK = RGBColor(0x2C, 0x2C, 0x2C)
    TEXT_PENCIL = RGBColor(0x4A, 0x4A, 0x4A)
    TEXT_GRAY = RGBColor(0x7F, 0x8C, 0x8D)
    TEXT_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    TEXT_RED = RGBColor(0xC0, 0x39, 0x2B)

    # Notebook ruled line color
    LINE_BLUE = RGBColor(0xC8, 0xD8, 0xE8)

    MARKER_COLORS = [
        MARKER_RED, MARKER_BLUE, MARKER_GREEN, MARKER_ORANGE,
        MARKER_PURPLE, MARKER_PINK, MARKER_TEAL,
    ]

    CRAYON_COLORS = [
        CRAYON_YELLOW, CRAYON_PINK, CRAYON_BLUE, CRAYON_GREEN,
        CRAYON_ORANGE, CRAYON_PURPLE,
    ]

    TAPE_COLORS = [TAPE_YELLOW, TAPE_BLUE, TAPE_GREEN, TAPE_PINK]

    PAPER_COLORS = [
        PAPER_WHITE, PAPER_CREAM, PAPER_GRAY, PAPER_BLUE,
        PAPER_PINK, PAPER_YELLOW, PAPER_GREEN,
    ]

    ACCENT_MAP = {
        "marker_red": MARKER_RED,
        "marker_blue": MARKER_BLUE,
        "marker_green": MARKER_GREEN,
        "marker_orange": MARKER_ORANGE,
        "marker_purple": MARKER_PURPLE,
        "marker_pink": MARKER_PINK,
        "marker_teal": MARKER_TEAL,
        "marker_dark": MARKER_DARK,
        "crayon_yellow": CRAYON_YELLOW,
        "crayon_pink": CRAYON_PINK,
        "crayon_blue": CRAYON_BLUE,
        "crayon_green": CRAYON_GREEN,
        "crayon_orange": CRAYON_ORANGE,
        "crayon_purple": CRAYON_PURPLE,
        "red": MARKER_RED,
        "blue": MARKER_BLUE,
        "green": MARKER_GREEN,
        "orange": MARKER_ORANGE,
        "purple": MARKER_PURPLE,
        "pink": MARKER_PINK,
        "teal": MARKER_TEAL,
    }


def _resolve_accent(name: str) -> RGBColor:
    """Resolve an accent color name to an RGBColor, with safe fallback."""
    if not name:
        return D.MARKER_BLUE
    return D.ACCENT_MAP.get(name.lower(), D.MARKER_BLUE)


def _get_bg(page_num: int) -> RGBColor:
    """Get a cycling paper background color based on page number."""
    return D.PAPER_COLORS[(page_num - 1) % len(D.PAPER_COLORS)]


# ---------------------------------------------------------------------------
# Decoration helpers - hand-drawn style elements
# ---------------------------------------------------------------------------


def add_notebook_lines(slide, left, top, width, num_lines, spacing=Inches(0.4)):
    """Add notebook horizontal ruled lines."""
    for i in range(num_lines):
        y = top + Emu(int(i * spacing))
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, left, y, width, Pt(0.5)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = D.LINE_BLUE
        shape.line.fill.background()


def add_handdrawn_rect(slide, left, top, width, height, line_color=None,
                       line_width=Pt(2), fill_color=None):
    """Add a hand-drawn rectangle (wobbly effect via rounded rect + slight rotation)."""
    if line_color is None:
        line_color = D.MARKER_DARK
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill_color
    else:
        shape.fill.background()
    shape.line.color.rgb = line_color
    shape.line.width = line_width
    shape.adjustments[0] = 0.08
    # Slight rotation to simulate hand-drawn wobble
    random.seed(hash((left, top)))
    shape.rotation = random.uniform(-1.5, 1.5)
    return shape


def add_tape(slide, left, top, width, color=None, rotation=0):
    """Add tape decoration (semi-transparent parallelogram)."""
    if color is None:
        color = random.choice(D.TAPE_COLORS)
    height = Inches(0.22)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.PARALLELOGRAM, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.rotation = rotation
    return shape


def add_tape_corner(slide, corner="top-left", color=None):
    """Add tape at a slide corner."""
    if color is None:
        color = random.choice(D.TAPE_COLORS)
    positions = {
        "top-left": (Inches(0.15), Inches(0.1), -25),
        "top-right": (Inches(8.5), Inches(0.1), 25),
        "bottom-left": (Inches(0.15), Inches(6.9), -15),
        "bottom-right": (Inches(8.5), Inches(6.9), 15),
    }
    x, y, rot = positions[corner]
    add_tape(slide, x, y, Inches(1.4), color, rotation=rot)


def add_tape_overlay(slide, left, top, width, color=None, rotation=None):
    """Add a tape strip overlay on top of content for a paper-sticking effect."""
    if color is None:
        color = random.choice(D.TAPE_COLORS)
    if rotation is None:
        rotation = random.choice([-20, -15, -10, -5, 5, 10, 15, 20])
    add_tape(slide, left, top, width, color, rotation=rotation)


def add_star(slide, left, top, size, color=None):
    """Add a hand-drawn star decoration."""
    if color is None:
        color = random.choice(D.CRAYON_COLORS)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.STAR_5_POINT, left, top, size, size
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = D.MARKER_DARK
    shape.line.width = Pt(1)
    random.seed(hash((left, top)))
    shape.rotation = random.uniform(-20, 20)
    return shape


def add_arrow_doodle(slide, left, top, width, height, color=None):
    """Add a doodle arrow."""
    if color is None:
        color = random.choice(D.MARKER_COLORS)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RIGHT_ARROW, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = D.MARKER_DARK
    shape.line.width = Pt(1)
    random.seed(hash((left, top)))
    shape.rotation = random.uniform(-8, 8)
    return shape


def add_marker_scribble(slide, left, top, width, color=None):
    """Add a marker scribble (wavy underline for emphasis)."""
    if color is None:
        color = random.choice(D.MARKER_COLORS)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.WAVE, left, top, width, Inches(0.15)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_underline_handdrawn(slide, left, top, width, color=None):
    """Hand-drawn underline (wavy effect)."""
    if color is None:
        color = random.choice(D.MARKER_COLORS)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.WAVE, left, top, width, Inches(0.15)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_torn_paper(slide, left, top, width, height, fill_color=None):
    """Add a torn paper effect (dashed border rectangle)."""
    if fill_color is None:
        fill_color = random.choice(D.PAPER_COLORS)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    # Dashed border simulating torn edge
    shape.line.color.rgb = D.TEXT_GRAY
    shape.line.width = Pt(1)
    shape.line.dash_style = 2  # dash
    return shape


def add_paper_tear(slide, left, top, width, height, fill_color=None):
    """Add a paper tear effect (alias for torn paper for semantic clarity)."""
    return add_torn_paper(slide, left, top, width, height, fill_color=fill_color)


def add_circled_number(slide, left, top, number, size=Inches(0.55),
                       color=None):
    """Add a circled number (hand-drawn feel)."""
    if color is None:
        color = random.choice(D.MARKER_COLORS)
    # Outer circle
    circle = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, left, top, size, size
    )
    circle.fill.solid()
    circle.fill.fore_color.rgb = color
    circle.line.color.rgb = D.MARKER_DARK
    circle.line.width = Pt(2)
    # Number text
    add_textbox(slide, left, top + Inches(0.05), size, size - Inches(0.1),
                str(number), font_size=18, color=D.TEXT_WHITE, bold=True,
                alignment=PP_ALIGN.CENTER, font_name="SF Pro Display")
    return circle


def add_checkmark(slide, left, top, size=Inches(0.3), color=None):
    """Hand-drawn checkmark from two rotated rectangles."""
    if color is None:
        color = D.MARKER_GREEN
    h = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top + size // 2, int(size * 0.4), Pt(3)
    )
    h.fill.solid()
    h.fill.fore_color.rgb = color
    h.line.fill.background()
    h.rotation = -45

    v = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left + int(size * 0.3), top, int(size * 0.5), Pt(3)
    )
    v.fill.solid()
    v.fill.fore_color.rgb = color
    v.line.fill.background()
    v.rotation = 45


def add_x_mark(slide, left, top, size=Inches(0.3), color=None):
    """Hand-drawn X mark from two rotated rectangles."""
    if color is None:
        color = D.MARKER_RED
    h1 = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, size, Pt(3)
    )
    h1.fill.solid()
    h1.fill.fore_color.rgb = color
    h1.line.fill.background()
    h1.rotation = 45

    h2 = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, size, Pt(3)
    )
    h2.fill.solid()
    h2.fill.fore_color.rgb = color
    h2.line.fill.background()
    h2.rotation = -45


def doodle_decorate(slide, page_num, density="normal"):
    """Add doodle decoration elements scattered around the slide."""
    random.seed(page_num * 37)
    n = {"light": 3, "normal": 6, "heavy": 10}[density]

    for _ in range(n):
        deco = random.choice([
            "star", "circle_empty", "arrow",
            "x_mark", "squiggle", "dot", "tape_small",
        ])
        color = random.choice(D.MARKER_COLORS + D.CRAYON_COLORS)
        x = random.randint(100000, 8800000)
        y = random.randint(100000, 6500000)

        if deco == "star":
            size = random.randint(150000, 350000)
            add_star(slide, Emu(x), Emu(y), Emu(size), color)
        elif deco == "circle_empty":
            size = random.randint(200000, 400000)
            c = slide.shapes.add_shape(
                MSO_SHAPE.OVAL, Emu(x), Emu(y), Emu(size), Emu(size)
            )
            c.fill.background()
            c.line.color.rgb = color
            c.line.width = Pt(1.5)
        elif deco == "arrow":
            w = random.randint(400000, 800000)
            h = Inches(0.2)
            add_arrow_doodle(slide, Emu(x), Emu(y), Emu(w), h, color)
        elif deco == "x_mark":
            size = random.randint(150000, 300000)
            add_x_mark(slide, Emu(x), Emu(y), Emu(size), color)
        elif deco == "squiggle":
            w = random.randint(500000, 1200000)
            shape = slide.shapes.add_shape(
                MSO_SHAPE.WAVE, Emu(x), Emu(y), Emu(w), Inches(0.12)
            )
            shape.fill.solid()
            shape.fill.fore_color.rgb = color
            shape.line.fill.background()
            random.seed(page_num * 37 + hash((x, y)))
            shape.rotation = random.uniform(-30, 30)
        elif deco == "dot":
            size = random.randint(60000, 180000)
            dot = slide.shapes.add_shape(
                MSO_SHAPE.OVAL, Emu(x), Emu(y), Emu(size), Emu(size)
            )
            dot.fill.solid()
            dot.fill.fore_color.rgb = color
            dot.line.fill.background()
        elif deco == "tape_small":
            rot = random.choice([-30, -15, 0, 15, 30, 45])
            add_tape(slide, Emu(x), Emu(y), Inches(0.8),
                     random.choice(D.TAPE_COLORS), rotation=rot)


# ---------------------------------------------------------------------------
# UI element helpers
# ---------------------------------------------------------------------------


def _page_number(slide, num, total):
    """Hand-drawn style page number with dashes."""
    add_textbox(slide, Inches(8.5), Inches(7.0), Inches(1.0), Inches(0.3),
                f"- {num} / {total} -", font_size=9, color=D.TEXT_GRAY,
                alignment=PP_ALIGN.RIGHT, font_name="PingFang SC")


def _section_label(slide, text, color=None):
    """Doodle-style section label (hand-drawn rect background)."""
    if color is None:
        color = random.choice(D.MARKER_COLORS)
    add_handdrawn_rect(slide, Inches(0.5), Inches(0.3), Inches(1.8), Inches(0.38),
                       line_color=D.MARKER_DARK, line_width=Pt(2),
                       fill_color=color)
    add_textbox(slide, Inches(0.5), Inches(0.32), Inches(1.8), Inches(0.35),
                text, font_size=12, color=D.TEXT_WHITE, bold=True,
                alignment=PP_ALIGN.CENTER)


def _title_handdrawn(slide, text, top=Inches(0.9)):
    """Hand-drawn style title with marker underline."""
    add_textbox(slide, Inches(0.6), top, Inches(8.8), Inches(0.6),
                text, font_size=28, color=D.TEXT_BLACK, bold=True)
    # Marker underline
    add_underline_handdrawn(slide, Inches(0.6), top + Inches(0.55), Inches(3.2),
                            D.MARKER_ORANGE)


def _quote_sticky(slide, text, top=Inches(6.0)):
    """Sticky note style quote card with tape."""
    # Sticky paper
    add_torn_paper(slide, Inches(1.2), top, Inches(7.6), Inches(0.65),
                   fill_color=D.TAPE_YELLOW)
    # Tape pin
    add_tape(slide, Inches(1.0), top - Inches(0.05), Inches(0.8),
             D.TAPE_BLUE, rotation=-20)
    # Text
    add_textbox(slide, Inches(1.4), top + Inches(0.08), Inches(7.2), Inches(0.5),
                text, font_size=12, color=D.TEXT_PENCIL,
                alignment=PP_ALIGN.CENTER, italic=True)


# ---------------------------------------------------------------------------
# Theme implementation
# ---------------------------------------------------------------------------


@register_theme
class HanddrawnTheme(ThemeBase):
    @property
    def name(self) -> str:
        return "handdrawn"

    @property
    def display_name(self) -> str:
        return "Hand-drawn (手绘涂鸦)"

    @property
    def description(self) -> str:
        return (
            "Warm, sketchy hand-drawn style with notebook textures, "
            "tape decorations, torn paper cards, and marker pen accents"
        )

    def configure_slide(self, prs: Presentation) -> None:
        prs.slide_width = Inches(10)
        prs.slide_height = Inches(7.5)

    def render_slide(self, prs: Presentation, sd: SlideData, total: int) -> None:
        dispatch = {
            LayoutType.COVER: self._render_cover,
            LayoutType.CONTENT: self._render_content,
            LayoutType.CASE_STUDY: self._render_case_study,
            LayoutType.TABLE: self._render_table,
            LayoutType.SUMMARY: self._render_summary,
            LayoutType.QNA: self._render_qna,
            LayoutType.TRANSITION: self._render_transition,
            LayoutType.SECTION: self._render_section,
        }
        handler = dispatch.get(sd.layout_type, self._render_content)
        handler(prs, sd, total)

    # -- Cover --
    def _render_cover(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, D.PAPER_CREAM)

        # Notebook ruled lines
        add_notebook_lines(slide, Inches(0.5), Inches(0.5), Inches(9.0), 18,
                           spacing=Inches(0.4))

        # Torn paper card
        add_torn_paper(slide, Inches(1.0), Inches(1.2), Inches(8.0), Inches(4.8),
                       fill_color=D.PAPER_WHITE)

        # Tape pins at corners and bottom
        add_tape(slide, Inches(0.7), Inches(1.0), Inches(1.5),
                 D.TAPE_YELLOW, rotation=-20)
        add_tape(slide, Inches(7.8), Inches(1.0), Inches(1.5),
                 D.TAPE_PINK, rotation=25)
        add_tape(slide, Inches(4.0), Inches(5.85), Inches(1.5),
                 D.TAPE_BLUE, rotation=5)

        # Main title
        add_textbox(slide, Inches(1.5), Inches(1.8), Inches(7.0), Inches(1.0),
                    sd.title, font_size=52, color=D.MARKER_RED, bold=True,
                    alignment=PP_ALIGN.CENTER)
        # Hand-drawn underline
        add_underline_handdrawn(slide, Inches(2.5), Inches(2.7), Inches(5.0),
                                D.MARKER_BLUE)

        # Subtitle
        if sd.subtitle:
            add_textbox(slide, Inches(1.5), Inches(3.0), Inches(7.0), Inches(0.5),
                        sd.subtitle, font_size=22,
                        color=D.MARKER_BLUE, alignment=PP_ALIGN.CENTER)

        # Quote / description
        if sd.quote:
            add_textbox(slide, Inches(1.5), Inches(3.8), Inches(7.0), Inches(0.5),
                        sd.quote, font_size=14, color=D.TEXT_PENCIL,
                        alignment=PP_ALIGN.CENTER)
        elif sd.body_lines:
            desc_text = sd.body_lines[0] if sd.body_lines else ""
            if desc_text:
                add_textbox(slide, Inches(1.5), Inches(3.8), Inches(7.0), Inches(0.5),
                            desc_text, font_size=14, color=D.TEXT_PENCIL,
                            alignment=PP_ALIGN.CENTER)

        # Star decorations
        add_star(slide, Inches(1.3), Inches(4.6), Inches(0.4), D.CRAYON_YELLOW)
        add_star(slide, Inches(8.3), Inches(4.7), Inches(0.3), D.CRAYON_PINK)
        add_star(slide, Inches(5.0), Inches(4.5), Inches(0.25), D.CRAYON_ORANGE)

        # Bottom info (author / date)
        meta = sd.speaker_notes or ""
        if not meta:
            parts = []
            if sd.body_lines:
                parts.extend(sd.body_lines[1:] if sd.quote else sd.body_lines)
            meta = "  |  ".join(parts)
        if meta:
            add_textbox(slide, Inches(1.5), Inches(6.3), Inches(7.0), Inches(0.4),
                        meta, font_size=14,
                        color=D.TEXT_GRAY, alignment=PP_ALIGN.CENTER)

        doodle_decorate(slide, sd.page_num, "light")

    # -- Content (generic) --
    def _render_content(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        doodle_decorate(slide, sd.page_num)
        if sd.section_tag:
            _section_label(slide, sd.section_tag, _resolve_accent(sd.accent_color))
        _page_number(slide, sd.page_num, total)

        _title_handdrawn(slide, sd.title)

        accent = _resolve_accent(sd.accent_color)

        # Quote as sticky note
        if sd.quote:
            _quote_sticky(slide, sd.quote, top=Inches(1.7))

        # Body lines
        if sd.body_lines:
            content_top = Inches(2.6) if sd.quote else Inches(1.7)
            add_torn_paper(slide, Inches(0.6), content_top, Inches(8.8), Inches(2.5),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, Inches(0.4), content_top - Inches(0.05), Inches(0.8),
                     random.choice(D.TAPE_COLORS), rotation=-15)
            tf = add_rich_textbox(slide, Inches(0.9), content_top + Inches(0.2),
                                  Inches(8.2), Inches(2.2))
            for line in sd.body_lines:
                add_paragraph(tf, line, font_size=12, color=D.TEXT_PENCIL,
                              space_before=Pt(4), space_after=Pt(4))

        # Solution steps
        if sd.solution_steps:
            steps_top = Inches(5.3) if (sd.body_lines or sd.quote) else Inches(2.6)
            add_torn_paper(slide, Inches(0.6), steps_top, Inches(8.8), Inches(1.5),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, Inches(0.4), steps_top - Inches(0.05), Inches(0.8),
                     D.TAPE_GREEN, rotation=-15)
            add_textbox(slide, Inches(0.9), steps_top + Inches(0.05), Inches(2.0), Inches(0.3),
                        "步骤", font_size=14, color=D.MARKER_GREEN, bold=True)
            tf = add_rich_textbox(slide, Inches(0.9), steps_top + Inches(0.4),
                                  Inches(8.2), Inches(1.0))
            for j, step in enumerate(sd.solution_steps):
                add_paragraph(tf, f"{j + 1}. {step}", font_size=11, color=D.TEXT_PENCIL,
                              space_before=Pt(3), space_after=Pt(3))

        # Metrics cards
        if sd.metrics:
            y_start = Inches(4.8)
            if sd.solution_steps:
                y_start = Inches(5.5) if not sd.body_lines and not sd.quote else Inches(6.0)
            elif sd.body_lines or sd.quote:
                y_start = Inches(4.8)
            for i, m in enumerate(sd.metrics):
                label = m.get("label", "")
                value = m.get("value", "")
                x = Inches(0.6 + i * 2.35)
                add_torn_paper(slide, x, y_start, Inches(2.1), Inches(1.4),
                               fill_color=D.PAPER_WHITE)
                add_tape(slide, x + Inches(0.5), y_start - Inches(0.05), Inches(1.0),
                         D.TAPE_COLORS[i % len(D.TAPE_COLORS)],
                         rotation=random.choice([-15, 10, -5]))
                add_textbox(slide, x + Inches(0.1), y_start + Inches(0.15), Inches(1.9), Inches(0.6),
                            value, font_size=28, color=accent, bold=True,
                            alignment=PP_ALIGN.CENTER, font_name="SF Pro Display")
                add_textbox(slide, x + Inches(0.1), y_start + Inches(0.8), Inches(1.9), Inches(0.4),
                            label, font_size=11, color=D.TEXT_GRAY,
                            alignment=PP_ALIGN.CENTER)

    # -- Case Study --
    def _render_case_study(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        doodle_decorate(slide, sd.page_num)
        accent = _resolve_accent(sd.accent_color)

        if sd.section_tag:
            _section_label(slide, sd.section_tag, accent)
        _page_number(slide, sd.page_num, total)

        # Title
        add_textbox(slide, Inches(0.6), Inches(0.85), Inches(8.8), Inches(0.6),
                    sd.title, font_size=26, color=D.TEXT_BLACK, bold=True)
        add_underline_handdrawn(slide, Inches(0.6), Inches(1.35), Inches(3.0), accent)

        if sd.subtitle:
            add_textbox(slide, Inches(0.6), Inches(1.45), Inches(8.8), Inches(0.4),
                        sd.subtitle, font_size=11, color=D.TEXT_GRAY)

        # Pain points - torn paper card
        if sd.pain_points:
            add_torn_paper(slide, Inches(0.6), Inches(1.95), Inches(4.5), Inches(1.5),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, Inches(0.4), Inches(1.9), Inches(0.8), D.TAPE_PINK, rotation=-15)
            add_textbox(slide, Inches(0.8), Inches(2.0), Inches(2.0), Inches(0.3),
                        "痛点", font_size=14, color=D.MARKER_RED, bold=True)
            tf = add_rich_textbox(slide, Inches(0.8), Inches(2.35), Inches(4.0), Inches(1.0))
            for pp in sd.pain_points:
                add_paragraph(tf, f"X {pp}", font_size=11, color=D.TEXT_PENCIL)

        # Solution steps - torn paper card
        if sd.solution_steps:
            add_torn_paper(slide, Inches(0.6), Inches(3.6), Inches(4.5), Inches(2.0),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, Inches(0.4), Inches(3.55), Inches(0.8), D.TAPE_GREEN, rotation=-15)
            add_textbox(slide, Inches(0.8), Inches(3.65), Inches(2.0), Inches(0.3),
                        "做法", font_size=14, color=D.MARKER_GREEN, bold=True)
            tf = add_rich_textbox(slide, Inches(0.8), Inches(4.0), Inches(4.0), Inches(1.4))
            for j, step in enumerate(sd.solution_steps):
                add_paragraph(tf, f"{j + 1}. {step}", font_size=11, color=D.TEXT_PENCIL,
                              space_before=Pt(3), space_after=Pt(3))

        # Right column - key insight sticky note
        if sd.quote:
            add_torn_paper(slide, Inches(5.5), Inches(1.95), Inches(4.0), Inches(1.4),
                           fill_color=D.TAPE_YELLOW)
            add_tape(slide, Inches(5.3), Inches(1.9), Inches(0.8), D.TAPE_BLUE, rotation=-20)
            add_star(slide, Inches(9.0), Inches(2.0), Inches(0.3), D.CRAYON_ORANGE)
            add_textbox(slide, Inches(5.7), Inches(2.0), Inches(3.6), Inches(0.3),
                        "关键认知", font_size=11, color=accent, bold=True)
            add_textbox(slide, Inches(5.7), Inches(2.35), Inches(3.6), Inches(0.9),
                        f'"{sd.quote}"', font_size=12, color=D.TEXT_PENCIL, italic=True)

        # Metrics cards
        if sd.metrics:
            y_start = Inches(3.6)
            for i, m in enumerate(sd.metrics):
                label = m.get("label", "")
                value = m.get("value", "")
                x = Inches(5.5 + (i % 2) * 2.0)
                y = y_start + Inches((i // 2) * 1.2)
                add_torn_paper(slide, x, y, Inches(1.85), Inches(0.95),
                               fill_color=D.PAPER_WHITE)
                # Number
                add_textbox(slide, x + Inches(0.1), y + Inches(0.05), Inches(1.65), Inches(0.5),
                            value, font_size=22, color=accent, bold=True,
                            alignment=PP_ALIGN.CENTER, font_name="SF Pro Display")
                add_textbox(slide, x + Inches(0.1), y + Inches(0.55), Inches(1.65), Inches(0.3),
                            label, font_size=10, color=D.TEXT_GRAY,
                            alignment=PP_ALIGN.CENTER)

    # -- Table --
    def _render_table(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        doodle_decorate(slide, sd.page_num)
        if sd.section_tag:
            _section_label(slide, sd.section_tag, _resolve_accent(sd.accent_color))
        _page_number(slide, sd.page_num, total)
        _title_handdrawn(slide, sd.title)

        accent = _resolve_accent(sd.accent_color)

        if sd.table_data and len(sd.table_data) >= 2:
            rows = len(sd.table_data)
            cols = max(len(r) for r in sd.table_data)
            col_w = Inches(8.8 / cols)
            row_h = Inches(min(0.55, 3.5 / rows))
            x0, y0 = Inches(0.6), Inches(1.8)

            # Torn paper background for entire table
            table_width = col_w * cols
            table_height = row_h * rows
            add_torn_paper(slide, x0 - Inches(0.1), y0 - Inches(0.1),
                           table_width + Inches(0.2), table_height + Inches(0.2),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, x0 - Inches(0.3), y0 - Inches(0.15), Inches(0.8),
                     D.TAPE_GREEN, rotation=-15)

            for r_idx, row in enumerate(sd.table_data):
                for c_idx, cell in enumerate(row):
                    x = x0 + col_w * c_idx
                    y = y0 + row_h * r_idx
                    if r_idx == 0:
                        # Header row - hand-drawn rect with accent color
                        add_handdrawn_rect(slide, x, y, col_w, row_h,
                                          line_color=accent, line_width=Pt(2),
                                          fill_color=accent)
                        add_textbox(slide, x + Inches(0.1), y + Inches(0.05),
                                    col_w - Inches(0.2), row_h,
                                    cell, font_size=11, color=D.TEXT_WHITE, bold=True)
                    else:
                        # Data row - notebook line style
                        if c_idx == 0:
                            add_textbox(slide, x + Inches(0.1), y + Inches(0.05),
                                        col_w - Inches(0.2), row_h,
                                        cell, font_size=11, color=accent, bold=True)
                        else:
                            add_textbox(slide, x + Inches(0.1), y + Inches(0.05),
                                        col_w - Inches(0.2), row_h,
                                        cell, font_size=10, color=D.TEXT_PENCIL)
                        # Horizontal ruled line under each row
                        if r_idx < rows - 1:
                            line_y = y + row_h
                            line_shape = slide.shapes.add_shape(
                                MSO_SHAPE.RECTANGLE, x0, line_y, table_width, Pt(0.5)
                            )
                            line_shape.fill.solid()
                            line_shape.fill.fore_color.rgb = D.LINE_BLUE
                            line_shape.line.fill.background()

    # -- Summary --
    def _render_summary(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        doodle_decorate(slide, sd.page_num)
        _page_number(slide, sd.page_num, total)
        _title_handdrawn(slide, sd.title)

        accent = _resolve_accent(sd.accent_color)

        # Core quote as torn paper card
        if sd.quote:
            add_torn_paper(slide, Inches(0.6), Inches(1.6), Inches(8.8), Inches(1.2),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, Inches(0.4), Inches(1.55), Inches(1.0),
                     D.TAPE_YELLOW, rotation=-20)
            add_tape(slide, Inches(8.2), Inches(1.55), Inches(1.0),
                     D.TAPE_GREEN, rotation=20)
            add_textbox(slide, Inches(0.9), Inches(1.7), Inches(8.2), Inches(0.5),
                        sd.quote, font_size=17, color=D.TEXT_BLACK, bold=True,
                        alignment=PP_ALIGN.CENTER)
            if sd.subtitle:
                add_textbox(slide, Inches(0.9), Inches(2.25), Inches(8.2), Inches(0.4),
                            sd.subtitle, font_size=14, color=accent,
                            alignment=PP_ALIGN.CENTER)

        # Body lines as key points
        if sd.body_lines:
            y_start = Inches(3.2) if sd.quote else Inches(1.8)
            for i, line in enumerate(sd.body_lines):
                y = y_start + Inches(i * 0.6)
                add_torn_paper(slide, Inches(0.6), y, Inches(8.8), Inches(0.5),
                               fill_color=D.PAPER_WHITE)
                add_tape(slide, Inches(0.4), y - Inches(0.05), Inches(0.6),
                         D.TAPE_COLORS[i % len(D.TAPE_COLORS)],
                         rotation=random.choice([-10, 5]))
                add_textbox(slide, Inches(0.9), y + Inches(0.05), Inches(8.2), Inches(0.4),
                            line, font_size=14, color=D.TEXT_BLACK, bold=True)

        # Metrics as numbered action cards
        if sd.metrics:
            y_start = Inches(5.2)
            for i, m in enumerate(sd.metrics):
                label = m.get("label", "")
                value = m.get("value", "")
                x = Inches(0.6 + i * 3.15)
                add_torn_paper(slide, x, y_start, Inches(2.9), Inches(1.0),
                               fill_color=D.PAPER_WHITE)
                add_circled_number(slide, x + Inches(0.15), y_start + Inches(0.15),
                                   i + 1, size=Inches(0.35), color=accent)
                add_textbox(slide, x + Inches(0.6), y_start + Inches(0.15), Inches(0.6), Inches(0.3),
                            label, font_size=12, color=accent, bold=True)
                add_textbox(slide, x + Inches(0.6), y_start + Inches(0.5), Inches(2.1), Inches(0.4),
                            value, font_size=11, color=D.TEXT_PENCIL)

    # -- Q&A --
    def _render_qna(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, D.PAPER_WHITE)
        doodle_decorate(slide, sd.page_num, "heavy")
        _page_number(slide, sd.page_num, total)

        # Notebook ruled lines
        add_notebook_lines(slide, Inches(0.5), Inches(0.5), Inches(9.0), 18,
                           spacing=Inches(0.4))

        # Center large card
        add_torn_paper(slide, Inches(1.5), Inches(1.2), Inches(7.0), Inches(3.0),
                       fill_color=D.PAPER_CREAM)
        add_tape(slide, Inches(1.3), Inches(1.15), Inches(1.2),
                 D.TAPE_YELLOW, rotation=-20)
        add_tape(slide, Inches(7.5), Inches(1.15), Inches(1.2),
                 D.TAPE_PINK, rotation=20)
        add_tape(slide, Inches(4.0), Inches(4.05), Inches(1.2),
                 D.TAPE_BLUE, rotation=5)

        # Q & A text
        add_textbox(slide, Inches(1.5), Inches(1.5), Inches(7.0), Inches(1.5),
                    "Q & A", font_size=72, color=D.MARKER_RED, bold=True,
                    alignment=PP_ALIGN.CENTER, font_name="Georgia", italic=True)
        add_underline_handdrawn(slide, Inches(3.0), Inches(2.8), Inches(4.0),
                                D.MARKER_BLUE)

        # Thank you / title
        add_textbox(slide, Inches(1.0), Inches(4.5), Inches(8.0), Inches(0.4),
                    sd.title or "感谢聆听！", font_size=28, color=D.TEXT_BLACK, bold=True,
                    alignment=PP_ALIGN.CENTER)

        # Subtitle
        if sd.subtitle:
            add_textbox(slide, Inches(1.0), Inches(5.1), Inches(8.0), Inches(0.3),
                        sd.subtitle, font_size=14,
                        color=D.TEXT_GRAY, alignment=PP_ALIGN.CENTER)

        # Recommended reading / body_lines as sticky note
        if sd.body_lines:
            add_torn_paper(slide, Inches(2.0), Inches(5.7), Inches(6.0), Inches(1.3),
                           fill_color=D.TAPE_YELLOW)
            add_tape(slide, Inches(1.8), Inches(5.65), Inches(0.8),
                     D.TAPE_GREEN, rotation=-15)
            add_textbox(slide, Inches(2.0), Inches(5.75), Inches(6.0), Inches(0.3),
                        sd.section_tag if sd.section_tag else "推荐阅读",
                        font_size=12, color=D.MARKER_RED, bold=True,
                        alignment=PP_ALIGN.CENTER)
            tf = add_rich_textbox(slide, Inches(2.3), Inches(6.1), Inches(5.4), Inches(0.8))
            for line in sd.body_lines:
                add_paragraph(tf, line, font_size=10, color=D.TEXT_PENCIL,
                              alignment=PP_ALIGN.CENTER)

        # Star decorations
        add_star(slide, Inches(1.0), Inches(2.5), Inches(0.35), D.CRAYON_YELLOW)
        add_star(slide, Inches(8.5), Inches(2.5), Inches(0.3), D.CRAYON_PINK)
        add_star(slide, Inches(8.8), Inches(5.8), Inches(0.25), D.CRAYON_ORANGE)

    # -- Transition (question/reflection slide) --
    def _render_transition(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, D.PAPER_PINK)
        doodle_decorate(slide, sd.page_num, "light")
        _page_number(slide, sd.page_num, total)

        # Big question mark - hand-drawn feel
        add_textbox(slide, Inches(0.6), Inches(0.5), Inches(8.8), Inches(2.0),
                    "?", font_size=150, color=D.MARKER_RED, bold=True,
                    alignment=PP_ALIGN.CENTER, font_name="Georgia",
                    italic=True)

        # Center card
        if sd.title:
            add_torn_paper(slide, Inches(1.5), Inches(2.8), Inches(7.0), Inches(1.8),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, Inches(1.3), Inches(2.75), Inches(1.0),
                     D.TAPE_YELLOW, rotation=-15)
            add_tape(slide, Inches(7.5), Inches(2.75), Inches(1.0),
                     D.TAPE_PINK, rotation=15)

            add_textbox(slide, Inches(1.8), Inches(3.0), Inches(6.4), Inches(0.8),
                        sd.title, font_size=30, color=D.TEXT_BLACK, bold=True,
                        alignment=PP_ALIGN.CENTER)

            add_underline_handdrawn(slide, Inches(3.0), Inches(3.7), Inches(4.0),
                                    D.MARKER_BLUE)

        if sd.subtitle:
            add_textbox(slide, Inches(1.8), Inches(3.9), Inches(6.4), Inches(0.4),
                        sd.subtitle, font_size=17, color=D.TEXT_PENCIL,
                        alignment=PP_ALIGN.CENTER, italic=True)

        # Star decorations
        add_star(slide, Inches(2.5), Inches(5.2), Inches(0.35), D.CRAYON_YELLOW)
        add_star(slide, Inches(4.5), Inches(5.4), Inches(0.25), D.CRAYON_PINK)
        add_star(slide, Inches(6.8), Inches(5.1), Inches(0.4), D.CRAYON_ORANGE)

    # -- Section (multi-column layout) --
    def _render_section(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        doodle_decorate(slide, sd.page_num)
        if sd.section_tag:
            _section_label(slide, sd.section_tag, _resolve_accent(sd.accent_color))
        _page_number(slide, sd.page_num, total)
        _title_handdrawn(slide, sd.title)

        accent = _resolve_accent(sd.accent_color)

        # Build items from metrics (which act as columns)
        items = sd.metrics if sd.metrics else []
        n = len(items)
        if n == 0:
            # Fallback: use body_lines as single-column content
            if sd.body_lines:
                add_torn_paper(slide, Inches(0.6), Inches(1.8), Inches(8.8), Inches(4.0),
                               fill_color=D.PAPER_WHITE)
                add_tape(slide, Inches(0.4), Inches(1.75), Inches(0.8),
                         random.choice(D.TAPE_COLORS), rotation=-15)
                tf = add_rich_textbox(slide, Inches(0.9), Inches(2.0), Inches(8.2), Inches(3.5))
                for line in sd.body_lines:
                    add_paragraph(tf, f"-> {line}", font_size=14, color=D.TEXT_PENCIL,
                                  space_before=Pt(8), space_after=Pt(8))
            return

        col_w = Inches(8.8 / n)
        colors_cycle = [D.MARKER_BLUE, D.MARKER_ORANGE, D.MARKER_RED,
                        D.MARKER_GREEN, D.MARKER_PURPLE, D.MARKER_TEAL]

        for i, item in enumerate(items):
            x = Inches(0.6) + col_w * i
            item_title = item.get("label", f"#{i + 1}")
            item_body = item.get("value", "")
            color = colors_cycle[i % len(colors_cycle)]

            # Torn paper column card
            add_torn_paper(slide, x, Inches(1.8), col_w - Inches(0.1), Inches(4.2),
                           fill_color=D.PAPER_WHITE)
            add_tape(slide, x + Inches(0.3), Inches(1.72), Inches(1.0),
                     D.TAPE_COLORS[i % len(D.TAPE_COLORS)],
                     rotation=random.choice([-20, -10, 15]))

            # Circled number
            add_circled_number(slide, x + Inches(0.15), Inches(1.95), i + 1,
                               size=Inches(0.4), color=color)
            # Title
            add_textbox(slide, x + Inches(0.6), Inches(1.98), col_w - Inches(0.8), Inches(0.4),
                        item_title, font_size=14, color=color, bold=True)
            # Underline
            add_underline_handdrawn(slide, x + Inches(0.15), Inches(2.5),
                                    col_w - Inches(0.5), color)
            # Body content
            add_textbox(slide, x + Inches(0.15), Inches(2.7), col_w - Inches(0.4), Inches(3.0),
                        item_body, font_size=11, color=D.TEXT_PENCIL)

        # Bottom sticky note
        if sd.quote:
            _quote_sticky(slide, sd.quote, top=Inches(6.3))
