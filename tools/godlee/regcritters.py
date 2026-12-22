"""Cut out and register the paintings of bred critter kinds (painted by god-lee-private/art/critters/genspecies.py).
Each new art/critters/species/<id>.png is cut off its background (cut2.py, rembg), saved as public-godlee/battle/<id>.webp
and added to public-godlee/battle/index.json, so src/edition/company.ts critterLook draws it (painted facing left).
Also writes a contact sheet of the new cut-outs on a dark and a light ground to check edges by eye.
Usage: python3 tools/godlee/regcritters.py [--redo id,id]"""
import json, os, subprocess, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRIV = os.path.expanduser("~/code/god-lee-private")
SRC = os.path.join(PRIV, "art/critters/species")
PY = os.path.join(PRIV, ".vo-venv/bin/python")
CUT = os.path.join(PRIV, "art/critters/cut2.py")
BATTLE = os.path.join(ROOT, "public-godlee/battle")
INDEX = os.path.join(BATTLE, "index.json")
SPECIES = {s["id"]: s for s in json.load(open(os.path.join(ROOT, "data/kith/species.json")))["species"]}
# how tall each kind stands in battle (people are 54): heavy kinds bigger, small flyers smaller
BIG = ("ironback", "bellower", "brineback", "loftbuck")
# paintings that came out facing right despite the prompt (checked by eye): not flagged "left"
RIGHT = {"dunehorn", "glowburrow", "marsh-bellow", "roarcat", "thunder-runner"}
# paintings rejected by eye (a robot with a red cross; stakes through its back; a scribbled signature on its wing): not used until repainted
REJECT = {"beacon", "drumdigger", "spraywing"}

redo = set(sys.argv[sys.argv.index("--redo") + 1].split(",")) if "--redo" in sys.argv else set()
index = json.load(open(INDEX))
new = []
for f in sorted(os.listdir(SRC)):
    if not f.endswith(".png"): continue
    sid = f[:-4]
    if sid not in SPECIES or sid in REJECT: continue
    out = os.path.join(BATTLE, sid + ".webp")
    if os.path.exists(out) and sid in index and sid not in redo: continue
    r = subprocess.run([PY, CUT, os.path.join(SRC, f), out], capture_output=True, text=True)
    if r.returncode: print("cut failed", sid, r.stderr[-300:]); continue
    s = SPECIES[sid]
    fams = s.get("parents") or [s.get("family")]
    h = 34 if any(x in BIG for x in fams) else 28
    if s["kind"] in ("legend", "heir"): h += 6
    index[sid] = {"file": sid + ".webp", "rig": "beast", "h": h, **({} if sid in RIGHT else {"left": True})}
    new.append(sid)
json.dump(index, open(INDEX, "w"), indent=1)
print(f"registered {len(new)}: {', '.join(new)}")
if new:  # contact sheet: each cut-out on dark and light, to spot white patches and green fringes
    cells = []
    for sid in new:
        im = Image.open(os.path.join(BATTLE, sid + ".webp")).convert("RGBA"); im.thumbnail((300, 220))
        cell = Image.new("RGB", (620, 230), (40, 34, 28)); cell.paste((215, 200, 170), (310, 0, 620, 230))
        cell.paste(im, (5, 5), im); cell.paste(im, (315, 5), im); cells.append(cell)
    sheet = Image.new("RGB", (620 * 3, 230 * ((len(cells) + 2) // 3)))
    for i, c in enumerate(cells): sheet.paste(c, (620 * (i % 3), 230 * (i // 3)))
    p = os.path.join(PRIV, "art/critters/species-sheet.png"); sheet.save(p); print("sheet:", p)
