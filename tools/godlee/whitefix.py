"""WARNING (round 4 audit, 21 Dec): run on all figures this punched see-through holes in painted white (a goat, a moth wing,
an armour shoulder, a brow, a sleeve). Use it only on a named file and check the -qc sheet; for new paintings cut with rembg
(~/code/god-lee-private/art/critters/cut2.py) instead.

Cut leftover white background out of painted cut-outs (Mathew 2026-12-21: "Make sure all the white patches are cut
out of all the imagery of critters, characters and recruits").

A white patch is a blob of near-pure, FLAT white (background left behind by the cut-out): very bright, almost no
colour, and almost no shading inside it. Painted white things (fur, shirts, eye whites) have shading, so they stay.
Blobs that touch the transparent edge, or are enclosed gaps (between an arm and a body), are made transparent with a
soft one-pixel edge. Originals are backed up to ~/code/god-lee-private/art/white-backup/ before any change.

Usage: python3 tools/godlee/whitefix.py [--dry] [files...]   (default: every cut-out the game shows)
Then QC: python3 tools/godlee/whitefix.py --qc <file> writes <file>-qc.png on magenta next to the backup.
"""
import glob, os, shutil, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
BACKUP = os.path.expanduser("~/code/god-lee-private/art/white-backup")
args = [a for a in sys.argv[1:] if not a.startswith("--")]
dry, qc = "--dry" in sys.argv, "--qc" in sys.argv


# white painted on purpose, flat enough to fool the test: the pram's knitted blanket
SKIP = {"loughlan.webp"}


def targets():
    pats = ["public-godlee/battle/*.webp", "public-godlee/painted/people/*.webp", "public-godlee/critters/*.webp"]
    return sorted(f for p in pats for f in glob.glob(os.path.join(ROOT, p)) if os.path.basename(f) not in SKIP)


def fix(path):
    im = Image.open(path)
    if im.mode != "RGBA": return 0
    a = np.asarray(im).astype(np.int32)
    al, rgb = a[..., 3], a[..., :3]
    if (al < 10).mean() < 0.03: return 0  # not a cut-out
    mx, mn = rgb.max(2), rgb.min(2)
    lum = rgb.mean(2)
    white = (al > 120) & (mn > 236) & (mx - mn < 16)
    lab, n = ndimage.label(white)
    if not n: return 0
    trans = ndimage.binary_dilation(al < 10, iterations=2)
    kill = np.zeros_like(white)
    for i in range(1, n + 1):
        comp = lab == i
        sz = int(comp.sum())
        if sz < 60: continue
        flat = lum[comp].std() < 3.2
        touches = bool((comp & trans).any())
        # flat white touching the outside is background; a flat enclosed gap bigger than an eye-glint is too
        if flat and (touches or sz > 220): kill |= comp
    if not kill.any(): return 0
    if dry: return int(kill.sum())
    os.makedirs(BACKUP, exist_ok=True)
    bk = os.path.join(BACKUP, os.path.relpath(path, ROOT).replace("/", "__"))
    if not os.path.exists(bk): shutil.copy2(path, bk)
    grow = ndimage.binary_dilation(kill, iterations=1)  # take the anti-aliased rim with it
    new = al.copy(); new[grow] = 0
    alpha = Image.fromarray(new.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    out = im.copy(); out.putalpha(alpha)
    out.save(path, "WEBP", quality=90)
    return int(kill.sum())


def qc_sheet(path):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 0, 255, 255)); bg.alpha_composite(im)
    os.makedirs(BACKUP, exist_ok=True)
    bg.convert("RGB").save(os.path.join(BACKUP, os.path.basename(path) + "-qc.png"))


if qc:
    for f in args: qc_sheet(f)
    sys.exit()
total = 0
if not args: sys.exit('Name the files to fix (see the warning at the top).')
for f in args:
    k = fix(f)
    if k: total += 1; print(f"{'would cut' if dry else 'cut'} {k:6d} px  {os.path.relpath(f, ROOT)}")
print(total, "files", "would change" if dry else "changed")
