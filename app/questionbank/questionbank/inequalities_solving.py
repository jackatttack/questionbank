"""Inequalities v1: negative coefficients, both sides, and decisions.

Role: generate · Part of: questionbank/inequalities · Pure

Stages 15 to 23 of docs/INEQUALITIES.txt, up to the end of Foundation. Each
builder chooses the boundary first. Whole-number answers are checked against
the next integer, so rounding is never the method.
"""

from fractions import Fraction as F
from math import ceil, floor

from .inequalities_work import (
    FLIP, ans, answer, between, drawn, holds, integers, lin, num, question,
    ray, solve)
from .percentages_work import gbp
from .probability_work import chosen, name, need


# ---- D. Negative multipliers -----------------------------------------

def tried(a, b, sign, c, value):
    """x = −3 gives 9 < 12, which is true."""
    left = a * value + b
    return "x = %s gives %s %s %s, which is %s." % (
        num(value), num(left), sign, num(c),
        "true" if holds(left, sign, c) else "false")


def falling(code, a, b, sign, c, check=False):
    way, end, lines = solve(a, b, sign, c)
    if check:
        lines += [tried(a, b, sign, c, end + 1), tried(a, b, sign, c, end - 1)]
    return question(code, "%s %s %s" % (lin(a, b, True), sign, num(c)),
                    answer(way, end), lines)


def negative_step(rng):
    k, m, n, j = chosen(rng, (4, 3, 4, 5), lambda r: (
        r.randint(2, 12), r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)))
    need(n != m and j != k)
    return [falling("negative_step", -1, 0, "<", k),
            falling("negative_step", -m, 0, "<", m * k, True),
            falling("negative_step", -m, 0, "≤", m * k),
            falling("negative_step", -n, 0, "≥", -n * j)]


def negative_two_step(rng):
    a, m, k, b, n, j, c, p, t = chosen(
        rng, (10, 2, 3, 3, 5, 3, 4, 3, 8), lambda r: (
            r.randint(5, 25), r.randint(2, 6), r.randint(2, 8),
            r.randint(1, 12), r.randint(2, 7), r.randint(1, 8),
            r.randint(1, 12), r.choice((3, 4, 5, 6, 7)), r.randint(4, 30)))
    need(a > m * k and t % p and n != m)
    rows = [falling("negative_two_step", -m, a, ">", a - m * k),
            falling("negative_two_step", -m, a, "≥", a - m * k),
            falling("negative_two_step", -n, b, "<", b + n * j),
            falling("negative_two_step", -p, c, "≤", c - t)]
    rows[0]["teaching_steps"].append({"kind": "text", "value": (
        "Or add %s to both sides first: %d > %s, so %d > x." % (
            lin(m), a, lin(m, a - m * k), k))})
    return rows


def where_it_changed(rng):
    m, k, a, c, b, d, n, j = chosen(
        rng, (2, 4, 7, 2, 5, 2, 3, 3), lambda r: (
            r.randint(2, 9), r.randint(2, 9), r.randint(3, 15),
            r.randint(1, 9), r.randint(4, 15), r.randint(1, 9),
            r.randint(2, 9), r.randint(2, 9)))
    need(c < a and d < b and (rng is None or m != n))

    def ask(shown, step, right, result, why):
        return question("first_step", [shown, "First step: " + step],
                        "%s. %s" % ("Correct" if right else "Wrong", result),
                        why)
    rows = [
        ask("−%dx < %d" % (m, m * k), "x < %s" % num(-k), False,
            "x > %s" % num(-k),
            ["Dividing by −%d reverses the sign." % m]),
        ask("x − %d < %s" % (a, num(-c)), "x > %d" % (a - c), False,
            "x < %d" % (a - c),
            ["Adding %d to both sides does not reverse the sign." % a]),
        ask("%d − x ≤ %d" % (b, d), "%d ≤ %d + x" % (b, d), True,
            "x ≥ %d" % (b - d),
            ["Adding x to both sides keeps the sign.",
             "Subtract %d: %d ≤ x" % (d, b - d)]),
        ask("−%dx ≥ −%d" % (n, n * j), "x ≤ %d" % j, True, "x ≤ %d" % j,
            ["Dividing by −%d reverses the sign, and it has." % n])]
    if rng is not None:
        rng.shuffle(rows)
    return rows


# ---- E. Longer inequalities and decisions ----------------------------

def two_sided(a, b, sign, c, d, shown=None, before=(), code="both_sides"):
    """ax + b against cx + d, collecting x where it stays positive."""
    lines = list(before)
    if a > c:
        lines.append("Subtract %s: %s %s %s" % (lin(c), lin(a - c, b), sign,
                                               num(d)) if c > 0 else
                     "Add %s: %s %s %s" % (lin(-c), lin(a - c, b), sign,
                                           num(d)))
        way, end, more = solve(a - c, b, sign, d)
        lines += more
    else:
        lines.append("Subtract %s: %s %s %s" % (lin(a), num(b), sign,
                                               lin(c - a, d)))
        if d:
            lines.append("%s: %s %s %s" % (
                "Subtract %s" % num(d) if d > 0 else "Add %s" % num(-d),
                num(b - d), sign, lin(c - a)))
        way, end = FLIP[sign], F(b - d, c - a)
        lines.append("Divide by %d: %s %s x" % (c - a, ans(end), sign))
    return question(code, shown or "%s %s %s" % (lin(a, b), sign, lin(c, d)),
                    answer(way, end), lines)


def both_sides(rng):
    a, c, k, p, q, b, j, u, v, e, t = chosen(
        rng, (5, 2, 4, 7, 3, 2, 3, 2, 5, 7, 8), lambda r: (
            r.randint(3, 9), r.randint(2, 7), r.randint(2, 9),
            r.randint(4, 9), r.randint(2, 7), r.randint(1, 9),
            r.randint(2, 7), r.randint(1, 5), r.randint(4, 9),
            r.randint(1, 12), r.randint(2, 25)))
    need(a > c and p > q and v > u and t % (v - u) and t > e)
    return [two_sided(a, 0, "<", c, (a - c) * k),
            two_sided(c, (a - c) * k, ">", a, 0),
            two_sided(p, -b, "≥", q, (p - q) * j - b),
            two_sided(u, e, "≤", v, e - t)]


def times(m, a, b):
    """m(ax + b)."""
    return "%d(%s)" % (m, lin(a, b))


def brackets(rng):
    m, a, k, p, b, j, c, n, d, h, u, v, f, g, i = chosen(
        rng, (2, 3, 4, 3, 2, 5, 4, 2, 1, -3, 3, 4, 1, 2, 5), lambda r: (
            r.randint(2, 6), r.randint(1, 7), r.randint(2, 7),
            r.randint(2, 6), r.randint(1, 6), r.randint(2, 8),
            r.randint(3, 15), r.randint(2, 5), r.randint(1, 5),
            r.randint(-7, -2), r.randint(3, 5), r.randint(2, 6),
            r.randint(1, 5), r.randint(1, 6), r.randint(2, 8)))
    # 2(3x − 1) ≤ 4(x + 2): the first multiplier is fixed at 2.
    need(2 * u > v)
    right = 2 * (u * i - f) - v * i          # v × g must make this
    if rng is not None:
        need(right % v == 0 and 0 < right // v <= 9)
        g = right // v
    need(v * g == right)
    level = c - n * (h + d)
    add = (p - 1) * j - p * b
    need(add)
    opened = "Expand: %s %s %s"
    first = solve(m, m * a, "<", m * (k + a))
    third = solve(-n, c - n * d, ">", level)
    return [
        question("brackets", "%s < %d" % (times(m, 1, a), m * (k + a)),
                 answer(*first[:2]),
                 [opened % (lin(m, m * a), "<", m * (k + a))] + first[2]),
        two_sided(p, -p * b, "≥", 1, add,
                  "%s ≥ %s" % (times(p, 1, -b), lin(1, add)),
                  [opened % (lin(p, -p * b), "≥", lin(1, add))], "brackets"),
        question("brackets", "%d − %s > %s" % (c, times(n, 1, d), num(level)),
                 answer(*third[:2]),
                 ["Expand: %d − %s − %d > %s" % (c, lin(n), n * d,
                                                 num(level)),
                  "Simplify: %s > %s" % (lin(-n, c - n * d, True),
                                         num(level))] + third[2]),
        two_sided(2 * u, -2 * f, "≤", v, v * g,
                  "%s ≤ %s" % (times(2, u, -f), times(v, 1, g)),
                  [opened % (lin(2 * u, -2 * f), "≤", lin(v, v * g))],
                  "brackets")]


def limit(largest, a, b, sign, c, first=False):
    """The integer nearest the boundary that works, and the one that fails."""
    way, end, lines = solve(a, b, sign, c)
    if largest:
        n = floor(end) if way == "≤" or end.denominator != 1 else end - 1
        other = n + 1
    else:
        n = ceil(end) if way == "≥" or end.denominator != 1 else end + 1
        other = n - 1
    at = lambda x: "%s %s %s" % (num(a * x + b), sign, num(c))
    lines.append("x = %s gives %s, which is true." % (num(n), at(n)))
    lines.append("x = %s gives %s, which is false." % (num(other), at(other)))
    return question("integer_limit", "Find the %s integer x that satisfies "
                    "%s %s %s." % ("largest" if largest else "smallest",
                                   lin(a, b, first), sign, num(c)), num(n),
                    lines)


def whole_answer(rng):
    m, k, n, t, a, p = chosen(rng, (3, 5, 2, 7, 5, 2), lambda r: (
        r.randint(2, 9), r.randint(2, 12), r.randint(2, 6), r.randint(5, 30),
        r.randint(5, 30), r.randint(2, 6)))
    need(t % n and a % p and a > p)
    return [limit(True, m, 0, "<", m * k), limit(True, m, 0, "≤", m * k),
            limit(False, n, 0, ">", -t), limit(False, -p, a, "<", 0, True)]


def spending(fixed, each, budget, sign, unit=gbp):
    """Worked lines for fixed + each × n against a budget."""
    end = F(budget - fixed) / each
    most = sign in "<≤"
    if most:
        n = floor(end) if sign == "≤" or end.denominator != 1 else end - 1
        other = n + 1
    else:
        n = ceil(end)
        other = n - 1
    model = "%s + %sn %s %s" % (num(fixed), num(each), sign, num(budget))
    lines = ["Subtract %s: %sn %s %s" % (num(fixed), num(each), sign,
                                         num(budget - fixed)),
             "Divide by %s: n %s %s" % (num(each), sign, ans(end)),
             "n = %d gives %s. n = %d gives %s, which is %s %s." % (
                 n, unit(fixed + each * n), other, unit(fixed + each * other),
                 {"<": "not less than", "≤": "more than",
                  "≥": "less than"}[sign], unit(budget))]
    return model, int(n), lines


def decisions(rng):
    entry, game, k = chosen(rng, (5, 3, 5), lambda r: (
        r.randint(3, 12), r.randint(2, 6), r.randint(4, 9)))
    who = name(rng, "Mia")
    load, worker, box = chosen(rng, (500, 75, 30), lambda r: (
        r.randrange(300, 901, 50), r.randint(60, 95),
        r.choice((15, 20, 25, 30, 35, 40, 45))))
    have, ticket, goal = chosen(rng, (42, 8, 100), lambda r: (
        r.randint(20, 90), r.randint(3, 12), r.randrange(100, 401, 50)))
    need((load - worker) % box and (goal - have) % ticket)
    budget = entry + game * k
    fair = "Entry to a fair costs £%d. Each game costs £%d." % (entry, game)
    kilos = lambda v: "%s kg" % num(v)

    def ask(prompt, args, thing, unit=gbp):
        model, n, lines = spending(*args, unit=unit)
        return question("decision", prompt, "%s, so %d %s" % (model, n, thing),
                        lines)
    return [
        ask([fair, "%s can spend at most £%d. What is the greatest number of "
             "games, n, that %s can play?" % (who, budget, who)],
            (entry, game, budget, "≤"), "games"),
        ask([fair, "%s must spend less than £%d. What is the greatest number "
             "of games, n, that %s can play?" % (who, budget, who)],
            (entry, game, budget, "<"), "games"),
        ask("A lift can carry at most %d kg. A worker who weighs %d kg takes n "
            "boxes, each weighing %d kg. What is the greatest number of boxes?"
            % (load, worker, box), (worker, box, load, "≤"), "boxes", kilos),
        ask("A club has £%d and gets £%d for each ticket it sells. It needs at "
            "least £%d. What is the least number of tickets, n, it must sell?"
            % (have, ticket, goal), (have, ticket, goal, "≥"), "tickets")]


# ---- F. Independent practice -----------------------------------------

def practice_one(rng):
    a, m, b, k, low, high, c, n, j = chosen(
        rng, (-2, 4, 1, 3, -3, 1, 9, 3, 5), lambda r: (
            r.randint(-4, 4), r.randint(2, 9), r.randint(1, 9),
            r.randint(2, 9), -r.randint(2, 7), r.randint(0, 4),
            r.randint(5, 20), r.randint(2, 6), r.randint(2, 9)))
    case = low, False, high, True
    way, end, lines = solve(m, -b, "<", m * k - b)
    last = falling("negative_two_step", -n, c, "≤", c - n * j)
    last["prompt"] = ["Solve %s." % last["prompt"][0]]
    return [
        drawn("draw_ray", "Show x ≥ %s on the number line." % num(a),
              ray("≥", a)),
        question("two_step", "Solve %s < %s." % (lin(m, -b), num(m * k - b)),
                 answer(way, end), lines),
        question("list_integers", "List all the integers that satisfy %s."
                 % between(*case),
                 ", ".join(num(n) for n in integers(*case)),
                 ["%s is not included and %s is included." % (num(low),
                                                              num(high))]),
        last]


def practice_two(rng):
    a, m, b, c, k = chosen(rng, (8, 5, 1, 2, 3), lambda r: (
        r.randint(-15, 15), r.randint(3, 7), r.randint(1, 5),
        r.randint(1, 5), r.randint(2, 8)))
    n, top, claim = chosen(rng, (2, 6, 2), lambda r: (
        r.randint(2, 7), r.randint(8, 50), r.randint(1, 12)))
    fixed, each, money = chosen(rng, (12, F(9, 2), 50), lambda r: (
        r.randint(5, 30), F(r.choice((5, 7, 9, 11, 13, 15)), 2),
        r.randrange(50, 121, 10)))
    need(m > c and a)
    best = ceil(F(top, n)) - 1
    need(claim in (best, best + 1, best - 1) and claim > 0)
    need((money - fixed) / each % 1)
    level = (m - c) * k - m * b
    need(level)
    middle = two_sided(m, -m * b, ">", c, level,
                       "Solve %s > %s." % (times(m, 1, -b), lin(c, level)),
                       ["Expand: %s > %s" % (lin(m, -m * b), lin(c, level))],
                       "brackets")
    tests = ["%d × %d = %d, and %d < %d is %s." % (
        n, x, n * x, n * x, top, "true" if n * x < top else "false")
        for x in (claim, claim + 1)]
    model, most, lines = spending(fixed, each, money, "≤")
    return [
        question("turn_round", "Write %s ≥ x with x first." % num(a),
                 "x ≤ %s" % num(a), ["x is less than or equal to %s."
                                     % num(a)]),
        middle,
        question("integer_claim", "Is %d the largest integer that satisfies "
                 "%s < %d? Explain." % (claim, lin(n), top),
                 "Yes" if claim == best else "No",
                 tests if claim == best else tests[:1] + [
                     "The largest is %d." % best] if claim > best else
                 tests + ["The largest is %d." % best]),
        question("decision", "A party costs £%d plus %s for each visitor. "
                 "There is £%d to spend. What is the greatest number of "
                 "visitors, n?" % (fixed, gbp(each), money),
                 "%d visitors" % most, [model] + lines)]


BUILDERS = (
    negative_step, negative_two_step, where_it_changed, both_sides, brackets,
    whole_answer, decisions, practice_one, practice_two)
