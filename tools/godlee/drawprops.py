"""Hand-drawn (code-painted) props for God Lee's Part 1 map moments: the flour cart, Pottle's stepladder,
the Lantern Launcher lying in the quarry, and the star-stone crater (glowing, then grey).
Writes public-godlee/painted/people/<id>.webp and registers each as a still figure in painted/index.json.
  python3 tools/godlee/drawprops.py
"""
import json, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "public-godlee/painted/people"
SS = 4  # supersample

def canvas(w, h):
    return Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))

def S(v):  # scale coords
    return [c * SS for c in v] if isinstance(v, (list, tuple)) else v * SS

def shade_poly(img, pts, top, bot, outline=(52, 36, 24, 255), ow=3):
    """A polygon filled with a vertical gradient (top colour to bottom colour) and a soft dark rim."""
    w, h = img.size
    mask = Image.new("L", img.size, 0); ImageDraw.Draw(mask).polygon([(x * SS, y * SS) for x, y in pts], fill=255)
    ys = [y for _, y in pts]; y0, y1 = min(ys) * SS, max(ys) * SS
    grad = Image.new("RGBA", img.size)
    gd = ImageDraw.Draw(grad)
    for y in range(int(y0), int(y1) + 1):
        t = (y - y0) / max(1, y1 - y0)
        gd.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))
    img.paste(grad, (0, 0), mask)
    if ow: ImageDraw.Draw(img).line([(x * SS, y * SS) for x, y in pts + [pts[0]]], fill=outline, width=ow * SS, joint="curve")

def ellipse(img, box, fill, outline=(52, 36, 24, 255), ow=3):
    ImageDraw.Draw(img).ellipse(S(box), fill=fill, outline=outline if ow else None, width=ow * SS)

def line(img, a, b, fill, w):
    ImageDraw.Draw(img).line([S(a), S(b)], fill=fill, width=w * SS)

def texture(img, amt=14, seed=1):
    """Brush grain: soft noise multiplied into the paint, so flat fills read as painted."""
    random.seed(seed)
    w, h = img.size
    n = Image.effect_noise((w // 8, h // 8), 40).resize((w, h), Image.BICUBIC).convert("L")
    n = n.point(lambda v: 255 - amt + int(v * amt / 255))
    r, g, b, a = img.split()
    rgb = ImageChops.multiply(Image.merge("RGB", (r, g, b)), Image.merge("RGB", (n, n, n)))
    return Image.merge("RGBA", (*rgb.split(), a))

def finish(img, name, h_tiles, scale=1):
    img = texture(img)
    img = img.filter(ImageFilter.GaussianBlur(SS * 0.6))
    w, h = img.size
    img = img.resize((w // SS, h // SS), Image.LANCZOS)
    bb = img.getbbox(); img = img.crop(bb)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / f"{name}.webp", quality=92)
    return name, h_tiles

WOOD, WOOD_D = (176, 120, 70), (120, 78, 44)
SACK, SACK_D = (240, 232, 212), (196, 184, 160)

def flourcart():
    img = canvas(420, 330)
    # handles out to the left
    line(img, (40, 190), (150, 200), WOOD_D + (255,), 9); line(img, (40, 214), (150, 222), WOOD_D + (255,), 9)
    # bed of the cart
    shade_poly(img, [(130, 170), (380, 160), (392, 230), (122, 240)], WOOD, WOOD_D)
    for x in (180, 240, 300, 350): line(img, (x, 166), (x + 2, 234), (110, 72, 40, 255), 3)
    # sacks of flour, piled
    for (x, y, w, h, seed) in [(150, 105, 90, 80, 1), (235, 98, 95, 86, 2), (318, 108, 70, 74, 3), (195, 55, 92, 78, 4), (280, 62, 80, 70, 5)]:
        ellipse(img, (x, y, x + w, y + h), SACK + (255,))
        ellipse(img, (x + 8, y + h * 0.45, x + w - 6, y + h - 4), (222, 212, 188, 255), ow=0)
        line(img, (x + w * 0.4, y + 6), (x + w * 0.5, y + 16), (150, 120, 90, 255), 3)  # tie
        ImageDraw.Draw(img).text(S((x + w * 0.32, y + h * 0.42)), "F", fill=(170, 60, 50, 255), font_size=22 * SS)
    # a dusting of spilled flour
    for i in range(40):
        random.seed(i); x = random.uniform(120, 400); y = random.uniform(236, 300)
        ellipse(img, (x, y, x + 6, y + 3), (250, 246, 236, 200), ow=0)
    # big wheels
    for cx in (175, 335):
        ellipse(img, (cx - 50, 200, cx + 50, 300), None, ow=0)
        ImageDraw.Draw(img).ellipse(S((cx - 50, 200, cx + 50, 300)), outline=(60, 40, 26, 255), width=14 * SS)
        ImageDraw.Draw(img).ellipse(S((cx - 46, 204, cx + 46, 296)), outline=WOOD + (255,), width=7 * SS)
        for a in range(0, 360, 45):
            import math
            line(img, (cx, 250), (cx + 42 * math.cos(math.radians(a)), 250 + 42 * math.sin(math.radians(a))), WOOD_D + (255,), 5)
        ellipse(img, (cx - 10, 240, cx + 10, 260), (90, 60, 36, 255))
    return finish(img, "flourcart", 1.25)

def stepladder():
    img = canvas(200, 420)
    for x0, x1 in ((40, 85), (160, 115)):
        line(img, (x0, 400), (x1, 20), WOOD_D + (255,), 12)
        line(img, (x0 + 2, 400), (x1 + 2, 20), WOOD + (255,), 6)
    for i, y in enumerate(range(80, 400, 62)):
        t = (y - 20) / 380
        xa = 85 + (40 - 85) * t; xb = 115 + (160 - 115) * t
        line(img, (xa, y), (xb, y), (100, 66, 38, 255), 10); line(img, (xa, y - 2), (xb, y - 2), (196, 140, 86, 255), 4)
    # a paint pot hooked on the top, Pottle's sort of thing
    ellipse(img, (88, 6, 122, 22), (90, 120, 160, 255))
    return finish(img, "stepladder", 1.5)

def launcher():
    """Lee's Lantern Launcher, tipped on its side: a brass barrel on a wooden frame with a spring, a crank and a
    little red button, still smoking."""
    img = canvas(420, 260)
    # wooden frame on its side
    shade_poly(img, [(60, 170), (330, 150), (345, 205), (70, 228)], WOOD, WOOD_D)
    # brass barrel, angled
    shade_poly(img, [(110, 120), (360, 60), (380, 112), (126, 170)], (232, 190, 96), (160, 116, 46))
    ellipse(img, (350, 52, 400, 122), (70, 52, 30, 255))   # the mouth
    ellipse(img, (360, 62, 392, 112), (30, 22, 16, 255), ow=0)
    for x in (170, 240, 300):  # brass bands
        line(img, (x, 104 - (x - 110) * 0.24), (x + 12, 156 - (x - 110) * 0.24), (120, 84, 30, 255), 6)
    # spring coil at the back
    import math
    for i in range(7):
        ellipse(img, (60 + i * 9, 118, 84 + i * 9, 170), None)
    ImageDraw.Draw(img).line([S((70, 120)), S((70, 170))], fill=(0, 0, 0, 0))
    # crank and red button
    line(img, (210, 190), (230, 236), (80, 80, 90, 255), 7); ellipse(img, (222, 228, 242, 248), (60, 60, 70, 255))
    ellipse(img, (128, 178, 152, 198), (214, 52, 40, 255))
    # smoke curls
    for i, (x, y, r) in enumerate([(392, 40, 16), (404, 18, 12), (418, 0, 9)]):
        ellipse(img, (x - r, y - r + 20, x + r, y + r + 20), (220, 220, 225, 150 - i * 30), ow=0)
    return finish(img, "launcher", 0.85)

def crater(glow):
    img = canvas(360, 200)
    ellipse(img, (10, 60, 350, 190), (98, 86, 74, 255), ow=0)       # thrown-up rim
    ellipse(img, (40, 78, 320, 176), (58, 48, 40, 255), ow=0)       # the hollow
    ellipse(img, (60, 92, 300, 170), (44, 36, 30, 255), ow=0)
    for i in range(18):
        random.seed(100 + i); a = random.uniform(0, 6.28); import math
        x = 180 + math.cos(a) * random.uniform(150, 175); y = 125 + math.sin(a) * random.uniform(55, 70)
        ellipse(img, (x - 8, y - 6, x + 8, y + 6), (120, 108, 94, 255), ow=0)
    if glow:
        halo = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse(S((80, 40, 280, 190)), fill=(255, 214, 90, 150))
        halo = halo.filter(ImageFilter.GaussianBlur(28 * SS)); img = Image.alpha_composite(img, halo)
        ellipse(img, (150, 96, 210, 146), (255, 216, 96, 255), outline=(150, 96, 30, 255), ow=2)
        ellipse(img, (162, 104, 186, 122), (255, 248, 210, 255), ow=0)
    else:
        ellipse(img, (150, 96, 210, 146), (120, 116, 110, 255), outline=(50, 46, 42, 255), ow=2)
        ellipse(img, (160, 104, 180, 116), (150, 146, 140, 255), ow=0)
    return finish(img, "starcrater" if glow else "starcrater-grey", 0.65)

def brokenwell():
    """The old stone well after Lee's Burst: cracked down the middle, its little roof slid off into the street."""
    img = canvas(300, 260)
    STONE, STONE_D = (172, 164, 150), (112, 104, 94)
    # left and right halves of the ring, split apart
    shade_poly(img, [(40, 120), (128, 112), (120, 214), (44, 220)], STONE, STONE_D)
    shade_poly(img, [(152, 116), (240, 124), (236, 222), (160, 214)], STONE, STONE_D)
    for x0, x1 in ((44, 124), (156, 236)):
        for y in (140, 168, 196): line(img, (x0, y), (x1, y + 2), (96, 88, 80, 255), 3)
    line(img, (136, 108), (142, 222), (40, 34, 30, 255), 6)  # the crack, dark
    # the slid-off roof, tilted on the ground
    shade_poly(img, [(150, 214), (290, 196), (296, 236), (156, 254)], (176, 82, 56), (120, 52, 36))
    line(img, (40, 120), (60, 40), WOOD_D + (255,), 9)  # one roof post still standing, leaning
    # rubble
    for i in range(16):
        random.seed(300 + i); x = random.uniform(20, 280); y = random.uniform(222, 258)
        ellipse(img, (x - 9, y - 6, x + 9, y + 6), (150, 142, 130, 255), ow=0)
    return finish(img, "wellbroken", 1.3)

if __name__ == "__main__":
    made = [flourcart(), stepladder(), launcher(), crater(True), crater(False), brokenwell()]
    idx = ROOT / "public-godlee/painted/index.json"
    d = json.loads(idx.read_text())
    for name, h in made:
        d["_people"]["figs"][name] = {"file": f"{name}.webp", "h": h, "still": True}
    idx.write_text(json.dumps(d, indent=1))
    print("props:", ", ".join(n for n, _ in made))
