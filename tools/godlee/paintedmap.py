"""Wire a painted ground from the painting thread into the God Lee build.

python3 tools/godlee/paintedmap.py <map id> [<map id> ...]

Reads /mnt/project-files/god-lee/painted-maps/<map>/ground.png (one painting covering the whole tile map),
scales it to PX pixels per tile into public-godlee/painted/<dir>/ground.webp, and cuts walk-behind fronts for
the buildings and tall props listed in BOXES (rough boxes in tiles: x0, x1, y0, y1). Each front is the
building's own silhouette (pixels unlike the ground round the box edge, holes filled, convex hull), so
people walking behind it are hidden. Then it adds or updates the map's entry in public-godlee/painted/index.json.
Needs numpy, scipy, scikit-image, Pillow.
"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.morphology import convex_hull_image
from PIL import ImageOps
from scipy.signal import fftconvolve

Image.MAX_IMAGE_PIXELS = None
SRC = "/mnt/project-files/god-lee/painted-maps"
OUT = "public-godlee/painted"
PX = 128  # painting pixels per tile in the build

# rough boxes in tiles around each building or tall prop (generous; the silhouette is found inside)
BOXES = {
    "gl-greyvillage": [(2.8, 8.0, 0.0, 5.3), (14.7, 20.0, 0.0, 5.3), (3.2, 7.8, 8.3, 13.3), (15.3, 19.7, 8.7, 13.3), (10.6, 12.4, 6.4, 8.1)],
    "gl-clanghammer": [(9.9, 22.4, 0.8, 8.1), (3.0, 7.9, 3.4, 11.2), (23.6, 29.4, 4.7, 11.2), (3.2, 8.4, 12.3, 18.2), (22.8, 27.6, 10.5, 18.2),
                       (11.2, 13.9, 10.4, 13.2), (18.2, 20.8, 10.5, 13.2), (12.8, 14.3, 12.3, 15.1), (17.7, 19.1, 12.3, 15.1)],
    "gl-lighthouse": [(5.3, 7.7, 0.2, 7.3), (10.4, 14.9, 1.6, 6.2)],
    "gl-harbour": [(1.4, 7.6, 0.8, 5.4), (8.4, 13.6, 0.8, 5.4), (20.4, 26.6, 0.8, 5.4)],
}


# the painting thread's cut-out sheets for each map: a front takes the best-matching cut-out's outline
PROPDIR = '/mnt/project-files/god-lee/props/'
PROPS={'gl-greyvillage':['greyford/barn','greyford/farmhouse'],
 'gl-clanghammer':['clanghammer/enginehall','clanghammer/brickhouse','clanghammer/millhouse','clanghammer/stall_coal','clanghammer/stall_pots','clanghammer/boiler'],
 'gl-lighthouse':['lighthouse/lighthouse_v3','lighthouse/keeper_cottage']}
D=8
def match(G, box, prop, sx, sy):
    x0,x1,y0,y1=box; pad=1.0
    X0,X1=int(max(0,x0-pad)*sx/D),int((x1+pad)*sx/D); Y0,Y1=int(max(0,y0-pad)*sy/D),int((y1+pad)*sy/D)
    P2=int(2*sy/D)
    Gp=np.pad(G,((P2,P2),(P2,P2),(0,0))); Vp=np.pad(np.ones(G.shape[:2]),P2)
    I=Gp[Y0:Y1+2*P2,X0:X1+2*P2]; V=Vp[Y0:Y1+2*P2,X0:X1+2*P2]
    best=None
    pim=Image.open(PROPDIR+prop+'.png').convert('RGBA'); bb=pim.getchannel('A').point(lambda a:255 if a>128 else 0).getbbox(); pim=pim.crop(bb)
    boxw=(x1-x0)*sx/D
    for flip in (0,1):
      q=ImageOps.mirror(pim) if flip else pim
      for f in np.linspace(0.6,1.15,23):
        w=int(boxw*f); h=int(q.height*w/q.width)
        if w<8 or h<8 or h>I.shape[0] or w>I.shape[1]: continue
        t=np.asarray(q.resize((w,h),Image.BILINEAR)).astype(float)
        m=(t[...,3]>128).astype(float); T=t[...,:3]
        ssd=0
        n=fftconvolve(V,m[::-1,::-1],'valid')
        for c in range(3):
            Ic=I[...,c]
            a=fftconvolve(Ic*Ic,m[::-1,::-1],'valid'); b=fftconvolve(Ic,(m*T[...,c])[::-1,::-1],'valid'); cc=fftconvolve(V,(m*T[...,c]**2)[::-1,::-1],'valid')
            ssd=ssd+a-2*b+cc
        ssd=np.where(n>0.6*m.sum(),ssd/np.maximum(n,1),1e9)
        j=np.unravel_index(ssd.argmin(),ssd.shape); v=ssd[j]
        if best is None or v<best[0]: best=(v,flip,f,(X0+j[1]-P2)*D,(Y0+j[0]-P2)*D,w*D,h*D,bb)
    return best or (1e18,0,0,0,0,0,0,None)


def palette(px, k=10, iters=8):
    """A small k-means palette of the ground colours round a box edge."""
    rng = np.random.default_rng(1)
    c = px[rng.choice(len(px), k, replace=False)].astype(float)
    for _ in range(iters):
        d = ((px[:, None, :] - c[None]) ** 2).sum(-1)
        lab = d.argmin(1)
        for i in range(k):
            m = lab == i
            if m.any():
                c[i] = px[m].mean(0)
    return c


def silhouette(crop):
    rgb = crop[..., :3].astype(float)
    h, w = rgb.shape[:2]
    b = max(3, int(min(h, w) * 0.03))
    edge = np.concatenate([rgb[:b].reshape(-1, 3), rgb[-b:].reshape(-1, 3), rgb[:, :b].reshape(-1, 3), rgb[:, -b:].reshape(-1, 3)])
    edge = edge[:: max(1, len(edge) // 4000)]
    pal = palette(edge)
    small = rgb[::4, ::4]
    d = np.sqrt(((small[..., None, :] - pal[None, None]) ** 2).sum(-1)).min(-1)
    fg = d > 38
    fg = ndimage.binary_opening(fg, iterations=2)
    lab, n = ndimage.label(fg)
    if n == 0:
        return None
    sizes = ndimage.sum(fg, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= sizes.max() * 0.08])
    keep = ndimage.binary_fill_holes(ndimage.binary_closing(keep, iterations=3))
    hull = convex_hull_image(keep)
    m = Image.fromarray((hull * 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)
    return np.array(m)


def wire(mid, apron=None):
    m = json.load(open(f"data/maps/{mid}.json"))
    tw, th = len(m["rows"][0]), len(m["rows"])
    src = Image.open(f"{SRC}/{mid}/ground.png").convert("RGBA")
    # apron: the painting may show N tiles of surrounding land past the map on every side (meta.json {"apron": N}
    # beside ground.png, or --apron N); boxes stay in map tiles and are shifted onto the painting
    if apron is None:
        meta = f"{SRC}/{mid}/meta.json"; apron = json.load(open(meta)).get("apron", 0) if os.path.exists(meta) else 0
    A = apron
    sx, sy = src.width / (tw + 2 * A), src.height / (th + 2 * A)  # painting px per tile
    d = mid.replace("gl-", "")
    os.makedirs(f"{OUT}/{d}", exist_ok=True)
    src.convert("RGB").resize(((tw + 2 * A) * PX, (th + 2 * A) * PX), Image.LANCZOS).save(f"{OUT}/{d}/ground.webp", quality=88, method=6)
    arr = np.array(src)
    G = np.asarray(src.convert("RGB").resize((src.width // D, src.height // D), Image.BILINEAR)).astype(float)
    fronts = []
    for i, (x0, x1, y0, y1) in enumerate(BOXES.get(mid, [])):
        x0, x1, y0, y1 = x0 + A, x1 + A, y0 + A, y1 + A  # onto the painting
        best = min(((match(G, (x0, x1, y0, y1), p, sx, sy), p) for p in PROPS.get(mid, [])), key=lambda c: c[0][0], default=None)
        if best and best[0][0] ** 0.5 < 60:
            (v, flip, f, X, Y, W, H, bb), p = best
            q = Image.open(PROPDIR + p + ".png").convert("RGBA").crop(bb)
            q = ImageOps.mirror(q) if flip else q
            al = np.array(q.getchannel("A").resize((W, H), Image.BILINEAR))
            al = ndimage.grey_erosion(al, size=5)  # keep the ground fringe out
            X0, Y0, X1, Y1 = X, Y, X + W, Y + H
            canvas = np.zeros((H, W, 4), np.uint8)
            cx0, cy0, cx1, cy1 = max(0, X0), max(0, Y0), min(arr.shape[1], X1), min(arr.shape[0], Y1)
            canvas[cy0 - Y0:cy1 - Y0, cx0 - X0:cx1 - X0] = arr[cy0:cy1, cx0:cx1]
            out_al = np.zeros((H, W), np.uint8); out_al[cy0 - Y0:cy1 - Y0, cx0 - X0:cx1 - X0] = al[cy0 - Y0:cy1 - Y0, cx0 - X0:cx1 - X0]
            crop, a = canvas, out_al
            print(mid, "box", i, p, "rmse", round(float(v) ** 0.5, 1))
        else:
            X0, X1, Y0, Y1 = int(x0 * sx), int(x1 * sx), int(y0 * sy), int(y1 * sy)
            crop = arr[Y0:Y1, X0:X1].copy()
            a = silhouette(crop)
            if a is None:
                print(mid, "box", i, "found nothing"); continue
            print(mid, "box", i, "silhouette")
        ys, xs = np.nonzero(a > 128)
        bx0, bx1, by0, by1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        crop[..., 3] = a
        cut = Image.fromarray(crop[by0:by1, bx0:bx1])
        k = PX / sx  # scale to build px
        cut = cut.resize((max(1, round(cut.width * k)), max(1, round(cut.height * PX / sy))), Image.LANCZOS)
        name = f"front{len(fronts)}.webp"
        cut.save(f"{OUT}/{d}/{name}", quality=88, method=6)
        fx, fy = (X0 + bx0) / sx - A, (Y0 + by0) / sy - A  # back to map tiles
        base = (Y0 + by1) / sy - A - 0.25  # feet just above the building's bottom edge count as behind it
        fronts.append({"f": name, "x": round(fx, 3), "y": round(fy, 3), "base": round(base, 3), "k": round(1 / PX, 6)})
        cut.save(f"/tmp/{mid}-{name}.png")
    json.dump(fronts, open(f"{OUT}/{d}/fronts.json", "w"))
    idx = json.load(open(f"{OUT}/index.json"))
    idx[mid] = {"dir": d + "/", "space": [tw, th], "S": 1, "ground": "ground.webp", "fronts": "fronts.json", **({"apron": A} if A else {})}
    json.dump(idx, open(f"{OUT}/index.json", "w"), indent=1)
    print(mid, tw, th, "fronts", len(fronts))


if __name__ == "__main__":
    args = sys.argv[1:]; ap = None
    if "--apron" in args:
        i = args.index("--apron"); ap = int(args[i + 1]); del args[i:i + 2]
    for mid in args:
        wire(mid, ap)
