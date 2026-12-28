"""A line drawn by hand with chalk: steady, with a slight drift.

Role: present · Part of: worksheet_studio/theme · Pure

    drifted(points, pen, wide)     the same line, as one stroke

Only for a line that measures nothing, such as an arrow or a branch of a tree
(Canvas.loose). Both ends stay exactly where they were, so joins and arrowheads
still meet. The same line always drifts the same way. An axis, a circle, an
angle, a scale or a fraction's bar is drawn exactly, and never comes here.
"""
from math import dist, sin
from random import Random

STEP = 1.6                   # points between places along the line
SETTLE = 18                  # points for the drift to grow from nothing


def along(points, step):
    """(place, unit direction, distance from the start), evenly spaced."""
    lengths = [dist(a, b) for a, b in zip(points, points[1:])]
    total = sum(lengths)
    count = max(2, round(total / step))
    places, piece, before = [], 0, 0.0
    for i in range(count + 1):
        far = total * i / count
        while piece < len(lengths) - 1 and far > before + lengths[piece]:
            before += lengths[piece]
            piece += 1
        (a, b), (u, v) = points[piece], points[piece + 1]
        share = (far - before) / lengths[piece]
        way = (u - a) / lengths[piece], (v - b) / lengths[piece]
        places.append(((a + (u - a) * share, b + (v - b) * share), way, far))
    return places, total


def drifted(points, pen, wide):
    """pen is theme.Pen, and wide is the page's width."""
    points = [p for p, q in zip(points, [None] + list(points)) if p != q]
    scale = wide / pen.across
    total = sum(dist(a, b) for a, b in zip(points, points[1:]))
    if not pen.on or not pen.drift or total < pen.shortest * scale:
        return points
    places, total = along(points, STEP * scale)
    (x, y), (u, v) = points[0], points[-1]
    chance = Random(round(x * 11 + y * 37 + u * 5 + v * 3))
    slow, quick, fine = (chance.uniform(0, 6.283) for _ in range(3))
    out = []
    for (x, y), (dx, dy), far in places:
        s, left = far / scale, (total - far) / scale
        ease = min(1, s / SETTLE, left / SETTLE)
        # The four parts come to 1 at most, so drift is a true limit.
        off = pen.drift * scale * ease * (
            .52 * sin(s / 18 + slow) + .26 * sin(s / 7 + quick)
            + .10 * sin(s / 3 + fine) + chance.uniform(-.12, .12))
        out.append((x - dy * off, y + dx * off))
    out[0], out[-1] = points[0], points[-1]
    return out
