"""Percentages v1: a whole, a share of it, and one multiplier.

Role: generate · Part of: questionbank/percentages · Pure

Stages 1 to 18, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/PERCENTAGES.txt. Stages 19 to 36 are in percentages_change.py,
and the pictures, money and working they share are in percentages_work.py.
linked(seed) holds the investment that stages 27 and 28 both use.
"""

from fractions import Fraction as F
from functools import partial
from random import Random

from . import ladder_kit
from . import percentages_change as change
from . import percentages_plan as plan
from .percentages_work import (
    bar, bars, by_multiplier, factor, gbp, money, pct, picture, pieces,
    question, table, way)
from .probability_work import chosen, need, pick
from .standard_form_model import full


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- A. Out of a hundred ---------------------------------------------

def out_of_a_hundred(rng):
    a, c = chosen(rng, (30, 5), lambda r: (r.randrange(10, 90, 10),
                                           r.randint(1, 9)))
    counts = (a, a + c, c, 100)
    grids = picture("grids", above=True,
                    grids=[[name, n] for name, n in zip("ABCD", counts)])
    steps = ([], ["%d + %d = %d squares" % (a, c, a + c)], [],
             ["Every square is shaded, so this is the whole."])
    return [question("read_grid",
                     "What percentage of grid %s is shaded?" % name, pct(n),
                     ["%d out of 100" % n] if n not in (a + c, 100) else why,
                     figure=grids)
            for name, n, why in zip("ABCD", counts, steps)]


def same_share(rng):
    a, d, e = chosen(rng, (3, 10, 5), lambda r: (
        r.randint(1, 4), r.choice((5, 10)), r.choice((4, 5, 10))))
    need(a < e and e != d and a < d)
    parts = ((a, d), (2 * a, 2 * d), (a, 2 * d), (a, e))
    strips = picture("strips", above=True, strips=[
        [name, shaded, count] for name, (shaded, count) in zip("ABCD", parts)])
    return [question("read_strip",
                     "What percentage of strip %s is shaded?" % name,
                     pct(F(100 * shaded, count)),
                     ["Each part is 100%% ÷ %d = %s." % (
                         count, pct(F(100, count)))]
                     + (["%d × %s = %s" % (shaded, pct(F(100, count)),
                                           pct(F(100 * shaded, count)))]
                        if shaded > 1 else []), figure=strips)
            for name, (shaded, count) in zip("ABCD", parts)]


def fractions(rng):
    n, k = chosen(rng, (4, 3), lambda r: (r.choice((4, 5, 10, 20)),
                                          r.randint(2, 9)))
    m, j = chosen(rng, (5, 3), lambda r: (r.choice((4, 5, 10, 20, 25, 50)),
                                          r.randint(2, 19)))
    need(k < n and j < m and F(k, n).denominator == n
         and F(j, m).denominator == m and m != n)

    def ask(top, bottom, steps):
        return question("from_fraction", "%d/%d" % (top, bottom),
                        pct(F(100 * top, bottom)), steps)
    unit = "1/%d is 100%% ÷ %d = %s."
    return [
        ask(1, 2, ["Half of 100% is 50%."]),
        ask(1, n, ["100%% ÷ %d = %s" % (n, pct(F(100, n)))]),
        ask(k, n, ["%d × %s = %s" % (k, pct(F(100, n)), pct(F(100 * k, n)))]),
        ask(j, m, [unit % (m, m, pct(F(100, m))),
                   "%d × %s = %s" % (j, pct(F(100, m)), pct(F(100 * j, m)))])]


def decimals(rng):
    a = pick(rng, 7, range(1, 10))
    b = pick(rng, 7, range(1, 10))

    def to_percent(value):
        return question("from_decimal", "Write %s as a percentage."
                        % full(value), pct(value * 100),
                        ["%s × 100 = %s" % (full(value), full(value * 100))])

    def to_decimal(rate):
        return question("to_decimal", "Write %s as a decimal." % pct(rate),
                        full(rate / 100),
                        ["%s ÷ 100 = %s" % (full(rate), full(rate / 100))])
    rows = [to_percent(F(a, 10)), to_percent(F(a, 100)), to_decimal(F(b)),
            to_decimal(F(b, 10))]
    rows[3]["teaching_steps"].append({
        "kind": "text", "value": "%s is less than 1%%." % pct(F(b, 10))})
    return rows


WHOLE_CLAIMS = (
    ("Can you have 150% of a length? Explain.", "Yes",
     "It is one and a half times the length."),
    ("Can 120% of the pupils in a class be absent? Explain.", "No",
     "The whole class is 100%, and no more pupils can be absent."),
    ("Can a price be 130% of what it was last year? Explain.", "Yes",
     "The price has gone up by 30%."),
    ("Can 105% of the seats in a theatre be filled, with one person in each? "
     "Explain.", "No", "All of the seats are 100%."),
    ("Can a plant be 250% of its height last year? Explain.", "Yes",
     "It is two and a half times as tall."),
    ("Can a team win 110% of its matches? Explain.", "No",
     "Winning every match is 100%."),
)


def beyond_one_whole(rng):
    tenths = pick(rng, 12, (11, 12, 13, 14, 16, 17, 18, 19, 21, 23))
    quarter = pick(rng, 125, (125, 175, 225, 120, 140, 160, 180, 130, 110))
    text, verdict, why = pick(rng, WHOLE_CLAIMS[0], WHOLE_CLAIMS)
    value = F(quarter, 100)
    return [
        question("from_decimal", "Write 1 as a percentage.", "100%",
                 ["One whole is 100%."]),
        question("from_decimal", "Write %s as a percentage."
                 % full(F(tenths, 10)), pct(tenths * 10),
                 ["%s × 100 = %d" % (full(F(tenths, 10)), tenths * 10)],
                 worked=bars(bar("One whole", 100, "100%"),
                             bar(full(F(tenths, 10)), 100, "100%",
                                 tenths * 10 - 100,
                                 "+%d%%" % (tenths * 10 - 100),
                                 pct(tenths * 10)))),
        question("to_fraction", "Write %d%% as a fraction in its simplest form."
                 % quarter, "%d/%d" % (value.numerator, value.denominator),
                 ["%d/100 = %d/%d" % (quarter, value.numerator,
                                      value.denominator)]),
        question("beyond_whole", text, verdict, [why])]


# ---- B. Percentages of amounts ---------------------------------------

def of(code, rate, amount, steps, figure=None):
    return question(code, "%s of %s" % (pct(rate), full(amount)),
                    full(F(rate) * amount / 100), steps, figure=figure)


def useful_share(rng):
    a, b = chosen(rng, (80, 120), lambda r: r.sample(range(12, 201, 4), 2))

    def three_quarters(n):
        return ["Half is %d and a quarter is %d." % (n / 2, n / 4),
                "%d + %d = %d" % (n / 2, n / 4, 3 * n / 4)]
    return [of("familiar", 50, a, ["%d ÷ 2 = %d" % (a, a / 2)]),
            of("familiar", 25, a, ["Halve, then halve again: %d, %d."
                                   % (a / 2, a / 4)]),
            of("familiar", 75, a, three_quarters(a)),
            of("familiar", 75, b, three_quarters(b))]


def ten_and_one(rng):
    a = chosen(rng, 360, lambda r: (lambda n: (need(n % 100), n)[1])(
        r.randrange(120, 990, 10)))
    b = chosen(rng, 48, lambda r: (lambda n: (need(n % 10), n)[1])(
        r.randint(12, 95)))
    need(b != a // 10)

    def chart(rate):
        return table([["Percentage", "Amount"], ["100%", full(a)],
                      [pct(rate), ""]])

    def ask(rate, amount, figure=None):
        return of("ten" if rate == 10 else "one", rate, amount,
                  ["%s ÷ %d = %s" % (full(amount), 100 / rate,
                                     full(F(rate * amount, 100)))], figure)
    return [ask(10, a, chart(10)), ask(1, a, chart(1)), ask(10, a // 10),
            ask(1, b)]


def build(rng):
    a, b = chosen(rng, (240, 360), lambda r: r.sample(range(60, 501, 20), 2))
    need(a % 100 and b % 100)
    ten = F(a, 10)
    return [
        of("build", 20, a, ["10%% of %d is %s." % (a, full(ten)),
                            "2 × %s = %s" % (full(ten), full(2 * ten))]),
        of("build", 5, a, ["10%% of %d is %s." % (a, full(ten)),
                           "%s ÷ 2 = %s" % (full(ten), full(ten / 2))]),
        of("build", 25, a, ["20%% + 5%%: %s + %s = %s" % (
            full(2 * ten), full(ten / 2), full(F(a, 4))),
            "Or find a quarter: %d ÷ 4 = %s" % (a, full(F(a, 4)))]),
        of("build", 15, b, pieces(15, b, ((10, 1), (5, 1))))]


def choose_pieces(rng):
    k = pick(rng, 2, (1, 2, 3))
    a = pick(rng, 300, (200, 300, 400, 600, 700, 800))
    near = pick(rng, 20, (20, 30, 50))
    b = pick(rng, 250, range(150, 460, 50))
    less = pick(rng, 2, (1, 2, 3))
    c = pick(rng, 450, range(150, 660, 50))
    need(len({a, b, c}) == 3)

    def multiple(rate, amount):
        """How to reach k% or the last few percent."""
        return ["1%% of %s is %s, so %s is %s." % (
            full(amount), full(F(amount, 100)), pct(rate),
            full(F(rate * amount, 100)))]
    return [
        of("build", 10 + k, a, multiple(k, a)
           + ["10%% of %d is %s, and %s + %s = %s" % (
               a, full(F(a, 10)), full(F(a, 10)), full(F(k * a, 100)),
               full(F((10 + k) * a, 100)))]),
        of("build", 15 + k, a,
           ["Add 5%% to %s: %s + %s = %s" % (
               pct(10 + k), full(F((10 + k) * a, 100)), full(F(a, 20)),
               full(F((15 + k) * a, 100)))]),
        of("build", near - 1, b,
           ["%s of %d is %s and 1%% is %s." % (
               pct(near), b, full(F(near * b, 100)), full(F(b, 100))),
            "%s − %s = %s" % (full(F(near * b, 100)), full(F(b, 100)),
                              full(F((near - 1) * b, 100)))]),
        of("build", 100 - less, c, multiple(less, c)
           + ["%d − %s = %s" % (c, full(F(less * c, 100)),
                                full(F((100 - less) * c, 100)))])]


def smaller_shares(rng):
    a = pick(rng, 600, range(200, 1000, 200))
    b = pick(rng, 800, (400, 800, 1200, 1600, 2000, 2400))
    need(a != b)
    one = F(a, 100)
    return [
        of("one", 1, a, ["%d ÷ 100 = %s" % (a, full(one))]),
        of("below_one", F(1, 2), a, ["Half of 1%%: %s ÷ 2 = %s" % (
            full(one), full(one / 2))]),
        of("fractional", F(5, 2), a, ["2%% is %s and 0.5%% is %s." % (
            full(2 * one), full(one / 2)), "%s + %s = %s" % (
                full(2 * one), full(one / 2), full(one * F(5, 2)))]),
        of("below_one", F(1, 4), b, ["1%% of %d is %d." % (b, b / 100),
                                     "A quarter of 1%%: %d ÷ 4 = %s" % (
                                         b / 100, full(F(b, 400)))])]


def to_operator(rng):
    p, extra, a = chosen(rng, (35, 5, 240), lambda r: (
        r.randint(12, 95), r.randint(2, 45), r.randrange(120, 900, 20)))
    q, b = chosen(rng, (6, 520), lambda r: (r.randint(2, 9),
                                            r.randrange(120, 900, 20)))
    need(p % 10 and a != b)

    def ask(rate, amount):
        return question("operator", "%s of %d" % (pct(rate), amount),
                        "%s × %d" % (full(F(rate) / 100), amount),
                        ["%s ÷ 100 = %s" % (full(rate), full(F(rate) / 100))])
    return [ask(p, a), ask(F(p, 10), a), ask(100 + extra, a), ask(F(q, 10), b)]


def with_calculator(rng):
    p, a = chosen(rng, (37, 460), lambda r: (r.randint(13, 97),
                                             r.randrange(120, 900, 10)))
    q, b = chosen(rng, (F("4.8"), 375), lambda r: (
        F(r.randint(12, 98), 10), r.randrange(125, 900, 25)))
    s, c = chosen(rng, (135, 84), lambda r: (r.randint(103, 175),
                                             r.randint(35, 160)))
    t, d = chosen(rng, (F("0.35"), 6400), lambda r: (
        F(r.randrange(15, 96, 5), 100), r.randrange(1200, 9000, 200)))
    need(p % 5 and q.denominator > 1 and s % 5 != 3)
    for rate, amount in ((p, a), (q, b), (s, c), (t, d)):
        need((F(rate) * amount).denominator == 1)     # two decimal places

    def ask(code, rate, amount):
        guess = ("above" if rate > 100 else "below")
        return of(code, rate, amount, by_multiplier(rate, amount) + [
            "The answer is %s %d, as it should be for %s." % (
                guess, amount, pct(rate))])
    return [ask("decimal", p, a), ask("fractional", q, b),
            ask("above_hundred", s, c), ask("below_one", t, d)]


# ---- C. Changing an amount -------------------------------------------

ITEMS = (("Jacket", "Bag"), ("Coat", "Hat"), ("Lamp", "Chair"),
         ("Phone", "Camera"), ("Bike", "Helmet"), ("Tent", "Rucksack"))


def which_amount(rng):
    sale, rise = pick(rng, ITEMS[0], ITEMS)
    price, rate = chosen(rng, (60, 20), lambda r: (
        r.randrange(20, 240, 5), r.choice((5, 10, 15, 20, 25, 30, 40))))
    gap = F(price * rate, 100)
    need((gap * 100).denominator == 1)
    data = table([["Item", "Original price", "Change"],
                  [sale, gbp(price), "%d%% off" % rate],
                  [rise, gbp(price), "%d%% rise" % rate]], above=True)
    low, high = sale.lower(), rise.lower()
    saving = "%s of %s is %s." % (pct(rate), gbp(price), gbp(gap))
    return [
        question("change_amount", "How much do you save on the %s?" % low,
                 gbp(gap), [saving], figure=data),
        question("new_amount", "What is the sale price of the %s?" % low,
                 gbp(price - gap), ["%s − %s = %s" % (
                     gbp(price), gbp(gap), gbp(price - gap))], figure=data,
                 worked=bars(bar("Original", price, gbp(price)),
                             bar("Sale", price - gap, gbp(price - gap), -gap,
                                 "−" + gbp(gap)))),
        question("change_amount", "By how much does the price of the %s rise?"
                 % high, gbp(gap), [saving], figure=data),
        question("new_amount", "What is the new price of the %s?" % high,
                 gbp(price + gap), ["%s + %s = %s" % (
                     gbp(price), gbp(gap), gbp(price + gap))], figure=data,
                 worked=bars(bar("Original", price, gbp(price)),
                             bar("New", price, gbp(price), gap,
                                 "+" + gbp(gap), gbp(price + gap))))]


def said(rate, up):
    return "%s by %s" % ("Increase" if up else "Decrease", pct(rate))


def what_remains(rng):
    p = pick(rng, 15, (12, 15, 18, 22, 24, 30, 35, 40, 45, 60, 65))
    q = pick(rng, 5, (2, 3, 4, 5, 6, 8))
    s = pick(rng, 105, range(105, 180, 5))

    def ask(rate, up):
        new = 100 + (rate if up else -rate)
        return question("new_percentage", said(rate, up), pct(new),
                        ["100%% %s %s = %s" % ("+" if up else "−", pct(rate),
                                               pct(new))])
    rows = [ask(p, True), ask(p, False), ask(q, False), ask(s, True)]
    rows[0]["explanation_figure"] = bars(
        bar("Original", 100, "100%"),
        bar("Increase", 100, "100%", p, "+" + pct(p), pct(100 + p)))
    rows[1]["explanation_figure"] = bars(
        bar("Original", 100, "100%"),
        bar("Decrease", 100 - p, pct(100 - p), -p, "−" + pct(p)))
    return rows


def one_multiplier(rng):
    p = pick(rng, 7, range(2, 10))

    def ask(rate, up):
        new = 100 + (rate if up else -rate)
        return question("multiplier", said(rate, up), full(factor(rate, up)),
                        ["100%% %s %s = %s" % ("+" if up else "−", pct(rate),
                                               pct(new)),
                         "%s ÷ 100 = %s" % (full(new), full(F(new) / 100))])
    return [ask(p, True), ask(p, False), ask(F(p, 10), True),
            ask(F(p, 10), False)]


def read_multiplier(rng):
    p = pick(rng, 18, [n for n in range(11, 45) if n % 10])
    q = pick(rng, 8, range(2, 10))

    def ask(value):
        gap = value * 100 - 100
        return question(
            "read_multiplier", "× %s" % full(value),
            "%s %s" % (pct(abs(gap)), way(gap > 0)),
            ["%s = %s of the original" % (full(value), pct(value * 100)),
             "%s − %s = %s" % (
                 pct(max(value * 100, 100)), pct(min(value * 100, 100)),
                 pct(abs(gap)))])
    return [ask(1 + F(p, 100)), ask(1 - F(p, 100)), ask(F(p, 100)),
            ask(1 + F(q, 1000))]


def changed(amount, rate, up, unit="£", two_steps=False):
    """Increase or decrease an amount, with a multiplier in the working."""
    new = amount * factor(rate, up)
    steps = []
    if two_steps:
        gap = F(amount) * rate / 100
        steps.append("%s of %s is %s, and %s %s %s = %s" % (
            pct(rate), money(amount, unit), money(gap, unit),
            full(amount), "+" if up else "−", full(gap), full(new)))
    steps.append("%s%s × %s = %s" % (
        "Or in one step: " if two_steps else "", full(amount),
        full(factor(rate, up)), full(new)))
    shown = (money(amount, unit) if unit else "%d" % amount)
    return question(
        "apply_change",
        "%s %s by %s." % ("Increase" if up else "Decrease", shown, pct(rate)),
        money(new, unit) if unit else full(new), steps)


def apply_a_change(rng):
    a, p = chosen(rng, (240, 15), lambda r: (
        r.randrange(60, 600, 20), r.choice((5, 15, 25, 35, 45))))
    b, q, unit = chosen(rng, (480, F("12.5"), "g"), lambda r: (
        r.randrange(160, 960, 40), r.choice((F("12.5"), F("2.5"), F("7.5"),
                                             F("17.5"))),
        r.choice(("g", "kg", "m", "ml"))))
    c, s = chosen(rng, (3200, F("0.75")), lambda r: (
        r.randrange(1200, 9000, 400), r.choice((F("0.25"), F("0.75"),
                                                F("1.25"), F("1.5")))))
    need((b * q / 100).denominator == 1)
    return [changed(a, p, True, two_steps=True),
            changed(a, p, False, two_steps=True),
            changed(b, q, False, unit), changed(c, s, True, "")]


def check_the_reasoning(rng):
    price, off = chosen(rng, (80, 20), lambda r: (
        r.randrange(40, 200, 10), r.choice((10, 20, 30, 40))))
    need(off * price % 100 == 0)
    up = pick(rng, 4, range(2, 10))
    down = pick(rng, 4, range(2, 10))
    base, rise = chosen(rng, (70, 10), lambda r: (
        r.randrange(30, 200, 10), r.choice((10, 20, 30))))
    true = ((False, True, False, True) if rng is None else
            tuple(rng.random() < 0.5 for _ in range(4)))
    need(any(true) and not all(true))
    saved, left = price * off // 100, price * (100 - off) // 100
    added = F(base * rise, 100)
    wrong_up = up * 10

    def claim(text, right, answer, steps):
        return question("change_claim", text, ("Yes" if right else "No")
                        + ("" if right else ". " + answer), steps)
    return [
        claim("%d%% off %s means you %s %s." % (
            off, gbp(price), "save" if true[0] else "pay", gbp(saved)),
            true[0], "You save %s and pay %s." % (gbp(saved), gbp(left)),
            ["%s of %s is %s." % (pct(off), gbp(price), gbp(saved))]),
        claim("Multiplying by %s increases an amount by %s." % (
            full(1 + F(up, 100)), pct(up if true[1] else wrong_up)),
            true[1], "It increases it by %s." % pct(up),
            ["%s = %s, which is %s more than 100%%." % (
                full(1 + F(up, 100)), pct(100 + up), pct(up))]),
        claim("Multiplying by %s reduces an amount by %s." % (
            full(1 - F(down, 100)), pct(down if true[2] else 100 - down)),
            true[2], "It reduces it by %s." % pct(down),
            ["%s of the amount is left." % pct(100 - down)]),
        claim("Increasing %s by %s adds %s." % (
            gbp(base), pct(rise), gbp(added if true[3] else added / 2
                                      if rise == 20 else added + 1)),
            true[3], "It adds %s." % gbp(added),
            ["%s of %s is %s." % (pct(rise), gbp(base), gbp(added))])]


# ---- The whole ladder ------------------------------------------------

def linked(seed):
    """The investment in stages 27 and 28. Set A's for seed 0."""
    rng = Random("percentages.linked.%d" % seed) if seed else None
    return {"invested": chosen(rng, (500, 4), lambda r: (
        r.randrange(200, 2100, 100), r.randint(2, 9)))}


LINKED = change.LINKED

BUILDERS = (
    out_of_a_hundred, same_share, fractions, decimals, beyond_one_whole,
    useful_share, ten_and_one, build, choose_pieces, smaller_shares,
    to_operator, with_calculator, which_amount, what_remains, one_multiplier,
    read_multiplier, apply_a_change, check_the_reasoning,
) + change.BUILDERS


def sections(seed):
    shared = linked(seed)
    builders = [partial(maker, shared) if maker in LINKED else maker
                for maker in BUILDERS]
    yield from ladder_kit.vary("percentages", builders, plan.STAGES, seed,
                               plan.expected_form)
