"""Shared coordinate projection and cropping for mathematical scenes.

Role: present · Part of: worksheet_studio/geometry · Pure

Mathematical points have positive y upwards.
Drawing points have positive y downwards.

Frame performs the conversion exactly once, preserving angles,
relative lengths and shared scales across linked illustrations.

Cropping operates on completed drawing coordinates.
"""

import math

from .geometry_scene import WIDTH, HEIGHT


# ---- Settings (editable) ---------------------------------------------

TRIM_PAD = 6
DEFAULT_MARGIN_X = 43
DEFAULT_MARGIN_Y = 37


# ---- Drawing-space operations ----------------------------------------

def distance(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])


def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    size = math.hypot(dx, dy)
    if not math.isfinite(size) or size <= 0:
        raise ValueError("Expected distinct finite drawing points")
    return dx / size, dy / size


def along(p, direction, distance):
    return (p[0] + direction[0] * distance,
            p[1] + direction[1] * distance)


def middle(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def centre_of(points):
    points = list(points)
    if not points:
        raise ValueError("Cannot find the centre of no points")
    return (sum(p[0] for p in points) / len(points),
            sum(p[1] for p in points) / len(points))


def outside(a, b, opposite, distance):
    """Move away from a supplied interior point along the edge normal."""
    midpoint = middle(a, b)
    dx, dy = unit(a, b)
    normal = (-dy, dx)
    ox, oy = opposite[0] - midpoint[0], opposite[1] - midpoint[1]
    if ox * normal[0] + oy * normal[1] > 0:
        normal = (-normal[0], -normal[1])
    return along(midpoint, normal, distance)


# ---- Mathematical coordinate projection ------------------------------

class Frame:
    """Uniform Cartesian projection shared by one or more drawings."""

    def __init__(self, points, mx=DEFAULT_MARGIN_X,
                 my=DEFAULT_MARGIN_Y):
        points = list(points)
        if not points:
            raise ValueError("Expected frame points")
        if not all(len(p) == 2 and all(math.isfinite(v) for v in p)
                   for p in points):
            raise ValueError("Expected finite two-dimensional points")
        if not all(math.isfinite(v) and v >= 0 for v in (mx, my)):
            raise ValueError("Expected non-negative finite margins")

        xs, ys = zip(*points)
        w, h = max(xs) - min(xs), max(ys) - min(ys)
        if min(w, h) <= 0:
            raise ValueError("Frame needs positive width and height")

        self.scale = min((WIDTH - 2 * mx) / w,
                         (HEIGHT - 2 * my) / h)
        if not math.isfinite(self.scale) or self.scale <= 0:
            raise ValueError("Frame margins leave no drawing space")

        self.x = (max(xs) + min(xs)) / 2
        self.y = (max(ys) + min(ys)) / 2
        if not all(math.isfinite(v) for v in (self.x, self.y)):
            raise ValueError("Non-finite frame centre")

    def project(self, p):
        return (WIDTH / 2 + (p[0] - self.x) * self.scale,
                HEIGHT / 2 - (p[1] - self.y) * self.scale)

    def named(self, points):
        """Preserve mathematical vertex identities through projection."""
        return {name: self.project(p) for name, p in points.items()}

    def inverse(self, p):
        """Recover a mathematical point from an untrimmed drawing."""
        return (self.x + (p[0] - WIDTH / 2) / self.scale,
                self.y - (p[1] - HEIGHT / 2) / self.scale)


def shared_frame(figures, **settings):
    """Apply one scale and origin to multiple named point mappings."""
    return Frame((p for f in figures for p in f.values()), **settings)


def fit(points, margin):
    """Project a mapping of named mathematical points."""
    return Frame(points.values(), margin, margin).named(points)


def fit_vertices(vertices, mx, my):
    """Project an ordered sequence while preserving its order."""
    vertices = tuple(vertices)
    frame = Frame(vertices, mx, my)
    return tuple(frame.project(p) for p in vertices)


# ---- Established scene cropping --------------------------------------

def bounds(nodes):
    """Estimated content bounds using established Studio conventions.

    Arc bounds include the enclosing circle.
    Labels use estimated text widths.
    Filled polygons are expected to have visible boundary geometry.
    """
    xs, ys = [], []
    for node in nodes:
        kind = node["kind"]
        if kind == "line":
            for x, y in (node["a"], node["b"]):
                xs.append(x)
                ys.append(y)
        elif kind in ("circle", "arc"):
            (cx, cy), r = node["centre"], node["radius"]
            xs.extend((cx - r, cx + r))
            ys.extend((cy - r, cy + r))
        elif kind == "label":
            x, y = node["position"]
            half_w = 0.32 * node["size"] * max(1, len(node["text"]))
            half_h = 0.6 * node["size"]
            xs.extend((x - half_w, x + half_w))
            ys.extend((y - half_h, y + half_h))

    if not xs:
        raise ValueError("Scene has no measurable drawing components")
    return min(xs), min(ys), max(xs), max(ys)


def trim(result, pad=TRIM_PAD):
    """Crop a completed scene in place using established Studio rounding.

    Intended for line, circle, arc, label and polygon-fill scenes.
    Scenes with active placement metadata must finish layout first.
    """
    if not math.isfinite(pad) or pad < 0:
        raise ValueError("Invalid cropping margin")

    nodes = result["nodes"]
    x0, y0, x1, y1 = bounds(nodes)
    x0, y0 = x0 - pad, y0 - pad

    def moved(point):
        return [round(point[0] - x0, 3),
                round(point[1] - y0, 3)]

    for node in nodes:
        for field in ("a", "b", "centre", "position"):
            if field in node:
                node[field] = moved(node[field])

        if node["kind"] == "area":
            node["commands"] = [
                [c[0]] + moved(c[1:3]) if len(c) == 3 else c
                for c in node["commands"]
            ]

        placement = node.get("placement")
        if placement:
            if "origin" in placement:
                placement["origin"] = moved(placement["origin"])
            if "arms" in placement:
                placement["arms"] = [
                    moved(p) for p in placement["arms"]
                ]

    result["width"] = round(x1 + pad - x0, 3)
    result["height"] = round(y1 + pad - y0, 3)
    return result