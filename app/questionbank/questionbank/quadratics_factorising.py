"""Quadratic factorisation v1: all 30 stages (blocks A-F).

Role: generate · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_FACTORISING.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose.

Examples that several stages return to come from linked(seed):
    constant, middle   stages 5-8, then 29-30 (the family's shared case)
    wide               stages 5 and 9-11, and the last question of 7 and 8
    positive           stage 21, with its signs changed in stage 22
    two, four          stages 19 and 20, then 25 and 27
    signed             stage 24 Q2, then an attempt at it in stage 25

Public figures use kind "expansion_grid": rows and columns hold the four
bracket terms, cells holds products (None is a blank) and focus lists the
cells to look at. The key's graph has kind "quadratic_graph".
"""

from functools import partial
from math import gcd
from random import Random

from . import ladder_kit
from . import quadratic_search as search
from . import quadratics_factorising_plan as plan
from .expanding_questions import maths, words
from .expansion import linear, polynomial, terms
from .factors_model import factor_pairs


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

THREE_PAIRS = (12, 18, 20, 28, 32, 44, 45, 50)
FOUR_PAIRS = (24, 30, 40, 42, 54, 56)
SQUARES = (36, 64, 100)                    # end with a repeated pair
ATTEMPT_PRODUCTS = (24, 30, 36, 40, 42, 48, 54, 56, 60)

# Stage 20: 6x² and 3 come from primes (3, 2). In every case here two of
# the four arrangements give the same middle coefficient.
FOUR_ARRANGEMENTS = ((3, 2), (2, 3), (5, 2), (2, 5), (3, 5), (5, 3),
                     (2, 7), (3, 7))

SET_A_LINK = {
    "constant": 12,
    "middle": 9,
    "wide": 24,
    "positive": ((2, 1, 1, 4), (3, 1, 1, 4), (5, 3, 1, 2), (3, 1, 2, 5)),
    "two": (2, 1, 1, 3),
    "four": (2, 3, 3, 1),
    "signed": (3, 2, 1, -4),
}


# ---- Small shared pieces ---------------------------------------------

def need(condition):
    """An unlucky draw: the caller or ladder_kit retries."""
    if not condition:
        raise ValueError("redraw")


def chosen(rng, authored, make, tries=300):
    """Set A's authored value, or a fresh one drawn by make(rng)."""
    if rng is None:
        return authored
    for _ in range(tries):
        try:
            return make(rng)
        except ValueError:
            continue
    raise ValueError("redraw")


def two(low, high):
    """A maker for two different whole numbers, smaller first."""
    return lambda r: tuple(sorted(r.sample(range(low, high + 1), 2)))


def question(code, prompt, result, steps, figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": lines[-1],
        "prompt": lines,
        "result": str(result),
        "teaching_steps": list(steps),
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def joined(pair):
    return "%d and %d" % tuple(pair)


def pair_list(pairs):
    return ", ".join("%d × %d" % pair for pair in pairs)


def leading_text(pair):
    return " and ".join(terms([(n, "x")]) for n in pair)


def leading_list(number):
    return "; ".join(leading_text(pair) for pair in factor_pairs(number))


def primitive(product):
    """Neither bracket hides a common factor."""
    a, b, c, d = product
    return gcd(a, b) == 1 and gcd(c, d) == 1


def swapped_signs(product):
    a, b, c, d = product
    return a, -b, c, -d


def grid(product, shown=(), focus=()):
    """A four-cell expansion with only the listed products filled in."""
    a, b, c, d = product
    full = [[terms([(a * c, "x²")]), terms([(a * d, "x")])],
            [terms([(b * c, "x")]), str(b * d)]]
    return {
        "kind": "expansion_grid",
        "rows": [terms([(a, "x")]), str(b)],
        "columns": [terms([(c, "x")]), str(d)],
        "cells": [[full[i][j] if (i, j) in shown else None for j in (0, 1)]
                  for i in (0, 1)],
        "focus": [list(cell) for cell in focus],
    }


ALL_CELLS = ((0, 0), (0, 1), (1, 0), (1, 1))
CROSS_CELLS = ((0, 1), (1, 0))


# ---- Worked reasoning ------------------------------------------------

def monic_steps(product):
    """Choose the pair by its sum, then check the middle term."""
    _, b, _, d = product
    return [words("Product %d, sum %d: use %d and %d." % (b * d, b + d, b, d)),
            maths(search.cross_text(product))]


def search_steps(product, alternative=False):
    """Inventory the pieces and check the arrangement that works."""
    a, b, c, d = product
    lead, middle, constant = search.expand(product)
    steps = [words("Front terms: %s." % leading_list(lead)),
             words("Number pairs, ignoring signs: %s."
                   % pair_list(factor_pairs(abs(constant))))]
    if alternative:
        sign = 1 if middle > 0 else -1
        other = next(p for p in search.arrangements(lead, constant, sign)
                     if search.expand(p)[1] != middle)
        steps.append(words("Try %s. The middle coefficient is %d, so keep looking."
                           % (search.bracket_text(other), search.expand(other)[1])))
    steps.append(words("Check %s:" % search.bracket_text(product)))
    steps.append(maths(search.cross_text(product)))
    return steps


def factorise(code, product, steps, scale=1, ask="Factorise"):
    return question(code, [ask, search.quadratic_text(product, scale)],
                    search.bracket_text(product, scale), steps)


def monic(code, product, ask="Factorise"):
    return factorise(code, product, monic_steps(product), ask=ask)


def middle_question(code, product, figure=None, worked=None):
    return question(code,
                    ["Find the coefficient of x when this is expanded.",
                     search.bracket_text(product)],
                    search.expand(product)[1],
                    [maths(search.cross_text(product))], figure, worked)


# ---- Examples shared between stages ----------------------------------

def make_positive(leads, highest):
    def make(r):
        a, c = r.choice(leads)
        product = (a, r.randint(1, highest), c, r.randint(1, highest))
        need(primitive(product) and product[1] != product[3])
        need(search.expand(product)[2] <= 40)
        return product
    return make


def make_signed(leads, highest):
    def make(r):
        a, c = r.choice(leads)
        sign = r.choice((-1, 1))
        product = (a, sign * r.randint(1, highest),
                   c, -sign * r.randint(1, highest))
        lead, middle, constant = search.expand(product)
        need(primitive(product) and middle != 0 and abs(constant) <= 40)
        return product
    return make


def make_two_arrangements(r):
    lead = r.choice((2, 3, 5))
    number = r.choice([n for n in (3, 5, 7, 11) if n != lead])
    return r.choice(((lead, 1, 1, number), (lead, number, 1, 1)))


def make_four_arrangements(r):
    p, q = r.choice(FOUR_ARRANGEMENTS)
    return (q, p, p, 1)


def linked(seed):
    """Everything a later stage returns to, drawn once per seed."""
    if seed == 0:
        return dict(SET_A_LINK)
    rng = Random("quadratics.factorising.linked.%d" % seed)
    constant, middle = search.shared_case(seed)

    def fresh_positive():
        rows = [chosen(rng, None, make_positive(leads, 7))
                for leads in (((2, 1),), ((3, 1),), ((5, 1), (7, 1)),
                              ((3, 2), (5, 2), (4, 2), (5, 3)))]
        need(len({search.expand(p) for p in rows}) == 4)
        return tuple(rows)

    return {
        "constant": constant,
        "middle": middle,
        "wide": rng.choice(FOUR_PAIRS),
        "positive": chosen(rng, None, lambda r: fresh_positive()),
        "two": make_two_arrangements(rng),
        "four": make_four_arrangements(rng),
        "signed": chosen(rng, None, make_signed(((3, 1), (5, 1)), 7)),
    }


# ---- Block A: understanding the pieces -------------------------------

def s01_three_terms(rng):
    b, d = chosen(rng, (2, 5), two(2, 9))
    product = (1, b, 1, d)
    brackets = search.bracket_text(product)
    code = "factor_search.products"
    full = grid(product, ALL_CELLS)
    middle = "%s = %s" % (terms([(d, "x"), (b, "x")]), terms([(b + d, "x")]))
    return [
        question(code, ["Look at %s." % brackets, "Multiply the two x terms."],
                 "x²", [maths("x × x = x²")],
                 grid(product, (), ((0, 0),)),
                 grid(product, ((0, 0),), ((0, 0),))),
        question(code, ["Look at %s." % brackets, "Multiply the two number terms."],
                 b * d, [maths("%d × %d = %d" % (b, d, b * d))],
                 grid(product, (), ((1, 1),)),
                 grid(product, ((1, 1),), ((1, 1),))),
        question(code, ["Look at %s." % brackets,
                        "Find the other two products, then add them together."],
                 middle, [maths("x × %d = %dx" % (d, d)),
                          maths("%d × x = %dx" % (b, b))],
                 grid(product, (), CROSS_CELLS),
                 grid(product, CROSS_CELLS, CROSS_CELLS)),
        question(code, ["Expand and simplify", brackets],
                 search.quadratic_text(product),
                 [maths("x² + %s + %d" % (terms([(d, "x"), (b, "x")]), b * d))],
                 worked=full),
    ]


def s02_middle_terms(rng):
    b, d = chosen(rng, (3, 8), two(2, 12))
    need(b + d <= 20)
    products = [(1, b, 1, d), (1, -b, 1, -d), (1, b, 1, -d), (1, -b, 1, d)]
    return [middle_question("factor_search.middle", p) for p in products]


def s03_constant(rng):
    b, d = chosen(rng, (4, 7), two(2, 10))
    rows = [question("factor_search.constant",
                     ["Find the constant when this is expanded.",
                      search.bracket_text(p)],
                     p[1] * p[3],
                     [words("Multiply only the two numbers, with their signs."),
                      words("%d multiplied by %d is %d." % (p[1], p[3], p[1] * p[3]))])
            for p in ((1, b, 1, d), (1, -b, 1, -d), (1, b, 1, -d))]
    rows.append(question(
        "factor_search.explain",
        ["A student says that a positive constant proves both numbers in the "
         "brackets are positive.", "Give an example to show this is not true."],
        "For example, %s has constant %d, but both numbers are negative."
        % (search.bracket_text((1, -b, 1, -d)), b * d),
        [words("Two negative numbers also have a positive product.")]))
    return rows


def s04_signs(rng):
    a, b = chosen(rng, (4, 5), two(2, 9))
    c, d = chosen(rng, (4, 7), two(2, 10))
    need((a, b) != (c, d))
    ask = ("What signs do the two numbers in the brackets need? If the signs "
           "are different, which number is further from zero?")
    cases = (
        ((1, a, 1, b), "Both positive.",
         "The product is positive, so the signs match. The sum is positive."),
        ((1, -a, 1, -b), "Both negative.",
         "The product is positive, so the signs match. The sum is negative."),
        ((1, -c, 1, d),
         "Different signs. The positive number is further from zero.",
         "The product is negative, so the signs differ. The sum is positive."),
        ((1, c, 1, -d),
         "Different signs. The negative number is further from zero.",
         "The product is negative, so the signs differ. The sum is negative."),
    )
    return [question("factor_search.signs", [ask, search.quadratic_text(p)],
                     answer, [words(reason)])
            for p, answer, reason in cases]


def s05_available_pieces(rng, link):
    first, wide = link["constant"], link["wide"]
    second = chosen(rng, 18, lambda r: r.choice(THREE_PAIRS))
    square = chosen(rng, 36, lambda r: r.choice(SQUARES))
    need(second != first)
    rows = []
    for n in (first, second, wide, square):
        pairs = factor_pairs(n)
        last = pairs[-1]
        stop = ("The pairs meet at %d × %d, so stop." % last if last[0] == last[1]
                else "The next factor is %d, which is already in the list, so stop."
                % last[1])
        rows.append(question("factor_search.pairs",
                             ["List every positive factor pair of %d." % n],
                             pair_list(pairs), [words(stop)]))
    return rows


# ---- Block B: searching monic quadratics -----------------------------

def supplied(n):
    return "The factor pairs of %d are %s." % (n, pair_list(factor_pairs(n)))


def s06_right_sum(rng, link):
    n = link["constant"]
    pairs = factor_pairs(n)
    sums = [words("%d + %d = %d" % (a, b, a + b)) for a, b in pairs]
    rows = [question("factor_search.pairs",
                     [supplied(n), "Which pair has a sum of %d?" % sum(pair)],
                     joined(pair), [words("%d + %d = %d" % (pair + (sum(pair),)))])
            for pair in pairs]
    rows.append(question(
        "factor_search.explain",
        [supplied(n), "Which pair has the smallest sum? What do you notice about "
         "the two numbers?"],
        "%s. They are the closest together." % joined(pairs[-1]), sums))
    return rows


def s07_building(rng, link):
    products = [(1, a, 1, b) for a, b in factor_pairs(link["constant"])]
    products.append((1,) + factor_pairs(link["wide"])[2][:1] + (1,)
                    + factor_pairs(link["wide"])[2][1:])
    return [monic("factor_monic.positive", p) for p in products]


def s08_both_negative(rng, link):
    rows = [monic("factor_monic.negative_middle", (1, -a, 1, -b))
            for a, b in factor_pairs(link["constant"])]
    a, b = factor_pairs(link["wide"])[2]
    wrong, right = (1, a, 1, b), (1, -a, 1, -b)
    rows.append(question(
        "factor_monic.error",
        ["A student writes",
         "%s = %s" % (search.quadratic_text(right), search.bracket_text(wrong)),
         "Which coefficient do the brackets get wrong? Correct the factorisation."],
        "The coefficient of x is %d instead of %d. It should be %s."
        % (a + b, -a - b, search.bracket_text(right)),
        [maths(search.cross_text(right)),
         words("The constant is still %d. Only the signs need to change." % (a * b))]))
    return rows


def s09_right_difference(rng, link):
    n = link["wide"]
    rows = []
    for i, (a, b) in enumerate(factor_pairs(n)):
        ask = "Which pair has a difference of %d?" % (b - a)
        answer = joined((a, b))
        code = "factor_search.pairs"
        if i == 3:
            code = "factor_search.explain"
            ask += " What happens to the difference as the two factors get closer?"
            answer += ". The difference gets smaller."
        rows.append(question(code, [supplied(n), ask], answer,
                             [words("%d - %d = %d" % (b, a, b - a))]))
    return rows


def s10_opposite_signs(rng, link):
    rows = []
    for a, b in factor_pairs(link["wide"]):
        product = (1, -b, 1, a)
        rows.append(factorise(
            "factor_monic.negative_constant", product,
            [words("Use %d and %d, which have a difference of %d." % (a, b, b - a)),
             words("The sum is negative, so %d takes the negative sign." % b),
             maths(search.cross_text(product))]))
    return rows


def s11_same_pieces(rng, link):
    a, b = factor_pairs(link["wide"])[2]
    ask = "Decide on the signs, then factorise"
    return [
        monic("factor_monic.negative_constant", (1, b, 1, -a), ask),
        monic("factor_monic.negative_constant", (1, -b, 1, a), ask),
        monic("factor_monic.positive", (1, b, 1, a), ask),
        monic("factor_monic.negative_middle", (1, -b, 1, -a), ask),
    ]


def make_closer(r):
    """An attempt whose numbers are too far apart, then the pair that works."""
    pairs = [p for p in factor_pairs(r.choice(ATTEMPT_PRODUCTS)) if p[0] > 1]
    tried, works = sorted(r.sample(pairs, 2))
    need(works[0] != works[1])
    return tried, works


def make_further(r):
    """An attempt with too small a sum, then the pair that works."""
    works, tried = make_closer(r)
    return tried, works


def s12_attempts(rng):
    (a, b), (c, d) = chosen(rng, ((2, 15), (3, 10)), make_closer)
    sign = chosen(rng, 1, lambda r: r.choice((1, -1)))
    tried, works = (1, -sign * b, 1, sign * a), (1, -sign * d, 1, sign * c)
    target = search.quadratic_text(works)
    got, wanted = search.expand(tried)[1], search.expand(works)[1]

    (e, f), (g, h) = chosen(rng, ((5, 8), (4, 10)), make_further)
    need(e * f != a * b)
    small, right = (1, e, 1, f), (1, g, 1, h)
    return [
        question("factor_search.middle",
                 ["Mia tries %s for %s." % (search.bracket_text(tried), target),
                  "What coefficient of x do her brackets give?"],
                 got, [maths(search.cross_text(tried)),
                       words("Her expansion is accurate, but she needs %d, so these "
                             "brackets do not work." % wanted)]),
        question("factor_search.attempt",
                 ["Mia's brackets %s give %s, but she needs %s."
                  % (search.bracket_text(tried), terms([(got, "x")]),
                     terms([(wanted, "x")])),
                  "Should she try factors that are closer together or further apart? "
                  "Explain."],
                 "Closer together. The difference needs to go down from %d to %d."
                 % (b - a, d - c),
                 [words("The signs are opposite, so look at the difference between "
                        "the factors.")]),
        question("factor_search.attempt",
                 ["Mia still needs to factorise", target,
                  "Use what she has learned to find the correct brackets."],
                 search.bracket_text(works), monic_steps(works)),
        question("factor_search.attempt",
                 ["Sam tries %s for %s."
                  % (search.bracket_text(small), search.quadratic_text(right)),
                  "Is his sum too large or too small? Find brackets that work."],
                 "%d is too small. %s works." % (e + f, search.bracket_text(right)),
                 [words("Factors that are further apart have a larger sum."),
                  maths(search.cross_text(right))]),
    ]


# ---- Block C: special forms and review -------------------------------

def s13_same_piece(rng):
    first, second, third = chosen(rng, (5, 7, 6),
                                  lambda r: tuple(r.sample(range(3, 13), 3)))
    square, negative, last = ((1, first, 1, first), (1, -second, 1, -second),
                              (1, third, 1, third))
    return [
        question("factor_search.products",
                 ["Expand and simplify", search.bracket_text(square)],
                 search.quadratic_text(square),
                 [maths("%s = %s" % (search.bracket_text(square),
                                     "(%s)(%s)" % ((linear(1, first),) * 2))),
                  maths(search.cross_text(square))]),
        monic("factor_monic.square", square),
        monic("factor_monic.square", negative),
        question("factor_search.explain",
                 ["A student says %s cannot be factorised, because no two different "
                  "numbers work." % search.quadratic_text(last),
                  "What possibility have they missed?"],
                 "The two numbers can be the same: %d and %d. So it is %s."
                 % (third, third, search.bracket_text(last)),
                 monic_steps(last)),
    ]


def s14_disappearing(rng):
    a, b, c = chosen(rng, (4, 9, 5), lambda r: tuple(r.sample(range(2, 13), 3)))
    first = (1, a, 1, -a)
    return [
        question("factor_search.products",
                 ["Expand and simplify", search.bracket_text(first)],
                 search.quadratic_text(first), [maths(search.cross_text(first))]),
        question("factor_search.explain",
                 ["Look at %s." % search.bracket_text(first),
                  "Explain why its expansion has no x term."],
                 "The cross-products are %dx and -%dx. They add to zero." % (a, a),
                 [maths(search.cross_text(first))]),
        question("difference_squares.monic",
                 ["Factorise", search.quadratic_text((1, b, 1, -b))],
                 search.bracket_text((1, b, 1, -b)),
                 [words("%d is %d squared. The cross-products cancel." % (b * b, b))]),
        question("difference_squares.monic",
                 ["Factorise", "%d - x²" % (c * c)],
                 "(%d + x)(%d - x)" % (c, c),
                 [words("The number comes first this time."),
                  words("The cross-products -%dx and %dx still cancel." % (c, c))]),
    ]


def s15_common_factor(rng):
    k, b = chosen(rng, (3, 5), lambda r: (r.randint(2, 7), r.randint(2, 9)))
    m, c, d = chosen(rng, (2, 3, 4), lambda r: (r.randint(2, 5),) + two(1, 6)(r))
    n, e = chosen(rng, (5, 3), lambda r: (r.randint(2, 6), r.randint(2, 7)))
    p, f, g = chosen(rng, (4, 2, 3), lambda r: (r.randint(2, 5),) + two(1, 6)(r))
    need((m, c, d) != (p, f, g))
    inner, squares, last = (1, c, 1, d), (1, -e, 1, e), (1, -f, 1, -g)
    return [
        question("factor_common.combined",
                 ["Factorise fully", polynomial(k, k * b, 0)],
                 "%dx(%s)" % (k, linear(1, b)),
                 [words("Both terms share %dx." % k)]),
        factorise("factor_search.fully", inner,
                  [maths("%d(%s)" % (m, search.quadratic_text(inner)))]
                  + monic_steps(inner), scale=m, ask="Factorise fully"),
        factorise("factor_search.fully", squares,
                  [maths("%d(%s)" % (n, search.quadratic_text(squares))),
                   words("The bracket is a difference of two squares.")],
                  scale=n, ask="Factorise fully"),
        question("factor_search.explain",
                 ["A student is asked to factorise fully and writes",
                  "%s = %d(%s)" % (search.quadratic_text(last, p), p,
                                   search.quadratic_text(last)),
                  "Is this correct? Has the student finished?"],
                 "It is correct, but not finished. The full answer is %s."
                 % search.bracket_text(last, p),
                 [words("Correct means the two sides are equal. Fully factorised "
                        "means nothing more can be factorised.")]
                 + monic_steps(last)),
    ]


def make_opposite(r):
    """Opposite signs with the larger number negative: x² - 3x - 40."""
    small, large = two(2, 12)(r)
    need(small * large <= 72)
    return (1, -large, 1, small)


def s16_review(rng):
    first = chosen(rng, (1, -8, 1, 5), make_opposite)
    root = chosen(rng, 9, lambda r: r.randint(3, 12))
    k, b = chosen(rng, (3, 5), lambda r: (r.randint(2, 6), r.randint(2, 9)))
    square, squares = (1, -root, 1, -root), (1, -b, 1, b)
    small, large = chosen(rng, (5, 9), two(3, 12))
    claim = (1, -small, 1, large)
    return [
        monic("factor_monic.negative_constant", first),
        monic("factor_monic.square", square),
        factorise("factor_search.fully", squares,
                  [maths("%d(%s)" % (k, search.quadratic_text(squares))),
                   words("The bracket is a difference of two squares.")],
                  scale=k, ask="Factorise fully"),
        question("factor_search.explain",
                 ["Priya writes", "%s = %s" % (search.quadratic_text(claim),
                                               search.bracket_text(claim)),
                  "Is she correct? Decide without writing out the full expansion."],
                 "Yes. The product is %d and the sum is %d."
                 % (-small * large, large - small),
                 [maths(search.cross_text(claim))]),
    ]


# ---- Block D: non-monic quadratics -----------------------------------

def s17_front_pieces(rng):
    numbers = chosen(rng, (2, 6, 12, 16), lambda r: (
        r.choice((2, 3, 5, 7, 11)), r.choice((6, 8, 10, 14, 15)),
        r.choice((12, 18, 20, 28)), r.choice((4, 9, 16, 36))))
    return [question("factor_search.leading",
                     ["Two brackets multiply to give this leading term. Find every "
                      "possible pair of positive front terms.", "%dx²" % n],
                     leading_list(n),
                     [words("Use the factor pairs of %d: %s."
                            % (n, pair_list(factor_pairs(n))))])
            for n in numbers]


def make_exchange(leads, highest, distinct=True):
    """Exchanging the two constants must change the middle coefficient."""
    def make(r):
        a, c = r.choice(leads)
        b, d = r.sample(range(1, highest + 1), 2)
        need(a * d + b * c != a * b + d * c)
        return (a, b, c, d)
    return make


def s18_cross_products(rng):
    first = chosen(rng, (2, 1, 1, 3), make_exchange(((2, 1), (3, 1), (5, 1)), 6))
    third = chosen(rng, (3, 2, 2, 5), make_exchange(((3, 2), (5, 2), (4, 3)), 7))
    rows = []
    for product in (first, third):
        a, b, c, d = product
        for p in ((a, b, c, d), (a, d, c, b)):
            helped = product is first
            rows.append(middle_question(
                "factor_search.cross", p,
                grid(p, (), CROSS_CELLS) if helped else None,
                grid(p, CROSS_CELLS, CROSS_CELLS) if helped else None))
    return rows


def arrangement_answer(products):
    return ". ".join("%s gives %d" % (search.bracket_text(p), search.expand(p)[1])
                     for p in products) + "."


def s19_two_arrangements(rng, link):
    works = link["two"]
    lead, middle, constant = search.expand(works)
    text = search.quadratic_text(works)
    a, number = lead, constant
    products = [(a, 1, 1, number), (a, number, 1, 1)]
    return [
        question("factor_search.leading",
                 ["You want to factorise %s." % text,
                  "Which two positive front terms can the brackets use?"],
                 leading_text((lead, 1)),
                 [words("%d is prime, so there is only one pair." % lead)]),
        question("factor_search.leading",
                 ["You want to factorise %s." % text,
                  "Which two positive numbers can the brackets use?"],
                 joined((1, number)),
                 [words("%d is prime, so there is only one pair." % number)]),
        question("factor_search.arrangements",
                 ["Write the two possible bracket arrangements for %s." % text,
                  "Find the coefficient of x that each one gives."],
                 arrangement_answer(products),
                 [maths(search.cross_text(p)) for p in products]),
        question("factor_non_monic.positive",
                 ["Use your two arrangements to factorise", text],
                 search.bracket_text(works), [maths(search.cross_text(works))]),
    ]


def s20_four_arrangements(rng, link):
    works = link["four"]
    lead, middle, constant = search.expand(works)
    text = search.quadratic_text(works)
    products = search.arrangements(lead, constant)
    first, second = search.cross(works)
    return [
        question("factor_search.leading",
                 ["You want to factorise %s. Begin with the constant." % text,
                  "Which positive pair can produce %d?" % constant],
                 joined((1, constant)),
                 [words("%d is prime, so there is only one pair." % constant)]),
        question("factor_search.leading",
                 ["You want to factorise %s." % text,
                  "Which pairs of positive front terms can produce %dx²?" % lead],
                 leading_list(lead),
                 [words("Use the factor pairs of %d: %s."
                        % (lead, pair_list(factor_pairs(lead))))]),
        question("factor_search.arrangements",
                 ["Write all four bracket arrangements for %s." % text,
                  "Check only the coefficient of x each time."],
                 arrangement_answer(products),
                 [words("Two different arrangements can give the same coefficient.")]),
        question("factor_non_monic.positive",
                 ["Which of your four arrangements works? Expand it fully to check.",
                  text],
                 search.bracket_text(works),
                 [maths("%s = %s" % (search.bracket_text(works), terms(
                     [(lead, "x²"), (first, "x"), (second, "x"), (constant, "")]))),
                  maths("= " + text)]),
    ]


def s21_positive(rng, link):
    return [factorise("factor_non_monic.positive", p,
                      search_steps(p, alternative=(i == 3)))
            for i, p in enumerate(link["positive"])]


def s22_both_negative(rng, link):
    rows = [factorise("factor_non_monic.signed", swapped_signs(p),
                      search_steps(swapped_signs(p)))
            for p in link["positive"][:3]]
    wrong = link["positive"][3]
    right = swapped_signs(wrong)
    rows.append(question(
        "factor_search.repair",
        ["A student suggests %s for %s."
         % (search.bracket_text(wrong), search.quadratic_text(right)),
         "What should change? Write the correct brackets."],
        "Both numbers must be negative: %s." % search.bracket_text(right),
        [maths(search.cross_text(right)),
         words("The constant is still positive.")]))
    return rows


def make_heavier(leads):
    """The larger number is positive, but the weighted products add to
    a negative middle term: (5x + 4)(x - 1)."""
    def make(r):
        a = r.choice(leads)
        d = r.randint(1, 5)
        b = r.randint(d + 1, 9)
        need(b < a * d and gcd(a, b) == 1)
        return (a, b, 1, -d)
    return make


def s23_which_sign(rng):
    first = chosen(rng, (2, 3, 1, -2), make_heavier((2, 3)))
    third = chosen(rng, (5, 4, 1, -1), make_heavier((4, 5, 7)))
    a, b, _, d = third
    code = "factor_search.cross"
    return [
        middle_question(code, first),
        middle_question(code, swapped_signs(first)),
        middle_question(code, third),
        question("factor_search.repair",
                 ["A student says the number further from zero always decides the "
                  "sign of the middle term.",
                  "Use %s to show that this is not true."
                  % search.bracket_text(third)],
                 "%d is further from zero than %d, but the cross-products are %dx "
                 "and %dx. The middle term is %s, which is negative."
                 % (b, d, b, a * d, terms([(b + a * d, "x")])),
                 [words("Compare the complete cross-products, including the front "
                        "terms.")]),
    ]


def s24_opposite(rng, link):
    first = chosen(rng, (2, -1, 1, 3), make_signed(((2, 1),), 7))
    second = link["signed"]
    third = chosen(rng, (2, 5, 2, -3), make_signed(((2, 2),), 9))
    fourth = chosen(rng, (3, 1, 2, -3), make_signed(((3, 2), (5, 2), (4, 3)), 7))
    return [factorise("factor_non_monic.signed", p, search_steps(p))
            for p in (first, second, third, fourth)]


# ---- Block E: reasoning and independent search -----------------------

def make_swap(r):
    """Constants in the wrong brackets: swapping them gives the target."""
    a = r.choice((2, 3, 5))
    number = r.choice([n for n in (3, 5, 7, 11) if n != a])
    return (a, 1, 1, number)


def make_other_lead(r):
    """The outer pair fails and the closer front terms succeed."""
    a, c = r.choice(((2, 3), (2, 5), (3, 5)))
    b, d = r.sample(range(2, 8), 2)
    works = (a, b, c, d)
    lead, middle, _ = search.expand(works)
    need(primitive(works) and gcd(b, d) == 1)
    need(all(search.expand(p)[1] != middle
             for p in ((1, b, lead, d), (1, d, lead, b), (a, d, c, b))))
    return works


def s25_next_try(rng, link):
    works = chosen(rng, (2, 1, 1, 5), make_swap)
    need(works != link["two"])
    a, one, c, number = works
    tried = (a, number, c, one)
    reversed_signs = link["signed"]
    wrong = swapped_signs(reversed_signs)
    good, bad = search.expand(reversed_signs)[1], search.expand(wrong)[1]

    other = chosen(rng, (2, 3, 3, 2), make_other_lead)
    p, b, q, d = other
    lead = p * q
    low, high = sorted((b, d))
    failed = ((1, low, lead, high), (1, high, lead, low))

    four = link["four"]
    first, second = search.cross(four)
    return [
        question("factor_search.repair",
                 ["A student tries %s for %s."
                  % (search.bracket_text(tried), search.quadratic_text(works)),
                  "What coefficient of x does this give? What happens if the two "
                  "numbers swap places?"],
                 "It gives %d. Swapping gives %s, which has coefficient %d and works."
                 % (search.expand(tried)[1], search.bracket_text(works),
                    search.expand(works)[1]),
                 [maths(search.cross_text(tried)), maths(search.cross_text(works))]),
        question("factor_search.repair",
                 ["A student tries %s for %s."
                  % (search.bracket_text(wrong), search.quadratic_text(reversed_signs)),
                  "Which coefficient is wrong? Fix it by changing only signs."],
                 "The coefficient of x is %d instead of %d. Change both signs: %s."
                 % (bad, good, search.bracket_text(reversed_signs)),
                 [maths(search.cross_text(reversed_signs)),
                  words("The constant does not change.")]),
        question("factor_search.repair",
                 ["Sam wants to factorise %s. He has checked both arrangements that "
                  "use x and %dx with the numbers %d and %d. Neither works."
                  % (search.quadratic_text(other), lead, low, high),
                  "Suggest different front terms, then find brackets that work."],
                 "Try %s: %s." % (leading_text((p, q)), search.bracket_text(other)),
                 [words("Sam's arrangements give %d and %d."
                        % tuple(search.expand(x)[1] for x in failed)),
                  maths(search.cross_text(other)),
                  words("A sensible first try that fails still earns credit.")]),
        question("factor_search.repair",
                 ["A student tests %s for %s."
                  % (search.bracket_text(four), search.quadratic_text(four)),
                  "They work out %s and stop. Have they checked enough? Explain."
                  % search.cross_text(four)],
                 "Yes, as long as they have already checked that the front terms "
                 "give %dx² and the numbers give %d."
                 % (search.expand(four)[0], search.expand(four)[2]),
                 [words("The three coefficients then all match.")]),
    ]


def make_coprime(low, high, top):
    def make(r):
        a, b = r.randint(low, high), r.randint(1, top)
        need(gcd(a, b) == 1)
        return a, b
    return make


def scaled_squares(k, a, b):
    """k(ax - b)(ax + b), the common factor taken out first."""
    product = (a, -b, a, b)
    return factorise(
        "difference_squares.common", product,
        [maths("%d(%s)" % (k, search.quadratic_text(product))),
         words("%s and %d are both squares." % (terms([(a * a, "x²")]), b * b))],
        scale=k, ask="Factorise fully")


def s26_fully(rng):
    k = chosen(rng, 2, lambda r: r.randint(2, 5))
    first = chosen(rng, (2, 1, 1, 4), make_positive(((2, 1), (3, 1)), 5))
    a, b = chosen(rng, (3, 5), make_coprime(2, 6, 9))
    m = chosen(rng, 3, lambda r: r.randint(2, 5))
    c, d = chosen(rng, (2, 1), make_coprime(2, 4, 5))
    n = chosen(rng, 2, lambda r: r.randint(2, 5))
    e, f = chosen(rng, (3, 2), make_coprime(2, 5, 7))
    need((a, b) != (e, f))
    squares, square = (a, -b, a, b), (c, -d, c, -d)
    return [
        factorise("factor_non_monic.common_first", first,
                  [maths("%d(%s)" % (k, search.quadratic_text(first))),
                   maths(search.cross_text(first))], scale=k, ask="Factorise fully"),
        factorise("difference_squares.coefficient", squares,
                  [words("%s is %dx squared and %d is %d squared."
                         % (terms([(a * a, "x²")]), a, b * b, b))],
                  ask="Factorise fully"),
        factorise("factor_non_monic.common_first", square,
                  [maths("%d(%s)" % (m, search.quadratic_text(square))),
                   words("The two brackets are the same."),
                   maths(search.cross_text(square))], scale=m, ask="Factorise fully"),
        scaled_squares(n, e, f),
    ]


def every_value(lead, constant, ask):
    front = terms([(lead, "x²")])
    tail = "+ %d" % constant if constant > 0 else "- %d" % -constant
    values = search.middles(lead, constant)
    found = [p for p in search.arrangements(lead, constant) if search.expand(p)[1] > 0]
    note = ("There are no other factor pairs, so there are no other values."
            if len(found) == len(values) else
            "%d arrangements give %d different values. There are no others."
            % (len(found), len(values)))
    return question("factor_search.every_value",
                    [ask, "%s + kx %s" % (front, tail)],
                    "k = " + ", ".join(str(v) for v in values),
                    [words("%s gives %d." % (search.bracket_text(p),
                                             search.expand(p)[1])) for p in found]
                    + [words(note)])


def s27_every_possibility(rng, link):
    n = chosen(rng, 18, lambda r: r.choice(THREE_PAIRS))
    need(n != link["constant"])
    two_lead, _, two_constant = search.expand(link["two"])
    four_lead, _, four_constant = search.expand(link["four"])
    ask = ("Find every positive integer k for which this factorises into two "
           "brackets with integer coefficients.")
    return [every_value(1, n, ask), every_value(1, -n, ask),
            every_value(two_lead, two_constant, ask),
            every_value(four_lead, four_constant, ask)]


def s28_review(rng):
    first = chosen(rng, (4, 1, 2, 3), make_positive(((4, 2), (3, 3), (5, 2)), 5))
    second = chosen(rng, (5, 4, 2, -3), make_signed(((5, 2), (4, 3), (5, 3)), 7))
    sides = chosen(rng, (3, 2, 2, 5), make_positive(((3, 2), (4, 3), (5, 2)), 7))
    k = chosen(rng, 3, lambda r: r.randint(2, 5))
    a, b = chosen(rng, (2, 3), make_coprime(2, 5, 9))
    one, other = ("(%s)" % linear(*sides[:2])), ("(%s)" % linear(*sides[2:]))
    return [
        factorise("factor_non_monic.positive", first, search_steps(first)),
        factorise("factor_non_monic.signed", second, search_steps(second)),
        question("factor_search.sides",
                 ["A rectangle has area", search.quadratic_text(sides),
                  "Each side is a linear expression with positive integer "
                  "coefficients. Find possible expressions for the two sides."],
                 "%s and %s" % (one, other), search_steps(sides)),
        scaled_squares(k, a, b),
    ]


# ---- Block F: the limits of factorisation ----------------------------

def s29_this_time(rng, link):
    n, middle = link["constant"], link["middle"]
    pairs = factor_pairs(n)
    ask = "Factorise. Show the factor pairs you check."
    rows = [monic("factor_monic.positive", (1, a, 1, b), ask)
            for a, b in reversed(pairs)]
    rows.append(question(
        "factor_search.exhaust",
        ["Try to factorise this using integer brackets. Record what you discover.",
         polynomial(1, middle, n)],
        "No pair works, so there are no integer brackets that make this quadratic.",
        [words("The sum and product are positive, so both numbers are positive.")]
        + [words("%s: sum %d" % (joined(p), sum(p))) for p in pairs]
        + [words("Every possible pair has been checked and none has a sum of %d."
                 % middle)]))
    return rows


def make_one_pair(r):
    """A prime constant, so a single pair decides everything."""
    prime = r.choice((5, 7, 11, 13))
    middle = r.randint(3, prime)
    need(middle * middle > 4 * prime)
    return prime, middle


def s30_established(rng, link):
    n, middle = link["constant"], link["middle"]
    text = polynomial(1, middle, n)
    pairs = factor_pairs(n)
    tried = pairs[-1]
    prime, small = chosen(rng, (7, 6), make_one_pair)
    return [
        question("factor_search.exhaust",
                 ["Sam tries %s and says that %s cannot be factorised into integer "
                  "brackets." % (joined(tried), text),
                  "Is one attempt enough to prove this? Explain."],
                 "No. He must also rule out the other factor pairs: %s."
                 % pair_list(pairs[:-1]),
                 [words("%s: sum %d" % (joined(p), sum(p))) for p in pairs]),
        question("factor_search.exhaust",
                 ["Priya lists every positive factor pair of %d and shows that none "
                  "adds to %d." % (n, middle),
                  "Why does she not need to try two negative numbers?"],
                 "Two negative numbers have a negative sum, but she needs %d."
                 % middle,
                 [words("The constant is positive, so the signs must match.")]),
        question("factor_search.exhaust",
                 ["Can this be factorised into integer brackets? Justify your answer.",
                  polynomial(1, small, prime)],
                 "No. The only positive pair is 1 and %d, and its sum is %d."
                 % (prime, prime + 1),
                 [words("The middle coefficient is %d, so no pair works." % small)]),
        question("factor_search.exhaust",
                 ["A student has shown that %s has no integer brackets. They say this "
                  "proves %s = 0 has no real solutions." % (text, text),
                  "Have they proved this? Explain."],
                 "No. They have only ruled out integer brackets. The equation could "
                 "still have other real solutions.",
                 [words("The graph crosses the x-axis twice, so there are two real "
                        "solutions. They are not integers.")],
                 worked={"kind": "quadratic_graph", "coefficients": [1, middle, n]}),
    ]


# ---- Public teaching stages ------------------------------------------

BUILDERS = (
    s01_three_terms, s02_middle_terms, s03_constant, s04_signs,
    s05_available_pieces,
    s06_right_sum, s07_building, s08_both_negative, s09_right_difference,
    s10_opposite_signs, s11_same_pieces, s12_attempts,
    s13_same_piece, s14_disappearing, s15_common_factor, s16_review,
    s17_front_pieces, s18_cross_products, s19_two_arrangements,
    s20_four_arrangements, s21_positive, s22_both_negative, s23_which_sign,
    s24_opposite,
    s25_next_try, s26_fully, s27_every_possibility, s28_review,
    s29_this_time, s30_established,
)

# Builders that take the per-seed linked examples.
LINKED = (s05_available_pieces, s06_right_sum, s07_building, s08_both_negative,
          s09_right_difference, s10_opposite_signs, s11_same_pieces,
          s19_two_arrangements, s20_four_arrangements, s21_positive,
          s22_both_negative, s24_opposite, s25_next_try, s27_every_possibility,
          s29_this_time, s30_established)

signature = ladder_kit.signature


def sections(seed):
    link = linked(seed)
    builders = [partial(b, link=link) if b in LINKED else b for b in BUILDERS]
    yield from ladder_kit.vary(
        "quadratics.factorising", builders, plan.STAGES, seed, plan.expected_form)
