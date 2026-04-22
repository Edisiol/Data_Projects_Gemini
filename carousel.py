"""Render Miraka Automation carousel PNGs in the style of assets/image3.png."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ASSETS_DIR = Path(__file__).parent / "assets"
OUTPUT_DIR = Path(__file__).parent / "output"

LOGO_PATH = ASSETS_DIR / "image1.png"
PROFILE_PATH = ASSETS_DIR / "image2.jpeg"

CANVAS_W, CANVAS_H = 2160, 2700
MARGIN = 120

BG = (243, 246, 250)
BG_DOTS = (225, 231, 240)
INK = (15, 23, 42)
MUTED = (107, 114, 128)
CARD_BG = (255, 255, 255)
CARD_SHADOW = (15, 23, 42, 18)
DIVIDER = (226, 232, 240)

TEAL = (20, 184, 166)
BLUE = (37, 99, 235)
BLUE_DARK = (29, 78, 216)

ACCENTS = [
    {"number": (244, 63, 94), "pill_bg": (254, 226, 226), "pill_fg": (190, 18, 60)},
    {"number": (234, 88, 12), "pill_bg": (255, 237, 213), "pill_fg": (154, 52, 18)},
    {"number": (161, 98, 7), "pill_bg": (254, 249, 195), "pill_fg": (113, 63, 18)},
    {"number": (124, 58, 237), "pill_bg": (237, 233, 254), "pill_fg": (91, 33, 182)},
    {"number": (219, 39, 119), "pill_bg": (252, 231, 243), "pill_fg": (157, 23, 77)},
]

FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


@dataclass
class Tip:
    category: str
    title: str
    description: str
    result: str


@dataclass
class CarouselContent:
    topic_label: str
    title: str
    subtitle: str
    tips: Sequence[Tip]
    handle: str = "@edisiol_miraka"
    brand: str = "Miraka Automation"
    cta: str = "Lëre numrin për konsultim falas"


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REGULAR, size)


def _rounded(draw: ImageDraw.ImageDraw, box, radius, **kwargs) -> None:
    draw.rounded_rectangle(box, radius=radius, **kwargs)


def _text_width(font: ImageFont.FreeTypeFont, text: str) -> int:
    return int(font.getlength(text))


def _wrap(font: ImageFont.FreeTypeFont, text: str, max_width: int) -> list[str]:
    words = text.split()
    lines, line = [], ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if _text_width(font, candidate) <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def _circle_crop(img: Image.Image, size: int) -> Image.Image:
    img = img.convert("RGBA").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def _drop_shadow(size: tuple[int, int], radius: int, blur: int = 24) -> Image.Image:
    w, h = size
    shadow = Image.new("RGBA", (w + blur * 2, h + blur * 2), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (blur, blur, blur + w, blur + h), radius=radius, fill=CARD_SHADOW
    )
    return shadow.filter(ImageFilter.GaussianBlur(blur / 2))


def _dotted_bg(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    step = 32
    for y in range(0, CANVAS_H, step):
        for x in range(0, CANVAS_W, step):
            draw.ellipse((x, y, x + 2, y + 2), fill=BG_DOTS)


def _top_gradient(img: Image.Image, height: int = 12) -> None:
    for x in range(CANVAS_W):
        t = x / CANVAS_W
        r = int(37 * (1 - t) + 20 * t)
        g = int(99 * (1 - t) + 184 * t)
        b = int(235 * (1 - t) + 166 * t)
        ImageDraw.Draw(img).line([(x, 0), (x, height)], fill=(r, g, b))


def _draw_header(img: Image.Image, content: CarouselContent) -> int:
    draw = ImageDraw.Draw(img)
    y = MARGIN + 40

    dot_r = 12
    draw.ellipse((MARGIN, y + 10, MARGIN + dot_r * 2, y + 10 + dot_r * 2), fill=TEAL)
    label_font = _font(28, bold=True)
    label = f"{content.brand.upper()}  ·  {content.topic_label.upper()}"
    draw.text(
        (MARGIN + dot_r * 2 + 20, y + 6),
        label,
        font=label_font,
        fill=TEAL,
        spacing=4,
    )

    title_font = _font(132, bold=True)
    title_y = y + 70
    for line in _wrap(title_font, content.title, CANVAS_W - MARGIN * 2 - 360):
        draw.text((MARGIN, title_y), line, font=title_font, fill=INK)
        title_y += 150

    sub_font = _font(40)
    title_y += 10
    for line in _wrap(sub_font, content.subtitle, CANVAS_W - MARGIN * 2 - 360):
        draw.text((MARGIN, title_y), line, font=sub_font, fill=MUTED)
        title_y += 56

    badge_size = 240
    badge_x = CANVAS_W - MARGIN - badge_size
    badge_y = y
    _rounded(
        draw,
        (badge_x, badge_y, badge_x + badge_size, badge_y + badge_size),
        radius=40,
        fill=(219, 234, 254),
        outline=(147, 197, 253),
        width=3,
    )
    num_font = _font(140, bold=True)
    num = str(len(content.tips))
    nw = _text_width(num_font, num)
    draw.text(
        (badge_x + (badge_size - nw) / 2, badge_y + 30),
        num,
        font=num_font,
        fill=BLUE_DARK,
    )
    sub_badge = _font(26, bold=True)
    sw = _text_width(sub_badge, content.topic_label.upper())
    draw.text(
        (badge_x + (badge_size - sw) / 2, badge_y + 180),
        content.topic_label.upper(),
        font=sub_badge,
        fill=BLUE_DARK,
    )

    divider_y = title_y + 40
    draw.line(
        [(MARGIN, divider_y), (CANVAS_W - MARGIN, divider_y)],
        fill=DIVIDER,
        width=2,
    )
    return divider_y + 50


def _draw_card(
    img: Image.Image,
    top: int,
    index: int,
    tip: Tip,
) -> int:
    draw = ImageDraw.Draw(img)
    accent = ACCENTS[index % len(ACCENTS)]

    card_x = MARGIN
    card_w = CANVAS_W - MARGIN * 2
    card_h = 300
    radius = 28

    shadow = _drop_shadow((card_w, card_h), radius)
    img.alpha_composite(shadow, (card_x - 24, top - 12))

    _rounded(
        draw,
        (card_x, top, card_x + card_w, top + card_h),
        radius=radius,
        fill=CARD_BG,
    )
    stripe_w = 14
    _rounded(
        draw,
        (card_x, top, card_x + stripe_w + 20, top + card_h),
        radius=radius,
        fill=accent["pill_bg"],
    )
    draw.rectangle(
        (card_x + stripe_w + 10, top, card_x + stripe_w + 20, top + card_h),
        fill=accent["pill_bg"],
    )

    num_font = _font(110, bold=True)
    number_text = f"{index + 1:02d}"
    draw.text(
        (card_x + 40, top + 90),
        number_text,
        font=num_font,
        fill=accent["number"],
    )

    content_x = card_x + 260
    content_w = card_w - 300

    pill_font = _font(24, bold=True)
    pill_text = tip.category.upper()
    pw = _text_width(pill_font, pill_text)
    pill_pad_x, pill_pad_y = 22, 10
    pill_y = top + 40
    _rounded(
        draw,
        (
            content_x,
            pill_y,
            content_x + pw + pill_pad_x * 2,
            pill_y + 24 + pill_pad_y * 2 - 4,
        ),
        radius=14,
        fill=accent["pill_bg"],
    )
    draw.text(
        (content_x + pill_pad_x, pill_y + pill_pad_y - 2),
        pill_text,
        font=pill_font,
        fill=accent["pill_fg"],
    )

    title_font = _font(48, bold=True)
    title_y = pill_y + 70
    title_lines = _wrap(title_font, tip.title, content_w)
    for line in title_lines[:2]:
        draw.text((content_x, title_y), line, font=title_font, fill=INK)
        title_y += 62

    desc_font = _font(32)
    desc_lines = _wrap(desc_font, tip.description, content_w)
    desc_y = title_y + 6
    for line in desc_lines[:2]:
        draw.text((content_x, desc_y), line, font=desc_font, fill=MUTED)
        desc_y += 44

    result_font = _font(30, bold=True)
    result_text = f"→  Rezultati: {tip.result}"
    result_y = desc_y + 20
    _rounded(
        draw,
        (content_x, result_y, card_x + card_w - 40, result_y + 70),
        radius=14,
        fill=(219, 234, 254),
    )
    draw.text(
        (content_x + 24, result_y + 20),
        result_text,
        font=result_font,
        fill=BLUE_DARK,
    )

    return top + card_h + 40


def _draw_footer(img: Image.Image, content: CarouselContent) -> None:
    draw = ImageDraw.Draw(img)
    y = CANVAS_H - 200

    if PROFILE_PATH.exists():
        profile = Image.open(PROFILE_PATH)
        avatar = _circle_crop(profile, 120)
        img.alpha_composite(avatar, (MARGIN, y))
    else:
        draw.ellipse(
            (MARGIN, y, MARGIN + 120, y + 120),
            fill=(94, 234, 212),
        )

    handle_font = _font(38, bold=True)
    brand_font = _font(28)
    draw.text((MARGIN + 150, y + 20), content.handle, font=handle_font, fill=INK)
    draw.text((MARGIN + 150, y + 68), content.brand, font=brand_font, fill=MUTED)

    cta_font = _font(34, bold=True)
    cta_pad_x, cta_pad_y = 48, 30
    cta_w = _text_width(cta_font, content.cta) + cta_pad_x * 2
    cta_h = 44 + cta_pad_y * 2
    cta_x = CANVAS_W - MARGIN - cta_w
    cta_y = y + 18

    shadow = _drop_shadow((cta_w, cta_h), 22, blur=20)
    img.alpha_composite(shadow, (cta_x - 20, cta_y - 8))

    gradient = Image.new("RGBA", (cta_w, cta_h), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(gradient)
    for i in range(cta_w):
        t = i / max(cta_w - 1, 1)
        r = int(29 * (1 - t) + 13 * t)
        g = int(78 * (1 - t) + 148 * t)
        b = int(216 * (1 - t) + 136 * t)
        gdraw.line([(i, 0), (i, cta_h)], fill=(r, g, b, 255))
    mask = Image.new("L", (cta_w, cta_h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, cta_w, cta_h), radius=22, fill=255)
    button = Image.new("RGBA", (cta_w, cta_h), (0, 0, 0, 0))
    button.paste(gradient, (0, 0), mask)
    img.alpha_composite(button, (cta_x, cta_y))

    draw = ImageDraw.Draw(img)
    draw.text(
        (cta_x + cta_pad_x, cta_y + cta_pad_y - 2),
        content.cta,
        font=cta_font,
        fill=(255, 255, 255),
    )


def render(content: CarouselContent, out_path: Path | None = None) -> Path:
    img = Image.new("RGBA", (CANVAS_W, CANVAS_H), BG + (255,))
    _dotted_bg(img)
    _top_gradient(img)

    next_y = _draw_header(img, content)
    for i, tip in enumerate(content.tips):
        next_y = _draw_card(img, next_y, i, tip)

    _draw_footer(img, content)

    OUTPUT_DIR.mkdir(exist_ok=True)
    out_path = out_path or (OUTPUT_DIR / "carousel.png")
    img.convert("RGB").save(out_path, "PNG", optimize=True)
    return out_path
