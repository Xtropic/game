"""Layout only, no painting: part1.py builds the story with nothing installed, so nothing here may import numpy or Pillow."""


def strung(m, pic, x, y, w, up):
    """A line hung over the way between two thin poles: people walk under it, and past the poles."""
    m.hang(pic, x, y, w, up)
    for px in (x - .15, x + w - .15): m.prop("made/pole", px, y, .33, solid=0)
