"""Shared pieces for the Transformations ladders: points, maps and grids.

Role: contracts, generate · Part of: questionbank/transformations · Pure

Points and vectors are exact pairs of Fractions, and every map is worked out
with whole swaps and sums, never with rounded trigonometry.

    A mirror is ("x", h), ("y", k), "y = x" or "y = −x".

A grid is public drawing data with kind "transform":

    limit    the grid runs from −limit to limit both ways
    middle   where the grid is centred, if that is not (0, 0)
    box      left, right, low and top, in place of limit and middle
    shapes   {"points", "tone", "names", "title"}, tone "source" or "image".
             names label the corners in order and title is printed inside
    dots     {"at", "name", "tone"}
    arrows   {"from", "to", "tone"}, and a name printed beside one
    mirrors  {"line", "name"}
    segments {"from", "to", "tone"}
    pins     {"at", "name"}, the centre of a turn

For answer keys only, so never in a student's figure:

    links    pairs of points joined by a dashed line
    turns    {"centre", "from", "to", "quarters"}, a small arc with an arrow.
             quarters is positive for anticlockwise
    circles  {"centre", "through"}
    rules    {"through", "along"}, a line right across the grid

Numbers in a grid are whole, or text such as "5/2". "above" prints one grid
over the whole stage; every question of the stage still carries it.
"""

from fractions import Fraction as F
import math

from .expanding_questions import words
from .probability_work import need


LEAST = 6                    # a grid reaches at least this far each way
MOST = 7                     # further, and the squares are too small to draw on
TURNS = {1: "90° anticlockwise", 2: "180°", 3: "90° clockwise"}


# ---- Exact points ----------------------------------------------------

def point(x, y):
    return F(x), F(y)


def points(*pairs):
    return tuple(point(*p) for p in pairs)


def add(p, v):
    return p[0] + v[0], p[1] + v[1]


def take(p, q):
    """The vector from q to p."""
    return p[0] - q[0], p[1] - q[1]


def minus(v):
    return -v[0], -v[1]


def times(v, k):
    return v[0] * k, v[1] * k


def middle(p, q):
    return (p[0] + q[0]) / 2, (p[1] + q[1]) / 2


def reflect(p, line):
    x, y = p
    if line == "y = x":
        return y, x
    if line == "y = −x":
        return -y, -x
    axis, at = line
    return (2 * at - x, y) if axis == "x" else (x, 2 * at - y)


def on_line(p, line):
    return reflect(p, line) == p


def slide(shape, v):
    return tuple(add(p, v) for p in shape)


def flip(shape, line):
    return tuple(reflect(p, line) for p in shape)


def quarter(v, quarters):
    """A vector after some anticlockwise quarter turns."""
    for _ in range(quarters % 4):
        v = -v[1], v[0]
    return v


def turn(p, centre, quarters):
    return add(centre, quarter(take(p, centre), quarters))


def spin(shape, centre, quarters):
    return tuple(turn(p, centre, quarters) for p in shape)


def stretch(p, centre, k):
    """The image of p in an enlargement, by its vector from the centre."""
    return add(centre, times(take(p, centre), k))


def grow(shape, centre, k):
    return tuple(stretch(p, centre, k) for p in shape)


def crease(p, q):
    """The perpendicular bisector of PQ, as a point and a direction."""
    return middle(p, q), quarter(take(q, p), 1)


# ---- Numbers as text -------------------------------------------------

def num(value):
    """3, −2 or 2.5, with a real minus sign."""
    value = F(value)
    text = "%d" % value if value.denominator == 1 else (
        "%g" % float(value) if value.denominator in (2, 4, 5)
        else "%d/%d" % (value.numerator, value.denominator))
    return text.replace("-", "−")


def factor(k):
    """A scale factor: 2, 3/2 or −1/2."""
    return str(F(k)).replace("-", "−")


def at(p):
    """(−2, 1)"""
    return "(%s, %s)" % (num(p[0]), num(p[1]))


def col(v):
    """[3, −2], which the page prints as a column vector."""
    return "[%s, %s]" % (num(v[0]), num(v[1]))


def corners(shape):
    return ", ".join(at(p) for p in shape)


def walk(v):
    """3 right and 2 down"""
    parts = []
    if v[0]:
        parts.append("%s %s" % (num(abs(v[0])), "right" if v[0] > 0 else
                                "left"))
    if v[1]:
        parts.append("%s %s" % (num(abs(v[1])), "up" if v[1] > 0 else "down"))
    return " and ".join(parts) or "No movement"


def equation(line):
    return line if isinstance(line, str) else "%s = %s" % (line[0],
                                                           num(line[1]))


def crease_equation(p, q):
    """The bisector of a chord that is level, upright or along a diagonal."""
    (x, y), (u, v) = crease(p, q)
    if not u:
        return "x = " + num(x)
    if not v:
        return "y = " + num(y)
    if abs(u) != abs(v):
        raise ValueError("Only simple gradients are written out")
    up = u == v
    c = y - x if up else y + x
    return "y = " + ("x" if up else "−x") + (
        "" if not c else " %s %s" % ("+" if c > 0 else "−", num(abs(c))))


def length(p, q):
    """The distance between two grid points: 5 or √18."""
    u, v = take(q, p)
    return root(int(u * u + v * v))


def root(square):
    """A length from its square: 5 or √18."""
    whole = math.isqrt(square)
    return str(whole) if whole * whole == square else "√%d" % square


# ---- Shapes ----------------------------------------------------------

def right_triangle(rng, size=(2, 4), reach=5):
    """A scalene right-angled triangle on grid points, right angle at A."""
    u, v = rng.sample(range(size[0], size[1] + 1), 2)
    u, v = u * rng.choice((1, -1)), v * rng.choice((1, -1))
    a = point(rng.randint(-reach, reach), rng.randint(-reach, reach))
    shape = a, add(a, (u, 0)), add(a, (0, v))
    fits(shape, reach)
    return shape


def fits(shape, reach=6):
    need(all(abs(v) <= reach for p in shape for v in p))
    return shape


# ---- Grids -----------------------------------------------------------

def side(a, b, p):
    """Which side of the line AB a point is on: the sign is what matters."""
    return (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])


def apart(one, two):
    """Whether two triangles share no space. They may touch at an edge."""
    for first, second in ((one, two), (two, one)):
        for k in range(3):
            a, b, c = first[k], first[k - 2], first[k - 1]
            within = side(a, b, c)
            if all(side(a, b, p) * within <= 0 for p in second):
                return True
    return False


def plain(value):
    """A number for a figure: whole, or exact text."""
    value = F(value)
    return int(value) if value.denominator == 1 else str(value)


def spot(p):
    return [plain(p[0]), plain(p[1])]


def shape(corner_points, tone="source", names=None, title=""):
    found = {"points": [spot(p) for p in corner_points], "tone": tone}
    if names:
        found["names"] = list(names)
    if title:
        found["title"] = title
    return found


def dot(p, name="", tone="source"):
    return {"at": spot(p), "name": name, "tone": tone}


def arrow(p, q, tone="source", name=""):
    found = {"from": spot(p), "to": spot(q), "tone": tone}
    if name:
        found["name"] = name
    return found


def mirror(line, name=True):
    where = line if isinstance(line, str) else [line[0], plain(line[1])]
    return {"line": where, "name": equation(line) if name else ""}


def segment(p, q, tone="source"):
    return arrow(p, q, tone)


def pin(p, name="O"):
    return {"at": spot(p), "name": name}


def arc(centre, p, quarters):
    """A small arc that shows the shorter way round."""
    return {"centre": spot(centre), "from": spot(p),
            "to": spot(turn(p, centre, quarters)),
            "quarters": -1 if quarters == 3 else quarters}


def circle(centre, through):
    return {"centre": spot(centre), "through": spot(through)}


def rule(p, q):
    """The perpendicular bisector of PQ, drawn right across the grid."""
    through, along = crease(p, q)
    return {"through": spot(through), "along": spot(along)}


def through(p, q):
    """The line through two points, drawn right across the grid."""
    return {"through": spot(p), "along": spot(take(q, p))}


def link(p, q):
    return [spot(p), spot(q)]


def grid(limit, above=False, **parts):
    """Empty lists are left out, so the figure only holds what is drawn.

    limit is a number from room(), the pair that frame() returns, or the
    list that window() returns.
    """
    found = {"kind": "transform", "study": "grid"}
    if isinstance(limit, list):
        found["box"] = limit
    elif isinstance(limit, tuple):
        limit, found["middle"] = limit[0], list(limit[1])
        if not any(found["middle"]):
            del found["middle"]
    if "box" not in found:
        found["limit"] = int(limit)
    found.update({k: list(v) for k, v in parts.items() if v})
    if above:
        found["above"] = True
    return found


def room(*groups):
    """A limit with a spare square beyond every point of these shapes.

    One stage uses one limit, worked out from its answers and its givens
    together, so the size of a grid says nothing about one answer.
    """
    furthest = max(abs(v) for group in groups for p in group for v in p)
    return max(LEAST, math.ceil(furthest) + 1)


def frame(*groups):
    """A room() that moves off centre when the shapes would not fit in it."""
    limit = room(*groups)
    if limit <= MOST:
        return limit, (0, 0)
    shift = []
    for k in (0, 1):
        values = [p[k] for group in groups for p in group]
        low, high = min(values) - 1 + MOST, max(values) + 1 - MOST
        if high > low:
            raise ValueError("redraw")
        shift.append(int(min(max(0, high), low)))
    return MOST, tuple(shift)


def window(*groups, wide=14, tall=14, least=12):
    """A box round these points and the origin, with a spare square.

    It is never smaller than least, so a short answer is not given away.
    """
    box = []
    for k, most in ((0, wide), (1, tall)):
        values = [p[k] for group in groups for p in group] + [0]
        low, high = math.floor(min(values)) - 1, math.ceil(max(values)) + 1
        need(high - low <= most)
        while high - low < least:
            if high <= -low:
                high += 1
            else:
                low -= 1
        box += [low, high]
    return box


# ---- Questions -------------------------------------------------------

def asker(plan):
    """question() for one ladder of the family."""
    def question(code, prompt, result, steps=(), figure=None, worked=None):
        lines = [prompt] if isinstance(prompt, str) else list(prompt)
        item = {
            "form": plan.form_id(code),
            "version": plan.VERSION,
            "expression": lines[-1],
            "prompt": lines,
            "result": str(result),
            "teaching_steps": [words(step) for step in steps],
        }
        if figure is not None:
            item["figure"] = figure
        if worked is not None:
            item["explanation_figure"] = worked
        return item
    return question
