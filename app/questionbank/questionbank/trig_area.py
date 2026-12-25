"""Area of any triangle v1: from a height to ½ab sin(C) and back again.

Role: generate · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_AREA.txt. Every builder takes rng: None returns the
authored Set A; a Random gives a fresh set that keeps each question's purpose.
Stages 2 and 3, stages 6, 7 and 9, and stages 14 and 15 share their triangles.
"""

from fractions import Fraction as F
from functools import partial
import math
from random import Random

from . import geometry_composite as shapes
from . import ladder_kit
from . import trig_area_plan as plan
from .geometry_figure import figure, segment
from .trig_connected_model import carried, clear, rounded
from .trig_vee import TURNS, Vee, need, openings


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

TRIPLES = ((12, 5, 13), (6, 8, 10), (8, 6, 10), (9, 12, 15), (12, 9, 15),
           (15, 8, 17), (8, 15, 17), (5, 12, 13), (12, 16, 20))
NAMES = ("Jo", "Sam", "Mia", "Kai", "Zoe", "Ben")


# ---- Writing questions ------------------------------------------------

def question(code, prompt, result, steps=(), fig=None, worked=None):
    lines = [prompt] if isinstance(prompt, str) else list(prompt)
    item = {"form": plan.form_id(code), "expression": lines[0],
            "prompt": lines, "result": result, "steps": list(steps)}
    if fig is not None:
        item["figure"] = fig
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def sin(degrees):
    return math.sin(math.radians(degrees))


def arcsin(value):
    return math.degrees(math.asin(value))


def look(rng):
    if rng is None:
        return {}
    return {"turn": rng.choice(TURNS), "flip": rng.random() < .5}


def number(value):
    """A length or area with no wasted zeros."""
    value = F(value)
    return (str(value.numerator) if value.denominator == 1
            else "%g" % float(value))


def decimal(value):
    """0.8 in full, or 0.7234… cut short."""
    return ("%g" % round(value, 4) if abs(value - round(value, 4)) < 1e-9
            else carried(value))


def cm2(value):
    return rounded(value) + " cm²"


def root(count, radicand):
    """12√3, or √3 when the count is 1."""
    return "%s√%d" % ("" if count == 1 else count, radicand)


# sin of an exact angle, as (whole-number share of a half, radicand)
EXACT = {30: (F(1, 2), 1), 45: (F(1, 2), 2), 60: (F(1, 2), 3), 90: (F(1), 1),
         120: (F(1, 2), 3), 135: (F(1, 2), 2), 150: (F(1, 2), 1)}
SINES = {30: "½", 45: "√2/2", 60: "√3/2", 90: "1", 120: "√3/2",
         135: "√2/2", 150: "½"}


def exact_product(amount, degrees):
    """amount × sin(degrees), as text."""
    share, radicand = EXACT[degrees]
    count = F(amount) * share
    need(count.denominator == 1)
    return str(count) if radicand == 1 else root(count, radicand)


def expression(p, q, degrees):
    return "½ × %s × %s × sin(%s°)" % (number(p), number(q), degrees)


# ---- From a height to a formula (1 to 4) ------------------------------

def raised(before, tall, after):
    """Triangle ABC on the base BC, with AD = tall and BD = before."""
    return Vee(before + after, math.hypot(before, tall),
               math.degrees(math.atan2(tall, before)), "CBA")


def s01_which_height(rng):
    if rng is None:
        one, two, wrong, last = (4, 5, 8), (12, 5, 13, 4), (6, 8, 10, 8), (
            6, 8, 10, 9)
        turn = {"turn": 150}
    else:
        one = rng.randint(4, 7), rng.randint(5, 9), rng.randint(5, 9)
        made = []
        for triple in rng.sample(TRIPLES, 3):
            made.append(triple + (rng.randint(4, 12),))
        two, wrong, last = made
        turn = {"turn": rng.choice((150, 35, -30, 205)),
                "flip": rng.random() < .5}
    pairs = [raised(one[0], one[1], one[2])] + [
        raised(bd, tall, far) for bd, tall, _, far in (two, wrong, last)]
    for pair, wanted in zip(pairs, (one[1],) + tuple(
            t[1] for t in (two, wrong, last))):
        need(pair.p * wanted % 2 == 0 and .3 <= wanted / pair.p <= 1.5
             and .2 <= pair.points["D"][0] / pair.p <= .8)
    bases = [pair.p for pair in pairs]
    area = lambda i, tall: "½ × %d × %d = %d" % (bases[i], tall,
                                               bases[i] * tall // 2)
    return [
        question("height", "BC = %d cm. Find the area of triangle ABC." %
                 bases[0], "%d cm²" % (bases[0] * one[1] // 2),
                 [area(0, one[1])], pairs[0].with_height(height=str(one[1]))),
        question("height", ["BC = %d cm. We want the area of triangle ABC."
                            % bases[1],
                            "Which length do you multiply BC by?"],
                 "AD = %d cm" % two[1],
                 ["AD is perpendicular to BC. AB slopes, and BD is only part "
                  "of BC."],
                 pairs[1].with_height(q=str(two[2]), height=str(two[1]),
                                      part=str(two[0]))),
        question("error", ["BC = %d cm. Leah writes ½ × %d × %d for the area."
                           % (bases[2], bases[2], wrong[2]),
                           "Explain her mistake and find the area."],
                 "AB slopes, so it is not the height. The area is %d cm²." % (
                     bases[2] * wrong[1] // 2),
                 ["The height is AD. " + area(2, wrong[1])],
                 pairs[2].with_height(q=str(wrong[2]), height=str(wrong[1]))),
        question("height", "BC = %d cm. Find the area of triangle ABC." %
                 bases[3], "%d cm²" % (bases[3] * last[1] // 2),
                 ["The height is AD, not AB. " + area(3, last[1])],
                 pairs[3].with_height(q=str(last[2]), height=str(last[1]),
                                      **turn)),
    ]


def heights(seed):
    """BC and two sloping sides with their angles, for stages 2 and 3."""
    if seed == 0:
        return 14, (10, 30), (12, 40)
    rng = Random("trigonometry.area.heights.%d" % seed)
    while True:
        base = rng.randrange(12, 30)
        one, two = (rng.randrange(8, 26, 2), 30), (
            rng.randint(8, 20), rng.randint(34, 62))
        try:
            for side, size in (one, two):
                foot = Vee(base, side, size, "CBA").legible().points["D"]
                need(.25 <= foot[0] / base <= .8)
            clear(base * two[0] * sin(two[1]) / 2)
            need(base * one[0] % 4 == 0)
            return base, one, two
        except ValueError:
            continue


def sloped(base, side, size, letters=False):
    return Vee(base, side, size, "CBA").with_height(
        q="𝑐" if letters else str(side),
        angle="B" if letters else "%d°" % size, reveal=True)


def s02_recover_height(link, rng):
    base, (side, size), (other, turn) = link
    fig = sloped(base, side, size)
    return [
        question("sine", "Is AD the opposite or the adjacent of angle ABC?",
                 "Opposite", ["AD does not touch the angle at B."], fig),
        question("sine", "Write an equation that links AD, %d and %d°." % (
            side, size), "sin(%d°) = AD/%d" % (size, side),
                 ["AD is the opposite and AB is the hypotenuse."], fig),
        question("sine", "Find AD.", "AD = %d cm" % (side // 2),
                 ["AD = %d × sin(%d°) = %d × ½ = %d" % (side, size, side,
                                                      side // 2)], fig),
        question("sine", "Write AD in terms of sin(%d°)." % turn,
                 "AD = %d × sin(%d°)" % (other, turn),
                 ["sin(%d°) = AD/%d" % (turn, other)],
                 sloped(base, other, turn)),
    ]


def s03_height_to_area(link, rng):
    base, (side, size), (other, turn) = link
    letters = sloped(base, other, turn, True)
    return [
        question("build", "BC = %d cm. Find AD. Then find the area of "
                 "triangle ABC." % base,
                 "AD = %d cm and the area is %d cm²" % (
                     side // 2, base * side // 4),
                 ["AD = %d × sin(%d°) = %d" % (side, size, side // 2),
                  "Area = ½ × %d × %d = %d" % (base, side // 2,
                                              base * side // 4)],
                 sloped(base, side, size)),
        question("build", ["BC = %d cm. Write AD in terms of sin(%d°)." % (
                    base, turn),
                    "Then write an expression for the area."],
                 "½ × %d × %d × sin(%d°)" % (base, other, turn),
                 ["AD = %d × sin(%d°)" % (other, turn),
                  "Area = ½ × base × height"], sloped(base, other, turn)),
        question("build", "BC = a and AB = c. Write AD in terms of c and "
                 "angle B.", "AD = c sin(B)", ["sin(B) = AD ÷ c"], letters),
        question("build", "This is the same triangle, with BC = a. Write a "
                 "formula for its area without using AD.", "½ac sin(B)",
                 ["Area = ½ × a × AD", "AD = c sin(B)"], letters),
    ]


def s04_beyond_right_angle(rng):
    base, arm = (12, 8) if rng is None else rng.choice(
        [(p, q) for p in range(6, 26, 2) for q in range(4, 20, 2)
         if .5 <= q / p <= 1.1])
    letters = dict(p=str(base), q=str(arm))
    sharp, right, blunt = (Vee(base, arm, d) for d in (60, 90, 120))
    height = root(arm // 2, 3)
    area = root(base * arm // 4, 3)
    return [
        question("obtuse", "Find the height CD and the area of triangle ABC.",
                 "CD = %s cm and the area is %s cm²" % (height, area),
                 ["CD = %d × sin(60°) = %d × √3/2 = %s" % (arm, arm, height),
                  "Area = ½ × %d × %s = %s" % (base, height, area)],
                 sharp.with_height(angle="60°", reveal=True, **letters)),
        question("obtuse", "The arm AC has turned to 90°. Find the height "
                 "and the area.",
                 "The height is %d cm and the area is %d cm²" % (
                     arm, base * arm // 2),
                 ["AC is now the height.",
                  "Area = ½ × %d × %d = %d" % (base, arm, base * arm // 2)],
                 right.draw(angle="90°", **letters)),
        question("obtuse", "Now angle BAC = 120°. BA is extended to D, so "
                 "that CD is the height. Find angle CAD.", "Angle CAD = 60°",
                 ["Angles on a straight line: 180° − 120° = 60°."],
                 blunt.with_height(angle="120°", **letters)),
        question("obtuse", ["Find the area of this triangle.",
                            "What do you notice about the first triangle in "
                            "this stage?"],
                 "%s cm². It is the same as the area at 60°." % area,
                 ["CD = %d × sin(60°) = %s, the same height as before." % (
                     arm, height),
                  "So sin(120°) = sin(60°)."],
                 blunt.with_height(angle="120°", **letters)),
    ]


# ---- Seeing the V (5 to 7) --------------------------------------------

def s05_included(rng):
    if rng is None:
        one, two, three, four = (7, 10, 50), (9, 7, 62), (8, 11, 75), (
            7, 10, 42)
        views = ({}, {"flip": True}, {"turn": 30}, {})
    else:
        one, two, three = [(rng.randint(6, 11), rng.randint(6, 11),
                            rng.randint(40, 115)) for _ in range(3)]
        four = rng.randint(5, 9), rng.randint(10, 14), rng.randint(36, 64)
        views = [look(rng) for _ in range(4)]
    first = Vee(*one, "BAC").legible()
    second = Vee(*two, "ABC").legible()
    third = Vee(*three, "PQR", "S").legible()
    # AB, AC and the angle at B, which the two sides do not enclose.
    side, far, size = four
    base = side * math.cos(math.radians(size)) + math.sqrt(
        far ** 2 - (side * sin(size)) ** 2)
    odd = Vee(base, side, size, "CBA").legible()
    # The wrong expression must not come close to the true area.
    need(abs(odd.area - side * far * sin(size) / 2) > 2)
    return [
        question("included", "Which angle is between the two coloured sides?",
                 "Angle BAC", ["AB and AC meet at A."],
                 first.draw(vee="arms", **views[0])),
        question("included", "Which angle is between the two coloured sides?",
                 "Angle ABC", ["BA and BC meet at B."],
                 second.draw(vee="arms", **views[1])),
        question("included", "Which angle is between PQ and QR?",
                 "Angle PQR", ["PQ and QR meet at Q."],
                 third.draw(**views[2]), third.draw(vee="arms", **views[2])),
        question("error", ["%s writes ½ × %d × %d × sin(%d°) for the area."
                           % (NAMES[0], side, far, size),
                           "Explain why this is wrong."],
                 "The %d° angle is at B. The angle between AB and AC is at "
                 "A." % size,
                 ["The two sides must meet at the angle you use."],
                 odd.draw(q=str(side), third=str(far), angle="%d°" % size,
                          **views[3])),
    ]


SHAPES = ("BAC", "PQR", "YXZ", "ABC")


def four_vees(seed):
    """The V examples shared by stages 6, 7 and 9."""
    if seed == 0:
        rows = ((7, 10, 42), (8, 12, 65), (5, 9, 113), (6, 11, 38))
        views = ({}, {}, {"flip": True}, {"turn": 180})
        return [(Vee(*row, name, "W"), view)
                for row, name, view in zip(rows, SHAPES, views)]
    rng, found = Random("trigonometry.area.vees.%d" % seed), []
    sizes = (range(32, 60), range(55, 85), range(100, 130), range(32, 80))
    for name, pool in zip(SHAPES, sizes):
        while True:
            try:
                even = name == "PQR"      # half of one arm is written there
                vee = Vee(rng.randint(5, 13), rng.randrange(6, 16, 2) if even
                          else rng.randint(5, 13), rng.choice(pool), name,
                          "W").legible()
                need(vee.p != vee.q)
                need(abs(vee.degrees - 45) > 3)    # sin and cos must differ
                clear(vee.area)
                break
            except ValueError:
                continue
        found.append((vee, look(rng)))
    return found


def labelled(vee, view, **more):
    """The V with both arms and its angle written on. view: turn, flip."""
    look_like = dict(view, **more)
    return vee.draw(p=str(vee.p), q=str(vee.q), angle="%d°" % vee.degrees,
                    **look_like)


def s06_expressions(link, rng):
    return [question(
        "expression", "Write an expression for the area.",
        expression(vee.p, vee.q, vee.degrees),
        ["The %d° angle is between %s and %s." % ((vee.degrees,)
                                                 + vee.arms)],
        labelled(vee, view), labelled(vee, dict(view, vee="hinge")))
        for vee, view in link]


def s07_checking(link, rng):
    """Two right and two wrong. A fresh set moves them around."""
    order = (0, 1, 2, 3) if rng is None else rng.sample(range(4), 4)
    rows = []
    for (vee, view), kind, name in zip(link, order, NAMES):
        p, q, d = vee.p, vee.q, vee.degrees
        whole = "%d × %d × sin(%d°)" % (p, q, d)
        if kind == 0:
            said, verdict = whole, "No. The ½ is missing: ½ × " + whole
            why = "Without the ½ it is twice the area."
        elif kind == 1:
            even = q if q % 2 == 0 else p
            other = p if even == q else q
            if even % 2:
                said = "%s × sin(%d°)" % (number(F(p * q, 2)), d)
                why = "½ × %d × %d = %s" % (p, q, number(F(p * q, 2)))
            else:
                said = "%d × %d × sin(%d°)" % (other, even // 2, d)
                why = "Half of %d is %d." % (even, even // 2)
            verdict = "Yes. " + why
        elif kind == 2:
            said = "½ × %d × %d × cos(%d°)" % (p, q, d)
            verdict = "No. It should be sin: ½ × " + whole
            why = "The height is opposite the angle, so it uses sine."
        else:
            half = number(F(p * q, 2))
            said = "%s × sin(%d°)" % (half, d)
            why = "½ × %d × %d = %s" % (p, q, half)
            verdict = "Yes. " + why
        rows.append(question("check", ["%s writes %s for the area." % (
            name, said), "Is this right? Correct it if not."],
                             verdict, [] if kind in (1, 3) else [why],
                             labelled(vee, view)))
    return rows


# ---- Calculating areas (8 to 10) --------------------------------------

def s08_exact(rng):
    p, q = (6, 8) if rng is None else rng.choice(
        [(a, b) for a in range(4, 13) for b in range(4, 13)
         if a * b % 4 == 0 and .5 <= a / b <= 1.6 and a != b])
    sizes = (30, 90, 45, 60) if rng is None else (
        rng.choice((30, 150)), 90, rng.choice((45, 135)),
        rng.choice((60, 120)))
    rows = []
    for size in sizes:
        vee = Vee(p, q, size).legible()
        found = exact_product(F(p * q, 2), size)
        rows.append(question(
            "exact", "Find the exact area.", found + " cm²",
            ["½ × %d × %d × sin(%d°) = %s × %s" % (
                p, q, size, number(F(p * q, 2)), SINES[size]),
             "= " + found], labelled(vee, look(rng))))
    return rows


def s09_calculator(link, rng):
    return [question(
        "calculate", "Find the area.", cm2(vee.area),
        ["%s = %s" % (expression(vee.p, vee.q, vee.degrees),
                      cm2(vee.area))], labelled(vee, view))
        for vee, view in link]


POLYGONS = {5: "pentagon", 6: "hexagon", 8: "octagon", 9: "nonagon",
            10: "decagon"}


def s10_problems(rng):
    if rng is None:
        garden, equal, paths, (sides, edge, arm) = (9, 14, 52), (11, 48), (
            15, 20, 35, 110), (5, 6, 9)
    else:
        garden = rng.randint(7, 18), rng.randint(7, 18), rng.randint(40, 125)
        equal = rng.randint(6, 18), rng.randint(35, 110)
        first = rng.randrange(15, 80, 5)
        paths = (rng.randint(8, 24), rng.randint(8, 24), first,
                 first + rng.randrange(45, 125, 5))
        sides, edge, arm = (rng.choice((5, 6, 8, 9, 10)), rng.randint(4, 9),
                            rng.randint(5, 12))
        need(edge != arm and garden[0] != garden[1] and paths[0] != paths[1])
    area = lambda p, q, d: clear(p * q * sin(d) / 2)
    turn = 360 // sides
    between = paths[3] - paths[2]
    bearing = "%03d°"

    # The polygon stands on AB, and AB is extended to P.
    corner = [(0.0, 0.0), (float(edge), 0.0)]
    heading = 0
    while len(corner) < sides:
        heading += turn
        x, y = corner[-1]
        corner.append((x + edge * math.cos(math.radians(heading)),
                       y + edge * math.sin(math.radians(heading))))
    letters = "ABCDEFGHIJ"[:sides]
    points = dict(zip(letters, corner))
    points["P"] = (edge + arm, 0)
    stand = figure(
        points, [a + b for a, b in zip(letters[1:], letters[2:] + "A")]
        + [segment("AB", label=str(edge), away="C"),
           segment("BP", label=str(arm), away="C"), segment("CP")],
        names_visible="ABCP", fills=[{"vertices": "BPC", "tone": "peach"}])
    return [
        question("applied", "A garden is a triangle. Two of its sides are "
                 "%d m and %d m, and the angle between them is %d°. Find the "
                 "area of the garden." % garden,
                 rounded(area(*garden)) + " m²",
                 ["%s = %s m²" % (expression(*garden),
                                  rounded(area(*garden)))], None,
                 labelled(Vee(*garden), {}, names=False)),
        question("applied", "An isosceles triangle has two sides of %d cm. "
                 "The angle between them is %d°. Find its area." % equal,
                 cm2(area(equal[0], *equal)),
                 ["%s = %s" % (expression(equal[0], *equal),
                               cm2(area(equal[0], *equal)))], None,
                 labelled(Vee(equal[0], *equal), {}, names=False)),
        question("applied",
                 ["Two straight paths leave a tree. One goes %d m on a "
                  "bearing of %s. The other goes %d m on a bearing of %s." % (
                      paths[0], bearing % paths[2], paths[1],
                      bearing % paths[3]),
                  "Find the area of the triangle made by the tree and the "
                  "ends of the paths."],
                 rounded(area(paths[0], paths[1], between)) + " m²",
                 ["Angle between the paths: %d° − %d° = %d°" % (
                     paths[3], paths[2], between),
                  "%s = %s m²" % (expression(paths[0], paths[1], between),
                                  rounded(area(paths[0], paths[1],
                                               between)))]),
        question("applied",
                 ["The large shape is a regular %s with sides of %d cm. ABP "
                  "is a straight line and BP = %d cm." % (
                      POLYGONS[sides], edge, arm),
                  "Find the area of triangle BPC."],
                 cm2(area(edge, arm, turn)),
                 ["Angle PBC is an exterior angle: 360° ÷ %d = %d°" % (
                     sides, turn),
                  "%s = %s" % (expression(edge, arm, turn),
                               cm2(area(edge, arm, turn)))], stand),
    ]


# ---- Opening and closing the V (11 and 12) ----------------------------

def s11_opening(rng):
    p, q = (8, 6) if rng is None else rng.choice(
        [(a, b) for a in range(6, 21) for b in range(4, 19)
         if a * b % 4 == 0 and .55 <= b / a <= .95])
    full = p * q // 2
    half, surd = exact_product(F(p * q, 2), 30), exact_product(
        F(p * q, 2), 60)
    pair = lambda *sizes: openings([Vee(p, q, d) for d in sizes],
                                   str(p), str(q))
    return [
        question("opening", ["The angle opens from 30° to 60°.",
                             "Find both areas. Which triangle is larger?"],
                 "%s cm² and %s cm². The triangle at 60° is larger." % (
                     half, surd),
                 ["½ × %d × %d × sin(30°) = %s" % (p, q, half),
                  "½ × %d × %d × sin(60°) = %s" % (p, q, surd)],
                 pair(30, 60)),
        question("opening", "The angle opens to 90°. Find the area.",
                 "%d cm²" % full,
                 ["sin(90°) = 1, so the area is ½ × %d × %d = %d" % (
                     p, q, full)], labelled(Vee(p, q, 90), {})),
        question("opening", ["The angle opens from 60° to 120°.",
                             "Compare the two areas."],
                 "They are equal. Both are %s cm²." % surd,
                 ["sin(120°) = sin(60°), so the heights are equal."],
                 pair(60, 120)),
        question("opening", ["%s says the area always goes up when the angle "
                             "goes up." % NAMES[4],
                             "Give two angles that show this is wrong."],
                 "For example, 90° gives %d cm² but 150° gives %s cm²." % (
                     full, half),
                 ["After 90° the height gets smaller again."],
                 pair(90, 150)),
    ]


def s12_largest(rng):
    if rng is None:
        (p, q), (a, b), (c, d), claim = (6, 8), (12, 15), (5, 9), 25
    else:
        p, q, a, b, c, d = (rng.randint(4, 16) for _ in range(6))
        need(p * q % 2 == a * b % 2 == 0 and p != q and a != b and c != d
             and len({(p, q), (a, b), (c, d)}) == 3 and p < 1.8 * q
             and q < 1.8 * p)
        claim = c * d // 2 + rng.randint(1, 4)
    return [
        question("largest", "An arm of %d cm can open to any angle. Explain "
                 "why the height is never more than %d cm." % (q, q),
                 "The height is one of the shorter sides of a right-angled "
                 "triangle, and the arm is its hypotenuse. They are equal "
                 "only at 90°.",
                 ["Height = %d × sin(angle), and sine is never more than 1."
                  % q],
                 Vee(p, q, 55).with_height(p=str(p), q=str(q),
                                       name_foot=False)),
        question("largest", "Two sides of a triangle are %d cm and %d cm. "
                 "What is its largest possible area?" % (p, q),
                 "%d cm², when the angle is 90°" % (p * q // 2),
                 ["½ × %d × %d × 1 = %d" % (p, q, p * q // 2)]),
        question("largest", "Two sides of a triangle are %d cm and %d cm. "
                 "What is its largest possible area?" % (a, b),
                 "%d cm², when the angle is 90°" % (a * b // 2),
                 ["½ × %d × %d × 1 = %d" % (a, b, a * b // 2)]),
        question("largest", "%s says a triangle with sides of %d cm and %d "
                 "cm can have an area of %d cm². Is this possible? Explain "
                 "how you know." % (NAMES[5], c, d, claim),
                 "No. The largest possible area is %s cm²." % number(
                     F(c * d, 2)),
                 ["½ × %d × %d = %s, and sine is never more than 1." % (
                     c, d, number(F(c * d, 2)))]),
    ]


# ---- Working backwards (13 to 16) -------------------------------------

def s13_length(rng):
    if rng is None:
        arm, x, (area, side, size) = 8, 6, (45, 12, 52)
    else:
        arm, x = rng.choice((4, 6, 8, 10, 12, 14, 16)), rng.randint(3, 16)
        area, side, size = (rng.randint(20, 60), rng.randint(7, 15),
                            rng.randint(35, 125))
        need(size != 90 and arm != x)
    full, half = arm * x // 2, arm * x // 4
    need(arm * x % 4 == 0)
    found = clear(2 * area / (side * sin(size)))
    need(.5 <= found / side <= 1.8 and .5 <= x / arm <= 1.9)
    drawn = lambda p, q, d: Vee(p, q, d).legible().draw(p="x", q=str(q),
                                              angle="%d°" % d, names=False)
    return [
        question("length", "%d = ½ × %d × x. Find x." % (full, arm),
                 "x = %d" % x, ["%d = %d × x" % (full, arm // 2)]),
        question("length", "%d = ½ × %d × x × ½. Find x." % (half, arm),
                 "x = %d" % x, ["%d = %s × x" % (half, number(F(arm, 4)))]),
        question("length", "The area of the triangle is %d cm². Find x." %
                 half, "x = %d cm" % x,
                 ["%d = ½ × %d × x × sin(30°)" % (half, arm),
                  "%d = %s × x" % (half, number(F(arm, 4)))], drawn(x, arm, 30)),
        question("length", "The area of the triangle is %d cm². Find x to 1 "
                 "decimal place." % area, "x = %s cm" % rounded(found),
                 ["%d = ½ × %d × x × sin(%d°)" % (area, side, size),
                  "x = %d ÷ (%d × sin(%d°)) = %s" % (
                      2 * area, side, size, rounded(found))],
                 drawn(found, side, size)),
    ]


def back_arms(seed):
    """Arms whose areas give sines of ½, ¾, 1 and 5/4 (stages 14 and 15)."""
    if seed == 0:
        return 8, 6
    return Random("trigonometry.area.back.%d" % seed).choice(
        [(a, b) for a in range(4, 21) for b in range(4, 21)
         if a * b % 8 == 0 and .5 <= b / a <= .95])


def s14_find_sine(link, rng):
    p, q = link
    full = p * q // 2
    rows = []
    for index, share in enumerate((F(1, 2), F(1), F(3, 4), F(5, 4))):
        area = full * share
        steps = ["%d = ½ × %d × %d × sin(x)" % (area, p, q),
                 "%d = %d × sin(x)" % (area, full)]
        if index < 3:
            size = arcsin(float(share))
            vee = Vee(p, q, size)
            fig = vee.draw(p=str(p), q=str(q), angle="x", names=False)
            rows.append(question(
                "find_sine", "The area of the triangle is %d cm². Find "
                "sin(x)." % area, "sin(x) = %s" % share, steps,
                fig if share != 1 else None))
        else:
            rows.append(question(
                "find_sine", "Two sides of a triangle are %d cm and %d cm. x "
                "is the angle between them. The area is said to be %d cm². "
                "Find sin(x). What does this tell you?" % (p, q, area),
                "sin(x) = %s. This is more than 1, so there is no such "
                "triangle." % share, steps))
    return rows


def s15_find_angle(link, rng):
    p, q = link
    full = p * q // 2
    said = "Two sides of a triangle are %d cm and %d cm. The area is %d " \
        "cm². " % (p, q, full // 2)
    steps = ["%d = %d × sin(x), so sin(x) = ½" % (full // 2, full)]
    return [
        question("find_angle", said + "The angle x between the two sides is "
                 "acute. Find x.", "x = 30°", steps, None,
                 labelled(Vee(p, q, 30), {}, names=False)),
        question("find_angle", said + "The angle x between the two sides is "
                 "obtuse. Find x.", "x = 150°",
                 steps + ["180° − 30° = 150° has the same sine."], None,
                 labelled(Vee(p, q, 150), {}, names=False)),
        question("find_angle", said + "Find both possible sizes of the angle "
                 "x between them.", "x = 30° or x = 150°",
                 steps + ["Both triangles have the same height."], None,
                 openings([Vee(p, q, 30), Vee(p, q, 150)], str(p),
                          str(q))),
        question("find_angle", "Two sides of a triangle are %d cm and %d cm. "
                 "The area is %d cm². %s looks for two possible angles. "
                 "Explain why there is only one." % (p, q, full, NAMES[2]),
                 "sin(x) = 1, so x = 90°. 180° − 90° is also 90°.",
                 ["%d = %d × sin(x)" % (full, full)]),
    ]


def s16_backwards(rng):
    if rng is None:
        two, one, none, last = (9, 10, 36), (12, 7, 42), (8, 11, 50), (
            8, 125, 18)
        order = (0, 1, 2, 3)
    else:
        a, b, c, d, e, f = (rng.randint(5, 15) for _ in range(6))
        need(c * d % 2 == 0 and a != b and c != d and e != f)
        two = a, b, round(a * b / 2 * rng.uniform(.5, .92))
        one = c, d, c * d // 2
        none = e, f, e * f // 2 + rng.randint(2, 8)
        last = rng.randint(6, 14), rng.randint(100, 140), rng.randint(15, 45)
        order = rng.sample(range(4), 4)
    share = 2 * two[2] / (two[0] * two[1])
    need(.4 < share < .96)
    acute = clear(arcsin(share))
    found = clear(2 * last[2] / (last[0] * sin(last[1])))
    need(3 <= found <= 25)
    said = lambda row: "Two sides of a triangle are %d cm and %d cm. The " \
        "area is %d cm². Find every possible size of the angle between the " \
        "two sides." % row
    sine = lambda row: "sin(x) = %d ÷ %s" % (row[2], number(
        F(row[0] * row[1], 2)))
    rows = [
        question("backwards", said(two), "%s° or %s°" % (
            rounded(acute), rounded(180 - acute)),
            [sine(two) + " = %s" % decimal(share),
             "x = %s°, or 180° − %s° = %s°" % (
                 rounded(acute), rounded(acute), rounded(180 - acute))]),
        question("backwards", said(one), "90°", [sine(one) + " = 1"]),
        question("backwards", said(none), "No triangle is possible.",
                 [sine(none) + ", which is more than 1.",
                  "The largest possible area is %s cm²." % number(
                      F(none[0] * none[1], 2))]),
        question("backwards", "The area of a triangle is %d cm². One side is "
                 "%d cm. It makes an angle of %d° with a second side. Find "
                 "the length of the second side." % (last[2], last[0],
                                                   last[1]),
                 rounded(found) + " cm",
                 ["%d = ½ × %d × x × sin(%d°)" % (last[2], last[0], last[1]),
                  "x = %d ÷ (%d × sin(%d°)) = %s" % (
                      2 * last[2], last[0], last[1], rounded(found))]),
    ]
    return [rows[index] for index in order]


# ---- Shapes made of triangles (17 and 18) -----------------------------

def s17_parallelogram(rng):
    if rng is None:
        p, q, size = 12, 7, 55
    else:
        p, q, size = (rng.randint(9, 18), rng.randint(6, 12),
                      rng.randint(42, 72))
        need(p > q)
    points = Vee(p, q, size, "BAD", "X").points
    del points["X"]
    points["C"] = (points["B"][0] + points["D"][0], points["D"][1])
    view = look(rng)

    def fig(diagonal, fills=()):
        rows = [segment("AB", label=str(p), away="C"), segment("BC"),
                segment("CD"), segment("DA", label=str(q), away="C")]
        if diagonal:
            rows.append(segment("BD", "construction"))
        return figure(
            shapes.transform(points, view.get("turn", 0),
                             view.get("flip", False)), rows,
            names_visible="ABCD", fills=fills, parallels=[
                {"edges": ["AB", "DC"]}, {"edges": ["AD", "BC"], "count": 2}],
            angles=[{"vertices": "BAD", "label": "%d°" % size}])

    half = clear(p * q * sin(size) / 2)
    whole = clear(2 * half)
    cut = fig(True)
    return [
        question("parallelogram", "Find the area of triangle ABD.",
                 cm2(half), ["%s = %s" % (expression(p, q, size),
                                          cm2(half))], cut,
                 fig(True, [{"vertices": "ABD", "tone": "green"}])),
        question("parallelogram", "Explain why triangle BCD has the same "
                 "area as triangle ABD.",
                 "BC = AD, CD = AB and both triangles have the side BD. So "
                 "the triangles are congruent.",
                 ["The three sides of one match the three sides of the "
                  "other."], cut),
        question("parallelogram", "Find the area of the parallelogram.",
                 cm2(whole),
                 ["Two triangles: 2 × ½ × %d × %d × sin(%d°)" % (p, q, size),
                  "= %d × %d × sin(%d°) = %s" % (p, q, size, cm2(whole))],
                 fig(False)),
        question("parallelogram", ["%s uses angle ABC, not angle BAD, "
                                   "and writes "
                                   "%d × %d × sin(%d°)." % (
                                       NAMES[3], p, q, 180 - size),
                                   "Explain why this gives the same area."],
                 "Angles BAD and ABC add up to 180°, so their sines are "
                 "equal.",
                 ["sin(%d°) = sin(%d°)" % (180 - size, size)], fig(False)),
    ]


def s18_quadrilateral(rng):
    if rng is None:
        ac, (ab, one), (ad, two) = 12, (8, 40), (9, 65)
    else:
        ac = rng.randint(10, 16)
        ab, one = rng.randint(6, 12), rng.randint(32, 62)
        ad, two = rng.randint(6, 12), rng.randint(32, 66)
        need(ab != ad and one != two)
    down, up = math.radians(-one), math.radians(two)
    points = {"A": (0, 0), "C": (ac, 0),
              "B": (ab * math.cos(down), ab * math.sin(down)),
              "D": (ad * math.cos(up), ad * math.sin(up))}
    # Convex: B and D stay clear of A's side and of C.
    need(points["B"][0] < .85 * ac and points["D"][0] < .85 * ac)
    first, second = clear(ab * ac * sin(one) / 2), clear(
        ad * ac * sin(two) / 2)
    clear(first + second)
    view = look(rng)

    both = ({"vertices": "ABC", "tone": "green"},
            {"vertices": "ACD", "tone": "peach"})

    def fig(fills=both, vee=False):
        return figure(
            shapes.transform(points, view.get("turn", 0),
                             view.get("flip", False)),
            [segment("AB", label=str(ab), away="C"), segment("BC"),
             segment("CD"), segment("DA", label=str(ad), away="C"),
             segment("AC", "highlight" if vee else "boundary", str(ac),
                     "B")],
            names_visible="ABCD", fills=fills,
            angles=[{"vertices": "BAC", "label": "%d°" % one},
                    {"vertices": "CAD", "label": "%d°" % two}])

    return [
        question("quadrilateral", "Name two angles that each have AC as one "
                 "of their arms, and whose sizes you know.",
                 "Angles BAC and CAD", ["Each one is a V that shares AC."],
                 fig(), fig(vee=True)),
        question("quadrilateral", "Find the area of triangle ABC.",
                 cm2(first), ["%s = %s" % (expression(ab, ac, one),
                                           cm2(first))], fig(),
                 fig(both[:1])),
        question("quadrilateral", "Find the area of triangle ACD.",
                 cm2(second), ["%s = %s" % (expression(ad, ac, two),
                                            cm2(second))], fig(),
                 fig(both[1:])),
        question("quadrilateral", "Find the area of ABCD.",
                 cm2(first + second),
                 ["%s + %s = %s" % (carried(first), carried(second),
                                    cm2(first + second)),
                  "Add the full calculator values, then round."], fig(),
                 fig(both)),
    ]


# ---- Review and challenge (19 and 20) ---------------------------------

def s19_review(rng):
    if rng is None:
        one, two, three, (a, b, claim) = (13, 9, 72), (10, 46, 35), (
            12, 10, 45), (8, 11, 92)
    else:
        one = rng.randint(7, 16), rng.randint(7, 16), rng.randint(35, 130)
        two = rng.randint(7, 15), rng.randint(35, 125), rng.randint(20, 55)
        c, d = rng.randint(7, 15), rng.randint(7, 15)
        three = c, d, round(c * d / 2 * rng.uniform(.5, .92))
        a, b = rng.randint(5, 14), rng.randint(5, 14)
        claim = a * b + rng.randint(-6, 8)
        need(one[0] != one[1] and c != d and a != b and claim != a * b)
    area = clear(one[0] * one[1] * sin(one[2]) / 2)
    side = clear(2 * two[2] / (two[0] * sin(two[1])))
    share = 2 * three[2] / (three[0] * three[1])
    need(.4 < share < .96 and 3 <= side <= 25)
    acute = clear(arcsin(share))
    possible = claim <= a * b
    return [
        question("review", "Find the area of the triangle.", cm2(area),
                 ["%s = %s" % (expression(*one), cm2(area))],
                 labelled(Vee(*one).legible(), look(rng))),
        question("review", "The area of a triangle is %d cm². One side is %d "
                 "cm, and it makes an angle of %d° with a second side. Find "
                 "the length of the second side." % (two[2], two[0], two[1]),
                 rounded(side) + " cm",
                 ["%d = ½ × %d × x × sin(%d°)" % (two[2], two[0], two[1]),
                  "x = %s" % rounded(side)]),
        question("review", "Two sides of a triangle are %d cm and %d cm. The "
                 "area is %d cm². Find both possible sizes of the angle "
                 "between the two sides." % three,
                 "%s° or %s°" % (rounded(acute), rounded(180 - acute)),
                 ["sin(x) = %d ÷ %s = %s" % (three[2], number(
                     F(three[0] * three[1], 2)), decimal(share))]),
        question("review", "Two sides of a parallelogram that meet are %d cm "
                 "and %d cm. %s says its area is %d cm². Is this possible? "
                 "Explain how you know." % (a, b, NAMES[1], claim),
                 ("Yes. The largest possible area is %d cm²." if possible
                  else "No. The largest possible area is %d cm².") % (a * b),
                 ["Area = %d × %d × sin(angle), and sine is never more than "
                  "1." % (a, b)]),
    ]


def s20_challenge(rng):
    p, q = (8, 6) if rng is None else rng.choice(
        [(a, b) for a in range(4, 19) for b in range(4, 19)
         if a * b % 4 == 0 and .5 <= b / a <= .95])
    area, squares = p * q // 4, p * p + q * q
    both = openings([Vee(p, q, 30), Vee(p, q, 150)], str(p), str(q))
    return [
        question("challenge", "Two sides of a triangle are %d cm and %d cm. "
                 "Its area is %d cm². Find both possible angles between the "
                 "two sides." % (p, q, area), "30° and 150°",
                 ["%d = %d × sin(x), so sin(x) = ½" % (area, p * q // 2)],
                 None, both),
        question("challenge", ["The arms of a triangle are %d cm and %d cm. "
                               "The angle between them can be 30° or 150°." %
                               (p, q),
                               "Use the cosine rule to find both possible "
                               "third sides exactly."],
                 "√(%d − %d√3) cm and √(%d + %d√3) cm" % (
                     squares, p * q, squares, p * q),
                 ["%d² + %d² = %d" % (p, q, squares),
                  "2 × %d × %d × cos(30°) = %d√3" % (p, q, p * q),
                  "cos(150°) = −cos(30°), so the second one adds."], None,
                 both),
        question("challenge", "These two triangles have the same area. Explain why "
                 "they have different perimeters.",
                 "They have the same base and the same height, so their "
                 "areas are equal. Their third sides, BC, are different "
                 "lengths.",
                 ["AB and AC do not change, so only BC does."], both),
        question("challenge", ["Two triangles both have sides of length a "
                               "and b. In one, the angle between them is x. "
                               "In the other it is 180° − x.",
                               "Prove that their areas are equal."],
                 "The areas are ½ab sin(x) and ½ab sin(180° − x). "
                 "sin(180° − x) = sin(x), so they are equal.",
                 ["When x = 90° the two triangles are the same."],
                 Vee(p, q, 40 if rng is None else rng.randint(32, 62)).draw(
                     p="𝑎", q="𝑏", angle="x", names=False)),
    ]


# ---- Assembly ---------------------------------------------------------

# Stages that share data drawn once per seed.
LINKS = {
    s02_recover_height: heights, s03_height_to_area: heights,
    s06_expressions: four_vees, s07_checking: four_vees,
    s09_calculator: four_vees,
    s14_find_sine: back_arms, s15_find_angle: back_arms,
}
BUILDERS = (
    s01_which_height, s02_recover_height, s03_height_to_area,
    s04_beyond_right_angle, s05_included, s06_expressions, s07_checking,
    s08_exact, s09_calculator, s10_problems, s11_opening, s12_largest,
    s13_length, s14_find_sine, s15_find_angle, s16_backwards,
    s17_parallelogram, s18_quadrilateral, s19_review, s20_challenge)


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")
    made = {maker: maker(seed) for maker in set(LINKS.values())}
    builders = [partial(build, made[LINKS[build]]) if build in LINKS
                else build for build in BUILDERS]
    yield from ladder_kit.vary(
        KEY, builders, plan.STAGES, seed, plan.expected_form, attempts=600)
