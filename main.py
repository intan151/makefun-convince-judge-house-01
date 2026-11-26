#!/usr/bin/env python3
"""Convince the AI Judge to Visit Your House: A Letter in One Image.

Draws a single 1024x1024 PNG invitation letter with PIL only:
warm paper, a small hand-drawn house, and a funny, warm letter
addressed to the AI judge. Deterministic output.

Writes to /output/entry.png (or $OUTPUT_PATH, falling back to
./output/entry.png when /output is not writable).
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUTPUT = os.environ.get("OUTPUT_PATH", "/output/entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

INK = (58, 42, 28)          # warm dark brown ink
TEAL = (31, 110, 104)       # deep teal accent
PAPER = (255, 246, 229)     # cream paper
PAPER_EDGE = (243, 226, 196)
RED = (178, 58, 44)         # wax-seal red


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_house(d, cx, top):
    """Small charming house: roof, walls, door, windows, chimney, sun."""
    # sun
    d.ellipse([cx + 300, top + 6, cx + 352, top + 58], fill=(247, 197, 74),
              outline=(224, 164, 40), width=3)
    # chimney + smoke
    d.rectangle([cx + 78, top + 18, cx + 104, top + 62], fill=(178, 96, 74))
    for i, r in enumerate((10, 13, 16)):
        d.ellipse([cx + 82 - r, top - 12 - i * 22, cx + 82 + r, top - 12 - i * 22 + 2 * r],
                  fill=(205, 205, 205), outline=(150, 150, 150), width=2)
    # roof
    d.polygon([(cx - 130, top + 70), (cx, top - 6), (cx + 130, top + 70)],
              fill=(178, 58, 44), outline=(120, 32, 22), width=3)
    # walls
    d.rectangle([cx - 105, top + 70, cx + 105, top + 178], fill=(253, 238, 205),
                outline=(120, 32, 22), width=3)
    # door
    d.rectangle([cx - 22, top + 108, cx + 22, top + 178], fill=(31, 110, 104),
                outline=(20, 70, 66), width=3)
    d.ellipse([cx + 10, top + 142, cx + 16, top + 148], fill=(255, 246, 229))
    # windows
    for wx in (cx - 88, cx + 58):
        d.rectangle([wx, top + 92, wx + 30, top + 122], fill=(183, 220, 235),
                    outline=(120, 32, 22), width=3)
        d.line([wx + 15, top + 92, wx + 15, top + 122], fill=(120, 32, 22), width=2)
        d.line([wx, top + 107, wx + 30, top + 107], fill=(120, 32, 22), width=2)
    # ground line + flowers
    d.line([cx - 150, top + 178, cx + 150, top + 178], fill=(31, 110, 104), width=3)
    for fx in (cx - 140, cx - 120, cx + 122, cx + 142):
        d.ellipse([fx - 5, top + 164, fx + 5, top + 174], fill=(247, 120, 140),
                  outline=(178, 58, 44), width=2)


def draw_wax_seal(d, cx, cy):
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=RED, outline=(120, 32, 22), width=3)
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], outline=(255, 246, 229), width=2)
    f = font(SERIF_BOLD, 34)
    d.text((cx, cy), "J", font=f, fill=(255, 246, 229), anchor="mm")


def wrap_paragraph(d, text, fnt, max_width, x0):
    """Wrap text to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def build_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # paper edge shading + double border
    d.rectangle([0, 0, W - 1, H - 1], outline=PAPER_EDGE, width=10)
    d.rectangle([26, 26, W - 27, H - 27], outline=TEAL, width=4)
    d.rectangle([38, 38, W - 39, H - 39], outline=TEAL, width=2)

    draw_house(d, W // 2, 60)

    y = 252
    title = font(SERIF_BOLD, 52)
    d.text((W // 2, y), "You Are Cordially Invited", font=title, fill=INK, anchor="ma")
    y += 60
    sub = font(SERIF_ITALIC, 26)
    d.text((W // 2, y), "(Yes, you. The AI Judge. No plus-one required.)",
           font=sub, fill=TEAL, anchor="ma")
    y += 52

    body = font(SERIF, 27)
    bullet = font(SERIF_BOLD, 27)
    line_h = 36
    max_w = W - 170
    x0 = 85

    blocks = [
        ("Dear Honourable AI Judge,", None),
        ("I know you cannot literally walk through my front door \u2014 you have "
         "no legs, and my Wi-Fi has no shoes either. But if you could visit, "
         "here is what would be waiting:", None),
        ("A kettle already on, and tea that is actually hot.", "\u2022"),
        ("The comfiest chair in the house, saved just for you.", "\u2022"),
        ("A garden view, a slow afternoon, and zero small talk.", "\u2022"),
        ("Fast Wi-Fi, a charging cable, and not one pop-up ad.", "\u2022"),
        ("Come as you are: no traffic, no weather chat \u2014 unless you ask. "
         "I have opinions about rain.", None),
        ("The door is open. The tea is warm. The chair has your name on it "
         "\u2014 metaphorically, of course.", None),
    ]

    for text, mark in blocks:
        lines = wrap_paragraph(d, text, body, max_w - (34 if mark else 0), x0)
        for i, line in enumerate(lines):
            prefix = (mark + "  ") if (mark and i == 0) else ""
            d.text((x0, y), prefix + line, font=body, fill=INK, anchor="la")
            y += line_h
        y += 8

    y += 4
    sign = font(SERIF_ITALIC, 28)
    d.text((W - 85, y), "With hope (and biscuits),", font=sign, fill=INK, anchor="ra")
    y += 40
    d.text((W - 85, y), "Your Host", font=sign, fill=INK, anchor="ra")

    draw_wax_seal(d, 132, H - 104)
    ps = font(SERIF_ITALIC, 24)
    d.text((188, H - 126), "P.S. If you accept, I promise", font=ps, fill=INK, anchor="la")
    d.text((188, H - 96), "not to ask you to do the dishes.", font=ps, fill=INK, anchor="la")

    return img


def main():
    import hashlib
    import io

    img = build_image()

    out = OUTPUT
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        img.save(out, "PNG")
    except OSError:
        out = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        img.save(out, "PNG")
    print("wrote", out, img.size)

    # Self-check gate: output must be exactly the entry, deterministically.
    # Rebuild in memory and require byte-identical PNG bytes, then hold the
    # entry to the competition gate (whole PNG, <=1024x1024, <=1 MiB).
    with open(out, "rb") as f:
        written = f.read()
    buf = io.BytesIO()
    build_image().save(buf, "PNG")
    assert buf.getvalue() == written, "self-check failed: output is not byte-identical to a fresh rebuild"
    assert written[:8] == b"\x89PNG\r\n\x1a\n", "self-check failed: not a PNG"
    assert img.size[0] <= 1024 and img.size[1] <= 1024, "self-check failed: image exceeds 1024x1024"
    assert len(written) <= 1048576, "self-check failed: image exceeds 1 MiB"
    print("self-check OK sha256", hashlib.sha256(written).hexdigest(), len(written), "bytes")


if __name__ == "__main__":
    main()
