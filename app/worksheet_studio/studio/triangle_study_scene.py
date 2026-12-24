"""General triangle visual studies and connected geometric constructions.

Role: present · Part of: worksheet_studio/triangles · Pure

Experimental presentation component. Mathematical points arrive in
Cartesian coordinates, with y increasing upwards. Frame performs the
only inversion. Multiple drawings may share a Frame.

Uses the existing Studio scene contract and SVG/Typst drawing roles.
No production figure dispatch is changed.
"""

import math

from .geometry_scene import Scene, point, WIDTH, HEIGHT
from .trig_scene import unit, move, outside
from .geometry_svg import FILL
from . import geometry_layout as layout
from . import geometry_marks as marks


# ---- Settings (editable) ---------------------------------------------

GREEN = "#d7eade"
PEACH = "#f7dfcf"
FAINT = "#f0f4ed"

MARGIN_X = 43
MARGIN_Y = 37
NAME_SIZE = 18
SIDE_SIZE = 20
ANGLE_SIZE = 17
NAME_GAP = 20
SIDE_GAP = 20
ARC_RADIUS = 28
RIGHT_SIZE = 12


# ---- Geometry ---------------------------------------------------------

distance = layout.distance
direction = marks.direction
middle = layout.middle
centre = layout.centre_of


class Frame(layout.Frame):
    """Shared projection with the approved triangle study margins."""

    def __init__(self, points, mx=MARGIN_X, my=MARGIN_Y):
        super().__init__(points, mx, my)


def shared_frame(figures, **settings):
    return Frame((p for f in figures for p in f.values()), **settings)


def opposite(vertices, at):
    """Recover the edge opposite a named vertex."""
    if len(vertices) != 3 or len(set(vertices)) != 3 or at not in vertices:
        raise ValueError("Expected three unique triangle vertices")
    return tuple(n for n in vertices if n != at)


# ---- Drawing ----------------------------------------------------------

class Drawing:
    """Named points, optional construction marks and selective emphasis."""

    def __init__(self, points, frame=None):
        self.frame = frame or Frame(points.values())
        self.p = {n: self.frame.project(p) for n, p in points.items()}
        self.scene = Scene("triangle_study")
        self.edges = set()

    def shade(self, names, colour=FILL, key=None):
        pts = [self.p[n] for n in names]
        marks.shade(self.scene, key or "fill_"+"".join(names),
                    pts, colour)

    def edge(self, a, b, role="boundary", key=None):
        pair = tuple(sorted((a, b)))
        if pair in self.edges:
            raise ValueError("Repeated edge " + str(pair))
        self.edges.add(pair)
        self.scene.line(key or "edge_"+a+"_"+b,
                        self.p[a], self.p[b], role)

    def outline(self, names, emphasis=(), quiet=()):
        hot = {frozenset(e) for e in emphasis}
        pale = {frozenset(e) for e in quiet}
        for a, b in zip(names, names[1:]+names[:1]):
            pair = frozenset((a, b))
            role = ("highlight" if pair in hot else
                    "construction" if pair in pale else "boundary")
            self.edge(a, b, role)

    def text(self, key, pos, value, size=SIDE_SIZE, accent=False):
        if value is not None:
            self.scene.label(key, pos, value,
                             role="angle_label" if accent else "label",
                             size=size)

    def names(self, names, offsets=None, display=None):
        offsets = offsets or {}
        display = display or {}
        mid = centre(self.p[n] for n in names)
        for n in names:
            p = self.p[n]
            if n in offsets:
                dx, dy = offsets[n]
                pos = (p[0]+dx, p[1]+dy)
            else:
                pos = move(p, unit(mid, p), NAME_GAP)
            self.text("name_"+n, pos, display.get(n, n), NAME_SIZE)
            if display.get(n, n) is not None:
                self.scene.nodes[-1]["placement"] = {
                    "kind": "vertex",
                    "origin": list(p),
                    "direction": list(unit(p, pos)),
                    "vertex": n,
                }

    def side(self, a, b, away, value, accent=False, gap=SIDE_GAP):
        if value is None:
            return
        pos = outside(self.p[a], self.p[b], self.p[away], gap)
        self.text("length_"+a+"_"+b, pos, value, SIDE_SIZE, accent)
        midpoint = middle(self.p[a], self.p[b])
        self.scene.nodes[-1]["placement"] = {
            "kind": "side",
            "origin": list(midpoint),
            "direction": list(unit(midpoint, pos)),
            "tangent": list(unit(self.p[a], self.p[b])),
            "length": distance(self.p[a], self.p[b]),
            "ends": [a, b],
        }

    def dot(self, n):
        self.scene.dot("dot_"+n, self.p[n])

    def angle(self, a, v, b, label=None, strong=False,
              wash=None, radius=ARC_RADIUS, gap=20, key=None):
        origin = self.p[v]
        start = direction(origin, self.p[a])
        end = direction(origin, self.p[b])
        sweep = (end-start+180) % 360-180
        if not 0 < abs(sweep) < 180:
            raise ValueError("Expected a non-degenerate interior angle")
        radius = min(radius, .33*min(distance(origin, self.p[n])
                                     for n in (a, b)))
        # The vertex alone cannot identify an angle in connected
        # geometry. Reversing its arms describes the same sector.
        first, last = sorted((a, b))
        key = key or "angle_%s_%s_%s" % (first, v, last)
        if wash:
            steps = max(16, int(abs(sweep)/4))
            arc = [point(origin, radius, start+sweep*i/steps)
                   for i in range(steps+1)]
            commands = ([["M", *origin]] +
                        [["L", *p] for p in arc] + [["Z"]])
            self.scene.add(key+"_wash", "area", "fill",
                           commands=commands, colour=wash)
        self.scene.arc(key, origin, radius, start, sweep,
                       "highlight" if strong else "angle")
        label_pos = point(origin, radius+gap, start+sweep/2)
        self.text(key+"_label", label_pos, label, ANGLE_SIZE, True)
        if label is not None:
            self.scene.nodes[-1]["placement"] = {
                "kind": "angle",
                "origin": list(origin),
                "direction": list(unit(origin, label_pos)),
                "arms": [list(self.p[a]), list(self.p[b])],
                "sector": [a, v, b],
                "radius": radius,
            }

    def right(self, a, v, b, size=RIGHT_SIZE):
        origin = self.p[v]
        u, w = unit(origin, self.p[a]), unit(origin, self.p[b])
        if abs(u[0]*w[0]+u[1]*w[1]) > 1e-6:
            raise ValueError("Cannot mark a non-right angle")
        size = min(size, .24*min(distance(origin, self.p[n])
                                 for n in (a, b)))
        first = move(origin, u, size)
        last = move(origin, w, size)
        bend = move(first, w, size)
        self.scene.line("right_"+v+"_1", first, bend, "construction")
        self.scene.line("right_"+v+"_2", bend, last, "construction")

    def compass(self, centre_name, through, start, sweep):
        c = self.p[centre_name]
        radius = distance(c, self.p[through])
        self.scene.arc("compass_"+centre_name, c, radius,
                       start, sweep, "guide")

    def result(self):
        result = self.scene.result()
        result["schematic"] = False
        return result


def triangle(points, vertices="ABC", frame=None, labels=None,
             angles=None, emphasis=(), quiet=(), names=True,
             fill=FILL, offsets=None, rights=()):
    """Build a triangle using opposite-vertex keys for lengths.

    points      named Cartesian mathematical points
    vertices    ordered vertex identities
    labels      opposite vertex -> visible side label
    angles      vertex -> keyword arguments for Drawing.angle
    emphasis    edges receiving deliberate teaching emphasis
    quiet       edges shown with a lighter construction stroke
    rights      vertices with mathematically verified square markers
    """
    vertices = tuple(vertices)
    if len(vertices) != 3 or len(set(vertices)) != 3:
        raise ValueError("Expected three distinct vertices")
    d = Drawing(points, frame)
    a, b, c = [d.p[n] for n in vertices]
    cross = ((b[0]-a[0])*(c[1]-a[1]) -
             (b[1]-a[1])*(c[0]-a[0]))
    if abs(cross) < 1e-8:
        raise ValueError("Degenerate triangle")
    if fill:
        d.shade(vertices, fill)
    angles = angles or {}
    if set(angles).intersection(rights):
        raise ValueError("Use either an arc or a right marker")
    for v, settings in angles.items():
        i, j = opposite(vertices, v)
        d.angle(i, v, j, **settings)
    d.outline(vertices, emphasis, quiet)
    for v in rights:
        i, j = opposite(vertices, v)
        d.right(i, v, j)
    hot = {frozenset(e) for e in emphasis}
    for v, label in (labels or {}).items():
        i, j = opposite(vertices, v)
        d.side(i, j, v, label, frozenset((i, j)) in hot)
    if names:
        d.names(vertices, offsets)
    return d