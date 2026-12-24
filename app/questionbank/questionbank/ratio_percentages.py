"""Ratio stages 37-43: percentages through ratio.

Role: clean · Part of: questionbank/ratio · Pure

Percentages use the same finding-one idea as scaling: 100% is the whole,
1% is one pile of a hundred, and a ratio table keeps percentage and
amount paired. Multipliers compress the table into one step; reverse
percentages run the table backwards from the new percentage.

Neighbouring questions are paired: the same amount at a new percentage,
an increase beside the matching decrease, the same two numbers giving
different percentage changes in each direction. Each position draws
from a small pool of authored variants; the first variant is Set A.
"""

from fractions import Fraction as F
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import notation, working, table, illustration, question
from .ratio_simplifying import decimal_text, listing
from .ratio_scaling import fmt, variant


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.PERCENTAGES[0])
NAMES = ("Jo", "Sam", "Ali", "Kim", "Mo", "Priya")

OF_AMOUNTS = ((30, 80), (40, 90), (70, 60), (20, 45))
TRICKY = (("17.5", 240), ("12.5", 320), ("2.5", 600), ("17.5", 80))
MASSES = ((65, 360, "kg"), (35, 140, "kg"), (85, 220, "m"))

CHANGES = ((60, 15), (80, 35), (240, "12.5"), (45, 20))
MULTIPLIER_ONLY = ((4, "increase"), (7, "decrease"), ("2.5", "increase"),
                   ("0.5", "decrease"))
REDUCTIONS = ((250, 30), (180, 15), (64, 25))

BOTH_WAYS = ((40, 50), (80, 100), (20, 25), (120, 150), (25, 40), (20, 50),
             (40, 80), (32, 50))
CARS = ((8000, 6800), (2500, 2200), (12000, 10200), (5000, 4100),
        (6000, 4500), (9000, 7200), (4000, 3700))
TOWNS = ((1200, 1500), (800, 920), (450, 540))

SHARE_PAIRS = ((3, 2), (4, 1), (7, 3), (9, 11))
THREE_SHARES = ((1, 4, 5), (2, 3, 5), (3, 5, 12))
PUPILS = ((7, 13), (3, 17), (9, 16))

REVERSES = ((60, 20), (36, 20), (75, 25), (150, 25))
SALES = ((34, 15), (63, 10), (42, 30))
VAT = (180, 54, 96)

INVESTMENTS = ((2000, 5), (1000, 10), (4000, 5), (8000, 5))
CARS_VALUE = ((12000, 10), (15000, 20), (8000, 15))
UP_DOWN = (10, 20, 50)

EIGHTHS = (("12.5", 64), ("37.5", 80), (15, 140))
FALLS = ((80, 68), (150, 126), (60, 57))
RISES = ((84, 40), (66, 10), (138, 15), (90, 20), (54, 35), (117, 30),
         (72, 50))
MISTAKES = ((60, 20), (90, 20), (130, 30))


# ---- Quantities ------------------------------------------------------

# ---- Exact fresh-set variants ----------------------------------------


def extended(pool, rows):
    return tuple(dict.fromkeys(tuple(pool) + tuple(rows)))


OF_AMOUNTS = extended(OF_AMOUNTS, (
    (pct, amount)
    for pct in (10, 20, 30, 40, 50, 60, 70, 80)
    for amount in range(30, 205, 5)
))

TRICKY = extended(TRICKY, (
    (pct, amount)
    for pct in ("2.5", "7.5", "12.5", "17.5", "22.5", "37.5")
    for amount in range(40, 641, 40)
))

MASSES = extended(MASSES, (
    (pct, amount, unit)
    for pct in (15, 25, 35, 45, 55, 65, 75, 85, 95)
    for amount in range(60, 421, 20)
    for unit in ("kg", "m")
))

CHANGES = extended(CHANGES, (
    (amount, pct)
    for amount in range(40, 321, 20)
    for pct in (5, 10, 15, 20, 25, 30, 35, "12.5", "7.5")
))

MULTIPLIER_ONLY = extended(MULTIPLIER_ONLY, (
    (pct, direction)
    for pct in (2, 3, 4, 6, 7, 8, 9, 12, 15, 18, 25, 35,
                "0.5", "1.5", "2.5", "7.5", "12.5")
    for direction in ("increase", "decrease")
))

REDUCTIONS = extended(REDUCTIONS, (
    (amount, pct)
    for amount in range(30, 301, 10)
    for pct in (5, 10, 15, 20, 25, 30, 35, 40)
))

# Both directions must produce terminating decimal percentages.
BOTH_WAYS = extended(BOTH_WAYS, (
    (a*k, b*k)
    for a, b in ((4, 5), (5, 8), (2, 5), (1, 2), (8, 10))
    for k in range(3, 26)
))

CARS = extended(CARS, (
    (price, price*(100-loss)//100)
    for price in range(2000, 16001, 500)
    for loss in (5, 8, 10, 12, 15, 18, 20, 25, 30)
))

TOWNS = extended(TOWNS, (
    (population, population*(100+rise)//100)
    for population in range(400, 3001, 100)
    for rise in (5, 8, 10, 12, 15, 20, 25, 30)
))

SHARE_PAIRS = extended(SHARE_PAIRS, (
    (a, total-a)
    for total in (5, 8, 10, 20, 25)
    for a in range(1, total)
    if a != total-a
))

THREE_SHARES = extended(THREE_SHARES, (
    (a, b, total-a-b)
    for total in (10, 20, 25)
    for a in range(1, min(total-2, 9))
    for b in range(1, total-a)
    if len({a, b, total-a-b}) == 3
))

PUPILS = extended(PUPILS, (
    (a, total-a)
    for total in (10, 20, 25, 40, 50)
    for a in range(3, total-2)
    if a != total-a
))

# The same final amount must work for both directions.
# Build valid pairs by testing exact rational arithmetic.
REVERSES = extended(REVERSES, (
    (final, pct)
    for pct in (10, 20, 25, 40, 50)
    for final in range(20, 301)
    if all((F(final*100, 100+sign*pct)).denominator == 1
           for sign in (-1, 1))
))

SALES = extended(SALES, (
    (price*(100-off)//100, off)
    for price in range(20, 201, 10)
    for off in (10, 15, 20, 25, 30, 35, 40)
    if price*(100-off) % 100 == 0
))

VAT = extended(VAT, (6*k for k in range(8, 81)))

INVESTMENTS = extended(INVESTMENTS, (
    (start, pct)
    for start in range(1000, 10001, 500)
    for pct in (2, 3, 4, 5, 6, 8, 10)
    if (F(start*100)*F(100+pct, 100)**3).denominator == 1
))

CARS_VALUE = extended(CARS_VALUE, (
    (start, pct)
    for start in range(4000, 24001, 1000)
    for pct in (5, 8, 10, 12, 15, 20, 25)
))

UP_DOWN = extended(UP_DOWN, (5, 15, 25, 30, 35, 40, 45))

EIGHTHS = extended(EIGHTHS, (
    (pct, amount)
    for pct in ("12.5", "37.5", "62.5", "87.5")
    for amount in range(24, 241, 8)
))

FALLS = extended(FALLS, (
    (start, start*(100-pct)//100)
    for start in range(40, 301, 10)
    for pct in (5, 10, 15, 20, 25, 30, 35)
    if start*(100-pct) % 100 == 0
))

RISES = extended(RISES, (
    (start*(100+pct)//100, pct)
    for start in range(20, 201, 10)
    for pct in (5, 10, 15, 20, 25, 30, 35, 40)
    if start*(100+pct) % 100 == 0
))

MISTAKES = extended(MISTAKES, (
    (start*(100+pct)//100, pct)
    for start in range(20, 201, 10)
    for pct in (10, 15, 20, 25, 30, 40)
    if start*(100+pct) % 100 == 0
))
def percent(value):
    return decimal_text(F(value)) + "%"


def multiplier_for(change, direction):
    change = F(change)
    return 1 + change / 100 if direction == "increase" else 1 - change / 100


# ---- Question families ----------------------------------------------

def percent_of(code, pct, amount, unit="", figure=False):
    pct, amount = F(pct), F(amount)
    one = amount / 100
    answer = one * pct

    support = None
    if figure:
        support = illustration(
            table(("Percentage", "Amount"),
                  [["100%", fmt(amount, unit)], ["1%", "?"],
                   [percent(pct), "?"]]),
            role="supporting",
        )

    return question(
        code,
        "Find %s of %s." % (percent(pct), fmt(amount, unit)),
        fmt(answer, unit),
        {"task": "percent_of", "percent": str(pct), "amount": str(amount),
         "unit": unit},
        working(
            "100%% is %s, so 1%% is %s ÷ 100 = %s." % (
                fmt(amount, unit), fmt(amount, unit), fmt(one, unit)
                if unit != "£" else decimal_text(one)),
            "%s is %s × %s = %s." % (
                percent(pct), decimal_text(pct), decimal_text(one),
                fmt(answer, unit)),
        ),
        figure=support,
    )


def change_by(code, amount, change, direction, prompt=None):
    amount = F(amount)
    multiplier = multiplier_for(change, direction)
    answer = amount * multiplier

    return question(
        code,
        prompt or "%s £%s by %s." % (
            "Increase" if direction == "increase" else "Decrease",
            decimal_text(amount), percent(change)),
        fmt(answer, "£"),
        {"task": "change_by", "amount": str(amount), "change": str(change),
         "direction": direction},
        working(
            "%s %s gives %s%% of the original." % (
                "Adding" if direction == "increase" else "Taking away",
                percent(change), decimal_text(multiplier * 100)),
            "The multiplier is %s." % decimal_text(multiplier),
            "%s × %s = %s." % (fmt(amount, "£"), decimal_text(multiplier),
                               fmt(answer, "£")),
        ),
    )


def multiplier_only(code, change, direction):
    multiplier = multiplier_for(change, direction)

    return question(
        code,
        "Write the decimal multiplier for %s %s of %s." % (
            "an" if direction == "increase" else "a", direction,
            percent(change)),
        decimal_text(multiplier),
        {"task": "multiplier_only", "change": str(change),
         "direction": direction},
        working(
            "The new amount is 100%% %s %s = %s%%." % (
                "+" if direction == "increase" else "−", percent(change),
                decimal_text(multiplier * 100)),
            "%s%% as a decimal is %s." % (decimal_text(multiplier * 100),
                                          decimal_text(multiplier)),
        ),
    )


def percent_change(code, prompt, old, new, unit="£"):
    old, new = F(old), F(new)
    change = (new - old) / old * 100
    direction = "increase" if change > 0 else "decrease"
    answer = "%s %s" % (percent(abs(change)), direction)

    return question(
        code, prompt, answer,
        {"task": "change", "old": str(old), "new": str(new)},
        working(
            "The %s is %s − %s = %s." % (
                direction, fmt(max(old, new), unit),
                fmt(min(old, new), unit), fmt(abs(new - old), unit)),
            "Compare it with the original %s: %s ÷ %s = %s." % (
                fmt(old, unit), fmt(abs(new - old), unit), fmt(old, unit),
                decimal_text(abs(new - old) / old)),
            "As a percentage: %s." % answer,
        ),
    )


def share_percent(code, prompt, parts, index):
    total = sum(parts)
    answer = F(parts[index], total) * 100

    return question(
        code, prompt, percent(answer),
        {"task": "share_percent", "parts": list(parts), "index": index},
        working(
            "There are %s = %d equal parts." % (
                " + ".join(str(p) for p in parts), total),
            "This share is %d of the %d parts: %d/%d." % (
                parts[index], total, parts[index], total),
            "%d/%d × 100 = %s." % (parts[index], total, percent(answer)),
        ),
    )


def reverse(code, prompt, final, change, direction, figure=False):
    final = F(final)
    multiplier = multiplier_for(change, direction)
    original = final / multiplier
    shown = decimal_text(multiplier * 100)

    support = None
    if figure:
        support = illustration(
            table(("Percentage", "Amount"),
                  [[shown + "%", fmt(final, "£")], ["1%", "?"],
                   ["100%", "?"]]),
            role="supporting",
        )

    return question(
        code, prompt, fmt(original, "£"),
        {"task": "reverse", "final": str(final), "change": str(change),
         "direction": direction},
        working(
            "The new price is %s%% of the original." % shown,
            "%s%% is %s, so 1%% is %s ÷ %s." % (
                shown, fmt(final, "£"), fmt(final, "£"), shown),
            "100%% is %s ÷ %s = %s." % (
                fmt(final, "£"), decimal_text(multiplier),
                fmt(original, "£")),
        ),
        figure=support,
    )


def compound(code, prompt, start, rate, years, direction):
    start = F(start)
    multiplier = multiplier_for(rate, direction)
    answer = start * multiplier ** years

    return question(
        code, prompt, fmt(answer, "£"),
        {"task": "compound", "start": str(start), "rate": str(rate),
         "years": years, "direction": direction},
        working(
            "Each year multiplies the value by %s." % decimal_text(multiplier),
            "%s × %s^%d = %s." % (fmt(start, "£"), decimal_text(multiplier),
                                  years, fmt(answer, "£")),
        ),
    )


def up_then_down(code, change, name):
    change = F(change)
    overall = (1 + change / 100) * (1 - change / 100)
    loss = (1 - overall) * 100

    return question(
        code,
        "A price increases by %s, then the new price decreases by %s. %s "
        "says it is back to its original price. Is %s right? Find the "
        "overall percentage change." % (
            percent(change), percent(change), name, name),
        "No. × %s × %s = × %s, a %s decrease." % (
            decimal_text(1 + change / 100), decimal_text(1 - change / 100),
            decimal_text(overall), percent(loss)),
        {"task": "up_down", "change": str(change)},
        working(
            "The decrease is %s of a larger amount than the increase." %
            percent(change),
            "Multipliers: %s × %s = %s." % (
                decimal_text(1 + change / 100),
                decimal_text(1 - change / 100), decimal_text(overall)),
            "%s%% of the original is left: a %s decrease." % (
                decimal_text(overall * 100), percent(loss)),
        ),
    )


def reverse_error(code, final, change, name):
    final, change = F(final), F(change)
    wrong = final * (1 - change / 100)
    original = final / (1 + change / 100)
    if wrong == original:
        raise ValueError("The mistake must change the answer")

    return question(
        code,
        "A price rises by %s to %s. %s says the original price was %s, "
        "because %s of %s is %s. Explain the mistake and find the original "
        "price." % (
            percent(change), fmt(final, "£"), name, fmt(wrong, "£"),
            percent(change), fmt(final, "£"), fmt(final - wrong, "£")),
        "%s is %s%% of the original, not 100%%. The original was %s." % (
            fmt(final, "£"), decimal_text(100 + change), fmt(original, "£")),
        {"task": "reverse_error", "final": str(final), "change": str(change),
         "wrong": str(wrong)},
        working(
            "%s has found %s of the new price instead of the original." % (
                name, percent(change)),
            "The new price is %s%% of the original." % decimal_text(
                100 + change),
            "%s ÷ %s = %s." % (fmt(final, "£"),
                               decimal_text(1 + change / 100),
                               fmt(original, "£")),
        ),
    )


# ---- Stages ---------------------------------------------------------

def with_tables(rng):
    pct, amount = variant(rng, OF_AMOUNTS)
    tricky_pct, tricky_amount = variant(rng, TRICKY)
    mass = variant(rng, MASSES)

    return [
        percent_of("percent.of_amount", pct, amount, "£", figure=True),
        percent_of("percent.of_amount", pct + 5, amount, "£"),
        percent_of("percent.of_amount", tricky_pct, tricky_amount),
        percent_of("percent.of_amount", mass[0], mass[1], mass[2]),
    ]


def multipliers(rng):
    amount, change = variant(rng, CHANGES)
    single, direction = variant(rng, MULTIPLIER_ONLY)
    price, reduction = variant(rng, REDUCTIONS)

    return [
        change_by("percent.multiplier", amount, change, "increase"),
        change_by("percent.multiplier", amount, change, "decrease"),
        multiplier_only("percent.multiplier", single, direction),
        change_by(
            "percent.multiplier", price, reduction, "decrease",
            prompt="A price of £%s is reduced by %s. Find the new price "
                   "using a single multiplication." % (
                       decimal_text(F(price)), percent(reduction))),
    ]


def changes(rng):
    low, high = variant(rng, BOTH_WAYS)
    bought, sold = variant(rng, CARS)
    before, after = variant(rng, TOWNS)

    return [
        percent_change(
            "percent.change",
            "A price rises from £%d to £%d. Find the percentage increase." % (
                low, high), low, high),
        percent_change(
            "percent.change",
            "A price falls from £%d to £%d. Find the percentage decrease." % (
                high, low), high, low),
        percent_change(
            "percent.change",
            "A car is bought for £%d and sold for £%d. Find the percentage "
            "loss." % (bought, sold), bought, sold),
        percent_change(
            "percent.change",
            "The population of a village rises from %d to %d. Find the "
            "percentage increase." % (before, after), before, after, ""),
    ]


def shares(rng):
    pair = variant(rng, SHARE_PAIRS)
    three = variant(rng, THREE_SHARES)
    pupils = variant(rng, PUPILS)

    return [
        share_percent(
            "percent.shares",
            "Ana and Ben share some money in the ratio %s. What percentage "
            "of the money does Ana get?" % notation(pair), pair, 0),
        share_percent(
            "percent.shares",
            "Ana and Ben share some money in the ratio %s. What percentage "
            "of the money does Ben get?" % notation(pair), pair, 1),
        share_percent(
            "percent.shares",
            "Three numbers are in the ratio %s. What percentage of their "
            "total is the middle number?" % notation(three), three, 1),
        share_percent(
            "percent.shares",
            "The ratio of boys to girls in a school is %s. What percentage "
            "of the pupils are girls?" % notation(pupils), pupils, 1),
    ]


def reverses(rng):
    final, change = variant(rng, REVERSES)
    sale, off = variant(rng, SALES)
    with_vat = variant(rng, VAT)

    return [
        reverse(
            "percent.reverse",
            "After a %s increase, a price is £%d. Find the original price."
            % (percent(change), final), final, change, "increase",
            figure=True),
        reverse(
            "percent.reverse",
            "After a %s decrease, a price is £%d. Find the original price."
            % (percent(change), final), final, change, "decrease"),
        reverse(
            "percent.reverse",
            "In a sale, a jacket costs £%d after %s off. What was the price "
            "before the sale?" % (sale, percent(off)), sale, off, "decrease"),
        reverse(
            "percent.reverse",
            "A bike costs £%d including VAT at 20%%. What is the price "
            "before VAT?" % with_vat, with_vat, 20, "increase"),
    ]


def repeated(rng):
    start, rate = variant(rng, INVESTMENTS)
    value, loss = variant(rng, CARS_VALUE)
    change = variant(rng, UP_DOWN)

    return [
        compound(
            "percent.repeated",
            "£%d is invested at %s compound interest per year. How much is "
            "it worth after 2 years?" % (start, percent(rate)),
            start, rate, 2, "increase"),
        compound(
            "percent.repeated",
            "£%d is invested at %s compound interest per year. How much is "
            "it worth after 3 years?" % (start, percent(rate)),
            start, rate, 3, "increase"),
        compound(
            "percent.repeated",
            "A car worth £%d loses %s of its value each year. What is it "
            "worth after 2 years?" % (value, percent(loss)),
            value, loss, 2, "decrease"),
        up_then_down("percent.repeated", change, variant(rng, NAMES)),
    ]


def mixed(rng):
    pct, amount = variant(rng, EIGHTHS)
    old, new = variant(rng, FALLS)
    final, change = variant(rng, RISES)
    wrong_final, wrong_change = variant(rng, MISTAKES)

    return [
        percent_of("percent.of_amount", pct, amount),
        percent_change(
            "percent.change",
            "A price falls from £%d to £%d. Find the percentage change." % (
                old, new), old, new),
        reverse(
            "percent.reverse",
            "After a rise of %s, a train fare is £%d. What was the fare "
            "before the rise?" % (percent(change), final),
            final, change, "increase"),
        reverse_error("percent.error", wrong_final, wrong_change,
                      variant(rng, ("Sam",) + NAMES)),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    with_tables,
    multipliers,
    changes,
    shares,
    reverses,
    repeated,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.percentages", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=50)