# Launcher icons for the Android app: Rhea's portrait, face-centred, in a rounded square, at every screen density.
# usage: python3 tools/android/icon.py <portrait.jpg> <res dir>
import os, sys
from PIL import Image, ImageDraw

src, res = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
w, h = im.size
side = int(min(w, h) * 0.62)               # head and shoulders
left, top = (w - side) // 2, int(h * 0.06)
face = im.crop((left, top, left + side, top + side))
for name, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
    big = face.resize((px * 4, px * 4), Image.LANCZOS)
    mask = Image.new("L", big.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, big.width - 1, big.height - 1), radius=big.width // 5, fill=255)
    out = Image.new("RGBA", big.size, (0, 0, 0, 0)); out.paste(big, (0, 0), mask)
    d = os.path.join(res, f"mipmap-{name}"); os.makedirs(d, exist_ok=True)
    out.resize((px, px), Image.LANCZOS).save(os.path.join(d, "ic_launcher.png"))
