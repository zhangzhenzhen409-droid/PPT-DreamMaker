"""Common python-pptx helper functions shared across all themes."""

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt


def hex_to_rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def set_slide_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_shape_alpha(shape, alpha_pct: int) -> None:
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


def add_shape(
    slide,
    left,
    top,
    width,
    height,
    color: RGBColor,
    alpha: int | None = None,
    border_color: RGBColor | None = None,
    border_width=None,
):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    if alpha is not None:
        set_shape_alpha(shape, alpha)
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = border_width or Pt(1)
    return shape


def add_rounded_rect(
    slide,
    left,
    top,
    width,
    height,
    color: RGBColor,
    alpha: int | None = None,
    radius: int = 0,
):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    if alpha is not None:
        set_shape_alpha(shape, alpha)
    return shape


def add_accent_line(
    slide, left, top, width, color: RGBColor, height: Emu = Pt(3)
):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_textbox(
    slide,
    left,
    top,
    width,
    height,
    text: str = "",
    font_size: int = 18,
    color: RGBColor = RGBColor(0xFF, 0xFF, 0xFF),
    bold: bool = False,
    alignment=PP_ALIGN.LEFT,
    font_name: str = "PingFang SC",
    anchor=MSO_ANCHOR.TOP,
    italic: bool = False,
):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.italic = italic
    p.font.name = font_name
    p.alignment = alignment
    _set_east_asian_font(p, font_name)
    return txBox


def add_rich_textbox(
    slide,
    left,
    top,
    width,
    height,
    anchor=MSO_ANCHOR.TOP,
):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    return tf


def add_paragraph(
    tf,
    text: str = "",
    font_size: int = 14,
    color: RGBColor = RGBColor(0xFF, 0xFF, 0xFF),
    bold: bool = False,
    alignment=PP_ALIGN.LEFT,
    font_name: str = "PingFang SC",
    space_before: int = 0,
    space_after: int = 0,
    italic: bool = False,
    level: int = 0,
):
    if len(tf.paragraphs) == 1 and tf.paragraphs[0].text == "":
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.italic = italic
    p.font.name = font_name
    p.alignment = alignment
    p.level = level
    if space_before:
        p.space_before = Emu(space_before) if isinstance(space_before, int) and space_before > 100 else Pt(space_before)
    if space_after:
        p.space_after = Emu(space_after) if isinstance(space_after, int) and space_after > 100 else Pt(space_after)
    _set_east_asian_font(p, font_name)
    return p


def add_page_number(slide, num: int, total: int, color: RGBColor, font_size: int = 10):
    add_textbox(
        slide,
        Inches(12.5),
        Inches(7.0),
        Inches(0.7),
        Inches(0.4),
        f"{num}/{total}",
        font_size=font_size,
        color=color,
        alignment=PP_ALIGN.RIGHT,
    )


def _set_east_asian_font(paragraph, font_name: str) -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pPr.set(qn("a:ea"), "")


def add_circle(slide, left, top, size, color: RGBColor, alpha: int | None = None):
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    if alpha is not None:
        set_shape_alpha(shape, alpha)
    return shape


def add_triangle(slide, left, top, width, height, color: RGBColor):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ISOSCELES_TRIANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape
