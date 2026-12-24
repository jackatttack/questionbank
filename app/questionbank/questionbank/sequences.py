"""Sequences v1: growing patterns, simple rules, then position and term.

Role: generate · Part of: questionbank/sequences · Pure

Stages 1 to 15, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/SEQUENCES.txt. Stages 16 to 32 are in sequences_rules.py, and
the terms, rules and working they share are in sequences_work.py. linked(seed)
holds the pattern that stages 1, 2 and 14 share, and the sequence that stages
11 and 12 share.
"""

from fractions import Fraction as F
from functools import partial
from random import Random

from . import ladder_kit
from . import sequences_plan as plan
from . import sequences_rules as rules
from .probability_work import chosen, need, pick
from .sequences_work import (
    WORDS, both, given, moves, num, picture, plus, question, rule, show,
    terms, tiles)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- A. Growing patterns and simple rules ----------------------------

def what_changes(pattern, rng):
    k, _ = pattern
    m = pick(rng, 4, range(4, 10))
    seen = tiles(k, 0, above=True)
    return [
        question("count_pieces", "How many tiles are in picture 1?", k,
                 ["One column of %d." % k], figure=seen),
        question("count_pieces", "How many tiles are in picture 3?", 3 * k,
                 ["3 × %d = %d" % (k, 3 * k)], figure=seen),
        question("draw_next", "Draw picture 4. How many tiles does it have?",
                 "4 columns of %d, so %d tiles" % (k, 4 * k),
                 ["%d + %d = %d" % (3 * k, k, 4 * k)], figure=seen,
                 worked=tiles(k, 0, (4,))),
        question("pattern_step", "How many new tiles are needed to turn "
                 "picture %d into picture %d?" % (m, m + 1), k,
                 ["Each new picture has one more column of %d." % k],
                 figure=seen)]


def what_stays(pattern, rng):
    k, f = pattern
    n = pick(rng, 5, range(5, 10))
    seen = tiles(k, f, above=True)
    counts = [k * i + f for i in (1, 2, 3)]
    alone = ("The single separate tile" if f == 1
             else "The %s separate tiles" % WORDS[f])
    return [
        question("count_pieces", "How many tiles are in each picture?",
                 show(counts, False),
                 ["Picture 3: 3 × %d + %d = %d" % (k, f, counts[2])],
                 figure=seen),
        question("pattern_step", "How many tiles are added each time?", k,
                 ["%d − %d = %d" % (counts[1], counts[0], k)], figure=seen),
        question("later_picture", "How many tiles are in picture %d?" % n,
                 k * n + f, ["%d columns of %d, and %d more." % (n, k, f),
                             "%d × %d + %d = %d" % (n, k, f, k * n + f)],
                 figure=seen),
        question("fixed_part", "Which part of the pattern never grows?",
                 alone, ["Every picture has %s below the columns."
                         % ("it" if f == 1 else "them")], figure=seen)]


def another_pattern(rng):
    n = pick(rng, 4, range(4, 13))
    seen = picture("matches", True, pictures=[1, 2, 3])
    ask = "How many matchsticks make %s?"
    return [
        question("count_pieces", ask % "one square", 4,
                 ["A square has four sides."], figure=seen),
        question("count_pieces", ask % "two squares", 7,
                 ["The second square needs 3 more: 4 + 3 = 7"], figure=seen),
        question("later_picture", ask % "a row of %d squares" % n, 3 * n + 1,
                 ["4 for the first square, then 3 for each of the other %d."
                  % (n - 1), "4 + %d × 3 = %d" % (n - 1, 3 * n + 1)],
                 figure=seen),
        question("why_growth", "Why does each extra square need only three "
                 "matchsticks?", "It shares a side with the square before.",
                 ["Keep the first upright. Every square then adds a top, a "
                  "bottom and a right side."], figure=seen,
                 worked=picture("matches", pictures=[1, 2, 3], worked=True))]


def step_steps(row, step):
    return ["%s %s = %s" % (num(row[-1]), plus(step), num(row[-1] + step))]


def onwards(first, step, say_rule=False):
    row = [first + step * i for i in range(6)]
    seen, after = (row[:4], row[4:]) if say_rule else (row[:3], row[3:5])
    result = show(after, False)
    if say_rule:
        result += "; %s" % moves(step)
    return question("next_terms", show(seen, False), result,
                    ["The step is %s − %s = %s." % (
                        num(seen[1]), num(seen[0]) if seen[0] >= 0 else
                        "(%s)" % num(seen[0]), num(step))]
                    + step_steps(seen, step))


def from_pictures(rng):
    a, b, d, e = chosen(rng, (4, 6, 3, 5), lambda r: (
        r.randint(2, 12), r.randint(2, 15), r.randint(3, 9), r.randint(4, 12)))
    need(a != b and d != e)
    rows = [onwards(a, d, True), onwards(b, d, True), onwards(b, e, True),
            onwards(b + 5 * e, -e, True)]
    rows[0]["teaching_steps"].append({
        "kind": "text", "value": "Another rule that fits every term is also "
        "correct."})
    return rows


def through_zero(rng):
    d, over, low = chosen(rng, (3, 1, 8), lambda r: (
        r.randint(3, 9), r.randint(1, 8), r.randint(5, 24)))
    need(over < d and 2 * d < low < 4 * d and (rng is None or low != 3 * d))
    return [onwards(3 * d, -d), onwards(2 * d + over, -d), onwards(-low, d),
            onwards(-low, -d)]


def gaps_to_fill(rng):
    a, d, b, e, c, g = chosen(rng, (2, 3, 2, 4, 18, 5), lambda r: (
        r.randint(1, 15), r.randint(2, 9), r.randint(1, 15), r.randint(3, 11),
        r.randint(10, 40), r.randint(3, 11)))
    need(d != e and e != g and (rng is None or b != a))

    def ask(row, blanks):
        seen = ["" if i in blanks else t for i, t in enumerate(row)]
        step = row[1] - row[0]
        if len(blanks) == 2:
            why = ["There are 3 equal steps from %s to %s." % (num(row[0]),
                                                               num(row[3])),
                   "%s − %s = %s, and %s ÷ 3 = %s" % (
                       num(row[3]), num(row[0]), num(row[3] - row[0]),
                       num(row[3] - row[0]), num(step)),
                   "So %s each time." % moves(step)]
        elif blanks == (0,):
            why = ["%s − %s = %s" % (num(row[2]), num(row[1]), num(step)),
                   "Go back one step: %s − %s = %s" % (
                       num(row[1]), num(step), num(row[0]))]
        else:
            why = ["%s − %s = %s" % (num(row[1]), num(row[0]), num(step)),
                   "%s + %s = %s" % (num(row[1]), num(step), num(row[2]))]
        return question("missing_terms", show(seen, False),
                        both([row[i] for i in blanks]), why)
    first = terms((d, a - d), 4)
    return [ask(first, (2,)), ask(first, (0,)),
            ask(terms((e, b - e), 4), (1, 2)),
            ask(terms((-g, c + g), 4), (1, 2))]


# ---- B. Different kinds of rule --------------------------------------

def which_rule(rng):
    a, b = chosen(rng, (3, 5), lambda r: (r.randint(2, 12), r.randint(3, 12)))
    need(a != b)

    def ask(row, result, step):
        return question("find_rule", show(row, False), result, [step])
    half = [F(4 * b, 2 ** i) for i in range(5)]
    rows = [
        ask([a, 2 * a, 3 * a, 4 * a], "Add %d; next is %d" % (a, 5 * a),
            "%d + %d = %d" % (4 * a, a, 5 * a)),
        ask([a, 2 * a, 4 * a, 8 * a], "Double; next is %d" % (16 * a),
            "%d × 2 = %d" % (8 * a, 16 * a)),
        ask([4 * b, 3 * b, 2 * b, b], "Subtract %d; next is 0" % b,
            "%d − %d = 0" % (b, b)),
        ask(half[:4], "Halve; next is %s" % num(half[4]),
            "%s ÷ 2 = %s" % (num(half[3]), num(half[4])))]
    rows[0]["teaching_steps"].append({
        "kind": "text", "value": "Another rule that fits every term is also "
        "correct."})
    return rows


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def special_lists(rng):
    s, c, t, p = chosen(rng, (1, 1, 1, 0), lambda r: (
        r.randint(1, 7), r.randint(1, 4), r.randint(1, 6), r.randint(0, 8)))

    def ask(kind, row, steps, worked=None):
        return question("special", show(row[:4], False),
                        "%s: %s" % (kind, show(row[4:], False)), steps,
                        worked=worked)
    n = s + 4
    m = c + 4
    k = t + 4
    triangle = [i * (i + 1) // 2 for i in range(t, t + 6)]
    primes = PRIMES[p:p + 6]
    skipped = [x for x in range(primes[3] + 1, primes[5])
               if x % 2 and x not in primes]
    return [
        ask("Square numbers", [i * i for i in range(s, s + 6)],
            ["%d × %d = %d and %d × %d = %d" % (
                n, n, n * n, n + 1, n + 1, (n + 1) ** 2)]),
        ask("Cube numbers", [i ** 3 for i in range(c, c + 6)],
            ["%d × %d × %d = %d" % (m, m, m, m ** 3),
             "%d × %d × %d = %d" % (m + 1, m + 1, m + 1, (m + 1) ** 3)]),
        ask("Triangular numbers", triangle,
            ["Each new row has one more dot: add %d, then %d." % (k, k + 1)],
            picture("dots", rows=[1, 2, 3, 4]) if t == 1 else None),
        ask("Prime numbers", list(primes),
            ["A prime has exactly two factors."]
            + (["%s not prime." % (both(skipped) + (
                " are" if len(skipped) > 1 else " is"))]
               if 0 < len(skipped) < 3 else []))]


def fib(a, b, count):
    row = [a, b]
    while len(row) < count:
        row.append(row[-1] + row[-2])
    return row


def two_previous(rng):
    u, v, a, b, c, d, e, f = chosen(
        rng, (1, 1, 2, 5, 3, 8, -1, 4), lambda r: (
            r.randint(1, 4), r.randint(1, 5), r.randint(2, 9), r.randint(3, 9),
            r.randint(2, 9), r.randint(4, 12), r.randint(-6, -1),
            r.randint(3, 9)))
    need((u, v) != (a, b) and e + f > 0)
    one, two = fib(u, v, 6), fib(a, b, 5)
    three, four = fib(c, d, 4), fib(e, f, 4)

    def forward(row, count, worked=None):
        return question(
            "add_two", show(row[:count] + ["", ""], False), both(row[count:]),
            ["%s + %s = %s" % tuple(num(t) for t in row[i:i + 3])
             for i in (count - 2, count - 1)], worked=worked)
    return [
        forward(one, 4, picture("pairs", terms=[num(t) for t in one])),
        forward(two, 3),
        question("add_two_back", show([c, "", *three[2:]], False), d,
                 ["%d + □ = %d, so subtract." % (c, three[2]),
                  "%d − %d = %d" % (three[2], c, d),
                  "Check: %d + %d = %d" % tuple(three[1:])]),
        question("add_two_back", show(["", *four[1:]], False), num(e),
                 ["□ + %d = %d, so subtract." % (f, four[2]),
                  "%d − %d = %s" % (four[2], f, num(e)),
                  "Check: %d + %d = %d" % tuple(four[1:])])]


def repeated_multiplying(rng):
    a, r3, h, b, s, c = chosen(rng, (2, 3, 5, 3, 2, 1), lambda r: (
        r.randint(1, 6), r.choice((3, 4, 5)), r.choice((3, 5, 7, 9, 11, 13)),
        r.randint(1, 7), r.choice((2, 3)), r.randint(1, 6)))
    need(rng is None or a != b)

    def ask(first, ratio, words_for):
        row = [F(first) * F(ratio) ** i for i in range(5)]
        sign = "(%s)" % num(ratio) if ratio < 0 else num(ratio)
        sums = (["%s ÷ 2 = %s" % (num(row[i]), num(row[i + 1]))
                 for i in (2, 3)] if ratio == F(1, 2) else
                ["%s × %s = %s" % (num(row[i]), sign, num(row[i + 1]))
                 for i in (2, 3)])
        return question("multiply", [show(row[:3]), words_for],
                        show(row[3:], False), sums)
    return [ask(a, r3, "Multiply by %d each time." % r3),
            ask(16 * h, F(1, 2), "Halve each time."),
            ask(b, -s, "Multiply by −%d each time." % s),
            ask(4 * c, F(3, 2), "Multiply by 1.5 each time.")]


# ---- C. Position and term --------------------------------------------

def position_or_value(numbers, rng):
    a, d = numbers
    row = terms((d, a - d), 4)
    p, q = chosen(rng, (3, 4), lambda r: r.sample((2, 3, 4), 2))
    far = row[1]
    chart = picture("table", True, rows=[
        ["Position", "1", "2", "3", "4", "…"],
        ["Term"] + [num(t) for t in row] + ["…"]])
    value = a + (far - 1) * d
    return [
        question("term_at", "What is the term at position %d?" % p, row[p - 1],
                 ["Look below position %d." % p], figure=chart),
        question("position_of", "What is the position of the term %d?"
                 % row[q - 1], q, ["Look above the term %d." % row[q - 1]],
                 figure=chart),
        question("position_or_term", "Is %d a position, a term, or both? "
                 "Explain." % far, "Both",
                 ["%d is the term at position 2." % far,
                  "The sequence never ends, so it has a position %d too."
                  % far], figure=chart),
        question("term_at", "What is the term at position %d?" % far, value,
                 ["From position 1 there are %d steps of %d." % (far - 1, d),
                  "%d + %d × %d = %d" % (a, far - 1, d, value)],
                 figure=chart)]


def two_instructions(numbers, rng):
    a, d = numbers
    n = pick(rng, 20, (10, 12, 15, 20, 25, 30, 40, 50))
    direct = rule(d, a - d)

    def use(at):
        return ["%d × %d %s = %d" % (d, at, plus(a - d), d * at + a - d)]
    return [
        question("first_terms", ["Start at %d and add %d each time." % (a, d),
                                 "Write the first five terms."],
                 show(terms((d, a - d), 5), False),
                 ["Term 1 is %d. Then add %d four times." % (a, d)]),
        question("substitute", "Work out %s when n = 5." % direct,
                 4 * d + a, use(5)),
        question("substitute", "Work out %s when n = %d." % (direct, n),
                 d * n + a - d, use(n)),
        question("why_offset",
                 ["%s is arithmetic." % show(terms((d, a - d), 4)),
                  "Why is %d + %dn not its nth term?" % (a, d)],
                 "When n = 1 it gives %d, not %d." % (a + d, a),
                 ["It has already added %d once at term 1." % d,
                  "Term n is only n − 1 steps after term 1."])]


def using_a_rule(rng):
    d, up, down = chosen(rng, (3, 2, 2), lambda r: (
        r.randint(3, 9), r.randint(1, 8), r.randint(1, 8)))
    need(down < d)

    def ask(step, extra):
        row = terms((step, extra), 4)
        first = "Term 1 is "
        if step > 0:
            first += "%d × 1%s = %d" % (step, " " + plus(extra) if extra
                                       else "", row[0])
        else:
            first += "%d − %d × 1 = %d" % (extra, -step, row[0])
        return question("first_terms", rule(step, extra), show(row, False),
                        [first + ".", "Then use n = 2, n = 3 and n = 4."])
    return [ask(d, 0), ask(d, up), ask(d, -down), ask(-d, 4 * d)]


def the_extra_piece(pattern, rng):
    k, f = pattern
    n = pick(rng, 10, (10, 12, 15, 20, 25, 30, 40, 50))
    m, g = chosen(rng, (4, 2), lambda r: (r.randint(3, 9), r.randint(2, 6)))
    need(m != k and g != f)
    seen = tiles(k, f, above=True)
    return [
        question("pattern_part", "How many tiles are in the columns of "
                 "picture %d?" % n, n * k,
                 ["%d columns of %d: %d × %d = %d" % (n, k, n, k, n * k)],
                 figure=seen),
        question("pattern_part", "How many tiles are in picture %d "
                 "altogether?" % n, n * k + f,
                 ["%d + %d = %d" % (n * k, f, n * k + f)], figure=seen),
        question("pattern_rule", "Write a rule for the number of tiles in "
                 "picture n.", rule(k, f),
                 ["n columns of %d make %dn." % (k, k),
                  "The separate %s %s." % (
                      "tile adds" if f == 1 else "tiles add", num(f))],
                 figure=seen),
        question("pattern_rule", "In a new pattern, picture n has n columns "
                 "of %d tiles and %s separate tiles. Write a rule for the "
                 "number of tiles." % (m, WORDS[g]), rule(m, g),
                 ["n columns of %d make %dn, and %d more." % (m, m, g)])]


def with_multiples(rng):
    d, c = chosen(rng, (5, 2), lambda r: (r.randint(3, 12), r.randint(1, 9)))
    need(c < d)
    row = terms((d, c), 4)
    seen = given(show(row))
    times = terms((d, 0), 4)
    return [
        question("difference", "What is the common difference?", d,
                 ["%d − %d = %d" % (row[1], row[0], d)], figure=seen),
        question("multiples", "Write the first four multiples of the common "
                 "difference.", show(times, False), figure=seen),
        question("offset", "What do you add to each multiple to get the "
                 "sequence?", c, ["%d − %d = %d" % (row[0], d, c)],
                 figure=seen, worked=picture("table", rows=[
                     ["Position"] + ["1", "2", "3", "4"],
                     ["%dn" % d] + [num(t) for t in times],
                     ["Term"] + [num(t) for t in row]])),
        question("nth_term", "Find the nth term of the sequence.", rule(d, c),
                 ["Multiples of %d are %dn." % (d, d),
                  "Check: when n = 4, %s = %d." % (rule(d, c), row[3])],
                 figure=seen)]


# ---- The ladder ------------------------------------------------------

def linked(seed):
    """(tiles in a column, separate tiles) and (first term, step)."""
    if seed == 0:
        return (3, 1), (4, 3)
    rng = Random("sequences.linked.%d" % seed)
    while True:
        pattern = rng.randint(2, 5), rng.randint(1, 2)
        first, step = rng.randint(1, 9), rng.randint(2, 8)
        # Term 2 is later used as a position, so it is past the table.
        if first != step and first + step > 4:
            return pattern, (first, step)


def sections(seed):
    pattern, numbers = linked(seed)
    builders = (
        partial(what_changes, pattern), partial(what_stays, pattern),
        another_pattern, from_pictures, through_zero, gaps_to_fill,
        which_rule, special_lists, two_previous, repeated_multiplying,
        partial(position_or_value, numbers), partial(two_instructions, numbers),
        using_a_rule, partial(the_extra_piece, pattern), with_multiples,
        *rules.BUILDERS)
    yield from ladder_kit.vary("sequences", builders, plan.STAGES, seed,
                               plan.expected_form)
