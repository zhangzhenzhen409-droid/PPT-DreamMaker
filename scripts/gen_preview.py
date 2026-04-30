"""Generate preview images for the 3 themes using Pillow."""

from PIL import Image, ImageDraw, ImageFont
import os, math

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "docs")
os.makedirs(OUT_DIR, exist_ok=True)

W, H = 960, 540  # 16:9

def _font(size, bold=False):
    paths = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def draw_memphis():
    img = Image.new("RGB", (W, H), "#f2c4d0")
    draw = ImageDraw.Draw(img)
    title_font = _font(28)
    sub_font = _font(16)
    tag_font = _font(11)

    # Background decorations
    colors = ["#f5d8b0", "#b8d4f0", "#d4bfe8", "#e8a0b4", "#a8d8a8", "#c9e8c0"]
    # Circles
    draw.ellipse([700, 30, 780, 110], fill=colors[0])
    draw.ellipse([820, 80, 870, 130], fill=colors[1])
    draw.ellipse([50, 400, 100, 450], fill=colors[2])
    draw.ellipse([150, 420, 180, 450], fill=colors[3])
    draw.ellipse([860, 380, 920, 440], fill=colors[4])
    draw.ellipse([30, 100, 70, 140], fill=colors[5])

    # Triangles
    draw.polygon([(60, 180), (90, 130), (120, 180)], fill="#e8a0b4")
    draw.polygon([(780, 320), (810, 280), (840, 320)], fill="#a8d8a8")
    draw.polygon([(400, 450), (430, 410), (460, 450)], fill="#b8d4f0")

    # Crosses
    cx, cy = 900, 200
    draw.rectangle([cx-2, cy-12, cx+2, cy+12], fill="#f5d8b0")
    draw.rectangle([cx-12, cy-2, cx+12, cy+2], fill="#f5d8b0")
    cx, cy = 120, 350
    draw.rectangle([cx-2, cy-10, cx+2, cy+10], fill="#d4bfe8")
    draw.rectangle([cx-10, cy-2, cx+10, cy+2], fill="#d4bfe8")

    # Dots pattern
    for r in range(3):
        for c in range(3):
            x, y = 700 + c*25, 160 + r*25
            draw.ellipse([x-3, y-3, x+3, y+3], fill="#c9e8c0")

    # Squiggle line
    points = []
    for x in range(0, W, 4):
        y = int(480 + 6 * math.sin(x * 0.05))
        points.append((x, y))
    for i in range(len(points) - 1):
        draw.line([points[i], points[i+1]], fill="#f5d8b0", width=3)

    # Section tag
    tag_text = "案例一"
    bbox = draw.textbbox((0, 0), tag_text, font=tag_font)
    tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
    tag_x = (W - tw) // 2
    draw.rounded_rectangle([tag_x-12, 80, tag_x+tw+12, 80+th+8], radius=6, fill="#f5d8b0")
    draw.text((tag_x, 84), tag_text, fill="#5a4a3c", font=tag_font)

    # Title
    title = "智能文档处理"
    bbox = draw.textbbox((0, 0), title, font=title_font)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw)//2, 120), title, fill="#3d2c2e", font=title_font)

    # Subtitle
    subtitle = "企业内部文档管理系统升级项目"
    bbox = draw.textbbox((0, 0), subtitle, font=sub_font)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw)//2, 160), subtitle, fill="#6b5a5c", font=sub_font)

    # Content bullets
    bullet_font = _font(14)
    bullets = [
        "痛点: 文档格式混乱，审批流程完全依赖人工，平均耗时 3 天",
        "做法: 设计统一模板 + AI 提取文档结构 + 在线协作平台",
        "效果: 处理时间 3天 → 4小时  |  错误率 15% → 2%  |  年节省 ~200 工时",
    ]
    y = 210
    for b in bullets:
        bbox = draw.textbbox((200, y), b, font=bullet_font)
        draw.text((200, y), b, fill="#4a3a3c", font=bullet_font)
        y += 32

    # Quote card
    quote = ""流程标准化的价值不在于减少工作，而在于减少低价值的重复劳动。""
    qf = _font(13)
    # Card background
    draw.rounded_rectangle([120, 320, 840, 370], radius=8, fill="#fff0f3")
    # Triangle accent
    draw.polygon([(120, 320), (120, 370), (140, 345)], fill="#e8a0b4")
    bbox = draw.textbbox((0, 0), quote, font=qf)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw)//2 + 10, 332), quote, fill="#7a5a5c", font=qf)

    # Page number
    pn = _font(11)
    draw.ellipse([W-60, H-45, W-25, H-10], fill="#e8a0b4")
    draw.text((W-50, H-42), "1/10", fill="#fff", font=pn)

    img.save(os.path.join(OUT_DIR, "preview_memphis.png"), quality=95)
    print("memphis OK")


def draw_handdrawn():
    img = Image.new("RGB", (W, H), "#faf6f0")
    draw = ImageDraw.Draw(img)
    title_font = _font(28)
    sub_font = _font(14)
    tag_font = _font(11)
    bullet_font = _font(14)

    # Notebook lines
    for y in range(20, H, 20):
        draw.line([(40, y), (W-40, y)], fill="#e0d8cc", width=1)

    # Red margin line
    draw.line([(65, 0), (65, H)], fill="#e8c8c0", width=1)

    # Tape strips at top
    draw.polygon([(200, 0), (380, 0), (385, 10), (195, 10)], fill="#f5deb0", outline="#e8d090")
    draw.polygon([(560, 0), (740, 0), (745, 10), (555, 10)], fill="#c8e8f0", outline="#b0d0e0")

    # Title
    title = "数据分析自动化"
    bbox = draw.textbbox((0, 0), title, font=title_font)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw)//2, 30), title, fill="#4a3c2e", font=title_font)

    # Underline (hand-drawn style, slightly wavy)
    cx = (W - tw)//2
    for x in range(cx, cx + tw, 3):
        y = int(68 + 1.5 * math.sin(x * 0.15))
        draw.ellipse([x, y, x+2, y+2], fill="#d4836a")

    # Section tag
    tag_text = "案例二"
    bbox = draw.textbbox((0, 0), tag_text, font=tag_font)
    tw2 = bbox[2] - bbox[0]
    tag_x = (W - tw2) // 2
    draw.rounded_rectangle([tag_x-10, 85, tag_x+tw2+10, 85+20], radius=4, fill="#f0e0d0", outline="#d8c8b0")
    draw.text((tag_x, 87), tag_text, fill="#7a6b5c", font=tag_font)

    # Sticky note cards
    card_data = [
        ("痛点", ["每周手动汇总 6 个数据源", "报表格式不统一", "业务团队等数据平均等 2 天"], "#fff9f0", "#e0d8cc"),
        ("做法", ["梳理所有数据源，建立统一仓库", "Python ETL 定时自动拉取", "BI 工具搭建实时仪表盘"], "#f0f8f0", "#c8e0c8"),
        ("效果", ["报表生成: 1天 → 2小时", "数据延迟: 2天 → 实时", "决策效率: 提升 3 倍"], "#f0f4ff", "#c8d8f0"),
    ]
    card_w = 250
    card_gap = 30
    start_x = (W - 3 * card_w - 2 * card_gap) // 2

    for i, (card_title, items, bg, border) in enumerate(card_data):
        cx = start_x + i * (card_w + card_gap)
        cy = 120
        # Card
        draw.rounded_rectangle([cx, cy, cx+card_w, cy+140], radius=4, fill=bg, outline=border)
        # Card title with marker effect
        ct_font = _font(14)
        draw.text((cx+10, cy+8), card_title, fill="#d4836a", font=ct_font)
        # Items
        for j, item in enumerate(items):
            y = cy + 35 + j * 24
            draw.text((cx+15, y), "•", fill="#d4836a", font=_font(12))
            draw.text((cx+28, y), item, fill="#5a4c3c", font=_font(11))

    # Quote
    quote = ""当一个人能把半周的工作压缩到 2 小时，他就有时间思考数据背后的业务含义。""
    qf = _font(13)
    bbox = draw.textbbox((0, 0), quote, font=qf)
    tw = bbox[2] - bbox[0]
    # Tape on quote card
    qx = (W - tw) // 2 - 20
    draw.polygon([(qx+tw//2-25, 275), (qx+tw//2+25, 275), (qx+tw//2+28, 285), (qx+tw//2-28, 285)], fill="#f5deb0", outline="#e8d090")
    # Card
    draw.rounded_rectangle([qx, 280, qx+tw+40, 310], radius=4, fill="#fff9f0", outline="#e0d8cc")
    draw.text(((W - tw)//2, 288), quote, fill="#8a7b6c", font=qf)

    # Bottom stars decoration
    star_font = _font(18)
    stars = "★  ★  ★"
    bbox = draw.textbbox((0, 0), stars, font=star_font)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw)//2, H-50), stars, fill="#f0d0b0", font=star_font)

    # Page number
    pn = _font(11)
    draw.text((W-70, H-35), "2 / 10", fill="#b0a090", font=pn)

    img.save(os.path.join(OUT_DIR, "preview_handdrawn.png"), quality=95)
    print("handdrawn OK")


def draw_apple():
    img = Image.new("RGB", (W, H), "#1d1d1f")
    draw = ImageDraw.Draw(img)
    title_font = _font(32)
    sub_font = _font(16)
    body_font = _font(14)
    tag_font = _font(11)

    # Glow circles
    for x, y, r, a in [(760, 80, 120, 0.15), (200, 450, 80, 0.1), (850, 400, 60, 0.08)]:
        overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        od.ellipse([x-r, y-r, x+r, y+r], fill=(10, 132, 255, int(a*255)))
        img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"))

    # Accent bar at top
    draw.rectangle([0, 0, W, 3], fill="#0a84ff")

    # Section tag
    tag_text = "思考"
    bbox = draw.textbbox((0, 0), tag_text, font=tag_font)
    tw = bbox[2] - bbox[0]
    draw.text((80, 50), tag_text, fill="#0a84ff", font=tag_font)
    draw.line([(80, 68), (120, 68)], fill="#0a84ff", width=2)

    # Title
    title = "核心思考"
    draw.text((80, 90), title, fill="#f5f5f7", font=title_font)

    # Subtitle
    subtitle = "当工具越来越强，人的价值在哪里？"
    draw.text((80, 135), subtitle, fill="#a1a1a6", font=sub_font)

    # Divider line
    draw.line([(80, 180), (W-80, 180)], fill="#333336", width=1)

    # Two columns: Path A vs Path B
    col_w = 350
    gap = 60
    col1_x = 80
    col2_x = col1_x + col_w + gap

    # Column A
    draw.text((col1_x, 200), "路径 A：效率路径", fill="#0a84ff", font=_font(16))
    items_a = ["省下的时间做更多同样的事", "结果：更忙，但认知没有提升"]
    for i, item in enumerate(items_a):
        draw.ellipse([col1_x+8, 235+i*28, col1_x+14, 241+i*28], fill="#ff453a")
        draw.text((col1_x+22, 233+i*28), item, fill="#a1a1a6", font=body_font)

    # Arrow between
    arrow_x = col1_x + col_w//2
    arrow_y = 310
    draw.text((arrow_x - 5, arrow_y), "→", fill="#48484a", font=_font(20))

    # Column B
    draw.text((col2_x, 200), "路径 B：价值路径", fill="#30d158", font=_font(16))
    items_b = ["省下的时间用来思考和沉淀", "结果：用工具放大判断力和创造力"]
    for i, item in enumerate(items_b):
        draw.ellipse([col2_x+8, 235+i*28, col2_x+14, 241+i*28], fill="#30d158")
        draw.text((col2_x+22, 233+i*28), item, fill="#a1a1a6", font=body_font)

    # Bar chart decoration
    bar_y = 360
    bars = [(60, "#0a84ff"), (45, "#5e5ce6"), (75, "#30d158"), (35, "#ff9f0a"), (55, "#ff453a")]
    bar_w = 40
    bar_gap = 12
    bar_start_x = (W - len(bars)*(bar_w+bar_gap) + bar_gap) // 2
    max_h = 100
    for i, (pct, color) in enumerate(bars):
        bx = bar_start_x + i*(bar_w+bar_gap)
        bh = int(pct / 100 * max_h)
        draw.rounded_rectangle([bx, bar_y + max_h - bh, bx+bar_w, bar_y + max_h], radius=4, fill=color)
        # Percentage label
        draw.text((bx + bar_w//2 - 10, bar_y + max_h + 8), f"{pct}%", fill="#6e6e73", font=_font(10))

    # Quote
    quote = ""工具应该让你变得更聪明，而不是更忙。""
    qf = _font(15)
    bbox = draw.textbbox((0, 0), quote, font=qf)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw)//2, H-60), quote, fill="#f5f5f7", font=qf)

    # Page number
    pn = _font(11)
    draw.text((W-70, H-35), "8 / 10", fill="#6e6e73", font=pn)

    # Accent dots bottom right
    for i, color in enumerate(["#0a84ff", "#5e5ce6", "#30d158"]):
        draw.ellipse([W-90+i*20, 25, W-80+i*20, 35], fill=color)

    img.save(os.path.join(OUT_DIR, "preview_apple_keynote.png"), quality=95)
    print("apple_keynote OK")


if __name__ == "__main__":
    draw_memphis()
    draw_handdrawn()
    draw_apple()
    print(f"All previews saved to {OUT_DIR}")
