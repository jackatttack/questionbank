"""Similarity v1: matching shapes, scale factors and triangles in a picture.

Role: generate · Part of: questionbank/similarity · Pure

Stages 1 to 19, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/SIMILARITY.txt. Areas, volumes, mass and units (stages 20 to 40)
are in similarity_measures.py, and the pictures and number formats they share
are in similarity_work.py.
"""

from fractions import Fraction as F
from math import radians, sin

from . import ladder_kit
from . import similarity_measures as measures
from . import similarity_plan as plan
from .geometry_figure import figure, segment
from .probability_work import chosen, need, pick
from .similarity_work import (
    card, cards, crossing, crossing_figure, factor, nested, nested_figure,
    picture, places, plane, question, ratio, show, sides, table, times, unit)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
STAGES = plan.STAGES
instruction = plan.instruction
OLDER = True         # shorter_ladders has the ladders to use now

TIMES = {2: "twice", 3: "three times", 4: "four times"}

# Uneven triangles (short, middle, long) that draw clearly at any turn.
SCALENE = ((4, 5, 6), (4, 6, 7), (5, 6, 8), (5, 6, 7), (4, 6, 8), (6, 7, 8),
           (5, 7, 8), (6, 8, 9), (4, 5, 7), (6, 7, 9), (5, 7, 9), (5, 8, 9))
SMALL = ((3, 4, 5), (2, 4, 5), (3, 5, 6), (3, 4, 6), (4, 5, 6), (2, 5, 6),
         (4, 5, 7), (3, 5, 7), (4, 6, 7))


# ---- A. What survives a change of size? ------------------------------

def which_copy(rng):
    a, b, k, j, order = chosen(rng, (3, 2, 2, F(3, 2), "ABC"), lambda r: (
        r.randint(2, 5), r.randint(2, 5), r.choice((2, 3)),
        r.choice((F(3, 2), F(5, 2), F(1), F(2), F(3))),
        "".join(r.sample("ABC", 3))))
    need(a != b and j != k and j * b != k * b)
    need(places(j * b, 1) != F(k * a * a, b))        # not a turned copy
    need(j * b != k * a)                             # not a square
    copy, bad, turned = order
    sizes = {copy: (k * a, k * b), bad: (k * a, j * b), turned: (k * b, k * a)}

    def size(wide, high):
        return "%s by %s" % (show(wide), show(high))
    fig = cards(*[card(name, *pair, across=size(*pair)) for name, pair in
                  [("Original", (a, b))] + sorted(sizes.items())])
    return [
        question("pick_copy",
                 "Which card is %s as wide and %s as high as the original?"
                 % (TIMES[k], TIMES[k]), copy,
                 ["%d × %d = %d and %d × %d = %d" % (a, k, k * a, b, k, k * b)],
                 fig),
        question("one_side_only",
                 "Card %s is %s as wide as the original. Explain why it is "
                 "not similar to the original." % (bad, TIMES[k]),
                 ("Its height has not changed." if j == 1 else
                  "Its height is multiplied by %s, not by %d." % (show(j), k)),
                 ["%s ÷ %d = %s" % (show(j * b), b, show(j)),
                  "Both sides must be multiplied by the same number."], fig,
                 worked=picture("overlay", pairs=[
                     [[a, b], [k * a, k * b], copy],
                     [[a, b], [k * a, float(j * b)], bad]])),
        question("turned_copy",
                 "Turn card %s through 90°. Which card does it match exactly?"
                 % turned, copy,
                 ["Turning a shape does not change its lengths."], fig),
        question("make_copy",
                 "Give the width and height of another card that is similar to "
                 "the original and larger than it.",
                 "For example, %d by %d" % ((k + 1) * a, (k + 1) * b),
                 ["Multiply both sides by the same number.",
                  "%d × %d = %d and %d × %d = %d" % (
                      a, k + 1, (k + 1) * a, b, k + 1, (k + 1) * b)], fig)]


def different_position(rng):
    small, k, slip, turns, flip = chosen(
        rng, ((3, 4, 5), 2, -1, (0, 0, 145, 0), True), lambda r: (
            r.choice(SMALL), r.choice((2, 2, 3)), r.choice((-1, 1, -2)),
            (0, r.choice((20, 90, 200)), r.choice((60, 145, 215)),
             r.choice((0, 180))), True))
    p, q, r_ = small
    need(sum(small) * k <= 34)
    big = tuple(k * v for v in small)
    wrong = big[:2] + (big[2] + slip,)
    need(wrong[1] < wrong[2] < wrong[0] + wrong[1])

    def drawn(name, lengths, turn, reflect=False):
        short, middle, long = lengths
        points = sides(long, short, middle, "PQR", turn, reflect)
        return {"name": name, "points": [list(points[n]) for n in "PQR"],
                "labels": [show(long), show(middle), show(short)]}
    fig = picture("triangles", above=True, triangles=[
        drawn("A", small, turns[0]), drawn("B", small, turns[1], flip),
        drawn("C", big, turns[2]), drawn("D", wrong, turns[3])])
    return [
        question("congruent_copy",
                 "Which other triangle would fit exactly on top of triangle A "
                 "after a turn or a flip?", "B",
                 ["Its sides are also %d, %d and %d." % small], fig),
        question("pick_copy",
                 "Which triangle is larger than triangle A and similar to it?",
                 "C", ["%d × %d = %d, %d × %d = %d and %d × %d = %d" % (
                     p, k, k * p, q, k, k * q, r_, k, k * r_)], fig),
        question("wrong_side",
                 "Triangle D is not similar to triangle A. Which side is "
                 "wrong? What should it be?",
                 "The side of %d should be %d." % (wrong[2], big[2]),
                 ["%d ÷ %d = %d and %d ÷ %d = %d" % (
                     big[0], p, k, big[1], q, k),
                  "The longest side should be %d × %d = %d." % (
                      r_, k, big[2])], fig),
        question("congruent_copy",
                 "Is triangle B similar to triangle A? If so, write down the "
                 "scale factor.", "Yes, with scale factor 1",
                 ["Every side is multiplied by 1.",
                  "Congruent shapes are also similar."], fig)]


def add_or_multiply(rng):
    a, b, c = chosen(rng, (4, 6, 4), lambda r: (
        r.randint(2, 8), r.randint(3, 12), r.randint(2, 8)))
    need(a < b <= 2 * a)
    x, y = a + c, b + c
    first, second = F(x, a), F(y, b)
    long, short = b * first, a * second
    need(long.denominator <= 3 and short.denominator <= 5)
    need(first.denominator <= 5 and second.denominator <= 6)
    fig = cards(card("Original photo", a, b, "%d cm" % a, "%d cm" % b),
                card("New photo", x, y, "%d cm" % x, "%d cm" % y))
    return [
        question("scale_factor",
                 "What is each side of the original photo multiplied by to get "
                 "the new photo?",
                 "The short side by %s and the long side by %s" % (
                     factor(first), factor(second)),
                 ["%d ÷ %d = %s" % (x, a, factor(first)),
                  "%d ÷ %d = %s" % (y, b, factor(second))], fig),
        question("added_length",
                 "Is the new photo similar to the original? Explain.",
                 "No. The two sides have different scale factors.",
                 ["Adding %d cm to both sides changes the shape." % c], fig,
                 worked=picture("overlay", pairs=[
                     [[a, b], [x, float(long)], "Similar"],
                     [[a, b], [x, y], "Not similar"]])),
        question("repair_length",
                 "The short side of the new photo stays at %d cm. How long "
                 "should its long side be, so that the photos are similar?"
                 % x, unit(long),
                 ["The scale factor is %s." % factor(first),
                  times(b, first)], fig),
        question("repair_length",
                 "The long side of the new photo stays at %d cm. How long "
                 "should its short side be, so that the photos are similar?"
                 % y, unit(short),
                 ["The scale factor is %s." % factor(second),
                  times(a, second)], fig)]


# ---- B. Read the direction -------------------------------------------

def every_length(rng):
    a, k, b, c, angle = chosen(rng, (3, 4, 5, F(3, 2), 65), lambda r: (
        r.randint(2, 9), r.randint(2, 6), r.randint(3, 12),
        F(r.randrange(3, 20, 2), 2), r.randint(25, 85)))
    need(len({a, b, a * k, b * k}) == 4 and a > 1)
    fig = table(["", "First side", "Second side", "Third side"],
                ["Original", unit(a), unit(b), unit(c)],
                ["Copy", unit(a * k), "", ""])

    def ask(length):
        return question("scale_up",
                        "A side of the original is %s long. How long is it in "
                        "the copy?" % unit(length), unit(length * k),
                        [times(length, k)], fig)
    return [
        question("scale_factor",
                 "How many lengths of %d cm fit along %d cm? This is the scale "
                 "factor." % (a, a * k), str(k),
                 ["%d ÷ %d = %d" % (a * k, a, k)], fig),
        ask(b), ask(c),
        question("same_angle",
                 "One angle in the original is %d°. What is the matching angle "
                 "in the copy?" % angle, "%d°" % angle,
                 ["Lengths change. Angles stay the same."], fig)]


def there_and_back(rng):
    h, k, b = chosen(rng, (6, 3, 8), lambda r: (
        r.randint(4, 12), r.randint(2, 6), r.randint(3, 14)))
    need(h != b and b * k != h and h * k <= 60)
    fig = table(["", "Small pennant", "Large pennant"],
                ["Height", unit(h), unit(h * k)], ["Base", "", unit(b * k)])
    return [
        question("scale_factor",
                 "Find the scale factor from the small pennant to the large "
                 "pennant.", str(k), ["%d ÷ %d = %d" % (h * k, h, k)], fig),
        question("scale_back",
                 "Find the scale factor from the large pennant to the small "
                 "pennant.", "1/%d" % k,
                 ["%d ÷ %d = 1/%d" % (h, h * k, k),
                  "Dividing by %d is the same as multiplying by 1/%d." % (
                      k, k)], fig),
        question("scale_down", "Find the base of the small pennant.", unit(b),
                 ["%d ÷ %d = %s" % (b * k, k, unit(b))], fig),
        question("check_back",
                 "Multiply your answer for the small base by the scale factor "
                 "to check it. Write down the calculation.",
                 "%d × %d = %d" % (b, k, b * k),
                 ["This is the base of the large pennant."], fig)]


def between_whole_numbers(rng):
    p, m, u, v = chosen(rng, (2, 4, 7, 9), lambda r: (
        r.randint(2, 6), r.randint(2, 6), r.randint(2, 12),
        r.randint(2, 12)))
    q = p + 1
    need(len({m, u, v}) == 3)
    f = F(q, p)
    fig = table(["", "First side", "Second side", "Third side"],
                ["Small shape", unit(p * m), unit(p * u), ""],
                ["Large shape", unit(q * m), "", unit(q * v)])
    return [
        question("compare_lengths",
                 "Write the ratio of lengths, small : large, in its simplest "
                 "form.", ratio(p, q),
                 ["%d : %d. Divide both by %d." % (p * m, q * m, m)], fig),
        question("scale_factor",
                 "Find the scale factor from the small shape to the large "
                 "shape. Write it as a fraction.", factor(f),
                 ["%d ÷ %d = %s" % (q * m, p * m, factor(f))], fig),
        question("scale_up",
                 "A side of the small shape is %d cm. Find the matching side "
                 "of the large shape." % (p * u), unit(q * u),
                 ["%d ÷ %d = %d, then %d × %d = %d" % (
                     p * u, p, u, u, q, q * u)], fig),
        question("scale_down",
                 "A side of the large shape is %d cm. Find the matching side "
                 "of the small shape." % (q * v), unit(p * v),
                 ["Now the scale factor is %d/%d." % (p, q),
                  "%d ÷ %d = %d, then %d × %d = %d" % (
                      q * v, q, v, v, p, p * v)], fig)]


def reduction(rng):
    unit_size, f = chosen(rng, (5, F(2, 5)), lambda r: (
        r.choice((2, 4, 5, 6, 8, 10)),
        r.choice((F(1, 2), F(2, 5), F(3, 5), F(3, 4), F(1, 4), F(3, 10),
                  F(4, 5), F(1, 5)))))
    high, wide, across = (v * unit_size for v in (3, 4, 5))
    for value in (high, wide, across):
        places(value * f, 1)
    fig = table(["", "Original", "Reduced copy"],
                ["Width", unit(wide), unit(wide * f)],
                ["Height", unit(high), ""],
                ["Diagonal", "", unit(across * f)])
    cut = 100 * (1 - f)
    return [
        question("scale_factor",
                 "Find the scale factor from the original to the copy. Write "
                 "it as a fraction in its simplest form.", factor(f),
                 ["%s ÷ %d = %s" % (show(wide * f), wide, factor(f)),
                  "The scale factor is less than 1, so the copy is smaller."],
                 fig),
        question("scale_up", "Find the height of the copy.", unit(high * f),
                 [times(high, f)], fig),
        question("scale_down", "Find the diagonal of the original.",
                 unit(across),
                 ["Going back, divide by %s. This is the same as multiplying "
                  "by %s." % (factor(f), factor(1 / f)),
                  times(across * f, 1 / f)], fig),
        question("percent_smaller",
                 "Find the percentage decrease in the width.",
                 show(cut) + "%",
                 ["%s = %s, so the copy is %s%% as wide." % (
                     factor(f), show(100 * f) + "%", show(100 * f)),
                  "100%% − %s%% = %s%%" % (show(100 * f), show(cut))], fig)]


# ---- C. Find missing lengths -----------------------------------------

def matching_side(rng):
    a, b, k = chosen(rng, (5, 8, 3), lambda r: (
        r.randint(3, 9), r.randint(4, 14), r.randint(2, 5)))
    need(a < b < 2.4 * a and a * k != b and b * k <= 45)
    fig = cards(card("Small", b, a, unit(b), unit(a)),
                card("Large", b * k, a * k, "x cm", unit(a * k)))
    around = 2 * (a + b)
    return [
        question("matching_side",
                 "Which two lengths can you use to find the scale factor? Say "
                 "why.", "%d cm and %d cm. They are matching sides." % (
                     a, a * k), ["They are both the shorter side."], fig),
        question("scale_up", "Find x.", str(b * k),
                 ["%d ÷ %d = %d" % (a * k, a, k),
                  "%d × %d = %d" % (b, k, b * k)], fig),
        question("perimeter", "Find the perimeter of the small rectangle.",
                 unit(around), ["2 × (%d + %d) = %d" % (a, b, around)], fig),
        question("perimeter", "Find the perimeter of the large rectangle.",
                 unit(around * k),
                 ["Every side is multiplied by %d, so the perimeter is too." % k,
                  times(around, k)], fig)]


def perimeters(rng):
    q, p, t, u, v = chosen(rng, (4, 7, 7, 3, 1), lambda r: (
        r.randint(2, 5), r.randint(3, 8), r.randint(5, 12), r.randint(2, 5),
        r.randint(1, 4)))
    f = F(p, q)
    need(p > q and f.denominator == q and v < u and 2 * u < t)
    need(2 * v <= t - u - v <= 2 * u)       # the other two sides are possible
    fig = table(["", "Small polygon", "Large polygon"],
                ["Perimeter", unit(q * t), unit(p * t)],
                ["Longest side", unit(q * u), ""],
                ["Shortest side", "", unit(p * v)])
    return [
        question("scale_factor",
                 "Find the scale factor from the small polygon to the large "
                 "polygon.", factor(f),
                 ["%d ÷ %d = %s" % (p * t, q * t, factor(f))], fig),
        question("scale_up", "Find the longest side of the large polygon.",
                 unit(p * u), [times(q * u, f)], fig),
        question("scale_down", "Find the shortest side of the small polygon.",
                 unit(q * v), ["Going back, multiply by %s." % factor(1 / f),
                               times(p * v, 1 / f)], fig),
        question("perimeter_why",
                 "Explain why the perimeter has the same scale factor as the "
                 "sides.",
                 "Every side is multiplied by %s, so their total is too."
                 % factor(f), [], fig)]


# (object, the scales 1 : n that suit it, and the least and greatest real
# length, width and height in metres)
MODELS = (
    ("boat", (20, 25, 40, 50), (4, 12), (F(3, 2), 4), (F(3, 2), 4)),
    ("lorry", (40, 50), (6, 14), (2, F(26, 10)), (F(5, 2), 4)),
    ("bus", (40, 50, 80), (9, 13), (F(24, 10), F(26, 10)), (3, F(22, 5))),
    ("van", (20, 25, 40), (4, 7), (F(18, 10), F(24, 10)), (F(18, 10), 3)),
    ("train carriage", (80, 100), (16, 24), (F(26, 10), 3), (3, 4)),
)


def models(rng):
    def make(r):
        name, scales, *limits = r.choice(MODELS)
        n = r.choice(scales)
        sizes = r.randint(10, 32), F(r.randint(3, 20), 2), F(r.randint(3, 20),
                                                             2)
        for value, (least, most) in zip(sizes, limits):
            need(least <= places(F(value * n, 100), 2) <= most)
        need(sizes[1] != sizes[2])
        return (name, n) + sizes
    name, n, long, wide, high = chosen(
        rng, ("boat", 40, 15, F(9, 2), F(6)), make)
    metres = [F(v * n, 100) for v in (long, wide, high)]
    fig = table(["", "Model", "Real " + name],
                ["Length", unit(long), unit(metres[0], "m")],
                ["Width", unit(wide), ""],
                ["Height", "", unit(metres[2], "m")])
    return [
        question("common_unit",
                 "Write the real length of the %s in centimetres." % name,
                 unit(long * n),
                 ["%s × 100 = %s" % (show(metres[0]), show(long * n))], fig),
        question("map_scale",
                 "Write the scale, model : real, in the form 1 : n.",
                 "1 : %d" % n,
                 ["%d : %s. Divide both by %d." % (long, show(long * n), long)],
                 fig),
        question("real_length",
                 "Find the real width of the %s, in metres." % name,
                 unit(metres[1], "m"),
                 [times(wide, n), "%s ÷ 100 = %s" % (
                     show(wide * n), unit(metres[1], "m"))], fig),
        question("model_length",
                 "Find the height of the model, in centimetres.", unit(high),
                 ["%s = %s" % (unit(metres[2], "m"), unit(high * n)),
                  "%s ÷ %d = %s" % (show(high * n), n, unit(high))], fig)]


# ---- D. Match before calculating -------------------------------------

PARTNER = {"AB": "PQ", "BC": "QR", "AC": "PR"}


def pair_of_triangles(lengths, labels, turn, flip, names=("ABC", "PQR"),
                      bold=(), angles=(), grow=1.3):
    """Two similar triangles side by side, not on one scale."""
    ab, bc, ac = (float(v) for v in lengths)
    size = 10 / max(ab, bc, ac)
    points = sides(ab, ac, bc, names[0], 0, False, size)
    right = max(x for x, _ in points.values())
    points.update(sides(ab, ac, bc, names[1], turn, flip, size * grow,
                        (right + 5, 0)))
    rows = []
    for tri in names:
        for i, j, k in ((0, 1, 2), (1, 2, 0), (0, 2, 1)):
            edge = tri[i] + tri[j]
            label = labels.get(edge)
            rows.append(segment(
                edge, "highlight" if edge in bold else "boundary",
                label=label, away=tri[k] if label else None))
    return figure(points, rows, names_visible="".join(names), angles=angles)


def turn_the_triangle(rng):
    (ab, bc, ac), k, known, asked, turn, flip = chosen(
        rng, ((4, 5, 6), F(3), "BC", 2, 180, False), lambda r: (
            tuple(r.sample(r.choice(SCALENE), 3)),
            r.choice((F(3, 2), F(2), F(5, 2), F(3), F(4))),
            r.choice(tuple(PARTNER)), r.randrange(3),
            r.choice((60, 100, 140, 180, 220, 250)), r.random() < .5))
    lengths = {"AB": ab, "BC": bc, "AC": ac}
    for value in lengths.values():
        places(value * k, 1)
    match = PARTNER[known]
    labels = {edge: unit(v) for edge, v in lengths.items()}
    labels[match] = unit(lengths[known] * k)
    others = [edge for edge in PARTNER if edge != known]

    def drawn(bold=()):
        return plane(pair_of_triangles((ab, bc, ac), labels, turn, flip,
                                       bold=bold), above=not bold)
    fig = drawn()

    def find(edge, first):
        steps = ["The scale factor is %s ÷ %s = %s." % (
            show(lengths[known] * k), show(lengths[known]), factor(k))
                 ] if first else []
        return question("triangle_side", "Find the length of %s."
                        % PARTNER[edge], unit(lengths[edge] * k),
                        steps + ["%s matches %s." % (PARTNER[edge], edge),
                                 times(lengths[edge], k)], fig,
                        worked=drawn((known, match)) if first else None)
    corner = "ABC"[asked]
    return [
        question("matching_letters",
                 "Which side of triangle ABC matches %s?" % match, known,
                 ["A, B and C match P, Q and R, in that order."], fig),
        question("matching_angle",
                 "Which angle of triangle PQR is equal to angle %s?" % corner,
                 "Angle " + "PQR"[asked],
                 ["%s and %s are in the same place in ABC and PQR." % (
                     corner, "PQR"[asked])], fig),
        find(others[0], True), find(others[1], False)]


def find_the_pairing(rng):
    (a, b), order, ab, f, turn, flip = chosen(
        rng, ((42, 63), "YZX", 10, F(3, 2), 150, False), lambda r: (
            (r.randint(35, 80), r.randint(35, 80)),
            r.choice(("YZX", "ZXY", "XZY", "YXZ", "ZYX")),
            r.choice((4, 6, 8, 10, 12)),
            r.choice((F(3, 2), F(2), F(5, 2), F(3))),
            r.choice((70, 110, 150, 200, 240)), r.random() < .5))
    c = 180 - a - b
    need(35 <= c <= 85 and min(abs(a - b), abs(b - c), abs(a - c)) >= 8)
    long = {"BC": sin(radians(a)), "AC": sin(radians(b)),
            "AB": sin(radians(c))}
    match = dict(zip("ABC", order))
    base = order[0] + order[1]
    named = "".join(sorted(base))
    angles = {"A": a, "B": b, "C": c}

    def corner(letters, i, label):
        return {"vertices": (letters[i - 1], letters[i], letters[(i + 1) % 3]),
                "label": label}
    marks = [corner("ABC", 0, "%d°" % a), corner("ABC", 1, "%d°" % b),
             corner(order, 0, "%d°" % a), corner(order, 2, "%d°" % c)]
    shape = pair_of_triangles(
        (long["AB"], long["BC"], long["AC"]),
        {"AB": unit(ab), base: unit(ab * f)}, turn, flip, ("ABC", order),
        angles=marks, grow=1.25)
    fig = plane(shape)
    missing = order[1]
    side = order[0] + order[2]
    return [
        question("missing_angles",
                 "Find angle C and angle %s." % missing,
                 "C = %d° and %s = %d°" % (c, missing, b),
                 ["180 − %d − %d = %d" % (a, b, c),
                  "180 − %d − %d = %d" % (a, c, b)], fig),
        question("matching_letters",
                 "Triangle ABC is similar to the other triangle. Write the "
                 "letters of the other triangle in matching order.", order,
                 ["A matches %s because both are %d°." % (order[0], a),
                  "B matches %s because both are %d°." % (order[1], b),
                  "C matches %s because both are %d°." % (order[2], c)], fig),
        question("matching_letters",
                 "Which side of the other triangle matches AC?",
                 " or ".join((side, side[::-1])),
                 ["A matches %s and C matches %s." % (order[0], order[2])],
                 fig),
        question("scale_factor",
                 "Find the scale factor from triangle ABC to the other "
                 "triangle.", factor(f),
                 ["AB matches %s." % named,
                  "%s ÷ %d = %s" % (show(ab * f), ab, factor(f))], fig)]


def are_they_similar(rng):
    def angles(r):
        a, b = r.randint(35, 75), r.randint(35, 75)
        c = 180 - a - b
        need(35 <= c <= 95 and len({a, b, c}) == 3)
        same = r.random() < .6
        d = c if same else c + r.choice((-10, -5, 5, 10))
        need(180 - b - d > 20 and (same or d not in (a, b, c)))
        need(same or sorted((b, d, 180 - b - d)) != sorted((a, b, c)))
        return a, b, d

    def rectangles(r):
        a, b, k = r.randint(2, 7), r.randint(3, 12), r.choice(
            (F(2), F(3), F(3, 2)))
        need(a < b)
        slip = r.choice((0, 1, 1, -1))
        return a, b, places(a * k, 0), places(b * k + slip, 0)
    a, b, d = chosen(rng, (50, 60, 70), angles)
    w, x, y, z = chosen(rng, (3, 5, F(6), F(11)), rectangles)
    (s1, s2, s3), k, slip = chosen(rng, ((5, 7, 8), F(3, 2), 0), lambda r: (
        r.choice(SCALENE), r.choice((F(3, 2), F(2), F(5, 2), F(3))),
        r.choice((0, 0, 1))))
    acute1, acute2, side1, side2 = chosen(rng, (50, 70, 6, 9), lambda r: (
        r.randrange(30, 60, 5), r.randrange(60, 90, 5), r.randint(3, 8),
        r.randint(9, 14)))
    c = 180 - a - b
    first = d == c
    second = y * x == z * w
    third = slip == 0
    need(first or third)
    need(not (first and second and third))
    other = [places(v * k, 1) for v in (s1, s2, s3)]
    other[1] += slip
    need(other[0] < other[1] < other[2] or third)
    row = [other[2], other[0], other[1]]
    e = 180 - b - d

    def verdict(yes, good, bad):
        return ("Yes. " + good) if yes else ("No. " + bad)
    shares = [F(v) / F(w_) for v, w_ in zip(other, (s1, s2, s3))]
    return [
        question("test_angles",
                 "One triangle has angles of %d° and %d°. Another has angles "
                 "of %d° and %d°. Are the triangles similar?" % (a, b, b, d),
                 verdict(first, "Both have angles of %d°, %d° and %d°." % (
                     a, b, c), "Their angles are not the same."),
                 ["First: 180 − %d − %d = %d" % (a, b, c),
                  "Second: 180 − %d − %d = %d" % (b, d, e)]),
        question("test_rectangles",
                 "One rectangle is %d cm by %d cm. Another is %s cm by %s cm. "
                 "Are the rectangles similar?" % (w, x, show(y), show(z)),
                 verdict(second, "Both sides are multiplied by %s." % factor(
                     y / w), "The two sides have different scale factors."),
                 ["%s ÷ %d = %s" % (show(y), w, factor(y / w)),
                  "%s ÷ %d = %s" % (show(z), x, factor(z / x))]),
        question("test_sides",
                 "One triangle has sides of %d cm, %d cm and %d cm. Another "
                 "has sides of %s cm, %s cm and %s cm. Are the triangles "
                 "similar?" % ((s1, s2, s3) + tuple(show(v) for v in row)),
                 verdict(third, "Every side is multiplied by %s." % factor(k),
                         "The sides do not all have the same scale factor."),
                 ["Match shortest to shortest and longest to longest."]
                 + ["%s ÷ %d = %s" % (show(v), s, factor(share))
                    for v, s, share in zip(other, (s1, s2, s3), shares)]),
        question("test_rhombus",
                 "One rhombus has sides of %d cm and an angle of %d°. Another "
                 "has sides of %d cm and an angle of %d°. Are the rhombuses "
                 "similar?" % (side1, acute1, side2, acute2),
                 "No. Their angles are different.",
                 ["Every side has the same scale factor, but similar shapes "
                  "also need equal angles.",
                  "The angles are %d° and %d°, but %d° and %d° in the other."
                  % (acute1, 180 - acute1, acute2, 180 - acute2)])]


# ---- E. Triangles inside a picture -----------------------------------

LETTERS = ("ABCDE", "PQRST", "KLMNP", "XYZVW", "FGHJK")


def two_in_one(rng):
    (s, m, l), part, letters, flip = chosen(
        rng, ((10, 15, F(25, 2)), F(2, 5), "ABCDE", False), lambda r: (
            tuple(r.sample(r.choice(SCALENE), 3)),
            F(r.randint(40, 65), 100), r.choice(LETTERS), r.random() < .5))
    a, b, c, d, e = letters
    points = nested(s, m, l, part, letters, flip)
    fig = nested_figure(points, letters=letters, angles=[
        {"vertices": (a, b, c), "label": "x"},
        {"vertices": (a, c, b), "label": "y"}])
    small, whole = a + d + e, a + b + c
    return [
        question("shared_angle",
                 "Triangle %s is inside triangle %s. Which angle is in both "
                 "triangles?" % (small, whole), "Angle " + a,
                 ["It is angle %s in the small triangle and angle %s in the "
                  "large one." % (d + a + e, b + a + c)], fig),
        question("matching_angle",
                 "Which angle in triangle %s is equal to x? Name it with three "
                 "letters." % small, "Angle " + a + d + e,
                 ["Corresponding angles are equal."], fig),
        question("matching_angle",
                 "Which angle in triangle %s is equal to y? Name it with three "
                 "letters." % small, "Angle " + a + e + d,
                 ["Corresponding angles are equal."], fig),
        question("similar_why",
                 "Explain why triangles %s and %s are similar." % (
                     small, whole),
                 "Their angles are equal.",
                 ["Angle %s is in both triangles." % a,
                  "Angle %s = angle %s and angle %s = angle %s, because "
                  "corresponding angles are equal." % (
                      a + d + e, a + b + c, a + e + d, a + c + b)], fig)]


def inside_to_whole(rng):
    (ad, ae, de), f, flip = chosen(rng, ((4, 6, 5), F(5, 2), False),
                                   lambda r: (
        tuple(r.sample(r.choice(SCALENE), 3)),
        r.choice((F(3, 2), F(5, 2), F(4, 3), F(5, 3), F(5, 4), F(7, 4))),
        r.random() < .5))
    ab, ac, bc = (places(v * f, 1) for v in (ad, ae, de))
    db = ab - ad
    need(db.denominator == 1)
    need(rng is None or de >= F(2, 5) * max(ab, ac))   # room for its label
    points = nested(ab, ac, bc, 1 / f, flip=flip)
    labels = {"AD": unit(ad), "DB": unit(db), "AE": unit(ae), "DE": unit(de)}
    fig = nested_figure(points, labels)
    return [
        question("whole_side", "Find the length of AB.", unit(ab),
                 ["%s + %s = %s" % (show(ad), show(db), show(ab))], fig),
        question("scale_factor",
                 "Find the scale factor from triangle ADE to triangle ABC.",
                 factor(f),
                 ["AD matches the whole side AB, not DB.",
                  "%s ÷ %s = %s" % (show(ab), show(ad), factor(f))], fig),
        question("triangle_side", "Find the length of AC.", unit(ac),
                 [times(ae, f)], fig,
                 worked=nested_figure(points, labels, fills=[
                     {"vertices": "ADE", "tone": "green"}], above=False)),
        question("triangle_side", "Find the length of BC.", unit(bc),
                 [times(de, f)], fig)]


def only_the_leftover(rng):
    (x, y, z), f, m, flip = chosen(
        rng, ((6, 8, 7), F(2, 3), 1, False), lambda r: (
            tuple(r.sample(r.choice(SCALENE), 3)),
            r.choice((F(2, 3), F(3, 4), F(2, 5), F(3, 5), F(1, 2), F(4, 5))),
            r.choice((1, 1, 2)), r.random() < .5))
    q = f.denominator * m
    ab, ac, bc = q * x, q * y, q * z
    need(max(ab, ac, bc) <= 45)
    ad, ae, de = ab * f, ac * f, bc * f
    points = nested(ab, ac, bc, f, flip=flip)
    fig = nested_figure(points, {"AD": unit(ad), "BC": unit(bc)},
                        ["AB = " + unit(ab), "AC = " + unit(ac)])
    back = "The scale factor from ABC to ADE is %s ÷ %s = %s." % (
        show(ad), show(ab), factor(f))
    return [
        question("leftover_side", "Find the length of DB.", unit(ab - ad),
                 ["%s − %s = %s" % (show(ab), show(ad), show(ab - ad))], fig),
        question("small_side", "Find the length of AE.", unit(ae),
                 [back, times(ac, f)], fig),
        question("leftover_side", "Find the length of EC.", unit(ac - ae),
                 ["%s − %s = %s" % (show(ac), show(ae), show(ac - ae))], fig),
        question("small_side", "Find the length of DE.", unit(de),
                 [times(bc, f)], fig)]


def across_a_crossing(rng):
    (ao, bo, ab), f = chosen(rng, ((4, 5, 6), F(3)), lambda r: (
        tuple(r.sample(r.choice(SCALENE), 3)),
        r.choice((F(3, 2), F(2), F(5, 2), F(3), F(4, 3)))))
    od, oc, cd = (places(v * f, 1) for v in (ao, bo, ab))
    need(od not in (bo, ab))
    points = crossing(ao, bo, ab, f)
    labels = {"AO": unit(ao), "BO": unit(bo), "AB": unit(ab), "OD": unit(od)}
    fig = crossing_figure(points, labels)
    return [
        question("matching_angle",
                 "Which angle in the lower triangle is equal to angle AOB? "
                 "Name it with three letters.", "Angle DOC",
                 ["Vertically opposite angles are equal."], fig),
        question("matching_letters",
                 "Which side of the lower triangle matches BO?", "CO",
                 ["Angle ABO = angle DCO because alternate angles are equal, "
                  "so B matches C.", "A matches D in the same way."], fig),
        question("triangle_side", "Find the length of CO.", unit(oc),
                 ["AO matches DO, so the scale factor is %s ÷ %s = %s." % (
                     show(od), show(ao), factor(f)), times(bo, f)], fig,
                 worked=crossing_figure(
                     points, labels, bold=("AO", "OD"), above=False,
                     fills=[{"vertices": "ABO", "tone": "green"},
                            {"vertices": "CDO", "tone": "faint"}])),
        question("triangle_side", "Find the length of CD.", unit(cd),
                 [times(ab, f)], fig)]


def shadows(rng):
    high, long, k, post = chosen(rng, (F(3, 2), 2, 6, 6), lambda r: (
        F(r.randrange(10, 31), 10), F(r.randint(2, 10), 2),
        r.randint(3, 6), r.randint(2, 9)))
    need(F(1, 2) <= high / long <= 2 and high != long)
    tree, reach = places(high * k, 1), long * k
    other = places(post * long / high, 1)
    need(post not in (tree, high) and tree <= 14)
    fig = picture("shadow", above=True, objects=[
        {"name": "Pole", "height": float(high), "shadow": float(long),
         "tall": unit(high, "m"), "long": unit(long, "m")},
        {"name": "Tree", "height": float(tree), "shadow": float(reach),
         "tall": "?", "long": unit(reach, "m")}])
    return [
        question("shadow_why",
                 "Explain why the two triangles are similar.",
                 "Their angles are equal.",
                 ["Both triangles have a right angle at the ground.",
                  "The sun's rays are parallel, so they meet the ground at the "
                  "same angle."], fig),
        question("shadow_length", "Find the height of the tree.",
                 unit(tree, "m"),
                 ["%s ÷ %s = %d" % (show(reach), show(long), k),
                  times(high, k, "m")], fig),
        question("shadow_length",
                 "Find the length of the shadow of a post that is %d m tall, "
                 "at the same time." % post, unit(other, "m"),
                 ["The shadow is %s ÷ %s = %s times the height." % (
                     show(long), show(high), factor(long / high)),
                  times(post, long / high, "m")], fig),
        question("shadow_limit",
                 "The shadow of another tree is measured at a different time "
                 "of day. Can you use the pole's shadow to find its height? "
                 "Explain.",
                 "No. The sun's rays may be at a different angle.",
                 ["The triangles would then not be similar."], fig)]


def lengths_in_context(rng):
    p, q, m, t = chosen(rng, (3, 5, 3, 12), lambda r: (
        r.randint(2, 6), r.randint(3, 8), r.randint(2, 5), r.randint(7, 16)))
    need(p < q and F(p, q).denominator == q and t > 2 * m)
    n, plan_wall = chosen(rng, (250, F(18, 5)), lambda r: (
        r.choice((50, 100, 200, 250, 500)), F(r.randrange(12, 90, 2), 10)))
    wall = places(plan_wall * n / 100, 1)
    need(2 <= wall <= 40)
    (ad, db), ac, flip = chosen(rng, ((5, 3), 20, False), lambda r: (
        (r.randint(3, 9), r.randint(2, 6)), r.randint(8, 30),
        r.random() < .5))
    ab = ad + db
    ec = places(F(ac * db, ab), 1)
    need(ec != db and ad != db and F(3, 5) <= F(ac, ab) <= F(5, 2))
    bc = F(9, 4) * ab if rng is None else F(ab + ac) * F(7, 10)
    need(abs(ab - ac) < bc < ab + ac)
    (ao, bo, ab2), f = chosen(rng, ((6, 12, 14), F(3, 2)), lambda r: (
        tuple(r.sample(r.choice(SCALENE), 3)),
        r.choice((F(3, 2), F(2), F(5, 2), F(4, 3), F(5, 3)))))
    od, cd = places(ao * f, 1), places(ab2 * f, 1)
    nest = nested_figure(
        nested(ab, ac, bc, F(ad, ab), flip=flip),
        {"AD": unit(ad), "DB": unit(db)}, ["AC = " + unit(ac)], above=False)
    cross = crossing_figure(
        crossing(ao, bo, ab2, f),
        {"AO": unit(ao), "OD": unit(od), "CD": unit(cd)}, above=False)
    small, large = p * m, q * m
    return [
        question("perimeter",
                 "Two triangles are similar. A side of the small triangle is "
                 "%d cm and the matching side of the large triangle is %d cm. "
                 "The perimeter of the small triangle is %d cm. Find the "
                 "perimeter of the large triangle." % (small, large, p * t),
                 unit(q * t),
                 ["%d ÷ %d = %s" % (large, small, factor(F(q, p))),
                  times(p * t, F(q, p))]),
        question("real_length",
                 "A plan of a house has a scale of 1 : %d. A wall is %s cm "
                 "long on the plan. Find the real length of the wall, in "
                 "metres." % (n, show(plan_wall)), unit(wall, "m"),
                 [times(plan_wall, n),
                  "%s ÷ 100 = %s" % (show(plan_wall * n), show(wall))]),
        question("leftover_side",
                 "DE is parallel to BC. Find the length of EC.", unit(ec),
                 ["AB = %d + %d = %d" % (ad, db, ab),
                  "AE = %s × %d = %s" % (factor(F(ad, ab)), ac,
                                         show(ac - ec)),
                  "%d − %s = %s" % (ac, show(ac - ec), show(ec))]
                 if places_ok(ac - ec) else
                 ["AB = %d + %d = %d" % (ad, db, ab),
                  "%s × %d = %s" % (factor(F(db, ab)), ac, show(ec))], nest),
        question("triangle_side",
                 "AB is parallel to CD. AD and BC are straight lines that "
                 "cross at O. Find the length of AB.", unit(ab2),
                 ["AO matches DO, so the scale factor from the lower triangle "
                  "is %s ÷ %s = %s." % (show(ao), show(od), factor(1 / f)),
                  times(cd, 1 / f)], cross)]


def places_ok(value):
    return (F(value) * 100).denominator == 1


# ---- The ladder ------------------------------------------------------

BUILDERS = (
    which_copy, different_position, add_or_multiply, every_length,
    there_and_back, between_whole_numbers, reduction, matching_side,
    perimeters, models, turn_the_triangle, find_the_pairing,
    are_they_similar, two_in_one, inside_to_whole, only_the_leftover,
    across_a_crossing, shadows, lengths_in_context,
) + measures.BUILDERS


def sections(seed):
    yield from ladder_kit.vary(
        "similarity", BUILDERS, plan.STAGES, seed, plan.expected_form,
        attempts=400)
