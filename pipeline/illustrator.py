import io
import os
import random
import textwrap
from urllib.parse import quote
import requests
from dotenv import load_dotenv
from PIL import Image, ImageDraw, ImageFont
from pipeline.satire_engine import CartoonBlueprint

load_dotenv()


def _load_comic_font(size: int) -> ImageFont.FreeTypeFont:
    font_candidates = [
        "/System/Library/Fonts/Supplemental/Comic Sans MS Bold.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for path in font_candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except Exception:
                continue
    return ImageFont.load_default(size=size)


def _generate_raw_art(prompt: str) -> Image.Image:
    """Generates clean, flat 2D comic strip illustration without 3D distortion or gibberish text."""
    style_prompt = (
        f"Flat 2D newspaper comic strip illustration, {prompt}, "
        "simple expressive Indian cartoon characters, clean black ink outlines, "
        "flat cel-shaded watercolor colors, minimal solid light cream background at the top, "
        "classic Sunday newspaper comic art, strictly no text, no letters, no words, no numbers"
    )

    encoded = quote(style_prompt)
    seed = random.randint(1, 999999)
    url = f"https://image.pollinations.ai/prompt/{encoded}?width=800&height=700&model=flux&seed={seed}&nologo=true"

    res = requests.get(url, timeout=60)
    res.raise_for_status()
    return Image.open(io.BytesIO(res.content)).convert("RGB")


def render_cartoon_image(blueprint: CartoonBlueprint, output_path: str = "output/latest_cartoon.png") -> str:
    art = _generate_raw_art(blueprint.visual_scene_prompt).resize((800, 700))

    draw_art = ImageDraw.Draw(art)
    bubble_font = _load_comic_font(22)
    wrapped_bubble = textwrap.fill(blueprint.speech_bubble_text.upper(), width=32)

    bbox = draw_art.multiline_textbbox((0, 0), wrapped_bubble, font=bubble_font, align="center")
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]

    pad_x, pad_y = 36, 20
    cx, cy = 400, 90
    x0 = max(30, cx - text_w // 2 - pad_x)
    y0 = max(20, cy - text_h // 2 - pad_y)
    x1 = min(770, cx + text_w // 2 + pad_x)
    y1 = min(215, cy + text_h // 2 + pad_y)

    tail = [(cx - 15, y1 - 4), (cx + 15, y1 - 4), (cx - 25, y1 + 36)]
    draw_art.polygon(tail, fill="#FFFFFF", outline="#111111")
    draw_art.ellipse([x0, y0, x1, y1], fill="#FFFFFF", outline="#111111", width=3)
    draw_art.polygon([(cx - 12, y1 - 6), (cx + 12, y1 - 6), (cx - 21, y1 + 30)], fill="#FFFFFF")

    draw_art.multiline_text(
        ((x0 + x1) // 2, (y0 + y1) // 2),
        wrapped_bubble,
        fill="#111111",
        font=bubble_font,
        anchor="mm",
        align="center",
    )

    canvas = Image.new("RGB", (840, 820), "#FFFFFF")
    draw = ImageDraw.Draw(canvas)

    header_font = _load_comic_font(25)
    footer_font = _load_comic_font(14)

    draw.rectangle([12, 12, 828, 808], outline="#111111", width=4)

    top_caption = textwrap.fill(blueprint.caption_top.upper(), width=46)
    draw.multiline_text((420, 48), top_caption, fill="#111111", font=header_font, anchor="mm", align="center")

    canvas.paste(art, (20, 82))
    draw.rectangle([20, 82, 820, 782], outline="#111111", width=3)

    draw.text((420, 795), "CARTOON CHRONICLE  |  AUTONOMOUS AI EDITORIAL", fill="#444444", font=footer_font, anchor="mm")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    canvas.save(output_path)
    return output_path
