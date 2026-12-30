#!/usr/bin/env python3
"""Generate the 1200x630 branded Open Graph share image for AnimeFans.

Run by .github/workflows/og-image.yml on GitHub (the Muse GitHub connector
can only push UTF-8 text, so the binary JPG is generated in CI from cover
images already in this repository) and committed back as og-animefans-v2.jpg.
Versioned filename busts WhatsApp/Facebook preview caches.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "og-animefans-v2.jpg")

FONT_CANDIDATES_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]
FONT_CANDIDATES_REG = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
]


def font(candidates, size):
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


# Background: dark navy -> blue gradient with soft cyan glows (site identity).
img = Image.new("RGB", (W, H))
px = img.load()
for y in range(H):
    for x in range(W):
        t = (x / W) * 0.6 + (y / H) * 0.4
        px[x, y] = (int(4 + 10 * t), int(22 + 55 * t), int(38 + 90 * t))
d = ImageDraw.Draw(img, "RGBA")
for cx, cy, r, a in [(1050, 60, 260, 40), (80, 600, 220, 35), (620, 640, 180, 25)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(56, 189, 248, a))

# Tilted manga-cover collage on the right, from covers already in the repo.
covers = [
    "Tokyo-revengers-vol-1.jpg",
    "chainsaw man.jpg",
    "jujutsu-kaisen-vol-1.jpg",
    "one-piece-vol-1.jpg",
    "Monthly-Girls-Nozaki-kun-vol-1.jpg",
]
positions = [(700, 70, -7), (860, 45, 5), (1010, 80, -4), (775, 330, 6), (945, 315, -6)]
for name, (x, y, ang) in zip(covers, positions):
    path = os.path.join(ROOT, name)
    if not os.path.exists(path):
        continue
    c = Image.open(path).convert("RGB")
    c.thumbnail((210, 300))
    bg = Image.new("RGB", (210, 300), (20, 20, 20))
    bg.paste(c, ((210 - c.width) // 2, (300 - c.height) // 2))
    card = Image.new("RGBA", (226, 316), (255, 255, 255, 255))
    card.paste(bg, (8, 8))
    shadow = Image.new("RGBA", (226, 316), (0, 0, 0, 160)).filter(ImageFilter.GaussianBlur(12))
    card = card.rotate(ang, expand=True, resample=Image.BICUBIC)
    shadow = shadow.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.paste(shadow, (x + 10, y + 14), shadow)
    img.paste(card, (x, y), card)

d = ImageDraw.Draw(img, "RGBA")
bold, reg = FONT_CANDIDATES_BOLD, FONT_CANDIDATES_REG
# Square AF logo mark, like the navbar.
d.rounded_rectangle([60, 55, 150, 145], radius=14, fill=(0, 119, 182, 255))
d.text((105, 100), "AF", font=font(bold, 52), fill="white", anchor="mm")
# Wordmark: Anime (near-white) + Fans (cyan), navbar colours.
title_font = font(bold, 86)
d.text((60, 175), "Anime", font=title_font, fill=(234, 247, 251))
d.text((60 + d.textlength("Anime", font=title_font), 175), "Fans",
       font=title_font, fill=(56, 189, 248))
d.text((63, 285), "Manga · Figurine · Cosplay", font=font(bold, 40), fill=(186, 230, 253))
d.text((63, 345), "a Brescia", font=font(bold, 40), fill=(186, 230, 253))
# Hook pill.
d.rounded_rectangle([60, 430, 610, 505], radius=37, fill=(56, 189, 248, 255))
d.text((335, 468), "Vota il Manga della Settimana", font=font(bold, 28),
       fill=(4, 32, 48), anchor="mm")
d.text((63, 535), "animefans.it — la community dei fan", font=font(reg, 30),
       fill=(224, 242, 254))
img.save(OUT, quality=88)
print(OUT, os.path.getsize(OUT))
