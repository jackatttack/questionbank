"""Formulae v2: a deliberate progression into symbolic rearrangement.

Role: plan, generate · Part of: questionbank/formulae · Pure

Retains the exact v1 question families. Additional stages establish
the inverse operations and factorisation required for repeated subjects.
Reciprocal relationships are introduced separately from fractions
containing the subject twice.
"""

from . import formulae as old
from . import formulae_plan as original
from . import ladder_kit
from .claim_check import judgement


TOPIC = original.TOPIC
KEY = original.KEY
VERSION = 2


# ---- Shared choices --------------------------------------------------

def values(rng):
    if rng is None:
        return 3, 5, 2, 7
    return tuple(rng.sample(range(2, 10), 4))


def choose(rng, first, options):
    return first if rng is None else rng.choice(options)


def pair(rng):
    return choose(rng, ("y", "x"),
                  (("y", "x"), ("p", "q"), ("m", "n"),
                   ("a", "b"), ("T", "n"), ("V", "r")))


# ---- Foundation bridges ----------------------------------------------

def numerical_two_steps(rng):
    p, q, r, s = values(rng)
    code = "subject.two_step"
    y, x = pair(rng)
    return [
        old.two_step(code, y, x, p, q),
        judgement(
            old.two_step(code, y, x, r, s),
            "%s = (%s + %d)/%d" % (x, y, s, r),
            "Subtract %d first, then divide the whole difference by %d." %
            (s, r), rng, name="Sam"),
        old.divided_minus(code, y, x, p, r),
        old.divided_minus(code, y, x, q, s),
    ]


def symbolic_coefficients(rng):
    p, q, r, s = values(rng)
    out, sub, first, second = choose(
        rng, ("y", "x", "a", "b"),
        (("y", "x", "a", "b"), ("T", "n", "p", "q"),
         ("m", "n", "a", "b"), ("v", "t", "u", "a"),
         ("C", "x", "p", "q"), ("s", "t", "a", "b")))
    code = "subject.two_step"
    return [
        old.two_step(code, out, sub, p, s),
        old.multiple_plus_letter(code, out, sub, second, p),
        old.subject(
            code, "%s = %s%s + %d" % (out, first, sub, s), sub,
            "(%s - %d)/%s" % (out, s, first),
            ("Subtract %d from both sides." % s,
             "%s - %d = %s%s" % (out, s, first, sub),
             "Divide by %s, assuming it is non-zero." % first,
             "%s = (%s - %d)/%s" % (sub, out, s, first))),
        old.plus_product(code, out, second, first, sub),
    ]


def bracket_bridge(rng):
    p, q, r, s = values(rng)
    out, sub = pair(rng)
    code = "subject.bracket"
    return [
        old.bracket(code, out, sub, p, q, "+"),
        judgement(
            old.bracket(code, out, sub, p, q, "-"),
            "%s = (%s + %d)/%d" % (sub, out, q, p),
            "Divide by %d to undo the outside multiplier, then add %d." %
            (p, q), rng, reference=True, name="Mia"),
        old.expand_bracket(code, out, sub, r, 2, s),
        old.expand_bracket(code, out, sub, q, 3, p),
    ]


def reciprocal_intro(rng):
    p, q, r, s = values(rng)
    out, sub = pair(rng)
    code = "subject.denominator"
    return [
        old.reciprocal(code, out, sub, 1),
        judgement(
            old.reciprocal(code, out, sub, p),
            "%s = %s/%d" % (sub, out, p),
            "Multiply both sides by %s, then divide by %s." %
            (sub, out), rng, name="Ali"),
        old.shifted(code, out, sub, q, r, "+"),
        old.shifted(code, out, sub, q, r, "-"),
    ]


def square_bridge(rng):
    p, q, r, s = values(rng)
    out, sub = pair(rng)
    return [
        old.square("subject.square", out, sub, p),
        old.square("subject.square", out, sub, q),
        old.root("subject.root", out, sub, r),
        old.root("subject.root", out, sub, s),
    ]


# ---- Repeated subjects ------------------------------------------------

def common_subject(rng):
    p, q, r, s = values(rng)
    a, b, y = choose(
        rng, ("a", "b", "y"),
        (("a", "b", "y"), ("m", "n", "T"),
         ("p", "q", "r"), ("u", "v", "s"),
         ("k", "m", "n")))
    code = "repeat.both_sides"

    def build(first, second, sign):
        coefficient = "%s %s %s" % (first, sign, second)
        formula = "%s = %sx %s %sx" % (y, first, sign, second)
        answer = "%s/(%s)" % (y, coefficient)
        return old.subject(
            code, formula, "x", answer,
            ("Take out the common factor x.",
             "%s = x(%s)" % (y, coefficient),
             "Divide by the bracket, assuming it is non-zero.",
             "x = " + answer))

    return [
        build(a, str(p), "+"),
        build(a, str(q), "-"),
        build(a, b, "+"),
        judgement(
            build(a, b, "-"),
            "x = %s/(%s + %s)" % (y, a, b),
            "Taking out x leaves the difference of the coefficients.",
            rng, reference=True, name="Jo"),
    ]


def both_sides_bridge(rng):
    p, q, r, s = values(rng)
    a, b, y = choose(
        rng, ("a", "b", "y"),
        (("a", "b", "y"), ("p", "q", "r"),
         ("m", "n", "T"), ("k", "p", "s")))
    code = "repeat.both_sides"

    def build(first, second, constant, sign):
        operator = "-" if sign == "+" else "+"
        bracket = "%s %s %s" % (first, operator, second)
        formula = "%sx = %sx %s %s" % (
            first, second, sign, constant)
        if sign == "+":
            numerator = str(constant)
            left = "%sx - %sx" % (first, second)
        else:
            formula = "%sx + %sx = %s" % (
                first, second, constant)
            numerator = str(constant)
            left = "%sx + %sx" % (first, second)
        answer = "%s/(%s)" % (numerator, bracket)
        action = ("Subtract %sx from both sides." % second
                  if sign == "+" else "Identify the common factor x.")
        return old.subject(
            code, formula, "x", answer,
            (action, "%s = %s" % (left, numerator),
             "Factorise the terms containing x.",
             "x(%s) = %s" % (bracket, numerator),
             "Divide by the bracket, assuming it is non-zero.",
             "x = " + answer))

    return [
        build(a, str(p), str(q), "+"),
        build(a, str(r), y, "+"),
        build(a, b, str(s), "+"),
        build(a, b, y, "+"),
    ]


# ---- Fractions and reciprocals ---------------------------------------

def compound_numerators(rng):
    p, q, r, s = values(rng)
    out, sub = pair(rng)
    code = "subject.compound_fraction"
    return [
        old.linear_fraction(code, out, sub, 2, p, q),
        old.linear_fraction(code, out, sub, 3, q, r),
        old.linear_fraction(code, out, sub, p+2, s, r),
        old.linear_fraction(code, out, sub, s+2, r, p),
    ]


def reciprocal_equations(rng):
    p, q, r, s = values(rng)
    code = "subject.compound_fraction"
    out, sub = pair(rng)

    def shifted(k, sign):
        inverse = "-" if sign == "+" else "+"
        denominator = "%s %s %d" % (out, inverse, k)
        formula = "%s = 1/%s %s %d" % (out, sub, sign, k)
        answer = "1/(%s)" % denominator
        return old.subject(
            code, formula, sub, answer,
            (("Subtract %d from both sides." % k if sign == "+"
              else "Add %d to both sides." % k),
             "%s = 1/%s" % (denominator, sub),
             "Take reciprocals of both sides.",
             "%s = %s" % (sub, answer)))

    def difference(k):
        formula = "%s = 1/%s + 1/%d" % (out, sub, k)
        answer = "%d/(%d%s - 1)" % (k, k, out)
        return old.subject(
            code, formula, sub, answer,
            ("Subtract the known fraction.",
             "1/%s = %s - 1/%d" % (sub, out, k),
             "Write the right side as a single fraction.",
             "1/%s = (%d%s - 1)/%d" % (sub, k, out, k),
             "Take reciprocals.",
             "%s = %s" % (sub, answer)))

    return [
        shifted(p, "+"),
        shifted(q, "-"),
        difference(r),
        old.reciprocal_sum(
            code, *choose(rng, ("f", "u", "v"),
                          (("f", "u", "v"), ("R", "a", "b"),
                           ("T", "p", "q"), ("k", "m", "n")))),
    ]


def repeated_fractions(rng):
    p, q, r, s = values(rng)
    out = choose(rng, "y", ("y", "p", "k", "m", "T"))
    code = "repeat.denominator"
    return [
        old.fraction_shift(code, out, p, q),
        old.fraction_shift(code, out, r, s),
        old.fraction_scale(code, out, 2, q, p),
        old.fraction_scale(code, out, r+1, s, q),
    ]


def squared_bridge(rng):
    p, q, r, s = values(rng)
    code = "repeat.quadratic"
    return [
        old.squares_both(code, p+1, p),
        judgement(
            old.squares_both(code, q+2, q),
            "x = √(b - a)/2",
            "Divide the difference by 2 before taking the positive square root.",
            rng, name="Priya"),
        old.squares_letters(code, "k", p, q, "m"),
        old.squares_letters(code, "a", r, s, "b"),
    ]


# ---- Plan and stage runner -------------------------------------------

def inherited(index):
    title, codes, instruction = original.STAGES[index-1]
    return title, instruction, old.BUILDERS[index-1], tuple(codes.split())


def stage(title, instruction, builder, codes):
    codes = tuple(codes.split())
    if len(codes) == 1:
        codes = codes * 4
    if len(codes) != 4:
        raise ValueError("Four teaching forms required")
    return title, instruction, builder, codes


STAGES = (
    inherited(1),
    inherited(2),
    inherited(3),
    inherited(4),
    inherited(5),
    inherited(6),
    stage("Two numerical operations",
          "Make the indicated letter the subject. Undo one operation at a time.",
          numerical_two_steps, "subject.two_step"),
    stage("Replacing numbers with letters",
          "Follow the same inverse operations as the numbers become letters.",
          symbolic_coefficients, "subject.two_step"),
    inherited(7),
    inherited(8),
    stage("Undoing brackets",
          "Remove the outside multiplier first or expand carefully.",
          bracket_bridge, "subject.bracket"),
    inherited(9),
    stage("Making the denominator the subject",
          "Multiply both sides by the denominator, then isolate the subject.",
          reciprocal_intro, "subject.denominator"),
    inherited(10),
    inherited(11),
    stage("Reversing squares and roots",
          "Get the squared term or the square root on its own first.",
          square_bridge,
          "subject.square subject.square subject.root subject.root"),
    inherited(12),
    inherited(13),
    stage("Higher - A common subject",
          "Factorise the right-hand side before dividing.",
          common_subject, "repeat.both_sides"),
    stage("Higher - Bringing the subject together",
          "Collect the terms containing x, then take out their common factor.",
          both_sides_bridge, "repeat.both_sides"),
    inherited(14),
    inherited(15),
    stage("Higher - A whole expression over a number",
          "Clear the denominator before undoing the operations above it.",
          compound_numerators, "subject.compound_fraction"),
    stage("Higher - Working with reciprocals",
          "Isolate the reciprocal. Combine fractions before inverting.",
          reciprocal_equations, "subject.compound_fraction"),
    stage("Higher - The subject above and below",
          "Clear the denominator, collect the subject terms and factorise.",
          repeated_fractions, "repeat.denominator"),
    stage("Higher - Collecting squared terms",
          "Collect the squared terms first. Use the positive square root.",
          squared_bridge, "repeat.quadratic"),
    inherited(17),
    inherited(18),
)


FOUNDATION_STAGES = 18
BUILDERS = tuple(row[2] for row in STAGES)


def instruction(stage):
    return STAGES[stage-1][1]


def expected_form(stage, position):
    return original.form_id(STAGES[stage-1][3][position-1])


def sections(seed):
    for title, rows in ladder_kit.vary(
            "formulae.v2", BUILDERS, STAGES, seed, expected_form,
            attempts=250, retry=(ValueError, ZeroDivisionError)):
        for question in rows:
            question["version"] = VERSION
        yield title, rows