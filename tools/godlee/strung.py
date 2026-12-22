"""Layout only, no painting: part1.py builds the story with nothing installed, so nothing here may import numpy or Pillow."""


def strung(m, pic, x, y, w, up):
    """A line hung over the way between two thin poles: people walk under it, and past the poles."""
    m.hang(pic, x, y, w, up); pole = polewide(pic, w, up)
    for px in (x - pole / 2, x + w - pole / 2): m.prop("made/pole", px, y, pole, solid=0)


def polewide(pic, w, up):
    """How big to draw a pole, so its top is just where the rope is tied (a pole is 9 times as tall as it's wide)."""
    return (up + w * (.2 if "bunting" in pic else .36) + .14) / 9.08
