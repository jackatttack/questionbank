"""Connected right triangles v1: one length carried between two triangles.

Role: generate · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_RIGHT_CONNECTED.txt. Every builder takes rng: None returns
the authored Set A; a Random gives a fresh set that keeps each question's
purpose. Stages 1 to 6 share four situations, drawn once per seed. Stages 8
and 9 share two more.
"""

from functools import partial
import math
from random import Random

from . import geometry_composite as shapes
from . import ladder_kit
from . import trig_connected_plan as plan
from .geometry_figure import figure, segment
from .pythagoras import POOL, cuboid, pyramid
from .trig_connected_model import (
    FUNCTIONS, INVERSES, LETTERS, TURNS, Pair, carried, clear, equation, need,
    rename, role, rounded, solve, solve_angle)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

BOTH = (("ABD", "green"), ("ADC", "peach"))
FIRST = (("ABD", "green"),)

sin, cos, tan = (FUNCTIONS[name] for name in ("sin", "cos", "tan"))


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


def look(rng):
    """How one drawing is turned."""
    if rng is None:
        return {}
    return {"turn": rng.choice(TURNS), "flip": rng.random() < .5}


def cm(value):
    return rounded(value) + " cm"


def deg(value):
    return rounded(value) + "°"


# ---- The four situations (stages 1 to 6) ------------------------------

# known side, its angle, the other angle, the side to find
KINDS = (("BD", "ABD", "DAC", "DC"), ("AB", "ABD", "ACD", "DC"),
         ("BD", "BAD", "DAC", "AC"), ("AB", "BAD", "ACD", "AC"))
SET_A = ((8, 35, 40), (12, 50, 30), (10, 28, 37), (15, 42, 55))
SET_A_LOOK = ({}, {}, {"flip": True}, {"turn": 25})


class Situation:
    def __init__(self, kind, numbers, letters="ABCD", view=None):
        self.side, self.first, self.second, self.target = kind
        self.length, self.one, self.two = numbers
        self.letters, self.view = letters, view or {}
        self.height, self.find_height = solve(
            self.first, self.one, self.side, self.length, "AD", "h")
        self.answer, self.find_target = solve(
            self.second, self.two, "AD", self.height, self.target, "x", True)
        bd = (self.length if self.side == "BD"
              else math.sqrt(self.length ** 2 - self.height ** 2))
        dc = (self.answer if self.target == "DC"
              else math.sqrt(self.answer ** 2 - self.height ** 2))
        self.pair = Pair(bd, self.height, dc)

    def draw(self, target=True, **options):
        """The givens, with x on the side to find and h on the height."""
        sides = {self.side: str(self.length)}
        angles = {self.first: "%d°" % self.one, self.second: "%d°" % self.two}
        if target:
            sides[self.target] = "x"
        if options.pop("h", False):
            sides["AD"] = "h"
        return self.pair.draw(sides, angles, **dict(self.view, **options))

    def named(self, item):
        return rename(item, self.letters)


def situations(seed):
    if seed == 0:
        return [Situation(kind, numbers, view=view) for kind, numbers, view
                in zip(KINDS, SET_A, SET_A_LOOK)]
    rng = Random("trigonometry.connected.situations.%d" % seed)
    letters = rng.sample(LETTERS, 4)
    found = []
    for kind, names in zip(KINDS, letters):
        while True:
            try:
                made = Situation(kind, (rng.randint(6, 18),
                                        rng.randint(25, 62),
                                        rng.randint(25, 62)),
                                 names, look(rng))
                need(made.one != made.two)
                made.pair.legible("ABD", "BAD", "ACD", "DAC")
                clear(made.answer)
                break
            except ValueError:
                continue
        found.append(made)
    return found


def s01_connection(link, rng):
    blank = lambda i, **o: link[i].pair.draw(**dict(link[i].view, **o))
    rows = [
        question("shared", "Which side is in both of the smaller triangles?",
                 "AD", ["The shaded triangle is ABD. The other one is ADC.",
                        "AD is a side of both."], blank(0, fills=FIRST)),
        question("shared", "Name the two right-angled triangles that have AD "
                 "as a side.", "ABD and ADC",
                 ["Each has a right angle at D."],
                 blank(1, height="highlight")),
        question("shared", "Name the two smaller right-angled triangles and "
                 "the side they share.", "ABD and ADC share AD",
                 ["The right angles are at D."], blank(2)),
        question("error", ["Sam says BC is a side of both smaller triangles.",
                           "Explain Sam's mistake."],
                 "BC is split at D. BD is in one triangle and DC is in the "
                 "other. The side in both is AD.", [], blank(3)),
    ]
    return [case.named(row) for case, row in zip(link, rows)]


def s02_two_names(link, rng):
    rows = []
    for index, (case, angles) in enumerate(zip(link, (
            ("ABD", "DAC"), ("ABD", "ACD"), ("BAD", "DAC"),
            ("BAD", "ACD")))):
        names = [role(angle, "AD") for angle in angles]
        rows.append(case.named(question(
            "roles",
            ["What is AD called for angle p?", "What is AD called for angle q?"],
            "p: %s, q: %s" % tuple(names),
            ["Angle %s is in triangle %s." % (letter, "ABD" if "B" in angle
                                              else "ADC")
             for letter, angle in zip("pq", angles)],
            case.pair.draw(angles=dict(zip(angles, "pq")), height="highlight",
                           fills=BOTH if index < 2 else (), **case.view))))
    return rows


def s03_which_first(link, rng):
    rows = []
    for index, case in enumerate(link):
        known = "%s and angle %s" % (case.side, case.first)
        if index < 3:
            row = question(
                "first", ["We want to find x.",
                          "Which triangle do you use first, and which length "
                          "does it give you?"],
                "Triangle ABD first. It gives AD.",
                ["We know %s, so triangle ABD can be solved." % known,
                 "Triangle ADC has no known length yet."], case.draw())
        else:
            row = question(
                "error", ["We want to find x. Zoe starts with triangle ADC "
                          "because x is in it.",
                          "Explain why this does not work yet."],
                "Triangle ADC has no known length. Use triangle ABD to find "
                "AD first.", ["We know %s." % known], case.draw())
        rows.append(case.named(row))
    return rows


def s04_first_equation(link, rng):
    return [case.named(question(
        "first_equation", "Write an equation for h.",
        equation(case.first, case.one, case.side, "AD",
                 {case.side: str(case.length), "AD": "h"}),
        ["For angle %s, h is the %s and %d is the %s." % (
            case.first, role(case.first, "AD"), case.length,
            role(case.first, case.side))],
        case.draw(False, h=True, fills=FIRST if index < 2 else ())))
        for index, case in enumerate(link)]


def s05_pass_on(link, rng):
    return [case.named(question(
        "pass_on", ["Find h.", "Write an equation for x that uses h."],
        "h = %s and %s" % (cm(case.height), equation(
            case.second, case.two, "AD", case.target,
            {"AD": "h", case.target: "x"})),
        [equation(case.first, case.one, case.side, "AD",
                  {case.side: str(case.length), "AD": "h"}),
         case.find_height,
         "h is also a side of triangle ADC. There it is the %s." % role(
             case.second, "AD")],
        case.draw(h=True), case.draw(h=True, fills=BOTH)))
        for case in link]


def s06_two_steps(link, rng):
    return [case.named(question(
        "two_steps", "Find x.", "x = " + cm(case.answer),
        ["Triangle ABD: " + case.find_height,
         "Triangle ADC: " + case.find_target],
        case.draw(), case.draw(h=True, fills=BOTH)))
        for case in link]


# ---- Angles, and Pythagoras beside trigonometry (7 to 9) --------------

def letters_for(rng, count=4):
    return ["ABCD"] * count if rng is None else rng.sample(LETTERS, count)


def height_pair(side, length, angle, degrees, far, far_length):
    """The figure from ABD's givens and one length of triangle ADC."""
    height, line = solve(angle, degrees, side, length, "AD")
    bd = length if side == "BD" else math.sqrt(length ** 2 - height ** 2)
    need(far == "DC" or far_length > height * 1.06)
    dc = (far_length if far == "DC"
          else math.sqrt(far_length ** 2 - height ** 2))
    return Pair(bd, height, dc), height, line


def draw_number(rng, low, high):
    return rng.randint(low, high)


def s07_find_angle(rng):
    if rng is None:
        data = ((6, 40, 8), (14, 32, 5), (12, 50, 15), (9, 35, 11))
    else:
        data = [(rng.randint(6, 16), rng.randint(28, 58), rng.randint(5, 18))
                for _ in range(4)]
    layout = (("BD", "ABD", "DC", "ACD"), ("AB", "ABD", "DC", "ACD"),
              ("AB", "BAD", "AC", "DAC"), ("BD", "ABD", "AC", "ACD"))
    rows = []
    for index, ((length, size, far_length), (side, angle, far, wanted),
                letters) in enumerate(zip(data, layout, letters_for(rng))):
        pair, height, line = height_pair(side, length, angle, size, far,
                                         far_length)
        if rng is not None:
            pair.legible(angle, wanted)
        found, more = solve_angle(wanted, ("AD", height), (far, far_length),
                                  "x")
        clear(found)
        need(18 <= found <= 72)
        view = look(rng)
        sides = {side: str(length), far: str(far_length)}
        fig = pair.draw(sides, {angle: "%d°" % size, wanted: "x"}, **view)
        worked = pair.draw(dict(sides, AD="h"),
                           {angle: "%d°" % size, wanted: "x"}, fills=BOTH,
                           **view)
        steps = ["Triangle ABD: " + line] + more
        if index < 3:
            row = question("angle", "Find angle x.", "x = " + deg(found),
                           steps, fig, worked)
        else:
            row = question(
                "error",
                ["Ali finds AD = %s cm, which is right. Then he writes "
                 "x = sin(%s ÷ %d)." % (carried(height), carried(height),
                                        far_length),
                 "Correct his mistake and find x."],
                "x = sin⁻¹(%s ÷ %d) = %s" % (carried(height), far_length,
                                             deg(found)),
                ["AD ÷ AC is the sine of x, not x.",
                 "Use the inverse function to go back to the angle."],
                fig, worked)
        rows.append(rename(row, letters))
    return rows


TRIPLES = ((5, 12, 13), (8, 15, 17), (6, 8, 10), (9, 12, 15), (7, 24, 25),
           (12, 9, 15), (8, 6, 10), (15, 8, 17), (10, 24, 26), (12, 16, 20))


# Every whole-number right-angled triangle that fits a page, both ways round.
MORE_TRIPLES = tuple(t for a, b, c in POOL if c <= 35
                     for t in ((a, b, c), (b, a, c)))


def choices(seed):
    """Two pairs of contrasting problems, used in stages 8 and 9."""
    if seed == 0:
        return ((5, 12, 13), 35, 40), ((8, 15, 17), 20, 40)
    rng = Random("trigonometry.connected.choices.%d" % seed)
    while True:
        try:
            one, two = rng.sample(TRIPLES, 2)
            far, first = rng.randint(28, 55), rng.randint(32, 56)
            Pair(one[0], one[1], one[1] / tan(far)).legible("ACD")
            clear(one[1] / tan(far))
            Pair(one[0], one[0] * tan(first),
                 one[0] * tan(first) / tan(far)).legible("ABD", "ACD")
            slope, second = rng.randint(two[1] + 2, two[1] + 12), \
                rng.randint(32, 56)
            need(slope != two[2])
            clear(INVERSES["sin"](two[1] / slope))
            Pair(two[0], two[1],
                 math.sqrt(slope ** 2 - two[1] ** 2)).legible("ACD")
            height = two[2] * sin(second)
            need(slope > height * 1.06)
            Pair(two[2] * cos(second), height,
                 math.sqrt(slope ** 2 - height ** 2)).legible("ABD", "ACD")
            return (one, far, first), (two, slope, second)
        except ValueError:
            continue


def s08_choose(link, rng):
    (one, far, first), (two, slope, second) = link
    height = one[0] * tan(first)
    lift = two[2] * sin(second)
    drawn = (
        Pair(one[0], one[1], one[1] / tan(far)).draw(
            {"AB": str(one[2]), "BD": str(one[0]), "DC": "x", "AD": "h"},
            {"ACD": "%d°" % far}),
        Pair(one[0], height, height / tan(far)).draw(
            {"BD": str(one[0]), "DC": "x", "AD": "h"},
            {"ABD": "%d°" % first, "ACD": "%d°" % far}),
        Pair(two[0], two[1], math.sqrt(slope ** 2 - two[1] ** 2)).draw(
            {"AB": str(two[2]), "BD": str(two[0]), "AC": str(slope),
             "AD": "h"}, {"ACD": "x"}),
        Pair(two[2] * cos(second), lift,
             math.sqrt(slope ** 2 - lift ** 2)).draw(
            {"AB": str(two[2]), "AC": str(slope), "AD": "h"},
            {"ABD": "%d°" % second, "ACD": "x"}))
    results = (
        ("Pythagoras: h² = %d² − %d²" % (one[2], one[0]),
         "Two sides of triangle ABD are known."),
        ("Trigonometry: tan(%d°) = h/%d" % (first, one[0]),
         "One side and an angle of triangle ABD are known."),
        ("Pythagoras: h² = %d² − %d²" % (two[2], two[0]),
         "Two sides of triangle ABD are known."),
        ("Trigonometry: sin(%d°) = h/%d" % (second, two[2]),
         "One side and an angle of triangle ABD are known."))
    return [question("choose", ["We want to find x, and we need h first.",
                                "Which do you use first, Pythagoras or "
                                "trigonometry?"], result, [reason], fig)
            for (result, reason), fig in zip(results, drawn)]


def s09_combine(link, rng):
    (one, far, _), (two, slope, _) = link
    if rng is None:
        third, fourth = (7, 38, 9), (16, 42, 18)
    else:
        third = rng.randint(6, 15), rng.randint(30, 56), rng.randint(6, 18)
        fourth = rng.randint(9, 20), rng.randint(30, 56), rng.randint(9, 24)
    dc, line = solve("ACD", far, "AD", one[1], "DC", "x", True)
    angle, more = solve_angle("ACD", ("AD", two[1]), ("AC", slope), "x")
    near = Pair(one[0], one[1], dc)
    lift = Pair(two[0], two[1], math.sqrt(slope ** 2 - two[1] ** 2))

    base, size, other = third
    pair3, tall3, line3 = height_pair("BD", base, "ABD", size, "DC", other)
    side, size4, edge = fourth
    pair4, tall4, line4 = height_pair("AB", side, "ABD", size4, "AC", edge)
    if rng is not None:
        pair3.legible("ABD")
        pair4.legible("ABD")
    clear(pair3.lengths["AC"])
    clear(pair4.lengths["DC"])
    known = lambda t: "Triangle ABD: AD² = %d² − %d² = %d, so AD = %d" % (
        t[2], t[0], t[1] ** 2, t[1])
    parts = (
        (near, {"AB": one[2], "BD": one[0], "DC": "x"}, {"ACD": far}),
        (lift, {"AB": two[2], "BD": two[0], "AC": slope}, {"ACD": "x"}),
        (pair3, {"BD": base, "DC": other, "AC": "x"}, {"ABD": size}),
        (pair4, {"AB": side, "AC": edge, "DC": "x"}, {"ABD": size4}))
    text = (
        ("Find x.", "x = " + cm(dc), [known(one), "Triangle ADC: " + line]),
        ("Find angle x.", "x = " + deg(angle), [known(two)] + more),
        ("Find x.", "x = " + cm(pair3.lengths["AC"]),
         ["Triangle ABD: " + line3,
          "Triangle ADC: x² = (%s)² + %d²" % (carried(tall3), other),
          "x = " + cm(pair3.lengths["AC"])]),
        ("Find x.", "x = " + cm(pair4.lengths["DC"]),
         ["Triangle ABD: " + line4,
          "Triangle ADC: x² = %d² − (%s)²" % (edge, carried(tall4)),
          "x = " + cm(pair4.lengths["DC"])]))
    rows = []
    for (pair, sides, angles), (prompt, result, steps) in zip(parts, text):
        view = look(rng)
        sides = {k: str(v) for k, v in sides.items()}
        angles = {k: v if v == "x" else "%d°" % v for k, v in angles.items()}
        rows.append(question(
            "combine", prompt, result, steps,
            pair.draw(sides, angles, **view),
            pair.draw(dict(sides, AD="h"), angles, fills=BOTH, **view)))
    return rows


# ---- Shapes with a right-angled triangle inside (10 to 13) ------------

def isosceles(side, half):
    """AB = AC, from the equal side and half of the base."""
    return Pair(half, math.sqrt(side ** 2 - half ** 2), half)


def s10_isosceles(rng):
    if rng is None:
        (half, tall, side), first, second = (6, 8, 10), (13, 48), (15, 64)
    else:
        half, tall, side = rng.choice(
            [t for t in MORE_TRIPLES if .4 < t[1] / (2 * t[0]) < 1.4])
        first = rng.randint(8, 20), rng.randrange(40, 100, 2)
        second = rng.randint(8, 20), rng.randrange(40, 100, 2)
        need(first != second)
    base_angle = clear(INVERSES["cos"](half / side))
    pair = isosceles(side, half)
    halves = [clear(s * sin(top / 2)) and s * sin(top / 2)
              for s, top in (first, second)]
    bases = [clear(2 * value) for value in halves]
    others = [isosceles(s, value) for (s, _), value in
              zip((first, second), halves)]
    equal = ("AB", "AC")
    sides = {"AB": str(side), "AC": str(side), "BC": str(2 * half)}
    one = {"AB": str(first[0]), "AC": str(first[0])}
    two = {"AB": str(second[0]), "AC": str(second[0])}
    fig = pair.draw(sides, ticks=equal)
    working = lambda s, top, value: [
        "AD cuts the angle and the base in half: %d° ÷ 2 = %d°" % (
            top, top // 2),
        "BD = %d × sin(%d°) = %s cm" % (s, top // 2, carried(value)),
        "BC = 2 × BD = %s" % cm(2 * value)]
    return [
        question("isosceles", "AB = AC and BC = %d cm. Find BD and AD." % (2 * half),
                 "BD = %d cm and AD = %d cm" % (half, tall),
                 ["AD cuts the base in half: %d ÷ 2 = %d" % (2 * half, half),
                  "AD² = %d² − %d² = %d" % (side, half, tall ** 2)],
                 fig, pair.draw(sides, ticks=equal, fills=BOTH)),
        question("isosceles", "This is the triangle from the last question. "
                 "Find angle ABC.", "Angle ABC = " + deg(base_angle),
                 ["cos(ABC) = %d ÷ %d" % (half, side),
                  "ABC = cos⁻¹(%d ÷ %d) = %s" % (half, side,
                                                 deg(base_angle))],
                 pair.draw(dict(sides, BC=str(2 * half)), {"ABD": "?"},
                           ticks=equal)),
        question("isosceles", "AB = AC. Angle BAC = %d°. Find BC." % first[1],
                 "BC = " + cm(bases[0]), working(*first, halves[0]),
                 others[0].draw(one, ticks=equal),
                 others[0].draw(one, {"BAD": "%d°" % (first[1] // 2)},
                                ticks=equal, fills=FIRST)),
        question("error",
                 ["AB = AC. Mia writes BC = %d × sin(%d°)." % second,
                  "Find her two mistakes, and work out BC."],
                 "She did not halve the angle, and she did not double BD. "
                 "BC = " + cm(bases[1]), working(*second, halves[1]),
                 others[1].draw(two, {"BAC": "%d°" % second[1]},
                                ticks=equal, height="hidden"),
                 others[1].draw(two, {"BAD": "%d°" % (second[1] // 2)},
                                ticks=equal, fills=FIRST)),
    ]


def s11_height(rng):
    if rng is None:
        data = ((14, 9, 38), (16, 11, 52), (12, 8, 65))
    else:
        data = [(rng.randint(11, 22), rng.randint(7, 16), rng.randint(32, 66))
                for _ in range(3)]
        need(len(set(data)) == 3)
    made = []
    for base, side, size in data:
        height = side * sin(size)
        pair = Pair(side * cos(size), height, base - side * cos(size))
        if rng is not None:
            pair.legible("ABD")
        clear(base * height / 2)
        made.append((pair, height, {"BC": str(base), "AB": str(side)},
                     {"ABD": "%d°" % size}, base, side, size))
    clear(made[0][1])

    def area(row):
        pair, height, sides, angles, base, side, size = row
        return ["AD = %d × sin(%d°) = %s cm" % (side, size, carried(height)),
                "Area = %d × %s ÷ 2 = %s cm²" % (
                    base, carried(height), rounded(base * height / 2))]

    def fig(row, height="shown", **options):
        pair, _, sides, angles = row[:4]
        if height == "hidden":
            angles = {"ABC": angles["ABD"]}
        return pair.draw(sides, angles, height=height, **options)

    (one, two, three) = made
    wrong = F_text(three[4] * three[5] / 2)
    return [
        question("height", "BC = %d cm. AD is the height of triangle ABC. Find "
                 "AD." % one[4],
                 "AD = " + cm(one[1]),
                 [equation("ABD", one[6], "AB", "AD", {"AB": str(one[5])}),
                  "AD = %d × sin(%d°) = %s" % (one[5], one[6], cm(one[1]))],
                 fig(one), fig(one, fills=FIRST)),
        question("height", "Find the area of the triangle from the last "
                 "question.", "%s cm²" % rounded(one[4] * one[1] / 2),
                 area(one)),
        question("height", "Find the area of triangle ABC. Draw a height "
                 "first.", "%s cm²" % rounded(two[4] * two[1] / 2), area(two),
                 fig(two, "hidden"), fig(two, fills=FIRST)),
        question("error",
                 ["Tom says the area of triangle ABC is %d × %d ÷ 2 = %s cm²."
                  % (three[4], three[5], wrong),
                  "Explain his mistake and find the correct area."],
                 "AB is not at right angles to BC, so it is not the height. "
                 "The area is %s cm²." % rounded(three[4] * three[1] / 2),
                 area(three), fig(three, "hidden"), fig(three, fills=FIRST)),
    ]


def F_text(value):
    return "%g" % value


def rectangle(across, up, labels=None, angles=None, shade=False):
    points = {"A": (0, 0), "B": (across, 0), "C": (across, up), "D": (0, up)}
    labels = labels or {}
    away = {"AB": "C", "BC": "A", "AC": "B"}
    return figure(
        points,
        [segment(edge, label=labels.get(edge),
                 away=away[edge] if labels.get(edge) else None)
         for edge in ("AB", "BC")] + ["CD", "DA"]
        + [segment("AC", "construction", labels.get("AC"),
                   "D" if labels.get("AC") else None)],
        names_visible="ABCD",
        angles=[{"vertices": k, "label": v} for k, v in
                (angles or {}).items()],
        rights=("ABC",),
        fills=[{"vertices": "ABC", "tone": "green"}] if shade else ())


def s12_rectangles(rng):
    if rng is None:
        (up, across, slant), one, two, three = (
            (5, 12, 13), (15, 32), (10, 38), (18, 40))
    else:
        up, across, slant = rng.choice(
            [t for t in MORE_TRIPLES if .33 < t[0] / t[1] < .8])
        one, two, three = [(rng.randint(8, 24), rng.randint(26, 42))
                           for _ in range(3)]
        need(len({one, two, three}) == 3)
    size = clear(INVERSES["tan"](up / across))
    width = clear(one[0] * sin(one[1]))
    side = two[0] * tan(two[1])
    around = clear(2 * (two[0] + side))
    long, short = three[0] * cos(three[1]), three[0] * sin(three[1])
    area = clear(long * short)
    mark = lambda d: {"BAC": "%d°" % d}
    return [
        question("rectangle", "Find AC and angle BAC.",
                 "AC = %d cm and angle BAC = %s" % (slant, deg(size)),
                 ["AC² = %d² + %d² = %d" % (across, up, slant ** 2),
                  "BAC = tan⁻¹(%d ÷ %d) = %s" % (up, across, deg(size))],
                 rectangle(across, up, {"AB": str(across), "BC": str(up)}),
                 rectangle(across, up, {"AB": str(across), "BC": str(up)},
                           {"BAC": "?"}, True)),
        question("rectangle", "Find BC.", "BC = " + cm(width),
                 ["sin(%d°) = BC/%d" % (one[1], one[0]),
                  "BC = %d × sin(%d°) = %s" % (one[0], one[1], cm(width))],
                 rectangle(one[0] * cos(one[1]), width, {"AC": str(one[0])},
                           mark(one[1]))),
        question("rectangle", "Find the perimeter of the rectangle.",
                 cm(around),
                 ["BC = %d × tan(%d°) = %s cm" % (two[0], two[1],
                                                 carried(side)),
                  "Perimeter = 2 × (%d + %s) = %s" % (two[0], carried(side),
                                                      cm(around)),
                  "The diagonal is not part of the perimeter."],
                 rectangle(two[0], side, {"AB": str(two[0])}, mark(two[1]))),
        question("rectangle", "Find the area of the rectangle.",
                 "%s cm²" % rounded(area),
                 ["AB = %d × cos(%d°) = %s cm" % (three[0], three[1],
                                                 carried(long)),
                  "BC = %d × sin(%d°) = %s cm" % (three[0], three[1],
                                                 carried(short)),
                  "Area = AB × BC = %s cm²" % rounded(area)],
                 rectangle(long, short, {"AC": str(three[0])},
                           mark(three[1]))),
    ]


def s13_independent(rng):
    if rng is None:
        (side, top), (bd, dc, size), (slant, tilt) = (12, 52), (9, 12, 36), (
            20, 27)
        first, second, claim_right = (6, 8, 10), (15, 8, 17), True
    else:
        side, top = rng.randint(8, 20), rng.randrange(44, 90, 2)
        bd, dc = rng.randint(6, 16), rng.randint(6, 18)
        size = rng.randint(30, 55)
        slant, tilt = rng.randint(12, 30), rng.randint(25, 40)
        first, second = rng.choice([
            (a, b) for a in MORE_TRIPLES for b in MORE_TRIPLES
            if a[1] == b[1] and a[0] != b[0]
            and .34 < a[1] / (a[0] + b[0]) < 1.5
            and .3 < a[0] / b[0] < 3.3])
        claim_right = rng.random() < .5
    half = side * sin(top / 2)
    around = clear(2 * side + 2 * half)
    height, line = solve("ABD", size, "BD", bd, "AD")
    angle, more = solve_angle("ACD", ("AD", height), ("DC", dc), "ACD")
    clear(angle)
    pair = Pair(bd, height, dc)
    if rng is not None:
        pair.legible("ABD")
    area = clear(slant ** 2 * sin(tilt) * cos(tilt))
    total = first[2] + second[2] + first[0] + second[0]
    claim = total if claim_right else total + 2 * first[1]
    last = Pair(first[0], first[1], second[0])
    return [
        question("independent",
                 "AB = AC. Find the perimeter of triangle ABC.", cm(around),
                 ["Half of angle BAC is %d°" % (top // 2),
                  "Half of BC = %d × sin(%d°) = %s cm" % (
                      side, top // 2, carried(half)),
                  "Perimeter = 2 × %d + 2 × %s = %s" % (side, carried(half),
                                                       cm(around))],
                 isosceles(side, half).draw(
                     {"AB": str(side), "AC": str(side)},
                     {"BAC": "%d°" % top}, ticks=("AB", "AC"),
                     height="hidden")),
        question("independent", "Find angle ACD.",
                 "Angle ACD = " + deg(angle), [line] + more,
                 pair.draw({"BD": str(bd), "DC": str(dc)},
                           {"ABD": "%d°" % size}, **look(rng))),
        question("independent",
                 "A rectangle has a diagonal of %d cm. The angle between "
                 "the diagonal and a longer side is %d°. Find the area of the "
                 "rectangle. Draw a sketch first." % (slant, tilt),
                 "%s cm²" % rounded(area),
                 ["Longer side = %d × cos(%d°) = %s cm" % (
                     slant, tilt, carried(slant * cos(tilt))),
                  "Shorter side = %d × sin(%d°) = %s cm" % (
                      slant, tilt, carried(slant * sin(tilt))),
                  "Area = %s cm²" % rounded(area)],
                 None, rectangle(slant * cos(tilt), slant * sin(tilt),
                                 {"AC": str(slant)}, {"BAC": "%d°" % tilt},
                                 True)),
        question("independent",
                 ["Ben says the perimeter of triangle ABC is %d cm." % claim,
                  "Is he right? Show how you know."],
                 ("Yes. The perimeter is %d cm." if claim_right else
                  "No. The perimeter is %d cm. Ben also counted AD twice.")
                 % total,
                 ["AD² = %d² − %d² = %d, so AD = %d" % (
                     first[2], first[0], first[1] ** 2, first[1]),
                  "AC² = %d² + %d² = %d, so AC = %d" % (
                      first[1], second[0], second[2] ** 2, second[2]),
                  "%d + %d + %d = %d" % (first[2], first[0] + second[0],
                                        second[2], total)],
                 last.draw({"AB": str(first[2]), "BD": str(first[0]),
                            "DC": str(second[0])})),
    ]


# ---- From Lesson Ideas (14 and 15) ------------------------------------

def s14_useful_triangle(rng):
    if rng is None:
        (short, long, tall), (low, more, slope), (up, across, size), (
            base, height, corner) = (7, 13, 9), (5, 6, 16), (6, 8, 35), (
            15, 8, 50)
    else:
        short, tall = rng.randint(5, 12), rng.randint(5, 14)
        long = short + rng.randint(4, 10)
        low, more = rng.randint(3, 8), rng.randint(4, 9)
        slope = rng.randint(low + more + 3, low + more + 9)
        up, across, _ = rng.choice([t for t in TRIPLES if t[2] <= 17])
        size = rng.randint(28, 46)
        base, height = rng.randint(10, 20), rng.randint(5, 12)
        corner = rng.randint(38, 62)
        need(base * height % 2 == 0)

    run = long - short
    lower = INVERSES["tan"](tall / run)
    need(35 <= lower <= 72 and .4 < tall / long < 1.1)
    trapezium = {"A": (0, tall), "B": (short, tall), "C": (long, 0),
                 "D": (0, 0), "E": (short, 0)}
    clear(lower)

    def trap(shown):
        rows = [segment("AB", label=str(short), away="D"),
                segment("BC", label=None),
                segment("DC", label=str(long), away="A"),
                segment("DA", label=str(tall), away="C")]
        if shown:
            rows.append(segment("BE", "construction"))
        return figure(
            trapezium, rows, names_visible="ABCDE" if shown else "ABCD",
            angles=[{"vertices": "ABC", "label": "x"}],
            rights=("DAB", "ADC") + (("BEC",) if shown else ()),
            fills=[{"vertices": "BEC", "tone": "green"}] if shown else ())

    floor = math.sqrt(slope ** 2 - (low + more) ** 2)
    top = INVERSES["sin"]((low + more) / slope)
    under = INVERSES["tan"](low / floor)
    between = clear(top - under)
    need(.5 < (low + more) / floor < 1.7 and between >= 14 and under >= 14)
    wall = {"D": (0, 0), "B": (-floor, 0), "C": (0, low),
            "A": (0, low + more)}

    def pole(fills=()):
        return figure(
            wall, [segment("BD"), segment("DC", label=str(low), away="B"),
                   segment("CA", label=str(more), away="B"),
                   segment("BA", label=str(slope), away="D"), segment("BC")],
            names_visible="ABCD", rights=("BDC",),
            angles=[{"vertices": "ABC", "label": "x"}], fills=fills)

    link = math.hypot(up, across)
    far = clear(link / cos(size))
    lean = math.degrees(math.atan2(up, across))
    kite = {"B": (0, 0), "A": (0, up), "C": (across, 0)}
    # ACD is a right angle, on the other side of AC from B.
    reach = link * tan(size)
    kite["D"] = (across + reach * up / link, reach * across / link)

    def quad(shown):
        return figure(
            kite, [segment("AB", label=str(up), away="C"),
                   segment("BC", label=str(across), away="A"),
                   segment("CD"), segment("DA", label="x", away="C"),
                   segment("AC", "construction")],
            names_visible="ABCD", rights=("ABC", "ACD"),
            angles=[{"vertices": "CAD", "label": "%d°" % size}],
            fills=[{"vertices": "ABC", "tone": "green"},
                   {"vertices": "ACD", "tone": "peach"}] if shown else ())

    need(lean > 0)
    near = height / tan(corner)
    pair = Pair(near, height, base - near)
    pair.legible("ABD")
    last = clear(pair.lengths["AC"])
    area = base * height // 2
    return [
        question("useful", "ABCD is a trapezium. Find angle ABC, marked x.",
                 "x = " + deg(180 - lower),
                 ["Draw BE perpendicular to DC. EC = %d − %d = %d" % (
                     long, short, run),
                  "BCE = tan⁻¹(%d ÷ %d) = %s" % (tall, run, deg(lower)),
                  "AB is parallel to DC, so x = 180° − %s = %s" % (
                      deg(lower), deg(180 - lower))], trap(False),
                 trap(True)),
        question("useful", "ACD is a straight line. Find angle ABC, marked x.",
                 "x = " + deg(between),
                 ["BD² = %d² − %d², so BD = %s cm" % (
                     slope, low + more, carried(floor)),
                  "ABD = sin⁻¹(%d ÷ %d) = %s°" % (low + more, slope,
                                                 carried(top)),
                  "CBD = tan⁻¹(%d ÷ %s) = %s°" % (low, carried(floor),
                                                 carried(under)),
                  "x = ABD − CBD = " + deg(between)], pole(),
                 pole([{"vertices": "BDC", "tone": "green"}])),
        question("useful", "Find AD, marked x.", "x = " + cm(far),
                 ["AC² = %d² + %d² = %d, so AC = %s" % (
                     up, across, up ** 2 + across ** 2, rounded(link)),
                  "cos(%d°) = %s/x" % (size, rounded(link)),
                  "x = %s ÷ cos(%d°) = %s" % (rounded(link), size, cm(far))],
                 quad(False), quad(True)),
        question("useful",
                 "The area of triangle ABC is %d cm². Find AC, marked x." % (
                     area), "x = " + cm(last),
                 ["The height is %d × 2 ÷ %d = %d cm" % (area, base, height),
                  "BD = %d ÷ tan(%d°) = %s cm" % (height, corner,
                                                 carried(near)),
                  "DC = %d − BD = %s cm" % (base, carried(base - near)),
                  "x² = %d² + (%s)², so x = %s" % (
                      height, carried(base - near), cm(last))],
                 pair.draw({"BC": str(base), "AC": "x"},
                           {"ABC": "%d°" % corner}, height="hidden"),
                 pair.draw({"BC": str(base), "AC": "x", "AD": str(height)},
                           {"ABD": "%d°" % corner}, fills=BOTH)),
    ]


def s15_solid(rng):
    if rng is None:
        one, two, (side, edge), (long, wide, size) = (
            (8, 6, 7), (9, 5, 6), (10, 13), (12, 5, 32))
    else:
        long1, wide1, _ = rng.choice([t for t in TRIPLES if t[2] <= 17])
        one = long1, wide1, rng.randint(4, 14)
        two = rng.randint(6, 14), rng.randint(4, 9), rng.randint(4, 12)
        side = rng.randrange(6, 18, 2)
        edge = rng.randint(side, side + 8)
        long, wide, _ = rng.choice([t for t in TRIPLES if t[2] <= 17])
        size = rng.randint(24, 55)
        need((long, wide) != (long1, wide1) and two[:2] != one[:2])
    rows = []
    for index, (a, b, h) in enumerate((one, two)):
        flat = math.hypot(a, b)
        found = clear(INVERSES["tan"](h / flat))
        need(22 <= found <= 65)
        labels = {"AB": str(a), "BC": str(b), "CG": str(h)}
        drawn = lambda beside, inside: cuboid(
            (a, b, h), labels, plane=inside, face=True, space=True,
            extract=beside)
        worked = drawn({"AC": rounded(flat) if flat == round(flat)
                        else "%.2f" % flat, "CG": str(h)}, True)
        rows.append(question(
            "solid",
            ["ABCDEFGH is a cuboid.",
             "Find the angle between AG and the base ABCD."
             if index else "Find angle CAG. This is the angle between AG and "
             "the base ABCD."],
            deg(found),
            ["AC² = %d² + %d², so AC = %s cm" % (a, b, carried(flat)),
             "Triangle ACG has a right angle at C.",
             "CAG = tan⁻¹(%d ÷ %s) = %s" % (h, carried(flat), deg(found))],
            drawn({"CG": str(h)}, True) if index == 0 else drawn(None, False),
            worked))

    half = side / math.sqrt(2)
    need(edge > half * 1.12)
    tall = math.sqrt(edge ** 2 - half ** 2)
    lean = clear(INVERSES["cos"](half / edge))
    need(25 <= lean <= 72)
    rows.append(question(
        "solid",
        ["PQRS is a square. V is directly above M, the centre of the square.",
         "Find the angle between VP and the base PQRS."], deg(lean),
        ["PR² = %d² + %d², so PR = %s cm" % (side, side, carried(2 * half)),
         "MP = PR ÷ 2 = %s cm" % carried(half),
         "VPM = cos⁻¹(%s ÷ %d) = %s" % (carried(half), edge, deg(lean))],
        pyramid(side, tall, {"PQ": str(side), "VP": str(edge)}),
        pyramid(side, tall, {"PQ": str(side), "VP": str(edge)},
                {"MP": "%.2f" % half, "VP": str(edge)})))

    flat = math.hypot(long, wide)
    rise = clear(flat * tan(size))
    labels = {"AB": str(long), "BC": str(wide), "CG": "x"}
    rows.append(question(
        "solid",
        ["ABCDEFGH is a cuboid.",
         "The angle between AG and the base ABCD is %d°. Find the height x."
         % size], "x = " + cm(rise),
        ["AC² = %d² + %d² = %d, so AC = %s" % (
            long, wide, long ** 2 + wide ** 2, rounded(flat)),
         "tan(%d°) = x/%s" % (size, rounded(flat)),
         "x = %s × tan(%d°) = %s" % (rounded(flat), size, cm(rise))],
        cuboid((long, wide, rise), labels, face=True, space=True),
        cuboid((long, wide, rise), labels, plane=True, face=True, space=True,
               extract={"AC": rounded(flat), "CG": "x"})))
    return rows


# ---- Two equations for one height (16) --------------------------------

def s16_challenge(rng):
    if rng is None:
        first, second, third, fourth = (
            (20, 35, 55), (24, 38, 57), (18, 52, 34), (30, 41, 63))
    else:
        left = rng.randint(28, 40)
        first = rng.randint(12, 30), left, 90 - left
        second = rng.randint(14, 32), rng.randint(32, 50), rng.randint(50, 64)
        third = rng.randint(10, 30), rng.randint(48, 64), rng.randint(28, 40)
        fourth = rng.randint(20, 48), rng.randint(32, 50), rng.randint(50, 64)
        need(second[1] + second[2] != 90 and fourth[1:] != second[1:])

    def between(base, one, two):
        """The height when the foot is between B and C."""
        return base * tan(one) * tan(two) / (tan(one) + tan(two))

    rows = []
    for index, (base, one, two) in enumerate((first, second)):
        height = clear(between(base, one, two))
        pair = Pair(height / tan(one), height, height / tan(two))
        marks_ = {"ABD": "%d°" % one, "ACD": "%d°" % two}
        steps = ["Let BD = x. Then AD = x × tan(%d°) and "
                 "AD = (%d − x) × tan(%d°)" % (one, base, two),
                 "x = %d × tan(%d°) ÷ (tan(%d°) + tan(%d°)) = %s" % (
                     base, two, one, two, carried(height / tan(one))),
                 "AD = x × tan(%d°) = %s" % (one, cm(height))]
        if index == 0:
            steps.append("Angle BAC is 90°, so AB = %d × cos(%d°) and "
                         "AD = AB × sin(%d°) also works." % (base, one, one))
        rows.append(question(
            "challenge", "BC = %d cm. Find AD." % base, "AD = " + cm(height),
            steps, pair.draw({"BC": str(base)}, marks_),
            pair.draw({"BD": "x", "DC": "%d − x" % base}, marks_,
                      fills=BOTH)))

    gap, near, far = third
    need(near - far >= 12)
    tower = clear(gap * tan(near) * tan(far) / (tan(near) - tan(far)))
    foot = tower / tan(near)
    points = {"D": (0, 0), "A": (0, tower), "B": (foot, 0),
              "C": (foot + gap, 0)}
    need(.3 < tower / (foot + gap) < 1.6 and foot / (foot + gap) > .22)

    def beside(labels, fills=()):
        return figure(
            points, [segment("AD", "highlight"), segment("AB"),
                     segment("AC"),
                     segment("DB", label=labels[0],
                             away="A" if labels[0] else None),
                     segment("BC", label=labels[1], away="A")],
            names_visible="ABCD", rights=("ADB",), fills=fills,
            angles=[{"vertices": "ABD", "label": "%d°" % near},
                    {"vertices": "ACB", "label": "%d°" % far}])

    rows.append(question(
        "challenge",
        "AD is a vertical tower. From B, the angle up to the top is %d°. From "
        "C, %d m further away, it is %d°. Find the height of the tower." % (
            near, gap, far), rounded(tower) + " m",
        ["Let DB = x. Then AD = x × tan(%d°) and AD = (x + %d) × tan(%d°)" % (
            near, gap, far),
         "x = %d × tan(%d°) ÷ (tan(%d°) − tan(%d°)) = %s" % (
             gap, far, near, far, carried(foot)),
         "AD = x × tan(%d°) = %s m" % (near, rounded(tower))],
        beside((None, str(gap))), beside(("x", str(gap)))))

    span, one, two = fourth
    mast = clear(between(span, one, two))
    pair = Pair(mast / tan(one), mast, mast / tan(two))
    marks_ = {"ABD": "%d°" % one, "ACD": "%d°" % two}
    rows.append(question(
        "challenge",
        ["AD is a vertical tower. B and C are %d m apart, on opposite sides "
         "of it." % span,
         "Kai writes AD ÷ tan(%d°) − AD ÷ tan(%d°) = %d. Explain his mistake "
         "and find the height of the tower." % (one, two, span)],
        "BD and DC add up to BC, so he should add, not subtract. The height "
        "is %s m." % rounded(mast),
        ["BD = AD ÷ tan(%d°) and DC = AD ÷ tan(%d°)" % (one, two),
         "AD × (1 ÷ tan(%d°) + 1 ÷ tan(%d°)) = %d" % (one, two, span),
         "AD = %s m" % rounded(mast)],
        pair.draw({"BC": str(span)}, marks_),
        pair.draw({"BC": str(span)}, marks_, fills=BOTH)))
    return rows


# ---- Assembly ---------------------------------------------------------

LINKED = (s01_connection, s02_two_names, s03_which_first, s04_first_equation,
          s05_pass_on, s06_two_steps)
CHOICES = (s08_choose, s09_combine)
BUILDERS = LINKED + (
    s07_find_angle, s08_choose, s09_combine, s10_isosceles, s11_height,
    s12_rectangles, s13_independent, s14_useful_triangle, s15_solid,
    s16_challenge)


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")
    shared, contrast = situations(seed), choices(seed)
    builders = [partial(build, shared) if build in LINKED
                else partial(build, contrast) if build in CHOICES else build
                for build in BUILDERS]
    yield from ladder_kit.vary(
        KEY, builders, plan.STAGES, seed, plan.expected_form, attempts=600)
