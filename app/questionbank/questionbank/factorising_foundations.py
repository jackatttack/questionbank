"""Factorising foundations: the linear start of Factorising v3.

Role: generate · Part of: questionbank/factorising · Pure

Teacher's notes (17 Dec): the old start was too steep and jumped to
quadratics too soon. These six stages build linear factorising first:
the same idea with numbers (12 × 7 + 12 × 3 = 12(7 + 3)), factorising as
expanding in reverse with the same numbers, a given factor that then
fades, the highest common factor beside a partly factorised answer, a
letter as the common factor, and a review that checks by expanding.
factorising_v3 places them around v2's HCF and three-term stages.

Each builder takes rng (None gives the authored Set A) and returns four
questions in the Factorising shape the shared paper prints: expression
and result in its algebra notation, an optional three-part prompt
(words, maths, words) and an optional solution (maths, words). A private
common_model is re-checked by tests/smoke_factorising_foundations.py.
"""

from math import gcd

from . import ladder_kit
from .expansion import terms
from .factorisation import question


# ---- Settings (editable) ---------------------------------------------

NAMES = ("Jo", "Kai", "Sam", "Ali", "Priya", "Bea")
SIGNED = tuple(b for b in range(-9, 10) if b)        # constants in a bracket


# ---- Plan -----------------------------------------------------------

# (title, form codes, instruction)
STAGES = (
    ("Numbers first: the common factor",
     "number_first number_first number_first number_first",
     "Take out the common factor. The same idea works with letters."),
    ("Expanding in reverse",
     "undo_expand undo_expand undo_expand undo_expand",
     "Expand, then reverse it: factorising undoes expanding."),
    ("Taking out a number",
     "given given numeric numeric",
     "Factorise each expression. Check by expanding your answer."),
    ("The highest common factor",
     "numeric numeric incomplete incomplete",
     "Factorise fully: take out the highest common factor."),
    ("A letter as the common factor",
     "letter letter combined combined",
     "Factorise fully. A letter can be a common factor too."),
    ("Linear review: check by expanding",
     "check check incomplete three_terms",
     "Expand to check each answer. Factorise fully."),
)


def form_id(code):
    return "algebra.factor_common." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Factorising foundations stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Factorising foundations position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


# ---- Small helpers ------------------------------------------------------

POWERS = {2: "²", 3: "³"}


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def letters(raw):
    """"xx" is x², "xy" is xy, "" is a number."""
    out = ""
    for name in "xy":
        count = raw.count(name)
        if count:
            out += name + POWERS.get(count, "")
    return out


def coprime_inner(rng, low=1, high=3):
    """A bracket ax + b with no common factor left inside."""
    a = rng.randint(low, high)
    return a, rng.choice([b for b in SIGNED if gcd(a, b) == 1])


def texts(scale, outside, inside):
    """(factor, inner, expression) for scale·outside × (inside terms)."""
    factor = terms([(scale, letters(outside))])
    inner = terms([(c, letters(v)) for c, v in inside])
    expression = terms([(scale * c, letters(outside + v)) for c, v in inside])
    return factor, inner, expression


def factorise(key, scale, outside, inside, ask=None, after=""):
    """Factorise scale·outside × (inside) back from its expansion."""
    factor, inner, expression = texts(scale, outside, inside)
    result = factor + "(" + inner + ")"
    fields = dict(common_model={"task": "factorise", "expression": expression,
                                "factor": factor, "inner": inner})
    if ask:
        fields["prompt"] = [ask, expression, after]
    return question("factor_common", key, expression, result, **fields)


# ---- Question families ------------------------------------------------

def number_sum(k, a, b, ask, after):
    expression = "%d × %d + %d × %d" % (k, a, k, b)
    value = k * (a + b)
    result = "%d(%d + %d) = %d × %d = %d" % (k, a, b, k, a + b, value)
    return question("factor_common", "number_first", expression, result,
                    prompt=[ask, expression, after],
                    common_model={"task": "number", "expression": expression,
                                  "factor": str(k), "inner": "%d + %d" % (a, b),
                                  "value": value, "hcf": False})


def number_split(k, p, q, ask, after, hcf):
    expression = "%d + %d" % (k * p, k * q)
    result = "%d(%d + %d)" % (k, p, q)
    return question("factor_common", "number_first", expression, result,
                    prompt=[ask, expression, after],
                    common_model={"task": "number", "expression": expression,
                                  "factor": str(k), "inner": "%d + %d" % (p, q),
                                  "value": k * (p + q), "hcf": hcf})


def expand_first(k, a, b):
    """Expand k(ax + b): the first half of a reversing pair."""
    factor, inner, expression = texts(k, "", [(a, "x"), (b, "")])
    bracket = factor + "(" + inner + ")"
    return question("factor_common", "undo_expand", bracket, expression,
                    prompt=["Expand this bracket.", bracket,
                            "You will reverse it in the next question."],
                    common_model={"task": "expand", "bracket": bracket,
                                  "expression": expression})


def reverse_pair(k, a, b):
    return [
        expand_first(k, a, b),
        factorise("undo_expand", k, "", [(a, "x"), (b, "")],
                  ask="Factorise this expression.",
                  after="It is your answer to the question before, so reverse "
                        "that expansion."),
    ]


def partial(name, scale, part, outside, inside):
    """name takes out only part of the highest common factor (scale)."""
    factor, inner, expression = texts(scale, outside, inside)
    rest = scale // part
    claim_factor = terms([(part, letters(outside))]) if outside else str(part)
    claim_inner = terms([(rest * c, letters(v)) for c, v in inside])
    claim = "%s = %s(%s)" % (expression, claim_factor, claim_inner)
    result = factor + "(" + inner + ")"
    reason = ("No. %s still has a common factor of %d, so the highest common "
              "factor is %s." % (claim_inner, rest, factor))
    return question("factor_common", "incomplete", expression, result,
                    prompt=["%s writes" % name, claim,
                            "Is this fully factorised? Explain. If it is not, "
                            "factorise fully."],
                    solution=[result, reason],
                    common_model={"task": "partial", "expression": expression,
                                  "claim_factor": claim_factor,
                                  "claim_inner": claim_inner, "fully": False,
                                  "factor": factor, "inner": inner})


def already_full(name, scale, inside):
    factor, inner, expression = texts(scale, "", inside)
    result = factor + "(" + inner + ")"
    claim = "%s = %s" % (expression, result)
    reason = ("Yes, it is fully factorised. %s has no common factor left, so %s "
              "is the highest common factor." % (inner, factor))
    return question("factor_common", "incomplete", expression, result,
                    prompt=["%s writes" % name, claim,
                            "Is this fully factorised? Explain. If it is not, "
                            "factorise fully."],
                    solution=[result, reason],
                    common_model={"task": "partial", "expression": expression,
                                  "claim_factor": factor, "claim_inner": inner,
                                  "fully": True, "factor": factor, "inner": inner})


def checked(name, scale, inside, slip=0):
    """name's factorisation; slip changes the last constant to make it wrong."""
    factor, inner, expression = texts(scale, "", inside)
    wrong = [(c, v) for c, v in inside[:-1]] + [(inside[-1][0] + slip, inside[-1][1])]
    claim_inner = terms([(c, letters(v)) for c, v in wrong])
    claim = "%s = %s(%s)" % (expression, factor, claim_inner)
    result = factor + "(" + inner + ")"
    if slip:
        expanded = terms([(scale * c, letters(v)) for c, v in wrong])
        reason = ("Wrong. %s(%s) expands to %s, not %s. The correct answer is "
                  "%s." % (factor, claim_inner, expanded, expression, result))
    else:
        reason = ("Correct. Expanding %s(%s) gives %s." % (
            factor, inner, expression))
    return question("factor_common", "check", expression, result,
                    prompt=["%s factorises" % name, claim,
                            "Expand to check. If it is wrong, correct it."],
                    solution=[result, reason],
                    common_model={"task": "check", "expression": expression,
                                  "claim_factor": factor,
                                  "claim_inner": claim_inner,
                                  "correct": not slip,
                                  "factor": factor, "inner": inner})


# ---- Public teaching stages -------------------------------------------------

def numbers_first(rng):
    if rng is None:
        k1, a1, k2, a2, k3, p3, q3, k4, p4, q4 = 12, 7, 9, 23, 5, 3, 7, 12, 2, 3
    else:
        k1, a1 = rng.randint(3, 19), rng.randint(1, 9)
        k2, a2 = rng.randint(3, 9), rng.randint(11, 89)
        k3 = rng.randint(2, 9)
        p3, q3 = rng.sample(range(1, 10), 2)
        k4 = rng.randint(4, 15)
        p4, q4 = rng.sample(range(1, 7), 2)
        need(gcd(p4, q4) == 1)
    return [
        number_sum(k1, a1, 10 - a1, "Work out this calculation.",
                   "Take out the common factor %d first." % k1),
        number_sum(k2, a2, 100 - a2, "Work out this calculation the quick way.",
                   "Take out the common factor first."),
        number_split(k3, p3, q3, "Write this sum as %d multiplied by a bracket."
                     % k3, "Check by working out both sides.", hcf=False),
        number_split(k4, p4, q4, "Write this sum as a number multiplied by a "
                                 "bracket.", "Use the highest common factor.",
                     hcf=True),
    ]


def expanding_in_reverse(rng):
    if rng is None:
        first, second = (3, 1, 4), (5, 2, -3)
    else:
        first = (rng.randint(2, 7),) + coprime_inner(rng, 1, 1)
        second = (rng.randint(2, 7),) + coprime_inner(rng, 2, 3)
    return reverse_pair(*first) + reverse_pair(*second)


def taking_out_a_number(rng):
    if rng is None:
        cases = [(4, (1, 2)), (6, (1, -3)), (5, (1, 4)), (3, (3, -4))]
    else:
        cases = [(rng.randint(2, 9), coprime_inner(rng, 1, 1)),
                 (rng.randint(2, 9), coprime_inner(rng, 1, 2)),
                 (rng.randint(2, 9), coprime_inner(rng, 1, 2)),
                 (rng.randint(2, 6), coprime_inner(rng, 2, 4))]
    out = []
    for index, (k, (a, b)) in enumerate(cases):
        if index < 2:
            out.append(factorise("given", k, "", [(a, "x"), (b, "")],
                                 ask="Factorise this expression.",
                                 after="Take out the factor %d." % k))
        else:
            out.append(factorise("numeric", k, "", [(a, "x"), (b, "")]))
    return out


def highest_common_factor(rng):
    if rng is None:
        k1, i1, k2, i2 = 6, (2, 3), 10, (2, -3)
        n3, k3, f3, i3 = "Jo", 8, 4, (2, 3)
        n4, k4, i4 = "Kai", 6, (3, -2)
    else:
        k1, i1 = rng.choice((6, 8, 9, 10, 12)), coprime_inner(rng, 2, 5)
        k2, i2 = rng.choice((6, 8, 9, 10, 12, 15)), coprime_inner(rng, 2, 5)
        n3, n4 = rng.sample(NAMES, 2)
        k3 = rng.choice((6, 8, 9, 10, 12, 15, 18))
        f3 = rng.choice([f for f in range(2, k3) if k3 % f == 0])
        i3 = coprime_inner(rng, 1, 4)
        k4, i4 = rng.randint(2, 9), coprime_inner(rng, 2, 5)
    return [
        factorise("numeric", k1, "", [(i1[0], "x"), (i1[1], "")]),
        factorise("numeric", k2, "", [(i2[0], "x"), (i2[1], "")]),
        partial(n3, k3, f3, "", [(i3[0], "x"), (i3[1], "")]),
        already_full(n4, k4, [(i4[0], "x"), (i4[1], "")]),
    ]


def letter_as_factor(rng):
    if rng is None:
        b1, b2, k3, b3, k4, i4 = 5, -7, 3, 2, 2, (2, -5)
    else:
        b1, b2, b3 = (rng.choice(SIGNED) for _ in range(3))
        k3, k4 = rng.randint(2, 6), rng.randint(2, 5)
        i4 = coprime_inner(rng, 1, 4)
    return [
        factorise("letter", 1, "x", [(1, "x"), (b1, "")]),
        factorise("letter", 1, "x", [(1, "y"), (b2, "")]),
        factorise("combined", k3, "x", [(1, "x"), (b3, "")]),
        factorise("combined", k4, "x", [(i4[0], "y"), (i4[1], "")]),
    ]


def linear_review(rng):
    if rng is None:
        n1, k1, i1 = "Sam", 3, (2, 5)
        n2, k2, i2, slip = "Ali", 4, (2, -3), -1
        n3, k3, f3, i3 = "Priya", 4, 2, (2, 3)
        k4, t4 = 3, (2, 3, -1)
    else:
        n1, n2, n3 = rng.sample(NAMES, 3)
        k1, i1 = rng.randint(2, 7), coprime_inner(rng, 2, 4)
        k2, i2 = rng.randint(2, 7), coprime_inner(rng, 2, 4)
        slip = rng.choice((-2, -1, 1, 2))
        need(gcd(i2[0], i2[1] + slip) == 1 and i2[1] + slip != 0)
        k3 = rng.choice((4, 6, 8, 9, 10, 12))
        f3 = rng.choice([f for f in range(2, k3) if k3 % f == 0])
        i3 = coprime_inner(rng, 1, 4)
        k4 = rng.randint(2, 6)
        t4 = (rng.randint(1, 4), rng.choice(SIGNED), rng.choice(SIGNED))
        need(gcd(gcd(t4[0], t4[1]), t4[2]) == 1)
    return [
        checked(n1, k1, [(i1[0], "x"), (i1[1], "")]),
        checked(n2, k2, [(i2[0], "x"), (i2[1], "")], slip=slip),
        partial(n3, k3, f3, "x", [(i3[0], "x"), (i3[1], "")]),
        factorise("three_terms", k4, "", [(t4[0], "xx"), (t4[1], "x"), (t4[2], "")]),
    ]


BUILDERS = (
    numbers_first,
    expanding_in_reverse,
    taking_out_a_number,
    highest_common_factor,
    letter_as_factor,
    linear_review,
)


signature = ladder_kit.signature


def sections(seed):
    if len(BUILDERS) != len(STAGES):
        raise ValueError("Factorising foundations builders and plan disagree")
    yield from ladder_kit.vary(
        "factorising_foundations", BUILDERS, STAGES, seed, expected_form)