"""Shared pieces for the Vectors ladder: notation, expressions and diagrams.

Role: contracts, generate · Part of: questionbank/transformations · Pure

In a question a vector is a bold letter such as 𝐚, or two capitals with an
arrow such as AB⃗. Both are ordinary characters, so a question can be read
without the printed page. vector_paper.py sets them properly.

An expression is a pair of exact multiples, one for each named vector. A point
is held the same way: P = (1/3, 2/3) means OP⃗ = 1/3𝐚 + 2/3𝐛. The diagram, the
answer and the worked lines all come from that one pair.

A diagram is public drawing data with kind "vectors":

    points   {"A": [x, y]}, in drawing units with no scale to read
    lines    pairs of point names, a plain side
    arrows   {"from", "to", "name"}, a side with an arrow and its vector
    dashed   pairs of point names, a line added to the shape

For answer keys only: route, the point names of a journey in order.
"""

from fractions import Fraction as F

from .transform_work import plain


ARROW = "\u20d7"
ZERO = "\U0001d7ce"


# ---- Notation --------------------------------------------------------

def bold(letter):
    return chr(0x1D41A + ord(letter) - ord("a"))


def vec(ends):
    """AB with an arrow over it."""
    return ends + ARROW


def names_of(letters):
    return [bold(n) for n in letters]


def both(letters):
    """𝐚 and 𝐛, or 𝐩, 𝐪 and 𝐫"""
    found = names_of(letters)
    return ", ".join(found[:-1]) + " and " + found[-1]


def times(k):
    """The number in front of a vector: nothing for 1, a sign for −1."""
    k = F(k)
    if abs(k) == 1:
        return "" if k > 0 else "−"
    return str(k).replace("-", "−")


def lin(letters, multiples):
    """3𝐚 − 1/2𝐛, starting with a positive term when there is one."""
    terms = [(F(k), bold(n)) for k, n in zip(multiples, letters) if k]
    if not terms:
        return ZERO
    if terms[0][0] < 0 and any(k > 0 for k, _ in terms):
        first = next(i for i, (k, _) in enumerate(terms) if k > 0)
        terms.insert(0, terms.pop(first))
    text = ""
    for k, name in terms:
        if text:
            text += " − " if k < 0 else " + "
            k = abs(k)
        text += times(k) + name
    return text


def part(k, inside):
    """2/3(𝐛 − 𝐚)"""
    return inside if k == 1 else "%s(%s)" % (times(k), inside)


def gap(letters):
    """𝐛 − 𝐚, the vector from A to B."""
    return lin(letters, (-1, 1))


# ---- Pairs of multiples ----------------------------------------------

def add(p, q):
    return tuple(F(a) + F(b) for a, b in zip(p, q))


def take(p, q):
    """The vector from q to p."""
    return tuple(F(a) - F(b) for a, b in zip(p, q))


def scale(p, k):
    return tuple(F(a) * k for a in p)


def along(p, q, k):
    """The point k of the way from p to q."""
    return add(p, scale(take(q, p), k))


O, A, B = (F(0), F(0)), (F(1), F(0)), (F(0), F(1))
MIDDLE = along(A, B, F(1, 2))


# ---- Diagrams --------------------------------------------------------

# Where O, A and B are drawn. No side is level with a simple length, so there
# is nothing to measure.
TRIANGLES = (
    ((0, 0), (12, 0), (8, 9)), ((0, 0), (6, 9), (13, 1)),
    ((0, 4), (12, 0), (7, 10)), ((13, 0), (0, 2), (6, 9)),
    ((3, 0), (0, 8), (13, 3)), ((12, 1), (5, 9), (0, 0)),
)
PARALLELOGRAMS = (
    ((0, 0), (9, 0), (4, 7)), ((0, 0), (4, 7), (9, 0)),
    ((13, 0), (4, 0), (9, 7)), ((0, 7), (9, 7), (4, 0)),
    ((0, 1), (9, 0), (3, 7)),
)


def place(frame, p):
    o, a, b = frame
    return [plain(F(o[k]) + p[0] * (a[k] - o[k]) + p[1] * (b[k] - o[k]))
            for k in (0, 1)]


def diagram(frame, points, lines=(), arrows=(), dashed=(), route=(),
            above=False):
    """points gives each name its pair of multiples."""
    found = {
        "kind": "vectors", "study": "plane",
        "points": {n: place(frame, p) for n, p in points.items()},
        "lines": [list(pair) for pair in lines],
        "arrows": [{"from": pair[0], "to": pair[1], "name": name}
                   for pair, name in arrows],
        "dashed": [list(pair) for pair in dashed], "route": list(route)}
    found = {k: v for k, v in found.items() if v}
    if above:
        found["above"] = True
    return found


def triangle(frame, letters, extra=None, dashed=(), route=(), above=False,
             split=(), sides=("OA", "OB", "AB")):
    """Triangle OAB with its two vectors, and any extra points."""
    points = {"O": O, "A": A, "B": B, **(extra or {})}
    arrows = [("OA", bold(letters[0])), ("OB", bold(letters[1]))]
    return diagram(frame, points,
                   [s for s in sides if s not in ("OA", "OB")] + list(split),
                   arrows, dashed, route, above)


def parallelogram(frame, letters, extra=None, dashed=(), route=(),
                  above=False):
    """OABC in order round the edge, with OA and OC as its vectors."""
    points = {"O": O, "A": A, "B": add(A, B), "C": B, **(extra or {})}
    return diagram(frame, points, ["AB", "BC"], [
        ("OA", bold(letters[0])), ("OC", bold(letters[1]))], dashed, route,
        above)
