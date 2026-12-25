"""Ratio stages 61-66: Higher proportional reasoning.

Role: clean · Part of: questionbank/ratio · Pure

Proportion as an equation: y = kx^n for n = 1, 2, 3, ½ and their
inverses. One given pair finds k; the formula then answers any other
value in either direction. Similar shapes keep a length scale factor,
squared for area and cubed for volume. Recognising proportion checks
whether y ÷ x or x × y stays fixed.

Neighbouring questions use one relationship twice: find y, then find x;
lengths to areas, then areas back to lengths. Set A is authored; other
seeds generate fresh exact values.
"""

from fractions import Fraction as F
from math import isqrt
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import notation, working, question
from .ratio_simplifying import decimal_text, listing


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.PROPORTION[0])

# Power of x: (written form, coefficient form).
POWERS = {
    F(1): ("x", "%sx"),
    F(2): ("x²", "%sx²"),
    F(3): ("x³", "%sx³"),
    F(1, 2): ("√x", "%s√x"),
    F(-1): ("1/x", "%s/x"),
    F(-2): ("1/x²", "%s/x²"),
    F(-1, 2): ("1/√x", "%s/√x"),
}


# ---- Exact powers ----------------------------------------------------

def root(value):
    value = F(value)
    top, bottom = isqrt(value.numerator), isqrt(value.denominator)
    if top * top != value.numerator or bottom * bottom != value.denominator:
        raise ValueError("Not a perfect square: " + str(value))
    return F(top, bottom)


def power(value, n):
    value, n = F(value), F(n)
    if n.denominator == 2:
        value = root(value)
        n = n * 2
    return value ** int(n)


def show(value):
    value = F(value)
    try:
        return decimal_text(value)
    except ValueError:
        return "%d/%d" % (value.numerator, value.denominator)


def formula(k, n):
    written, pattern = POWERS[F(n)]
    k = show(k)
    if F(n) > 0:
        return "y = " + (written if k == "1" else pattern % k)
    return "y = " + pattern % k


# ---- Question families ----------------------------------------------

def equation(code, prompt, n, given, ask_x=None, ask_y=None):
    """y ∝ x^n: find k from a pair, then y from x or x from y."""
    n = F(n)
    x0, y0 = F(given[0]), F(given[1])
    k = y0 / power(x0, n)
    written = POWERS[n][0]
    law = "y = k" + (written[1:] if written.startswith("1/") else written)
    steps = [
        law + ".",
        "Substitute x = %s and y = %s: k = %s." % (show(x0), show(y0),
                                                   show(k)),
        formula(k, n) + ".",
    ]

    if ask_x is not None:
        answer = k * power(ask_x, n)
        steps.append("When x = %s, y = %s." % (show(ask_x), show(answer)))
        result = "%s; y = %s" % (formula(k, n), show(answer))
        asked = {"x": str(F(ask_x))}
    else:
        # x^n = y ÷ k, so x = (y ÷ k)^(1/n).
        answer = power(F(ask_y) / k, 1 / n)
        if answer <= 0 or k * power(answer, n) != F(ask_y):
            raise ValueError("No exact positive x")
        steps.append("%s = %s ÷ %s = %s, so x = %s." % (
            written, show(ask_y), show(k), show(F(ask_y) / k), show(answer)))
        result = "x = %s" % show(answer)
        asked = {"y": str(F(ask_y))}

    return question(
        code, prompt, result,
        dict({"task": "equation", "n": str(n),
              "given": [str(x0), str(y0)]}, **asked),
        working(*steps),
    )


def effect(code, prompt, n, multiplier, percent=False):
    """x is multiplied by m, so y is multiplied by m^n."""
    n, multiplier = F(n), F(multiplier)
    change = power(multiplier, n)
    result = "y is multiplied by %s." % show(change)

    if percent:
        shift = (change - 1) * 100
        result = "y is multiplied by %s, a %s%% %s." % (
            show(change), show(abs(shift)),
            "increase" if shift > 0 else "decrease")

    sign = {F(2): "²", F(3): "³"}.get(abs(n), "")
    size = show(multiplier) if multiplier.denominator == 1 or percent else (
        "(%s)" % multiplier)
    raised = size + sign
    if n < 0:
        raised = "1 ÷ " + raised
    return question(
        code, prompt, result,
        {"task": "effect", "n": str(n), "multiplier": str(multiplier),
         "percent": percent},
        working(
            "The new x is %s times the old x." % (
                show(multiplier) if percent or multiplier.denominator == 1
                else multiplier),
            "The multiplier for y is %s%s." % (
                raised, "" if raised == show(change)
                else " = " + show(change)),
        ),
    )


def similar(code, prompt, small, large, known, find):
    """Corresponding lengths share one scale factor."""
    factor = F(large) / F(small)
    answer = F(known) * factor if find == "large" else F(known) / factor

    return question(
        code, prompt, "%s cm" % show(answer),
        {"task": "similar", "small": str(small), "large": str(large),
         "known": str(known), "find": find},
        working(
            "Scale factor: %s ÷ %s = %s." % (show(large), show(small),
                                             show(factor)),
            ("%s × %s = %s cm." if find == "large" else "%s ÷ %s = %s cm.")
            % (show(known), show(factor), show(answer)),
        ),
    )


def classify(code, pairs):
    ratios = {F(y, x) for x, y in pairs}
    products = {x * y for x, y in pairs}
    if len(ratios) == 1:
        kind, reason = "direct", "y ÷ x is always %s." % show(ratios.pop())
    elif len(products) == 1:
        kind, reason = "inverse", "x × y is always %d." % products.pop()
    else:
        kind, reason = "neither", "Neither y ÷ x nor x × y stays the same."

    table = "; ".join("x = %d, y = %d" % pair for pair in pairs)
    return question(
        code,
        "%s. Is y in direct proportion to x, inverse proportion, or "
        "neither? Explain." % table,
        "%s. %s" % ({"direct": "Direct proportion",
                     "inverse": "Inverse proportion",
                     "neither": "Neither"}[kind], reason),
        {"task": "classify", "pairs": [list(p) for p in pairs], "kind": kind},
        working(
            "Direct proportion: y ÷ x stays the same.",
            "Inverse proportion: x × y stays the same.",
            reason,
        ),
    )


def graph_kind(code, relation):
    shapes = {
        "direct": "a straight line through the origin",
        "inverse": "a curve that gets closer to both axes but never "
                   "touches them",
        "square": "a curve through the origin that gets steeper",
        "cube": "a curve through the origin that gets steeper, faster "
                "than y ∝ x²",
        "root": "a curve through the origin that gets less steep",
        "inverse_square": "a curve that falls faster than y ∝ 1/x and "
                          "never touches either axis",
    }
    names = {"direct": "y ∝ x", "inverse": "y ∝ 1/x", "square": "y ∝ x²",
             "cube": "y ∝ x³", "root": "y ∝ √x",
             "inverse_square": "y ∝ 1/x²"}

    return question(
        code,
        "Describe the shape of the graph of %s for positive x." %
        names[relation],
        shapes[relation][0].upper() + shapes[relation][1:] + ".",
        {"task": "graph_kind", "relation": relation},
        working(
            "Try values: x = 1, 2, 4.",
            "The pattern of y gives %s." % shapes[relation],
        ),
    )


def area_volume(code, prompt, lengths, given_kind, kind, value,
                start="small"):
    """Similar shapes: length factor k, areas k², volumes k³.

    lengths     the corresponding lengths, small then large
    given_kind  which ratio the prompt states: length, area or volume
    kind        what the known value and the answer measure
    start       which shape the known value belongs to
    """
    small, large = F(lengths[0]), F(lengths[1])
    factor = large / small
    index = {"length": 1, "area": 2, "volume": 3}
    marks = {"length": "", "area": "²", "volume": "³"}
    units = {"length": "cm", "area": "cm²", "volume": "cm³"}
    scale = factor ** index[kind]
    value = F(value)
    answer = value * scale if start == "small" else value / scale

    steps = []
    if given_kind != "length":
        power_of = index[given_kind]
        steps.append(
            "%ss are in the ratio %s : %s, so lengths are in the ratio "
            "%s : %s." % (given_kind.capitalize(), show(small ** power_of),
                          show(large ** power_of), show(small), show(large)))
    steps.append("Length scale factor: %s ÷ %s = %s." % (
        show(large), show(small), show(factor)))
    if kind != "length":
        steps.append("%ss scale by %s%s = %s." % (
            kind.capitalize(), show(factor), marks[kind], show(scale)))
    steps.append("%s %s %s = %s %s." % (
        show(value), "×" if start == "small" else "÷", show(scale),
        show(answer), units[kind]))

    return question(
        code, prompt, "%s %s" % (show(answer), units[kind]),
        {"task": "area_volume", "lengths": [str(small), str(large)],
         "given_kind": given_kind, "kind": kind, "known": str(value),
         "start": start},
        working(*steps),
    )


# ---- Variant settings (editable) -------------------------------------

FACTORS = (F(3, 2), F(5, 2), F(4, 3), F(5, 4), F(2), F(3))
PAIRS = ((1, 2), (2, 3), (3, 4), (2, 5), (3, 5), (1, 3), (4, 5), (3, 7))
SQUARES = (4, 9, 16, 25, 36, 49, 64, 81, 100)

RELATIONS = {
    F(1): "directly proportional to x",
    F(2): "directly proportional to x²",
    F(3): "directly proportional to x³",
    F(1, 2): "directly proportional to the square root of x",
    F(-1): "inversely proportional to x",
    F(-2): "inversely proportional to x²",
    F(-1, 2): "inversely proportional to the square root of x",
}

MOVES = {
    F(2): "doubled",
    F(3): "trebled",
    F(1, 2): "halved",
    F(4): "multiplied by 4",
    F(5): "multiplied by 5",
}


def exact(value):
    try:
        decimal_text(F(value))
    except ValueError:
        return False
    return True


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


# ---- Stage 61: similar shapes and lengths ----------------------------

def similar_shapes(rng):
    """The same pair of rectangles forwards then backwards; then triangles."""
    if rng is None:
        a, b, factor = 4, 6, F(5, 2)
        p, q, g = 5, 8, 3
        m1, m2, m3 = 6, 9, 4
    else:
        a = rng.randint(2, 6)
        b = rng.randint(a + 1, 10)
        factor = rng.choice(FACTORS)
        p = rng.randint(3, 7)
        q = rng.randint(p + 1, 12)
        g = rng.randint(2, 4)
        m1 = rng.choice((4, 6, 8, 10))
        m2 = m1 * rng.choice((F(3, 2), F(5, 4), F(5, 2)))
        m3 = rng.randint(2, 12)
        need((a * factor).denominator == 1 and (b * factor).denominator == 1)
        need(m2.denominator == 1 and m3 != m1)
        need((m3 * m2 / m1).denominator == 1)

    code = "proportion.similar_length"
    return [
        similar(code,
                "Rectangle A is %s cm by %s cm. Rectangle B is similar to A "
                "and its shorter side is %s cm. Find the longer side of B."
                % (show(a), show(b), show(a * factor)),
                a, a * factor, b, "large"),
        similar(code,
                "Rectangle B is %s cm by %s cm. Rectangle A is similar to B "
                "and its longer side is %s cm. Find the shorter side of A."
                % (show(a * factor), show(b * factor), show(b)),
                b, b * factor, a * factor, "small"),
        similar(code,
                "Triangles P and Q are similar. Two sides of P are %d cm and "
                "%d cm. The side of Q matching %d cm is %d cm. Find the side "
                "of Q matching %d cm." % (p, q, p, p * g, q),
                p, p * g, q, "large"),
        similar(code,
                "Two similar shapes have matching sides of %d cm and %s cm. "
                "Another side of the smaller shape is %d cm. Find the "
                "matching side of the larger shape." % (m1, show(m2), m3),
                m1, m2, m3, "large"),
    ]


# ---- Stage 62: recognising direct and inverse proportion -------------

def recognising(rng):
    """Three tables (inverse, direct, neither), then a graph shape."""
    if rng is None:
        tables = [((1, 12), (2, 6), (4, 3)),
                  ((2, 6), (3, 9), (5, 15)),
                  ((1, 5), (2, 7), (3, 9))]
        relation = "inverse"
    else:
        product = rng.choice((12, 18, 24, 30, 36, 48, 60))
        divisors = [d for d in range(1, 13) if product % d == 0]
        inverse = tuple((x, product // x)
                        for x in sorted(rng.sample(divisors, 3)))
        k = rng.randint(2, 7)
        direct = tuple((x, k * x)
                       for x in sorted(rng.sample(range(1, 9), 3)))
        m, c = rng.randint(2, 5), rng.choice((1, 2, 3, -1))
        neither = tuple((x, m * x + c)
                        for x in sorted(rng.sample(range(1, 8), 3)))
        need(all(y > 0 for _, y in neither))
        tables = [inverse, direct, neither]
        rng.shuffle(tables)
        relation = rng.choice(("direct", "inverse", "square", "cube",
                               "root", "inverse_square"))

    code = "proportion.graph_shape"
    return [classify(code, table) for table in tables] + [
        graph_kind(code, relation)]


# ---- Stage 63: y = kx and y = k/x ------------------------------------

def direct_inverse(rng):
    """Each law twice: find y from x, then x from y."""
    if rng is None:
        k, x0, ask_x, x_answer = 4, 3, 7, F(25, 2)
        product, xi, ask_xi, ask_yi = 24, 4, 8, 2
    else:
        k = rng.randint(2, 9)
        x0 = rng.randint(2, 6)
        ask_x = rng.choice([v for v in range(2, 13) if v != x0])
        x_answer = F(rng.randint(5, 30), 2)
        need(x_answer not in (x0, ask_x))
        product = rng.choice((12, 18, 24, 36, 48, 60))
        divisors = [d for d in range(2, 13) if product % d == 0]
        xi = rng.choice(divisors)
        ask_xi = rng.choice([v for v in (2, 4, 5, 8, 10) + tuple(divisors)
                             if v != xi])
        need(exact(F(product, ask_xi)))
        ask_yi = rng.choice([d for d in divisors
                             if d != product // xi and product // d != xi])

    y0, yi = k * x0, F(product, xi)
    direct, inverse = RELATIONS[F(1)], RELATIONS[F(-1)]
    return [
        equation("proportion.direct_equation",
                 "y is %s. When x = %d, y = %d. Write a formula for y in "
                 "terms of x, then find y when x = %d." % (direct, x0, y0,
                                                           ask_x),
                 1, (x0, y0), ask_x=ask_x),
        equation("proportion.direct_equation",
                 "y is %s. When x = %d, y = %d. Find x when y = %s."
                 % (direct, x0, y0, show(k * x_answer)),
                 1, (x0, y0), ask_y=k * x_answer),
        equation("proportion.inverse_equation",
                 "y is %s. When x = %d, y = %s. Write a formula for y in "
                 "terms of x, then find y when x = %d." % (inverse, xi,
                                                           show(yi), ask_xi),
                 -1, (xi, yi), ask_x=ask_xi),
        equation("proportion.inverse_equation",
                 "y is %s. When x = %d, y = %s. Find x when y = %d."
                 % (inverse, xi, show(yi), ask_yi),
                 -1, (xi, yi), ask_y=ask_yi),
    ]


# ---- Stage 64: powers and roots --------------------------------------

def powers(rng):
    """x², √x, then their inverses: one pair finds k, then a new y."""
    if rng is None:
        cases = [(F(2), 3, 18, 5), (F(1, 2), 9, 12, 25),
                 (F(-2), 2, F(5), 5), (F(-1, 2), 16, F(3), 4)]
    else:
        k = rng.randint(2, 5)
        x0, x1 = rng.sample(range(2, 9), 2)
        square = (F(2), x0, k * x0 * x0, x1)

        k = rng.randint(2, 6)
        x0, x1 = rng.sample(SQUARES, 2)
        rooted = (F(1, 2), x0, k * isqrt(x0), x1)

        k = rng.choice((4, 8, 16, 20, 36, 48, 72, 100, 144, 200))
        x0, x1 = rng.sample(range(1, 7), 2)
        need(exact(F(k, x0 * x0)) and exact(F(k, x1 * x1)))
        inverse_square = (F(-2), x0, F(k, x0 * x0), x1)

        k = rng.choice((12, 24, 30, 36, 48, 60))
        x0, x1 = rng.sample((1,) + SQUARES[:5], 2)
        need(exact(F(k, isqrt(x0))) and exact(F(k, isqrt(x1))))
        inverse_root = (F(-1, 2), x0, F(k, isqrt(x0)), x1)
        cases = [square, rooted, inverse_square, inverse_root]

    codes = ("proportion.direct_power", "proportion.direct_power",
             "proportion.inverse_power", "proportion.inverse_power")
    return [
        equation(code,
                 "y is %s. When x = %d, y = %s. Find y when x = %d."
                 % (RELATIONS[n], x0, show(y0), x1),
                 n, (x0, y0), ask_x=x1)
        for code, (n, x0, y0, x1) in zip(codes, cases)
    ]


# ---- Stage 65: the effect of a change --------------------------------

def effects(rng):
    """x doubled, trebled, halved, then a percentage change."""
    if rng is None:
        moves = [(F(2), F(2)), (F(3), F(3)), (F(-2), F(1, 2))]
        n4, percent, rise = F(2), 10, True
    else:
        n1 = F(rng.choice((2, 3)))
        m1, m2 = rng.sample((F(2), F(3), F(4), F(5)), 2)
        moves = [(n1, m1), (5 - n1, m2),
                 (F(rng.choice((-1, -2))),
                  rng.choice((F(1, 2), F(2), F(3), F(4))))]
        rise = rng.random() < 0.6
        percent = rng.choice((10, 20, 30, 50))
        n4 = F(rng.choice((2, 3))) if rise else F(2)

    code = "proportion.scaled_change"
    rows = [
        effect(code, "y is %s. x is %s. What happens to y?"
               % (RELATIONS[n], MOVES[m]), n, m)
        for n, m in moves
    ]
    multiplier = 1 + F(percent if rise else -percent, 100)
    word = "increase" if rise else "decrease"
    rows.append(effect(
        code,
        "y is %s. x is %sd by %d%%. By what percentage does y %s?"
        % (RELATIONS[n4], word, percent, word),
        n4, multiplier, percent=True))
    return rows


# ---- Stage 66: similar areas and volumes -----------------------------

def areas_volumes(rng):
    """Lengths to area and volume, then back from areas and volumes."""
    if rng is None:
        first, area, volume = (2, 3), 20, 16
        second, side = (3, 5), 6
        third, surface = (2, 3), 90
    else:
        first = rng.choice(PAIRS)
        area = first[0] ** 2 * rng.randint(2, 9)
        volume = first[0] ** 3 * rng.randint(1, 4)
        second = rng.choice(PAIRS)
        side = second[0] * rng.randint(2, 5)
        third = rng.choice(PAIRS)
        surface = third[1] ** 2 * rng.randint(2, 6)

    code = "proportion.similar_area_volume"
    squares = tuple(v * v for v in second)
    cubes = tuple(v ** 3 for v in third)
    return [
        area_volume(code,
                    "Two similar shapes have corresponding lengths in the "
                    "ratio %s. The smaller shape has an area of %d cm². Find "
                    "the area of the larger shape." % (notation(first), area),
                    first, "length", "area", area),
        area_volume(code,
                    "Two similar solids have corresponding lengths in the "
                    "ratio %s. The smaller solid has a volume of %d cm³. "
                    "Find the volume of the larger solid."
                    % (notation(first), volume),
                    first, "length", "volume", volume),
        area_volume(code,
                    "Two similar shapes have areas in the ratio %s. A side "
                    "of the smaller shape is %d cm. Find the matching side "
                    "of the larger shape." % (notation(squares), side),
                    second, "area", "length", side),
        area_volume(code,
                    "Two similar solids have volumes in the ratio %s. The "
                    "larger solid has a surface area of %d cm². Find the "
                    "surface area of the smaller solid."
                    % (notation(cubes), surface),
                    third, "volume", "area", surface, "large"),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    similar_shapes,
    recognising,
    direct_inverse,
    powers,
    effects,
    areas_volumes,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.proportion", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=80)
