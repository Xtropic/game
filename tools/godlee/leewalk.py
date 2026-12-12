"""Lee's walking cut-out: the painting stands in a wide fighting stance (one leg bent and foreshortened, its foot
turned back), which a puppet walk can't hide. Rebuild him with two equal, straight legs: his longer, straighter
right-hand leg is turned upright about its hip and used for both (the far one a shade darker); the shoe keeps its
own angle. Writes public-godlee/painted/people/lee-walk.webp and its rig entry."""
import json, math
import numpy as np
from PIL import Image, ImageEnhance
from scipy import ndimage

P = "public-godlee/painted/people/"
src = Image.open(P + "lee.webp").convert("RGBA"); A = np.array(src)
H, W = A.shape[:2]
CROTCH, ANKLE = 288, 482          # where the legs part; where the shoe starts (on the long leg)
hip = (183.0, 290.0)              # the long leg's hip (middle of its top)
alpha = A[:, :, 3] > 20
lab, n = ndimage.label(alpha[CROTCH:])
right = lab == lab[480 - CROTCH, 271]          # the long leg, from the crotch down
legmask = np.zeros((H, W), bool); legmask[CROTCH:] = right
xs = np.where(legmask[ANKLE])[0]; ankle = ((xs.min() + xs.max()) / 2, float(ANKLE))
ang = math.atan2(ankle[0] - hip[0], ankle[1] - hip[1])   # how far the leg leans out
L = math.hypot(ankle[0] - hip[0], ankle[1] - hip[1])

def piece(mask):
    a = A.copy(); a[~mask] = 0; return Image.fromarray(a)
legpart = legmask.copy(); legpart[ANKLE + 10:] = False
legpart[250:CROTCH, 148:226] |= alpha[250:CROTCH, 148:226]   # his hip too: turned, it fills the leg's top corner
foot = legmask.copy(); foot[:ANKLE] = False
# turn the leg upright about its hip (PIL rotates counter-clockwise for positive degrees, about `center`)
leg_up = piece(legpart).rotate(-math.degrees(ang), resample=Image.BICUBIC, center=hip)
newH = int(H + (hip[1] + L - ankle[1]) + 4)
out = Image.new("RGBA", (W, newH))
torso_a0 = A[:, :, 3].copy(); torso_a0[CROTCH:] = 0
torso = A.copy(); torso[CROTCH + 4:] = 0; torso[legmask] = 0

torso_a = np.zeros((newH, W), np.uint8); torso_a[:H] = torso_a0
footimg = piece(foot); dx, dy = hip[0] - ankle[0], hip[1] + L - ankle[1]

def add_leg(at_x, dark):
    layer = Image.new("RGBA", (W, newH))
    layer.alpha_composite(leg_up, (int(round(at_x - hip[0])), 0))
    layer.alpha_composite(footimg, (int(round(at_x - hip[0] + dx)), int(round(dy))))
    la = np.array(layer); la[:CROTCH, :, 3] = np.minimum(la[:CROTCH, :, 3], torso_a[:CROTCH]); layer = Image.fromarray(la)
    if dark: rgb = ImageEnhance.Brightness(layer.convert("RGB")).enhance(0.82).convert("RGBA"); rgb.putalpha(layer.getchannel("A")); layer = rgb
    out.alpha_composite(layer)
HIPL, HIPR = 112.0, 183.0
add_leg(HIPL, True); add_leg(HIPR, False)
out.alpha_composite(Image.fromarray(torso))
o = np.array(out); solid = ndimage.binary_fill_holes(o[:, :, 3] > 20)   # no pinholes of background in the legs
holes = solid & (o[:, :, 3] < 200); holes[:CROTCH] = False; o[holes, 3] = 255   # (legs only: the arms' gaps stay open)
out = Image.fromarray(o)
bb = out.getbbox(); out = out.crop((0, 0, W, bb[3] + 1))
out.save(P + "lee-walk.webp", quality=92)
rig = json.load(open(P + "rig.json"))
bot = bb[3]
rig["lee-walk.webp"] = {"w": W, "h": out.height, "crotch": CROTCH + 2, "knee": int(CROTCH + L * 0.5), "split": (HIPL + HIPR) / 2,
                        "bot": bot, "stance": {"hipL": HIPL, "hipR": HIPR, "L": 0, "R": 0, "flip": 1}}
json.dump(rig, open(P + "rig.json", "w"))
print("lean", round(math.degrees(ang), 1), "len", round(L), "size", out.size, rig["lee-walk.webp"])
