import sys, glob, numpy as np
from PIL import Image
from scipy import ndimage
files = glob.glob('public-godlee/battle/*.webp') + glob.glob('public-godlee/painted/people/*.webp') + glob.glob('public-godlee/critters/*.webp') + glob.glob('public-godlee/painted/*/*.webp')
res = []
for f in sorted(set(files)):
    if f.endswith('ground.webp') or '/ground' in f: continue
    im = Image.open(f)
    if im.mode != 'RGBA': continue
    a = np.asarray(im).astype(int); al = a[..., 3]
    if (al < 10).mean() < 0.05: continue  # not a cut-out
    rgb = a[..., :3]; mx = rgb.max(2); mn = rgb.min(2)
    white = (al > 200) & (mn > 228) & (mx - mn < 22)
    lab, n = ndimage.label(white)
    if not n: continue
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    trans = ndimage.binary_dilation(al < 10, iterations=2)
    bad = []
    for i, sz in enumerate(sizes, 1):
        if sz < 0.0015 * al.size or sz < 150: continue
        comp = lab == i
        edge = (comp & trans).any()
        # fringe/patch touching transparency, or an enclosed blob: count both, report
        ys, xs = np.where(comp)
        bad.append((int(sz), bool(edge), int(xs.mean()), int(ys.mean())))
    if bad: res.append((f, im.size, sorted(bad, reverse=True)[:4]))
for r in res: print(r)
print(len(res), 'files flagged')
