"""Cosine rule v1: from the V and Pythagoras to sides, angles and proof.

Role: generate · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_COSINE_RULE.txt. Every builder takes rng: None returns the
authored Set A; a Random gives a fresh set that keeps each question's purpose.
Stages 7, 8 and 11 share their triangles. So do 9 and 10, and 15 and 17.
Triangles are trig_vee's and journeys are drawn as in Bearings.
"""

from fractions import Fraction as F
from functools import partial
import math
from random import Random

from . import bearings, bearings_model
from . import geometry_composite as shapes
from . import ladder_kit
from . import trig_cosine_plan as plan
from .geometry_figure import figure, segment
from .triangle_figure import triangle_figure
from .trig_area import look
from .trig_connected_model import carried, clear, rounded
from .trig_vee import Vee, from_sides, need, openings


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

TRIPLES = ((6, 8, 10), (8, 6, 10), (5, 12, 13), (12, 5, 13), (9, 12, 15),
           (12, 9, 15), (8, 15, 17), (15, 8, 17), (12, 16, 20), (16, 12, 20),
           (15, 20, 25), (20, 15, 25), (20, 21, 29), (21, 20, 29),
           (18, 24, 30), (24, 18, 30), (3, 4, 5), (4, 3, 5))
# Arms alike enough for an angle to have room in the drawing.
ROOMY = tuple(t for t in TRIPLES if max(t[:2]) < 2 * min(t[:2]))
THIN = 0.45                            # a journey map's least height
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


def arccos(value):
    return math.degrees(math.acos(value))


def cm(value):
    return rounded(value) + " cm"


def signed(value):
    """−5 with a proper minus sign, for a fraction or a whole number."""
    return str(value).replace("-", "−")


def rule(p, q, degrees, left="x²"):
    return "%s = %d² + %d² − 2 × %d × %d × cos(%d°)" % (left, p, q, p, q,
                                                       degrees)


def cosine_text(p, q, across):
    return "(%d² + %d² − %d²)/(2 × %d × %d)" % (p, q, across, p, q)


def cosine_value(p, q, across):
    return F(p * p + q * q - across * across, 2 * p * q)


def root(square):
    """√52 as 2√13, and √49 as 7."""
    outside = max(n for n in range(1, int(math.sqrt(square)) + 1)
                  if square % (n * n) == 0)
    inside = square // outside ** 2
    if inside == 1:
        return str(outside)
    return "%s√%d" % ("" if outside == 1 else outside, inside)


def written(vee, view=None, vee_look=None, third="x"):
    """The V with its arms and angle, and x for the side across."""
    return vee.draw(str(vee.p), str(vee.q), "%d°" % vee.degrees, third,
                    vee=vee_look, **(view or {}))


def lettered(names, focus=None, view=None, sides=True):
    """A triangle whose sides have the small letters of the corners across."""
    view = view or {}
    corners = dict(zip(names, ((0, 0), (9, 0), (2.6, 6.2))))
    return triangle_figure(
        shapes.transform(corners, view.get("turn", 0),
                         view.get("flip", False)), names,
        sides={n: small(n) for n in names} if sides else None,
        focus=(focus[0], focus[1]) if focus else None)


def small(name):
    """The side across from a corner, in mathematical italics."""
    return ITALIC.get(name, name.lower())


def sides_at(names, corner):
    """The two arms at a corner and the side across, as small letters."""
    others = [n.lower() for n in names if n != corner]
    return others[0], others[1], corner.lower()


# ---- 1 to 5: the V, and what the angle does --------------------------

def s01_arms(rng):
    spots = ("A", "B", "C", "A") if rng is None else [
        rng.choice("ABC") for _ in range(4)]
    sets = ("ABC", "ABC", "ABC", "ABC") if rng is None else [
        rng.choice(SETS) for _ in range(4)]
    corners = [names["ABC".index(spot)] for names, spot in zip(sets, spots)]
    views = ({}, {}, {"turn": 180}, {}) if rng is None else [
        look(rng) for _ in range(4)]
    touch = ["%s%s and %s%s" % (c, a, c, b) for names, c in
             zip(sets, corners) for a, b in [[n for n in names if n != c]]]
    across = ["".join(n for n in names if n != c)
              for names, c in zip(sets, corners)]
    p, q, r = sides_at(sets[2], corners[2])
    u, v, w = sides_at(sets[3], corners[3])
    wrong = sorted((u, w))
    return [
        question("arms", "Which two sides touch angle %s?" % corners[0],
                 touch[0], ["Both sides start at %s." % corners[0]],
                 lettered(sets[0], ("included", corners[0]), views[0],
                          False)),
        question("across", "The coloured sides meet at %s. Which side is "
                 "across from angle %s?" % (corners[1], corners[1]),
                 across[1], ["It is the side that does not touch %s." %
                             corners[1]],
                 lettered(sets[1], ("arms", corners[1]), views[1], False)),
        question("letters", "Name the two arms at angle %s and the side "
                 "across from it. Use the small letters." % corners[2],
                 "The arms are %s and %s. Side %s is across." % (p, q, r),
                 ["Side %s is opposite angle %s." % (r, corners[2])],
                 lettered(sets[2], None, views[2])),
        question("error", "%s says that the two arms at angle %s are sides "
                 "%s and %s. Explain the mistake." % (
                     NAMES[2], corners[3], *wrong),
                 "Side %s is across from angle %s. The arms are %s and %s."
                 % (w, corners[3], u, v),
                 ["Side %s does not touch %s." % (w, corners[3])],
                 lettered(sets[3], None, views[3])),
    ]


def s02_complete(rng):
    if rng is None:
        one, two, three, four = (7, 10, 42), (7, 10, 42), (8, 11, 105), (
            9, 12, 14)
        views, order = ({},) * 4, (0, 1, 2, 3)
    else:
        one = rng.randint(5, 9), rng.randint(6, 13), rng.randint(40, 80)
        two = one if rng.random() < .5 else (
            rng.randint(5, 9), rng.randint(10, 14), rng.randint(36, 64))
        three = rng.randint(6, 12), rng.randint(6, 12), rng.randint(98, 122)
        four = rng.randint(7, 12), rng.randint(8, 13), rng.randint(9, 16)
        need(one[0] != one[1] and two[0] < two[1] and three[0] != three[1])
        views = [look(rng) for _ in range(4)]
        order = rng.sample(range(4), 4)
    first = Vee(*one).legible()
    side, far, size = two
    base = side * cos(size) + math.sqrt(
        far ** 2 - (side * math.sin(math.radians(size))) ** 2)
    odd = Vee(base, side, size, "CBA").legible()
    third = Vee(*three, "PQR").legible()
    known = from_sides(*four, "YXZ").legible()
    ask = "Is the V complete? Explain how you know."
    rows = [
        question("complete", ask, "Yes. You know AB, AC and angle A, which "
                 "is between them.", ["The V is at A."],
                 written(first, views[0], None, None)),
        question("complete", ask, "No. You know AB and AC, but the angle you "
                 "know is at B. The angle between them is at A.",
                 ["The V at A needs angle A."],
                 odd.draw(None, str(side), "%d°" % size, str(far),
                          **views[1])),
        question("complete", ask, "Yes. You know PQ, QR and angle Q, which "
                 "is between them.", ["The V is at Q."],
                 written(third, views[2], None, None)),
        question("complete", ask, "No. You do not know an angle. You know "
                 "all three sides.",
                 ["The cosine rule can find an angle from three sides. That "
                  "comes later."],
                 known.draw(str(four[0]), str(four[1]), None, str(four[2]),
                            **views[3])),
    ]
    return [rows[index] for index in order]


def s03_opening(rng):
    p, q, long = (8, 6, 10) if rng is None else rng.choice(
        [t for t in ROOMY if t[0] > 4])
    sharp, blunt = (60, 120) if rng is None else (
        rng.randrange(40, 75, 5), rng.randrange(105, 135, 5))
    vee = lambda size: Vee(p, q, size)
    arms = str(p), str(q)
    return [
        question("opening", "Is BC shorter or longer when the angle is %d° "
                 "than when it is 90°?" % sharp, "Shorter",
                 ["B and C are closer together when the V closes."],
                 openings([vee(sharp), vee(90)], *arms)),
        question("opening", "The angle is 90°. Find BC.", "%d cm" % long,
                 ["Pythagoras: %d² + %d² = %d" % (p, q, long * long),
                  "√%d = %d" % (long * long, long)],
                 written(vee(90), None, None, None)),
        question("opening", "The angle is %d°. Is BC more than %d cm or less "
                 "than %d cm?" % (blunt, long, long), "More than %d cm" %
                 long, ["The V has opened past 90°."],
                 openings([vee(90), vee(blunt)], *arms)),
        question("error", "%s says that BC never changes, because AB and AC "
                 "never change. Explain the mistake." % NAMES[4],
                 "When the angle changes, B and C move closer together or "
                 "further apart. So BC changes.",
                 ["BC is the distance between the ends of the arms."],
                 openings([vee(sharp), vee(blunt)], *arms)),
    ]


def s04_from_pythagoras(rng):
    p, q, long = (6, 8, 10) if rng is None else rng.choice(ROOMY)
    total, twice = p * p + q * q, 2 * p * q
    near, far = total - p * q, total + p * q
    return [
        question("pythagoras", ["Work out %d² + %d² − 2 × %d × %d × cos(90°)."
                                % (p, q, p, q),
                                "Why does this agree with Pythagoras?"],
                 "%d. cos(90°) = 0, so only %d² + %d² is left." % (total, p,
                                                                  q),
                 ["%d + %d − %d × 0 = %d" % (p * p, q * q, twice, total)],
                 written(Vee(p, q, 90))),
        question("square", "The angle is now 60°. Work out x².",
                 "x² = %d" % near,
                 [rule(p, q, 60), "%d − %d × ½ = %d" % (total, twice, near)],
                 written(Vee(p, q, 60))),
        question("square", ["The angle is now 120°. cos(120°) = −½.",
                            "Work out x²."], "x² = %d" % far,
                 [rule(p, q, 120), "%d − %d × (−½) = %d + %d = %d" % (
                     total, twice, total, p * q, far)],
                 written(Vee(p, q, 120))),
        question("reason", ["The formula always takes away 2bc cos(A).",
                            "Explain why x² is still more than %d when the "
                            "angle is 120°." % total],
                 "cos(120°) is negative. Taking away a negative number makes "
                 "the total bigger.",
                 ["%d − (−%d) = %d" % (total, p * q, far)]),
    ]


def s05_predict(rng):
    if rng is None:
        (p, q, long), (r, s, far), sizes, claim = (3, 4, 5), (12, 5, 13), (
            40, 130, 105), 11
    else:
        (p, q, long), (r, s, far) = rng.sample(ROOMY, 2)
        need((p, q) != (s, r))
        sizes = (rng.randrange(35, 80, 5), rng.randrange(100, 140, 5),
                 rng.randrange(95, 125, 5))
        claim = far - rng.randint(1, 3)
        need(claim > abs(r - s))
    rows = [("shorter", sizes[0], "acute, so x is less than at 90°"),
            ("longer", sizes[1], "obtuse, so x is more than at 90°")]
    ask = "Is x less than %d cm, equal to %d cm or more than %d cm?"
    found = [question(
        "predict", ask % ((long,) * 3),
        "%s than %d cm" % ("Less" if word == "shorter" else "More", long),
        ["At 90°, x would be √(%d² + %d²) = %d." % (p, q, long),
         "%d° is %s." % (size, why)], written(Vee(p, q, size)))
        for word, size, why in rows]
    if rng is not None and rng.random() < .5:
        found.reverse()
    return found + [
        question("predict", ask % ((far,) * 3), "Equal to %d cm" % far,
                 ["%d² + %d² = %d²" % (r, s, far)], written(Vee(r, s, 90))),
        question("error", "%s works out that x = %d. Explain why this cannot "
                 "be right." % (NAMES[5], claim),
                 "The angle is obtuse, so x must be more than %d cm." % far,
                 ["At 90°, x would be √(%d² + %d²) = %d." % (r, s, far)],
                 written(Vee(r, s, sizes[2]))),
    ]


# ---- 6 to 8: writing the rule ----------------------------------------

def rule_letters(names, corner, gap=None):
    p, q, r = sides_at(names, corner)
    return "%s² = %s² + %s² − 2%s cos(%s)" % (
        r, p, q, "__" if gap == "arms" else p + q,
        "__" if gap == "angle" else corner)


def s06_letters(rng):
    if rng is None:
        picks, wrong = ["A", "B", "C", "A"], "B"
        sets = ["ABC"] * 4
        views = [{}] * 4
    else:
        sets = [rng.choice(SETS) for _ in range(4)]
        picks = [rng.choice(names) for names in sets]
        need(len({(a, b) for a, b in zip(sets[:2], picks[:2])}) == 2)
        views = [look(rng) for _ in range(4)]
        wrong = rng.choice([n for n in sets[3] if n != picks[3]])
    third = rule_letters(sets[3], picks[3], "angle")
    p, q, _ = sides_at(sets[2], picks[2])
    return [
        question("formula", ["Which angle goes in the gap?", rule_letters(
            sets[0], picks[0], "angle")], "Angle " + picks[0],
                 ["The left side is %s², so use the angle across from side "
                  "%s." % ((picks[0].lower(),) * 2)],
                 lettered(sets[0], ("included", picks[0]), views[0])),
        question("formula", ["Which angle goes in the gap?", rule_letters(
            sets[1], picks[1], "angle")], "Angle " + picks[1],
                 ["The arms are the other two sides, and they meet at %s." %
                  picks[1]],
                 lettered(sets[1], ("included", picks[1]), views[1])),
        question("formula", ["Which two letters go in the gap?",
                             rule_letters(sets[2], picks[2], "arms")], p + q,
                 ["The arms at %s are %s and %s." % (picks[2], p, q)],
                 lettered(sets[2], None, views[2])),
        question("error", ["%s writes %s." % (NAMES[0], third.replace(
            "__", wrong)), "Correct the mistake."],
                 rule_letters(sets[3], picks[3]),
                 ["%s² is on the left, so the angle is %s." % (
                     picks[3].lower(), picks[3])],
                 lettered(sets[3], None, views[3])),
    ]


SHAPES = ("BAC", "PQR", "YXZ", "ABC")


def four_vees(seed):
    """The V examples shared by stages 7, 8 and 11. Set A is that of Area."""
    if seed == 0:
        rows = ((7, 10, 42), (8, 12, 65), (5, 9, 113), (6, 11, 38))
        views = ({}, {}, {"flip": True}, {"turn": 180})
        return [(Vee(*row, name), view)
                for row, name, view in zip(rows, SHAPES, views)]
    rng, found = Random("trigonometry.cosine.vees.%d" % seed), []
    sizes = (range(32, 60), range(55, 85), range(100, 130), range(32, 80))
    for name, pool in zip(SHAPES, sizes):
        while True:
            try:
                vee = Vee(rng.randint(5, 13), rng.randint(5, 15),
                          rng.choice(pool), name).legible()
                need(vee.p != vee.q)
                clear(vee.across)
                break
            except ValueError:
                continue
        found.append((vee, look(rng)))
    return found


def s07_equations(link, rng):
    return [question(
        "equation", "Write an equation for x².",
        rule(vee.p, vee.q, vee.degrees),
        ["The arms are %d and %d. The angle between them is %d°." % (
            vee.p, vee.q, vee.degrees)],
        written(vee, view), written(vee, view, "hinge"))
        for vee, view in link]


def s08_checking(link, rng):
    order = (0, 1, 2, 3) if rng is None else rng.sample(range(4), 4)
    rows = []
    for (vee, view), kind, name in zip(link, order, NAMES):
        p, q, d = vee.p, vee.q, vee.degrees
        right = rule(p, q, d)
        if kind == 0:
            said = "x² = %d² + %d² − %d × %d × cos(%d°)" % (p, q, p, q, d)
            answer, why = "No. The 2 is missing: " + right, [
                "The last part is 2 × arm × arm × cosine."]
        elif kind == 1:
            said = rule(q, p, d)
            answer, why = "Yes. The arms can go in either order.", []
        elif kind == 2:
            said = right.replace("− 2", "+ 2")
            answer, why = "No. The sign must be −: " + right, (
                ["The formula stays the same for an obtuse angle. The cosine "
                 "is negative."] if d > 90 else
                ["The formula always takes this part away."])
        else:
            said = "x = √(%d² + %d² − %d × cos(%d°))" % (p, q, 2 * p * q, d)
            answer, why = "Yes. 2 × %d × %d = %d, and x is the positive " \
                "square root." % (p, q, 2 * p * q), []
        rows.append(question("check", ["%s writes %s." % (name, said),
                                       "Is this right? Correct it if not."],
                             answer, why, written(vee, view)))
    return rows


# ---- 9 to 12: finding a side -----------------------------------------

def neat_arms(seed):
    """Two pairs of arms for stages 9 and 10."""
    if seed == 0:
        return (3, 5), (4, 7)
    rng = Random("trigonometry.cosine.neat.%d" % seed)
    while True:
        a, b, c, d = (rng.randint(2, 12) for _ in range(4))
        if (a < b and c < d and (a, b) != (c, d) and b < 2.6 * a
                and d < 2.6 * c and b != 2 * a and d != 2 * c):
            return (a, b), (c, d)


def exact_square(p, q, degrees):
    return p * p + q * q - (p * q if degrees == 60 else -p * q)


def exact_steps(p, q, degrees):
    total = p * p + q * q
    half = "½" if degrees == 60 else "(−½)"
    return ["%d + %d − %d × %s" % (p * p, q * q, 2 * p * q, half),
            "= %d %s %d = %d" % (total, "−" if degrees == 60 else "+", p * q,
                                exact_square(p, q, degrees))]


def s09_squared(link, rng):
    one, two = link
    return [question(
        "square", [rule(p, q, d), "Find x²."],
        "x² = %d" % exact_square(p, q, d), exact_steps(p, q, d))
        for (p, q), d in ((one, 60), (two, 60), (one, 120), (two, 120))]


def mirrored(rng):
    """Flipped or not. A thin triangle keeps its base level."""
    return {"flip": rng is not None and rng.random() < .5}


def s10_lengths(link, rng):
    one, two = link
    rows = []
    for (p, q), d in ((one, 60), (two, 60), (one, 120)):
        square = exact_square(p, q, d)
        rows.append(question(
            "exact", "Find x.", "x = %s cm" % root(square),
            [rule(p, q, d), "x² = %d" % square], written(
                Vee(q, p, d), mirrored(rng))))
    p, q = two
    square = exact_square(p, q, 120)
    return rows + [question(
        "error", "%s says that x = %d cm. Explain the mistake and find x." % (
            NAMES[1], square),
        "%d is x², not x. So x = %s cm." % (square, root(square)),
        ["x² = %d, so take the square root." % square],
        written(Vee(q, p, 120), mirrored(rng)))]


def side_steps(p, q, d, unit="cm"):
    across = Vee(p, q, d).across
    return [rule(p, q, d), "x² = %s" % carried(across ** 2),
            "x = %s %s" % (rounded(across), unit)]


def s11_calculator(link, rng):
    return [question("side", "Find x.", "x = " + cm(vee.across),
                     side_steps(vee.p, vee.q, vee.degrees),
                     written(vee, view)) for vee, view in link]


def s12_independent(rng):
    if rng is None:
        one, two, three, four = (9, 13, 55), (7, 11, 102), (8, 8, 36), (
            6, 9, 125)
        views = ({"turn": 30}, {"flip": True}, {"turn": 180})
    else:
        one, two, four = [
            (rng.randint(5, 16), rng.randint(5, 16), rng.choice(pool))
            for pool in (range(35, 85), range(98, 128), range(50, 135))]
        equal = rng.randint(5, 14)
        three = equal, equal, rng.randint(32, 80)
        need(one[0] != one[1] and two[0] != two[1] and four[0] != four[1])
        views = [look(rng) for _ in range(3)]
    rows = []
    for row, name, view in zip((one, two, three), SHAPES, views):
        vee = Vee(*row, name).legible()
        clear(vee.across)
        rows.append(question(
            "side", "Lengths are in centimetres. Find %s." % vee.third,
            "%s = %s" % (vee.third, cm(vee.across)),
            [step.replace("x", vee.third, 1)
             for step in side_steps(*row)], written(vee, view, None, None),
            written(vee, view, "hinge", None)))
    vee = Vee(*four).legible()
    clear(vee.across)
    return rows + [question(
        "applied", ["Two straight roads leave a town. The angle between them "
                    "is %d°. One village is %d km along the first road. "
                    "Another village is %d km along the second road." % (
                        four[2], four[0], four[1]),
                    "How far apart are the villages in a straight line?"],
        rounded(vee.across) + " km", side_steps(*four, "km"), None,
        vee.draw("%d km" % four[0], "%d km" % four[1], "%d°" % four[2], "x",
                 names=False))]


# ---- 13 to 20: finding an angle --------------------------------------

def s13_numbers(rng):
    if rng is None:
        left, total, k = 25, 49, 6
    else:
        gap, left = rng.randrange(12, 62, 2), rng.randint(10, 80)
        total = left + gap
        k = rng.choice([n for n in range(2, 10) if gap % n == 0])
    gap = total - left
    return [
        question("rearrange", "%d = %d − x. Find x." % (left, total),
                 "x = %d" % gap, ["%d − %d = %d" % (total, left, gap)]),
        question("rearrange", "%d = %d − %dx. Find x." % (left, total, k),
                 "x = %d" % (gap // k), ["%dx = %d" % (k, gap)]),
        question("rearrange", "%d = %d − %dx. Find x." % (left, total,
                                                         2 * gap),
                 "x = ½", ["%dx = %d" % (2 * gap, gap)]),
        question("rearrange", ["%d = %d − %d × cos(A)." % (left, total,
                                                         2 * gap),
                               "Find cos(A). Then find angle A."],
                 "cos(A) = ½, so A = 60°",
                 ["%d × cos(A) = %d" % (2 * gap, gap), "cos(60°) = ½"]),
    ]


def cos_letters(names, corner, wrong=False):
    p, q, r = sides_at(names, corner)
    top = ("(%s² − %s² − %s²)" % (r, p, q) if wrong
           else "(%s² + %s² − %s²)" % (p, q, r))
    return "cos(%s) = %s/(2%s%s)" % (corner, top, p, q)


def s14_subject(rng):
    if rng is None:
        names, first, second, third, sets = "ABC", "A", "B", "C", (
            "ABC",) * 3
        views = [{}] * 2
    else:
        names = rng.choice(SETS)
        sets = (names, rng.choice(SETS), rng.choice(SETS))
        first = rng.choice(names)
        second, third = rng.choice(sets[1]), rng.choice(sets[2])
        need(len({first, second, third}) == 3)
        views = [look(rng) for _ in range(2)]
    p, q, r = sides_at(names, first)
    twice = "2%s%s cos(%s)" % (p, q, first)
    return [
        question("subject", [rule_letters(names, first),
                             "Rearrange this so that %s is on its own." %
                             twice],
                 "%s = %s² + %s² − %s²" % (twice, p, q, r),
                 ["Add %s to both sides." % twice,
                  "Then take %s² from both sides." % r]),
        question("subject", [rule_letters(names, first),
                             "Make cos(%s) the subject." % first],
                 cos_letters(names, first),
                 ["Divide both sides by 2%s%s." % (p, q)]),
        question("subject", "Write the matching formula for cos(%s)." %
                 second, cos_letters(sets[1], second),
                 ["The arms at %s are %s and %s." % (
                     second, *sides_at(sets[1], second)[:2]),
                  "Side %s is across, so %s² is taken away." % (
                      (second.lower(),) * 2)],
                 lettered(sets[1], None, views[0])),
        question("error", ["%s writes %s." % (NAMES[3], cos_letters(
            sets[2], third, True)), "Correct the mistake."],
                 cos_letters(sets[2], third),
                 ["Add the squares of the arms. Take away the square of the "
                  "side across."], lettered(sets[2], None, views[1])),
    ]


ANGLE_SHAPES = ("BAC", "PQR", "YXZ", "CBA")


def three_sides(seed):
    """(arm, arm, side across) four times, for stages 15 and 17."""
    if seed == 0:
        rows = (5, 7, 8), (6, 9, 4), (8, 11, 15), (12, 7, 9)
        views = ({}, {"flip": True}, {}, {"turn": 30})
        return [(from_sides(*row, name), row, view) for row, name, view in
                zip(rows, ANGLE_SHAPES, views)]
    rng, found = Random("trigonometry.cosine.sides.%d" % seed), []
    for index, name in enumerate(ANGLE_SHAPES):
        while True:
            row = tuple(rng.randint(4, 16) for _ in range(3))
            try:
                vee = from_sides(*row, name).legible()
                need(len(set(row)) == 3 and abs(vee.degrees - 90) > 4)
                need((vee.degrees > 94) == (index == 2))
                need(vee.degrees < 128)
                clear(vee.degrees)
                break
            except ValueError:
                continue
        found.append((vee, row, look(rng)))
    return found


def sided(vee, row, view, angle="x", look_=None):
    return vee.draw(str(row[0]), str(row[1]), angle, str(row[2]), vee=look_,
                    **view)


def angle_name(vee):
    end, point, other = vee.names
    return "%s%s%s" % (min(end, other), point, max(end, other))


def s15_write_cosine(link, rng):
    return [question(
        "write_cosine", "Write cos(x) as a fraction.",
        "cos(x) = " + cosine_text(*row),
        ["The arms are %d and %d. The side across is %d." % row],
        sided(vee, row, view), sided(vee, row, view, "x", "hinge"))
        for vee, row, view in link]


def s16_from_cosine(rng):
    if rng is None:
        rows = [("½", 60), ("0", 90), ("−½", 120)]
        value, size = "−½", "120°"
    else:
        a, b = rng.randint(11, 95), rng.randint(11, 95)
        need(a != b)
        rows = []
        for n in (a, 0, -b):
            found = clear(arccos(n / 100))
            rows.append((("%g" % (n / 100)).replace("-", "−"),
                         rounded(found)))
        rng.shuffle(rows)
        c = rng.randint(11, 95)
        need(c != b)
        value = "−%g" % (c / 100)
        size = rounded(clear(arccos(-c / 100))) + "°"
    text = lambda n: n if isinstance(n, str) else str(n)
    return [question(
        "from_cosine", "cos(x) = %s. Find x.%s" % (
            shown, "" if rng is None or shown == "0" else
            " Give your answer to 1 decimal place."),
        "x = %s°" % ("90" if shown == "0" else text(found)),
        ["Use the inverse cosine."] + (
            ["The cosine is negative, so the angle is obtuse."]
            if shown.startswith("−") else []))
        for shown, found in rows] + [question(
            "error", ["In a triangle, cos(x) = %s. %s says that x must be "
                      "negative, because the cosine is negative." % (
                          value, NAMES[2]), "Explain the mistake."],
            "A negative cosine means that the angle is obtuse. Here x = %s."
            % size, ["Angles in a triangle are never negative."])]


def angle_steps(row, name="x"):
    value = cosine_value(*row)
    return ["cos(%s) = %s" % (name, cosine_text(*row)),
            "cos(%s) = %s" % (name, signed(value)),
            "%s = %s°" % (name, rounded(arccos(value)))]


def s17_angles(link, rng):
    return [question(
        "angle", "Find angle %s." % angle_name(vee),
        rounded(vee.degrees) + "°", angle_steps(row),
        sided(vee, row, view, None), sided(vee, row, view, "x", "hinge"))
        for vee, row, view in link]


def s18_extremes(rng):
    def sides(r, big):
        row = sorted(r.randint(5, 17) for _ in range(3))
        need(len(set(row)) == 3 and row[0] + row[1] > row[2] + 1)
        need(row[2] - row[1] > 1 if big else row[1] - row[0] > 1)
        return tuple(row)
    if rng is None:
        one, two, three, four = (6, 8, 10), (7, 8, 12), (8, 11, 13), (
            6, 9, 11)
        views = [{}] * 2
    else:
        one, two, three, four = (sides(rng, big)
                                 for big in (True, True, False, True))
        need(len({one, two, three, four}) == 4)
        views = [look(rng) for _ in range(2)]
    large = from_sides(*two).legible()
    little = from_sides(three[1], three[2], three[0], "PQR").legible()
    for vee in (large, little):
        clear(vee.degrees)
        need(abs(vee.degrees - 90) > 1)
    listed = "%d cm, %d cm and %d cm"
    return [
        question("which_angle", "A triangle has sides of %s. Which side is "
                 "opposite the largest angle?" % (listed % one),
                 "The %d cm side" % one[2],
                 ["The longest side is opposite the largest angle."]),
        question("extreme", "Find the largest angle in this triangle.",
                 rounded(large.degrees) + "°",
                 ["The largest angle is opposite %d." % two[2]]
                 + angle_steps(two), sided(large, two, views[0], None),
                 sided(large, two, views[0], "x", "hinge")),
        question("extreme", "Find the smallest angle in this triangle.",
                 rounded(little.degrees) + "°",
                 ["The smallest angle is opposite %d." % three[0]]
                 + angle_steps((three[1], three[2], three[0])),
                 sided(little, (three[1], three[2], three[0]), views[1],
                       None),
                 sided(little, (three[1], three[2], three[0]), views[1],
                       "x", "hinge")),
        question("error", ["A triangle has sides of %s. To find the largest "
                           "angle, %s starts with %d² + %d²." % (
                               listed % four, NAMES[1], four[1], four[2]),
                           "Explain the mistake."],
                 "The largest angle is opposite the %d cm side, so %d is not "
                 "an arm. Start with %d² + %d²." % (
                     four[2], four[2], four[0], four[1]),
                 ["The arms are the two shorter sides."]),
    ]


def s19_classify(rng):
    if rng is None:
        p, q, longest = 6, 8, [10, 9, 11]
    else:
        p, q, long = rng.choice([t for t in TRIPLES if t[0] < t[1]
                                 and t[0] > 4])
        under = [n for n in range(q + 1, long)]
        over = [n for n in range(long + 1, p + q - 1)]
        need(under and over)
        longest = [long, rng.choice(under), rng.choice(over)]
        rng.shuffle(longest)
    total, rows = p * p + q * q, []
    for side in longest:
        sign = "=" if side ** 2 == total else (
            "is less than" if side ** 2 < total else "is more than")
        kind = {"=": "Right-angled", "is less than": "Acute-angled",
                "is more than": "Obtuse-angled"}[sign]
        rows.append(question(
            "classify", "A triangle has sides of %d cm, %d cm and %d cm. Is "
            "it acute-angled, right-angled or obtuse-angled?" % (p, q, side),
            kind, ["%d² = %d and %d² + %d² = %d" % (side, side ** 2, p, q,
                                                   total),
                   "%d %s %d" % (side ** 2, sign, total)]))
    return rows + [question(
        "reason", "Explain why you only need to test the longest side of a "
        "triangle%s." % ("" if rng is None else " with sides of %d cm, %d cm "
                         "and %d cm" % (p, q, longest[0])),
        "The longest side is opposite the largest angle. If that angle is "
        "acute, all three angles are acute.",
        ["A triangle can have only one right angle or obtuse angle."])]


def s20_exist(rng):
    p, q = (6, 8) if rng is None else rng.sample(range(4, 16), 2)
    claim = p + q + (1 if rng is None else rng.randint(1, 4))
    low, high = abs(p - q), p + q
    value = cosine_value(p, q, claim)
    given = "Two sides of a triangle are %d cm and %d cm. " % (p, q)
    return [
        question("limits", given + "The angle between them closes towards "
                 "0°. What length does the third side get close to?",
                 "%d cm" % low, ["%d − %d = %d" % (max(p, q), min(p, q),
                                                 low)]),
        question("limits", given + "The angle between them opens towards "
                 "180°. What length does the third side get close to?",
                 "%d cm" % high, ["%d + %d = %d" % (p, q, high)]),
        question("limits", given + "The third side is x cm. Write an "
                 "inequality for x.", "%d < x < %d" % (low, high),
                 ["The third side cannot be exactly %d or %d. The three "
                  "points would be on one line." % (low, high)]),
        question("error", ["%s tries to find an angle in a triangle with "
                           "sides of %d cm, %d cm and %d cm. The calculator "
                           "shows an error." % (NAMES[4], p, q, claim),
                           "Explain why."],
                 "%d + %d is less than %d, so there is no such triangle." % (
                     p, q, claim),
                 ["The cosine would be %s, which is less than −1." %
                  signed(value)]),
    ]


# ---- 21 to 23: bearings ----------------------------------------------

def three(value):
    return bearings_model.three_figure(value) + "°"


def between(first, second):
    """The angle inside the triangle where a journey turns."""
    return bearings.interior(first, second)


def clear_journey(d1, first, d2, second):
    """Leave out journeys whose map would be too thin to label at B."""
    need(25 <= first % 180 <= 155)
    a = (0, 0)
    b = bearings_model.destination(a, first, d1)
    c = bearings_model.destination(b, second, d2)
    xs, ys = zip(a, b, c)
    # The page is about twice as wide as it is tall.
    size = max((max(xs) - min(xs)) / 2, max(ys) - min(ys))
    across = Vee(d1, d2, between(first, second)[0]).across
    need(across > 0)                     # not there and straight back again
    height = d1 * d2 * abs(math.sin(math.radians(second - first))) / across
    need(height >= THIN * size)


def journey_map(d1, first, d2, second, turns=True, inside=None, back=False):
    """A to B to C with north lines, and the direct route dashed."""
    a = (0, 0)
    b = bearings_model.destination(a, first, d1)
    c = bearings_model.destination(b, second, d2)
    places = [bearings.place(n, *p) for n, p in zip("ABC", (a, b, c))]
    legs = [bearings.leg("A", "B"), bearings.leg("B", "C"),
            bearings.leg("A", "C", "guide")]
    marks = [bearings.turn("A", "B", three(first)),
             bearings.turn("B", "C", three(second))] if turns else []
    if back:
        marks = [bearings.turn("B", "A", three(first + 180))]
    arcs = [{"at": "B", "from": second, "to": "A",
             "label": "%d°" % inside}] if inside else []
    return bearings.bearing_map(
        places, legs=legs, norths=[bearings.north_at("A"),
                                   bearings.north_at("B")],
        turns=marks, arcs=arcs)


def journeys(seed):
    """The journey shared by stages 21 and 22: km, bearing, km, bearing."""
    if seed == 0:
        return 12, 60, 17, 140
    rng = Random("trigonometry.cosine.journey.%d" % seed)
    while True:
        d1, d2 = rng.randint(6, 18), rng.randint(6, 18)
        first, second = rng.randrange(20, 341, 5), rng.randrange(20, 341, 5)
        try:
            inner, _ = between(first, second)
            clear_journey(d1, first, d2, second)
            need(d1 != d2 and 40 <= inner <= 140 and abs(inner - 90) > 5)
            clear(Vee(d1, d2, inner).across)
            return d1, first, d2, second
        except ValueError:
            continue


def s21_journey(link, rng):
    d1, first, d2, second = link
    inner, steps = between(first, second)
    said = "AB is %d km on a bearing of %s. BC is %d km on a bearing of %s. " \
        % (d1, three(first), d2, three(second))
    fig = journey_map(*link)
    worked = journey_map(*link, turns=False, inside=inner)
    return [
        question("journey", said + "Find the bearing of A from B.",
                 three(first + 180),
                 ["%d° + 180° = %d°" % (first, first + 180) if first < 180
                  else "%d° − 180° = %d°" % (first, first - 180)], fig,
                 journey_map(*link, back=True)),
        question("journey", said + "Find angle ABC.", "%d°" % inner, steps,
                 fig, worked),
        question("letters", "The V has its point at B. Name its two arms and "
                 "the side across from angle B.",
                 "The arms are AB and BC. AC is across.",
                 ["AC is the direct route from A to C."], fig, worked),
        question("equation", said + "Write an equation for AC². Do not work "
                 "it out.", rule(d1, d2, inner, "AC²"),
                 ["Angle ABC = %d°" % inner], fig, worked),
    ]


def s22_distance(link, rng):
    d1, first, d2, second = link
    inner, _ = between(first, second)
    if rng is None:
        two, three_, four = (8, 90, 11, 150), (5, 320, 7, 50), (
            9, 35, 14, 110)
    else:
        made = []
        for kind in range(3):
            a, b = rng.randint(4, 16), rng.randint(4, 16)
            one = 90 if kind == 0 else rng.randrange(10, 351, 5)
            other = ((one + 90) % 360 if kind == 1
                     else rng.randrange(10, 351, 5))
            made.append((a, one, b, other))
        two, three_, four = made
        # The wrong angle in the last question is the turn between bearings.
        need(35 <= abs(four[3] - four[1]) <= 145)
    inside, found = [], []
    for a, one, b, other in (two, three_, four):
        need(a != b)
        size, _ = between(one, other)
        need(35 <= size <= 145)
        clear_journey(a, one, b, other)
        inside.append(size)
        found.append(clear(Vee(a, b, size).across))
    need(inside[1] == 90 and abs(inside[0] - 90) > 4)
    wrong = abs(four[3] - four[1])
    need(abs(wrong - inside[2]) > 8)
    say = lambda row, who: ("%s travels %d km on a bearing of %s, and then "
                            "%d km on a bearing of %s." % (
                                who, row[0], three(row[1]), row[2],
                                three(row[3])))
    ask = "Find the direct distance from the start to the finish."
    whole = clear(Vee(d1, d2, inner).across)
    km = lambda value: rounded(value) + " km"

    def steps(row, size):
        return between(row[1], row[3])[1] + side_steps(row[0], row[2], size,
                                                      "km")
    return [
        question("distance", ["A ship sails %d km from A to B, and then %d km "
                              "from B to C. Angle ABC = %d°." % (
                                  d1, d2, inner), "Find AC."],
                 km(whole), [s.replace("x", "AC", 1) for s in side_steps(
                     d1, d2, inner, "km")],
                 journey_map(*link, turns=False, inside=inner)),
        question("distance", ["A ship travels %d km due east, and then %d km "
                              "on a bearing of %s." % (two[0], two[2],
                                                      three(two[3])), ask],
                 km(found[0]), steps(two, inside[0]), None,
                 journey_map(*two, turns=False, inside=inside[0])),
        question("distance", [say(three_, "A walker"), ask], km(found[1]),
                 between(three_[1], three_[3])[1] + [
                     "The angle is 90°, so Pythagoras is quicker.",
                     "%d² + %d² = %d" % (three_[0], three_[2],
                                        three_[0] ** 2 + three_[2] ** 2)],
                 None, journey_map(*three_, turns=False, inside=90)),
        question("error", [say(four, "A boat"),
                           "%s uses %d° in the cosine rule. Explain the "
                           "mistake and find the direct distance." % (
                               NAMES[3], wrong)],
                 "%d° is the difference between the bearings, not the angle "
                 "inside the triangle. That is %d°. The distance is %s." % (
                     wrong, inside[2], km(found[2])),
                 steps(four, inside[2]), None,
                 journey_map(*four, turns=False, inside=inside[2])),
    ]


def east_map(ab, ac, bc, south=False, mark=None):
    """A, B due east of it, and C on one side."""
    size = arccos(cosine_value(ab, ac, bc))
    heading = 90 + size if south else 90 - size
    c = bearings_model.destination((0, 0), heading, ac)
    places = [bearings.place("A", 0, 0), bearings.place("B", ab, 0),
              bearings.place("C", *c)]
    legs = [bearings.leg(*ends, "plain") for ends in ("AB", "AC", "BC")]
    turns = [bearings.turn("A", "C", mark)] if mark else []
    return bearings.bearing_map(places, legs=legs, turns=turns,
                                norths=[bearings.north_at("A")])


def s23_bearing(rng):
    ab, ac, bc = (10, 8, 9) if rng is None else (
        rng.randint(6, 17), rng.randint(6, 17), rng.randint(6, 17))
    need(rng is None or len({ab, ac, bc}) == 3)
    vee = from_sides(ab, ac, bc).legible()
    size = clear(vee.degrees)
    need(28 <= size <= 68)
    for heading in (90 - size, 90 + size):
        need(abs(heading % 1 - .5) > .03)
    place = pick_place(rng)
    given = "AB = %d km, AC = %d km and BC = %d km. " % (ab, ac, bc)
    north, south = east_map(ab, ac, bc), east_map(ab, ac, bc, True)
    return [
        question("angle", "A, B and C are three %s. " % place + given
                 + "Find angle BAC.",
                 rounded(size) + "°", angle_steps((ab, ac, bc), "A"), north),
        question("bearing", given + "Find the bearing of C from A.",
                 three(90 - size),
                 ["Angle BAC = %s°" % carried(size),
                  "90° − %s° = %s°" % (carried(size), carried(90 - size))],
                 north, east_map(ab, ac, bc, mark=three(90 - size))),
        question("bearing", given + "Now C is south of the line AB. Find the "
                 "bearing of C from A.",
                 three(90 + size),
                 ["Angle BAC has not changed.",
                  "90° + %s° = %s°" % (carried(size), carried(90 + size))],
                 south, east_map(ab, ac, bc, True, mark=three(90 + size))),
        question("reason", "You know the three distances between the %s, and "
                 "that B is due east of A. Explain why this is not enough to find the "
                 "bearing of C from A." % place,
                 "C could be north or south of the line AB. Both triangles "
                 "have the same three sides.",
                 ["One triangle is the reflection of the other in AB."]),
    ]


def pick_place(rng):
    return "towns" if rng is None else rng.choice(
        ("towns", "islands", "ports", "farms", "lighthouses", "villages"))


# ---- 24 to 26: shapes and algebra ------------------------------------

def quad_figure(points, labels, angles, fills=(), view=None, dashed=True):
    view = view or {}
    rows = [segment(ends, label=labels.get(ends),
                    away="D" if ends in ("AB", "BC") and ends in labels
                    else "B" if ends in labels else None)
            for ends in ("AB", "BC", "CD", "AD")]
    if dashed:
        rows.append(segment("AC", label=labels.get("AC"),
                            away="B" if "AC" in labels else None))
    return figure(shapes.transform(points, view.get("turn", 0),
                                   view.get("flip", False)), rows,
                  names_visible="ABCD", angles=angles, fills=fills)


def s24_shared(rng):
    if rng is None:
        ab, bc, ad, cd = 7, 9, 8, 6
    else:
        ab, bc, ad, cd = (rng.randint(5, 14) for _ in range(4))
        need(ab != bc and ad != cd and bc != 2 * ab and ab != 2 * bc)
    square = ab * ab + bc * bc - ab * bc
    ac = math.sqrt(square)
    need(abs(ad - cd) < ac < ad + cd and int(ac + .5) ** 2 != square)
    value = F(ad * ad + cd * cd - square, 2 * ad * cd)
    size = clear(arccos(value))
    need(45 <= size <= 125 and abs(size - 90) > 3)

    # B is below AC and D is above it.
    def corner(near, far, sign):
        x = (near * near + square - far * far) / (2 * ac)
        return x, sign * math.sqrt(near * near - x * x)
    points = {"A": (0, 0), "C": (ac, 0), "B": corner(ab, bc, -1),
              "D": corner(ad, cd, 1)}
    lean = lambda a, b, c: from_sides(a, b, c).degrees
    for at_a, at_c in ((lean(ab, ac, bc) + lean(ad, ac, cd),
                        lean(bc, ac, ab) + lean(cd, ac, ad)),):
        need(at_a < 165 and at_c < 165)
    view = look(rng)
    labels = {"AB": str(ab), "BC": str(bc), "CD": str(cd), "AD": str(ad)}
    given = [{"vertices": "ABC", "label": "60°"}]
    both = ({"vertices": "ABC", "tone": "green"},
            {"vertices": "ACD", "tone": "peach"})
    fig = quad_figure(points, labels, given, both, view)
    asked = quad_figure(points, labels, given + [
        {"vertices": "ADC", "label": "x"}], both, view)
    close = str(int(ac + .5))
    return [
        question("shared", "Which triangle can you use first? Say what you "
                 "can find in it.",
                 "Triangle ABC. You know AB, BC and the angle between them, "
                 "so you can find AC.",
                 ["In triangle ACD you know only two sides and no angle."],
                 fig),
        question("shared", "Find AC². Then write AC exactly.",
                 "AC² = %d, so AC = %s cm" % (
                     square, "√%d" % square if root(square).startswith("√")
                     else root(square)),
                 [rule(ab, bc, 60, "AC²"),
                  "= %d − %d = %d" % (ab * ab + bc * bc, ab * bc, square)],
                 fig),
        question("shared", "Find angle x. Give your answer to 1 decimal "
                 "place.", "x = %s°" % rounded(size),
                 ["AC² = %d" % square,
                  "cos(x) = (%d² + %d² − %d)/(2 × %d × %d)" % (
                      ad, cd, square, ad, cd),
                  "cos(x) = " + signed(value)], asked),
        question("reason", "%s rounds AC to %s cm, and then finds angle x. "
                 "How can %s avoid rounding altogether?" % (
                     NAMES[0], close, NAMES[0]),
                 "The cosine rule in triangle ACD needs AC², not AC. Use "
                 "AC² = %d." % square,
                 ["You never need to take the square root."], asked),
    ]


def s25_parallelogram(rng):
    p, q, size = (11, 8, 65) if rng is None else (
        rng.randint(8, 16), rng.randint(5, 12), rng.randint(50, 78))
    need(p > q)
    vee = Vee(p, q, size, "BAD", "X")
    short, long = clear(vee.across), clear(Vee(p, q, 180 - size).across)
    points = {n: vee.points[n] for n in "BAD"}
    points["C"] = (points["B"][0] + points["D"][0], points["D"][1])
    view = look(rng)

    def fig(*diagonals):
        rows = [segment("AB", label=str(p), away="C"), segment("BC"),
                segment("CD"), segment("DA", label=str(q), away="C")]
        rows += [segment(ends, "construction") for ends in diagonals]
        return figure(
            shapes.transform(points, view.get("turn", 0),
                             view.get("flip", False)), rows,
            names_visible="ABCD", parallels=[
                {"edges": ["AB", "DC"]}, {"edges": ["AD", "BC"], "count": 2}],
            angles=[{"vertices": "BAD", "label": "%d°" % size}])

    total = p * p + q * q
    ask = " Give your answer to 1 decimal place."
    return [
        question("diagonal", "Find the diagonal BD." + ask, cm(short),
                 [s.replace("x", "BD", 1) for s in side_steps(p, q, size)],
                 fig("BD")),
        question("diagonal", "Find the diagonal AC. Find angle ABC first."
                 + ask, cm(long),
                 ["Angle ABC = 180° − %d° = %d°" % (size, 180 - size)]
                 + [s.replace("x", "AC", 1) for s in side_steps(
                     p, q, 180 - size)], fig("AC")),
        question("reason", "How can you tell which diagonal is longer without "
                 "working them out?",
                 "AC is longer. It is across from the obtuse angle ABC, and "
                 "BD is across from the acute angle BAD.",
                 ["The arms are the same, so the bigger angle has the longer "
                  "side across from it."], fig("BD", "AC")),
        question("diagonal", ["Work out AC² + BD². Do not use rounded "
                              "values.",
                              "Why is the answer a whole number?"],
                 "%d. cos(%d°) = −cos(%d°), so the cosine parts cancel." % (
                     2 * total, 180 - size, size),
                 ["Each square is %d² + %d² with a cosine part." % (p, q),
                  "2 × (%d + %d) = %d" % (p * p, q * q, 2 * total)],
                 fig("BD", "AC")),
    ]


# Whole-number triangles: two arms, then the side across from 120°.
AT_120 = ((3, 5, 7), (6, 10, 14), (7, 8, 13), (9, 15, 21), (5, 16, 19),
          (14, 16, 26), (12, 20, 28), (15, 25, 35))


def plus(number):
    return "x" if number == 0 else "x %s %d" % (
        "+" if number > 0 else "−", abs(number))


def positive_roots(a, b, c):
    """The positive whole-number roots of ax² + bx + c, or None."""
    under = b * b - 4 * a * c
    if a == 0 or under < 0 or math.isqrt(under) ** 2 != under:
        return None
    both = {F(-b + s * math.isqrt(under), 2 * a) for s in (1, -1)}
    return sorted(r for r in both if r > 0)


def s26_with_x(rng):
    # x and arm at 60°, with two whole answers for x.
    pairs = [(8, 7, 3, 5), (15, 13, 7, 8), (16, 14, 6, 10), (21, 19, 5, 16),
             (24, 21, 9, 15), (32, 28, 12, 20), (30, 26, 14, 16)]
    arm, across, small_, big = (pairs[0] if rng is None
                                else rng.choice(pairs))
    times = 3 if rng is None else rng.randint(2, 12)

    row = (3, 5, 7) if rng is None else rng.choice(AT_120)
    x = row[0]
    d, e = row[1] - x, row[2] - x
    # (x + e)² = x² + (x + d)² + x(x + d)
    a, b, c = 2, 3 * d - 2 * e, d * d - e * e
    need(positive_roots(a, b, c) == [x])

    def area(r):
        first, gap = r.randint(4, 14), r.randint(1, 6)
        need(first * (first + gap) % 4 == 0)
        return first, gap
    first, gap = (6, 2) if rng is None else area(rng)
    second = first + gap
    size, squares = first * second // 4, first ** 2 + second ** 2
    view = mirrored(rng)
    shape = lambda vee, *labels: vee.draw(*labels, names=False, **view)
    simple = [2, 3 * d - 2 * e, d * d - e * e]
    shared = math.gcd(*(abs(n) for n in simple if n))
    simple = [n // shared for n in simple]
    return [
        question("find_x", ["Two sides of a triangle are x cm and %d cm. The "
                            "angle between them is 60°. The third side is %d "
                            "cm." % (arm, across),
                            "Find both possible values of x."],
                 "x = %d or x = %d" % (small_, big),
                 ["%d² = x² + %d² − 2 × x × %d × ½" % (across, arm, arm),
                  "x² − %dx + %d = 0" % (arm, arm ** 2 - across ** 2),
                  "(x − %d)(x − %d) = 0" % (small_, big)]),
        question("find_x", "Find x.", "x = %s" % (
            "%d√3" % times if times > 1 else "√3"),
                 ["%d² = x² + x² − 2 × x × x × (−½) = 3x²" % (3 * times),
                  "x² = %d ÷ 3 = %d" % (9 * times ** 2, 3 * times ** 2)],
                 shape(Vee(times * 3 ** .5, times * 3 ** .5, 120), "x", "x", "120°",
                       str(3 * times))),
        question("find_x", "Find x.", "x = %d" % x,
                 ["(%s)² = x² + (%s)² − 2 × x × (%s) × (−½)" % (
                     plus(e), plus(d), plus(d)),
                  "This simplifies to %s = 0." % quadratic(*simple),
                  "The other solution is negative, so x = %d." % x
                  if simple[2] else "x cannot be 0, so x = %d." % x],
                 shape(Vee(row[1], row[0], 120), plus(d), "x", "120°",
                       plus(e))),
        question("find_x", ["The area of the triangle is %d cm²." % size,
                            "Find x. Then find the side across from the 30° "
                            "angle."],
                 "x = %d, and the side is √(%d − %d√3) cm" % (
                     first, squares, first * second),
                 ["½ × x × (%s) × ½ = %d, so x(%s) = %d" % (
                     plus(gap), size, plus(gap), 4 * size),
                  "x = %d, so the arms are %d and %d." % (first, first,
                                                        second),
                  "%d² + %d² − 2 × %d × %d × √3/2" % (
                      first, second, first, second)],
                 shape(Vee(second, first, 30), plus(gap), "x", "30°")),
    ]


def quadratic(a, b, c):
    text = "%sx²" % ("" if a == 1 else a)
    if b:
        text += " %s %sx" % ("+" if b > 0 else "−",
                             "" if abs(b) == 1 else abs(b))
    if c:
        text += " %s %d" % ("+" if c > 0 else "−", abs(c))
    return text


# ---- 27 and 28: review and challenge ---------------------------------

def s27_review(rng):
    if rng is None:
        one, two, paths, four = (13, 8, 72), (9, 12, 16), (7, 25, 10, 135), (
            7, 9, 12)
        views = [{}] * 2
    else:
        one = rng.randint(6, 16), rng.randint(6, 16), rng.randint(40, 125)
        two, four = (tuple(sorted(rng.sample(range(6, 19), 3)))
                     for _ in range(2))
        first = rng.randrange(15, 180, 5)
        paths = (rng.randint(5, 16), first, rng.randint(5, 16),
                 first + rng.randrange(45, 140, 5))
        need(one[0] != one[1] and paths[0] != paths[2] and two != four)
        need(two[0] + two[1] > two[2] + 1 and four[0] + four[1] > four[2] + 1)
        need(two[2] - two[1] > 1)
        views = [look(rng) for _ in range(2)]
    side = Vee(*one).legible()
    large = from_sides(*two).legible()
    apart = paths[3] - paths[1]
    gap = Vee(paths[0], paths[2], apart)
    for value in (side.across, large.degrees, gap.across):
        clear(value)
    total, longest = four[0] ** 2 + four[1] ** 2, four[2] ** 2
    need(total != longest and abs(large.degrees - 90) > 1)
    right = longest < total
    return [
        question("review", "Find BC.", cm(side.across),
                 [s.replace("x", "BC", 1) for s in side_steps(*one)],
                 written(side, views[0], None, None)),
        question("review", "Find the largest angle in this triangle.",
                 rounded(large.degrees) + "°",
                 ["The largest angle is opposite %d." % two[2]]
                 + angle_steps(two), sided(large, two, views[1], None)),
        question("review", ["Two straight paths leave a gate. One path is on "
                            "a bearing of %s and the other is on a bearing "
                            "of %s. Ali walks %d km along the first path. "
                            "Beth walks %d km along the second." % (
                                three(paths[1]), three(paths[3]), paths[0],
                                paths[2]),
                            "How far apart are they now?"],
                 rounded(gap.across) + " km",
                 ["%d° − %d° = %d°" % (paths[3], paths[1], apart)]
                 + side_steps(paths[0], paths[2], apart, "km")),
        question("review", "A triangle has sides of %d cm, %d cm and %d cm. "
                 "%s says that all its angles are acute. Is this right? Do "
                 "not find any angles." % (four + (NAMES[5],)),
                 "Yes. %d² is less than %d² + %d², so the largest angle is "
                 "acute." % (four[2], four[0], four[1]) if right else
                 "No. %d² is more than %d² + %d², so the largest angle is "
                 "obtuse." % (four[2], four[0], four[1]),
                 ["%d² = %d and %d² + %d² = %d" % (
                     four[2], longest, four[0], four[1], total)]),
    ]


# Sides written with n, the angle they always make, and why. The last side
# is across from the angle.
FAMILIES = (
    ("{0}² − 1", "2{0} + 1", "{0}² + {0} + 1", 120, "−½",
     "largest", "−({0}² − 1)(2{0} + 1)"),
    ("{0}² − 1", "{0}² + 2{0}", "{0}² + {0} + 1", 60, "½",
     "middle", "({0}² − 1)({0}² + 2{0})"),
    ("2{0} + 1", "2{0}² + 2{0}", "2{0}² + 2{0} + 1", 90, "0",
     "largest", "0"),
)


def s28_challenge(rng):
    side, half, other = (10, 6, 8) if rng is None else rng.choice(
        [(c, a, b) for a, b, c in TRIPLES])
    p, q = ("a", "b") if rng is None else rng.choice(
        (("a", "b"), ("p", "q"), ("d", "e")))
    d1, d2 = ("p", "q") if p != "p" else ("d", "e")
    family = FAMILIES[0] if rng is None else rng.choice(FAMILIES)
    letter = "n" if rng is None else rng.choice(("n", "k", "m", "t"))
    first, second, third, angle, value, which, top = [
        part.format(letter) if isinstance(part, str) else part
        for part in family]

    kind, times = ("hexagon", F(2)) if rng is None else (
        rng.choice(("hexagon", "square")),
        rng.choice((F(2), F(3), F(3, 2), F(4), F(5, 2))))
    count, share = (6, 3) if kind == "hexagon" else (4, 2)
    cosine = 1 - F(share) / (2 * times ** 2)
    long = "%sx" % (times if times.denominator == 1 else "%g" % times)
    corners = shapes_on_side(count, 4)
    a, b, c = (corners[n] for n in "ABC")
    middle = (a[0] + c[0]) / 2, (a[1] + c[1]) / 2
    away = math.hypot(b[0] - middle[0], b[1] - middle[1]) or 1
    reach = math.sqrt(float(times * 4) ** 2 - 4 * share)
    points = dict(corners)
    points["P"] = (middle[0] + (b[0] - middle[0]) / away * reach,
                   middle[1] + (b[1] - middle[1]) / away * reach)
    letters = "ABCDEF"[:count]
    fig = figure(
        points, [segment("AP", label=long, away="C"),
                 segment("CP", label=long, away="A"),
                 segment("AC", "guide")]
        + [segment(s + e, label="x" if s + e == "DE" or (
            count == 4 and s + e == "CD") else None,
                   away="A" if s + e in ("DE", "CD") and (
                       s + e == "DE" or count == 4) else None)
           for s, e in zip(letters, letters[1:] + "A")],
        names_visible=letters + "P",
        fills=[{"vertices": letters, "tone": "green"}])
    return [
        question("challenge", ["ABCD is a rhombus with sides of %d cm. The "
                               "diagonal AC is %d cm long." % (side,
                                                              2 * half),
                               "Find the other diagonal. Do not use a "
                               "calculator."], "%d cm" % (2 * other),
                 ["The squares of the diagonals add up to 4 × %d² = %d." % (
                     side, 4 * side ** 2),
                  "%d − %d² = %d" % (4 * side ** 2, 2 * half,
                                    4 * other ** 2),
                  "You can also split the rhombus into right-angled "
                  "triangles."]),
        question("challenge", ["A parallelogram has sides of length %s and "
                               "%s. Its diagonals have lengths %s and %s." % (
                                   p, q, d1, d2),
                               "Prove that %s² + %s² = 2%s² + 2%s²." % (
                                   d1, d2, p, q)],
                 "Let the angles be x and 180° − x. Then %s² = %s² + %s² − "
                 "2%s%s cos(x) and %s² = %s² + %s² + 2%s%s cos(x). Add them, "
                 "and the cosine parts cancel." % (
                     d1, p, q, p, q, d2, p, q, p, q),
                 ["cos(180° − x) = −cos(x)"]),
        question("challenge", ["ABCD%s is a %s with sides of length x. PA = "
                               "PC = %s." % (
                                   "EF" if count == 6 else "",
                                   "regular hexagon" if count == 6
                                   else "square", long),
                               "Show that cos(APC) = %s." % cosine],
                 "AC² = %dx², so cos(APC) = %gx² ÷ %gx² = %s." % (
                     share, float(2 * times ** 2 - share),
                     float(2 * times ** 2), cosine),
                 [("Angle ABC = 120°, so AC² = x² + x² − 2 × x × x × (−½) = "
                   "3x²." if count == 6 else
                   "Angle ABC = 90°, so AC² = x² + x² = 2x²."),
                  "In triangle APC: (%s)² + (%s)² − %dx² = %gx²" % (
                      long, long, share, float(2 * times ** 2 - share)),
                  "2 × %s × %s = %gx²" % (long, long,
                                         float(2 * times ** 2))], fig),
        question("challenge", ["The sides of a triangle are %s, %s and %s, "
                               "where %s is a whole number and %s > 1." % (
                                   first, second, third, letter, letter),
                               "Prove that the %s angle is always %d°." % (
                                   which, angle)],
                 "The sum of the squares of the first two sides, minus the "
                 "square of the third, is %s. Dividing by twice their "
                 "product gives a cosine of %s." % (top, value),
                 ["The angle across from %s is %d°, because cos(%d°) = %s." %
                  (third, angle, angle, value)]),
    ]


def shapes_on_side(count, side):
    """A regular polygon, lettered in order round from A."""
    corner, heading, turn = [(0.0, 0.0)], 0, 360 / count
    while len(corner) < count:
        x, y = corner[-1]
        corner.append((x + side * cos(heading),
                       y + side * math.sin(math.radians(heading))))
        heading += turn
    return dict(zip("ABCDEF", corner))


# ---- Assembly ---------------------------------------------------------

LINKS = {
    s07_equations: four_vees, s08_checking: four_vees,
    s11_calculator: four_vees, s09_squared: neat_arms,
    s10_lengths: neat_arms, s15_write_cosine: three_sides,
    s17_angles: three_sides, s21_journey: journeys, s22_distance: journeys,
}
BUILDERS = (
    s01_arms, s02_complete, s03_opening, s04_from_pythagoras, s05_predict,
    s06_letters, s07_equations, s08_checking, s09_squared, s10_lengths,
    s11_calculator, s12_independent, s13_numbers, s14_subject,
    s15_write_cosine, s16_from_cosine, s17_angles, s18_extremes,
    s19_classify, s20_exist, s21_journey, s22_distance, s23_bearing,
    s24_shared, s25_parallelogram, s26_with_x, s27_review, s28_challenge)


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")
    made = {maker: maker(seed) for maker in set(LINKS.values())}
    builders = [partial(build, made[LINKS[build]]) if build in LINKS
                else build for build in BUILDERS]
    yield from ladder_kit.vary(
        KEY, builders, plan.STAGES, seed, plan.expected_form, attempts=900)
