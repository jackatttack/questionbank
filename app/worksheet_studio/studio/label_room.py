"""Finds a clear place for a label on a finished drawing.

Role: present · Part of: worksheet_studio/geometry · Pure

    room = Room(scene.nodes)
    room.settle("name_B", places)     # places: positions, best first

A label that touches nothing is left alone. One that touches a line, an
arc, a dot or another label moves to the first clear place offered. If
none is clear it takes the place that touches least. Grid lines are
ignored, because a label on a grid is meant to sit over it.
"""

import math


# ---- Settings (editable) ---------------------------------------------

CLEAR = 2.5            # drawing units kept between a label and a line
LETTER_WIDTH = 0.70    # one capital, as a share of the type size
TEXT_WIDTH = 0.50      # each character of longer text
TEXT_HEIGHT = 0.70
STEP = 1.5             # how finely lines and arcs are walked


def box(label, position=None, pad=0.0):
    """Left, top, right and bottom of the printed text."""
    x, y = position or label["position"]
    size, text = label["size"], label["text"]
    wide = size * (LETTER_WIDTH if len(text) == 1 else TEXT_WIDTH * len(text))
    high = size * TEXT_HEIGHT
    return (x - wide / 2 - pad, y - high / 2 - pad,
            x + wide / 2 + pad, y + high / 2 + pad)


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def walk(node):
    """Points along a drawn line, arc or dot."""
    if node.get("role") == "grid":
        return []
    if node["kind"] == "line":
        (ax, ay), (bx, by) = node["a"], node["b"]
        count = max(1, math.ceil(math.hypot(bx - ax, by - ay) / STEP))
        return [(ax + (bx - ax) * i / count, ay + (by - ay) * i / count)
                for i in range(count + 1)]
    if node["kind"] in ("arc", "circle"):
        (cx, cy), radius = node["centre"], node["radius"]
        start, sweep = node.get("start", 0), node.get("sweep", 360)
        count = max(1, math.ceil(math.radians(abs(sweep)) * radius / STEP))
        turns = [math.radians(start + sweep * i / count)
                 for i in range(count + 1)]
        return [(cx + radius * math.cos(t), cy + radius * math.sin(t))
                for t in turns]
    return []


def crosses(a, b, c, d):
    """Whether the lines ab and cd cross between their ends."""
    def side(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (side(a, b, c) * side(a, b, d) < -1e-6
            and side(c, d, a) * side(c, d, b) < -1e-6)


class Room:
    def __init__(self, nodes):
        self.labels = {n["id"]: n for n in nodes if n["kind"] == "label"}
        self.edges = [(n["a"], n["b"]) for n in nodes if n["kind"] == "line"
                      and n["role"] in ("boundary", "guide")]
        self.ink = [point for node in nodes for point in walk(node)]

    def touching(self, name, position=None):
        """How much the label would touch from this position. 0 is clear."""
        label = self.labels[name]
        x0, y0, x1, y1 = mine = box(label, position, CLEAR)
        lines = sum(x0 < x < x1 and y0 < y < y1 for x, y in self.ink)
        words = sum(overlap(mine, box(other))
                    for key, other in self.labels.items() if key != name)
        return lines + 20 * words

    def settle(self, name, places, seen_from=None):
        """True when the label ends up clear.

        seen_from: the corner an angle's label belongs to. The label never
        moves to the far side of a line from its own corner.
        """
        if name not in self.labels or not self.touching(name):
            return True
        best = self.labels[name]["position"]
        least = self.touching(name)
        for place in places:
            if seen_from and any(crosses(seen_from, place, a, b)
                                 for a, b in self.edges
                                 if math.dist(seen_from, a) > .01
                                 and math.dist(seen_from, b) > .01):
                continue
            count = self.touching(name, place)
            if count < least:
                best, least = place, count
                if not count:
                    break
        self.labels[name]["position"] = [round(v, 3) for v in best]
        return not least
