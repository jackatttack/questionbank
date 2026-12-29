"""Edges that can be taken off a shape and laid out in a straight line.

Role: present · Part of: worksheet_studio/motion · Pure

A perimeter is one length, so the edges are laid end to end. Nothing changes
length on the way: a straight edge only turns, and an arc only unbends.
"""
from math import atan2, cos, hypot, pi, sin

from studio.card_ink import FOREST
from .board import Dot, Path, Piece, Stroke, between

# ---- Settings (editable) ---------------------------------------------
THICK = 6               # Width of an edge that is being counted
BENDS = 24              # Straight parts in one arc


def edge(name, a, b, colour=FOREST, width=THICK):
    return {name: Stroke(*a, *b, colour, width)}


def lifted(name, a, b, x, y, t, colour=FOREST, width=THICK):
    """The edge from a to b, on its way to lie flat at y with its left end at x."""
    long, turn = hypot(b[0]-a[0], b[1]-a[1]), atan2(b[1]-a[1], b[0]-a[0])
    # Turn the short way, so that an edge never spins right round.
    if turn > pi/2 + 1e-9:
        turn -= pi
    elif turn < -pi/2 - 1e-9:
        turn += pi
    mx, my = between((a[0]+b[0])/2, x+long/2, t), between((a[1]+b[1])/2, y, t)
    u, v = cos(turn*(1-t))*long/2, sin(turn*(1-t))*long/2
    return {name: Stroke(mx-u, my-v, mx+u, my+v, colour, width)}


def unbent(name, centre, radius, x, y, t, colour=FOREST, width=THICK):
    """The top half of a circle, on its way to lie flat at y with its left end at x."""
    long, bend = pi*radius, pi*max(1-t, 1e-4)
    out = long/bend
    mx, top = between(centre[0], x+long/2, t), between(centre[1]-radius, y, t)
    points = []
    for i in range(BENDS+1):
        a = (i/BENDS-.5)*bend
        points.append((mx+out*sin(a), top+out*(1-cos(a))))
    return {name: Path(tuple(points), colour, width, "", False)}


def together(clip, makers, caption, steps=16, wait=1500):
    """Move several edges at once. Each maker is given t and returns its pieces."""
    def make(t):
        row = {}
        for maker in makers:
            row.update(maker(t))
        return row
    clip.drive(make, caption, steps, wait=wait)


def sized(row, k, home, spot):
    """The same drawing k times as large, with the place called home moved to spot."""
    def put(x, y):
        return spot[0]+(x-home[0])*k, spot[1]+(y-home[1])*k
    new = {}
    for name, p in row.items():
        if isinstance(p, Stroke):
            (a, b), (c, d) = put(p.x1, p.y1), put(p.x2, p.y2)
            new[name] = p._replace(x1=a, y1=b, x2=c, y2=d)
        elif isinstance(p, Path):
            new[name] = p._replace(points=tuple(put(*q) for q in p.points))
        else:
            x, y = put(p.x, p.y)
            new[name] = p._replace(x=x, y=y)
            if isinstance(p, Piece):
                new[name] = new[name]._replace(size=round(p.size*(1+(k-1)*.7)))
            elif isinstance(p, Dot):
                new[name] = new[name]._replace(wide=p.wide*k, high=p.high*k)
    return new


def smaller(clip, row, k, home, spot, caption, steps=9):
    """Draw it large to begin with, then make room for what comes next."""
    clip.drive(lambda t: sized(row, between(k, 1, t), home, (between(spot[0], home[0], t), between(
        spot[1], home[1], t))), caption, steps)
