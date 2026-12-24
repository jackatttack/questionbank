"""Ratio stages 27-36: scaling as a general method.

Role: clean · Part of: questionbank/ratio · Pure

The teacher's "finding one": keep two quantities paired, do the same to
both, and say what one means in each context. Ratio tables first, then
finding one, direct scaling, fractional multipliers, recipes, exchange
rates, best buys, conversions and map scales, and finally situations
where scaling does not apply.

Neighbouring questions run the same context both ways, or keep the
numbers and change the method. Each position draws from a small pool of
authored variants; the first variant is Set A.
"""

from fractions import Fraction as F
from math import floor
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import (
    working, table, number_line, illustration, question,
)
from .ratio_simplifying import decimal_text, listing


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.SCALING[0])
NAMES = ("Jo", "Sam", "Ali", "Kim", "Mo", "Priya")

# (row labels, first column, [(multiplier, hidden row), ...])
TABLES = (
    (("Bags", "Sweets"), (1, 6), ((2, 1), (5, 1), (10, 0))),
    (("Cups of flour", "Cakes"), (6, 24),
     ((F(1, 2), 1), (F(1, 6), 1), (F(5, 6), 0))),
    (("Tins", "Litres"), (4, 10), ((F(1, 2), 1), (F(3, 2), 1), (F(5, 2), 1))),
    (("Minutes", "Pages"), (8, 12),
     ((F(1, 4), 1), (F(5, 4), 1), (F(5, 2), 0))),
    (("Boxes", "Pens"), (1, 12), ((3, 1), (4, 1), (10, 0))),
    (("Hours", "Pay (£)"), (2, 18), ((F(1, 2), 1), (3, 1), (F(5, 2), 0))),
    (("Grams", "Cost (p)"), (100, 40),
     ((F(1, 2), 1), (F(5, 2), 1), (3, 0))),
)

# (singular, plural, count, cost in pounds, new count)
COSTS = (
    ("pen", "pens", 4, "3.20", 7), ("pencil", "pencils", 5, "1.50", 8),
    ("ruler", "rulers", 3, "1.35", 7), ("notebook", "notebooks", 6, "4.50", 4),
    ("badge", "badges", 8, "1.20", 5),
)
POTATOES = ((5, "3.50", 3), (4, "2.60", 7), (2, "0.90", 5), (3, "2.40", 8))
BUCKETS = ((4, 6, 10), (3, 12, 5), (5, 15, 8), (8, 10, 12))
TICKETS = ((3, 24, 12), (4, 30, 12), (5, 35, 20), (2, 18, 10))
BOTTLES = ((6, "4.80", 9, 3), (4, "3.00", 10, 2), (8, "5.60", 12, 4))
ROPE = ((10, "1.5", 25, 5), (4, "1.2", 6, 2), (20, "3", 50, 10))
CAKES = ((8, 200, 12), (6, 150, 9), (10, 250, 15), (4, 120, 6))
WALLS = ((5, 120, 3), (4, 96, 3), (5, 150, 2), (8, 200, 6))
MULTIPLIERS = ((6, 14, 9), (4, 10, 6), (8, 12, 10), (10, 6, 15))

# (people, [(ingredient, amount, unit)], targets, amounts available)
RECIPES = (
    (4, (("flour", 200, "g"), ("eggs", 2, ""), ("milk", 300, "ml")),
     (6, 2, 10), (500, 4, 1000)),
    (6, (("flour", 240, "g"), ("eggs", 3, ""), ("milk", 360, "ml")),
     (4, 2, 10), (600, 5, 1000)),
    (8, (("flour", 320, "g"), ("eggs", 4, ""), ("milk", 400, "ml")),
     (6, 2, 12), (900, 5, 1000)),
    (5, (("flour", 250, "g"), ("eggs", 5, ""), ("milk", 400, "ml")),
     (10, 3, 15), (600, 7, 1000)),
    (2, (("flour", 150, "g"), ("eggs", 1, ""), ("milk", 250, "ml")),
     (6, 4, 10), (450, 6, 2000)),
    (3, (("flour", 180, "g"), ("eggs", 3, ""), ("milk", 270, "ml")),
     (6, 1, 9), (900, 11, 1000)),
)

EUROS = (("1.15", 20, 46), ("1.20", 30, 54), ("1.16", 50, 87))
DOLLARS = (("1.25", 60), ("1.30", 40), ("1.24", 50))
LINES = ((10, 12, 35, 5), (4, 5, 14, 2), (20, 24, 45, 5))

CEREAL = (((400, "2.40"), (600, "3.30")), ((300, "1.80"), (500, "2.75")),
          ((200, "1.40"), (500, "3.25")))
EGGS = (((6, "1.50"), (15, "3.60")), ((4, "1.00"), (10, "2.30")),
        ((12, "3.00"), (30, "7.20")))
JUICE = (((250, "1.20"), (500, "2.20"), (1000, "4.50")),
         ((250, "1.10"), (500, "2.10"), (1000, "4.30")),
         ((250, "1.00"), (500, "1.90"), (1000, "3.70")),
         ((250, "0.80"), (500, "1.70"), (1000, "3.50")),
         ((250, "1.30"), (500, "2.40"), (1000, "4.90")))
RICE = (((2000, "3.50"), (750, "1.20")), ((1000, "2.40"), (400, "0.88")),
        ((1500, "2.70"), (500, "1.00")), ((2500, "4.00"), (1000, "1.50")),
        ((250, "0.55"), (2000, "4.20")))
SHAMPOO = (((300, "2.70"), (450, "3.96")), ((200, "1.50"), (500, "3.60")),
           ((250, "2.00"), (400, "3.40")), ((150, "1.35"), (600, "5.10")),
           ((350, "2.80"), (500, "4.15")))

MILES = ((35, 120), (45, 80), (25, 160))
MAPS = ((25000, 4), (50000, 6), (20000, 15), (10000, 7))
PATHS = ((50000, "3.5"), (25000, "2"), (20000, "1.2"), (100000, "4.5"))

TAXIS = ((3, 2, 5, 10), (4, 3, 4, 8), (5, 2, 3, 6))
DECORATORS = ((1, 6, 2), (2, 8, 4), (1, 9, 3))
HEIGHTS = (("boy", "1.4", 10, 20), ("girl", "1.2", 8, 24),
           ("boy", "1.6", 13, 26), ("girl", "1.3", 9, 27),
           ("boy", "1.1", 6, 18))
PEN_TABLES = ((("3", "2.40"), ("5", "4.00"), ("8", "6.40")),
              (("2", "1.50"), ("4", "2.80"), ("6", "4.50")),
              (("2", "1.80"), ("5", "4.50"), ("7", "6.30")),
              (("4", "3.00"), ("6", "4.80"), ("10", "7.50")),
              (("3", "1.50"), ("7", "3.50"), ("12", "6.00")))
PAINT = ((72, 9, 30), (40, 5, 16), (60, 8, 45), (50, 4, 125), (80, 6, 100),
         (25, 2, 60))
YEN = ((190, 9500), (160, 4800), (185, 7400))
PLUMBERS = ((40, 30, 2, 4), (30, 25, 2, 4), (50, 35, 2, 6), (35, 40, 3, 6),
            (60, 25, 2, 4))


# ---- Quantities ------------------------------------------------------

# ---- Fresh-set variation ---------------------------------------------
#
# Keep the authored examples first for Set A. Construct additional
# examples from exact unit quantities rather than changing context
# words around the same arithmetic.


def money_text(p):
    return "%d.%02d" % divmod(p, 100)


def extend_pool(original, extra):
    return tuple(dict.fromkeys(tuple(original) + tuple(extra)))


COSTS = extend_pool(COSTS, (
    (single, plural, n, money_text(n*p), target)
    for single, plural, prices in (
        ("pen", "pens", (35, 45, 60, 75, 85)),
        ("pencil", "pencils", (15, 20, 25, 30, 35)),
        ("ruler", "rulers", (40, 55, 65, 80)),
        ("notebook", "notebooks", (75, 90, 120, 150)),
        ("badge", "badges", (20, 25, 30, 45)),
    )
    for p in prices
    for n in (3, 4, 5, 6, 8)
    for target in (2, 3, 5, 7, 9)
    if n != target and target % n and n % target
))

POTATOES = extend_pool(POTATOES, (
    (n, money_text(n*p), target)
    for p in (45, 55, 65, 70, 75, 85, 90, 110, 120)
    for n in (2, 3, 4, 5, 6)
    for target in (3, 4, 5, 7, 8)
    if n != target and target % n and n % target
))

BUCKETS = extend_pool(BUCKETS, (
    (n, n*minutes, target)
    for n in (3, 4, 5, 6, 8)
    for minutes in (2, 3, 4, 5)
    for target in (5, 7, 9, 10, 12)
    if n != target and target % n
))

TICKETS = extend_pool(TICKETS, (
    (n, n*price, n*scale)
    for n in (2, 3, 4, 5, 6)
    for price in (6, 7, 8, 9, 12, 15, 18, 20)
    for scale in (2, 3, 4, 5)
))

BOTTLES = extend_pool(BOTTLES, (
    (2*n, money_text(2*n*p), k*n, n)
    for n in (2, 3, 4, 5, 6)
    for p in (40, 45, 50, 55, 60, 65, 75, 85)
    for k in (3, 5, 7)
))

ROPE = extend_pool(ROPE, (
    (2*n, money_text(2*n*p), k*n, n)
    for n in (2, 3, 4, 5, 8, 10)
    for p in (10, 15, 20, 25, 30, 35)
    for k in (3, 5, 7)
))

CAKES = extend_pool(CAKES, (
    (2*n, 2*n*grams, 3*n)
    for n in (2, 3, 4, 5, 6, 8, 10)
    for grams in (15, 20, 25, 30, 35, 40)
))

WALLS = extend_pool(WALLS, (
    (length, length*bricks, target)
    for length in (4, 5, 6, 8, 10)
    for bricks in (4, 5, 6, 8, 10)
    for target in (2, 3, 4, 5, 7)
    if target < length and length % target
))

MULTIPLIERS = extend_pool(MULTIPLIERS, (
    (den*a, den*b, num*a)
    for num, den in ((3, 2), (5, 2), (5, 4), (3, 4), (2, 3))
    for a in (2, 3, 4, 5)
    for b in (3, 4, 5, 6, 7, 8)
    if a != b
))

EUROS = extend_pool(EUROS, (
    (money_text(rate), pounds, rate*back//100)
    for rate in (110, 112, 115, 116, 120, 124, 125, 130)
    for pounds in (10, 15, 20, 25, 30, 40, 50, 60, 80)
    for back in (20, 25, 40, 50, 60, 75, 80, 100)
    if rate*back % 100 == 0 and back != pounds
))

DOLLARS = extend_pool(DOLLARS, (
    (money_text(rate), pounds)
    for rate in (120, 124, 125, 128, 130, 135, 140)
    for pounds in (10, 15, 20, 25, 30, 40, 50, 60, 75, 80)
))

LINES = extend_pool(LINES, (
    (2*via, euros, via*k, via)
    for via, euros in ((2, 5), (4, 10), (5, 12), (5, 13),
                       (10, 22), (10, 23), (10, 24), (10, 25))
    for k in (3, 5, 7, 9)
))

CEREAL = extend_pool(CEREAL, (
    ((100*a, money_text(a*p)), (100*b, money_text(b*q)))
    for a, b in ((2, 3), (3, 5), (4, 6), (4, 7), (5, 8))
    for p in (40, 45, 50, 55, 60, 65, 70)
    for q in (p-5, p+5)
))

EGGS = extend_pool(EGGS, (
    ((a, money_text(a*p)), (b, money_text(b*q)))
    for a, b in ((4, 6), (6, 10), (6, 12), (6, 15), (10, 12), (12, 18))
    for p in (18, 20, 22, 24, 25, 28, 30)
    for q in (p-2, p+2)
))

JUICE = extend_pool(JUICE, (
    ((250, money_text(5*p//2)),
     (500, money_text(5*q)),
     (1000, money_text(10*r)))
    for p in (32, 36, 40, 44, 48, 52)
    for q in (p-4, p+2)
    for r in (p-6, p-2, p+4)
    if len({p, q, r}) == 3
))

RICE = extend_pool(RICE, (
    ((1000*a, money_text(a*p)), (b, money_text(b*q//1000)))
    for a in (1, 2, 3)
    for b in (250, 500, 750)
    for p in (140, 160, 180, 200, 220, 240)
    for q in (p-20, p+20)
))

SHAMPOO = extend_pool(SHAMPOO, (
    ((a, money_text(a*p//100)), (b, money_text(b*q//100)))
    for a, b in ((150, 300), (200, 350), (250, 400),
                 (300, 450), (350, 500))
    for p in (60, 70, 80, 90, 100)
    for q in (p-4, p+4)
))

MILES = extend_pool(MILES, (
    (5*a, 8*b)
    for a in range(3, 26)
    for b in range(3, 26)
    if a != b
))

MAPS = extend_pool(MAPS, (
    (scale, length)
    for scale in (10000, 20000, 25000, 50000, 100000)
    for length in range(2, 17)
))

PATHS = extend_pool(PATHS, (
    (scale, decimal_text(F(scale*length, 100000)))
    for scale in (10000, 20000, 25000, 50000, 100000)
    for length in range(2, 17)
))

TAXIS = extend_pool(TAXIS, (
    (fixed, rate, miles, miles*scale)
    for fixed in (2, 3, 4, 5, 6)
    for rate in (2, 3, 4)
    for miles in (2, 3, 4, 5, 6)
    for scale in (2, 3)
))

DECORATORS = extend_pool(DECORATORS, (
    (workers, days, workers*k)
    for workers in (1, 2, 3, 4)
    for k in (2, 3)
    for days in (4, 6, 8, 9, 10, 12, 15, 18)
    if days % k == 0
))

YEN = extend_pool(YEN, (
    (rate, rate*pounds)
    for rate in (145, 150, 155, 160, 165, 170, 175, 180, 185, 190, 195)
    for pounds in (10, 15, 20, 25, 30, 40, 50, 60, 75, 80)
))

PAINT = extend_pool(PAINT, (
    (litres*coverage, litres, target*coverage)
    for coverage in (5, 8, 10, 12)
    for litres in (3, 4, 5, 6, 8, 10)
    for target in (2, 3, 5, 7, 9, 12)
    if litres != target
))

PLUMBERS = extend_pool(PLUMBERS, (
    (fixed, rate, hours, hours*k)
    for fixed in (25, 30, 35, 40, 45, 50, 60)
    for rate in (20, 25, 30, 35, 40, 45)
    for hours in (2, 3, 4)
    for k in (2, 3)
))
def recipe_variants():
    """Whole eggs, exact ingredient quantities and one limiting resource."""
    for people in (4, 6, 8):
        for flour in (35, 40, 45, 50, 55, 60):
            for milk in (50, 60, 65, 70, 75, 80):
                ingredients = (
                    ("flour", flour*people, "g"),
                    ("eggs", people//2, ""),
                    ("milk", milk*people, "ml"),
                )
                targets = (people+2, people-2, people+6)

                for limit in (6, 8, 10, 12):
                    for short in range(3):
                        capacity = [limit+2, limit+4, limit+6]
                        capacity[short] = limit
                        have = (
                            flour*capacity[0],
                            capacity[1]//2,
                            milk*capacity[2],
                        )
                        yield people, ingredients, targets, have


RECIPES = extend_pool(RECIPES, recipe_variants())

PEN_TABLES = extend_pool(PEN_TABLES, (
    (
        (str(a), money_text(a*price)),
        (str(b), money_text(b*(price+change))),
        (str(c), money_text(c*price)),
    )
    for a, b, c in ((2, 4, 6), (3, 5, 8), (2, 5, 10),
                    (4, 6, 9), (3, 7, 12), (5, 8, 10))
    for price in (30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 90)
    for change in (0, -5, 5)
))
def fmt(value, unit=""):
    value = F(value)
    if unit in ("£", "€", "$"):
        if value.denominator == 1:
            return "%s%d" % (unit, value)
        cents = value * 100
        if cents.denominator != 1:
            raise ValueError("Money must be whole pence or cents")
        return "%s%d.%02d" % ((unit,) + divmod(int(cents), 100))
    number = decimal_text(value)
    return "%s %s" % (number, unit) if unit else number


def pence(pounds):
    value = F(pounds) * 100
    if value < 100:
        return decimal_text(value) + "p"
    return fmt(value / 100, "£")


def big(number):
    number = F(number)
    if number.denominator == 1 and number >= 10000:
        return "{:,}".format(int(number)).replace(",", " ")
    return decimal_text(number)


def fraction_word(value):
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return "%d/%d" % (value.numerator, value.denominator)


def operation(multiplier):
    multiplier = F(multiplier)
    if multiplier.denominator == 1:
        return "× %d" % multiplier
    if multiplier.numerator == 1:
        return "÷ %d" % multiplier.denominator
    return "× " + fraction_word(multiplier)


def variant(rng, pool):
    return pool[0] if rng is None else rng.choice(pool)


# ---- Question families ----------------------------------------------

def proportion(code, prompt, known, query, unit, label, style="one",
               via=None, figure=None):
    """Scale a known pair to a new first quantity, showing the method."""
    q1, v1, q2 = F(known[0]), F(known[1]), F(query)
    one = v1 / q1
    answer = one * q2

    if style == "one":
        steps = [
            "Find one %s: %s ÷ %s = %s." % (
                label, fmt(v1, unit), decimal_text(q1), fmt(one, unit)),
            "Then multiply by %s: %s × %s = %s." % (
                decimal_text(q2), fmt(one, unit), decimal_text(q2),
                fmt(answer, unit)),
        ]
    elif style == "direct":
        multiplier = q2 / q1
        steps = [
            "%s %s = %s, so the multiplier is %s." % (
                decimal_text(q1), operation(multiplier), decimal_text(q2),
                fraction_word(multiplier)),
            "Do the same to the other quantity: %s %s = %s." % (
                fmt(v1, unit), operation(multiplier), fmt(answer, unit)),
        ]
    elif style == "via":
        middle = F(via)
        halfway = one * middle
        steps = [
            "Go through %s first: %s %s = %s." % (
                decimal_text(middle), fmt(v1, unit), operation(middle / q1),
                fmt(halfway, unit)),
            "Then %s: %s %s = %s." % (
                decimal_text(q2), fmt(halfway, unit), operation(q2 / middle),
                fmt(answer, unit)),
        ]
    else:
        raise ValueError("Unknown scaling style")

    return question(
        code, prompt, fmt(answer, unit),
        {"task": "proportion", "known": [str(q1), str(v1)],
         "query": str(q2), "answer": str(answer), "unit": unit},
        working(*steps),
        figure=figure,
    )


def ratio_table(code, labels, base, columns):
    base = (F(base[0]), F(base[1]))
    shown = [[decimal_text(base[0]), decimal_text(base[1])]]
    model_columns = [[str(base[0]), str(base[1])]]
    answers = []
    steps = ["Every column keeps the ratio %s : %s." % tuple(shown[0])]

    for number, (multiplier, hidden) in enumerate(columns, 2):
        pair = [base[0] * F(multiplier), base[1] * F(multiplier)]
        cells = [decimal_text(value) for value in pair]
        answers.append(cells[hidden])
        steps.append("Column %d: %s both numbers of the first column, "
                     "so ? = %s." % (number, operation(multiplier),
                                     cells[hidden]))
        cells[hidden] = "?"
        shown.append(cells)
        model_columns.append([str(pair[0]), str(pair[1]), hidden])

    return question(
        code,
        "Complete the ratio table for %s and %s." % (
            labels[0].lower(), labels[1].lower()),
        listing(answers),
        {"task": "table", "columns": model_columns, "answers": answers},
        working(*steps),
        figure=illustration(table(labels, shown)),
    )


def multiplier_question(code, left, right_first):
    left = [F(left[0]), F(left[1])]
    multiplier = F(right_first) / left[0]
    answer = left[1] * multiplier

    return question(
        code,
        "What do you multiply %s by to get %s? Use it to find the missing "
        "number: %s : %s = %s : ?" % (
            decimal_text(left[0]), decimal_text(right_first),
            decimal_text(left[0]), decimal_text(left[1]),
            decimal_text(right_first)),
        "× %s, so the missing number is %s." % (
            fraction_word(multiplier), decimal_text(answer)),
        {"task": "multiplier", "left": [str(v) for v in left],
         "right_first": str(right_first), "answer": str(answer)},
        working(
            "%s ÷ %s = %s, so the multiplier is %s." % (
                decimal_text(right_first), decimal_text(left[0]),
                decimal_text(multiplier) if multiplier.denominator in (1, 2, 4, 5)
                else fraction_word(multiplier), fraction_word(multiplier)),
            "%s × %s = %s." % (decimal_text(left[1]),
                               fraction_word(multiplier),
                               decimal_text(answer)),
        ),
    )


def ingredients_text(ingredients, scale=1):
    parts = []
    for name, value, unit in ingredients:
        amount = F(value) * scale
        if amount.denominator != 1:
            raise ValueError("Recipe amounts must stay whole")
        label = "egg" if name == "eggs" and amount == 1 else name
        parts.append(("%s %s %s" % (amount, unit, label)) if unit
                     else ("%s %s" % (amount, label)))
    return listing(parts)


def recipe(code, people, ingredients, target):
    scale = F(target, people)
    original = ingredients_text(ingredients)
    scaled = ingredients_text(ingredients, scale)

    return question(
        code,
        "A pancake recipe for %d people uses %s. How much of each is "
        "needed for %d people?" % (people, original, target),
        scaled,
        {"task": "recipe", "people": people, "target": target,
         "amounts": [str(value) for _, value, _ in ingredients]},
        working(
            "The scale factor is %d ÷ %d = %s." % (
                target, people, fraction_word(scale)),
            "Multiply every ingredient by %s." % fraction_word(scale),
            scaled[0].upper() + scaled[1:] + ".",
        ),
    )


def limiting(code, people, ingredients, have, name):
    servings = [F(available) / F(value) * people
                for (_, value, _), available in zip(ingredients, have)]
    most = floor(min(servings))
    short = ingredients[servings.index(min(servings))][0]

    have_text = ingredients_text([
        (ingredient, available, unit)
        for (ingredient, _, unit), available in zip(ingredients, have)
    ])

    return question(
        code,
        "The pancake recipe for %d people uses %s. %s has %s. What is the "
        "largest number of people %s can make pancakes for?" % (
            people, ingredients_text(ingredients), name, have_text, name),
        "%d people. The limiting ingredient is %s." % (most, short),
        {"task": "limiting", "people": people,
         "amounts": [str(value) for _, value, _ in ingredients],
         "have": [str(value) for value in have]},
        working(*[
            "%s: %s ÷ %s × %d = %s people." % (
                ingredient.capitalize(), available, value, people,
                decimal_text(serving) if serving.denominator in (1, 2, 4, 5)
                else "%s (about %s)" % (fraction_word(serving),
                                        floor(serving)))
            for (ingredient, value, _), available, serving
            in zip(ingredients, have, servings)
        ] + ["The smallest result limits the recipe: %d people." % most]),
    )


def best_buy(code, prompt, options, labels, per, per_text):
    prices = [F(price) * per / quantity for quantity, price in options]
    best = prices.index(min(prices))
    if prices.count(prices[best]) > 1:
        raise ValueError("A best buy needs one clear winner")

    lines = ["%s: %s per %s" % (label, pence(price), per_text)
             for label, price in zip(labels, prices)]

    return question(
        code, prompt,
        "%s. %s is better value." % (
            "; ".join(lines), labels[best][0].upper() + labels[best][1:]),
        {"task": "best_buy", "options": [[q, str(p)] for q, p in options],
         "per": per, "winner": best, "labels": list(labels)},
        working(*(
            ["Compare the cost of the same amount: %s." % per_text]
            + [line + "." for line in lines]
            + ["The lowest cost for the same amount is the best value."]
        )),
    )


def map_scale(code, scale, map_cm=None, real_km=None):
    if map_cm is not None:
        real_cm = F(map_cm) * scale
        answer = real_cm / 100000
        prompt = ("A map has a scale of 1 : %s. Two towns are %s cm apart "
                  "on the map. How far apart are they in real life, in "
                  "kilometres?" % (big(scale), decimal_text(map_cm)))
        result = fmt(answer, "km")
        steps = [
            "1 cm on the map is %s cm in real life." % big(scale),
            "%s cm: %s × %s = %s cm." % (decimal_text(map_cm),
                                          decimal_text(map_cm), big(scale),
                                          big(real_cm)),
            "%s cm = %s km." % (big(real_cm), decimal_text(answer)),
        ]
    else:
        real_cm = F(real_km) * 100000
        answer = real_cm / scale
        prompt = ("A map has a scale of 1 : %s. A path is %s km long in "
                  "real life. How long is it on the map, in centimetres?"
                  % (big(scale), decimal_text(real_km)))
        result = fmt(answer, "cm")
        steps = [
            "%s km = %s cm." % (decimal_text(real_km), big(real_cm)),
            "Every %s cm in real life is 1 cm on the map." % big(scale),
            "%s ÷ %s = %s cm." % (big(real_cm), big(scale),
                                  decimal_text(answer)),
        ]

    return question(
        code, prompt, result,
        {"task": "map", "scale": scale,
         "map_cm": None if map_cm is None else str(map_cm),
         "real_km": None if real_km is None else str(real_km),
         "answer": str(answer)},
        working(*steps),
    )


def fixed_charge(code, template, fixed, rate, first, second, name):
    actual_first = fixed + rate * first
    claim = F(actual_first * second, first)
    actual = fixed + rate * second
    if claim == actual:
        raise ValueError("The claim must be wrong")

    return question(
        code,
        template % (fixed, rate, first, fmt(actual_first, "£"), name,
                    second, fmt(claim, "£"), name),
        "No. The £%d is only paid once: £%d + %d × £%d = %s." % (
            fixed, fixed, second, rate, fmt(actual, "£")),
        {"task": "fixed_charge", "fixed": fixed, "rate": rate,
         "first": first, "second": second, "claim": str(claim),
         "actual": str(actual)},
        working(
            "%s has scaled the whole cost, including the fixed £%d." % (
                name, fixed),
            "The fixed charge does not double; only the £%d part grows." %
            rate,
            "£%d + %d × £%d = %s." % (fixed, second, rate, fmt(actual, "£")),
        ),
    )


def inverse(code, workers, hours, more, name):
    claim = F(hours * more, workers)
    actual = F(hours * workers, more)

    return question(
        code,
        "%d decorator%s take%s %d hours to paint a room. %s says %d "
        "decorators will take %s hours. Is %s right? Explain." % (
            workers, "" if workers == 1 else "s",
            "s" if workers == 1 else "", hours, name, more,
            decimal_text(claim), name),
        "No. More decorators need less time: %d decorators take %s hours, "
        "if they all work at the same rate." % (more, decimal_text(actual)),
        {"task": "inverse", "workers": workers, "hours": hours,
         "more": more, "claim": str(claim), "actual": str(actual)},
        working(
            "%s has multiplied the time, as if more people were slower." %
            name,
            "The total work is %d × %d = %d decorator-hours." % (
                workers, hours, workers * hours),
            "%d ÷ %d = %s hours." % (workers * hours, more,
                                     decimal_text(actual)),
        ),
    )


def growth(code, who, height, age, later, name):
    claim = F(height) * later / age

    return question(
        code,
        "A %s is %s m tall at age %d. %s uses scaling to say the %s will "
        "be %s m tall at age %d. Explain why this method does not work."
        % (who, decimal_text(height), age, name, who, decimal_text(claim),
           later),
        "Height is not in direct proportion with age, so scaling does not "
        "apply. People stop growing, and %s m is not realistic." %
        decimal_text(claim),
        {"task": "not_scalable", "height": str(height), "age": age,
         "later": later, "claim": str(claim)},
        working(
            "Scaling assumes the height doubles when the age doubles.",
            "Growth slows down and stops, so the relationship is not "
            "proportional.",
        ),
    )


def table_check(code, pairs):
    costs = [F(price) / F(count) for count, price in pairs]
    same = len(set(costs)) == 1
    listed = listing(["%s pens cost %s" % (count, fmt(F(price), "£"))
                      for count, price in pairs])

    if same:
        answer = "Yes. Every pen costs %s each time." % pence(costs[0])
    else:
        answer = "No. One pen costs %s." % listing(
            [pence(cost) for cost in costs])

    return question(
        code,
        "%s. Is the cost in direct proportion to the number of pens? "
        "Explain." % (listed[0].upper() + listed[1:]),
        answer,
        {"task": "table_check",
         "pairs": [[str(count), str(price)] for count, price in pairs],
         "proportional": same},
        working(*(
            ["Find the cost of one pen each time."]
            + ["%s ÷ %s = %s." % (fmt(F(price), "£"), count, pence(cost))
               for (count, price), cost in zip(pairs, costs)]
            + ["Direct proportion means the cost of one is always the same."]
        )),
    )


# ---- Stages ---------------------------------------------------------

def tables(rng):
    if rng is None:
        picks = TABLES[:4]
    else:
        n = rng.randint(3, 12)
        a, b = rng.sample(range(2, 9), 2)
        k = rng.randint(2, 6)
        cups = rng.choice((4, 6, 8, 10))
        cakes = rng.randint(2, 6)
        tins = rng.choice((4, 6, 8))
        litres = rng.randint(2, 6)
        minutes = rng.choice((4, 8, 12, 16))
        pages = rng.randint(2, 7)

        picks = (
            (("Bags", "Sweets"), (1, n),
             ((a, 1), (b, 1), (10, 0))),
            (("Cups of flour", "Cakes"), (cups, cups*cakes),
             ((F(1, 2), 1), (F(1, cups), 1),
              (F(cups-1, cups), 0))),
            (("Tins", "Litres"), (tins, tins*litres),
             ((F(1, 2), 1), (F(3, 2), 1),
              (F(5, 2), 1))),
            (("Minutes", "Pages"), (minutes, minutes*pages),
             ((F(1, 4), 1), (F(5, 4), 1),
              (F(2*k+1, 2), 0))),
        )
    return [ratio_table("scaling.ratio_table", *pick) for pick in picks]


def finding_one(rng):
    single, plural, count, cost, new = variant(rng, COSTS)
    weight = variant(rng, POTATOES)
    buckets = variant(rng, BUCKETS)
    new_cost = F(cost) * new / count

    return [
        proportion(
            "scaling.find_one",
            "%d %s cost %s. How much do %d %s cost?" % (
                count, plural, fmt(cost, "£"), new, plural),
            (count, cost), new, "£", single,
            figure=illustration(
                table((plural.capitalize(), "Cost"),
                      [[count, fmt(cost, "£")], [1, "?"], [new, "?"]]),
                role="supporting",
            )),
        proportion(
            "scaling.find_one",
            "%d %s cost %s. How much do %d %s cost?" % (
                new, plural, fmt(new_cost, "£"), count, plural),
            (new, new_cost), count, "£", single),
        proportion(
            "scaling.find_one",
            "%d kg of potatoes cost %s. How much do %d kg cost?" % (
                weight[0], fmt(weight[1], "£"), weight[2]),
            (weight[0], weight[1]), weight[2], "£", "kilogram"),
        proportion(
            "scaling.find_one",
            "It takes %d minutes to fill %d buckets. How long does it take "
            "to fill %d buckets?" % (buckets[1], buckets[0], buckets[2]),
            (buckets[0], buckets[1]), buckets[2], "minutes", "bucket"),
    ]


def scaling_directly(rng):
    count, cost, new = variant(rng, TICKETS)
    bottles = variant(rng, BOTTLES)
    rope = variant(rng, ROPE)

    return [
        proportion(
            "scaling.direct",
            "%d concert tickets cost £%d. How much do %d tickets cost?" % (
                count, cost, new),
            (count, cost), new, "£", "ticket", style="direct"),
        proportion(
            "scaling.direct",
            "%d concert tickets cost £%d. How much do %d tickets cost?" % (
                new, cost * new // count, count),
            (new, cost * new // count), count, "£", "ticket",
            style="direct"),
        proportion(
            "scaling.direct",
            "%d bottles of water cost %s. How much do %d bottles cost?" % (
                bottles[0], fmt(bottles[1], "£"), bottles[2]),
            (bottles[0], bottles[1]), bottles[2], "£", "bottle",
            style="via", via=bottles[3]),
        proportion(
            "scaling.direct",
            "%d m of rope weighs %s kg. How much do %d m weigh?" % (
                rope[0], decimal_text(F(rope[1])), rope[2]),
            (rope[0], rope[1]), rope[2], "kg", "metre",
            style="via", via=rope[3]),
    ]


def fractional_multipliers(rng):
    cakes = variant(rng, CAKES)
    wall = variant(rng, WALLS)
    left = variant(rng, MULTIPLIERS)

    return [
        proportion(
            "scaling.fractional_multiplier",
            "%d cakes need %d g of butter. How much butter do %d cakes "
            "need?" % cakes,
            (cakes[0], cakes[1]), cakes[2], "g", "cake", style="direct"),
        proportion(
            "scaling.fractional_multiplier",
            "%d cakes need %d g of butter. How much butter do %d cakes "
            "need?" % (cakes[2], cakes[1] * cakes[2] // cakes[0], cakes[0]),
            (cakes[2], cakes[1] * cakes[2] // cakes[0]), cakes[0], "g",
            "cake", style="direct"),
        proportion(
            "scaling.fractional_multiplier",
            "A wall %d m long uses %d bricks in each row. How many bricks "
            "are in a row of a wall %d m long?" % wall,
            (wall[0], wall[1]), wall[2], "bricks", "metre", style="direct"),
        multiplier_question("scaling.fractional_multiplier",
                            left[:2], left[2]),
    ]


def recipes(rng):
    people, ingredients, targets, have = variant(rng, RECIPES)
    return [
        recipe("scaling.recipe", people, ingredients, targets[0]),
        recipe("scaling.recipe", people, ingredients, targets[1]),
        recipe("scaling.recipe", people, ingredients, targets[2]),
        limiting("scaling.limiting", people, ingredients, have,
                 variant(rng, ("Mo",) + NAMES)),
    ]


def exchange(rng):
    rate, pounds, euros = variant(rng, EUROS)
    dollar_rate, dollar_pounds = variant(rng, DOLLARS)
    first, second, query, via = variant(rng, LINES)

    return [
        proportion(
            "scaling.exchange",
            "£1 = €%s. Change £%d into euros." % (rate, pounds),
            (1, rate), pounds, "€", "pound", style="direct"),
        proportion(
            "scaling.exchange",
            "£1 = €%s. Change €%d into pounds." % (rate, euros),
            (rate, 1), euros, "£", "euro", style="direct"),
        proportion(
            "scaling.exchange",
            "£1 = $%s. Change £%d into dollars." % (dollar_rate,
                                                   dollar_pounds),
            (1, dollar_rate), dollar_pounds, "$", "pound", style="direct"),
        proportion(
            "scaling.exchange",
            "£%d is worth €%d. How many euros is £%d worth?" % (
                first, second, query),
            (first, second), query, "€", "pound", style="via", via=via,
            figure=illustration(
                number_line(("£", "€"), query // via, [
                    (0, 0, 0), (first // via, first, second),
                    (query // via, query, "?"),
                ]),
                role="supporting",
            )),
    ]


def best_buys(rng):
    cereal = variant(rng, CEREAL)
    eggs = variant(rng, EGGS)
    juice = variant(rng, JUICE)
    rice = variant(rng, RICE)

    def size(grams):
        return "%s kg" % decimal_text(F(grams, 1000)) if grams >= 1000 \
            else "%d g" % grams

    def volume(ml):
        return "%s litre" % decimal_text(F(ml, 1000)) if ml >= 1000 \
            else "%d ml" % ml

    return [
        best_buy(
            "scaling.best_buy",
            "A %d g box of cereal costs %s. A %d g box costs %s. Work out "
            "the cost of 100 g in each box. Which box is better value?" % (
                cereal[0][0], fmt(cereal[0][1], "£"),
                cereal[1][0], fmt(cereal[1][1], "£")),
            cereal, ("the %d g box" % cereal[0][0],
                     "the %d g box" % cereal[1][0]), 100, "100 g"),
        best_buy(
            "scaling.best_buy",
            "Which is better value: %d eggs for %s or %d eggs for %s?" % (
                eggs[0][0], fmt(eggs[0][1], "£"),
                eggs[1][0], fmt(eggs[1][1], "£")),
            eggs, ("%d eggs" % eggs[0][0], "%d eggs" % eggs[1][0]),
            1, "egg"),
        best_buy(
            "scaling.best_buy",
            "Orange juice comes in three sizes: %s. Which size is the best "
            "value?" % listing(["%s for %s" % (volume(q), fmt(p, "£"))
                                for q, p in juice]),
            juice, tuple("the %s carton" % volume(q) for q, _ in juice),
            100, "100 ml"),
        best_buy(
            "scaling.best_buy",
            "Which is better value: %s of rice for %s or %s for %s?" % (
                size(rice[0][0]), fmt(rice[0][1], "£"),
                size(rice[1][0]), fmt(rice[1][1], "£")),
            rice, ("%s for %s" % (size(rice[0][0]), fmt(rice[0][1], "£")),
                   "%s for %s" % (size(rice[1][0]), fmt(rice[1][1], "£"))),
            1000, "kg"),
    ]


def conversions(rng):
    miles, km = variant(rng, MILES)
    scale, map_cm = variant(rng, MAPS)
    path_scale, real = variant(rng, PATHS)

    return [
        proportion(
            "scaling.unit_conversion",
            "5 miles is about 8 km. Convert %d miles to kilometres." % miles,
            (5, 8), miles, "km", "mile", style="direct"),
        proportion(
            "scaling.unit_conversion",
            "5 miles is about 8 km. Convert %d km to miles." % km,
            (8, 5), km, "miles", "kilometre", style="direct"),
        map_scale("scaling.map_scale", scale, map_cm=map_cm),
        map_scale("scaling.map_scale", path_scale, real_km=real),
    ]


def does_it_apply(rng):
    fixed, rate, first, second = variant(rng, TAXIS)
    decorators = variant(rng, DECORATORS)
    who, height, age, later = variant(rng, HEIGHTS)
    pens = variant(rng, PEN_TABLES)
    names = [variant(rng, NAMES) for _ in range(3)]

    return [
        fixed_charge(
            "scaling.not_proportional",
            "A taxi charges £%d plus £%d per mile. A %d-mile journey costs "
            "%s. %s says a %d-mile journey costs %s. Is %s right? Explain.",
            fixed, rate, first, second, names[0]),
        inverse("scaling.not_proportional", *decorators, names[1]),
        growth("scaling.not_proportional", who, height, age, later,
               names[2]),
        table_check("scaling.not_proportional", pens),
    ]


def mixed(rng):
    area, litres, new = variant(rng, PAINT)
    yen, total = variant(rng, YEN)
    shampoo = variant(rng, SHAMPOO)
    fixed, rate, first, second = variant(rng, PLUMBERS)

    return [
        proportion(
            "scaling.find_one",
            "%d litres of paint cover %d m². How many litres are needed "
            "for %d m²?" % (litres, area, new),
            (area, litres), new, "litres", "square metre"),
        proportion(
            "scaling.exchange",
            "£1 = %d yen. How many pounds is %d yen?" % (yen, total),
            (yen, 1), total, "£", "yen", style="direct"),
        best_buy(
            "scaling.best_buy",
            "A %d ml bottle of shampoo costs %s. A %d ml bottle costs %s. "
            "Which is better value?" % (
                shampoo[0][0], fmt(shampoo[0][1], "£"),
                shampoo[1][0], fmt(shampoo[1][1], "£")),
            shampoo, ("the %d ml bottle" % shampoo[0][0],
                      "the %d ml bottle" % shampoo[1][0]), 100, "100 ml"),
        fixed_charge(
            "scaling.not_proportional",
            "A plumber charges a £%d call-out fee plus £%d per hour. A "
            "%d-hour job costs %s. %s says a %d-hour job costs %s. Is %s "
            "right? Explain.",
            fixed, rate, first, second, variant(rng, ("Sam",) + NAMES)),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    tables,
    finding_one,
    scaling_directly,
    fractional_multipliers,
    recipes,
    exchange,
    best_buys,
    conversions,
    does_it_apply,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.scaling", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=50)