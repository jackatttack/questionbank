"""Ratio stages 9-16: simplifying and rewriting ratios.

Role: clean · Part of: questionbank/ratio · Pure

Simplifying grows out of equal groups: as many equal groups as possible
show the simplest form, then the highest common factor does
the same job without a picture. Neighbouring questions are paired on
purpose: the same simplest ratio at a larger size, the same idea with
units, decimals or fractions, an equivalent pair beside a near miss.

Seed zero is the authored Set A. Other seeds keep every pairing with
fresh numbers; a stage that repeats an earlier question is regenerated.
"""

from decimal import Decimal
from fractions import Fraction
from functools import reduce
from math import gcd
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import (
    notation, working, counters, illustration, question,
)
from .ratio_understanding import arrange


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.SIMPLIFYING[0])

# Unit: (family, size in the family's smallest unit).
UNITS = {
    "p": ("money", 1), "£": ("money", 100),
    "seconds": ("time", 1), "minutes": ("time", 60), "hours": ("time", 3600),
    "hour": ("time", 3600),
    "g": ("mass", 1), "kg": ("mass", 1000),
    "mm": ("length", 1), "cm": ("length", 10), "m": ("length", 1000),
}

NAMES = ("Kai", "Zara", "Priya", "Tom", "Leila", "Sam")

SMALL = ((1, 2), (2, 3), (3, 4), (1, 3), (2, 5), (3, 5))
LARGER_FIRST = ((2, 1), (3, 1), (3, 2), (4, 3), (5, 2))
COPRIME = tuple(
    (a, b) for a in range(1, 10) for b in range(1, 10)
    if a != b and gcd(a, b) == 1
)
TRIPLES = tuple(
    (a, b, c)
    for a in range(1, 7) for b in range(1, 7) for c in range(1, 7)
    if len({a, b, c}) == 3 and gcd(gcd(a, b), c) == 1 and a + b + c <= 12
)
PARTIAL = ((4, 6, 9), (6, 10, 15), (4, 10, 15), (2, 6, 9), (3, 4, 6),
           (6, 9, 10))
TERMINATING = tuple(
    (a, b) for a in (2, 4, 5) for b in range(a + 1, 4 * a) if b % a
)


# ---- Exact arithmetic ------------------------------------------------

def lcm(a, b):
    return a * b // gcd(a, b)


def whole_parts(values):
    """Scale exact parts to whole numbers; return them and the scale."""
    scale = reduce(lcm, (value.denominator for value in values), 1)
    return [int(value * scale) for value in values], scale


def simplest(values):
    whole, _ = whole_parts([Fraction(value) for value in values])
    common = reduce(gcd, whole)
    return [part // common for part in whole]


def decimal_text(value):
    """A short exact decimal, refusing recurring or long values."""
    value = Fraction(value)
    text = str(Decimal(value.numerator) / Decimal(value.denominator))
    if "." in text and len(text.split(".")[1]) > 3:
        raise ValueError("Not a short terminating decimal: " + str(value))
    return text


def listing(items):
    items = [str(item) for item in items]
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


def amount(value, unit):
    number = decimal_text(Fraction(value))
    if unit == "£":
        return "£" + number
    if unit == "p":
        return number + "p"
    return "%s %s" % (number, unit)


def hcf_steps(whole, final):
    common = reduce(gcd, whole)
    if common == 1:
        return [
            "%s has no common factor, so it is in its simplest form."
            % notation(whole)
        ]
    return [
        "The highest common factor of %s is %d." % (listing(whole), common),
        "Divide every part by %d: %s." % (common, notation(final)),
    ]


def converted(quantities):
    """Write every quantity in the smallest unit used."""
    families = {UNITS[unit][0] for _, unit in quantities}
    if len(families) != 1:
        raise ValueError("Compare quantities of one kind")

    target = min((unit for _, unit in quantities), key=lambda u: UNITS[u][1])
    size = UNITS[target][1]
    values = [Fraction(value) * UNITS[unit][1] / size
              for value, unit in quantities]

    if any(value.denominator != 1 for value in values):
        raise ValueError("Converted quantities must be whole numbers")

    return target, [int(value) for value in values]


# ---- Question families ----------------------------------------------

def counters_simplify(code, totals, rng, colours):
    """As many equal groups as possible show the simplest form."""
    totals = list(totals)
    common = reduce(gcd, totals)
    if common < 2:
        raise ValueError("Grouping needs a common factor")

    group = [total // common for total in totals]
    one_group = [c for c, n in zip(colours, group) for _ in range(n)]

    return question(
        code,
        "Make as many identical groups as possible. Use every counter. "
        "Write the ratio of %s in one group."
        % " to ".join(colours),
        notation(group),
        {
            "task": "simplify",
            "given": [str(total) for total in totals],
            "simplest": group,
            "colours": list(colours),
        },
        working(
            "There are %s counters." % listing(
                ["%d %s" % (n, c) for c, n in zip(colours, totals)]),
            "%d equal groups is the most possible: %d divides %s." % (
                common, common, listing(totals)),
            "Each group holds %s." % listing(
                ["%d %s" % (n, c) for c, n in zip(colours, group)]),
            "%s = %s" % (notation(totals), notation(group)),
        ),
        figure=illustration(
            counters(arrange(rng, totals, "grid", colours), "grid")
        ),
        explanation_figure=counters(
            one_group * common, "groups", group_size=sum(group)
        ),
    )


def simplify_numbers(code, texts, prompt=None):
    """Simplify written parts: whole numbers, decimals or fractions."""
    values = [Fraction(text) for text in texts]
    whole, scale = whole_parts(values)
    final = simplest(values)

    steps = []
    if scale != 1:
        steps.append("Multiply every part by %d to make whole numbers: %s."
                     % (scale, notation(whole)))
    steps.extend(hcf_steps(whole, final))

    shown = " : ".join(texts)
    return question(
        code,
        prompt or "Simplify %s." % shown,
        notation(final),
        {"task": "simplify", "given": list(texts), "simplest": final},
        working(*steps),
    )


def units_simplify(code, quantities):
    target, values = converted(quantities)
    final = simplest(values)
    word = "pence" if target == "p" else target

    return question(
        code,
        "Simplify %s." % " : ".join(amount(v, u) for v, u in quantities),
        notation(final),
        {
            "task": "units",
            "quantities": [[str(v), u] for v, u in quantities],
            "simplest": final,
        },
        working(
            "Write both quantities in %s: %s." % (
                word, " and ".join(amount(v, target) for v in values)),
            "Compare the numbers: %s." % notation(values),
            *hcf_steps(values, final)
        ),
    )


def not_fully(code, base, factor, partial, name):
    """A student divides by a common factor that is not the highest."""
    if factor % partial or not 1 < partial < factor:
        raise ValueError("The student must stop part way")

    given = [part * factor for part in base]
    claimed = [part * partial for part in base]

    return question(
        code,
        "%s simplifies %s and gets %s. Is %s's answer in its simplest "
        "form? Explain." % (name, notation(given), notation(claimed), name),
        "No. %s can be divided by %d again, giving %s." % (
            notation(claimed), partial, notation(base)),
        {
            "task": "not_fully",
            "given": given,
            "claimed": claimed,
            "simplest": list(base),
        },
        working(
            "%s divided by %d, which is a common factor but not the "
            "highest." % (name, factor // partial),
            "The highest common factor of %s is %d." % (
                listing(given), factor),
            "%s = %s" % (notation(given), notation(base)),
        ),
    )


def unit_form(code, given, form):
    a, b = given
    if form == "1 : n":
        divisor = a
        parts = ["1", decimal_text(Fraction(b, a))]
    elif form == "n : 1":
        divisor = b
        parts = [decimal_text(Fraction(a, b)), "1"]
    else:
        raise ValueError("Unknown unit form")

    answer = " : ".join(parts)
    return question(
        code,
        "Write %s in the form %s." % (notation(given), form),
        answer,
        {"task": "unit_form", "given": list(given), "form": form},
        working(
            "Divide both parts by %d." % divisor,
            "%d ÷ %d = %s and %d ÷ %d = %s." % (
                a, divisor, parts[0], b, divisor, parts[1]),
            answer,
        ),
    )


def equivalent_check(code, left, right):
    low_left, low_right = simplest(left), simplest(right)
    same = low_left == low_right

    if same:
        answer = "Yes. Both simplify to %s." % notation(low_left)
    else:
        answer = "No. %s simplifies to %s, but %s simplifies to %s." % (
            notation(left), notation(low_left),
            notation(right), notation(low_right))

    return question(
        code,
        "Are %s and %s equivalent ratios? Show how you know." % (
            notation(left), notation(right)),
        answer,
        {"task": "equivalent", "left": list(left), "right": list(right),
         "equivalent": same},
        working(
            "%s = %s" % (notation(left), notation(low_left)),
            "%s = %s" % (notation(right), notation(low_right)),
            "Equivalent ratios have the same simplest form." if same else
            "Adding the same number to both parts changes the ratio.",
        ),
    )


def compare(code, intro, labels, parts_name, question_text, meaning,
            first, second):
    """Compare two ratios by writing each in the form 1 : n."""
    values = [Fraction(b, a) for a, b in (first, second)]
    if values[0] == values[1]:
        raise ValueError("The two ratios must differ")

    winner = 0 if values[0] < values[1] else 1
    forms = ["1 : " + decimal_text(value) for value in values]

    return question(
        code,
        intro % (first + second)
        + " Write each ratio of %s in the form 1 : n. %s" % (
            parts_name, question_text),
        "%s: %s. %s: %s. %s has %s." % (
            labels[0], forms[0], labels[1], forms[1],
            labels[winner], meaning),
        {"task": "compare", "pairs": [list(first), list(second)],
         "winner": winner, "labels": list(labels)},
        working(
            "%s: divide by %d to get %s." % (labels[0], first[0], forms[0]),
            "%s: divide by %d to get %s." % (labels[1], second[0], forms[1]),
            "The smaller n means %s." % meaning,
        ),
    )


def paints(code, first, second):
    return compare(
        code,
        "Paint A mixes %d tins of blue with %d tins of white. Paint B "
        "mixes %d tins of blue with %d tins of white.",
        ("Paint A", "Paint B"), "blue to white",
        "Which paint is a darker blue?",
        "less white for each tin of blue",
        first, second,
    )


def classes(code, first, second):
    return compare(
        code,
        "In class A the ratio of boys to girls is %d : %d. In class B it "
        "is %d : %d.",
        ("Class A", "Class B"), "boys to girls",
        "Which class has the greater proportion of boys?",
        "fewer girls for each boy",
        first, second,
    )


def units_error(code, quantities, name):
    target, values = converted(quantities)
    correct = simplest(values)
    claimed = simplest([Fraction(v) for v, _ in quantities])
    if claimed == correct:
        raise ValueError("The mistake must change the answer")

    shown = " : ".join(amount(v, u) for v, u in quantities)
    same_unit = " : ".join(amount(v, target) for v in values)

    return question(
        code,
        "%s says that %s simplifies to %s. Explain the mistake." % (
            name, shown, notation(claimed)),
        "The units are different. %s = %s." % (same_unit, notation(correct)),
        {
            "task": "units_error",
            "quantities": [[str(v), u] for v, u in quantities],
            "claimed": claimed,
            "simplest": correct,
        },
        working(
            "%s simplified the numbers without matching the units." % name,
            "Write both in the same unit: %s." % same_unit,
            *hcf_steps(values, correct)
        ),
    )


# ---- Variation helpers ----------------------------------------------

def choose(rng, reference, alternatives):
    if rng is None:
        return reference
    return rng.choice(list(alternatives))


def scaled(parts, factor):
    return [str(part * factor) for part in parts]


def decimal_pair(rng, reference, larger_first=False):
    if rng is None:
        return reference
    while True:
        a, b = rng.choice(COPRIME)
        if larger_first != (a > b):
            continue
        k = rng.choice((1, 2, 3, 4, 6, 7, 8, 9))
        values = [Fraction(a * k, 10), Fraction(b * k, 10)]
        if any(v.denominator != 1 for v in values):
            return tuple(decimal_text(v) for v in values)


def fraction_pair(rng, reference, unit=False):
    if rng is None:
        return reference
    while True:
        if unit:
            q, s = rng.sample(range(2, 7), 2)
            p = r = 1
        else:
            q, s = rng.sample(range(3, 9), 2)
            p, r = rng.randint(1, q - 1), rng.randint(1, s - 1)
            if gcd(p, q) != 1 or gcd(r, s) != 1:
                continue
        return ("%d/%d" % (p, q), "%d/%d" % (r, s))


def two_terminating(rng, reference):
    if rng is None:
        return reference
    while True:
        first, second = rng.sample(TERMINATING, 2)
        if Fraction(first[1], first[0]) != Fraction(second[1], second[0]):
            return first, second


# ---- Stages ---------------------------------------------------------

def equal_groups(rng):
    first = choose(rng, (2, 3), SMALL)
    second = choose(rng, (2, 1), LARGER_FIRST)
    colours = ("green", "orange")

    return [
        counters_simplify("simplify.integers",
                          [p * choose(rng, 3, (2, 3)) for p in first],
                          rng, colours),
        simplify_numbers("simplify.integers",
                         scaled(first, choose(rng, 6, range(5, 10)))),
        counters_simplify("simplify.integers",
                          [p * choose(rng, 4, (2, 3, 4)) for p in second],
                          rng, colours),
        simplify_numbers("simplify.integers",
                         scaled(second, choose(rng, 10, range(5, 11)))),
    ]


def fully(rng):
    base = choose(rng, (3, 4), COPRIME)
    k = choose(rng, 4, (4, 6, 8, 9))
    k2 = choose(rng, 8, [n for n in (8, 10, 12, 15) if n != k])
    other = choose(rng, (2, 5), COPRIME)
    k3 = choose(rng, 9, (6, 7, 9, 11, 12))
    mistake = choose(rng, (2, 3), COPRIME)
    factor, partial = choose(
        rng, (12, 3), ((12, 3), (12, 2), (18, 3), (20, 4), (16, 4)))
    hcf = "Simplify %s in one step, using the highest common factor."

    return [
        simplify_numbers("simplify.integers", scaled(base, k),
                         "Simplify %s fully." % " : ".join(scaled(base, k))),
        simplify_numbers("simplify.highest_factor", scaled(base, k2),
                         hcf % " : ".join(scaled(base, k2))),
        simplify_numbers("simplify.highest_factor", scaled(other, k3),
                         hcf % " : ".join(scaled(other, k3))),
        not_fully("simplify.error", mistake, factor, partial,
                  choose(rng, "Kai", NAMES)),
    ]


def three_parts(rng):
    picture = choose(rng, (2, 3, 4), TRIPLES)
    base = choose(rng, (2, 3, 5), TRIPLES)
    k1 = choose(rng, 5, (3, 4, 5))
    k2 = choose(rng, 6, (6, 7, 8))
    partial = choose(rng, (4, 6, 9), PARTIAL)
    k3 = choose(rng, 2, (2, 3))

    return [
        counters_simplify("simplify.three_part", [p * 2 for p in picture],
                          rng, ("green", "orange", "pink")),
        simplify_numbers("simplify.three_part", scaled(base, k1)),
        simplify_numbers("simplify.three_part", scaled(base, k2)),
        simplify_numbers(
            "simplify.three_part", scaled(partial, k3),
            "Simplify %s fully." % " : ".join(scaled(partial, k3))),
    ]


def with_units(rng):
    money = choose(rng, (("50", "p"), ("2", "£")), [
        ((str(p), "p"), (str(n), "£"))
        for p in (20, 25, 40, 50, 60, 75, 80) for n in (1, 2, 3)])
    time = choose(rng, (("40", "minutes"), ("2", "hours")), [
        ((str(m), "minutes"), (str(h), "hours" if h > 1 else "hour"))
        for m in (15, 20, 30, 40, 45, 50) for h in (1, 2, 3)])
    mass = choose(rng, (("350", "g"), ("1", "kg")), [
        ((str(g), "g"), (str(k), "kg"))
        for g in (150, 250, 300, 350, 400, 450, 600, 750) for k in (1, 2)])
    length = choose(rng, (("1.5", "m"), ("75", "cm")), [
        ((m, "m"), (str(c), "cm"))
        for m in ("1.2", "1.5", "2.5", "1.8") for c in (30, 40, 60, 75, 90)])

    return [units_simplify("simplify.units", list(pair))
            for pair in (money, time, mass, length)]


def decimals_and_fractions(rng):
    return [
        simplify_numbers("simplify.decimals",
                         list(decimal_pair(rng, ("0.6", "1.5")))),
        simplify_numbers("simplify.decimals",
                         list(decimal_pair(rng, ("2.4", "0.8"), True))),
        simplify_numbers("simplify.fractions",
                         list(fraction_pair(rng, ("1/2", "1/3"), True))),
        simplify_numbers("simplify.fractions",
                         list(fraction_pair(rng, ("3/4", "5/6")))),
    ]


def unit_forms(rng):
    a = choose(rng, 4, (2, 3, 4, 5, 6))
    m = choose(rng, 3, range(2, 10))
    b = choose(rng, 2, (2, 3, 4, 5))
    n = choose(rng, 4, range(2, 10))
    decimal_first, decimal_second = two_terminating(rng, ((5, 12), (5, 8)))

    return [
        unit_form("simplify.unit_form", (a, a * m), "1 : n"),
        unit_form("simplify.unit_form", decimal_first, "1 : n"),
        unit_form("simplify.unit_form", (b * n, b), "n : 1"),
        unit_form("simplify.unit_form", decimal_second[::-1], "n : 1"),
    ]


def equivalence(rng):
    base = choose(rng, (3, 4), COPRIME)
    k1, k2 = choose(rng, (2, 3), ((2, 3), (2, 5), (3, 4), (3, 5), (4, 5)))

    if rng is None:
        near = ((4, 6), (6, 8))
    else:
        a, b = rng.sample(range(2, 10), 2)
        d = rng.randint(1, 3)
        near = ((a, b), (a + d, b + d))

    paint_pairs = two_terminating(rng, ((2, 5), (4, 11)))
    class_pairs = two_terminating(rng, ((4, 5), (5, 6)))

    return [
        equivalent_check("simplify.equivalent_check",
                         [p * k1 for p in base], [p * k2 for p in base]),
        equivalent_check("simplify.equivalent_check", *near),
        paints("simplify.compare", *paint_pairs),
        classes("simplify.compare", *class_pairs),
    ]


def mixed(rng):
    time = choose(rng, (("45", "seconds"), ("3", "minutes")), [
        ((str(s), "seconds"), (str(m), "minutes"))
        for s in (15, 20, 30, 40, 45, 50) for m in (1, 2, 3, 4)])
    c = choose(rng, 3, (2, 3))
    pair = choose(rng, (2, 5), TERMINATING)
    triple = choose(rng, (3, 5, 7), TRIPLES)
    k = choose(rng, 4, (3, 4, 5))
    wrong = choose(rng, (("2", "m"), ("50", "cm")), [
        ((str(m), "m"), (str(cm), "cm"))
        for m in (1, 2, 3, 4) for cm in (20, 25, 40, 50, 60, 75, 80)
    ] + [
        ((str(kg), "kg"), (str(g), "g"))
        for kg in (1, 2, 3) for g in (200, 250, 400, 500, 750)
    ])

    return [
        units_simplify("simplify.units", list(time)),
        unit_form("simplify.unit_form", (pair[0] * c, pair[1] * c), "1 : n"),
        simplify_numbers("simplify.three_part", scaled(triple, k)),
        units_error("simplify.error", list(wrong),
                    choose(rng, "Zara", NAMES)),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    equal_groups,
    fully,
    three_parts,
    with_units,
    decimals_and_fractions,
    unit_forms,
    equivalence,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.simplifying", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=50)