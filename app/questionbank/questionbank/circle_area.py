"""Circles and sectors v1: circumference, area, sectors, rings and segments.

Role: generate · Part of: questionbank/measures · Pure

Built to docs/MEASURES_CIRCLES.txt. Every builder takes rng: None returns the
authored Set A; a Random gives a fresh set that keeps each question's purpose.
Exact answers are kept as a number of π beside a whole part, never as decimals.
Drawings are true to length and come from round_figure.
"""

from fractions import Fraction as F
import math
import re

from . import circle_area_plan as plan
from . import ladder_kit
from . import round_figure as rounds
from .round_figure import (O, angle, arc, figure, fill, line, name, polar,
                           size)
from .trig_connected_model import carried, clear, rounded


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

NAMES = ("Jo", "Kai", "Sam", "Mia", "Zoe", "Ben")
# Angles that give a simple fraction of a full turn.
TURNS = (30, 36, 40, 45, 60, 72, 80, 90, 120, 135, 144, 150, 160)
WIDE = TURNS[3:]                    # wide enough to print the angle inside


# ---- Writing questions ------------------------------------------------

SUM = re.compile(r"^([^(.]*? [+−] [^(.]*) (cm²?)$")


def question(code, prompt, result, steps=(), fig=None, worked=None):
    result = SUM.sub(r"(\1) \2", result)          # (6π + 18) cm
    lines = [prompt] if isinstance(prompt, str) else list(prompt)
    item = {"form": plan.form_id(code), "expression": lines[0],
            "prompt": lines, "result": result, "steps": list(steps)}
    if fig is not None:
        item["figure"] = fig
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def need(condition):
    if not condition:
        raise ValueError("Unsuitable circle")


def pi(value):
    """8π, π or 5π/2."""
    value = F(value)
    top = "π" if value.numerator == 1 else "%dπ" % value.numerator
    return top if value.denominator == 1 else "%s/%d" % (top,
                                                        value.denominator)


def plain(value):
    """A length that is whole or ends in .5."""
    return "%g" % float(value)


def one(value, unit="cm"):
    return "%s %s" % (rounded(clear(value)), unit)


def tidy(value, most=4):
    """Reject a fraction of π that is awkward to write."""
    need(F(value).denominator <= most)
    return F(value)


def turn_part(degrees):
    return F(degrees, 360)


def spin(rng, choices=(0, 20, 45, 70, 110, 160, 200, 250, 290, 330)):
    return rng.choice(choices)


# ---- 1 to 5: the whole circle ----------------------------------------

def s01_parts(rng):
    if rng is None:
        across, at_c, tilt, (o, a, b, c) = 14, 65, 0, "OABC"
    else:
        across = rng.randrange(6, 41, 2)
        at_c, tilt = rng.choice((50, 65, 115, 130)), rng.choice((0, 25, 155))
        o, (a, b, c) = "O", rng.choice(("ABC", "PQR", "DEF"))
    radius = across // 2
    p, q, r = (polar(O, radius, tilt + t) for t in (180, 0, at_c))

    def fig(mark=None):
        lines = [line(p, q), line(O, r), line(p, r)]
        arcs = [arc(O, radius)]
        if mark == "chord":
            lines[2]["role"] = "highlight"
        if mark == "arc":
            arcs.append(arc(O, radius, tilt + at_c, 180 - at_c, "highlight"))
        return figure(lines=lines, arcs=arcs, names=[
            name(o, O, tilt - 90), name(a, p, tilt + 180), name(b, q, tilt),
            name(c, r, tilt + at_c)], dots=[O])
    given = "%s = %d cm." % (a + b, across)
    return [
        question("parts", [given, "Find O%s." % a], "%d cm" % radius,
                 ["%s is a diameter, and O%s is a radius." % (a + b, a),
                  "%d ÷ 2 = %d" % (across, radius)], fig()),
        question("parts", [given, "Find O%s." % c], "%d cm" % radius,
                 ["Every radius of a circle is the same length."], fig()),
        question("names", "%s is a straight line from one point on the "
                 "circle to another. What is it called?" % (a + c), "A chord",
                 ["It does not go through the centre, so it is not a "
                  "diameter."], fig("chord")),
        question("names", "What is the highlighted part of the circle "
                 "called?", "An arc", ["An arc is part of the "
                                       "circumference."], fig("arc")),
    ]


def s02_wheel(rng):
    first, second, third = (10, 20, 12) if rng is None else rng.sample(
        (5, 10, 15, 20, 25, 30, 40, 50, 60), 2) + [rng.randint(6, 40)]
    need(third not in (first, second))
    rolled = lambda d: "%.1f" % (d * math.pi)
    need(all(abs(float(rolled(d)) / d - 3.14) < .0051 and "%.2f" % (
        float(rolled(d)) / d) == "3.14" for d in (first, second)))
    wheel = lambda d: rounds.circle(d / 2, "%d cm" % d, True, 0)
    says = "A wheel has a diameter of %d cm. In one "\
           "turn it rolls about %s cm."
    ask = ("Divide the distance rolled by the diameter. Give your answer to 2 "
           "decimal places.")
    return [
        question("ratio", [says % (d, rolled(d)), ask], "3.14",
                 ["%s ÷ %d = 3.14, to 2 decimal places" % (rolled(d), d)],
                 wheel(d)) for d in (first, second)] + [
        question("names", "Distance ÷ diameter is the same number for every "
                 "circle. What is the exact number called?", "π (pi)",
                 ["π = 3.14159…"]),
        question("around", "A wheel has a diameter of %d cm. How far does it "
                 "roll in one full turn? Leave π in your answer." % third,
                 pi(third) + " cm", ["π × %d" % third], wheel(third)),
    ]


def s03_circumference(rng):
    if rng is None:
        r, d, back, last, turns = 6, 9, 18, F(9, 2), (30, 0, 0, 60)
    else:
        r, d = rng.randint(3, 15), rng.randrange(5, 28, 2)
        back, last = rng.randrange(8, 41, 2), F(rng.randrange(5, 30, 2), 2)
        turns = [rng.choice((0, 30, 60, 120, 150)) for _ in range(4)]
        need(back != 2 * r)
    return [
        question("around", "Find the circumference. Leave π in your answer.",
                 pi(2 * r) + " cm", ["The diameter is 2 × %d = %d cm." % (
                     r, 2 * r)],
                 rounds.circle(r, "%d cm" % r, turn=turns[0])),
        question("around", "Find the circumference. Leave π in your answer.",
                 pi(d) + " cm", ["The diameter is %d cm." % d],
                 rounds.circle(d / 2, "%d cm" % d, True, turns[1])),
        question("radius", "The circumference of a circle is %s cm. Find the "
                 "radius." % pi(back), "%d cm" % (back // 2),
                 ["The diameter is %d cm." % back,
                  "%d ÷ 2 = %d" % (back, back // 2)]),
        question("around_decimal", "Find the circumference to 1 decimal "
                 "place.", one(2 * math.pi * float(last)),
                 ["Diameter = 2 × %s = %d cm" % (plain(last), 2 * last),
                  "π × %d = %s" % (2 * last, carried(math.pi * 2 *
                                                    float(last)))],
                 rounds.circle(float(last), "%s cm" % plain(last),
                               turn=turns[3])),
    ]


def wedges(radius, count, label=False):
    """A circle's sectors side by side, pointing up and down in turn."""
    half = 180 / count
    step = radius * math.sin(math.radians(half))
    tall = radius * math.cos(math.radians(half))
    fills, arcs, lines = [], [], []
    for i in range(count):
        up = i % 2 == 0
        tip, middle = (i * step, 0 if up else tall), 90 if up else 270
        curve = arc(tip, radius, middle - half, 2 * half)
        fills.append(fill([list(tip), curve], "green" if up else "peach"))
        arcs.append(curve)
        for side in (middle - half, middle + half):
            lines.append(line(tip, polar(tip, radius, side),
                              "boundary" if count < 12 else "construction"))
    sizes = [size(label, (count * step, tall), (count * step, 0), 1, True)
             ] if label else []
    return figure(lines=lines, arcs=arcs, fills=fills, sizes=sizes)


def cut_circle(radius, count, label):
    half = 360 / count
    parts = [arc(O, radius, i * half, half) for i in range(count)]
    return figure(
        lines=[line(O, polar(O, radius, i * half)) for i in range(count)],
        arcs=parts, fills=[fill([list(O), p], "green" if i % 2 else "peach")
                           for i, p in enumerate(parts)],
        sizes=[size(label, O, polar(O, radius, 0))])


def s04_rearrange(rng):
    r = 5 if rng is None else rng.randint(3, 12)
    return [
        question("rearrange", "The circle has a radius of %d cm. Find its "
                 "circumference." % r, pi(2 * r) + " cm",
                 ["2 × π × %d" % r], cut_circle(r, 8, str(r))),
        question("rearrange", "These are the sectors of the circle with a "
                 "radius of %d cm. The top edge uses half the "
                 "circumference. What is its total curved length?" % r, pi(r) + " cm",
                 ["%s ÷ 2 = %s" % (pi(2 * r), pi(r))], wedges(r, 8)),
        question("rearrange", "The same circle is cut into more sectors. As "
                 "the sectors get thinner, what length does the height "
                 "approach?", "%d cm" % r,
                 ["The height is the radius of the circle."], wedges(r, 32)),
        question("rearrange", "The limiting rectangle measures %s cm by %d "
                 "cm. Use it to find the area of the circle." % (pi(r), r),
                 pi(r * r) + " cm²",
                 ["%s × %d = %s" % (pi(r), r, pi(r * r)),
                  "This is π × radius × radius."]),
    ]


def s05_area(rng):
    if rng is None:
        r, d, back, last = 7, 12, 9, 9
        turns = 30, 0, 45
    else:
        r, d = rng.randint(3, 15), rng.randrange(4, 25, 2)
        back, last = rng.randint(3, 12), rng.randrange(5, 28, 2)
        need(len({r, d // 2, back}) == 3)
        turns = [rng.choice((0, 30, 60, 120, 150)) for _ in range(3)]
    ask = "Find the area. Leave π in your answer."
    return [
        question("area", ask, pi(r * r) + " cm²", ["π × %d²" % r],
                 rounds.circle(r, "%d cm" % r, turn=turns[0])),
        question("area", ask, pi(F(d, 2) ** 2) + " cm²",
                 ["The radius is %d cm." % (d // 2), "π × %d²" % (d // 2)],
                 rounds.circle(d / 2, "%d cm" % d, True, turns[1])),
        question("radius", "The area of a circle is %s cm². Find the "
                 "diameter." % pi(back ** 2), "%d cm" % (2 * back),
                 ["radius² = %d, so the radius is %d cm." % (back ** 2,
                                                           back)]),
        question("area_decimal", "Find the area to 1 decimal place.",
                 one(math.pi * last * last / 4, "cm²"),
                 ["The radius is %s cm." % plain(F(last, 2)),
                  "π × %s² = %s" % (plain(F(last, 2)), carried(
                      math.pi * last * last / 4))],
                 rounds.circle(last / 2, "%d cm" % last, True, turns[2])),
    ]


# ---- 6 and 7: parts of circles, and real problems --------------------

def half_circle(across, start=0):
    r = across / 2
    ends = polar(O, r, start + 180), polar(O, r, start)
    return figure(lines=[line(*ends)], arcs=[arc(O, r, start, 180)],
                  fills=[fill([arc(O, r, start, 180)])],
                  sizes=[size("%d cm" % across, *ends, -1, True)])


def s06_half_and_quarter(rng):
    if rng is None:
        across, r, starts, order = 16, 10, (0, 0), False
    else:
        across, r = rng.randrange(6, 31, 2), rng.randrange(4, 21, 2)
        starts = rng.choice((0, 90, 180, 270)), rng.choice((0, 90, 180, 270))
        order = rng.random() < .5
        need(across // 2 != r)
    half = across // 2
    first, second = half_circle(across, starts[0]), rounds.sector(
        r, 90, starts[1], "%d cm" % r)
    rows = [
        [question("part_area", "Find the area.", pi(F(half ** 2, 2)) + " cm²",
                  ["The radius is %d cm." % half,
                   "Half of %s" % pi(half ** 2)], first),
         question("part_edge", "Find the perimeter.", "%s + %d cm" % (
             pi(half), across),
                  ["Curved edge: half of %s = %s" % (pi(across), pi(half)),
                   "Straight edge: %d" % across], first)],
        [question("part_area", "Find the area.", pi(F(r * r, 4)) + " cm²",
                  ["A quarter of %s" % pi(r * r)], second),
         question("part_edge", "Find the perimeter.", "%s + %d cm" % (
             pi(F(r, 2)), 2 * r),
                  ["Curved edge: a quarter of %s = %s" % (pi(2 * r),
                                                         pi(F(r, 2))),
                   "Two straight edges: 2 × %d = %d" % (r, 2 * r)], second)]]
    if order:
        rows.reverse()
    return rows[0] + rows[1]


def box(width, height, left=0, low=0):
    return [(left, low), (left + width, low), (left + width, low + height),
            (left, low + height)]


def edges(points, role="boundary"):
    return [line(a, b, role) for a, b in zip(points,
                                            points[1:] + points[:1])]


def s07_real(rng):
    if rng is None:
        wheel, turns, lawn, cover, price = 70, 10, 7, 40, F(9, 2)
        side, (long, wide, hole) = 8, (10, 9, 8)
    else:
        wheel, turns = rng.randrange(40, 76, 5), rng.choice((10, 20, 50))
        lawn, cover = rng.randint(5, 12), rng.choice((20, 25, 30, 40, 50))
        price, side = F(rng.randrange(5, 20), 2), rng.randint(5, 12)
        hole = rng.randrange(6, 15, 2)
        long, wide = hole + rng.randint(2, 6), hole + rng.randint(1, 4)
        need(long > wide)
    ground = math.pi * lawn ** 2
    bags = math.ceil(ground / cover)
    need(2 <= bags <= 12 and .08 < ground / cover % 1 < .95)
    far = clear(math.pi * wheel * turns / 100)
    square = box(side, side)
    middle = side / 2, side / 2
    badge = figure(lines=edges(square), arcs=[arc(middle, side / 2)],
                   fills=[fill([arc(middle, side / 2)])])
    card, centre = box(long, wide), (long / 2, wide / 2)
    left = figure(
        lines=edges(card) + [line((centre[0] - hole / 2, centre[1]),
                                  (centre[0] + hole / 2, centre[1]),
                                  "construction")],
        arcs=[arc(centre, hole / 2)],
        fills=[fill([list(p) for p in card]),
               fill([arc(centre, hole / 2)], "none")],
        sizes=[size(long, card[0], card[1], -1, True),
               size(wide, card[1], card[2], -1, True),
               size(hole, (centre[0] - hole / 2, centre[1]),
                    (centre[0] + hole / 2, centre[1]))], dots=[centre])
    return [
        question("applied", "A wheel has a diameter of %d cm. How many metres "
                 "does it roll in %d full turns?" % (wheel, turns),
                 one(far, "m"),
                 ["One turn: π × %d = %s cm" % (wheel, carried(
                     math.pi * wheel)),
                  "%d turns: %s cm" % (turns, carried(100 * far)),
                  "Divide by 100 to change to metres."],
                 rounds.circle(wheel / 2, "%d cm" % wheel, True, 0)),
        question("applied", ["A circular lawn has a radius of %d m. One bag "
                             "of plant food covers %d m² and costs £%.2f." % (
                                 lawn, cover, float(price)),
                             "You can only buy whole bags. What is the least "
                             "you must spend? Give the exact cost in "
                             "pounds."],
                 "£%.2f" % float(bags * price),
                 ["Area: π × %d² = %s m²" % (lawn, carried(ground)),
                  "%s ÷ %d = %s, so %d bags" % (
                      carried(ground), cover, carried(ground / cover),
                      bags)]),
        question("applied", "Wire forms both the square and the circle "
                 "shown. The square has an area of %d cm². Find the total "
                 "length of wire." % side ** 2,
                 one(4 * side + math.pi * side),
                 ["Side of the square: √%d = %d cm" % (side ** 2, side),
                  "Square: 4 × %d = %d cm" % (side, 4 * side),
                  "Circle: π × %d = %s cm" % (side, carried(
                      math.pi * side))], badge),
        question("applied", "A circle is cut out of a rectangular card. All "
                 "lengths are in centimetres. Find the area of card that is "
                 "left.", one(long * wide - math.pi * hole ** 2 / 4, "cm²"),
                 ["Card: %d × %d = %d" % (long, wide, long * wide),
                  "Circle: π × %d² = %s" % (hole // 2, carried(
                      math.pi * hole ** 2 / 4))], left),
    ]


# ---- 8 to 11: sectors ------------------------------------------------

def sector_rows(r, turn, fig, first):
    part = turn_part(turn)
    share = "%d/%d" % (part.numerator, part.denominator)
    edge, cover = tidy(part * 2 * r), tidy(part * r * r)
    return [first,
            question("arc", "Find the length of the arc.", pi(edge) + " cm",
                     ["%s of the circumference, %s" % (share, pi(2 * r))],
                     fig),
            question("sector", "Find the area of the sector.",
                     pi(cover) + " cm²",
                     ["%s of the area of the circle, %s" % (share,
                                                           pi(r * r))], fig),
            question("sector_edge", "Find the perimeter of the sector.",
                     "%s + %d cm" % (pi(edge), 2 * r),
                     ["Arc: %s" % pi(edge),
                      "Two radii: 2 × %d = %d" % (r, 2 * r)], fig)]


def s08_fraction(rng):
    r, turn, start = (9, 120, 30) if rng is None else (
        rng.randint(4, 20), rng.choice(WIDE), spin(rng))
    need(turn != 90)
    part = turn_part(turn)
    fig = rounds.sector(r, turn, start, "%d cm" % r, "%d°" % turn, rest=True)
    return sector_rows(r, turn, fig, question(
        "fraction", "What fraction of the circle is the shaded sector?",
        "%d/%d" % (part.numerator, part.denominator),
        ["%d/360 = %d/%d" % (turn, part.numerator, part.denominator)], fig))


def larger(r, small, start):
    """The larger sector is shaded. Only the smaller angle is printed."""
    fig = rounds.sector(r, 360 - small, start, "%d cm" % r)
    fig["sizes"][0]["side"] = 1                    # in the shaded part
    fig["arcs"].append(arc(O, r, start - small, small, "guide"))
    fig["angles"] = [angle(O, start - small, small, "%d°" % small)]
    return fig


def s09_larger(rng):
    r, small, start = (8, 90, 90) if rng is None else (
        rng.randint(4, 20), rng.choice(WIDE), spin(rng))
    turn = 360 - small
    fig = larger(r, small, start)
    return sector_rows(r, turn, fig, question(
        "fraction", "Find the angle of the shaded sector.", "%d°" % turn,
        ["360° − %d° = %d°" % (small, turn)], fig))


def s10_calculator(rng):
    if rng is None:
        rows = (7, 50, 20), (F(13, 2), 74, 60), (11, 215, 100), (9, 140, 20)
    else:
        size_of = lambda: F(rng.randrange(8, 31), 2)
        rows = [(size_of(), rng.randint(38, 172), spin(rng))
                for _ in range(2)]
        rows += [(rng.randint(5, 15), rng.randint(200, 310), spin(rng)),
                 (rng.randint(5, 15), rng.randint(50, 160), spin(rng))]
        need(all(turn % 5 or r.denominator > 1 for r, turn, _ in rows[:2]))
        need(all(abs(turn - 90) > 4 for _, turn, _ in rows))
    figs = [rounds.sector(float(r), turn, start, "%s cm" % plain(r),
                          "%d°" % turn) for r, turn, start in rows]
    arcs = [turn / 360 * 2 * math.pi * float(r) for r, turn, _ in rows]
    cover = rows[1][1] / 360 * math.pi * float(rows[1][0]) ** 2
    edge = lambda i: "%d/360 × 2 × π × %s" % (rows[i][1], plain(rows[i][0]))
    third, last = float(rows[2][0]), float(rows[3][0])
    return [
        question("arc", "Find the length of the arc.", one(arcs[0]),
                 ["%s = %s" % (edge(0), carried(arcs[0]))], figs[0]),
        question("sector", "Find the area of the sector.", one(cover, "cm²"),
                 ["%d/360 × π × %s² = %s" % (rows[1][1], plain(rows[1][0]),
                                             carried(cover))], figs[1]),
        question("sector_edge", "Find the perimeter of the sector.",
                 one(arcs[2] + 2 * third),
                 ["Arc: %s = %s" % (edge(2), carried(arcs[2])),
                  "Two radii: 2 × %g = %g" % (third, 2 * third)], figs[2]),
        question("error", ["%s says that the perimeter of this sector is %s."
                           % (NAMES[1], one(arcs[3])),
                           "Explain the mistake. Then find the perimeter."],
                 "That is only the arc. Add the two radii. The perimeter is "
                 "%s." % one(arcs[3] + 2 * last),
                 ["Arc: %s = %s" % (edge(3), carried(arcs[3])),
                  "Two radii: 2 × %g = %g" % (last, 2 * last)], figs[3]),
    ]


def s11_backwards(rng):
    if rng is None:
        rows = (12, 120), (6, 90), (15, 60), (10, 72)
    else:
        rows = []
        for place in range(4):
            turn = rng.choice(TURNS)
            rows.append((rng.choice([r for r in range(4, 31) if (
                turn_part(turn) * (r * r if place % 2 else 2 * r)
            ).denominator == 1]), turn))
        need(len({r for r, _ in rows}) == 4 and len({t for _, t in rows}) > 2)
    edge = [turn_part(t) * 2 * r for r, t in rows]
    cover = [turn_part(t) * r * r for r, t in rows]
    for shown in (edge[0], cover[1], edge[2], cover[3]):
        tidy(shown, 1)
    share = [turn_part(t) for _, t in rows]
    part = lambda f: "%d/%d" % (f.numerator, f.denominator)
    (r1, t1), (r2, t2), (r3, t3), (r4, t4) = rows
    return [
        question("find_angle", "A sector has a radius of %d cm and an arc of "
                 "%s cm. Find its angle." % (r1, pi(edge[0])), "%d°" % t1,
                 ["The circumference is %s cm." % pi(2 * r1),
                  "The sector is %s of the circle." % part(share[0]),
                  "%s of 360° = %d°" % (part(share[0]), t1)]),
        question("find_angle", "A sector has a radius of %d cm and an area "
                 "of %s cm². Find its angle." % (r2, pi(cover[1])),
                 "%d°" % t2,
                 ["The area of the circle is %s cm²." % pi(r2 * r2),
                  "The sector is %s of the circle." % part(share[1]),
                  "%s of 360° = %d°" % (part(share[1]), t2)]),
        question("find_radius", "A sector has an angle of %d° and an arc of "
                 "%s cm. Find its radius." % (t3, pi(edge[2])), "%d cm" % r3,
                 ["The sector is %s of the circle." % part(share[2]),
                  "The circumference is %s cm." % pi(2 * r3),
                  "%d ÷ 2 = %d" % (2 * r3, r3)]),
        question("find_radius", "A sector has an angle of %d° and an area of "
                 "%s cm². Find its radius." % (t4, pi(cover[3])),
                 "%d cm" % r4,
                 ["The sector is %s of the circle." % part(share[3]),
                  "The area of the circle is %s cm²." % pi(r4 * r4),
                  "radius² = %d" % (r4 * r4)]),
    ]


# ---- 12 to 16: shapes made with circles ------------------------------

def ring(big, small, turns=(150, 20)):
    ends = polar(O, big, turns[0]), polar(O, small, turns[1])
    return figure(
        lines=[line(O, end, "construction") for end in ends],
        arcs=[arc(O, big), arc(O, small)],
        fills=[fill([arc(O, big)]), fill([arc(O, small)], "none")],
        sizes=[size("%d cm" % big, O, ends[0]),
               size("%d cm" % small, O, ends[1])], dots=[O])


def s12_rings(rng):
    if rng is None:
        big, small, pond, path = 10, 6, 5, 2
    else:
        big, pond = rng.randint(6, 15), rng.randint(3, 12)
        small, path = rng.randint(3, big - 2), rng.randint(1, 4)
        need(small / big > .4 and (big, small) != (pond + path, pond))
    fig = ring(big, small)
    whole = pond + path
    inner = polar(O, pond, 25)
    garden = figure(
        lines=[line(O, inner, "construction")],
        arcs=[arc(O, whole), arc(O, pond)],
        fills=[fill([arc(O, whole)]), fill([arc(O, pond)], "none")],
        sizes=[size("%d m" % pond, O, inner)], dots=[O])
    area = big ** 2 - small ** 2
    return [
        question("area", "Find the area of the larger circle.",
                 pi(big ** 2) + " cm²", ["π × %d²" % big], fig),
        question("ring", "Find the area of the shaded ring.",
                 pi(area) + " cm²",
                 ["%s − %s" % (pi(big ** 2), pi(small ** 2))], fig),
        question("ring", "A circular pond has a radius of %d m. The path "
                 "around it is %d m wide. Find the area of the path." % (
                     pond, path), pi(whole ** 2 - pond ** 2) + " m²",
                 ["The larger radius is %d + %d = %d m." % (pond, path,
                                                           whole),
                  "%s − %s" % (pi(whole ** 2), pi(pond ** 2))], garden),
        question("error", ["%s says: “%d − %d = %d, so the area of the ring "
                           "is π × %d² = %s cm².”" % (
                               NAMES[0], big, small, big - small, big - small,
                               pi((big - small) ** 2)),
                           "Explain the mistake."],
                 "Find the area of each circle first, and then subtract. The "
                 "ring is %s cm²." % pi(area),
                 ["%d² − %d² = %d, but %d² = %d" % (
                     big, small, area, big - small, (big - small) ** 2)],
                 fig),
    ]


def stadium(long, tall, unit=""):
    r = tall / 2
    a, b, c, d = box(long, tall)
    left, right = (0, r), (long, r)
    caps = arc(right, r, -90, 180), arc(left, r, 90, 180)
    return figure(
        lines=[line(a, b), line(c, d), line(b, c, "guide"),
               line(d, a, "guide")], arcs=list(caps),
        fills=[fill([list(a), list(b), caps[0], list(c), list(d), caps[1]])],
        sizes=[size("%d%s" % (long, unit), a, b, -1),
               size("%d%s" % (tall, unit), b, c)])


def s13_ends(rng):
    if rng is None:
        long, tall, track, bend, laps = 12, 6, 90, 50, 4
    else:
        tall = rng.randrange(4, 17, 2)
        long = tall + rng.randint(2, 12)
        track, bend = rng.randrange(70, 111, 5), rng.randrange(40, 70, 5)
        laps = rng.randint(3, 8)
    r = tall // 2
    fig = stadium(long, tall)
    lap = 2 * track + math.pi * bend
    return [
        question("compound", "All lengths are in centimetres. Find the total "
                 "length of the two curved edges. Leave π in your answer.",
                 pi(tall) + " cm",
                 ["The two semicircles make one circle with a diameter of %d "
                  "cm." % tall], fig),
        question("compound", "All lengths are in centimetres. Find the "
                 "perimeter. Leave π in your answer.",
                 "%d + %s cm" % (2 * long, pi(tall)),
                 ["The dashed lines are inside the shape, so leave them "
                  "out.", "2 × %d + %s" % (long, pi(tall))], fig),
        question("compound", "All lengths are in centimetres. Find the area. "
                 "Leave π in your answer.",
                 "%d + %s cm²" % (long * tall, pi(r * r)),
                 ["Rectangle: %d × %d = %d" % (long, tall, long * tall),
                  "Two semicircles: π × %d² = %s" % (r, pi(r * r))], fig),
        question("compound", "This is a running track. %s runs %d laps. How "
                 "far is that, to the nearest metre?" % (NAMES[3], laps),
                 "%d m" % round(whole_metres(laps * lap)),
                 ["One lap: 2 × %d + π × %d = %s m" % (track, bend,
                                                      carried(lap)),
                  "%d × %s = %s" % (laps, carried(lap),
                                    carried(laps * lap))],
                 stadium(track, bend, " m")),
    ]


def whole_metres(value):
    need(abs(value % 1 - .5) > .05)
    return value


def s14_in_square(rng):
    side, corner = (10, 0) if rng is None else (rng.randrange(4, 25, 2),
                                                rng.randrange(4))
    r = side // 2
    square, middle = box(side, side), (r, r)

    def fig(whole=True):
        fills = [fill([list(p) for p in square]),
                 fill([arc(middle, r)], "none")]
        if not whole:
            start = 180 + 90 * corner
            fills = [fill([list(square[corner]),
                           polar(middle, r, start),
                           arc(middle, r, start, 90)], "peach")]
        return figure(lines=edges(square), arcs=[arc(middle, r)],
                      fills=fills, sizes=[size("%d cm" % side, square[0],
                                               square[1], -1, True)],
                      dots=[middle])
    return [
        question("parts", "Find the radius of the circle.", "%d cm" % r,
                 ["The diameter is the side of the square.",
                  "%d ÷ 2 = %d" % (side, r)], fig()),
        question("compound", "Find the total area of the four shaded "
                 "corners.", "%d − %s cm²" % (side ** 2, pi(r * r)),
                 ["Square: %d² = %d" % (side, side ** 2),
                  "Circle: π × %d² = %s" % (r, pi(r * r))], fig()),
        question("compound", "Find the area of the shaded corner.",
                 "%d − %s cm²" % (r * r, pi(F(r * r, 4))),
                 ["It is a quarter of the area outside the circle.",
                  "(%d − %s) ÷ 4" % (side ** 2, pi(r * r))], fig(False)),
        question("compound", "Find the perimeter of the shaded corner.",
                 "%d + %s cm" % (side, pi(F(r, 2))),
                 ["Two straight edges: 2 × %d = %d" % (r, side),
                  "A quarter of the circumference: %s ÷ 4 = %s" % (
                      pi(side), pi(F(r, 2)))], fig(False)),
    ]


def s15_semicircles(rng):
    if rng is None:
        a, b, c, flip = 16, 12, 20, False
    else:
        a, b, c = rng.choice(((3, 4, 5), (6, 8, 10), (9, 12, 15),
                              (12, 16, 20), (5, 12, 13), (10, 24, 26),
                              (8, 15, 17), (15, 20, 25), (18, 24, 30)))
        if rng.random() < .5:
            a, b = b, a
        flip = rng.random() < .5
    sign = -1 if flip else 1
    corner, left, top = (0, 0), (sign * a, 0), (0, b)
    middle = sign * a / 2, b / 2
    lean = math.degrees(math.atan2(b, -sign * a))
    curves = (arc((sign * a / 2, 0), a / 2, 180, 180),
              arc((0, b / 2), b / 2, 90 if not flip else -90, 180),
              arc(middle, c / 2, lean - 180 if not flip else lean, 180))
    fig = figure(
        lines=edges([corner, left, top]), arcs=list(curves),
        fills=[fill([list(corner), list(left), list(top)])]
        + [fill([curve], "peach") for curve in curves],
        sizes=[size(a, corner, left, sign), size(b, corner, top, -sign)],
        angles=[angle(corner, 0 if not flip else 90, 90)])
    quarter = [F(n * n, 8) for n in (a, b, c)]
    small = "%s + %s" % (pi(quarter[0]), pi(quarter[1]))
    return [
        question("parts", "All lengths are in centimetres. Find the length "
                 "of the longest side of the triangle.", "%d cm" % c,
                 ["Use Pythagoras: %d² + %d² = %d" % (a, b, c * c),
                  "√%d = %d" % (c * c, c)], fig),
        question("compound", "Find the perimeter of the whole shape.",
                 pi(F(a + b + c, 2)) + " cm",
                 ["Each semicircle has half of π × diameter.",
                  "%s + %s + %s" % tuple(pi(F(n, 2)) for n in (a, b, c))],
                 fig),
        question("compound", "Find the area of the whole shape.",
                 "%d + %s cm²" % (a * b // 2, pi(sum(quarter))),
                 ["Triangle: ½ × %d × %d = %d" % (a, b, a * b // 2),
                  "Semicircles: %s + %s" % (small, pi(quarter[2]))], fig),
        question("proof", "Show that the largest semicircle has the same "
                 "area as the other two together.",
                 "%s = %s, which is the area of the largest semicircle." % (
                     small, pi(quarter[2])),
                 ["The radii are %s, %s and %s cm." % tuple(
                     plain(F(n, 2)) for n in (a, b, c)),
                  "This works because %d² + %d² = %d²." % (a, b, c)], fig),
    ]


def s16_mixed(rng):
    if rng is None:
        (r1, t1), half, (r3, t3), (r4, t4) = (15, 48), 6, (10, 270), (10, 90)
        start = 30
    else:
        r1, t1 = rng.randint(6, 24), rng.choice((45, 48, 50, 70, 80, 100,
                                                 108, 140, 150))
        half = rng.randrange(4, 21, 2)
        r3, t3 = rng.randint(4, 18), rng.choice((210, 225, 240, 270, 300))
        r4, t4 = rng.randint(3, 12), rng.choice((40, 90))
        start = spin(rng)
    edge = tidy(turn_part(t1) * 2 * r1, 1)
    curve = tidy(turn_part(t3) * 2 * r3, 1)
    times = {90: 2, 40: 3}[t4]
    part = turn_part(t3)
    return [
        question("mixed", "Find the length of the arc.", pi(edge) + " cm",
                 ["%d/360 × %s" % (t1, pi(2 * r1))],
                 rounds.sector(r1, t1, start, "%d cm" % r1, "%d°" % t1)),
        question("mixed", "A semicircle has an area of %s cm². Find its "
                 "perimeter." % pi(half ** 2 // 2),
                 "%s + %d cm" % (pi(half), 2 * half),
                 ["The area of the full circle is %s, so the radius is %d "
                  "cm." % (pi(half ** 2), half),
                  "Curved edge: %s. Straight edge: %d" % (pi(half),
                                                         2 * half)]),
        question("mixed", "A sector has a radius of %d cm. Its perimeter is "
                 "(%d + %s) cm. Find its angle." % (r3, 2 * r3, pi(curve)),
                 "%d°" % t3,
                 ["The two radii make %d cm, so the arc is %s cm." % (
                     2 * r3, pi(curve)),
                  "The arc is %d/%d of the circumference, %s." % (
                      part.numerator, part.denominator, pi(2 * r3))]),
        question("mixed", "A circle has a radius of %d cm. A sector with an "
                 "angle of %d° has the same area. Find the radius of the "
                 "sector." % (r4, t4), "%d cm" % (times * r4),
                 ["The sector is 1/%d of its own circle." % times ** 2,
                  "Its circle has an area of %d × %s = %s." % (
                      times ** 2, pi(r4 ** 2), pi((times * r4) ** 2))]),
    ]


# ---- 17 to 20: Higher ------------------------------------------------

def s17_theorem(rng):
    if rng is None:
        r, at_b, start, along = 9, 125, 35, 40
    else:
        r, at_b = rng.randint(5, 14), rng.randint(105, 145)
        start, along = rng.choice((10, 35, 60, 200, 230)), rng.randint(35, 65)
    big, small = 2 * at_b, 360 - 2 * at_b
    a, c = polar(O, r, start), polar(O, r, start + small)
    b = polar(O, r, start + small * along / 100)
    fig = figure(
        lines=[line(O, a), line(O, c), line(a, b), line(b, c)],
        arcs=[arc(O, r)],
        fills=[fill([list(O), arc(O, r, start + small, big)])],
        sizes=[size("%d cm" % r, O, a, -1)],
        names=[name("A", a, start), name("C", c, start + small),
               name("B", b, start + small * along / 100),
               name("O", O, start + small / 2 + 180)],
        angles=[inside(b, a, c, "%d°" % at_b)], dots=[O])
    edge = big / 360 * 2 * math.pi * r
    cover = big / 360 * math.pi * r * r
    other = small / 360 * math.pi * r * r
    return [
        question("theorem", "Find the angle of the shaded sector. Give a "
                 "reason.", "%d°. The angle at the centre is twice the angle "
                 "at the circumference." % big,
                 ["2 × %d° = %d°" % (at_b, big)], fig),
        question("theorem", "Find the area of the shaded sector.",
                 one(cover, "cm²"),
                 ["%d/360 × π × %d² = %s" % (big, r, carried(cover))], fig),
        question("theorem", "Find the perimeter of the shaded sector.",
                 one(edge + 2 * r),
                 ["Arc: %d/360 × 2 × π × %d = %s" % (big, r, carried(edge)),
                  "Two radii: 2 × %d = %d" % (r, 2 * r)], fig),
        question("theorem", "Find the area of the unshaded sector.",
                 one(other, "cm²"),
                 ["360° − %d° = %d°" % (big, small),
                  "%d/360 × π × %d² = %s" % (small, r, carried(other))],
                 fig),
    ]


def inside(at, a, b, label):
    """The angle mark between two lines from a corner."""
    way = lambda p: math.degrees(math.atan2(p[1] - at[1], p[0] - at[0]))
    turn = (way(b) - way(a) + 180) % 360 - 180
    return angle(at, way(a), turn, label)


def segment(r, turn, start, major=False, triangle=False):
    a, b = polar(O, r, start), polar(O, r, start + turn)
    if major:
        path = [arc(O, r, start + turn, 360 - turn)]
    else:
        path = [arc(O, r, start, turn)]
    fills = [fill(path)]
    if triangle:
        fills.append(fill([list(O), a, b], "peach"))
    return figure(
        lines=[line(O, a), line(O, b), line(a, b)], arcs=[arc(O, r)],
        fills=fills, sizes=[size("%d cm" % r, O, a, -1)],
        angles=[angle(O, start, turn, None if turn == 90 else "%d°" % turn)],
        dots=[O])


def s18_segment(rng):
    r, start = (10, 0) if rng is None else (rng.randrange(4, 21, 2),
                                            spin(rng, (0, 45, 90, 180, 225,
                                                       270)))
    quarter, half = F(r * r, 4), r * r // 2
    sheet = rounds.sector(r, 90, start, "%d cm" % r, rest=True)
    return [
        question("sector", "Find the area of the shaded sector.",
                 pi(quarter) + " cm²", ["A quarter of %s" % pi(r * r)],
                 sheet),
        question("segment", "Find the area of the triangle.",
                 "%d cm²" % half, ["½ × %d × %d = %d" % (r, r, half)],
                 segment(r, 90, start, triangle=True)),
        question("segment", "Find the area of the shaded segment.",
                 "%s − %d cm²" % (pi(quarter), half),
                 ["Sector − triangle"], segment(r, 90, start)),
        question("segment", "Find the area of the shaded segment.",
                 "%s + %d cm²" % (pi(3 * quarter), half),
                 ["Three quarters of the circle, and the triangle",
                  "Three quarters of %s = %s" % (pi(r * r),
                                                pi(3 * quarter))],
                 segment(r, 90, start, True)),
    ]


def roots(value):
    """9√3 or √3."""
    value = F(value)
    top = "√3" if value.numerator == 1 else "%d√3" % value.numerator
    return top if value.denominator == 1 else "%s/%d" % (top,
                                                        value.denominator)


def s19_any_segment(rng):
    if rng is None:
        r, turn, start, (last, second), tilt = 8, 120, 30, (6, 60), 0
    else:
        r, turn = rng.randint(5, 16), rng.choice(
            [rng.randint(65, 84), rng.randint(97, 125)])
        last, second = rng.randrange(4, 19, 2), rng.choice((60, 120))
        # A wide angle opens straight up or down, to leave room for its label.
        start, tilt = (spin(rng) if size_ < 90 else
                       rng.choice((90, 270)) - size_ / 2
                       for size_ in (turn, second))
        need(last != r)
    part = turn / 360 * math.pi * r * r
    flat = r * r * math.sin(math.radians(turn)) / 2
    fig = segment(r, turn, start)
    cover, root = turn_part(second) * last ** 2, F(last ** 2, 4)
    tidy(cover)
    return [
        question("sector", "Find the area of the sector to 1 decimal place.",
                 one(part, "cm²"),
                 ["%d/360 × π × %d² = %s" % (turn, r, carried(part))],
                 rounds.sector(r, turn, start, "%d cm" % r, "%d°" % turn,
                               rest=True)),
        question("segment", "Find the area of the triangle to 1 decimal "
                 "place.", one(flat, "cm²"),
                 ["½ × %d × %d × sin(%d°) = %s" % (r, r, turn,
                                                  carried(flat))],
                 segment(r, turn, start, triangle=True)),
        question("segment", "Find the area of the shaded segment to 1 "
                 "decimal place.", one(part - flat, "cm²"),
                 ["Sector − triangle", "%s − %s" % (carried(part),
                                                    carried(flat))], fig),
        question("segment", "Find the exact area of the shaded segment.",
                 "%s − %s cm²" % (pi(cover), roots(root)),
                 ["Sector: %s" % pi(cover),
                  "Triangle: ½ × %d × %d × √3/2 = %s" % (last, last,
                                                       roots(root))],
                 segment(last, second, tilt)),
    ]


def s20_overlap(rng):
    r = 6 if rng is None else rng.randrange(2, 31, 2)
    lift = r * math.sqrt(3) / 2
    a, b, c = (-r, 0), (0, 0), (r, 0)
    p, q = (-r / 2, lift), (-r / 2, -lift)
    bow = lambda centre, start, sweep: arc(centre, r, start, sweep)
    everything = [arc(centre, r) for centre in (a, b, c)]
    crossing = [name("A", a, 180), name("B", b, 0), name("P", p, 90),
                name("Q", q, 270)]
    pair = lambda lines, fills: figure(
        lines=lines, arcs=everything[:2], fills=fills, names=crossing,
        dots=[a, b])
    base = line(a, b)
    three_sides = pair([base, line(a, p), line(b, p)],
                       [fill([list(a), list(b), list(p)])])
    slice_of_a = pair([line(a, p), line(a, q)],
                      [fill([list(a), bow(a, -60, 120)], "peach")])
    lens = [bow(a, -60, 120), bow(b, 120, 120)]
    both = pair([], [fill(lens)])
    halved = pair([line(p, q)], [fill(lens)])
    centre_part = figure(
        arcs=everything,
        fills=[fill([arc(b, r)]), fill([arc(a, r)], "none"),
               fill([arc(c, r)], "none")],
        names=[name("A", a, 180), name("B", b, 90), name("C", c, 0)],
        dots=[a, b, c])
    third, square = F(r * r, 3), r * r
    overlap = "%s − %s cm²" % (pi(2 * third), roots(F(square, 2)))
    return [
        question("proof", "The circles have centres A and B, and a radius of "
                 "%d cm. Each passes through the other’s centre. Explain why "
                 "triangle ABP is equilateral." % r,
                 "AB and AP are radii of one circle. AB and BP are radii of "
                 "the other. So all three sides are %d cm." % r,
                 ["Every angle in the triangle is 60°."], three_sides),
        question("overlap", "Both circles have a radius of %d cm. Find the "
                 "area of the shaded sector with centre A." % r, pi(third) + " cm²",
                 ["Angle PAQ = 60° + 60° = 120°",
                  "The sector is 1/3 of the circle, %s." % pi(square)],
                 slice_of_a, three_sides),
        question("overlap", "Both circles have a radius of %d cm. Find the "
                 "area common to both circles." % r, overlap,
                 ["The chord PQ cuts the overlap into two equal segments.",
                  "Triangle APQ: ½ × %d × %d × sin(120°) = %s" % (
                      r, r, roots(F(square, 4))),
                  "One segment: %s − %s" % (pi(third), roots(F(square, 4)))],
                 both, halved),
        question("overlap", "Each circle has a radius of %d cm. A, B and C "
                 "are collinear. The two outer circles pass through B. Find "
                 "the area inside the middle circle but outside both outer "
                 "circles." % r,
                 "%s − %s cm²" % (roots(square), pi(third)),
                 ["Start with circle B and take away two overlaps.",
                  "Each overlap: %s" % overlap,
                  "%s − 2 × (%s)" % (pi(square), overlap[:-4])],
                 centre_part),
    ]


# ---- Assembly ---------------------------------------------------------

BUILDERS = (
    s01_parts, s02_wheel, s03_circumference, s04_rearrange, s05_area,
    s06_half_and_quarter, s07_real, s08_fraction, s09_larger, s10_calculator,
    s11_backwards, s12_rings, s13_ends, s14_in_square, s15_semicircles,
    s16_mixed, s17_theorem, s18_segment, s19_any_segment, s20_overlap)


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")
    yield from ladder_kit.vary(
        KEY, BUILDERS, plan.STAGES, seed, plan.expected_form, attempts=600)
