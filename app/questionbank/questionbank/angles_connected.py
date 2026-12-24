"""Connected Angles v1: exploration, linked reasoning, equations and proof.

Role: generate · Part of: questionbank/angles · Pure

Built to docs/ANGLES_CONNECTED.txt. Every builder takes rng: None returns
the authored Set A; a Random gives a fresh set that keeps each question's
teaching purpose. Figures come from geometry_composite and are drawn to
the true angles. Results name angles by three letters so tests can measure
them independently.

Two sets of values are shared between stages and drawn once per seed:
the regular polygon (stages 1 and 11) and the equations (stages 14 and 15).
"""

from functools import partial
from random import Random

from . import angles_connected_plan as plan
from . import angles_foundations as af
from . import geometry_composite as shapes
from . import geometry_constructions as geo
from . import ladder_kit
from .geometry_figure import angle, figure, segment


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

need = af.need
deg = af.deg


# ---- Variation (editable) ---------------------------------------------

POLYGONS = {5: "pentagon", 6: "hexagon", 9: "nonagon"}

SIDE_NAMES = {
    3: "equilateral triangle", 4: "square", 5: "regular pentagon",
    6: "regular hexagon", 8: "regular octagon", 9: "regular nonagon",
    10: "regular decagon", 12: "regular 12-sided polygon",
}

# Stage 13 Q4: extra degrees above 60 that give a regular polygon.
ABOVE_SIXTY = (48, 75, 80, 84, 90)

# Stage 17: pairs meeting at a point, and what would have to fill the gap.
NO_THIRD_POLYGON = ((3, 6), (4, 4), (5, 6), (6, 8))
THIRD_POLYGON = ((4, 8), (4, 5), (3, 8), (5, 5), (4, 6), (6, 6),
                 (3, 12), (5, 10), (3, 10))
FRACTIONS = {2: "half", 3: "one third", 4: "one quarter", 5: "one fifth",
             8: "one eighth", 9: "one ninth"}


# ---- Writing questions ------------------------------------------------

def question(code, prompt, result, steps, figure=None, worked=None):
    lines = [prompt] if isinstance(prompt, str) else list(prompt)
    item = {
        "form": plan.form_id(code),
        "expression": lines[0],
        "prompt": lines,
        "result": result,
        "steps": list(steps),
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def found(**sizes):
    """'Angle ABC = 45°, angle ACB = 60°.' in the order given."""
    parts = ["angle %s = %s" % (name, deg(size))
             for name, size in sizes.items()]
    text = ", ".join(parts) + "."
    return text[0].upper() + text[1:]


def marks(**labels):
    """Angle marks from three-letter names. Numbers print as degrees."""
    return [angle(name, deg(value) if isinstance(value, int) else value)
            for name, value in labels.items()]


def expression(k, c):
    return af.lin_expr(k, c)


def algebraic(k, c):
    """An angle label in x. Brackets keep the degree sign on the whole."""
    text = expression(k, c)
    return "(%s)°" % text if c else text + "°"


def source(k, c):
    if not c:
        return "%d*x" % k
    return "%d*x %s %d" % (k, "+" if c > 0 else "-", abs(c))


def turned(points, rng, authored=0, choices=(-25, -15, 0, 15, 25)):
    """The authored rotation in Set A, otherwise a varied one."""
    rotation = authored if rng is None else rng.choice(choices)
    return shapes.transform(points, rotation)


def triangle(a, b, c):
    points = geo.triangle_angles(a, b, c, base=10)
    return dict(zip("ABC", points))


def interior(sides):
    """Interior angle of the regular polygon with this many sides."""
    return 180 - 360 // sides


# ---- Shared drawings --------------------------------------------------

def crossing(size):
    """Lines AB and CD crossing at O with angle AOC of the given size."""
    o = (0.0, 0.0)
    return {
        "O": o, "A": geo.polar(o, 5, 180), "B": geo.polar(o, 5, 0),
        "C": geo.polar(o, 5, 180 - size), "D": geo.polar(o, 5, 360 - size),
    }


def transversal(size, gap=5, tail=2.5):
    """Parallel lines PMQ and RNS crossed at M and N by the line UV.

    Angle SNM has the given size, so its alternate angle PMN matches it
    and the co-interior angle QMN is 180 minus it. A wider gap leaves room
    for two expressions on the same side.
    """
    n = (0.0, 0.0)
    m = geo.polar(n, gap / max(0.8, geo.polar(n, 1, size)[1]), size)
    left, right = min(0, m[0]) - 4.5, max(0, m[0]) + 4.5
    return {
        "M": m, "N": n, "P": (left, m[1]), "Q": (right, m[1]),
        "R": (left, 0.0), "S": (right, 0.0),
        "U": shapes.extension(n, m, tail), "V": shapes.extension(m, n, tail),
    }


def transversal_figure(size, labels, parallel=True, turn=0, names="",
                       gap=5, tail=2.5):
    points = shapes.transform(transversal(size, gap, tail), turn)
    return figure(
        points, ("PQ", "RS", "UV"), angles=marks(**labels),
        names_visible=names,
        parallels=[{"edges": ["PQ", "RS"]}] if parallel else ())


def apex_figure(points, labels, base_line=False, ticks=(), shade=False):
    """Triangle ABC under the line PAQ, optionally on the line RBCT."""
    base = "RT" if base_line else "BC"
    return figure(
        points, ("PQ", base, "AB", "AC"), angles=marks(**labels),
        names_visible="PAQRBCT" if base_line else "PAQBC",
        parallels=[{"edges": ["PQ", base]}],
        ticks=[{"edges": list(ticks)}] if ticks else (),
        fills=("ABC",) if shade else ())


def meeting(sides, side_length=4.0):
    """Regular polygons placed in turn around the point O.

    Each polygon shares an edge with the one before it. Returns the named
    points, the edges and the outer end of each shared or final edge.
    """
    points, edges, outer = {"O": (0.0, 0.0)}, [], []
    letters = iter("ABCDEFGHIJKLMNPQRSTUVWXYZ")

    def named(p):
        for name, known in points.items():
            if geo.distance(p, known) < 1e-6:
                return name
        name = next(letters)
        points[name] = p
        return name

    start = 0.0
    for count in sides:
        here, heading, ring = (0.0, 0.0), start, ["O"]
        for _ in range(count - 1):
            here = geo.polar(here, side_length, heading)
            heading += 360 / count
            ring.append(named(here))
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if a + b not in edges and b + a not in edges:
                edges.append(a + b)
        outer.append((ring[1], ring[-1]))
        start += 180 - 360 / count
    return points, edges, outer


# ---- Values shared between stages -------------------------------------

EQUATION_A = {
    "pair": (3, 5, 5, -25, 15, 25),
    "isosceles": (2, 1, 30, 30),
    "exterior": (5, 2, 10, 50, 20),
}


def draw_pair(rng):
    """px + c and qx + d: equal at one x, totalling 180 at another."""
    p, q = rng.choice(((2, 3), (2, 4), (3, 4), (3, 5), (2, 5), (4, 6)))
    c, d = rng.randint(4, 30), rng.randint(-40, 30)
    need(d != 0 and (c - d) % (q - p) == 0 and (180 - c - d) % (p + q) == 0)
    equal_x = (c - d) // (q - p)
    total_x = (180 - c - d) // (p + q)
    equal, first = p * equal_x + c, p * total_x + c
    need(equal_x >= 8 and total_x >= 8 and equal_x != total_x)
    need(42 <= equal <= 76 and 55 <= first <= 125 and abs(first - 90) >= 6)
    return p, c, q, d, equal_x, total_x


def draw_isosceles(rng):
    """Base angles kx and apex mx + c."""
    k, m = rng.choice(((2, 1), (3, 1), (2, 2)))
    x = rng.randint(16, 34)
    c = 180 - (2 * k + m) * x
    # A top angle of at least 48° leaves room for its expression.
    need(10 <= c <= 60 and 45 <= k * x <= 66 and k * x != 60)
    return k, m, c, x


def draw_exterior(rng):
    """Exterior kx with remote angles a and mx + c."""
    k, m = rng.choice(((5, 2), (4, 1), (4, 2), (5, 3), (3, 1)))
    x, a = rng.randint(12, 40), rng.randrange(35, 80, 5)
    c = (k - m) * x - a
    b = m * x + c
    need(5 <= c <= 40 and 38 <= b <= 78 and 90 <= k * x <= 135)
    need(a != b and x not in (a, b))
    return k, m, c, a, x


def linked(seed):
    """Values used by more than one stage, from their own random stream."""
    if seed == 0:
        return dict(EQUATION_A, sides=5)
    rng = Random("angles.connected.linked.%d" % seed)

    def until(draw):
        while True:
            try:
                return draw(rng)
            except ValueError:
                continue

    return {
        "pair": until(draw_pair),
        "isosceles": until(draw_isosceles),
        "exterior": until(draw_exterior),
        "sides": rng.choice(tuple(POLYGONS)),
    }


# ---- Exploration (Stages 1-3) -----------------------------------------

def polygon_figure(sides, turn=0, labels=None):
    points = shapes.transform(shapes.regular_polygon(sides), turn)
    ring = "".join(points)
    edges = [a + b for a, b in zip(ring, ring[1:] + ring[:1])] + ["AC"]
    return figure(points, edges, names_visible=ring,
                  angles=marks(**labels) if labels else (),
                  shared=labels is None and turn == 0)


def s01_what_can_we_find(rng, link):
    if rng is None:
        a, b, apex = 63, 47, 44
    else:
        a, b = rng.randint(38, 78), rng.randint(38, 72)
        apex = rng.randrange(40, 84, 2)
        need(apex != 60 and len({a, b, apex}) == 3)
    base = (180 - apex) // 2
    cross = turned(crossing(a), rng)
    tri = triangle(apex, base, base)
    tri["D"] = shapes.extension(tri["B"], tri["C"], 5)

    sides = link["sides"]
    inside = interior(sides)
    small = (180 - inside) // 2
    last = chr(64 + sides)
    turn = 0 if rng is None else rng.choice((-20, -10, 10, 20))
    # The polygon returns in stage 11, so this copy is not marked shared.
    polygon = polygon_figure(sides, turn)
    polygon.pop("shared", None)
    return [
        question(
            "connect_explore",
            "The straight lines AB and CD cross at O. Find every other "
            "angle at O.",
            found(COB=180 - a, BOD=a, DOA=180 - a),
            ["Angles on a straight line: 180° − %d° = %d°." % (a, 180 - a),
             "Vertically opposite angles are equal."],
            figure(cross, ("AB", "CD"), names_visible="ABCDO",
                   angles=marks(AOC=a))),
        question(
            "connect_explore",
            "A straight line crosses two parallel lines. Find all the other "
            "angles in the diagram.",
            "Counting the given angle, there are four angles of %d° and four "
            "of %d°." % (b, 180 - b),
            ["Angles on a straight line: 180° − %d° = %d°." % (b, 180 - b),
             "Both crossings are identical because the lines are parallel."],
            transversal_figure(b, {"QMU": b})),
        question(
            "connect_explore",
            "AB = AC, and BC is extended to D. Find every angle you can.",
            found(ABC=base, ACB=base, ACD=180 - base),
            ["Base angles are equal: (180° − %d°) ÷ 2 = %d°." % (apex, base),
             "Angles on a straight line: 180° − %d° = %d°."
             % (base, 180 - base)],
            figure(tri, ("AB", "AC", "BC", "CD"), names_visible="ABCD",
                   angles=marks(BAC=apex),
                   ticks=[{"edges": ["AB", "AC"]}])),
        question(
            "connect_explore",
            "This is a regular %s with diagonal AC drawn. Find as many "
            "different angles as you can." % POLYGONS[sides],
            found(**{"ABC": inside, "BAC": small, "ACB": small,
                     last + "AC": inside - small, "ACD": inside - small})
            + " Other correct angles are fine too.",
            ["Exterior angle: 360° ÷ %d = %d°, so each interior angle is "
             "%d°." % (sides, 360 // sides, inside),
             "AB = BC, so each base angle is (180° − %d°) ÷ 2 = %d°."
             % (inside, small),
             "%d° − %d° = %d°." % (inside, small, inside - small)],
            polygon),
    ]


def s02_is_it_enough(rng):
    if rng is None:
        apex, width, height, p = 70, 9, 6, 70
    else:
        apex = rng.randrange(44, 96, 2)
        need(apex != 60)
        width = rng.choice((8, 9, 10))
        height = rng.choice((5, 6))
        p = rng.choice(tuple(v for v in range(56, 80, 2) if v != 60))
    base = (180 - apex) // 2
    tri = turned(triangle(apex, base, base), rng)
    square = turned({"A": (0, 0), "B": (width, 0), "C": (width, height),
                     "D": (0, height)}, rng)
    d = geo.polar((0, 0), 6, p)
    para = {"A": (0, 0), "B": (9, 0), "C": (9 + d[0], d[1]), "D": d}
    other = base - 10
    return [
        question(
            "connect_enough",
            "Is there enough information to find angles ABC and ACB? "
            "Explain.",
            "No. They add up to %d°, but we cannot tell what each one is."
            % (180 - apex),
            ["180° − %d° = %d°." % (apex, 180 - apex),
             "For example %d° and %d° would fit, and so would %d° and %d°."
             % (base, base, other, 180 - apex - other)],
            figure(tri, ("AB", "AC", "BC"), names_visible="ABC",
                   angles=marks(BAC=apex))),
        question(
            "connect_enough",
            "Now we are also told that AB = AC. Is there enough information "
            "to find angles ABC and ACB? Explain.",
            "Yes. " + found(ABC=base, ACB=base),
            ["Equal sides give equal base angles.",
             "(180° − %d°) ÷ 2 = %d°." % (apex, base)],
            figure(tri, ("AB", "AC", "BC"), names_visible="ABC",
                   angles=marks(BAC=apex),
                   ticks=[{"edges": ["AB", "AC"]}])),
        question(
            "connect_enough",
            "Three angles of this quadrilateral are right angles. Is there "
            "enough information to find angle ADC? Explain.",
            "Yes. " + found(ADC=90),
            ["Angles in a quadrilateral add up to 360°.",
             "360° − 90° − 90° − 90° = 90°."],
            figure(square, ("AB", "BC", "CD", "DA"), names_visible="ABCD",
                   rights=("DAB", "ABC", "BCD"))),
        question(
            "connect_enough",
            ["The two angles marked a are equal, and the two angles marked "
             "b are equal.",
             "What can you say about a and b? Can you find their values?"],
            "a + b = 180°. The separate values of a and b cannot be found.",
            ["2a + 2b = 360°, so a + b = 180°.",
             "For example 70° and 110° would fit, and so would 80° and "
             "100°."],
            figure(turned(para, rng), ("AB", "BC", "CD", "DA"),
                   angles=marks(DAB="a", ABC="b", BCD="a", CDA="b"))),
    ]


def uneven_polygon(sides, stretch):
    """A convex polygon that is clearly not regular."""
    nudge = (0, 14, -10, 8, -14, 10, -6, 12, -8, 4, -12, 6)
    points = {}
    for i in range(sides):
        turn = 360 * i / sides + nudge[i] * 5 / sides
        x, y = geo.polar((0, 0), 5, turn)
        points[chr(65 + i)] = (x * stretch, y)
    return points


def s03_which_fact(rng):
    if rng is None:
        size, apex, sides, stretch = 68, 40, 6, 1.35
    else:
        size = rng.randint(48, 78)
        apex = rng.randrange(30, 84, 2)
        sides = rng.choice((5, 6, 8))
        stretch = rng.choice((1.25, 1.35, 1.45))
        need(apex != 60)
    base = (180 - apex) // 2
    tri = turned(triangle(apex, base, base), rng)
    many = uneven_polygon(sides, stretch)
    ring = "".join(many)
    count = {5: "five", 6: "six", 8: "eight"}[sides]
    turn = 0 if rng is None else rng.choice(range(0, 360, 20))
    chord = shapes.transform(shapes.inscribed_triangle(False), turn)
    diameter = shapes.transform(shapes.inscribed_triangle(True), turn)
    return [
        question(
            "connect_fact",
            "What extra fact would let you say for certain that x = %d°?"
            % size,
            "The two lines crossed by the third line are parallel.",
            ["Corresponding angles are equal only when the lines are "
             "parallel."],
            transversal_figure(size, {"QMU": size, "SNM": "x"},
                               parallel=False)),
        question(
            "connect_fact",
            "What extra fact about the triangle would make angles ABC and "
            "ACB both %d°?" % base,
            "AB = AC. (The triangle being symmetrical through A says the "
            "same thing.)",
            ["Equal sides give equal base angles: (180° − %d°) ÷ 2 = %d°."
             % (apex, base)],
            figure(tri, ("AB", "AC", "BC"), names_visible="ABC",
                   angles=marks(BAC=apex))),
        question(
            "connect_fact",
            "This polygon has %s sides. What extra fact would make every "
            "interior angle %d°?" % (count, interior(sides)),
            "All of its interior angles are equal.",
            ["The angles add up to (%d − 2) × 180° = %d°."
             % (sides, (sides - 2) * 180),
             "%d° ÷ %d = %d°. The sides do not also need to be equal."
             % ((sides - 2) * 180, sides, interior(sides))],
            figure(many, [a + b for a, b in zip(ring, ring[1:] + ring[:1])])),
        question(
            "connect_fact",
            "A, B and C lie on a circle. What extra fact would guarantee "
            "that angle ACB is exactly 90°?",
            "AB is a diameter of the circle.",
            ["The angle in a semicircle is 90°."],
            figure(chord, ("AB", "BC", "CA"), names_visible="ABC",
                   circles=("OA",)),
            worked=figure(diameter, ("AB", "BC", "CA"), names_visible="ABCO",
                          circles=("OA",), dots="O", rights=("ACB",))),
    ]


# ---- Triangles and parallel lines (Stages 4-6) ------------------------

def s04_line_through(rng):
    if rng is None:
        b, c, fraction = 62, 48, 0.55
    else:
        b, c = rng.randint(44, 74), rng.randint(44, 74)
        fraction = rng.choice((0.5, 0.55, 0.6))
        need(b != c and 40 <= 180 - b - c <= 88)
    a = 180 - b - c
    fig = figure(
        shapes.nested_triangle(b, c, fraction), ("AB", "AC", "BC", "DE"),
        names_visible="ABCDE", angles=marks(ABC=b, ACB=c),
        parallels=[{"edges": ["DE", "BC"]}], fills=("ADE",), shared=True)
    return [
        question("connect_nested", "Find angle BAC.", found(BAC=a),
                 ["Angles in a triangle: 180° − %d° − %d° = %d°."
                  % (b, c, a)], fig),
        question("connect_nested", "Find angle ADE.", found(ADE=b),
                 ["Corresponding angles are equal, so ADE = ABC."], fig),
        question("connect_nested", "Find angle AED.", found(AED=c),
                 ["Corresponding angles are equal, so AED = ACB."], fig),
        question("connect_nested", "Find angles BDE and DEC.",
                 found(BDE=180 - b, DEC=180 - c),
                 ["Angles on a straight line at D: 180° − %d° = %d°."
                  % (b, 180 - b),
                  "Angles on a straight line at E: 180° − %d° = %d°."
                  % (c, 180 - c)], fig),
    ]


def base_angles(rng, low=42, high=74):
    b, c = rng.randint(low, high), rng.randint(low, high)
    need(abs(b - c) >= 3 and 42 <= 180 - b - c <= 95)
    return b, c


def s05_top_of_triangle(rng):
    if rng is None:
        q1, q2, q3, q4, turn = (45, 60), (52, 63), (52, 61), (58, 48), 25
    else:
        q1, q2, q3, q4 = (base_angles(rng) for _ in range(4))
        turn = rng.choice((-30, -25, 25, 30))
    b1, c2 = q1[0], q2[1]
    b3, c3 = q3
    a3 = 180 - b3 - c3
    b4, c4 = q4
    a4 = 180 - b4 - c4
    return [
        question("connect_apex", "Find angle PAB, marked x.",
                 found(PAB=b1),
                 ["PAB and ABC are alternate angles, so they are equal."],
                 apex_figure(shapes.apex_parallel(*q1),
                             {"ABC": b1, "PAB": "x"})),
        question("connect_apex", "Find angle ACB, marked x.",
                 found(ACB=c2),
                 ["CAQ and ACB are alternate angles, so they are equal."],
                 apex_figure(shapes.apex_parallel(*q2),
                             {"CAQ": c2, "ACB": "x"})),
        question("connect_apex", "Find angle BAC, marked x.",
                 found(BAC=a3),
                 ["PAQ is a straight line: 180° − %d° − %d° = %d°."
                  % (b3, c3, a3)],
                 apex_figure(shapes.apex_parallel(*q3),
                             {"PAB": b3, "CAQ": c3, "BAC": "x"})),
        question("connect_apex", "Find angle CAQ, marked x.",
                 found(CAQ=c4),
                 ["Angles in a triangle: ACB = 180° − %d° − %d° = %d°."
                  % (b4, a4, c4),
                  "CAQ and ACB are alternate angles, so CAQ = %d°." % c4],
                 apex_figure(
                     shapes.transform(shapes.apex_parallel(*q4), turn),
                     {"ABC": b4, "BAC": a4, "CAQ": "x"})),
    ]


def s06_between_lines(rng):
    if rng is None:
        q1, q2, q3 = (52, 60), (56, 49), (47, 61)
        p, c1, q, c2, x, c4 = 3, 2, 2, 22, 20, 48
    else:
        q1, q2, q3 = (base_angles(rng) for _ in range(3))
        # Choose the solution first, then build both expressions from it.
        x, b4 = rng.randint(9, 28), rng.randint(56, 74)
        p, q = rng.choice(((3, 2), (4, 2), (4, 3), (5, 3), (5, 2)))
        c1, c2 = b4 - p * x, b4 - q * x
        c4 = rng.randint(42, 72)
        need(1 <= c1 < c2 <= 40 and x not in (c1, c2, c4))
        need(b4 != c4 and 62 <= 180 - b4 - c4 <= 90)
    (b1, k1), (b2, k2), (b3, k3) = q1, q2, q3
    a1, a2, a3 = (180 - b - c for b, c in (q1, q2, q3))
    b4 = p * x + c1
    a4 = 180 - b4 - c4
    af.check_linear(source(p, c1), source(q, c2), x)
    return [
        question("connect_between", "Find angle ACB, marked x.",
                 found(ACB=k1),
                 ["Alternate angles: ABC = PAB = %d°." % b1,
                  "Angles in a triangle: 180° − %d° − %d° = %d°."
                  % (b1, a1, k1)],
                 apex_figure(shapes.apex_parallel(*q1),
                             {"PAB": b1, "BAC": a1, "ACB": "x"},
                             base_line=True, shade=True)),
        question("connect_between", "Find angle BAC, marked x.",
                 found(BAC=a2),
                 ["Angles on a straight line: ABC = 180° − %d° = %d°."
                  % (180 - b2, b2),
                  "Alternate angles: ACB = CAQ = %d°." % k2,
                  "Angles in a triangle: 180° − %d° − %d° = %d°."
                  % (b2, k2, a2)],
                 apex_figure(shapes.apex_parallel(*q2),
                             {"RBA": 180 - b2, "CAQ": k2, "BAC": "x"},
                             base_line=True, shade=True)),
        question("connect_between",
                 "Find angle BAC, marked x, and angle CAQ, marked y.",
                 found(BAC=a3, CAQ=k3),
                 ["Angles on a straight line: ACB = 180° − %d° = %d°."
                  % (180 - k3, k3),
                  "Alternate angles: ABC = PAB = %d° and CAQ = ACB = %d°."
                  % (b3, k3),
                  "Angles in a triangle: 180° − %d° − %d° = %d°."
                  % (b3, k3, a3)],
                 apex_figure(shapes.apex_parallel(*q3),
                             {"PAB": b3, "ACT": 180 - k3,
                              "BAC": "x", "CAQ": "y"},
                             base_line=True, shade=True)),
        question("parallel_solve", "Find the value of x and the size of "
                 "angle BAC.",
                 "x = %d. " % x + found(BAC=a4),
                 ["Alternate angles are equal: %s = %s."
                  % (expression(p, c1), expression(q, c2)),
                  "x = %d, so ABC = %d°." % (x, b4),
                  "Angles in a triangle: 180° − %d° − %d° = %d°."
                  % (b4, c4, a4)],
                 apex_figure(shapes.apex_parallel(b4, c4, 4.5, 1.5),
                             {"PAB": algebraic(p, c1),
                              "ABC": algebraic(q, c2), "ACB": c4},
                             base_line=True)),
    ]


# ---- Connected reasoning (Stages 7-9) ---------------------------------

def hourglass_figure(points, labels):
    return figure(points, ("AB", "CD", "AD", "BC"), names_visible="ABCDO",
                  angles=marks(**labels),
                  parallels=[{"edges": ["AB", "CD"]}])


def s07_lines_cross(rng):
    if rng is None:
        u, v, u3, v3, u4, v4, w4 = 62, 48, 57, 47, 54, 46, 66
    else:
        u, v = rng.randint(42, 72), rng.randint(42, 72)
        u3, v3 = rng.randint(42, 72), rng.randint(42, 72)
        need(all(abs(a - b) >= 3 and 85 <= a + b <= 122
                 for a, b in ((u, v), (u3, v3))))
        u4 = rng.randint(44, 66)
        v4 = rng.randint(42, 56)
        w4 = v4 + rng.choice((10, 15, 20))
        need(u4 not in (v4, w4) and w4 <= 72)
        need(45 <= 180 - u4 - w4 and 180 - u4 - v4 <= 95)
    o, o3 = 180 - u - v, 180 - u3 - v3
    same = shapes.hourglass(u, v)
    turned_over = shapes.transform(
        shapes.hourglass(u3, v3, 4, 5), reflect=True)
    return [
        question("connect_cross", "Find angle COD, marked x.",
                 found(COD=o),
                 ["Angles in a triangle: AOB = 180° − %d° − %d° = %d°."
                  % (u, v, o),
                  "COD and AOB are vertically opposite, so COD = %d°." % o],
                 hourglass_figure(same, {"BAO": u, "ABO": v, "COD": "x"})),
        question("connect_cross", "Find angle AOB, marked x.",
                 found(AOB=o),
                 ["Alternate angles: ABO = OCD = %d°." % v,
                  "Angles in a triangle: 180° − %d° − %d° = %d°."
                  % (u, v, o)],
                 hourglass_figure(same, {"BAO": u, "OCD": v, "AOB": "x"})),
        question("connect_cross",
                 "Find angle ABO, marked x, and angle OCD, marked y.",
                 found(ABO=v3, OCD=v3),
                 ["Alternate angles: BAO = ODC = %d°." % u3,
                  "Angles in a triangle: ABO = 180° − %d° − %d° = %d°."
                  % (o3, u3, v3),
                  "Alternate angles: OCD = ABO = %d°." % v3],
                 hourglass_figure(turned_over, {
                     "AOB": o3, "ODC": u3, "ABO": "x", "OCD": "y"})),
        question("connect_enough",
                 "Is there enough information to find angle AOB? Explain.",
                 "No. BAO and ODC are alternate angles, so the second angle "
                 "tells us nothing new.",
                 ["We still know only one angle of triangle AOB.",
                  "If ABO = %d° then AOB = %d°, but if ABO = %d° then "
                  "AOB = %d°."
                  % (v4, 180 - u4 - v4, w4, 180 - u4 - w4)],
                 hourglass_figure(shapes.hourglass(u4, v4),
                                  {"BAO": u4, "ODC": u4})),
    ]


def s08_equal_lengths(rng):
    if rng is None:
        b1, a2, b3, b4, c4 = 68, 46, 54, 62, 48
    else:
        b1 = rng.randint(48, 74)
        a2 = rng.randrange(34, 84, 2)
        b3 = rng.randrange(42, 78, 2)
        b4, c4 = rng.randint(45, 75), rng.randint(40, 68)
        need(60 not in (b1, a2, b3, c4) and b4 != c4)
        need((180 - a2) // 2 != b1 and 40 <= 180 - b4 - c4 <= 95)
    b2 = (180 - a2) // 2
    e3 = (180 - b3) // 2
    a4 = 180 - b4 - c4
    trapezium = shapes.diagonal_trapezium(b4, c4)
    if rng is not None and rng.random() < 0.5:
        trapezium = shapes.transform(trapezium, reflect=True)
    return [
        question("connect_equal", "AB = AC. Find angle BAC, marked x.",
                 found(BAC=180 - 2 * b1),
                 ["Alternate angles: ABC = PAB = %d°." % b1,
                  "AB = AC, so ACB = ABC = %d°." % b1,
                  "Angles in a triangle: 180° − 2 × %d° = %d°."
                  % (b1, 180 - 2 * b1)],
                 apex_figure(shapes.apex_parallel(b1, b1),
                             {"PAB": b1, "BAC": "x"}, ticks=("AB", "AC"))),
        question("connect_equal", "AB = AC. Find angle CAQ, marked x.",
                 found(CAQ=b2),
                 ["AB = AC, so ACB = (180° − %d°) ÷ 2 = %d°." % (a2, b2),
                  "Alternate angles: CAQ = ACB = %d°." % b2],
                 apex_figure(shapes.apex_parallel(b2, b2),
                             {"BAC": a2, "CAQ": "x"}, ticks=("AB", "AC"))),
        question("connect_equal",
                 "AB = BC. Find angle ACB, marked x, and angle CAQ, "
                 "marked y.",
                 found(ACB=e3, CAQ=e3),
                 ["Alternate angles: ABC = PAB = %d°." % b3,
                  "AB = BC, so BAC = ACB = (180° − %d°) ÷ 2 = %d°."
                  % (b3, e3),
                  "Alternate angles: CAQ = ACB = %d°." % e3],
                 apex_figure(shapes.apex_parallel(b3, e3),
                             {"PAB": b3, "ACB": "x", "CAQ": "y"},
                             ticks=("AB", "BC"))),
        question("connect_equal",
                 "ABCD is a trapezium with AD parallel to BC, and AC = CD. "
                 "Find angle ACD, marked x.",
                 found(ACD=180 - 2 * c4),
                 ["Angles in triangle ABC: ACB = 180° − %d° − %d° = %d°."
                  % (b4, a4, c4),
                  "Alternate angles: CAD = ACB = %d°." % c4,
                  "AC = CD, so ADC = CAD = %d°." % c4,
                  "Angles in triangle ACD: 180° − 2 × %d° = %d°."
                  % (c4, 180 - 2 * c4)],
                 figure(trapezium, ("AB", "BC", "CD", "DA", "AC"),
                        names_visible="ABCD",
                        angles=marks(ABC=b4, BAC=a4, ACD="x"),
                        parallels=[{"edges": ["AD", "BC"]}],
                        ticks=[{"edges": ["AC", "CD"]}])),
    ]


def route_figure(points, labels, names, helper=False):
    edges, together = ["PQ", "RT", "AO", "BO"], ["PQ", "RT"]
    if helper:
        edges.append(segment("MN", role="guide"))
        together.append("MN")
    return figure(points, edges, angles=marks(**labels), names_visible=names,
                  parallels=[{"edges": together}])


def s09_finding_a_route(rng):
    if rng is None:
        pairs, turn = ((38, 51), (42, 64), (33, 47), (43, 58)), 20
    else:
        limits = ((65, 130), (92, 135), (65, 86), (95, 135))
        pairs = []
        for low, high in limits:
            u, v = rng.randint(34, 70), rng.randint(34, 70)
            need(low <= u + v <= high and abs(u - v) >= 3)
            pairs.append((u, v))
        turn = rng.choice((-25, -20, 20, 25))
    (u1, v1), (u2, v2), (u3, v3), (u4, v4) = pairs
    p1, p2, p3, p4 = (shapes.missing_parallel(*pair) for pair in pairs)
    p3 = shapes.transform(p3, turn)

    def worked(points, u, v, given="QAO"):
        size = u if given == "QAO" else 180 - u
        return route_figure(
            points, {given: size, "OBT": v, "AOM": u, "MOB": v},
            "AOBQTM" if given == "QAO" else "PAOBTM", helper=True)

    def through_o(u, v):
        return ["Draw a line through O parallel to the other two lines.",
                "Alternate angles split AOB into %d° and %d°." % (u, v),
                "%d° + %d° = %d°." % (u, v, u + v)]

    return [
        question("connect_route",
                 "OM is parallel to the other two lines. Find angles AOM, "
                 "MOB and AOB.",
                 found(AOM=u1, MOB=v1, AOB=u1 + v1),
                 ["Alternate angles: AOM = QAO = %d°." % u1,
                  "Alternate angles: MOB = OBT = %d°." % v1,
                  "%d° + %d° = %d°." % (u1, v1, u1 + v1)],
                 route_figure(p1, {"QAO": u1, "OBT": v1}, "AOBQTM",
                              helper=True)),
        question("connect_route",
                 "Draw a line through O parallel to the other two lines. "
                 "Then find angle AOB, marked x.",
                 found(AOB=u2 + v2), through_o(u2, v2),
                 route_figure(p2, {"QAO": u2, "OBT": v2, "AOB": "x"},
                              "AOBQT"),
                 worked=worked(p2, u2, v2)),
        question("connect_route",
                 "Find angle AOB, marked x. Adding one line may help.",
                 found(AOB=u3 + v3), through_o(u3, v3),
                 route_figure(p3, {"QAO": u3, "OBT": v3, "AOB": "x"},
                              "AOBQT"),
                 worked=worked(p3, u3, v3)),
        question("connect_route",
                 "Find the size of the reflex angle AOB. Give a reason for "
                 "every step.",
                 "Reflex angle AOB = %d°." % (360 - u4 - v4),
                 ["Angles on a straight line: QAO = 180° − %d° = %d°."
                  % (180 - u4, u4)]
                 + through_o(u4, v4)
                 + ["Angles around a point: 360° − %d° = %d°."
                    % (u4 + v4, 360 - u4 - v4)],
                 route_figure(p4, {"PAO": 180 - u4, "OBT": v4}, "PAOBT"),
                 worked=worked(p4, u4, v4, given="PAO")),
    ]


# ---- Shared diagrams and reverse problems (Stages 10-13) --------------

def s10_shared_line(rng):
    if rng is None:
        dbc, bdc = 116, 34
    else:
        dbc, bdc = rng.randrange(98, 134, 2), rng.randint(24, 44)
        need(24 <= 180 - dbc - bdc <= 50 and dbc != 120)
    abd, base, bcd = 180 - dbc, dbc // 2, 180 - dbc - bdc
    # BDC is added by the wording from question 3, never by the drawing.
    fig = figure(
        shapes.shared_baseline(dbc, bdc), ("AC", "AD", "BD", "CD"),
        names_visible="ABCD", angles=marks(DBC=dbc),
        ticks=[{"edges": ["AB", "BD"]}], shared=True)
    return [
        question("connect_shared", "Find angle ABD.", found(ABD=abd),
                 ["Angles on a straight line: 180° − %d° = %d°."
                  % (dbc, abd)], fig),
        question("connect_shared", "Find angles BAD and ADB.",
                 found(BAD=base, ADB=base),
                 ["AB = BD, so BAD = ADB.",
                  "(180° − %d°) ÷ 2 = %d°." % (abd, base)], fig),
        question("connect_shared",
                 "You are now told that angle BDC = %d°. Find angle BCD."
                 % bdc, found(BCD=bcd),
                 ["Angles in triangle BCD: 180° − %d° − %d° = %d°."
                  % (dbc, bdc, bcd)], fig),
        question("connect_shared",
                 "Angle BDC is still %d°. Find angle ADC." % bdc,
                 found(ADC=base + bdc),
                 ["ADC = ADB + BDC = %d° + %d° = %d°."
                  % (base, bdc, base + bdc)], fig),
    ]


def s11_inside_polygon(rng, link):
    sides = link["sides"]
    inside = interior(sides)
    small = (180 - inside) // 2
    last = chr(64 + sides)
    fig = polygon_figure(sides)
    return [
        question("connect_polygon",
                 "The diagram shows a regular %s. Find angle ABC."
                 % POLYGONS[sides], found(ABC=inside),
                 ["Exterior angle: 360° ÷ %d = %d°." % (sides, 360 // sides),
                  "180° − %d° = %d°." % (360 // sides, inside)], fig),
        question("connect_polygon",
                 "Explain why triangle ABC is isosceles.",
                 "AB = BC, because all sides of a regular polygon are equal.",
                 ["A triangle with two equal sides is isosceles."], fig),
        question("connect_polygon", "Find angles BAC and ACB.",
                 found(BAC=small, ACB=small),
                 ["(180° − %d°) ÷ 2 = %d°." % (inside, small)], fig),
        question("connect_polygon",
                 "Find angles %sAC and ACD." % last,
                 found(**{last + "AC": inside - small,
                          "ACD": inside - small}),
                 ["Each interior angle is %d°." % inside,
                  "%d° − %d° = %d°." % (inside, small, inside - small)],
                 fig),
    ]


def s12_diagonals(rng):
    a = 32 if rng is None else rng.choice(
        tuple(v for v in range(23, 42) if v != 30))
    fig = figure(
        shapes.crossed_rectangle(a), ("AB", "BC", "CD", "DA", "AC", "BD"),
        names_visible="ABCDO", angles=marks(BAC=a), shared=True)
    return [
        question("connect_diagonal", "Find angle CAD.", found(CAD=90 - a),
                 ["Angle BAD is 90°, so 90° − %d° = %d°." % (a, 90 - a)],
                 fig),
        question("connect_diagonal",
                 ["The diagonals of a rectangle are equal in length and cut "
                  "each other in half.",
                  "Use this to explain why OA = OB."],
                 "OA is half of AC and OB is half of BD. AC = BD, so "
                 "OA = OB.",
                 ["Halves of equal lengths are equal."], fig),
        question("connect_diagonal", "Find angle ABO.", found(ABO=a),
                 ["OA = OB, so triangle AOB is isosceles and "
                  "ABO = BAO = %d°." % a], fig),
        question("connect_diagonal", "Find angles AOB and BOC.",
                 found(AOB=180 - 2 * a, BOC=2 * a),
                 ["Angles in triangle AOB: 180° − 2 × %d° = %d°."
                  % (a, 180 - 2 * a),
                  "Angles on the straight line AC: 180° − %d° = %d°."
                  % (180 - 2 * a, 2 * a)], fig),
    ]


def s13_backwards(rng):
    if rng is None:
        e1, e2, base3, above = 110, 126, 75, None
    else:
        e1 = rng.choice(tuple(v for v in range(102, 132) if v != 120))
        e2 = rng.choice(tuple(v for v in range(98, 142, 2) if v != 120))
        base3 = rng.choice((70, 72, 75, 78, 80))
        above = rng.choice((None,) + ABOVE_SIXTY)
    b1 = 180 - e1
    tri1 = triangle(180 - 2 * b1, b1, b1)
    tri1["D"] = shapes.extension(tri1["B"], tri1["C"], 5)
    b2 = e2 // 2
    tri2 = triangle(180 - e2, b2, b2)
    tri2["D"] = shapes.extension(tri2["B"], tri2["A"], 5)
    apex3 = 180 - 2 * base3
    size4 = 120 if above is None else 60 + above
    out4 = 180 - size4
    clue4 = ("twice" if above is None else "%d° more than" % above)
    work4 = ("2 × 60° = 120°" if above is None
             else "60° + %d° = %d°" % (above, size4))
    return [
        question("connect_reverse",
                 "AB = AC, and BC is extended to D. Find all three interior "
                 "angles of triangle ABC.",
                 found(ACB=b1, ABC=b1, BAC=180 - 2 * b1),
                 ["Angles on a straight line: ACB = 180° − %d° = %d°."
                  % (e1, b1),
                  "AB = AC, so ABC = ACB = %d°." % b1,
                  "180° − 2 × %d° = %d°." % (b1, 180 - 2 * b1)],
                 figure(tri1, ("AB", "AC", "BC", "CD"),
                        names_visible="ABCD", angles=marks(ACD=e1),
                        ticks=[{"edges": ["AB", "AC"]}])),
        question("connect_reverse",
                 "AB = AC, and BA is extended to D. Find x.",
                 "x = %d°." % b2,
                 ["Angles on a straight line: BAC = 180° − %d° = %d°."
                  % (e2, 180 - e2),
                  "AB = AC, so x = (180° − %d°) ÷ 2 = %d°."
                  % (180 - e2, b2)],
                 figure(tri2, ("AB", "AC", "BC", "AD"),
                        names_visible="ABCD",
                        angles=marks(CAD=e2, ABC="x", ACB="x"),
                        ticks=[{"edges": ["AB", "AC"]}])),
        question("connect_reverse",
                 ["Triangle ABC has AB = AC.",
                  "The exterior angle of a regular polygon is the same size "
                  "as angle BAC. How many sides does the polygon have?"],
                 "%d sides." % (360 // apex3),
                 ["Angles in a triangle: BAC = 180° − 2 × %d° = %d°."
                  % (base3, apex3),
                  "Exterior angles add up to 360°: 360° ÷ %d° = %d."
                  % (apex3, 360 // apex3)],
                 figure(triangle(apex3, base3, base3), ("AB", "AC", "BC"),
                        names_visible="ABC", angles=marks(ABC=base3),
                        ticks=[{"edges": ["AB", "AC"]}])),
        question("connect_reverse",
                 "Each interior angle of a regular polygon is %s the angle "
                 "in an equilateral triangle. How many sides does the "
                 "polygon have?" % clue4,
                 "%d sides." % (360 // out4),
                 ["Each angle in an equilateral triangle is 60°.",
                  "Interior angle: %s." % work4,
                  "Exterior angle: 180° − %d° = %d°, and 360° ÷ %d° = %d."
                  % (size4, out4, out4, 360 // out4)]),
    ]


# ---- Equations (Stages 14-15) -----------------------------------------

def equation_figures(link):
    """The four diagrams used by both equation stages."""
    p, c, q, d, x1, x2 = link["pair"]
    k, m, e, x3 = link["isosceles"]
    r, s, f, a, x4 = link["exterior"]
    first, second = algebraic(p, c), algebraic(q, d)

    b4 = s * x4 + f
    tri4 = triangle(a, b4, 180 - a - b4)
    tri4["D"] = shapes.extension(tri4["B"], tri4["C"], 5)
    return (
        transversal_figure(p * x1 + c, {"PMN": first, "SNM": second}),
        transversal_figure(q * x2 + d, {"QMN": first, "SNM": second},
                           gap=7.5, tail=1.2),
        figure(triangle(m * x3 + e, k * x3, k * x3), ("AB", "AC", "BC"),
               names_visible="ABC",
               angles=marks(ABC=algebraic(k, 0), ACB=algebraic(k, 0),
                            BAC=algebraic(m, e)),
               ticks=[{"edges": ["AB", "AC"]}]),
        figure(tri4, ("AB", "AC", "BC", "CD"), names_visible="ABCD",
               angles=marks(BAC=a, ABC=algebraic(s, f),
                            ACD=algebraic(r, 0))),
    )


def equations(link):
    """Each relationship as printed text, checked against its solution."""
    p, c, q, d, x1, x2 = link["pair"]
    k, m, e, x3 = link["isosceles"]
    r, s, f, a, x4 = link["exterior"]
    af.check_linear(source(p, c), source(q, d), x1)
    af.check_linear(source(p, c) + " + " + source(q, d), "180", x2)
    af.check_linear("%s + %s + %s" % (source(k, 0), source(k, 0),
                                      source(m, e)), "180", x3)
    af.check_linear(source(r, 0), "%d + %s" % (a, source(s, f)), x4)
    plus_d = ("+ %d" if d > 0 else "− %d") % abs(d)
    return (
        "%s = %s" % (expression(p, c), expression(q, d)),
        "%s + %s %s = 180" % (expression(p, c), expression(q, 0), plus_d),
        "%s + %s + %s = 180" % (expression(k, 0), expression(k, 0),
                                expression(m, e)),
        "%s = %d + %s" % (expression(r, 0), a, expression(s, f)),
    )


REASONS = (
    "Alternate angles are equal.",
    "Co-interior angles add up to 180°.",
    "The base angles are equal, and angles in a triangle add up to 180°.",
    "An exterior angle equals the two opposite interior angles added "
    "together.",
)


def s14_which_equation(rng, link):
    codes = plan.STAGES[13][1].split()
    return [
        question(code, "Write an equation for x.", text + ".", [reason], fig)
        for code, text, reason, fig in zip(
            codes, equations(link), REASONS, equation_figures(link))
    ]


def s15_solving(rng, link):
    p, c, q, d, x1, x2 = link["pair"]
    k, m, e, x3 = link["isosceles"]
    r, s, f, a, x4 = link["exterior"]
    text = equations(link)
    figs = equation_figures(link)
    same = p * x1 + c
    one, two = p * x2 + c, q * x2 + d
    base, apex = k * x3, m * x3 + e
    remote, out = s * x4 + f, r * x4
    note3 = (" The triangle is equilateral, which still has two equal "
             "sides." if base == apex else "")
    rows = (
        ("Find x and the size of both marked angles.",
         "x = %d. Both angles are %d°." % (x1, same),
         "%s = %d and %s = %d." % (expression(p, c), same,
                                   expression(q, d), same)),
        ("Find x and the size of both marked angles.",
         "x = %d. The angles are %d° and %d°." % (x2, one, two),
         "%d° + %d° = 180°." % (one, two)),
        ("Find x and all three angles of the triangle.",
         "x = %d. " % x3 + found(ABC=base, ACB=base, BAC=apex) + note3,
         "%d° + %d° + %d° = 180°." % (base, base, apex)),
        ("Find x, angle ABC and angle ACD.",
         "x = %d. " % x4 + found(ABC=remote, ACD=out),
         "%d° + %d° = %d°." % (a, remote, out)),
    )
    codes = plan.STAGES[14][1].split()
    return [
        question(code, prompt, result,
                 [REASONS[i], text[i] + ", so x = %d."
                  % (x1, x2, x3, x4)[i], "Check: " + check], figs[i])
        for i, (code, (prompt, result, check)) in enumerate(zip(codes, rows))
    ]


# ---- Proof and challenge (Stages 16-17) -------------------------------

def s16_without_numbers(rng):
    if rng is None:
        a1, a2, tri3, height = 62, 112, (55, 65), 7
    else:
        a1, a2 = rng.randint(48, 76), rng.randint(104, 126)
        tri3 = (rng.randint(42, 68), rng.randint(42, 68))
        need(tri3[0] != tri3[1])
        height = rng.choice((6, 7, 8))
    a3, b3 = tri3
    tri = triangle(a3, b3, 180 - a3 - b3)
    tri["D"] = shapes.extension(tri["B"], tri["C"], 5)
    halves = {"A": (0, height), "B": (-5, 0), "C": (5, 0), "D": (0, 0)}
    return [
        question("connect_proof",
                 "Two straight lines cross. Prove that a = c.",
                 "a + b = 180° and b + c = 180°, so a = 180° − b = c.",
                 ["a and b lie on a straight line, and so do b and c."],
                 figure(turned(crossing(a1), rng), ("AB", "CD"),
                        angles=marks(AOC="a", COB="b", BOD="c"))),
        question("connect_proof",
                 ["The two lines with arrows are parallel.",
                  "Use corresponding angles to prove that a + b = 180°."],
                 "The angle above a, on the same side, equals b "
                 "(corresponding angles). It makes a straight line with a, "
                 "so a + b = 180°.",
                 ["Corresponding angles are equal.",
                  "Angles on a straight line add up to 180°."],
                 transversal_figure(a2, {"QMN": "a", "SNM": "b"})),
        question("connect_proof",
                 "One side of the triangle has been extended. Prove that "
                 "d = a + b.",
                 "a + b + c = 180° and c + d = 180°, so d = 180° − c = "
                 "a + b.",
                 ["Angles in a triangle add up to 180°.",
                  "Angles on a straight line add up to 180°."],
                 figure(tri, ("AB", "AC", "BC", "CD"),
                        angles=marks(BAC="a", ABC="b", ACB="c", ACD="d"))),
        question("connect_proof",
                 ["AB = AC, and D is the midpoint of BC.",
                  "Prove that angle ABC = angle ACB."],
                 "AB = AC, BD = DC and AD is shared, so triangles ABD and "
                 "ACD are congruent (SSS). Matching angles ABC and ACB are "
                 "therefore equal.",
                 ["Three matching pairs of equal sides make the triangles "
                  "congruent."],
                 figure(halves,
                        ("AB", "AC", "BD", "DC",
                         segment("AD", role="construction")),
                        names_visible="ABCD",
                        ticks=[{"edges": ["AB", "AC"]},
                               {"edges": ["BD", "DC"], "count": 2}])),
    ]


def article(phrase):
    return ("an " if phrase[0] in "aeiou" else "a ") + phrase


def together(a, b):
    """'A square and a regular octagon' or 'Two squares'."""
    if a == b:
        return "Two " + SIDE_NAMES[a] + "s"
    text = article(SIDE_NAMES[a]) + " and " + article(SIDE_NAMES[b])
    return text[0].upper() + text[1:]


def s17_challenge(rng):
    if rng is None:
        n1, pair2, pair3, k = 8, (3, 6), (4, 8), 5
    else:
        n1 = rng.choice((5, 6, 8, 9))
        pair2 = rng.choice(NO_THIRD_POLYGON)
        pair3 = rng.choice(THIRD_POLYGON)
        k = rng.choice(tuple(FRACTIONS))
        need(set(pair2) != set(pair3))

    # The gap is chosen so that exactly 180° is left for the other polygon.
    in1 = interior(n1)
    gap = 180 - in1
    points1, edges1, outer1 = meeting((n1,))
    first, end = outer1[0]
    points1["Z"] = geo.polar((0, 0), 6, 180)
    fig1 = figure(points1, edges1 + ["OZ"], names_visible="O" + first,
                  angles=[angle(end + "OZ", deg(gap))])

    left2 = 360 - interior(pair2[0]) - interior(pair2[1])
    points2, edges2, _ = meeting(pair2)
    outside2 = 180 - left2
    if outside2 == 0:
        why2 = ("An angle of 180° is a straight line, so no polygon can "
                "have it.")
    else:
        why2 = ("Its exterior angle would be %d°, and 360° ÷ %d° is not a "
                "whole number." % (outside2, outside2))

    left3 = 360 - interior(pair3[0]) - interior(pair3[1])
    outside3 = 180 - left3
    sides3 = 360 // outside3
    points3, edges3, outer3 = meeting(pair3)
    space3 = outer3[1][1] + "O" + outer3[0][0]
    worked3 = None
    if sides3 <= 12:
        full, full_edges, _ = meeting(pair3 + (sides3,))
        worked3 = figure(full, full_edges, names_visible="O")

    out4 = 180 // (k + 1)
    pair4 = {"C": (0.0, 0.0), "A": (-5.0, 0.0), "D": (4.0, 0.0),
             "B": geo.polar((0, 0), 5, out4)}
    return [
        question("connect_challenge",
                 ["The diagram shows %s with one corner at O. There is a "
                  "gap of %d° beside it." % (article(SIDE_NAMES[n1]), gap),
                  "Could another regular polygon fill the rest of the space "
                  "around O, sharing the edge O%s? Explain." % first],
                 "No. Its interior angle would have to be 180°, which is a "
                 "straight line.",
                 ["Interior angle of the shape shown: 180° − 360° ÷ %d = "
                  "%d°." % (n1, in1),
                  "360° − %d° − %d° = 180°." % (in1, gap)], fig1),
        question("connect_challenge",
                 "%s meet at the point O. Could one more regular polygon "
                 "fill the space that is left around O? Explain."
                 % together(*pair2),
                 "No. The space left is %d°. " % left2 + why2,
                 ["360° − %d° − %d° = %d°."
                  % (interior(pair2[0]), interior(pair2[1]), left2)],
                 figure(points2, edges2, names_visible="O")),
        question("connect_challenge",
                 "%s meet at the point O. One more regular polygon fills "
                 "the angle marked x exactly. How many sides does it have?"
                 % together(*pair3),
                 "%d sides." % sides3,
                 ["360° − %d° − %d° = %d°."
                  % (interior(pair3[0]), interior(pair3[1]), left3),
                  "Exterior angle: 180° − %d° = %d°, and 360° ÷ %d° = %d."
                  % (left3, outside3, outside3, sides3)],
                 figure(points3, edges3, names_visible="O",
                        angles=[angle(space3, "x")]),
                 worked=worked3),
        question("connect_challenge",
                 "The diagram shows an interior angle i and an exterior "
                 "angle e of a regular polygon. e is %s of i. How many "
                 "sides does the polygon have?" % FRACTIONS[k],
                 "%d sides." % (360 // out4),
                 ["i = %de, and i + e = 180°." % k,
                  "%de = 180°, so e = %d°." % (k + 1, out4),
                  "360° ÷ %d° = %d." % (out4, 360 // out4)],
                 figure(pair4, ("AD", "CB"),
                        angles=marks(ACB="i", BCD="e"))),
    ]


# ---- Assembly ---------------------------------------------------------

def builders(seed):
    link = linked(seed)
    return (
        partial(s01_what_can_we_find, link=link), s02_is_it_enough,
        s03_which_fact, s04_line_through, s05_top_of_triangle,
        s06_between_lines, s07_lines_cross, s08_equal_lengths,
        s09_finding_a_route, s10_shared_line,
        partial(s11_inside_polygon, link=link), s12_diagonals,
        s13_backwards, partial(s14_which_equation, link=link),
        partial(s15_solving, link=link), s16_without_numbers, s17_challenge,
    )


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "angles.connected", builders(seed), plan.STAGES, seed,
        plan.expected_form, attempts=2000)
