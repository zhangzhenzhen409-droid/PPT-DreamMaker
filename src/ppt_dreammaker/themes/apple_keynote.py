"""Apple Keynote style theme - dark background, clean typography, subtle glow decorations."""

from __future__ import annotations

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
    add_page_number,
    add_paragraph,
    add_rounded_rect,
    add_rich_textbox,
    add_shape,
    add_textbox,
    set_shape_alpha,
    set_slide_bg,
)
from .base import ThemeBase
from .registry import register_theme

# 13.333" x 7.5" constant for the 16:9 slide
_SLIDE_W = Inches(13.333)
_SLIDE_H = Inches(7.5)


class A:
    """Apple Keynote color palette."""

    # Backgrounds
    BG_DARK = RGBColor(0x0A, 0x0A, 0x0A)
    BG_DARKER = RGBColor(0x06, 0x06, 0x08)
    BG_PANEL = RGBColor(0x1A, 0x1A, 0x1E)
    BG_PANEL_SUBTLE = RGBColor(0x22, 0x22, 0x28)
    BG_CARD = RGBColor(0x14, 0x14, 0x18)

    # Apple system accent colors
    CYAN = RGBColor(0x00, 0xF5, 0xD4)          # Electronic cyan
    PURPLE = RGBColor(0x7B, 0x2F, 0xBE)        # Neon purple
    AMBER = RGBColor(0xFF, 0xBF, 0x00)         # Amber
    MAGENTA = RGBColor(0xFF, 0x00, 0xFF)       # Magenta
    EMERALD = RGBColor(0x50, 0xC8, 0x78)       # Emerald green
    APPLE_BLUE = RGBColor(0x00, 0x7A, 0xFF)    # Apple system blue
    APPLE_ORANGE = RGBColor(0xFF, 0x6B, 0x00)  # Apple system orange
    APPLE_RED = RGBColor(0xFF, 0x3B, 0x30)     # Apple system red
    APPLE_GREEN = RGBColor(0x28, 0xCD, 0x41)   # Apple system green

    # Text
    WHITE = RGBColor(0xFF, 0xFF, 0xFF)
    LIGHT_GRAY = RGBColor(0xB0, 0xB8, 0xC4)
    GRAY = RGBColor(0x8B, 0x93, 0x9E)
    DARK_GRAY = RGBColor(0x48, 0x4A, 0x4E)
    DIM_WHITE = RGBColor(0xE0, 0xE0, 0xE0)

    ACCENT_MAP = {
        "cyan": CYAN,
        "purple": PURPLE,
        "amber": AMBER,
        "magenta": MAGENTA,
        "emerald": EMERALD,
        "blue": APPLE_BLUE,
        "orange": APPLE_ORANGE,
        "red": APPLE_RED,
        "green": APPLE_GREEN,
    }


def _resolve_accent(name: str) -> RGBColor:
    """Resolve an accent color name string to an RGBColor."""
    if not name:
        return A.CYAN
    return A.ACCENT_MAP.get(name.lower(), A.CYAN)


# ---------------------------------------------------------------------------
# Decoration helpers (ported from the original generate_ppt.py)
# ---------------------------------------------------------------------------


def _set_shape_alpha(shape, alpha_pct: int) -> None:
    """Set shape fill transparency (0-100) via raw XML manipulation."""
    spPr = shape._element.spPr
    solidFill = spPr.find(qn("a:solidFill"))
    if solidFill is None:
        ln = spPr.find(qn("a:ln"))
        if ln is not None:
            solidFill = ln.find(qn("a:solidFill"))
    if solidFill is not None:
        srgbClr = solidFill.find(qn("a:srgbClr"))
        if srgbClr is not None:
            alpha_elem = srgbClr.makeelement(
                qn("a:alpha"), {"val": str(int(alpha_pct * 1000))}
            )
            srgbClr.append(alpha_elem)


def add_glow_circle(slide, cx, cy, radius, color, alpha=15):
    """Add a glowing circle decoration (soft, translucent)."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        cx - radius, cy - radius,
        radius * 2, radius * 2,
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    if alpha is not None:
        _set_shape_alpha(shape, alpha)
    return shape


def add_gradient_bar(slide, left, top, width, height, color1, color2):
    """Add a gradient-style color bar (simplified as single color + alpha overlay)."""
    shape = add_shape(slide, left, top, width, height, color1)
    overlay = add_shape(slide, left, top, width, height, color2, alpha=40)
    return shape


def add_top_bar(slide, color=None, alpha=60):
    """Add a thin decorative bar at the top of the slide."""
    if color is None:
        color = A.CYAN
    add_shape(slide, Inches(0), Inches(0), _SLIDE_W, Pt(4), color, alpha=alpha)


def add_bottom_accent(slide, color=None, alpha=30):
    """Add a subtle glow accent at the bottom of the slide."""
    if color is None:
        color = A.PURPLE
    add_shape(slide, Inches(0), Inches(7.1), _SLIDE_W, Inches(0.4), color, alpha=alpha)


def create_case_card(slide, left, top, width, height, accent_color):
    """Create a case study card container with a dark panel and top accent line."""
    panel = add_rounded_rect(slide, left, top, width, height, A.BG_PANEL, alpha=80)
    add_shape(slide, left + Inches(0.1), top, width - Inches(0.2), Pt(3), accent_color)
    return panel


def add_number_highlight(slide, left, top, number, color=None, size=72):
    """Add a large number highlight (bold, colored text)."""
    if color is None:
        color = A.CYAN
    txBox = slide.shapes.add_textbox(left, top, Inches(2), Inches(1.2))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = str(number)
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = True
    p.font.name = "Arial Black"
    return txBox


def _add_grid_lines(slide, color=None, alpha=4, spacing_x=2, spacing_y=2):
    """Add subtle grid lines across the slide to simulate a circuit-board / tech feel."""
    if color is None:
        color = A.CYAN
    for i in range(0, 14, spacing_x):
        add_shape(slide, Inches(i), Inches(0), Pt(0.5), _SLIDE_H, color, alpha=alpha)
    for j in range(0, 8, spacing_y):
        add_shape(slide, Inches(0), Inches(j), _SLIDE_W, Pt(0.5), color, alpha=alpha)


def _add_dot_separator(slide, left, top, count=3, gap=0.2, color=None):
    """Add a row of small decorative dots as a separator."""
    if color is None:
        color = A.CYAN
    for i in range(count):
        x = left + Inches(i * (gap + 0.15))
        add_shape(slide, x, top, Inches(0.15), Inches(0.15), color)


def _apple_page_number(slide, num, total, color=None):
    """Add a page number in Apple Keynote style (right-aligned, small, gray)."""
    if color is None:
        color = A.GRAY
    add_page_number(slide, num, total, color=color, font_size=10)


def _section_tag(slide, text, color=None):
    """Add a small section tag in the upper-left area."""
    if color is None:
        color = A.CYAN
    add_rounded_rect(slide, Inches(0.6), Inches(0.3), Inches(1.8), Inches(0.45), color)
    add_textbox(slide, Inches(0.6), Inches(0.33), Inches(1.8), Inches(0.4),
                text, font_size=14, color=A.BG_DARK, bold=True,
                alignment=PP_ALIGN.CENTER)


def _title_block(slide, title, subtitle=None, title_color=None, top=Inches(0.4)):
    """Render a title block with optional subtitle and an accent underline."""
    if title_color is None:
        title_color = A.WHITE
    add_textbox(slide, Inches(0.8), top, Inches(10), Inches(0.7),
                title, font_size=32, color=title_color, bold=True)
    if subtitle:
        add_textbox(slide, Inches(0.8), top + Inches(0.6), Inches(11), Inches(0.4),
                    subtitle, font_size=15, color=A.GRAY)


def _quote_bar(slide, text, color=None, top=Inches(6.6)):
    """Add a quote bar at the bottom of a slide (purple-tinted rounded rect with text)."""
    if color is None:
        color = A.PURPLE
    add_rounded_rect(slide, Inches(0.8), top, Inches(11.7), Inches(0.6), color, alpha=20)
    add_textbox(slide, Inches(1.0), top + Inches(0.05), Inches(11.3), Inches(0.5),
                text, font_size=14, color=A.CYAN, alignment=PP_ALIGN.CENTER)


# ---------------------------------------------------------------------------
# Theme implementation
# ---------------------------------------------------------------------------


@register_theme
class AppleKeynoteTheme(ThemeBase):
    @property
    def name(self) -> str:
        return "apple_keynote"

    @property
    def display_name(self) -> str:
        return "Apple Keynote"

    @property
    def description(self) -> str:
        return "Dark, minimal Apple Keynote style with subtle glow decorations and clean typography"

    def configure_slide(self, prs: Presentation) -> None:
        prs.slide_width = Inches(13.333)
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

    # ------------------------------------------------------------------
    # Cover
    # ------------------------------------------------------------------
    def _render_cover(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARKER)

        # Background glow circles
        add_glow_circle(slide, Inches(6), Inches(3.5), Inches(3), A.PURPLE, alpha=8)
        add_glow_circle(slide, Inches(9), Inches(2), Inches(2), A.CYAN, alpha=6)
        add_glow_circle(slide, Inches(3), Inches(5), Inches(1.5), A.CYAN, alpha=5)

        # Subtle grid lines
        _add_grid_lines(slide)

        # Main title
        title_color = _resolve_accent(sd.accent_color)
        add_textbox(slide, Inches(1.5), Inches(1.8), Inches(10), Inches(1.2),
                    sd.title, font_size=54, color=title_color, bold=True,
                    alignment=PP_ALIGN.CENTER)

        # Subtitle
        if sd.subtitle:
            add_textbox(slide, Inches(1.5), Inches(3.0), Inches(10), Inches(0.8),
                        sd.subtitle, font_size=30, color=A.WHITE,
                        alignment=PP_ALIGN.CENTER)

        # Accent line below subtitle
        add_accent_line(slide, Inches(5), Inches(3.9), Inches(3.3), title_color, Pt(2))

        # Second subtitle / body lines
        if sd.body_lines:
            second_line = sd.body_lines[0] if sd.body_lines else ""
            add_textbox(slide, Inches(1.5), Inches(4.2), Inches(10), Inches(0.7),
                        second_line, font_size=22,
                        color=A.PURPLE, alignment=PP_ALIGN.CENTER)

        # Speaker notes / meta
        meta = sd.speaker_notes or ""
        if not meta and sd.body_lines and len(sd.body_lines) > 1:
            meta = sd.body_lines[1]
        if meta:
            add_textbox(slide, Inches(1.5), Inches(5.8), Inches(10), Inches(0.5),
                        meta, font_size=16, color=A.GRAY,
                        alignment=PP_ALIGN.CENTER, font_name="Arial")

        # Bottom accent
        add_bottom_accent(slide)

    # ------------------------------------------------------------------
    # Content (generic)
    # ------------------------------------------------------------------
    def _render_content(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARK)

        accent = _resolve_accent(sd.accent_color)
        add_top_bar(slide, accent)

        if sd.section_tag:
            _section_tag(slide, sd.section_tag, accent)

        _apple_page_number(slide, sd.page_num, total)

        # Title block
        _title_block(slide, sd.title, sd.subtitle)

        y_content = Inches(1.6)

        # Quote callout
        if sd.quote:
            add_rounded_rect(slide, Inches(0.8), y_content, Inches(11.7), Inches(0.5),
                             accent, alpha=10)
            add_textbox(slide, Inches(1.0), y_content + Inches(0.05), Inches(11.3), Inches(0.4),
                        sd.quote, font_size=14, color=accent, alignment=PP_ALIGN.CENTER)
            y_content += Inches(0.7)

        # Body lines
        if sd.body_lines:
            tf = add_rich_textbox(slide, Inches(0.8), y_content, Inches(11.7), Inches(3.5))
            for i, line in enumerate(sd.body_lines):
                add_paragraph(tf, f"  {line}", font_size=15, color=A.LIGHT_GRAY,
                              space_before=Pt(6), space_after=Pt(6))

        # Solution steps
        if sd.solution_steps:
            y_steps = y_content + Inches(3.0) if sd.body_lines else y_content
            add_rounded_rect(slide, Inches(0.6), y_steps, Inches(2.0), Inches(0.4), accent)
            add_textbox(slide, Inches(0.6), y_steps + Inches(0.03), Inches(2.0), Inches(0.35),
                        "Steps", font_size=13, color=A.BG_DARK, bold=True,
                        alignment=PP_ALIGN.CENTER)
            tf = add_rich_textbox(slide, Inches(0.8), y_steps + Inches(0.5), Inches(11.5), Inches(2.5))
            for j, step in enumerate(sd.solution_steps):
                add_paragraph(tf, f"  {j + 1}. {step}", font_size=14, color=A.LIGHT_GRAY,
                              space_before=Pt(4), space_after=Pt(4))

        # Metrics cards
        if sd.metrics:
            y_metrics = Inches(4.8) if not sd.solution_steps else Inches(5.8)
            for i, m in enumerate(sd.metrics):
                label = m.get("label", "")
                value = m.get("value", "")
                x = Inches(0.8 + (i % 4) * 3.1)
                y = y_metrics + Inches((i // 4) * 1.2)
                add_rounded_rect(slide, x, y, Inches(2.8), Inches(1.0), A.BG_PANEL, alpha=70)
                add_number_highlight(slide, x + Inches(0.15), y + Inches(0.15),
                                     value, accent, size=32)
                add_textbox(slide, x + Inches(1.2), y + Inches(0.2), Inches(1.5), Inches(0.6),
                            label, font_size=13, color=A.GRAY)

        # Bottom accent
        add_bottom_accent(slide, accent)

    # ------------------------------------------------------------------
    # Case Study
    # ------------------------------------------------------------------
    def _render_case_study(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARK)

        accent = _resolve_accent(sd.accent_color)
        add_top_bar(slide, accent)

        if sd.section_tag:
            _section_tag(slide, sd.section_tag, accent)

        _apple_page_number(slide, sd.page_num, total)

        # Title area
        add_textbox(slide, Inches(2.2), Inches(0.25), Inches(10), Inches(0.7),
                    sd.title, font_size=28, color=A.WHITE, bold=True)
        if sd.subtitle:
            add_textbox(slide, Inches(2.2), Inches(0.85), Inches(10), Inches(0.4),
                        sd.subtitle, font_size=14, color=A.GRAY)

        # Left side: pain points + solution steps
        tf_left = add_rich_textbox(slide, Inches(0.6), Inches(1.6), Inches(6.5), Inches(3.5))
        if sd.pain_points:
            add_paragraph(tf_left, "Pain Points", font_size=14, color=accent,
                          bold=True, space_after=4)
            for pp in sd.pain_points:
                add_paragraph(tf_left, f"  {pp}", font_size=13, color=A.LIGHT_GRAY,
                              space_after=3)

        if sd.solution_steps:
            add_paragraph(tf_left, "", font_size=8, space_after=4)
            add_paragraph(tf_left, "Solution", font_size=14, color=accent,
                          bold=True, space_after=4)
            for step in sd.solution_steps:
                add_paragraph(tf_left, f"  {step}", font_size=13, color=A.LIGHT_GRAY,
                              space_after=3)

        # Right side: key metrics panel
        panel = add_rounded_rect(slide, Inches(7.5), Inches(1.6), Inches(5.4), Inches(3.5),
                                 A.BG_PANEL)
        add_textbox(slide, Inches(7.7), Inches(1.75), Inches(5), Inches(0.4),
                    "Key Results", font_size=14, color=accent, bold=True)

        if sd.metrics:
            y = Inches(2.25)
            for m in sd.metrics:
                value = m.get("value", "")
                label = m.get("label", "")
                add_textbox(slide, Inches(7.7), y, Inches(5), Inches(0.4),
                            value, font_size=15, color=A.WHITE, bold=True)
                add_textbox(slide, Inches(9.5), y, Inches(3), Inches(0.4),
                            label, font_size=12, color=A.GRAY)
                y += Inches(0.55)

        # Bottom quote
        if sd.quote:
            add_shape(slide, Inches(0.6), Inches(5.6), Inches(12.1), Pt(1), accent, alpha=30)
            add_rounded_rect(slide, Inches(0.8), Inches(5.85), Inches(11.7), Inches(0.65),
                             accent, alpha=10)
            add_textbox(slide, Inches(1.0), Inches(5.92), Inches(11.3), Inches(0.5),
                        f'"{sd.quote}"', font_size=15, color=accent,
                        alignment=PP_ALIGN.CENTER)

        add_bottom_accent(slide, accent)

    # ------------------------------------------------------------------
    # Table
    # ------------------------------------------------------------------
    def _render_table(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARK)

        accent = _resolve_accent(sd.accent_color)
        add_top_bar(slide, accent)

        if sd.section_tag:
            _section_tag(slide, sd.section_tag, accent)

        _apple_page_number(slide, sd.page_num, total)

        _title_block(slide, sd.title, sd.subtitle)

        if sd.table_data and len(sd.table_data) >= 2:
            rows = len(sd.table_data)
            cols = max(len(r) for r in sd.table_data)
            table_shape = slide.shapes.add_table(
                rows, cols, Inches(0.6), Inches(1.7), Inches(12.1), Inches(4.8)
            )
            table = table_shape.table

            col_widths = [Inches(12.1 / cols)] * cols
            for i, w in enumerate(col_widths):
                table.columns[i].width = w

            for row_idx, row_data in enumerate(sd.table_data):
                for col_idx, cell_text in enumerate(row_data):
                    cell = table.cell(row_idx, col_idx)
                    cell.text = cell_text
                    for paragraph in cell.text_frame.paragraphs:
                        paragraph.font.size = Pt(13) if row_idx > 0 else Pt(14)
                        paragraph.font.name = "PingFang SC"
                        paragraph.alignment = PP_ALIGN.CENTER
                        if row_idx == 0:
                            paragraph.font.bold = True
                            paragraph.font.color.rgb = A.BG_DARK
                        else:
                            paragraph.font.color.rgb = A.WHITE

                    # Set cell background color
                    tc = cell._tc
                    tcPr = tc.get_or_add_tcPr()
                    solidFill = tcPr.makeelement(qn("a:solidFill"), {})
                    if row_idx == 0:
                        accent_hex = f"{accent[0]:02X}{accent[1]:02X}{accent[2]:02X}"
                        srgb = solidFill.makeelement(qn("a:srgbClr"), {"val": accent_hex})
                    elif row_idx % 2 == 1:
                        srgb = solidFill.makeelement(qn("a:srgbClr"), {"val": "0F1E30"})
                    else:
                        srgb = solidFill.makeelement(qn("a:srgbClr"), {"val": "1A1A1E"})
                    solidFill.append(srgb)
                    tcPr.append(solidFill)

        # Bottom quote bar
        if sd.quote:
            _quote_bar(slide, sd.quote, accent)

        add_bottom_accent(slide, accent)

    # ------------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------------
    def _render_summary(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARKER)

        # Background glow
        add_glow_circle(slide, Inches(6.666), Inches(2.5), Inches(3), A.PURPLE, alpha=6)
        add_glow_circle(slide, Inches(6.666), Inches(2.5), Inches(2), A.CYAN, alpha=5)

        accent = _resolve_accent(sd.accent_color)
        _apple_page_number(slide, sd.page_num, total)

        # One-line summary title
        add_textbox(slide, Inches(1.5), Inches(0.8), Inches(10.3), Inches(1.0),
                    sd.title, font_size=26, color=A.WHITE,
                    alignment=PP_ALIGN.CENTER, bold=True)

        if sd.subtitle:
            add_textbox(slide, Inches(1.5), Inches(1.5), Inches(10.3), Inches(1.0),
                        sd.subtitle, font_size=26, color=accent,
                        alignment=PP_ALIGN.CENTER, bold=True)

        # Logic chain cards from metrics
        if sd.metrics:
            y = Inches(2.5)
            card_width = Inches(3.8)
            card_gap = Inches(0.4)
            x_start = Inches(0.8)

            for i, m in enumerate(sd.metrics):
                card_title = m.get("label", f"#{i + 1}")
                card_desc = m.get("value", "")
                # Cycle through accent colors
                card_colors = [A.CYAN, A.PURPLE, A.AMBER]
                card_color = card_colors[i % len(card_colors)]

                x = x_start + i * (card_width + card_gap)
                add_rounded_rect(slide, x, y, card_width, Inches(2.0), A.BG_PANEL, alpha=70)
                add_shape(slide, x, y, card_width, Pt(3), card_color)
                add_textbox(slide, x + Inches(0.2), y + Inches(0.2), Inches(3.4), Inches(0.4),
                            card_title, font_size=20, color=card_color, bold=True)
                add_textbox(slide, x + Inches(0.2), y + Inches(0.7), Inches(3.4), Inches(1.1),
                            card_desc, font_size=13, color=A.LIGHT_GRAY)

                # Arrow between cards
                if i < len(sd.metrics) - 1:
                    add_textbox(slide, x + card_width, y + Inches(0.6),
                                Inches(0.4), Inches(0.5),
                                "↓", font_size=24, color=A.GRAY,
                                alignment=PP_ALIGN.CENTER)

        # Body lines as action path items
        if sd.body_lines:
            add_textbox(slide, Inches(1.5), Inches(5.0), Inches(10.3), Inches(0.4),
                        "Next Steps", font_size=16, color=A.WHITE, bold=True,
                        alignment=PP_ALIGN.CENTER)
            path_colors = [A.CYAN, A.PURPLE, A.AMBER]
            x = Inches(1.5)
            for i, line in enumerate(sd.body_lines):
                add_rounded_rect(slide, x, Inches(5.5), Inches(3.3), Inches(0.9),
                                 A.BG_PANEL, alpha=70)
                add_textbox(slide, x, Inches(5.55), Inches(3.3), Inches(0.4),
                            line, font_size=13, color=path_colors[i % len(path_colors)],
                            bold=True, alignment=PP_ALIGN.CENTER)
                x += Inches(3.5)

        # Quote at bottom
        if sd.quote:
            _quote_bar(slide, sd.quote, accent, top=Inches(6.7))

    # ------------------------------------------------------------------
    # Q&A
    # ------------------------------------------------------------------
    def _render_qna(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARKER)

        # Glow decorations
        add_glow_circle(slide, Inches(6.666), Inches(3), Inches(2.5), A.PURPLE, alpha=6)
        add_glow_circle(slide, Inches(6.666), Inches(3), Inches(1.5), A.CYAN, alpha=5)

        _apple_page_number(slide, sd.page_num, total)

        # Q&A title
        accent = _resolve_accent(sd.accent_color)
        add_textbox(slide, Inches(1.5), Inches(2.0), Inches(10.3), Inches(1.5),
                    "Q & A", font_size=60, color=accent, bold=True,
                    alignment=PP_ALIGN.CENTER, font_name="Arial Black")

        add_accent_line(slide, Inches(5.5), Inches(3.6), Inches(2.3), A.PURPLE, Pt(2))

        # Thank you message
        thank_text = sd.title if sd.title else "Thank You"
        add_textbox(slide, Inches(1.5), Inches(3.9), Inches(10.3), Inches(0.6),
                    thank_text, font_size=28, color=A.WHITE,
                    alignment=PP_ALIGN.CENTER)

        if sd.subtitle:
            add_textbox(slide, Inches(1.5), Inches(4.6), Inches(10.3), Inches(0.4),
                        sd.subtitle, font_size=16, color=A.GRAY,
                        alignment=PP_ALIGN.CENTER)

        # Recommended reading
        section_label = sd.section_tag if sd.section_tag else "Recommended Reading"
        add_textbox(slide, Inches(1.5), Inches(5.5), Inches(10.3), Inches(0.3),
                    section_label, font_size=12, color=accent, alignment=PP_ALIGN.CENTER)

        if sd.body_lines:
            tf = add_rich_textbox(slide, Inches(2.5), Inches(5.8), Inches(8.3), Inches(1.2))
            for i, line in enumerate(sd.body_lines):
                add_paragraph(tf, f"· {line}", font_size=11, color=A.GRAY,
                              space_after=3)

        add_bottom_accent(slide)

    # ------------------------------------------------------------------
    # Transition
    # ------------------------------------------------------------------
    def _render_transition(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARKER)

        # Center glow
        add_glow_circle(slide, Inches(6.666), Inches(3.75), Inches(2.5), A.CYAN, alpha=6)
        add_glow_circle(slide, Inches(6.666), Inches(3.75), Inches(1.5), A.PURPLE, alpha=8)

        _apple_page_number(slide, sd.page_num, total)

        # Leading question text
        if sd.body_lines:
            lead_text = sd.body_lines[0] if sd.body_lines else ""
            add_textbox(slide, Inches(1.5), Inches(2.5), Inches(10.3), Inches(1.2),
                        lead_text, font_size=36, color=A.GRAY,
                        alignment=PP_ALIGN.CENTER)

        # Main question
        if sd.title:
            add_textbox(slide, Inches(1.5), Inches(3.5), Inches(10.3), Inches(1.2),
                        sd.title, font_size=52, color=A.CYAN, bold=True,
                        alignment=PP_ALIGN.CENTER)

        # Dot separator
        _add_dot_separator(slide, Inches(5.8), Inches(5.2), count=3, gap=0.55,
                           color=A.CYAN)

        # Subtitle
        if sd.subtitle:
            add_textbox(slide, Inches(1.0), Inches(5.8), Inches(11.3), Inches(0.5),
                        sd.subtitle, font_size=18, color=A.GRAY,
                        alignment=PP_ALIGN.CENTER)

    # ------------------------------------------------------------------
    # Section (three-column layout)
    # ------------------------------------------------------------------
    def _render_section(self, prs, sd: SlideData, total: int):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_bg(slide, A.BG_DARK)

        accent = _resolve_accent(sd.accent_color)
        add_top_bar(slide)

        if sd.section_tag:
            _section_tag(slide, sd.section_tag, accent)

        _apple_page_number(slide, sd.page_num, total)

        _title_block(slide, sd.title, sd.subtitle)

        # Build columns from metrics (which act as column data)
        items = sd.metrics if sd.metrics else []
        n = len(items)

        if n == 0:
            # Fallback: use body_lines as bullet list
            tf = add_rich_textbox(slide, Inches(0.8), Inches(1.6), Inches(11.7), Inches(4.5))
            for i, line in enumerate(sd.body_lines):
                add_paragraph(tf, f"▸ {line}", font_size=15, color=A.LIGHT_GRAY,
                              space_before=Pt(8), space_after=Pt(8))
            if sd.quote:
                _quote_bar(slide, sd.quote, accent)
            return

        col_width = Inches(4.0)
        gap = Inches(0.15)
        x_start = Inches(0.5)
        cycle_colors = [A.CYAN, A.PURPLE, A.AMBER, A.EMERALD, A.APPLE_BLUE, A.APPLE_ORANGE]

        for i, item in enumerate(items):
            item_title = item.get("label", f"#{i + 1}")
            item_body = item.get("value", "")
            color = cycle_colors[i % len(cycle_colors)]

            x = x_start + i * (col_width + gap)

            # Column background
            add_rounded_rect(slide, x, Inches(1.3), col_width, Inches(5.2),
                             A.BG_PANEL, alpha=70)

            # Top color bar
            add_shape(slide, x + Inches(0.1), Inches(1.3), col_width - Inches(0.2), Pt(3), color)

            # Large number
            num_str = f"{i + 1:02d}"
            add_textbox(slide, x + Inches(0.3), Inches(1.55), Inches(1), Inches(0.8),
                        num_str, font_size=40, color=color, bold=True, font_name="Arial Black")

            # Column title
            add_textbox(slide, x + Inches(1.2), Inches(1.7), Inches(2.5), Inches(0.5),
                        item_title, font_size=20, color=A.WHITE, bold=True)

            # Separator line
            add_shape(slide, x + Inches(0.3), Inches(2.5), col_width - Inches(0.6), Pt(1),
                      color, alpha=30)

            # Content
            add_textbox(slide, x + Inches(0.3), Inches(2.7), col_width - Inches(0.6), Inches(3.5),
                        item_body, font_size=14, color=A.LIGHT_GRAY)

        # Bottom quote
        if sd.quote:
            _quote_bar(slide, sd.quote, accent)

        add_bottom_accent(slide, accent)
