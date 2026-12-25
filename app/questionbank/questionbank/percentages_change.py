"""Percentages stages 19 to 36: finding, reversing and repeating a change.

Role: generate · Part of: questionbank/percentages · Pure

Every question turns on which amount is 100%. Originals are drawn first, so
answers are exact pennies, whole people and rates a student can write down.
Compound balances are rounded once, at the end.
"""

from fractions import Fraction as F
from math import lcm

from .percentages_work import (
    back_steps, bar, bars, by_multiplier, change_steps, factor, gbp, money,
    pct, penny, question, table, way)
from .probability_work import chosen, need, pick
from .standard_form_model import SUPERSCRIPT, full


# ---- D. Finding a percentage -----------------------------------------

def tidy(rate, places=1):
    """A percentage a student can write: at most this many places."""
    need((F(rate) * 10 ** places).denominator == 1)
    return F(rate)


def as_percent(part, whole, first=None, second=None, joined=" of ", steps=()):
    rate = tidy(F(part) * 100 / whole)
    return question(
        "as_percentage", (first or full(part)) + joined + (second or full(whole)),
        pct(rate), list(steps) + [
            "%s ÷ %s = %s" % (full(part), full(whole), full(rate / 100))])


def one_as_percentage(rng):
    whole, low, high = chosen(rng, (60, 18, 75), lambda r: (
        (lambda n: (n, r.randint(3, n - 2), r.randint(n + 2, 2 * n)))(
            r.choice((20, 25, 40, 50, 60, 80, 120, 150)))))
    need(low * 100 % whole == 0 and high * 100 % whole == 0)
    metres, share = chosen(rng, (F("1.5"), 30), lambda r: (
        F(r.randint(3, 25), 2 if r.random() < 0.5 else 5),
        r.choice((10, 15, 20, 25, 30, 35, 40, 45, 60))))
    cm = metres * share
    need(cm.denominator == 1 and metres.denominator > 1 and metres < 5)
    return [as_percent(low, whole), as_percent(whole, whole),
            as_percent(high, whole),
            as_percent(cm, metres * 100, "%d cm" % cm, "%s m" % full(metres),
                       steps=["%s m = %d cm" % (full(metres), metres * 100)])]


def which_is_the_base(rng):
    a, times = chosen(rng, (12, 4), lambda r: (r.randint(3, 30),
                                               r.choice((2, 4, 5))))
    part, one, two = chosen(rng, (20, 80, 100), lambda r: (
        r.randrange(10, 65, 5), r.randrange(40, 260, 10),
        r.randrange(40, 260, 10)))
    need(part < one < two)
    tidy(F(100 * part, one)), tidy(F(100 * part, two))
    b = a * times

    def ask(x, y):
        return as_percent(x, y, "Write %d" % x, "%d." % y,
                          " as a percentage of ",
                          ["%d is the amount that represents 100%%." % y])

    def pounds(x, y):
        return as_percent(x, y, "Write %s" % gbp(x), "%s." % gbp(y),
                          " as a percentage of ",
                          ["%s is the amount that represents 100%%." % gbp(y)])
    return [ask(a, b), ask(b, a), pounds(part, one), pounds(part, two)]


def moved(old, new, unit="£", prompt=None):
    rate = tidy((F(new) - old) * 100 / old)
    shown = (lambda v: money(v, unit)) if unit else full
    return question(
        "percent_change", prompt or "%s to %s" % (shown(old), shown(new)),
        "%s %s" % (pct(abs(rate)), way(rate > 0)),
        change_steps(old, new, unit) if unit else
        ["The change is %s." % full(abs(new - old)),
         "Divide by the original: %s ÷ %s = %s" % (
             full(abs(new - old)), full(old), full(abs(rate) / 100))])


def percentage_change(rng):
    # Low to high and back again, both with a rate that ends.
    low, high = chosen(rng, (80, 100), lambda r: (
        (lambda k, pair: (k * pair[0], k * pair[1]))(
            r.randint(2, 30), r.choice(((4, 5), (5, 8), (2, 5), (8, 10),
                                        (16, 20), (10, 16), (16, 25))))))
    a, rise, unit = chosen(rng, (60, 25, "kg"), lambda r: (
        r.randrange(20, 260, 10), r.choice((5, 10, 15, 20, 25, 30, 35, 40, 60)),
        r.choice(("kg", "cm", "m", "litres"))))
    b, fall = chosen(rng, (150, 34), lambda r: (
        r.randrange(50, 450, 50), r.randint(6, 48)))
    new, left = F(a * (100 + rise), 100), F(b * (100 - fall), 100)
    need(new.denominator == left.denominator == 1 and low > 9)
    need(rng is None or F(rise) != F(100 * (high - low), low))
    return [moved(low, high), moved(high, low), moved(a, new, unit),
            moved(b, left, "")]


def comparing_changes(rng):
    def make(r):
        a, b = r.randrange(20, 130, 10), r.randrange(40, 260, 10)
        c, d = a + r.randint(4, 40), b + r.randint(5, 60)
        x, y = F(100 * (c - a), a), F(100 * (d - b), b)
        need(a < b and d - b > c - a and x > y and x <= 60)
        need((x * 2).denominator == (y * 2).denominator == 1)
        return a, c, b, d
    a, c, b, d = chosen(rng, (40, 50, 80, 94), make)
    x, y = F(100 * (c - a), a), F(100 * (d - b), b)
    data = table([["Club", "Members before", "Members now"],
                  ["A", str(a), str(c)], ["B", str(b), str(d)]], above=True)
    rows = [
        question("compare_gain", "Which club gains more members? How many does "
                 "each club gain?", "Club B gains more: %d, and A gains %d" % (
                     d - b, c - a), ["%d − %d = %d" % (c, a, c - a),
                                     "%d − %d = %d" % (d, b, d - b)]),
        moved(a, c, "", "Find the percentage increase for club A."),
        moved(b, d, "", "Find the percentage increase for club B."),
        question("compare_rate", "Which club grows faster in percentage terms? "
                 "By how many percentage points?",
                 "Club A, by %s percentage points" % full(x - y),
                 ["%s − %s = %s" % (full(x), full(y), full(x - y)),
                  "A percentage point is the difference between two "
                  "percentages."])]
    for row in rows:
        row["figure"] = data
    return rows


# ---- E. Finding the whole --------------------------------------------

def recover(rate, part, steps, figure=None, worked=None):
    return question("reverse_part", "%s is %s." % (pct(rate), full(part)),
                    full(F(part) * 100 / rate), steps, figure, worked)


def recover_the_whole(rng):
    a = pick(rng, 7, range(3, 20))
    p, x = chosen(rng, (15, 280), lambda r: (
        r.choice((15, 30, 35, 45, 60)), r.randrange(120, 700, 20)))
    q, y = chosen(rng, (35, 240), lambda r: (
        r.choice((15, 35, 45, 55, 65, 85)), r.randrange(120, 700, 20)))
    part, other = F(p * x, 100), F(q * y, 100)
    need(part.denominator == other.denominator == 1 and p != q and x != y)

    def through_one(rate, amount):
        one = F(amount) / rate
        return ["1%% is %s ÷ %d = %s." % (full(amount), rate, full(one)),
                "100%% is %s × 100 = %s." % (full(one), full(one * 100))]
    return [
        recover(10, a, ["10 × 10%% = 100%%, so 10 × %d = %d." % (a, 10 * a)]),
        recover(5, a, ["20 × 5%% = 100%%, so 20 × %d = %d." % (a, 20 * a)]),
        recover(p, part, through_one(p, part),
                table([["Percentage", "Amount"], [pct(p), full(part)],
                       ["1%", ""], ["100%", ""]]),
                table([["Percentage", "Amount"], [pct(p), full(part)],
                       ["1%", full(F(x, 100))], ["100%", full(x)]])),
        recover(q, other, through_one(q, other))]


SOLD = ("a coat", "a radio", "a lamp", "a tent", "a watch", "a bike")
FEES = ("a gym fee", "a bus pass", "a phone bill", "a club fee")
SHOES = ("a pair of shoes", "a jumper", "a football", "a drill", "a table")
GROUPS = ("a choir", "a running club", "a chess club", "a drama group")


def before_the_change(rng):
    price, rate = chosen(rng, (80, 20), lambda r: (
        r.randrange(40, 320, 20), r.choice((10, 20, 25, 30, 40))))
    p, off = chosen(rng, (120, 15), lambda r: (
        r.randrange(40, 320, 20), r.choice((5, 15, 35, 45))))
    n, grow = chosen(rng, (240, 5), lambda r: (
        r.randrange(100, 700, 20), r.choice((5, 10, 15, 20, 25))))
    need(len({price, p, n}) == 3)
    sold, fee = pick(rng, SOLD[0], SOLD), pick(rng, FEES[0], FEES)
    shoes, group = pick(rng, SHOES[0], SHOES), pick(rng, GROUPS[0], GROUPS)
    down, up = price * factor(rate, False), price * factor(rate, True)
    third, last = p * factor(off, False), n * factor(grow, True)
    need(all((v * 100).denominator == 1 for v in (down, up, third))
         and last.denominator == 1)

    def cap(text):
        return text[0].upper() + text[1:]

    def ask(text, original, share, rise, final, unit="£", worked=None):
        return question("before_change", text,
                        money(original, unit) if unit else full(original),
                        back_steps(share, rise, final) if unit == "£" else
                        back_steps(share, rise, final, "members"),
                        worked=worked)
    return [
        ask("After %d%% off, %s costs %s." % (rate, sold, gbp(down)), price,
            rate, False, down, worked=bars(
                bar("Original", price, "100%"),
                bar("Sale", down, "%s = %s" % (pct(100 - rate), gbp(down)),
                    down - price, "−" + pct(rate)))),
        ask("After a %d%% rise, %s is %s." % (rate, fee, gbp(up)), price, rate,
            True, up, worked=bars(
                bar("Original", price, "100%"),
                bar("New", price, "100%", up - price, "+" + pct(rate),
                    "%s = %s" % (pct(100 + rate), gbp(up))))),
        ask("After %d%% off, %s costs %s." % (off, shoes, gbp(third)), p, off,
            False, third),
        ask("%s grows by %d%% and now has %d members." % (
            cap(group), grow, last), n, grow, True, last, "members")]


def divided(rate, up, original, say=None):
    final = original * factor(rate, up)
    text = say or ("After a %s %s, the price is %s." % (
        pct(rate), "rise" if up else "fall", gbp(final)))
    return question(
        "divide_back", text, gbp(original),
        ["Original × %s = %s" % (full(factor(rate, up)), full(final)),
         "%s ÷ %s = %s" % (full(final), full(factor(rate, up)),
                           full(original))])


def reverse_multipliers(rng):
    a, p = chosen(rng, (150, 12), lambda r: (
        r.randrange(50, 450, 50), r.choice((6, 8, 12, 14, 16, 18, 22, 24))))
    b, q = chosen(rng, (120, F("17.5")), lambda r: (
        r.randrange(40, 480, 40), r.choice((F("12.5"), F("17.5"), F("22.5"),
                                            F("7.5")))))
    c, s = chosen(rng, (90, F("2.5")), lambda r: (
        r.randrange(20, 300, 10), r.choice((F("2.5"), F("1.5"), F("3.5"),
                                            F("4.5")))))
    need(len({a, b, c}) == 3)
    return [divided(p, True, a), divided(p, False, a), divided(q, False, b),
            divided(s, True, c)]


UNDO = {F(20): F(25), F(50): F(100), F(60): F(150), F(75): F(300),
        F("37.5"): F(60), F(36): F("56.25")}


def can_we_undo_it(rng):
    p, r_ = chosen(rng, (100, 20), lambda r: (
        r.randrange(50, 450, 50), r.choice((10, 20, 30, 40, 50))))
    first, second = F(p * r_, 100), F(p * (100 + r_) * r_, 10000)
    high, final = p + first, p + first - second
    price, fall = chosen(rng, (120, F(20)), lambda r: (
        r.randrange(40, 400, 40), r.choice(sorted(UNDO))))
    low = price * factor(fall, False)
    need(low.denominator == 1)
    right = pick(rng, True, (True, False))
    wrong = low * factor(fall, True)
    story = "The price of a ticket is %s. It rises by %d%%, then falls by "\
            "%d%%." % (gbp(p), r_, r_)
    return [
        question("up_and_down", [story, "What is the final price?"],
                 gbp(final), ["%s × %s = %s" % (
                     full(p), full(factor(r_, True)), full(high)),
                     "%s × %s = %s" % (full(high), full(factor(r_, False)),
                                       full(final))],
                 worked=bars(bar("Original", p, gbp(p)),
                             bar("After rise", p, gbp(p), first,
                                 "+" + gbp(first), gbp(high)),
                             bar("After fall", final, gbp(final),
                                 -second, "−" + gbp(second)))),
        question("up_and_down", [story, "Why is the second change larger in "
                                 "pounds?"],
                 "The fall is a percentage of a larger amount.",
                 ["%s of %s is %s, but %s of %s is %s." % (
                     pct(r_), gbp(p), gbp(first), pct(r_), gbp(high),
                     gbp(second))]),
        question("restore",
                 "The price of a coat falls from %s to %s. What percentage rise "
                 "takes it back to %s?" % (gbp(price), gbp(low), gbp(price)),
                 pct(UNDO[fall]),
                 ["It must rise by %s, and now %s is 100%%." % (
                     gbp(price - low), gbp(low)),
                  "%s ÷ %s = %s" % (full(price - low), full(low),
                                    full(UNDO[fall] / 100))]),
        question("restore",
                 "A coat costs %s after %s off. A pupil finds the original "
                 "price by working out %s %s %s. Is this correct? Explain." % (
                     gbp(low), pct(fall), full(low), "÷" if right else "×",
                     full(factor(fall, not right))),
                 "Yes. It was %s." % gbp(price) if right else
                 "No. It was %s." % gbp(price),
                 ["Original × %s = %s, so divide by %s." % (
                     full(factor(fall, False)), full(low),
                     full(factor(fall, False)))]
                 + ([] if right else [
                     "Adding %s of %s gives %s, because %s is not 100%%." % (
                         pct(fall), gbp(low), penny(wrong), gbp(low))]))]


# ---- F. Repeated change ----------------------------------------------

def simple_interest(shared, rng):
    p, rate = shared["invested"]
    year = F(p * rate, 100)
    t = pick(rng, 3, (3, 4, 5, 6))
    q, long = chosen(rng, (750, 5), lambda r: (r.randrange(150, 2050, 50),
                                               r.randint(3, 9)))
    need(q != p and (F(q * rate, 100)).denominator == 1)
    data = table([["Invested", "Interest rate", "Type"],
                  [gbp(p), "%d%% per year" % rate, "Simple"]], above=True)
    rows = [
        question("simple_interest", "How much interest is earned in one year?",
                 gbp(year), ["%s of %s is %s." % (pct(rate), gbp(p),
                                                  gbp(year))]),
        question("simple_interest", "How much interest is earned in %d years?"
                 % t, gbp(t * year), ["%d × %s = %s" % (t, gbp(year),
                                                       gbp(t * year))]),
        question("simple_balance", "What is the balance after %d years?" % t,
                 gbp(p + t * year), ["%s + %s = %s" % (
                     gbp(p), gbp(t * year), gbp(p + t * year))]),
        question("simple_time", "At the same rate of simple interest, how many "
                 "years does %s take to earn %s?" % (
                     gbp(q), gbp(F(q * rate * long, 100))), "%d years" % long,
                 ["One year: %s of %s is %s." % (
                     pct(rate), gbp(q), gbp(F(q * rate, 100))),
                  "%s ÷ %s = %d" % (full(F(q * rate * long, 100)),
                                    full(F(q * rate, 100)), long)])]
    for row in rows:
        row["figure"] = data
    return rows


def raised(n):
    """A power as printed: ², ³, ⁴."""
    return str(n).translate(SUPERSCRIPT)


def compound(shared, rng):
    p, rate = shared["invested"]
    by = factor(rate, True)
    n = pick(rng, 3, (3, 4, 5))
    after = [p * by ** k for k in range(3)]
    data = table([["Invested", "Interest rate", "Type"],
                  [gbp(p), "%d%% per year" % rate, "Compound"]], above=True)
    rows = [
        question("compound_balance", "What is the balance after one year?",
                 gbp(after[1]), ["%d × %s = %s" % (p, full(by),
                                                  full(after[1]))]),
        question("compound_year", "How much interest is earned in the second "
                 "year?", gbp(after[2] - after[1]),
                 ["%s of %s is %s." % (pct(rate), gbp(after[1]),
                                       gbp(after[2] - after[1])),
                  "The first year’s interest earns interest too."],
                 worked=table([["Year", "Start", "Interest"]] + [
                     [str(k), gbp(after[k - 1]), gbp(after[k] - after[k - 1])]
                     for k in (1, 2)])),
        question("compound_balance", "What is the balance after two years?",
                 gbp(after[2]), ["%d × %s² = %s" % (p, full(by),
                                                    full(after[2]))]),
        question("compound_balance", "What is the balance after %s years? Give "
                 "your answer to the nearest penny." % {3: "three", 4: "four",
                                                        5: "five"}[n],
                 penny(p * by ** n),
                 ["%d × %s%s = %s" % (p, full(by), raised(n),
                                      full(p * by ** n)),
                  "Round once, at the end."])]
    for row in rows:
        row["figure"] = data
    return rows


def repeated(rng):
    p, rate = chosen(rng, (800, 10), lambda r: (
        r.randrange(400, 9000, 200), r.choice((5, 8, 10, 12, 15, 20))))
    a, x, y = chosen(rng, (240, 5, 8), lambda r: (
        r.randrange(120, 900, 20), r.randint(2, 15), r.randint(2, 15)))
    b, up, down = chosen(rng, (120, 25, 10), lambda r: (
        r.randrange(80, 600, 20), r.choice((10, 15, 20, 25, 30, 40)),
        r.choice((5, 10, 15, 20, 30))))
    need(x != y and up != down)
    by = factor(rate, False)

    def ask(text, start, multipliers, shown):
        final = F(start)
        for m in multipliers:
            final *= m
        return question("repeated_change", text, penny(final),
                        ["%d × %s = %s" % (start, shown, full(final))])
    thing = pick(rng, "A laptop", ("A laptop", "A van", "A machine", "A boat"))
    rows = [ask("%s worth £%d loses %d%% of its value each year. Find its value "
                "after %s years." % (thing, p, rate, {2: "two", 3: "three"}[n]),
                p, [by] * n, full(by) + raised(n)) for n in (2, 3)]
    return rows + [
        ask("A price of £%d rises by %d%%, then by %d%%. Find the final price."
            % (a, x, y), a, [factor(x, True), factor(y, True)],
            "%s × %s" % (full(factor(x, True)), full(factor(y, True)))),
        ask("A price of £%d rises by %d%%, then falls by %d%%. Find the final "
            "price." % (b, up, down), b,
            [factor(up, True), factor(down, False)],
            "%s × %s" % (full(factor(up, True)), full(factor(down, False))))]


# ---- G. Independent practice -----------------------------------------

def practice_by_hand(rng):
    p, a = chosen(rng, (35, 180), lambda r: (
        r.choice((15, 35, 45, 60, 65, 85)), r.randrange(120, 500, 20)))
    b, q, up = chosen(rng, (240, 15, True), lambda r: (
        r.randrange(80, 500, 20), r.choice((5, 15, 25, 30, 35)),
        r.random() < 0.5))
    part = pick(rng, 18, (6, 9, 12, 18, 21, 24, 27, 33, 36, 39, 42, 48, 54))
    price, off = chosen(rng, (72, 25), lambda r: (
        r.randrange(20, 200, 4), r.choice((10, 20, 25, 50, 75))))
    low = price * factor(off, False)
    gap = F(b * q, 100)
    need(a != b and low.denominator == 1)
    tens = p // 10 * 10
    ten = F(a, 10)
    steps = ["10%% of %d is %s, so %d%% is %s." % (a, full(ten), tens,
                                                  full(ten * tens / 10))]
    if p != tens:
        steps.append("5%% is %s, and %s + %s = %s" % (
            full(ten / 2), full(ten * tens / 10), full(ten / 2),
            full(F(p * a, 100))))
    return [
        question("build", "Find %d%% of %d." % (p, a), full(F(p * a, 100)),
                 steps),
        question("apply_change", "%s %d by %d%%." % (
            "Increase" if up else "Decrease", b, q),
            full(b * factor(q, up)),
            ["%d%% of %d is %s." % (q, b, full(gap)),
             "%d %s %s = %s" % (b, "+" if up else "−", full(gap),
                                full(b * factor(q, up)))]),
        question("as_percentage", "Write %d minutes as a percentage of an hour."
                 % part, pct(F(part * 100, 60)),
                 ["An hour is 60 minutes.", "%d ÷ 60 = %s" % (
                     part, full(F(part, 60)))]),
        question("before_change", "A game costs %s after %d%% off. Find the "
                 "original price." % (gbp(low), off), gbp(price),
                 back_steps(off, False, low))]


def practice_calculator(rng):
    p, a = chosen(rng, (F("0.8"), 3750), lambda r: (
        F(r.randint(2, 9), 10), r.randrange(1250, 9000, 250)))
    b, off = chosen(rng, (240, F("17.5")), lambda r: (
        r.randrange(80, 600, 40), r.choice((F("12.5"), F("17.5"), F("22.5"),
                                            F("7.5"), F("37.5")))))
    bill, charge = chosen(rng, (80, F("12.5")), lambda r: (
        r.randrange(40, 200, 8), r.choice((F("12.5"), 10, 15))))
    c, rate, n = chosen(rng, (650, 3, 4), lambda r: (
        r.randrange(250, 3000, 50), r.choice((2, 3, 4, 5, F("2.5"))),
        r.choice((3, 4, 5))))
    now = b * factor(off, False)
    total = bill * factor(charge, True)
    final = c * factor(rate, True) ** n
    need((total * 100).denominator == 1 and (now * 100).denominator == 1)
    return [
        question("below_one", "Find %s of %d." % (pct(p), a),
                 full(p * a / 100), by_multiplier(p, a)),
        question("percent_change", "A price falls from %s to %s. Find the "
                 "percentage decrease." % (gbp(b), gbp(now)), pct(off),
                 change_steps(b, now)),
        question("divide_back", "A restaurant bill is %s, including a %s "
                 "service charge. Find the bill before the charge." % (
                     gbp(total), pct(charge)), gbp(bill),
                 ["Bill × %s = %s" % (full(factor(charge, True)), full(total)),
                  "%s ÷ %s = %s" % (full(total), full(factor(charge, True)),
                                    full(bill))]),
        question("compound_balance", "%s earns %s compound interest per year "
                 "for %d years. Find the final balance." % (
                     gbp(c), pct(rate), n), penny(final),
                 ["%d × %s%s = %s…" % (
                     c, full(factor(rate, True)), raised(n),
                     full(F(int(final * 10 ** 4), 10 ** 4)))])]


def practice_reasoning(rng):
    def score(r):
        total = r.choice((20, 25, 40, 50, 60, 80))
        target = r.choice((60, 70, 75, 80, 85, 90))
        got = total * target // 100 + r.choice((-2, -1, 1, 2))
        rate = tidy(F(100 * got, total))
        need(rate != target and 0 < got < total)
        return got, total, target
    got, total, target = chosen(rng, (34, 40, 80), score)
    rate = F(100 * got, total)

    def offers(r):
        price, off = r.randrange(40, 200, 10), r.choice((10, 15, 20, 25, 30))
        cut = r.randrange(5, 50, 5)
        need(cut != F(price * off, 100) and abs(cut - F(price * off, 100)) <= 4)
        return price, cut, off
    price, cut, off = chosen(rng, (70, 15, 20), offers)
    saving = F(price * off, 100)
    size, away = chosen(rng, (30, 30), lambda r: (
        r.choice((20, 25, 30, 32, 40)), r.choice((5, 10, 15, 20, 25, 30, 40))))
    absent = F(size * away, 100)
    need(absent.denominator == 1)
    down = pick(rng, 10, (10, 20, 30, 40))
    true = pick(rng, False, (True, False))
    left = factor(down, False) ** 2
    overall = 100 - left * 100
    said = overall if true else 2 * down
    return [
        question("claim", "A pupil scores %d out of %d. Did they reach %d%%? "
                 "Explain." % (got, total, target),
                 "%s. The score is %s." % ("Yes" if rate > target else "No",
                                           pct(rate)),
                 ["%d ÷ %d = %s" % (got, total, full(rate / 100))]),
        question("discount", "Which saves more on a price of %s: %s off or %d%% "
                 "off? By how much?" % (gbp(price), gbp(cut), off),
                 "%s off, by %s" % (gbp(cut) if cut > saving else pct(off),
                                    gbp(abs(cut - saving))),
                 ["%d%% of %s is %s." % (off, gbp(price), gbp(saving))]),
        question("reverse_remaining", "%d%% of a class are absent. %d pupils "
                 "are here. How many are absent?" % (away, size - absent),
                 full(absent),
                 ["%d%% of the class is %d, so 1%% is %s." % (
                     100 - away, size - absent, full(F(size, 100))),
                  "%d%% is %s." % (away, full(absent))]),
        question("change_claim", "A price is reduced by %d%%, then by %d%% "
                 "again. A pupil says that this is the same as %s off. Is the "
                 "pupil correct? Explain." % (down, down, pct(said)),
                 "Yes" if true else "No. It is %s off." % pct(overall),
                 ["%s × %s = %s, so %s of the price is left." % (
                     full(factor(down, False)), full(factor(down, False)),
                     full(left), pct(left * 100)),
                  "100%% − %s = %s" % (pct(left * 100), pct(overall))])]


def practice_context(rng):
    town, grow = chosen(rng, (24000, F("2.5")), lambda r: (
        r.randrange(8000, 60000, 2000), r.choice((F("1.5"), F("2.5"), F("3.5"),
                                                  4, 6))))
    full_now, size = chosen(rng, (65, 240), lambda r: (
        r.choice((15, 35, 45, 55, 65, 85)), r.randrange(80, 600, 40)))
    ticket, more = chosen(rng, (80, 12), lambda r: (
        r.randrange(20, 200, 20), r.randint(3, 40)))
    car, rate = chosen(rng, (400, 15), lambda r: (
        r.randrange(200, 3000, 200), r.choice((5, 10, 15, 20, 25))))
    held = F(size * full_now, 100)
    need(held.denominator == 1)
    need((F(more * 200, ticket)).denominator == 1 and more < ticket)
    worth = car * factor(rate, False) ** 2
    need((worth * 100).denominator == 1)
    return [
        question("apply_change", "The population of a town is %d. It grows by "
                 "%s in a year. Find the new population." % (town, pct(grow)),
                 full(town * factor(grow, True)),
                 ["%d × %s = %s" % (town, full(factor(grow, True)),
                                    full(town * factor(grow, True)))]),
        question("reverse_remaining", "A tank is %d%% full and holds %d litres "
                 "of water. How much more water will fit?" % (full_now, held),
                 "%d litres" % (size - held),
                 ["%d%% is %d, so 1%% is %s." % (full_now, held,
                                                full(F(size, 100))),
                  "%d%% is still empty: %d × %s = %d" % (
                      100 - full_now, 100 - full_now, full(F(size, 100)),
                      size - held)]),
        question("percent_change", "A ticket costs £%d. Its price rises by £%d. "
                 "Find the percentage change." % (ticket, more),
                 pct(F(more * 100, ticket)) + " increase",
                 ["%d ÷ %d = %s" % (more, ticket, full(F(more, ticket)))]),
        question("repeated_change", "A bike worth £%d loses %d%% of its value "
                 "each year. Find its value after two years." % (car, rate),
                 gbp(worth), ["%d × %s² = %s" % (
                     car, full(factor(rate, False)), full(worth))])]


# ---- H. Higher connections -------------------------------------------

def direction(rate, up):
    return "%s by %s" % ("up" if up else "down", pct(rate))


def overall(first, second):
    """Two changes, each (rate, up), as one."""
    product = factor(*first) * factor(*second)
    gap = product * 100 - 100
    text = "It goes %s, then %s." % (direction(*first), direction(*second))
    return question(
        "overall_change", text,
        "%s %s" % (pct(abs(gap)), way(gap > 0)) if gap else "0%, no change",
        ["%s × %s = %s" % (full(factor(*first)), full(factor(*second)),
                           full(product))]
        + (["%s is %s of the original." % (full(product), pct(product * 100))]
           if gap else ["It is back to 100% of the original."]))


def combined(rng):
    a, b = chosen(rng, (20, 10), lambda r: r.sample((5, 10, 15, 20, 25, 30,
                                                     40), 2))
    c = pick(rng, 20, (10, 20, 30, 40, 50))
    up, down = pick(rng, (25, 20), ((25, 20), (100, 50), (60, F("37.5")),
                                    (150, 60)))
    return [overall((a, True), (b, False)), overall((b, False), (a, True)),
            overall((c, False), (c, True)), overall((up, True), (down, False))]


def working_backwards(rng):
    a, p = chosen(rng, (300, 10), lambda r: (r.randrange(100, 1100, 100),
                                             r.choice((10, 20, 30, 5))))
    b, q = chosen(rng, (500, 20), lambda r: (r.choice((250, 500, 1000, 2000)),
                                             r.choice((10, 20, 30, 40))))
    c, s = chosen(rng, (200, 10), lambda r: (r.randrange(100, 1100, 100),
                                             r.choice((5, 10, 20, 30, 15))))
    d, t = chosen(rng, (800, 20), lambda r: (r.randrange(100, 1100, 100),
                                             r.choice((5, 10, 15, 20, 30))))
    need(a != c and b != d and (p, a) != (s, c))
    grown, shrunk = a * factor(p, True) ** 2, b * factor(q, False) ** 3
    end, low = c * factor(s, True) ** 2, d * factor(t, False) ** 2

    def rate(text, start, final, share, up):
        by = factor(share, up)
        return question(
            "find_rate", text, pct(share),
            ["The multiplier squared is %s ÷ %s = %s" % (full(final), start,
                                             full(by * by)),
             "The multiplier is %s. It cannot be negative." % full(by)])
    return [
        question("repeated_back", "A sum of money rises by %d%% each year for "
                 "two years. It is now %s. Find the original amount."
                 % (p, gbp(grown)), gbp(a),
                 ["Original × %s² = %s" % (full(factor(p, True)), full(grown)),
                  "%s ÷ %s = %d" % (full(grown), full(factor(p, True) ** 2),
                                    a)]),
        question("repeated_back", "The value of a machine falls by %d%% each "
                 "year for three years. It is now worth %s. Find its original "
                 "value." % (q, gbp(shrunk)), gbp(b),
                 ["Original × %s³ = %s" % (full(factor(q, False)),
                                           full(shrunk)),
                  "%s ÷ %s = %d" % (full(shrunk),
                                    full(factor(q, False) ** 3), b)]),
        rate("%s grows to %s in two years, with the same compound interest rate "
             "each year. Find the rate." % (gbp(c), gbp(end)), c, end, s, True),
        rate("The value of a phone falls from %s to %s in two years. It falls "
             "by the same percentage each year. Find the percentage." % (
                 gbp(d), gbp(low)), d, low, t, False)]


def whole_people(adults, more, less):
    """The working for a group of adults and children. The group is the
    smallest multiple of 100 that keeps every number of people whole."""
    big, small = adults * factor(more, True), (100 - adults) * factor(
        less, False)
    times = lcm(F(big).denominator, F(small).denominator)
    everyone = 100 * times
    before = adults * times, (100 - adults) * times
    after = big * times, small * times
    total = sum(after)
    change = abs(total - everyone)
    return ["Use a group of %d people%s: %d adults and %d children." % (
                everyone, "" if times == 1 else
                ", so that every number is whole", *before),
            "%d × %s = %s and %d × %s = %s" % (
                before[0], full(factor(more, True)), full(after[0]),
                before[1], full(factor(less, False)), full(after[1])),
            "%s + %s = %s, which is %s %s than %d." % (
                full(after[0]), full(after[1]), full(total), full(change),
                "more" if total > everyone else "fewer", everyone),
            "%s ÷ %d × 100 = %s" % (full(change), everyone,
                                    full(F(change * 100, everyone)))]


def practice_higher(rng):
    a, x, y = chosen(rng, (200, 15, 20), lambda r: (
        r.randrange(100, 900, 50), r.choice((5, 10, 15, 20, 25, 30)),
        r.choice((5, 10, 15, 20, 30, 40))))
    now = a * factor(x, True) * factor(y, False)
    need(x != y and (now * 100).denominator == 1)

    def passing(r):
        rate, years = r.randint(2, 8), r.randint(3, 8)
        start = r.randrange(500, 3100, 500)
        before = start * factor(rate, True) ** (years - 1)
        after = before * factor(rate, True)
        goal = (int(before) // 50 + 1) * 50
        need(before + 2 < goal < after - 2)
        return start, rate, goal, years
    start, rate, goal, years = chosen(rng, (1000, 4, 1150, 4), passing)
    before = start * factor(rate, True) ** (years - 1)
    after = before * factor(rate, True)
    side, up = chosen(rng, (20, True), lambda r: (
        r.choice((5, 10, 20, 30, 40, 50)), r.random() < 0.6))
    area = factor(side, up) ** 2 * 100

    def group(r):
        adults = r.choice((40, 60, 70, 75, 80, 30))
        more, less = r.choice((5, 10, 15, 20, 30)), r.choice((5, 10, 15, 20))
        net = F(adults * more - (100 - adults) * less, 100)
        need((net * 10).denominator == 1 and net != 0
             and net != F(more - less, 2))
        return adults, more, less
    adults, more, less = chosen(rng, (60, 10, 5), group)
    kids = 100 - adults
    net = F(adults * more - kids * less, 100)
    return [
        question("repeated_back", "A price goes up by %d%%, then down by %d%%. "
                 "It is now %s. Find the original price." % (x, y, gbp(now)),
                 gbp(a),
                 ["%s × %s = %s" % (full(factor(x, True)),
                                    full(factor(y, False)),
                                    full(factor(x, True) * factor(y, False))),
                  "%s ÷ %s = %d" % (full(now), full(
                      factor(x, True) * factor(y, False)), a)]),
        question("first_year", "%s is invested at %d%% compound interest per "
                 "year. After how many whole years is the balance first more "
                 "than %s?" % (gbp(start), rate, gbp(goal)), "%d years" % years,
                 ["After %d years: %s" % (years - 1, penny(before)),
                  "After %d years: %s" % (years, penny(after))]),
        question("area_change", "Each side of a square %s by %d%%. Find the "
                 "percentage change in its area." % (
                     "increases" if up else "decreases", side),
                 "%s %s" % (pct(abs(area - 100)), way(up)),
                 ["%s² = %s" % (full(factor(side, up)), full(area / 100)),
                  "The area is %s of the original." % pct(area)]),
        question("weighted", "%d%% of a group are adults and the rest are "
                 "children. The number of adults rises by %d%% and the number "
                 "of children falls by %d%%. Find the overall percentage "
                 "change." % (adults, more, less),
                 "%s %s" % (pct(abs(net)), way(net > 0)),
                 whole_people(adults, more, less))]


LINKED = {simple_interest, compound}

BUILDERS = (
    one_as_percentage, which_is_the_base, percentage_change, comparing_changes,
    recover_the_whole, before_the_change, reverse_multipliers, can_we_undo_it,
    simple_interest, compound, repeated, practice_by_hand, practice_calculator,
    practice_reasoning, practice_context, combined, working_backwards,
    practice_higher)
