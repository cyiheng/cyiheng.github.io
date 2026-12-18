#!/usr/bin/env python3
"""Generate the typographic Open Graph card used for link previews.

The card is intentionally image-free: no personal photograph has been approved
for publication. Run from the project root:

    python scripts/make_og_card.py
"""

from __future__ import annotations

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "images" / "og-card.png"

WIDTH, HEIGHT = 1200, 630
BG = "#f8f5ef"
INK = "#1c2222"
MUTED = "#646a66"
ACCENT = "#7c2d2a"
RING = "#e6d6cb"
RULE = "#d8c5ba"


def load_font(candidates: list[str], size: int, fallback: str) -> ImageFont.FreeTypeFont:
    for candidate in candidates:
        path = Path(candidate)
        if path.is_file():
            return ImageFont.truetype(str(path), size=size)
    for candidate in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        path = Path(candidate)
        if path.is_file():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default(size=size)


def main() -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)

    windows_fonts = Path(os.environ.get("WINDIR", "")) / "Fonts"

    serif_bold = load_font(
        [
            windows_fonts / "georgiab.ttf",
            "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
            "/Library/Fonts/Georgia Bold.ttf",
        ],
        134,
        "serif-bold",
    )
    serif = load_font(
        [
            windows_fonts / "georgia.ttf",
            "/System/Library/Fonts/Supplemental/Georgia.ttf",
            "/Library/Fonts/Georgia.ttf",
        ],
        40,
        "serif-regular",
    )
    sans_semibold = load_font(
        [
            windows_fonts / "seguisb.ttf",
            windows_fonts / "segoeui.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
        ],
        22,
        "sans-semibold",
    )
    sans = load_font(
        [
            windows_fonts / "segoeui.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
        ],
        25,
        "sans",
    )

    # A quiet "motion phase" motif: concentric rings on the right edge.
    ring_center = (1015, 318)
    for radius in (180, 232, 284):
        box = (
            ring_center[0] - radius,
            ring_center[1] - radius,
            ring_center[0] + radius,
            ring_center[1] + radius,
        )
        draw.ellipse(box, outline=RING, width=2)

    draw.rectangle((0, 0, WIDTH, 10), fill=ACCENT)

    left = 88
    eyebrow = "ASSISTANT PROFESSOR  ·  XI'AN JIAOTONG-LIVERPOOL UNIVERSITY"
    draw.text((left, 78), eyebrow, font=sans_semibold, fill=ACCENT, anchor="lt")

    name = "Yiheng Cao"
    name_y = 136
    draw.text((left, name_y), name, font=serif_bold, fill=INK, anchor="lt")

    name_box = draw.textbbox((left, name_y), name, font=serif_bold, anchor="lt")
    if name_box[2] > WIDTH - 70:
        raise ValueError("The name does not fit on the Open Graph card.")

    rule_y = 335
    draw.rectangle((left, rule_y, left + 132, rule_y + 4), fill=ACCENT)

    focus = "Generative AI for medical imaging"
    draw.text((left, 378), focus, font=serif, fill=INK, anchor="lt")
    focus_box = draw.textbbox((left, 378), focus, font=serif, anchor="lt")
    if focus_box[2] > WIDTH - 70:
        raise ValueError("The focus line does not fit on the Open Graph card.")

    footer = "Suzhou, China   ·   cyiheng.github.io"
    draw.text((left, 540), footer, font=sans, fill=MUTED, anchor="lt")
    draw.rectangle((left, 582, WIDTH - left, 582 + 1), fill=RULE)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUTPUT, format="PNG", optimize=True)
    print(f"wrote {OUTPUT.relative_to(ROOT)} ({image.width}×{image.height})")


if __name__ == "__main__":
    main()
