"""Searching for integer brackets: arrangements, checks and exhaustion.

Role: model · Part of: questionbank/quadratics · Pure

Shared by the Quadratics family. A product (ax + b)(cx + d) is the tuple
(a, b, c, d). Leading terms are positive, so an arrangement and the same
two brackets the other way round count once. Two different arrangements
that happen to share a middle coefficient stay separate.

shared_case(seed) is the family's quadratic that integer brackets cannot
reach. Solving, Graphs and Formula recover the same example from it.
"""

from random import Random

from .expansion import linear, polynomial, terms
from .factors_model import factor_pairs


# ---- Settings (editable) ---------------------------------------------

# Constants with exactly three positive factor pairs, none repeated.
THREE_PAIRS = (12, 18, 20, 28, 32)
LARGEST_MIDDLE = 16          # keeps the later graph a readable size


# ---- One arrangement -------------------------------------------------

def cross(product):
    """The two x coefficients that combine into the middle term."""
    a, b, c, d = product
    return a * d, b * c


def expand(product):
    """Exact coefficients (x², x, constant)."""
    a, b, c, d = product
    return a * c, sum(cross(product)), b * d


def canonical(product):
    """One identity for both orders of the same two brackets."""
    a, b, c, d = product
    return tuple(sorted(((a, b), (c, d))))


def bracket_text(product, scale=1):
    a, b, c, d = product
    left, right = "(%s)" % linear(a, b), "(%s)" % linear(c, d)
    front = "" if scale == 1 else str(scale)
    return front + left + ("²" if left == right else right)


def quadratic_text(product, scale=1):
    return polynomial(*(scale * n for n in expand(product)))


def cross_text(product):
    """The middle-term check, e.g. 2x - 15x = -13x."""
    first, second = cross(product)
    return "%s = %s" % (terms([(first, "x"), (second, "x")]),
                        terms([(first + second, "x")]))


# ---- The complete search ----------------------------------------------

def arrangements(leading, constant, middle_sign=1):
    """Every distinct product with this leading term and constant.

    A positive constant needs equal signs, chosen by middle_sign.
    A negative constant needs opposite signs, so both placements appear.
    """
    if constant > 0:
        signs = ((middle_sign, middle_sign),)
    else:
        signs = ((1, -1), (-1, 1))

    found, seen = [], set()
    for a, c in factor_pairs(leading):
        for low, high in factor_pairs(abs(constant)):
            for b, d in ((low, high), (high, low)):
                for left, right in signs:
                    product = (a, left * b, c, right * d)
                    identity = canonical(product)
                    if identity not in seen:
                        seen.add(identity)
                        found.append(product)
    return found


def solutions(leading, middle, constant):
    """Arrangements that work. An empty list proves there are none."""
    sign = 1 if middle >= 0 else -1
    return [p for p in arrangements(leading, constant, sign)
            if expand(p)[1] == middle]


def middles(leading, constant):
    """Every positive middle coefficient that can be factorised."""
    return sorted({expand(p)[1] for p in arrangements(leading, constant)
                   if expand(p)[1] > 0})


# ---- The family's shared example --------------------------------------

def shared_case(seed):
    """(constant, middle) with two real roots but no integer brackets.

    The search is exhaustive over three factor pairs. A middle larger than
    the smallest sum also makes the discriminant positive, and a perfect
    square discriminant would have appeared as one of the sums.
    """
    if seed == 0:
        return 12, 9
    rng = Random("quadratics.shared.%d" % seed)
    constant = rng.choice(THREE_PAIRS)
    sums = [a + b for a, b in factor_pairs(constant)]
    return constant, rng.choice([
        middle for middle in range(min(sums) + 1, LARGEST_MIDDLE + 1)
        if middle not in sums])
