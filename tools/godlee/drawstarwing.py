"""Code-painted Starwing portrait for its join card: a small bright bird whose wings are leaded stained glass,
on a soft gold star glow. Writes public-godlee/critters/starwing.webp (transparent)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 1024
random.seed(7)
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))

# glow + star rays
glow = Image.new("RGBA", (S, S), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
for r in range(420, 0, -6):
    a = int(110 * (1 - r / 420) ** 1.6)
    g.ellipse([S/2 - r, S/2 - r, S/2 + r, S/2 + r], fill=(255, 226, 140, a))
for i in range(12):
    ang = i * math.pi / 6 + 0.13
    pts = [(S/2, S/2), (S/2 + math.cos(ang - .05) * 500, S/2 + math.sin(ang - .05) * 500), (S/2 + math.cos(ang + .05) * 500, S/2 + math.sin(ang + .05) * 500)]
    g.polygon(pts, fill=(255, 240, 190, 40))
img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(6)))

COLS = [(232, 70, 90), (250, 160, 60), (250, 220, 80), (90, 200, 120), (70, 160, 230), (130, 100, 220), (220, 110, 200)]
LEAD = (40, 30, 30, 255)

def wing(cx, cy, side):
    """A wing as a fan of stained-glass panes."""
    d = ImageDraw.Draw(img)
    rows, fe = 3, 7
    for row in range(rows):
        r0, r1 = 70 + row * 95, 70 + (row + 1) * 95
        for k in range(fe):
            a0 = math.radians(-160 + k * 20 + row * 4) if side < 0 else math.radians(-20 - k * 20 - row * 4)
            a1 = a0 + (math.radians(20) if side < 0 else -math.radians(20))
            pts = [(cx + math.cos(a0) * r0, cy + math.sin(a0) * r0 * .8), (cx + math.cos(a0) * r1, cy + math.sin(a0) * r1 * .8),
                   (cx + math.cos(a1) * r1, cy + math.sin(a1) * r1 * .8), (cx + math.cos(a1) * r0, cy + math.sin(a1) * r0 * .8)]
            c = COLS[(k + row * 2) % len(COLS)]
            light = 1.15 - row * .12
            d.polygon(pts, fill=(min(255, int(c[0] * light)), min(255, int(c[1] * light)), min(255, int(c[2] * light)), 235), outline=LEAD, width=9)
            # glint
            mx, my = sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4
            GL.ellipse([mx - 10, my - 16, mx + 2, my - 4], fill=(255, 255, 255, 150))

shine = Image.new("RGBA", (S, S), (0, 0, 0, 0)); GL = ImageDraw.Draw(shine)
cx, cy = S/2, S/2 + 40
wing(cx - 40, cy - 30, -1); wing(cx + 40, cy - 30, 1)
d = ImageDraw.Draw(img)
# tail: three long glass feathers
for i, ang in enumerate([75, 90, 105]):
    a = math.radians(ang)
    tip = (cx + math.cos(a) * 330, cy + 60 + math.sin(a) * 330)
    l = (cx + math.cos(a + .25) * 90, cy + 60 + math.sin(a + .25) * 90); r = (cx + math.cos(a - .25) * 90, cy + 60 + math.sin(a - .25) * 90)
    d.polygon([l, tip, r, (cx, cy + 40)], fill=COLS[(i * 2 + 4) % 7] + (235,), outline=LEAD, width=8)
# body and head: warm white-gold
d.ellipse([cx - 78, cy - 100, cx + 78, cy + 95], fill=(255, 244, 214, 255), outline=LEAD, width=10)
d.ellipse([cx - 80, cy - 235, cx + 80, cy - 85], fill=(255, 248, 226, 255), outline=LEAD, width=10)
# crest: a little star
sx, sy = cx, cy - 262
star = []
for i in range(10):
    r = 46 if i % 2 == 0 else 19; a = -math.pi / 2 + i * math.pi / 5
    star.append((sx + math.cos(a) * r, sy + math.sin(a) * r))
d.polygon(star, fill=(255, 214, 80, 255), outline=LEAD, width=7)
# eyes (big, bright, friendly) and beak
for ex in (-32, 32):
    d.ellipse([cx + ex - 21, cy - 185, cx + ex + 21, cy - 141], fill=(40, 60, 120, 255))
    d.ellipse([cx + ex - 9, cy - 180, cx + ex + 3, cy - 168], fill=(255, 255, 255, 255))
d.polygon([(cx - 18, cy - 132), (cx + 18, cy - 132), (cx, cy - 100)], fill=(250, 170, 60, 255), outline=LEAD, width=5)
for ex in (-55, 55): GL.ellipse([cx + ex - 18, cy - 135, cx + ex + 18, cy - 117], fill=(255, 140, 150, 110))  # rosy cheeks
GL.ellipse([cx - 45, cy - 60, cx + 5, cy + 10], fill=(255, 255, 255, 110))  # chest shine
img.alpha_composite(shine)
d = ImageDraw.Draw(img)
# sparkles
for _ in range(40):
    x, y = random.uniform(80, S - 80), random.uniform(80, S - 80)
    if math.hypot(x - cx, y - cy) < 260: continue
    s = random.uniform(3, 9)
    d.polygon([(x, y - s * 2), (x + s * .5, y), (x, y + s * 2), (x - s * .5, y)], fill=(255, 250, 210, 220))
    d.polygon([(x - s * 2, y), (x, y + s * .5), (x + s * 2, y), (x, y - s * .5)], fill=(255, 250, 210, 220))
img.resize((512, 512), Image.LANCZOS).save("public-godlee/critters/starwing.webp", quality=92)
print("ok")
