"""Shared pieces for the Exact trigonometric values ladder: values and pictures.

Role: model, contracts · Part of: questionbank/trigonometry · Pure

An exact value is a pair (k, n) that means k√n, with k a Fraction and n equal
to 1, 2 or 3. SIN, COS and TAN hold every value from 0° to 90° that way, and no
rounded number is ever used for an answer.

Figures are public drawing data with kind "exact_trig" and a study name:

    plane    named points, from geometry_figure
    radius   axes, a quarter circle and a line OP of length 1. It can hold
             angle, drop (the vertical PD), across and up (parts to colour),
             and long (whether OP is labelled 1)
    table    rows of text; the first row is headings, "" is an empty box

A figure with "above" is printed once over its stage.
"""

from fractions import Fraction as F
import math

from .geometry_figure import figure, group, segment


ANGLES = (0, 30, 45, 60, 90)
HALF = F(1, 2)
SIN = {0: (F(0), 1), 30: (HALF, 1), 45: (HALF, 2), 60: (HALF, 3),
       90: (F(1), 1)}
COS = {a: SIN[90 - a] for a in ANGLES}
TAN = {0: (F(0), 1), 30: (F(1, 3), 3), 45: (F(1), 1), 60: (F(1), 3)}
VALUES = {"sin": SIN, "cos": COS, "tan": TAN}
UNDEFINED = "undefined"


# ---- Exact numbers ---------------------------------------------------

def exact(value):
    """3/2√3 written as 3√3/2, and 4 as 4."""
    k, n = value
    top, low = abs(k.numerator), k.denominator
    if n == 1:
        text = str(top)
    else:
        text = ("" if top == 1 else str(top)) + "√%d" % n
    text += "/%d" % low if low > 1 else ""
    return ("−" if k < 0 else "") + text


def from_triangle(name, angle):
    """The value as it is read from the triangle, such as 1/√2."""
    return {("sin", 45): "1/√2", ("cos", 45): "1/√2",
            ("tan", 30): "1/√3", ("tan", 90): UNDEFINED}.get(
                (name, angle)) or exact(VALUES[name][angle])


def scale(value, k):
    return value[0] * F(k), value[1]


def multiply(p, q):
    """Two exact values, when the answer has no √6."""
    if p[1] == q[1]:
        return p[0] * q[0] * p[1], 1
    if 1 in (p[1], q[1]):
        return p[0] * q[0], p[1] * q[1]
    raise ValueError("redraw")


def add(p, q):
    if p[1] != q[1]:
        raise ValueError("redraw")
    return p[0] + q[0], p[1] if p[0] + q[0] else 1


def func(name, angle, times=1):
    """2sin(60°)"""
    angle = "%s°" % angle if isinstance(angle, int) else angle
    return "%s%s(%s)" % ("" if times == 1 else times, name, angle)


def listed(items):
    items = list(items)
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


# ---- Pictures --------------------------------------------------------

def picture(study, above=False, **data):
    found = {"kind": "exact_trig", "study": study}
    found.update({k: v for k, v in data.items()
                  if v is not None and v is not False})
    if above:
        found["above"] = True
    return found


def turned(points, turn=0, flip=False):
    """Rotate by quarter turns and reflect, so a shape is not always upright."""
    found = {}
    for name, (x, y) in points.items():
        if flip:
            x = -x
        for _ in range(turn):
            x, y = -y, x
        found[name] = (x + 0.0, y + 0.0)
    return found


def equilateral(names, cut=False, right=False, sides=(), dot=False,
                angles=(), base_marks=False, dashed=False, turn=0, flip=False,
                above=False):
    """Triangle ABC with A at the top, and D the midpoint of BC.

    sides gives edges their labels, such as {"AB": "2"}.
    """
    a, b, c, d = names
    sides = dict(sides)
    points = turned({a: (0, math.sqrt(3)), b: (-1, 0), c: (1, 0), d: (0, 0)},
                    turn, flip)
    whole = b + c
    edges = [a + b, a + c]
    halved = cut or any(e in sides for e in (b + d, d + c))
    edges += [b + d, d + c] if halved else [whole]
    away = {a + b: c, a + c: b, b + d: a, d + c: a, whole: a, a + d: c}
    lines = [segment(e, label=sides.get(e),
                     away=away[e] if e in sides else None) for e in edges]
    if cut:
        lines.append(segment(a + d, role="construction" if dashed
                             else "boundary", label=sides.get(a + d),
                             away=c if a + d in sides else None))
    marks = [group([a + b, a + c] if halved or dot else [a + b, a + c, whole])]
    if base_marks:
        marks.append(group([b + d, d + c], 2))
    return picture("plane", above, shape=figure(
        points, lines, names_visible=[a, b, c] + [d] * (cut or dot),
        angles=[{"vertices": v, "label": t} for v, t in angles],
        rights=[a + d + b] if right else (), ticks=marks,
        dots=[d] if dot else ()))


def half_triangle(names, sides=(), angles=(), turn=0, flip=False,
                  above=False, show_names=True):
    """Triangle ABD: 30° at A, 60° at B and the right angle at D."""
    a, b, d = names
    return right_angled({a: (0, math.sqrt(3)), b: (-1, 0), d: (0, 0)},
                        a + d + b, sides, angles, turn, flip, above,
                        show_names)


def half_square(names, sides=(), angles=(), turn=0, flip=False, above=False,
                show_names=True):
    """Triangle ABC with the right angle at B and both short sides equal."""
    a, b, c = names
    return right_angled({a: (0, 0), b: (1, 0), c: (1, 1)}, a + b + c, sides,
                        angles, turn, flip, above, show_names)


def right_angled(points, right, sides, angles, turn=0, flip=False,
                 above=False, show_names=True):
    sides = dict(sides)
    p, q, r = right
    lines = [segment(e, label=sides.get(e, sides.get(e[::-1])),
                     away=far if e in sides or e[::-1] in sides else None)
             for e, far in ((p + q, r), (q + r, p), (p + r, q))]
    return picture("plane", above, shape=figure(
        turned(points, turn, flip), lines,
        names_visible=list(right) if show_names else (), rights=[right],
        angles=[{"vertices": v, "label": t} for v, t in angles]))


def square(names, cut=False, right=False, sides=(), angles=(), turn=0,
           flip=False, above=False):
    """Square ABCD, in order round the edge, with its diagonal AC."""
    a, b, c, d = names
    sides = dict(sides)
    points = turned({a: (0, 0), b: (1, 0), c: (1, 1), d: (0, 1)}, turn, flip)
    far = {a + b: c, b + c: a, c + d: a, d + a: c, a + c: d}
    edges = [a + b, b + c, c + d, d + a] + [a + c] * bool(cut)
    return picture("plane", above, shape=figure(
        points, [segment(e, label=sides.get(e),
                         away=far[e] if e in sides else None) for e in edges],
        names_visible=names, rights=[a + b + c] if right else (),
        angles=[{"vertices": v, "label": t} for v, t in angles],
        ticks=[group([a + b, b + c, c + d, d + a])]))


def sloping(angle, opposite=None, adjacent=None, hypotenuse=None, turn=0,
            flip=False, label=None, other=None):
    """A right-angled triangle, with no names, marked at one angle."""
    wide, tall = (math.cos(math.radians(angle)),
                  math.sin(math.radians(angle)))
    sides = {"AB": adjacent, "BC": opposite, "AC": hypotenuse}
    marks = [("BAC", label or "%s°" % angle)]
    if other:
        marks.append(("ACB", other))
    return right_angled({"A": (0, 0), "B": (wide, 0), "C": (wide, tall)},
                        "ABC", {k: v for k, v in sides.items() if v}, marks,
                        turn, flip, show_names=False)


def radius(angle=None, **options):
    return picture("radius", angle=angle, **options)


def value_table(given=(), above=True):
    """An empty table of values. given lists the (name, angle) cells filled."""
    rows = [["θ"] + ["%d°" % a for a in ANGLES]]
    for name in VALUES:
        rows.append([func(name, "θ")] + [
            from_triangle(name, a) if (name, a) in given else ""
            for a in ANGLES])
    return picture("table", above, rows=rows)
