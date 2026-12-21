"""Fill see-through holes inside a cut-out critter painting (rembg sometimes takes pale fur or wing spots for the
background). A transparent patch that does not reach the picture's edge, and is small, is painted with the colour of
the nearest solid pixel. It cannot tell a hole from a real gap (a curled tail, the space under a crab): check each result by eye and keep only the ones that look right. Run with the private venv (needs scipy):
  ~/code/god-lee-private/.vo-venv/bin/python tools/godlee/fillholes.py public-godlee/battle/gl-loftbuck.webp ..."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

for path in sys.argv[1:]:
    im = np.asarray(Image.open(path).convert("RGBA")).copy()
    clear = im[..., 3] < 128
    lab, n = ndimage.label(clear)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    sizes = ndimage.sum(clear, lab, range(1, n + 1))
    holes = np.isin(lab, [i + 1 for i in range(n) if (i + 1) not in edge and sizes[i] < 0.04 * clear.size])
    if not holes.any(): print(path, "no holes"); continue
    _, (iy, ix) = ndimage.distance_transform_edt(clear, return_indices=True)
    im[holes, :3] = im[iy[holes], ix[holes], :3]; im[holes, 3] = 255
    Image.fromarray(im).save(path, "WEBP", quality=90)
    print(path, "filled", int(holes.sum()), "pixels")
