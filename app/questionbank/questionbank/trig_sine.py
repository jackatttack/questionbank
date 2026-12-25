"""Sine rule v2: from opposite pairs to two triangles, bearings and proof.

Role: generate · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_SINE_RULE.txt. Every builder takes rng: None returns the
authored Set A; a Random gives a fresh set that keeps each question's purpose.
Triangles are trig_pairs' and journeys are drawn as in Bearings.
"""

from fractions import Fraction as F
import math

from . import bearings, bearings_model
from . import geometry_composite as shapes
from . import ladder_kit
from . import trig_sine_plan as plan
from .geometry_figure import figure, segment
from .triangle_figure import comparison
from .trig_area import look
from .trig_connected_model import carried, clear, rounded
from .trig_pairs import (Pairs, arcsin, from_two_sides, need, sin)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
MOVED_STAGES = {1: plan.KEPT}       # so verdicts on v1 follow their stage

NAMES = ("Jo", "Kai", "Sam", "Mia", "Zoe", "Ben")
SETS = ("ABC", "PQR", "DEF")            # corners; sides use small letters
ITALIC = {"A": "𝑎", "B": "𝑏", "C": "𝑐"}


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


def cos(degrees):
    return math.cos(math.radians(degrees))


def cm(value):
    return rounded(value) + " cm"


def deg(value):
    return rounded(value) + "°"


def small(name):
    """The side opposite a corner, in mathematical italics."""
    return ITALIC.get(name, name.lower())


def side_rule(x, size, known, opposite):
    """x over the sine of its angle, and the pair that is known."""
    return "%s/sin(%s°) = %s/sin(%s°)" % (x, size, known, opposite)


def angle_rule(x, side, opposite, known):
    return "sin(%s)/%s = sin(%s°)/%s" % (x, side, opposite, known)


def side_steps(x, size, known, opposite, unit="cm", said=None):
    """said: an exact description of a known length that is not whole."""
    value = known * sin(size) / sin(opposite)
    given = said or rounded(known)
    return [side_rule(x, size, given, opposite),
            "%s = (%s × sin(%s°))/sin(%s°)" % (x, given, size, opposite),
            "%s = %s %s" % (x, rounded(value), unit)]


def angle_steps(x, side, opposite, known):
    value = side * sin(opposite) / known
    return [angle_rule(x, side, opposite, known),
            "sin(%s) = (%s × sin(%s°))/%s = %s" % (x, side, opposite, known,
                                                  carried(value)),
            "%s = %s" % (x, deg(arcsin(value)))]


def adds(first, second):
    return "180° − %s° − %s° = %s°" % (first, second, 180 - first - second)


def sizes(rng, low=32, high=84, blunt=False):
    """Three whole angles that add up to 180°, with none of them 90°."""
    first = rng.randint(98, 118) if blunt else rng.randint(low, high)
    second = rng.randint(26 if blunt else low, 45 if blunt else high)
    need(180 - first - second >= 26)
    need(first + second != 90)          # a right angle would not need this
    return first, second, 180 - first - second


# ---- 1 and 2: seeing the pairs ----------------------------------------

def plain(names):
    """A triangle with no measurements. Its corners look different."""
    return Pairs(names, (48, 72, 60) if names != "PQR" else (38, 62, 80),
                 names[0], 8)


def s01_opposite(rng):
    if rng is None:
        sets, picks = ("ABC", "PQR", "ABC", "PQR"), "AQ R"
        views = ({}, {"flip": True}, {}, {"turn": 180})
    else:
        sets = [rng.choice(SETS) for _ in range(4)]
        picks = [rng.choice(names) for names in sets]
        need((sets[0], picks[0]) != (sets[1], picks[1]))
        views = [look(rng) for _ in range(4)]
    one, two, three, four = [plain(names) for names in sets]
    a, b, _, d = picks
    ends = four.side(d)
    wrong = ends[0]
    labels = [(three.side(n), n.lower()) for n in three.names]
    return [
        question("opposite", "Which side is opposite angle %s?" % a,
                 one.side(a), ["It is the side that does not touch %s." % a],
                 one.draw(focus=("angle", a), view=views[0]),
                 one.draw(focus=("opposite", a), view=views[0])),
        question("opposite", "Which angle is opposite side %s?" % two.side(b),
                 "Angle " + b,
                 ["It is at the corner that %s does not touch." %
                  two.side(b)],
                 two.draw(focus=("side", b), view=views[1]),
                 two.draw(focus=("opposite", b), view=views[1])),
        question("letters", "Side %s is opposite angle %s, side %s is "
                 "opposite angle %s, and so on. Which small letter goes on "
                 "each side?" % (three.names[0].lower(), three.names[0],
                                 three.names[1].lower(), three.names[1]),
                 "%s is side %s, %s is side %s and %s is side %s." % sum(
                     labels, ()),
                 ["A side has the letter of the corner it does not touch."],
                 three.draw(view=views[2]),
                 three.draw({n: small(n) for n in three.names},
                            view=views[2])),
        question("error", "%s says that the angle opposite %s is angle %s, "
                 "because %s comes first in the name. Explain the mistake." %
                 (NAMES[2], ends, wrong, wrong),
                 "Side %s touches angle %s. The angle opposite is the one it "
                 "does not touch, which is angle %s." % (ends, wrong, d),
                 ["%s and %s are the two ends of the side." % tuple(ends)],
                 four.draw(view=views[3]),
                 four.draw(focus=("opposite", d), view=views[3])),
    ]


def s02_complete(rng):
    if rng is None:
        a, b = (40, 65, 75), (70, 12, 9)
        c, d = (50, 7, 10), (30, 5)
        side, views, order = 8, ({}, {}, {"flip": True}, {}), (0, 1, 2, 3)
    else:
        a = sizes(rng, 36, 78)
        b = rng.randint(48, 76), rng.randint(9, 15), rng.randint(6, 12)
        c = rng.randint(42, 76), rng.randint(6, 12), rng.randint(6, 12)
        d = rng.choice(((30, 3), (30, 4), (30, 5), (30, 6), (30, 7)))
        side = rng.randint(6, 14)
        need(b[1] > b[2] and c[1] != c[2])
        views, order = [look(rng) for _ in range(4)], rng.sample(range(4), 4)
    ask = "Is there a complete pair? If there is, name the side and the angle."
    one = Pairs("ABC", a, "A", side).legible()
    # B, the side opposite it, and AB.
    two, = from_two_sides(b[0], b[1], b[2], "BCA")
    two = Pairs("ABC", [two.angles[n] for n in "ABC"], "B", b[1]).legible()
    reach = math.sqrt(c[1] ** 2 + c[2] ** 2 - 2 * c[1] * c[2] * cos(c[0]))
    at_b = math.degrees(math.acos(
        (reach ** 2 + c[2] ** 2 - c[1] ** 2) / (2 * reach * c[2])))
    three = Pairs("ABC", (c[0], at_b, 180 - c[0] - at_b), "A",
                  reach).legible()
    four = Pairs("ABC", (d[0], 90, 60), "A", d[1]).legible()
    rows = [
        question("complete", ask, "Yes. BC and angle A",
                 ["BC = %d cm, and angle A = %d° is opposite it." % (
                     side, a[0])],
                 one.draw({"A": side}, {"A": "%d°" % a[0], "B": "%d°" % a[1]},
                          view=views[0])),
        question("complete", ask, "Yes. AC and angle B",
                 ["AC = %d cm, and angle B = %d° is opposite it." % (
                     b[1], b[0])],
                 two.draw({"B": b[1], "C": b[2]}, {"B": "%d°" % b[0]},
                          view=views[1])),
        question("complete", ask, "No. Angle A is between the two sides you "
                 "know. You do not know BC, the side opposite it.",
                 ["You could use the cosine rule here."],
                 three.draw({"B": c[1], "C": c[2]}, {"A": "%d°" % c[0]},
                            view=views[2])),
        question("complete", ask, "Yes, there are two. BC and angle A, and AC "
                 "and angle B",
                 ["A right angle has an opposite side too. It is the "
                  "hypotenuse."],
                 four.draw({"A": d[1], "B": 2 * d[1]},
                           {"A": "30°", "B": "90°"}, view=views[3])),
    ]
    return [rows[index] for index in order]


def pair_cases(rng):
    """Two triangles with a side to find, and one with an angle to find."""
    if rng is None:
        return ((35, 70, 75), 8), ((40, 75, 65), 12), (75, 14, 9), (
            {}, {"flip": True}, {})
    first = sizes(rng), rng.randint(5, 16)
    second = sizes(rng), rng.randint(5, 16)
    third = rng.randint(55, 82), rng.randint(9, 16), rng.randint(6, 13)
    need(first != second and third[1] > third[2] + 1)
    need(len(set(first[0])) == 3 == len(set(second[0])))
    find_b(*third).legible()
    for row, side in (first, second):
        Pairs("ABC", row, "A", side).legible()
    return first, second, third, [look(rng) for _ in range(3)]


def find_b(angle, opposite, other):
    """The one triangle with this angle at B, AC opposite it, and BC."""
    size = arcsin(other * sin(angle) / opposite)
    return Pairs("ABC", (size, angle, 180 - angle - size), "B", opposite)


def pair_figures(link):
    (one, side), (two, long), (at_b, ac, bc), views = link
    first = Pairs("ABC", one, "A", side)
    second = Pairs("ABC", two, "C", long)
    third = find_b(at_b, ac, bc)
    return (
        (first, {"A": side, "B": "x"},
         {"A": "%d°" % one[0], "B": "%d°" % one[1]}, views[0]),
        (second, {"C": long, "A": "x"},
         {"C": "%d°" % two[2], "A": "%d°" % two[0]}, views[1]),
        (third, {"B": ac, "A": bc}, {"B": "%d°" % at_b, "A": "x"}, views[2]))


# ---- 3 to 6: building the rule ---------------------------------------

def s03_why(rng):
    view = {} if rng is None else {"flip": rng.random() < .5}
    a, b = (52, 64) if rng is None else (rng.randint(44, 62),
                                         rng.randint(44, 70))
    need(abs(a - b) > 4)
    shape = Pairs("ABC", (a, b, 180 - a - b), "A", 9)
    points = dict(shape.points)
    points["D"] = points["C"][0], 0

    def fig(*shaded):
        fills = [{"vertices": half, "tone": tone} for half, tone in
                 (("ADC", "green"), ("BDC", "peach")) if half in shaded]
        return figure(
            shapes.transform(points, 0, view.get("flip", False)),
            [segment("AC", label=ITALIC["B"], away="B"),
             segment("BC", label=ITALIC["A"], away="A"),
             segment("AD"), segment("DB"), segment("CD", "guide")],
            names_visible="ABCD", angles=["CAD", "CBD"], rights=["CDB"],
            fills=fills)
    rows = [("ADC", "A", "b", "AC"), ("BDC", "B", "a", "BC")]
    if rng is not None and rng.random() < .5:
        rows.reverse()
    said = ["%s sin(%s)" % (side, angle) for _, angle, side, _ in rows]
    # b sin(A) over sin(A) sin(B) leaves b/sin(B).
    over = ["%s/sin(%s)" % (rows[0][2], rows[1][1]),
            "%s/sin(%s)" % (rows[1][2], rows[0][1])]
    return [
        question("why", "Look at triangle %s. Write CD in terms of %s and "
                 "angle %s." % (row[0], row[2], row[1]), "CD = " + text,
                 ["sin(%s) = CD/%s" % (row[1], row[2])], fig(row[0]))
        for row, text in zip(rows, said)] + [
        question("why", "You have found CD in two ways. Use them to write an "
                 "equation without CD.", "%s = %s" % tuple(said),
                 ["CD is the same length both times."], fig("ADC", "BDC")),
        question("why", ["%s = %s" % tuple(said),
                         "Divide both sides by sin(A) and by sin(B). What do "
                         "you get?"], "%s = %s" % (over[0], over[1]),
                 ["On the left, sin(%s) cancels." % rows[0][1],
                  "On the right, sin(%s) cancels." % rows[1][1]]),
    ]


def pair_over(name, gap=None, flipped=False):
    """a/sin(A), or sin(A)/a when flipped. gap leaves one part out."""
    side = "__" if gap == "side" else name.lower()
    angle = "__" if gap == "angle" else "sin(%s)" % name
    return "%s/%s" % ((angle, side) if flipped else (side, angle))


def s04_letters(rng):
    if rng is None:
        rows = [("ABC", "AB"), ("ABC", "BC"), ("ABC", "AC"), ("ABC", "AB")]
        views = [{}] * 4
    else:
        rows = []
        for _ in range(4):
            names = rng.choice(SETS)
            rows.append((names, "".join(rng.sample(names, 2))))
        need(len(set(rows[:3])) == 3)
        views = [look(rng) for _ in range(4)]
    kinds = (("angle", False), ("side", False), ("angle", True))
    lettered = lambda names, view: plain(names).draw(
        {n: small(n) for n in names}, view=view)
    found = []
    for (names, (p, q)), (gap, flipped), view in zip(rows, kinds, views):
        found.append(question(
            "formula", ["What goes in the gap?", "%s = %s" % (
                pair_over(p, None, flipped), pair_over(q, gap, flipped))],
            "sin(%s)" % q if gap == "angle" else q.lower(),
            ["Side %s is opposite angle %s." % (q.lower(), q)],
            lettered(names, view)))
    names, (p, q) = rows[3]
    return found + [question(
        "error", ["%s writes %s = %s." % (NAMES[0], pair_over(p),
                                          pair_over(q, None, True)),
                  "Correct the mistake."],
        "%s = %s" % (pair_over(p), pair_over(q)),
        ["One fraction is upside down. Both sides must be on top, or both "
         "sines."], lettered(names, views[3]))]


def s05_equations(rng):
    link = pair_cases(rng)
    (one, side), (two, long), (at_b, ac, bc), _ = link
    figs = [row[0].draw(row[1], row[2], view=row[3])
            for row in pair_figures(link)]
    return [
        question("equation", "Write an equation with x on top.",
                 side_rule("x", one[1], side, one[0]),
                 ["x goes with %d°, and %d goes with %d°." % (
                     one[1], side, one[0])], figs[0]),
        question("equation", "Write an equation with x on top.",
                 side_rule("x", two[0], long, two[2]),
                 ["x goes with %d°, and %d goes with %d°." % (
                     two[0], long, two[2])], figs[1]),
        question("equation", "Write an equation with sin(x) on top.",
                 angle_rule("x", bc, at_b, ac),
                 ["x goes with %d, and %d° goes with %d." % (bc, at_b, ac)],
                 figs[2]),
        question("reason", ["%s writes this for the last triangle." % NAMES[4],
                            "%d/sin(x) = %d/sin(%d°)" % (bc, ac, at_b),
                            "Is this right? Which way up is easier to solve? "
                            "Explain why."],
                 "It is right, but it is easier with sin(x) on top. Then you "
                 "only need to multiply both sides by %d." % bc,
                 [angle_rule("x", bc, at_b, ac),
                  "sin(x) = (%d × sin(%d°))/%d" % (bc, at_b, ac)]),
    ]


def s06_subject(rng):
    if rng is None:
        k, top, low = 4, 7, 5
        tenth, other, eight = 6, 4, 8
        p, q, r, s, t, u = 60, 8, 40, 12, 75, 35
    else:
        k, top, low = (rng.randint(2, 9), rng.randint(3, 9),
                       rng.choice((2, 4, 5, 10)))
        tenth, other = rng.sample((2, 3, 4, 5, 6, 8, 9), 2)
        eight = rng.randint(3, 15)
        need((F(tenth, other) * eight).denominator in (1, 2, 4, 5))
        p, r, t, u = rng.sample(range(25, 88), 4)
        q, s = rng.randint(4, 18), rng.randint(4, 18)
    tidy = lambda value: "%g" % float(value)
    answer = F(k * top, low)
    found = F(tenth * eight, other)
    return [
        question("subject", ["x/%d = %d/%d" % (k, top, low), "Find x."],
                 "x = " + tidy(answer),
                 ["Multiply both sides by %d." % k,
                  "x = (%d × %d)/%d = %d/%d" % (k, top, low, k * top, low)]),
        question("subject", ["x/0.%d = %d/0.%d" % (tenth, eight, other),
                             "Find x."], "x = " + tidy(found),
                 ["Multiply both sides by 0.%d." % tenth,
                  "x = (0.%d × %d)/0.%d = %d/%d" % (
                      tenth, eight, other, tenth * eight, other)]),
        question("subject", [side_rule("x", p, q, r),
                             "Make x the subject."],
                 "x = (%d × sin(%d°))/sin(%d°)" % (q, p, r),
                 ["Multiply both sides by sin(%d°)." % p]),
        question("subject", ["%d/sin(%d°) = x/sin(%d°)" % (s, t, u),
                             "Make x the subject."],
                 "x = (%d × sin(%d°))/sin(%d°)" % (s, u, t),
                 ["Multiply both sides by sin(%d°)." % u]),
    ]


# ---- 7 to 9: finding sides ------------------------------------------

def s07_sides(rng):
    if rng is None:
        rows = [((40, 60, 80), "A", 8, "B"), ((75, 35, 70), "A", 12, "B"),
                ((42, 70, 68), "C", 15, "A"), ((43, 55, 82), "B", 11, "C")]
        views = ({}, {"flip": True}, {}, {"turn": 180})
    else:
        rows, views = [], [look(rng) for _ in range(4)]
        for index in range(4):
            known, find = rng.sample("ABC", 2)
            rows.append((sizes(rng, 30, 84, index == 2), known,
                         rng.randint(5, 18), find))
    found = []
    for index, ((angles, known, side, find), view) in enumerate(
            zip(rows, views)):
        shape = Pairs("ABC", angles, known, side).legible()
        need(shape.angles[known] != shape.angles[find])
        clear(shape.sides[find])
        found.append(question(
            "side", "Find x.", "x = " + cm(shape.sides[find]),
            side_steps("x", shape.angles[find], side, shape.angles[known]),
            shape.draw({known: side, find: "x"},
                       {n: "%d°" % shape.angles[n] for n in (known, find)},
                       ("opposite", known) if index == 0 else None, view)))
    return found


def s08_predict(rng):
    if rng is None:
        one, two = ((30, 70, 80), 6), ((80, 35, 65), 14)
        same, equal, blunt, long = 52, 9, (110, 40, 30), 16
        claim, views = 20.4, ({}, {}, {}, {})
    else:
        one, two = ((sizes(rng, 28, 82), rng.randint(5, 16))
                    for _ in range(2))
        need(one[0][1] - one[0][0] > 8 and two[0][0] - two[0][1] > 8)
        same, equal = rng.randint(38, 72), rng.randint(5, 16)
        blunt, long = sizes(rng, blunt=True), rng.randint(9, 18)
        claim = long + rng.randint(12, 48) / 10
        views = [look(rng) for _ in range(4)]
    rows = []
    for (angles, side), view in zip((one, two), views):
        shape = Pairs("ABC", angles, "A", side).legible()
        clear(shape.sides["B"])
        more = angles[1] > angles[0]
        rows.append(question(
            "predict", "Is x more than %d or less than %d? Then find x to 1 "
            "decimal place." % (side, side),
            "%s than %d. x = %s" % ("More" if more else "Less", side,
                                    cm(shape.sides["B"])),
            ["%d° is %s than %d°, so x is %s than %d." % (
                angles[1], "larger" if more else "smaller", angles[0],
                "longer" if more else "shorter", side)]
            + side_steps("x", angles[1], side, angles[0]),
            shape.draw({"A": side, "B": "x"},
                       {"A": "%d°" % angles[0], "B": "%d°" % angles[1]},
                       view=view)))
    if rng is not None and rng.random() < .5:
        rows.reverse()
    level = Pairs("ABC", (same, same, 180 - 2 * same), "A", equal).legible()
    wide = Pairs("ABC", blunt, "A", long).legible()
    clear(wide.sides["B"])
    return rows + [
        question("predict", "Find x. Do not use a calculator.",
                 "x = %d cm" % equal,
                 ["The two angles are equal, so the sides opposite them are "
                  "equal."],
                 level.draw({"A": equal, "B": "x"},
                            {"A": "%d°" % same, "B": "%d°" % same},
                            view=views[2])),
        question("error", ["%s works out that x = %s." % (
            NAMES[5], rounded(claim)),
                           "Explain how you know this is wrong. Then find x "
                           "to 1 decimal place."],
                 "x must be less than %d, because %d° is the largest angle. "
                 "x = %s" % (long, blunt[0], cm(wide.sides["B"])),
                 side_steps("x", blunt[1], long, blunt[0]),
                 wide.draw({"A": long, "B": "x"},
                           {"A": "%d°" % blunt[0], "B": "%d°" % blunt[1]},
                           view=views[3])),
    ]


def s09_third_angle(rng):
    if rng is None:
        rows = [((50, 72, 58), "A", 8, "C"), ((42, 60, 78), "B", 12, "A"),
                ((38, 37, 105), "A", 18, "C"), ((44, 71, 65), "C", 13, "B")]
        views = ({}, {"flip": True}, {}, {})
    else:
        rows, views = [], [look(rng) for _ in range(4)]
        for index in range(4):
            known, find = rng.sample("ABC", 2)
            angles = sizes(rng, 30, 82, index == 2)
            rows.append((angles, known, rng.randint(5, 18), find))
    found = []
    for index, ((angles, known, side, find), view) in enumerate(
            zip(rows, views)):
        shape = Pairs("ABC", angles, known, side).legible()
        clear(shape.sides[find])
        need(len(set(angles)) == 3)
        # The missing angle is opposite the known side, or opposite x.
        hidden = find if index == 0 else known
        shown = [n for n in "ABC" if n != hidden]
        third = "Angle %s = %s" % (hidden, adds(*(
            shape.angles[n] for n in shown)))
        steps = [third] + side_steps("x", shape.angles[find], side,
                                     shape.angles[known])
        fig = shape.draw({known: side, find: "x"},
                         {n: "%d°" % shape.angles[n] for n in shown},
                         view=view)
        if index < 3:
            found.append(question("third", "Find x.",
                                  "x = " + cm(shape.sides[find]), steps,
                                  fig))
            continue
        other, = (n for n in "ABC" if n not in (known, find))
        # Beside the known side, but not opposite it.
        found.append(question(
            "error", ["%s starts with %s." % (NAMES[1], side_rule(
                "x", shape.angles[find], side, shape.angles[other])),
                      "Explain the mistake. Then find x."],
            "%d° is not opposite %d. The angle opposite %d is %d°. x = %s" % (
                shape.angles[other], side, side, shape.angles[known],
                cm(shape.sides[find])), steps, fig))
    return found


# ---- 10 and 11: finding angles ----------------------------------------

def s10_angles(rng):
    if rng is None:
        rows = [(70, 15, 8), (52, 13, 9), (105, 18, 12), (80, 17, 11)]
        views = ({}, {"flip": True}, {}, {})
    else:
        rows, views = [], [look(rng) for _ in range(4)]
        for index in range(4):
            angle = (rng.randint(98, 116) if index == 2 else
                     rng.randint(70, 86) if index == 3 else
                     rng.randint(46, 84))
            long = rng.randint(9, 20)
            rows.append((angle, long, rng.randint(5, long - 2)))
        need(rows[3][1] / rows[3][2] > 1.25)
    found = []
    for index, ((angle, long, short), view) in enumerate(zip(rows, views)):
        # x is opposite the shorter side, so it can only be acute.
        size = clear(arcsin(short * sin(angle) / long))
        names = "ABC" if index != 1 else "PQR"
        shape = Pairs(names, (angle, size, 180 - angle - size), names[0],
                      long).legible()
        fig = shape.draw({names[0]: long, names[1]: short},
                         {names[0]: "%d°" % angle, names[1]: "x"}, view=view)
        steps = angle_steps("x", short, angle, long)
        if index < 3:
            found.append(question("angle", "Find angle x.", "x = " +
                                  deg(size), steps, fig))
            continue
        wrong = long * sin(angle) / short
        found.append(question(
            "error", ["%s writes sin(x) = (%d × sin(%d°))/%d = %s" % (
                NAMES[4], long, angle, short, carried(wrong)),
                      "How do you know this is wrong? Find x."],
            "A sine cannot be more than 1. The two lengths are the wrong way "
            "round. x = %s" % deg(size), steps, fig))
    return found


def s11_completing(rng):
    if rng is None:
        angle, long, short, view = 75, 14, 9, {}
    else:
        angle = rng.choice([rng.randint(48, 84), rng.randint(97, 110)])
        long = rng.randint(9, 20)
        short, view = rng.randint(6, long - 2), look(rng)
    size = clear(arcsin(short * sin(angle) / long))
    rest = clear(180 - angle - size)
    shape = Pairs("ABC", (angle, size, rest), "A", long).legible()
    reach = clear(shape.sides["C"])
    fig = shape.draw({"A": long, "B": short}, {"A": "%d°" % angle},
                     view=view)
    near = int(round(size, -1))
    rough = long * sin(180 - angle - near) / sin(angle)
    need(abs(rough - reach) > .15 and near != round(size))
    exact = carried(size), carried(rest)
    return [
        question("angle", "Find angle B.", deg(size),
                 angle_steps("B", short, angle, long), fig),
        question("angle", "Find angle C.", deg(rest),
                 ["Angle B = %s°" % exact[0],
                  "180° − %d° − %s° = %s°" % (angle, exact[0], exact[1])],
                 fig),
        question("side", "Find AB.", cm(reach),
                 ["Angle C = %s°" % exact[1],
                  "AB/sin(%s°) = %d/sin(%d°)" % (exact[1], long, angle),
                  "AB = " + cm(reach)], fig),
        question("reason", ["%s rounds angle B to %d° before finding angle C "
                            "and AB." % (NAMES[3], near),
                            "What goes wrong? What should %s do instead?" %
                            NAMES[3]],
                 "Angle C and AB both come out wrong. Keep the full value of "
                 "angle B on the calculator, and round only at the end.",
                 ["With %d°, AB would be %s, not %s." % (
                     near, cm(rough), cm(reach))], fig),
    ]


# ---- 12 to 15: one sine, two angles ----------------------------------

def level_arms(size, label=None):
    """Two equal arms whose ends are the same height above the line."""
    x, y = 6 * cos(size), 6 * sin(size)
    points = {"O": (0, 0), "L": (-6, 0), "R": (6, 0), "P": (x, y),
              "Q": (-x, y), "M": (x, 0), "N": (-x, 0)}
    marks = [{"vertices": "ROP", "label": "%d°" % size}]
    if label:
        marks.append({"vertices": "ROQ", "label": label, "accent": True})
    return figure(
        points, [segment("LR"), segment("OP"), segment("OQ"),
                 segment("PM", "guide"), segment("QN", "guide")],
        names_visible="OPQR", angles=marks,
        ticks=[{"edges": ["OP", "OQ"]}])


def s12_same_sine(rng):
    if rng is None:
        first, second, half, third = 40, 25, (30, "½"), 72
    else:
        first, second = rng.randint(28, 62), rng.randint(12, 80)
        half = rng.choice(((30, "½"), (60, "√3/2"), (45, "1/√2")))
        third = rng.randint(21, 96)
        need(first != second and third != 50 and abs(first - 45) > 1)
    size = clear(arcsin(third / 100))
    text = "%.3f" % sin(second)
    return [
        question("same_sine", ["OP and OQ are the same length. P and Q are "
                               "the same height above the line.",
                               "Angle ROP = %d°. Find angle ROQ." % first],
                 "%d°" % (180 - first),
                 ["The two arms make equal angles with the line.",
                  "180° − %d° = %d°" % (first, 180 - first)],
                 level_arms(first), level_arms(first, "%d°" % (180 - first))),
        question("same_sine", ["sin(%d°) = %s to 3 decimal places." % (
            second, text),
                               "Write sin(%d°) to 3 decimal places. Do not "
                               "use a calculator." % (180 - second)], text,
                 ["%d° + %d° = 180°, so the sines are equal." % (
                     second, 180 - second)]),
        question("same_sine", "sin(x) = %s. Find both possible values of x. "
                 "Do not use a calculator." % half[1],
                 "x = %d° or x = %d°" % (half[0], 180 - half[0]),
                 ["180° − %d° = %d°" % (half[0], 180 - half[0])]),
        question("error", ["sin(x) = 0.%02d. %s uses a calculator and says "
                           "that x can only be %s." % (third, NAMES[4],
                                                       deg(size)),
                           "What has %s missed?" % NAMES[4]],
                 "There is another angle with the same sine: 180° − %s = %s"
                 % (deg(size), deg(180 - float(rounded(size)))),
                 ["The calculator only gives the acute angle."]),
    ]


def reach_figure(angle, other, radius, found=False):
    """A ray from A, and every point that is one radius from C."""
    c = other * cos(angle), other * sin(angle)
    line = max(c[0] + radius, c[0]) + other * .35
    points = {"A": (0, 0), "C": c, "R": (line, 0),
              "T": (c[0] + radius * cos(50), c[1] + radius * sin(50)),
              "D": (c[0], 0),
              "U": (line - .07 * other, .04 * other),
              "V": (line - .07 * other, -.04 * other)}
    rows = [segment("AR"), segment("RU"), segment("RV"),      # an arrow head
            segment("AC", label=str(other), away="R"),
            segment("CT", "guide", str(radius), away="A")]
    dots, names = ["A", "C"], "AC"
    if found:
        height = other * sin(angle)
        gap = radius ** 2 - height ** 2
        spots = [0.0] if abs(gap) < 1e-9 else (
            [] if gap < 0 else [-math.sqrt(gap), math.sqrt(gap)])
        spots = [c[0] + s for s in spots if c[0] + s > 1e-9]
        if radius > other:             # the other crossing is behind A
            points["W"] = c[0] - math.sqrt(gap), 0
            rows.append(segment("AW", "guide"))
        for name, x in zip("PQ", spots):
            points[name] = x, 0
            rows.append(segment("C" + name, "highlight"))
            dots.append(name)
    return figure(points, rows, names_visible=names,
                  angles=["RAC"] if found else [
                      {"vertices": "RAC", "label": "%d°" % angle}],
                  circles=["CT"], dots=dots)


def s13_how_many(rng):
    if rng is None:
        other, reaches, order = 10, (4, 5, 7, 12), (0, 1, 2, 3)
    else:
        other = rng.randrange(8, 17, 2)
        half = other // 2
        reaches = (rng.randint(max(2, half - 3), half - 1), half,
                   rng.randint(half + 1, other - 1),
                   rng.randint(other + 2, other + 5))
        need(reaches[2] <= .85 * other and reaches[3] >= 1.15 * other)
        order = rng.sample(range(4), 4)
    height = other // 2
    results = (
        ("None. The circle does not reach the ray, so there is no triangle.",
         "BC is too short. %d is less than %d." % (reaches[0], height)),
        ("One. The circle just touches the ray, so there is one triangle.",
         "Angle B is 90° in this triangle."),
        ("Two. The circle crosses the ray twice, so there are two different "
         "triangles.", "Both positions are %d cm from C." % reaches[2]),
        ("One. The circle crosses the ray once, so there is one triangle.",
         "BC is longer than AC, so the other crossing is behind A."))
    rows = []
    for size, (result, why) in zip(reaches, results):
        rows.append(question(
            "how_many", ["BC = %d cm. How many positions are possible for B "
                         "on the ray?" % size], result,
            ["The shortest distance from C to the ray is %d × sin(30°) = %d "
             "cm." % (other, height), why], reach_figure(30, other, size),
            reach_figure(30, other, size, True)))
    return [rows[index] for index in order]


def ambiguous(angle, opposite, other):
    """Both triangles, clear enough to draw and to round."""
    made = from_two_sides(angle, opposite, other)
    need(len(made) == 2)
    for shape in made:
        shape.legible(15)
        clear(shape.angles["B"])
        clear(shape.angles["C"])
        clear(shape.sides["C"])
    need(made[1].angles["B"] - made[0].angles["B"] > 24)
    return made


def two_triangles(angle, opposite, other, marked=False):
    """G1: both triangles at one scale, with A and C where they were.

    marked draws attention to B. Its size has no room in the thin triangle.
    """
    return comparison([shape.draw(
        {"A": opposite, "B": other},
        None if marked and shape.angles["B"] > 90 else {"A": "%d°" % angle},
        ("angle", "B") if marked else None)
        for shape in ambiguous(angle, opposite, other)])


def s14_both(rng):
    angle, near, far = (30, 7, 10) if rng is None else (
        30, rng.randint(4, 14), rng.randint(6, 19))
    need(rng is None or near < far)
    sharp, blunt = ambiguous(angle, near, far)
    value = F(far, 2 * near)
    given = "In triangle ABC, angle A = %d°, AC = %d cm and BC = %d cm." % (
        angle, far, near)
    sizes_ = [shape.angles["B"] for shape in (sharp, blunt)]
    plain_fig = two_triangles(angle, near, far)
    marked = two_triangles(angle, near, far, True)
    exact = lambda size: carried(size) + "°"
    rest = [shape.angles["C"] for shape in (sharp, blunt)]
    return [
        question("both", [given, "Find sin(B) as a fraction."],
                 "sin(B) = %s" % value,
                 ["sin(B)/%d = sin(%d°)/%d" % (far, angle, near),
                  "sin(B) = (%d × ½)/%d" % (far, near)]),
        question("both", [given, "Two different triangles fit. Find both "
                          "possible sizes of angle B."],
                 "%s or %s" % (deg(sizes_[0]), deg(sizes_[1])),
                 ["sin(B) = %s" % value,
                  "180° − %s = %s" % (exact(sizes_[0]), exact(sizes_[1]))],
                 plain_fig, marked),
        question("both", [given, "Find both possible sizes of angle C."],
                 "%s or %s" % (deg(rest[0]), deg(rest[1])),
                 ["180° − %d° − %s = %s" % (angle, exact(b), exact(c))
                  for b, c in zip(sizes_, rest)], plain_fig, marked),
        question("both", [given, "Find both possible lengths of AB."],
                 "%s or %s" % (cm(sharp.sides["C"]), cm(blunt.sides["C"])),
                 ["Angle C = %s or %s" % (exact(rest[0]), exact(rest[1])),
                  "AB = (%d × sin(C))/sin(%d°)" % (near, angle)],
                 plain_fig, marked),
    ]


def s15_which_work(rng):
    if rng is None:
        (a, long, short), wide = (70, 15, 8), (110, 16, 9)
        two, none = (30, 8, 13), (45, 6, 10)
        views, turned = [{}] * 2, False
    else:
        long, width = rng.randint(10, 19), rng.randint(10, 19)
        a, short = rng.randint(48, 84), rng.randint(6, long - 2)
        wide = rng.randint(97, 118), width, rng.randint(6, width - 2)
        far, reach = rng.randint(8, 19), rng.randint(9, 19)
        two = rng.randint(28, 50), rng.randint(5, far - 1), far
        none = rng.randint(35, 70), rng.randint(4, reach - 2), reach
        views, turned = [look(rng) for _ in range(2)], rng.random() < .5
    size = clear(arcsin(short * sin(a) / long))
    other = 180 - float(rounded(size))
    need(a + other > 181)
    shape = Pairs("ABC", (a, size, 180 - a - size), "A", long).legible()
    flat = clear(arcsin(wide[2] * sin(wide[0]) / wide[1]))
    second = Pairs("ABC", (wide[0], flat, 180 - wide[0] - flat), "A",
                   wide[1]).legible()
    sharp, blunt = (one.angles["B"] for one in ambiguous(*two))
    need(none[2] * sin(none[0]) / none[1] > 1.04)
    given = "In triangle ABC, angle A = %d°, BC = %d cm and AC = %d cm."
    ask = "Find every possible size of angle B. If there is no triangle, " \
        "explain why."
    sine = lambda row: "sin(B) = (%d × sin(%d°))/%d = %s" % (
        row[2], row[0], row[1], carried(row[2] * sin(row[0]) / row[1]))
    last = [
        question("possible", [given % two, ask], "%s or %s" % (
            deg(sharp), deg(blunt)),
                 [sine(two), "%d° + %s is less than 180°, so both work." % (
                     two[0], deg(blunt))], None, two_triangles(*two, True)),
        question("possible", [given % none, ask], "There is no triangle. "
                 "sin(B) would be more than 1.",
                 [sine(none), "BC is too short to reach the line from A."]),
    ]
    return [
        question("reject", ["The sine rule gives angle B = %s or %s." % (
            deg(size), deg(other)),
                            "Only one of these works in this triangle. Which "
                            "one? Explain why."],
                 "%s. The other is too big, because %d° + %s = %s, which is "
                 "more than 180°." % (deg(size), a, deg(other),
                                      deg(a + other)),
                 ["The angles of a triangle add up to 180°."],
                 shape.draw({"A": long, "B": short}, {"A": "%d°" % a},
                            view=views[0])),
        question("reject", "Explain why angle B must be acute. Then find "
                 "angle B.",
                 "Angle A is obtuse, and there is no room for another "
                 "obtuse angle. Angle B = %s" % deg(flat),
                 angle_steps("B", wide[2], wide[0], wide[1]),
                 second.draw({"A": wide[1], "B": wide[2]},
                             {"A": "%d°" % wide[0]}, view=views[1])),
    ] + (last[::-1] if turned else last)


# ---- 16 and 17: more than one triangle --------------------------------

def quad_case(rng):
    """ABCD with diagonal AC: AB, then angles at A, B, and at A, C."""
    if rng is None:
        return (9, 45, 70, 40, 80), {}
    row = (rng.randint(6, 15), rng.randint(38, 70), rng.randint(48, 86),
           rng.randint(36, 70), rng.randint(40, 84))
    made = quad_shape(row)
    for shape in made[:2]:
        shape.legible(34)
        for length in shape.sides.values():
            clear(length)
    need(row[1] + row[3] < 158 and abs(row[1] - row[3]) > 1)
    need(made[0].angles["C"] + row[4] < 164)
    need(len({row[1], row[2], made[0].angles["C"]}) == 3)
    need(len({row[3], row[4], made[1].angles["D"]}) == 3)
    quad_totals(row)
    return row, look(rng)


def quad_shape(row):
    ab, a, b, d_a, d_c = row
    low = Pairs("ACB", (a, 180 - a - b, b), "C", ab)
    ac = low.sides["B"]
    high = Pairs("ACD", (d_a, d_c, 180 - d_a - d_c), "D", ac)
    points = dict(high.points)
    x, y = low.points["B"]
    points["B"] = x, -y
    return low, high, points


def quad_totals(row):
    """The perimeter, and the areas of ABC and ACD."""
    ab, a, _, d_a, _ = row
    low, high, _ = quad_shape(row)
    ac, ad = low.sides["B"], high.sides["C"]
    one, two = ab * ac * sin(a) / 2, ac * ad * sin(d_a) / 2
    clear(one + two)
    return clear(ab + low.sides["A"] + high.sides["A"] + ad), one, two


def quad_draw(row, view, shaded=True, angles=True, diagonal=True):
    low, high, points = quad_shape(row)
    ab, a, b, d_a, d_c = row
    rows = [segment("AB", label=str(ab), away="C"), segment("BC"),
            segment("CD"), segment("AD")]
    if diagonal:
        rows.append(segment("AC"))
    return figure(
        shapes.transform(points, view.get("turn", 0),
                         view.get("flip", False)), rows,
        names_visible="ABCD",
        angles=[{"vertices": v, "label": "%d°" % size} for v, size in (
            ("BAC", a), ("ABC", b), ("CAD", d_a), ("ACD", d_c))],
        fills=[{"vertices": "ABC", "tone": "green"},
               {"vertices": "ACD", "tone": "peach"}] if shaded else ())


def s16_shared(rng):
    row, view = quad_case(rng)
    ab, a, b, d_a, d_c = row
    low, high, _ = quad_shape(row)
    fig = quad_draw(row, view)
    c, d = low.angles["C"], high.angles["D"]
    bc, ac = low.sides["A"], low.sides["B"]
    cd, ad = high.sides["A"], high.sides["C"]
    total, one, two = quad_totals(row)
    return [
        question("shared", "Use triangle ABC to find AC.", cm(ac),
                 ["Angle ACB = " + adds(a, b)] + side_steps("AC", b, ab, c),
                 fig),
        question("shared", "Find CD.", cm(cd),
                 ["AC = %s" % carried(ac), "Angle ADC = " + adds(d_a, d_c),
                  "CD/sin(%d°) = AC/sin(%d°)" % (d_a, d), "CD = " + cm(cd)],
                 fig),
        question("around", "Find the perimeter of ABCD.", cm(total),
                 ["BC = %s, CD = %s and AD = %s" % (
                     carried(bc), carried(cd), carried(ad)),
                  "%d + BC + CD + AD = %s" % (ab, cm(total)),
                  "AC is inside the shape, so leave it out."], fig),
        question("around", "Find the area of ABCD.", "%s cm²" % rounded(
            one + two),
                 ["AC = %s and AD = %s" % (carried(ac), carried(ad)),
                  "½ × %d × AC × sin(%d°) = %s" % (ab, a, carried(one)),
                  "½ × AC × AD × sin(%d°) = %s" % (d_a, carried(two))], fig),
    ]


def s17_crossing(rng):
    if rng is None:
        angle, ac, bc, cd, ce, view = 58, 20, 26, 12, 15, {}
    else:
        angle, ac, bc = (rng.randint(46, 76), rng.randint(14, 24),
                         rng.randint(18, 32))
        cd, ce, view = rng.randint(9, 18), rng.randint(9, 18), look(rng)
        need(bc > ac + 1 and cd != ce)
    size = clear(arcsin(ac * sin(angle) / bc))
    turn = clear(180 - angle - size)
    need(50 <= turn <= 125 and abs(turn - 90) > 3)
    shape = Pairs("ABC", (angle, size, turn), "A", bc).legible()
    clear(shape.sides["C"])
    ax, ay = shape.points["A"]
    bx, by = shape.points["B"]
    cx, cy = shape.points["C"]
    points = {"A": (ax, ay), "B": (bx, by), "C": (cx, cy),
              "D": (cx + (cx - ax) * cd / ac, cy + (cy - ay) * cd / ac),
              "E": (cx + (cx - bx) * ce / bc, cy + (cy - by) * ce / bc)}
    square = cd ** 2 + ce ** 2 - 2 * cd * ce * cos(turn)
    de = clear(math.sqrt(square))
    one, two = ac * bc * sin(turn) / 2, cd * ce * sin(turn) / 2
    area = clear(one + two)
    fig = figure(
        shapes.transform(points, view.get("turn", 0),
                         view.get("flip", False)),
        [segment("AB"), segment("AC", label=str(ac), away="B"),
         segment("BC", label=str(bc), away="A"),
         segment("CD", label=str(cd), away="E"),
         segment("CE", label=str(ce), away="D"), segment("DE")],
        names_visible="ABCDE",
        angles=[{"vertices": "BAC", "label": "%d°" % angle}],
        fills=[{"vertices": "ABC", "tone": "green"},
               {"vertices": "CDE", "tone": "peach"}])
    exact = carried(turn)
    return [
        question("crossing", "Find angle ABC.", deg(size),
                 angle_steps("B", ac, angle, bc), fig),
        question("crossing", "Find angle DCE. Give a reason.",
                 "%s. It is vertically opposite angle ACB." % deg(turn),
                 ["Angle ABC = %s°" % carried(size),
                  "180° − %d° − %s° = %s°" % (angle, carried(size), exact)],
                 fig),
        question("crossing", "Find DE. Use the cosine rule.", cm(de),
                 ["Angle DCE = %s°" % exact,
                  "DE² = %d² + %d² − 2 × %d × %d × cos(DCE)" % (
                      cd, ce, cd, ce),
                  "DE² = %s" % carried(square)], fig),
        question("crossing", "Find the total area of the two triangles.",
                 "%s cm²" % rounded(area),
                 ["½ × %d × %d × sin(ACB) = %s" % (ac, bc, carried(one)),
                  "½ × %d × %d × sin(DCE) = %s" % (cd, ce, carried(two))],
                 fig),
    ]


# ---- 18 and 19: bearings ----------------------------------------------

def three(bearing):
    return bearings_model.three_figure(bearing % 360) + "°"


class Sighting:
    """C is seen from A and from B. side is 1 when C is to the right of AB."""

    norths = "AB"

    def __init__(self, course, ab, at_a, at_b, side):
        self.course, self.ab, self.side = course % 360, ab, side
        self.at_a, self.at_b, self.at_c = at_a, at_b, 180 - at_a - at_b
        self.from_a = (course + side * at_a) % 360
        self.from_b = (course + 180 - side * at_b) % 360
        need(self.at_c >= 35 and 30 <= min(at_a, at_b))
        self.ac = ab * sin(at_b) / sin(self.at_c)
        self.bc = ab * sin(at_a) / sin(self.at_c)
        a = (0, 0)
        b = bearings_model.destination(a, self.course, ab)
        c = bearings_model.destination(a, self.from_a, self.ac)
        self.places = [bearings.place(n, *p) for n, p in zip("ABC",
                                                            (a, b, c))]
        xs, ys = zip(a, b, c)
        size = max((max(xs) - min(xs)) / 2, max(ys) - min(ys))
        height = min(self.ab * self.ac, self.ab * self.bc,
                     self.ac * self.bc)
        need(height * sin(max(at_a, at_b, self.at_c))
             / max(self.ab, self.ac, self.bc) > .42 * size)
        need(self.ab > .68 * max(self.ac, self.bc))   # room for both angles
        # Each ray keeps clear of the two north lines.
        for ray in (self.course, self.from_a, self.course + 180,
                    self.from_b):
            need(18 <= ray % 360 <= 342)
        # A north line inside an angle leaves room for the label beside it.
        for ray, size in ((self.course, at_a), (self.from_b, at_b)):
            split = (-ray * side) % 360 if ray != 0 else 0
            need(split >= size or max(split, size - split) >= 45)

    def map(self, inside=False):
        arcs = [{"at": "A", "from": self.course, "to": "C",
                 "label": "%d°" % self.at_a},
                {"at": "B", "from": self.from_b, "to": "A",
                 "label": "%d°" % self.at_b}] if inside else []
        return bearings.bearing_map(
            self.places, legs=[bearings.leg("A", "B", "plain"),
                               bearings.leg("A", "C", "plain"),
                               bearings.leg("B", "C", "plain")],
            norths=[bearings.north_at(n) for n in self.norths],
            arcs=arcs)

    def gap(self, name, first, second):
        """The working for an angle between two bearings."""
        high, low = max(first, second), min(first, second)
        if high - low <= 180:
            return "Angle %s = %d° − %d° = %d°" % (name, high, low,
                                                   high - low)
        return "Angle %s = %d° + %d° = %d°" % (name, 360 - high, low,
                                               360 - high + low)

    def angle_steps(self):
        back = (self.course + 180) % 360
        return ["The bearing of A from B is %s." % three(back),
                self.gap("BAC", self.course, self.from_a),
                self.gap("ABC", back, self.from_b),
                "Angle ACB = " + adds(self.at_a, self.at_b)]


def sighting(rng, course=None):
    for _ in range(300):
        try:
            return Sighting(
                rng.randrange(20, 340, 5) if course is None else course,
                rng.randint(8, 24), rng.randrange(30, 105, 5),
                rng.randrange(30, 105, 5), rng.choice((1, -1)))
        except ValueError:
            continue
    need(False)


def sighting_case(rng):
    if rng is None:
        return Sighting(60, 12, 40, 60, 1)
    found = sighting(rng)
    clear(found.ac)
    clear(found.bc)
    need(len({found.at_a, found.at_b, found.at_c}) == 3)
    return found


def seen(case):
    return ("B is on a bearing of %s from A. C is on a bearing of %s from A "
            "and %s from B." % (three(case.course), three(case.from_a),
                                three(case.from_b)))


def s18_bearings(rng):
    case = sighting_case(rng)
    steps, fig, worked = case.angle_steps(), case.map(), case.map(True)
    given = seen(case)
    known = given + " AB = %d km." % case.ab
    return [
        question("bearings", [given, "Find angle BAC and angle ABC."],
                 "Angle BAC = %d° and angle ABC = %d°" % (case.at_a,
                                                         case.at_b),
                 steps[:3], fig, worked),
        question("bearings", [given, "Find angle ACB."], "%d°" % case.at_c,
                 steps[1:], fig, worked),
        question("distance", [known, "Find AC."], rounded(case.ac) + " km",
                 steps[1:] + side_steps("AC", case.at_b, case.ab, case.at_c,
                                        "km"), fig, worked),
        question("distance", [known, "Find BC."], rounded(case.bc) + " km",
                 steps[1:] + side_steps("BC", case.at_a, case.ab, case.at_c,
                                        "km"), fig, worked),
    ]


def s19_navigation(rng):
    if rng is None:
        cases = [Sighting(90, 15, 50, 60, -1), North(20, 55, 60, 1),
                 Sighting(70, 18, 40, 60, 1), Sighting(90, 10, 55, 50, -1)]
        who = NAMES[3], "lighthouse"
    else:
        cases = [sighting(rng, 90),
                 North(rng.randint(8, 24), rng.randrange(35, 85, 5),
                       rng.randrange(35, 85, 5), rng.choice((1, -1))),
                 sighting(rng), sighting(rng, 90)]
        need(cases[0].ab != cases[3].ab and cases[2].course != 90)
        who = NAMES[3], rng.choice(("lighthouse", "church", "windmill",
                                    "mast", "castle"))
    for case in cases:
        clear(case.ac)
        clear(case.bc)
    one, two, last, four = cases
    # Taking the bearing itself as the angle is only tempting past 180°.
    need(four.from_b > 180)
    thing = "A %s, C, is on a bearing of %s from A and %s from B."
    seen_from = lambda case: thing % (who[1], three(case.from_a),
                                      three(case.from_b))
    row = lambda case, place, find: question(
        "distance", [place, seen_from(case), "Find %s." % find],
        rounded(case.ac if find == "AC" else case.bc) + " km",
        case.angle_steps()[1:] + side_steps(
            find, case.at_b if find == "AC" else case.at_a, case.ab,
            case.at_c, "km"), None, case.map(True))
    return [
        row(one, "B is %d km due east of A." % one.ab, "AC"),
        row(two, "B is %d km due north of A." % two.ab, "BC"),
        row(last, "B is %d km from A, on a bearing of %s." % (
            last.ab, three(last.course)), "AC"),
        question("error", [
            "B is %d km due east of A." % four.ab, seen_from(four),
            "%s uses %d° as angle ABC. Explain the mistake. Then find BC." % (
                who[0], four.from_b)],
            "%d° is a bearing, measured from north. Angle ABC = %d°. BC = %s "
            "km" % (four.from_b, four.at_b, rounded(four.bc)),
            four.angle_steps()[1:] + side_steps(
                "BC", four.at_a, four.ab, four.at_c, "km"), None,
            four.map(True)),
    ]


class North(Sighting):
    """B is due north of A, so the line AB is the north line."""

    norths = "B"

    def __init__(self, ab, at_a, at_b, side):
        self.course, self.ab, self.side = 0, ab, side
        self.at_a, self.at_b, self.at_c = at_a, at_b, 180 - at_a - at_b
        need(self.at_c >= 35)
        self.from_a = (side * at_a) % 360
        self.from_b = (180 - side * at_b) % 360
        self.ac = ab * sin(at_b) / sin(self.at_c)
        self.bc = ab * sin(at_a) / sin(self.at_c)
        c = bearings_model.destination((0, 0), self.from_a, self.ac)
        self.places = [bearings.place("A", 0, 0), bearings.place("B", 0, ab),
                       bearings.place("C", *c)]

    def angle_steps(self):
        inside = lambda size: (size if size <= 180 else 360 - size)
        a, b = self.from_a, self.from_b
        return ["AB is the north line from A.",
                "Angle BAC = %d°" % a if a < 180 else
                "Angle BAC = 360° − %d° = %d°" % (a, inside(a)),
                "Angle ABC = 180° − %d° = %d°" % (b, self.at_b) if b < 180
                else "Angle ABC = %d° − 180° = %d°" % (b, self.at_b),
                "Angle ACB = " + adds(self.at_a, self.at_b)]


# ---- 20 and 21: review and challenge ---------------------------------

def s20_review(rng):
    if rng is None:
        one, two, around, last = ((46, 71, 63), 13), (105, 18, 12), (
            (38, 57, 85), 16), (32, 8, 12)
        views = ({}, {"flip": True}, {})
    else:
        one = sizes(rng, 32, 84), rng.randint(6, 18)
        long = rng.randint(10, 20)
        two = (rng.choice((rng.randint(97, 114), rng.randint(60, 84))), long,
               rng.randint(6, long - 2))
        around = sizes(rng, 34, 82), rng.randint(8, 20)
        far = rng.randint(9, 19)
        last = rng.randint(26, 48), rng.randint(6, far - 1), far
        views = [look(rng) for _ in range(3)]
    first = Pairs("ABC", one[0], "A", one[1]).legible()
    clear(first.sides["B"])
    size = clear(arcsin(two[2] * sin(two[0]) / two[1]))
    second = Pairs("ABC", (180 - two[0] - size, two[0], size), "B",
                   two[1]).legible()
    third = Pairs("ABC", around[0], "C", around[1]).legible()
    total = clear(sum(third.sides.values()))
    sharp, blunt = (s.angles["B"] for s in ambiguous(*last))
    a, b, c = around[0]
    return [
        question("review", "Find AC.", cm(first.sides["B"]),
                 side_steps("AC", one[0][1], one[1], one[0][0]),
                 first.draw({"A": one[1]}, {
                     "A": "%d°" % one[0][0], "B": "%d°" % one[0][1]},
                     view=views[0])),
        question("review", "Find angle C.", deg(size),
                 angle_steps("C", two[2], two[0], two[1]),
                 second.draw({"B": two[1], "C": two[2]},
                             {"B": "%d°" % two[0]}, view=views[1])),
        question("review", "Find the perimeter of the triangle.", cm(total),
                 ["Angle C = " + adds(a, b),
                  "BC = (%d × sin(%d°))/sin(%d°) = %s" % (
                      around[1], a, c, carried(third.sides["A"])),
                  "AC = (%d × sin(%d°))/sin(%d°) = %s" % (
                      around[1], b, c, carried(third.sides["B"]))],
                 third.draw({"C": around[1]}, {
                     "A": "%d°" % a, "B": "%d°" % b}, view=views[2])),
        question("review", ["In triangle ABC, angle A = %d°, BC = %d cm and "
                            "AC = %d cm." % last,
                            "%s says that angle B must be %s. Is %s right?" %
                            (NAMES[0], deg(sharp), NAMES[0])],
                 "No. Angle B could also be %s." % deg(blunt),
                 ["%s and %s have the same sine." % (deg(sharp), deg(blunt)),
                  "%d° + %s is less than 180°, so both work." % (
                      last[0], deg(blunt))], None,
                 two_triangles(*last, True)),
    ]


# Angles, and the sides in terms of the shortest, x. Then what the perimeter
# adds up to: whole and root parts for each x.
FAMILIES = (
    ((30, 60, 90), "√3x and 2x", (3, 1, 3),
     ("The sines of the angles are ½, √3/2 and 1.",
      "They are in the ratio 1 : √3 : 2, and so are the sides.")),
    ((45, 45, 90), "x and √2x", (2, 1, 2),
     ("The sines of the angles are 1/√2, 1/√2 and 1.",
      "They are in the ratio 1 : 1 : √2, and so are the sides.")),
    ((30, 30, 120), "x and √3x", (2, 1, 3),
     ("The sines of the angles are ½, ½ and √3/2.",
      "They are in the ratio 1 : 1 : √3, and so are the sides.")),
)


def s21_challenge(rng):
    if rng is None:
        first, second, times, far, near, reach = (
            FAMILIES[0], FAMILIES[0], 6, 14, 8, 12)
    else:
        first, second = rng.choice(FAMILIES), rng.choice(FAMILIES)
        times, far = rng.randint(3, 12), rng.randrange(8, 32, 2)
        reach = rng.randrange(8, 26, 2)
        near = rng.randint(reach // 2 + 1, reach - 1)
        need(near < reach * .95)
    names = "%d°, %d° and %d°"
    whole, roots, root = second[2]
    ambiguous(30, near, reach)
    surd = "%d√%d" % (times * roots, root)
    half = reach // 2
    return [
        question("challenge", ["A triangle has angles of %s. A side opposite "
                               "a %d° angle has length x." % (
                                   names % first[0], first[0][0]),
                               "Use the sine rule to write the other two "
                               "sides in terms of x."], first[1],
                 list(first[3])),
        question("challenge", ["A triangle has angles of %s. Its perimeter is "
                               "%d + %s cm." % (names % second[0],
                                                whole * times, surd),
                               "Find the length of its shortest side."],
                 "%d cm" % times,
                 ["The sides are x, %s." % second[1],
                  "x(%d + √%d) = %d(%d + √%d)" % (
                      whole, root, times, whole, root)]),
        question("challenge", ["In triangle ABC, angle A = 30° and AC = %d "
                               "cm." % far,
                               "For which lengths of BC can you draw two "
                               "different triangles?"],
                 "BC is more than %d cm and less than %d cm." % (
                     far // 2, far),
                 ["The shortest distance from C to the line is %d × ½ = %d "
                  "cm. BC must be longer." % (far, far // 2),
                  "If BC is %d cm or more, the second triangle disappears." %
                  far], None, reach_figure(
                      30, far, round(far * .7), True)),
        question("challenge", ["In triangle ABC, angle A = 30°, AC = %d cm "
                               "and BC = %d cm. Two different triangles fit."
                               % (reach, near),
                               "Prove that the two possible lengths of AB add "
                               "up to %d√3 cm." % reach],
                 "Let D be the foot of the perpendicular from C to the line "
                 "AB. BC is the same length both times, so D is halfway "
                 "between the two positions of B. The two lengths add up to "
                 "2 × AD = 2 × %d√3 = %d√3 cm." % (half, reach),
                 ["AD = %d × cos(30°) = %d√3 cm" % (reach, half)], None,
                 reach_figure(30, reach, near, True)),
    ]


# ---- Assembly ---------------------------------------------------------

BUILDERS = (
    s01_opposite, s02_complete, s03_why, s04_letters, s05_equations,
    s06_subject, s07_sides, s08_predict, s09_third_angle, s10_angles,
    s11_completing, s12_same_sine, s13_how_many, s14_both, s15_which_work,
    s16_shared, s17_crossing, s18_bearings, s19_navigation, s20_review,
    s21_challenge)


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")
    yield from ladder_kit.vary(
        KEY, BUILDERS, plan.STAGES, seed, plan.expected_form, attempts=900)
