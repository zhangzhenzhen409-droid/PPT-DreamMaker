"""Memphis (孟菲斯) style theme - high saturation colors, geometric decorations, playful."""

from __future__ import annotations

import random

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

from ..core.models import LayoutType, PresentationData, SlideData
from ..utils.pptx_helpers import (
    add_accent_line,
    add_circle,
    add_paragraph,
    add_rich_textbox,
    add_rounded_rect,
    add_textbox,
    add_triangle,
    set_slide_bg,
)
from .base import ThemeBase
from .registry import register_theme


class M:
    """Memphis color palette."""

    # Backgrounds
    BG_CREAM = RGBColor(0xFF, 0xF5, 0xE1)
    BG_PINK = RGBColor(0xFF, 0x69, 0xB4)
    BG_YELLOW = RGBColor(0xFF, 0xE1, 0x35)
    BG_TEAL = RGBColor(0x00, 0xD2, 0xD3)
    BG_CORAL = RGBColor(0xFF, 0x6B, 0x6B)
    BG_LAVENDER = RGBColor(0xD8, 0xB4, 0xFE)
    BG_MINT = RGBColor(0x98, 0xFB, 0x98)
    BG_PEACH = RGBColor(0xFF, 0xDA, 0xB9)
    BG_SKY = RGBColor(0x87, 0xCE, 0xEB)
    BG_LIME = RGBColor(0xB2, 0xFF, 0x59)

    # Accents
    HOT_PINK = RGBColor(0xFF, 0x00, 0x80)
    ELECTRIC_BLUE = RGBColor(0x00, 0x66, 0xFF)
    SUNSET_ORANGE = RGBColor(0xFF, 0x6B, 0x00)
    PURPLE = RGBColor(0x8B, 0x00, 0xFF)
    RED = RGBColor(0xE8, 0x1D, 0x25)
    TURQUOISE = RGBColor(0x00, 0x8B, 0x8B)
    MAGENTA = RGBColor(0xFF, 0x00, 0xFF)
    YELLOW = RGBColor(0xFF, 0xD7, 0x00)

    # Text
    TEXT_BLACK = RGBColor(0x1A, 0x1A, 0x2E)
    TEXT_DARK = RGBColor(0x2D, 0x2D, 0x2D)
    TEXT_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    TEXT_GRAY = RGBColor(0x6B, 0x6B, 0x6B)

    OUTLINE = RGBColor(0x1A, 0x1A, 0x2E)

    DECOR_COLORS = [
        HOT_PINK, ELECTRIC_BLUE, SUNSET_ORANGE, PURPLE,
        RED, TURQUOISE, MAGENTA, YELLOW, BG_TEAL, BG_PINK,
    ]

    BG_PALETTE = [
        BG_CREAM, BG_YELLOW, BG_PEACH, BG_LAVENDER,
        BG_MINT, BG_SKY, BG_PINK, BG_CREAM, BG_LIME,
    ]

    ACCENT_MAP = {
        "hot_pink": HOT_PINK,
        "electric_blue": ELECTRIC_BLUE,
        "sunset_orange": SUNSET_ORANGE,
        "purple": PURPLE,
        "red": RED,
        "turquoise": TURQUOISE,
        "magenta": MAGENTA,
        "yellow": YELLOW,
    }


def _resolve_accent(name: str) -> RGBColor:
    return M.ACCENT_MAP.get(name.lower(), M.HOT_PINK)


# ---------------------------------------------------------------------------
# Decoration helpers
# ---------------------------------------------------------------------------

def _decor_shape(slide, shape_type, left, top, width, height,
                 fill_color, outline=True, outline_width=Pt(3)):
    shape = slide.shapes.add_shape(shape_type, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if outline:
        shape.line.color.rgb = M.OUTLINE
        shape.line.width = outline_width
    else:
        shape.line.fill.background()
    return shape


def _triangle(slide, left, top, size, fill_color, outline=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if outline:
        shape.line.color.rgb = M.OUTLINE
        shape.line.width = Pt(3)
    else:
        shape.line.fill.background()
    shape.rotation = random.choice([0, 45, 90, 135, 180, 270])
    return shape


def _circle(slide, left, top, size, fill_color, outline=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if outline:
        shape.line.color.rgb = M.OUTLINE
        shape.line.width = Pt(3)
    else:
        shape.line.fill.background()
    return shape


def _half_circle(slide, left, top, size, fill_color, outline=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.PIE, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if outline:
        shape.line.color.rgb = M.OUTLINE
        shape.line.width = Pt(3)
    else:
        shape.line.fill.background()
    shape.adjustments[0] = 0.0
    shape.adjustments[1] = 0.5
    return shape


def _squiggle_rect(slide, left, top, width, height, fill_color,
                   outline=True, outline_width=Pt(4)):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if outline:
        shape.line.color.rgb = M.OUTLINE
        shape.line.width = outline_width
    else:
        shape.line.fill.background()
    shape.adjustments[0] = 0.1
    return shape


def _cross(slide, left, top, size, color=None):
    if color is None:
        color = random.choice(M.DECOR_COLORS)
    thick = Inches(0.08)
    h = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top + size // 2 - thick // 2, size, thick)
    h.fill.solid()
    h.fill.fore_color.rgb = color
    h.line.fill.background()
    v = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left + size // 2 - thick // 2, top, thick, size)
    v.fill.solid()
    v.fill.fore_color.rgb = color
    v.line.fill.background()


def _dots_pattern(slide, left, top, rows, cols,
                  dot_size=Inches(0.12), gap=Inches(0.25), color=None):
    if color is None:
        color = M.OUTLINE
    for r in range(rows):
        for c in range(cols):
            x = left + Emu(int(c * gap))
            y = top + Emu(int(r * gap))
            dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, dot_size, dot_size)
            dot.fill.solid()
            dot.fill.fore_color.rgb = color
            dot.line.fill.background()


def _zigzag_line(slide, left, top, width, color=None):
    if color is None:
        color = random.choice(M.DECOR_COLORS)
    num_zigs = int(width / Inches(0.3))
    for i in range(num_zigs):
        x = left + Emu(int(i * Inches(0.3)))
        tri_size = Inches(0.2)
        tri = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, x, top, tri_size, tri_size)
        tri.fill.solid()
        tri.fill.fore_color.rgb = color
        tri.line.fill.background()
        if i % 2 == 0:
            tri.rotation = 180


def _memphis_decorate(slide, page_num, density="normal"):
    random.seed(page_num * 42)
    colors = M.DECOR_COLORS
    n_shapes = {"light": 4, "normal": 7, "heavy": 12}[density]
    for _ in range(n_shapes):
        deco = random.choice([
            "circle", "triangle", "half_circle", "cross",
            "line", "dot_cluster", "small_rect",
        ])
        color = random.choice(colors)
        x = random.randint(0, 9000000)
        y = random.randint(0, 6800000)
        if deco == "circle":
            size = random.randint(150000, 500000)
            _circle(slide, Emu(x), Emu(y), Emu(size), color, random.choice([True, True, False]))
        elif deco == "triangle":
            size = random.randint(200000, 600000)
            _triangle(slide, Emu(x), Emu(y), Emu(size), color, random.choice([True, True, False]))
        elif deco == "half_circle":
            size = random.randint(200000, 450000)
            _half_circle(slide, Emu(x), Emu(y), Emu(size), color)
        elif deco == "cross":
            size = random.randint(200000, 400000)
            _cross(slide, Emu(x), Emu(y), Emu(size), color)
        elif deco == "line":
            w = random.randint(500000, 1500000)
            shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(x), Emu(y), Emu(w), Inches(0.06))
            shape.fill.solid()
            shape.fill.fore_color.rgb = color
            shape.line.fill.background()
            if random.random() > 0.5:
                shape.rotation = random.choice([15, 30, 45, -15, -30, -45, 90])
        elif deco == "dot_cluster":
            rows, cols = random.randint(2, 3), random.randint(2, 4)
            dot_size, gap = Inches(0.08), Inches(0.18)
            for r in range(rows):
                for c in range(cols):
                    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Emu(x + int(c * gap)), Emu(y + int(r * gap)), dot_size, dot_size)
                    dot.fill.solid()
                    dot.fill.fore_color.rgb = color
                    dot.line.fill.background()
        elif deco == "small_rect":
            w, h = random.randint(150000, 400000), random.randint(150000, 400000)
            shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(x), Emu(y), Emu(w), Emu(h))
            shape.fill.solid()
            shape.fill.fore_color.rgb = color
            if random.random() > 0.5:
                shape.line.color.rgb = M.OUTLINE
                shape.line.width = Pt(2)
            else:
                shape.line.fill.background()
            if random.random() > 0.5:
                shape.rotation = random.choice([15, 30, 45, -15, -30])


# ---------------------------------------------------------------------------
# UI element helpers
# ---------------------------------------------------------------------------

def _page_number(slide, num, total):
    _circle(slide, Inches(8.8), Inches(6.9), Inches(0.4), M.TEXT_WHITE, outline=True)
    add_textbox(slide, Inches(8.8), Inches(6.92), Inches(0.4), Inches(0.35),
                str(num), font_size=12, color=M.TEXT_BLACK, bold=True,
                alignment=PP_ALIGN.CENTER, font_name="SF Pro Display")


def _section_tag(slide, text, color=None):
    if color is None:
        color = M.HOT_PINK
    _squiggle_rect(slide, Inches(0.5), Inches(0.35), Inches(1.8), Inches(0.38),
                   fill_color=color, outline=True, outline_width=Pt(3))
    add_textbox(slide, Inches(0.5), Inches(0.37), Inches(1.8), Inches(0.35),
                text, font_size=13, color=M.TEXT_WHITE, bold=True,
                alignment=PP_ALIGN.CENTER)


def _title_box(slide, text, top=Inches(0.9)):
    add_textbox(slide, Inches(0.6), top, Inches(8.8), Inches(0.7),
                text, font_size=30, color=M.TEXT_BLACK, bold=True)
    color = random.choice(M.DECOR_COLORS)
    _zigzag_line(slide, Inches(0.6), top + Inches(0.65), Inches(3.5), color)


def _quote_card(slide, text, top=Inches(5.9)):
    _squiggle_rect(slide, Inches(0.6), top, Inches(8.8), Inches(0.7),
                   fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(3))
    _triangle(slide, Inches(0.3), top + Inches(0.1), Inches(0.35), M.HOT_PINK, outline=True)
    add_textbox(slide, Inches(0.9), top + Inches(0.08), Inches(8.2), Inches(0.55),
                text, font_size=13, color=M.TEXT_BLACK, alignment=PP_ALIGN.CENTER, italic=True)


def _color_bar(slide, y, colors):
    for i, c in enumerate(colors):
        x = Inches(i * 2.0)
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(2.0), Inches(0.25))
        shape.fill.solid()
        shape.fill.fore_color.rgb = c
        shape.line.color.rgb = M.OUTLINE
        shape.line.width = Pt(2)


def _get_bg(page_num: int) -> RGBColor:
    return M.BG_PALETTE[(page_num - 1) % len(M.BG_PALETTE)]


# ---------------------------------------------------------------------------
# Theme implementation
# ---------------------------------------------------------------------------

@register_theme
class MemphisTheme(ThemeBase):
    @property
    def name(self) -> str:
        return "memphis"

    @property
    def display_name(self) -> str:
        return "Memphis (孟菲斯)"

    @property
    def description(self) -> str:
        return "High saturation colors, geometric decorations, playful and energetic"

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
        set_slide_bg(slide, M.BG_YELLOW)
        _memphis_decorate(slide, sd.page_num, density="heavy")

        bar_colors = [M.HOT_PINK, M.ELECTRIC_BLUE, M.SUNSET_ORANGE, M.PURPLE, M.RED]
        _color_bar(slide, Inches(0), bar_colors)

        _squiggle_rect(slide, Inches(0.8), Inches(1.8), Inches(8.4), Inches(1.8),
                       fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(5))
        add_textbox(slide, Inches(1.0), Inches(1.9), Inches(8.0), Inches(1.0),
                    sd.title, font_size=64, color=M.HOT_PINK, bold=True,
                    alignment=PP_ALIGN.CENTER)

        if sd.subtitle:
            add_textbox(slide, Inches(1.0), Inches(2.9), Inches(8.0), Inches(0.5),
                        sd.subtitle, font_size=24, color=M.ELECTRIC_BLUE, bold=True,
                        alignment=PP_ALIGN.CENTER)
            _dots_pattern(slide, Inches(3.5), Inches(3.6), 1, 8, color=M.OUTLINE)

        meta = sd.speaker_notes or ""
        if not meta:
            parts = []
            if sd.body_lines:
                parts.extend(sd.body_lines)
            meta = "  |  ".join(parts)
        if meta:
            _squiggle_rect(slide, Inches(1.5), Inches(4.1), Inches(7.0), Inches(0.6),
                           fill_color=M.ELECTRIC_BLUE, outline=True, outline_width=Pt(3))
            add_textbox(slide, Inches(1.5), Inches(4.12), Inches(7.0), Inches(0.55),
                        meta, font_size=16, color=M.TEXT_WHITE, alignment=PP_ALIGN.CENTER)

        if sd.quote:
            add_textbox(slide, Inches(1.0), Inches(5.8), Inches(8.0), Inches(0.4),
                        sd.quote, font_size=15, color=M.TEXT_BLACK, alignment=PP_ALIGN.CENTER,
                        font_name="SF Pro Display")

        _color_bar(slide, Inches(7.25), list(reversed(bar_colors)))

    # -- Content (generic) --
    def _render_content(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        _memphis_decorate(slide, sd.page_num)
        if sd.section_tag:
            _section_tag(slide, sd.section_tag, _resolve_accent(sd.accent_color))
        _page_number(slide, sd.page_num, total)

        _title_box(slide, sd.title)

        accent = _resolve_accent(sd.accent_color)

        if sd.quote:
            _squiggle_rect(slide, Inches(0.6), Inches(1.7), Inches(8.8), Inches(0.7),
                           fill_color=M.BG_LIME, outline=True, outline_width=Pt(3))
            add_textbox(slide, Inches(0.9), Inches(1.75), Inches(8.2), Inches(0.6),
                        sd.quote, font_size=13, color=M.TEXT_BLACK, alignment=PP_ALIGN.CENTER)

        if sd.body_lines:
            tf = add_rich_textbox(slide, Inches(0.6), Inches(2.6), Inches(8.8), Inches(3.5))
            for line in sd.body_lines:
                add_paragraph(tf, f"• {line}", font_size=14, color=M.TEXT_DARK,
                              space_before=Pt(6), space_after=Pt(6))

        if sd.solution_steps:
            _squiggle_rect(slide, Inches(0.6), Inches(2.6), Inches(4.5), Inches(0.35),
                           fill_color=accent, outline=False)
            add_textbox(slide, Inches(0.7), Inches(2.62), Inches(4.3), Inches(0.3),
                        "步骤", font_size=13, color=M.TEXT_WHITE, bold=True)
            tf = add_rich_textbox(slide, Inches(0.6), Inches(3.1), Inches(8.8), Inches(3.0))
            for j, step in enumerate(sd.solution_steps):
                add_paragraph(tf, f"{j + 1}. {step}", font_size=13, color=M.TEXT_DARK,
                              space_before=Pt(4), space_after=Pt(4))

        if sd.metrics:
            y_start = Inches(4.5) if not sd.solution_steps else Inches(5.5)
            for i, m in enumerate(sd.metrics):
                label = m.get("label", "")
                value = m.get("value", "")
                x = Inches(0.6 + (i % 4) * 2.35)
                y = y_start + Inches((i // 4) * 1.15)
                _squiggle_rect(slide, x, y, Inches(2.1), Inches(0.95),
                               fill_color=accent, outline=True, outline_width=Pt(3))
                add_textbox(slide, x + Inches(0.1), y + Inches(0.08), Inches(1.9), Inches(0.5),
                            value, font_size=20, color=M.TEXT_WHITE, bold=True,
                            font_name="SF Pro Display", alignment=PP_ALIGN.CENTER)
                add_textbox(slide, x + Inches(0.1), y + Inches(0.55), Inches(1.9), Inches(0.3),
                            label, font_size=10, color=M.TEXT_WHITE, alignment=PP_ALIGN.CENTER)

    # -- Case Study --
    def _render_case_study(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        _memphis_decorate(slide, sd.page_num)
        accent = _resolve_accent(sd.accent_color)

        if sd.section_tag:
            _section_tag(slide, sd.section_tag, accent)
        _page_number(slide, sd.page_num, total)

        add_textbox(slide, Inches(0.6), Inches(0.85), Inches(8.8), Inches(0.6),
                    sd.title, font_size=26, color=M.TEXT_BLACK, bold=True)
        if sd.subtitle:
            add_textbox(slide, Inches(0.6), Inches(1.35), Inches(8.8), Inches(0.4),
                        sd.subtitle, font_size=11, color=M.TEXT_GRAY)

        # Pain points
        if sd.pain_points:
            _squiggle_rect(slide, Inches(0.6), Inches(1.9), Inches(4.5), Inches(0.35),
                           fill_color=M.RED, outline=False)
            add_textbox(slide, Inches(0.7), Inches(1.92), Inches(4.3), Inches(0.3),
                        "痛点", font_size=13, color=M.TEXT_WHITE, bold=True)
            tf = add_rich_textbox(slide, Inches(0.6), Inches(2.35), Inches(4.5), Inches(1.3))
            for pp in sd.pain_points:
                add_paragraph(tf, f"• {pp}", font_size=11, color=M.TEXT_DARK)

        # Solution steps
        if sd.solution_steps:
            _squiggle_rect(slide, Inches(0.6), Inches(3.8), Inches(4.5), Inches(0.35),
                           fill_color=M.ELECTRIC_BLUE, outline=False)
            add_textbox(slide, Inches(0.7), Inches(3.82), Inches(4.3), Inches(0.3),
                        "做法", font_size=13, color=M.TEXT_WHITE, bold=True)
            tf = add_rich_textbox(slide, Inches(0.6), Inches(4.25), Inches(4.5), Inches(1.8))
            for j, step in enumerate(sd.solution_steps):
                add_paragraph(tf, f"{j + 1}. {step}", font_size=11, color=M.TEXT_DARK,
                              space_before=Pt(3), space_after=Pt(3))

        # Quote card (key insight)
        if sd.quote:
            _squiggle_rect(slide, Inches(5.5), Inches(1.9), Inches(4.0), Inches(1.5),
                           fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(3))
            _triangle(slide, Inches(5.2), Inches(2.0), Inches(0.4), accent, outline=True)
            add_textbox(slide, Inches(5.7), Inches(2.0), Inches(3.6), Inches(0.3),
                        "关键认知", font_size=11, color=accent, bold=True)
            add_textbox(slide, Inches(5.7), Inches(2.4), Inches(3.6), Inches(0.9),
                        f'"{sd.quote}"', font_size=12, color=M.TEXT_DARK, italic=True)

        # Metrics cards
        if sd.metrics:
            y_start = Inches(3.7)
            for i, m in enumerate(sd.metrics):
                label = m.get("label", "")
                value = m.get("value", "")
                x = Inches(5.5 + (i % 2) * 2.0)
                y = y_start + Inches((i // 2) * 1.15)
                _squiggle_rect(slide, x, y, Inches(1.85), Inches(0.95),
                               fill_color=accent, outline=True, outline_width=Pt(3))
                add_textbox(slide, x + Inches(0.1), y + Inches(0.08), Inches(1.65), Inches(0.5),
                            value, font_size=20, color=M.TEXT_WHITE, bold=True,
                            font_name="SF Pro Display", alignment=PP_ALIGN.CENTER)
                add_textbox(slide, x + Inches(0.1), y + Inches(0.55), Inches(1.65), Inches(0.3),
                            label, font_size=10, color=M.TEXT_WHITE, alignment=PP_ALIGN.CENTER)

    # -- Table --
    def _render_table(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        _memphis_decorate(slide, sd.page_num)
        if sd.section_tag:
            _section_tag(slide, sd.section_tag, _resolve_accent(sd.accent_color))
        _page_number(slide, sd.page_num, total)
        _title_box(slide, sd.title)

        if sd.table_data and len(sd.table_data) >= 2:
            rows = len(sd.table_data)
            cols = max(len(r) for r in sd.table_data)
            col_w = Inches(8.8 / cols)
            row_h = Inches(min(0.5, 3.0 / rows))
            x0, y0 = Inches(0.6), Inches(1.8)

            for r_idx, row in enumerate(sd.table_data):
                for c_idx, cell in enumerate(row):
                    x = x0 + col_w * c_idx
                    y = y0 + row_h * r_idx
                    if r_idx == 0:
                        _squiggle_rect(slide, x, y, col_w, row_h,
                                       fill_color=_resolve_accent(sd.accent_color), outline=False)
                        add_textbox(slide, x + Inches(0.1), y + Inches(0.05), col_w - Inches(0.2), row_h,
                                    cell, font_size=11, color=M.TEXT_WHITE, bold=True)
                    else:
                        _squiggle_rect(slide, x, y, col_w, row_h,
                                       fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(2))
                        add_textbox(slide, x + Inches(0.1), y + Inches(0.05), col_w - Inches(0.2), row_h,
                                    cell, font_size=10, color=M.TEXT_DARK)

    # -- Summary --
    def _render_summary(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        _memphis_decorate(slide, sd.page_num)
        _page_number(slide, sd.page_num, total)
        _title_box(slide, sd.title)

        accent = _resolve_accent(sd.accent_color)

        if sd.quote:
            _squiggle_rect(slide, Inches(0.6), Inches(1.6), Inches(8.8), Inches(1.2),
                           fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(4))
            add_textbox(slide, Inches(0.9), Inches(1.7), Inches(8.2), Inches(0.5),
                        sd.quote, font_size=17, color=M.TEXT_BLACK, bold=True, alignment=PP_ALIGN.CENTER)
            if sd.subtitle:
                add_textbox(slide, Inches(0.9), Inches(2.25), Inches(8.2), Inches(0.4),
                            sd.subtitle, font_size=14, color=accent, alignment=PP_ALIGN.CENTER)

        if sd.body_lines:
            y_start = Inches(3.2) if sd.quote else Inches(1.8)
            tf = add_rich_textbox(slide, Inches(0.6), y_start, Inches(8.8), Inches(3.5))
            for line in sd.body_lines:
                add_paragraph(tf, f"• {line}", font_size=14, color=M.TEXT_DARK,
                              space_before=Pt(8), space_after=Pt(8))

        if sd.metrics:
            y_start = Inches(5.2)
            for i, m in enumerate(sd.metrics):
                label = m.get("label", "")
                value = m.get("value", "")
                x = Inches(0.6 + i * 3.15)
                _squiggle_rect(slide, x, y_start, Inches(2.9), Inches(1.0),
                               fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(3))
                _circle(slide, x + Inches(0.15), y_start + Inches(0.15), Inches(0.35),
                        accent, outline=False)
                add_textbox(slide, x + Inches(0.15), y_start + Inches(0.15), Inches(0.35), Inches(0.35),
                            str(i + 1), font_size=12, color=M.TEXT_WHITE, bold=True,
                            alignment=PP_ALIGN.CENTER, font_name="SF Pro Display")
                add_textbox(slide, x + Inches(0.6), y_start + Inches(0.15), Inches(0.6), Inches(0.3),
                            label, font_size=12, color=accent, bold=True)
                add_textbox(slide, x + Inches(0.6), y_start + Inches(0.5), Inches(2.1), Inches(0.4),
                            value, font_size=11, color=M.TEXT_DARK)

    # -- Q&A --
    def _render_qna(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, M.HOT_PINK)
        _memphis_decorate(slide, sd.page_num, density="heavy")
        _page_number(slide, sd.page_num, total)

        bar_colors = [M.ELECTRIC_BLUE, M.BG_YELLOW, M.SUNSET_ORANGE, M.PURPLE, M.BG_LIME]
        _color_bar(slide, Inches(0), bar_colors)

        _squiggle_rect(slide, Inches(1.5), Inches(1.8), Inches(7.0), Inches(2.0),
                       fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(5))
        add_textbox(slide, Inches(1.5), Inches(1.9), Inches(7.0), Inches(1.2),
                    "Q & A", font_size=72, color=M.HOT_PINK, bold=True,
                    alignment=PP_ALIGN.CENTER, font_name="SF Pro Display")

        add_textbox(slide, Inches(1.0), Inches(4.2), Inches(8.0), Inches(0.4),
                    sd.title or "感谢聆听！", font_size=28, color=M.TEXT_WHITE, bold=True,
                    alignment=PP_ALIGN.CENTER)

        if sd.subtitle:
            add_textbox(slide, Inches(1.0), Inches(4.8), Inches(8.0), Inches(0.3),
                        sd.subtitle, font_size=14, color=M.TEXT_WHITE, alignment=PP_ALIGN.CENTER)

        if sd.body_lines:
            _squiggle_rect(slide, Inches(2.0), Inches(5.5), Inches(6.0), Inches(1.3),
                           fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(3))
            add_textbox(slide, Inches(2.0), Inches(5.55), Inches(6.0), Inches(0.3),
                        "推荐阅读" if not sd.section_tag else sd.section_tag,
                        font_size=12, color=M.HOT_PINK, bold=True, alignment=PP_ALIGN.CENTER)
            tf = add_rich_textbox(slide, Inches(2.3), Inches(5.9), Inches(5.4), Inches(0.8))
            for line in sd.body_lines:
                add_paragraph(tf, line, font_size=10, color=M.TEXT_DARK, alignment=PP_ALIGN.CENTER)

        _color_bar(slide, Inches(7.25), list(reversed(bar_colors)))

    # -- Transition --
    def _render_transition(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, M.BG_PINK)
        _memphis_decorate(slide, sd.page_num, density="light")
        _page_number(slide, sd.page_num, total)

        _triangle(slide, Inches(0.8), Inches(0.5), Inches(1.2), M.ELECTRIC_BLUE, outline=True)
        _triangle(slide, Inches(8.0), Inches(0.3), Inches(0.8), M.BG_YELLOW, outline=True)
        _circle(slide, Inches(1.5), Inches(5.5), Inches(0.8), M.SUNSET_ORANGE, outline=True)

        add_textbox(slide, Inches(0.6), Inches(1.0), Inches(8.8), Inches(1.5),
                    "?", font_size=140, color=M.TEXT_WHITE, bold=True,
                    alignment=PP_ALIGN.CENTER, font_name="SF Pro Display")

        if sd.title:
            _squiggle_rect(slide, Inches(1.0), Inches(2.8), Inches(8.0), Inches(1.0),
                           fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(4))
            add_textbox(slide, Inches(1.2), Inches(2.9), Inches(7.6), Inches(0.8),
                        sd.title, font_size=32, color=M.HOT_PINK, bold=True,
                        alignment=PP_ALIGN.CENTER)

        if sd.subtitle:
            add_textbox(slide, Inches(1.0), Inches(4.3), Inches(8.0), Inches(0.5),
                        sd.subtitle, font_size=18, color=M.TEXT_WHITE, alignment=PP_ALIGN.CENTER)

        _dots_pattern(slide, Inches(3.0), Inches(5.2), 1, 10, color=M.TEXT_WHITE)

    # -- Section (three-column layout) --
    def _render_section(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, _get_bg(sd.page_num))
        _memphis_decorate(slide, sd.page_num)
        if sd.section_tag:
            _section_tag(slide, sd.section_tag, _resolve_accent(sd.accent_color))
        _page_number(slide, sd.page_num, total)
        _title_box(slide, sd.title)

        accent = _resolve_accent(sd.accent_color)

        # Build items from metrics (which act as columns)
        items = sd.metrics if sd.metrics else []
        n = len(items)
        if n == 0:
            # Fallback: use body_lines as single column
            tf = add_rich_textbox(slide, Inches(0.6), Inches(1.8), Inches(8.8), Inches(4.5))
            for line in sd.body_lines:
                add_paragraph(tf, f"• {line}", font_size=14, color=M.TEXT_DARK,
                              space_before=Pt(8), space_after=Pt(8))
            return

        col_w = Inches(8.8 / n)
        colors_cycle = [M.ELECTRIC_BLUE, M.SUNSET_ORANGE, M.HOT_PINK,
                        M.PURPLE, M.TURQUOISE, M.RED]

        for i, item in enumerate(items):
            x = Inches(0.6) + col_w * i
            item_title = item.get("label", f"#{i + 1}")
            item_body = item.get("value", "")
            color = colors_cycle[i % len(colors_cycle)]

            _squiggle_rect(slide, x, Inches(1.8), col_w - Inches(0.1), Inches(4.3),
                           fill_color=M.TEXT_WHITE, outline=True, outline_width=Pt(4))
            _circle(slide, x + Inches(0.2), Inches(2.0), Inches(0.45), color, outline=True)
            add_textbox(slide, x + Inches(0.75), Inches(2.0), col_w - Inches(1.0), Inches(0.4),
                        item_title, font_size=16, color=color, bold=True)
            add_decor_shape(slide, MSO_SHAPE.RECTANGLE, x + Inches(0.2), Inches(2.6),
                            col_w - Inches(0.5), Pt(3), color, outline=False)
            add_textbox(slide, x + Inches(0.2), Inches(2.8), col_w - Inches(0.5), Inches(3.0),
                        item_body, font_size=12, color=M.TEXT_DARK)

        if sd.quote:
            _squiggle_rect(slide, Inches(0.6), Inches(6.3), Inches(8.8), Inches(0.6),
                           fill_color=accent, outline=True, outline_width=Pt(3))
            add_textbox(slide, Inches(0.9), Inches(6.35), Inches(8.2), Inches(0.5),
                        sd.quote, font_size=13, color=M.TEXT_WHITE, alignment=PP_ALIGN.CENTER)
