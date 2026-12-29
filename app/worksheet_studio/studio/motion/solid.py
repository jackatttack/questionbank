"""Blocks made of unit cubes, drawn so that every cube can be counted.

Role: present · Part of: worksheet_studio/motion · Pure

A block is given by how many cubes it is across, up and back. Its front faces
the pupil, so squares there are true squares. Faces that go back are slanted.
"""
from studio.card_ink import FOREST
from studio.card_kit import MINT, PEACH
from .board import Path, Stroke

# ---- Settings (editable) ---------------------------------------------
SLANT = .46, -.34       # Where one step back goes, for a cube one point wide


def corner(at, unit, x, y, z):
    """The place of a corner. at is the front bottom left of the block."""
    return at[0] + unit*(x + SLANT[0]*z), at[1] + unit*(-y + SLANT[1]*z)


def reach(across, up, back, unit):
    """How wide and how high a block is on the board."""
    return unit*(across + SLANT[0]*back), unit*(up - SLANT[1]*back)


def block(name, at, across, up, back, unit, front=MINT, top=MINT, side=MINT, ink=FOREST,
          lines=True):
    """Three faces, and the lines between the cubes. up may be part of a cube."""
    def p(x, y, z):
        return corner(at, unit, x, y, z)

    def face(corners, tint):
        return Path(tuple(p(*c) for c in corners), ink, 2, tint)
    row = {name+"top": face(((0, up, 0), (across, up, 0), (across, up, back), (0, up, back)), top),
           name+"side": face(((across, 0, 0), (across, 0, back), (across, up, back),
                              (across, up, 0)), side),
           name+"front": face(((0, 0, 0), (across, 0, 0), (across, up, 0), (0, up, 0)), front)}
    if not lines:
        return row

    def rule(key, a, b):
        row[name+key] = Stroke(*p(*a), *p(*b), ink, 1)
    for i in range(1, round(across)):
        rule("fx%d" % i, (i, 0, 0), (i, up, 0))
        rule("tx%d" % i, (i, up, 0), (i, up, back))
    for j in range(1, int(up+.999)):
        rule("fy%d" % j, (0, j, 0), (across, j, 0))
        rule("sy%d" % j, (across, j, 0), (across, j, back))
    for k in range(1, round(back)):
        rule("tz%d" % k, (0, up, k), (across, up, k))
        rule("sz%d" % k, (across, 0, k), (across, up, k))
    return row


def face(name, at, across, up, unit, tint=PEACH, ink=FOREST):
    """One flat face of squares, once it has been taken off its block."""
    x, y = at
    row = {name: Path(((x, y), (x+unit*across, y), (x+unit*across, y-unit*up), (x, y-unit*up)),
                      ink, 2, tint)}
    for i in range(1, across):
        row["%sx%d" % (name, i)] = Stroke(x+unit*i, y, x+unit*i, y-unit*up, ink, 1)
    for j in range(1, up):
        row["%sy%d" % (name, j)] = Stroke(x, y-unit*j, x+unit*across, y-unit*j, ink, 1)
    return row
