"""Exact positive ratios, equal-sized piles and linked quantities.

Role: clean, contracts · Part of: questionbank/ratio · Pure

Preserve authored components independently of their simplest integer
ratio. Accept exact integers, rational numbers and numerical strings.
Decimal strings retain their original written form.

The pile model deliberately retains the supplied integer partition.
Six piles and eight piles need not be redrawn as three and four.

Results contain ordinary JSON-compatible mathematical data.
"""

from fractions import Fraction
from functools import reduce
from math import gcd

from .fraction_model import reduced


# ---- Exact quantities ------------------------------------------------

def exact(number):
    """Read a rational quantity without introducing float rounding."""
    if type(number) is int or isinstance(number, Fraction):
        return Fraction(number)

    if isinstance(number, str):
        try:
            return Fraction(number.strip())
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(
                "Invalid exact quantity: " + repr(number)
            ) from error

    raise TypeError(
        "Use an integer, Fraction or numerical string"
    )


def positive(number):
    quantity = exact(number)
    if quantity <= 0:
        raise ValueError("A ratio quantity must be positive")
    return quantity


def components(parts):
    """Check an ordered ratio containing at least two quantities."""
    if not isinstance(parts, (list, tuple)):
        raise TypeError("Ratio components must be a list or tuple")
    if len(parts) < 2:
        raise ValueError("A ratio needs at least two quantities")
    return tuple(positive(part) for part in parts)


def common_multiple(left, right):
    """Least common multiple of two positive integer denominators."""
    return left // gcd(left, right) * right


# ---- Equivalent representations -------------------------------------

def simplify(parts):
    """Clear rational denominators, then remove every common factor."""
    values = components(parts)

    denominator = reduce(
        common_multiple,
        (value.denominator for value in values),
        1,
    )

    integers = [
        value.numerator * (denominator // value.denominator)
        for value in values
    ]
    factor = reduce(gcd, integers)

    return [value // factor for value in integers]


def representation(parts):
    """Retain the given notation, exact values and simplest ratio."""
    values = components(parts)

    return {
        "written": [str(part) for part in parts],
        "values": [reduced(value) for value in values],
        "simplest": simplify(values),
    }


def equivalent(left, right):
    """Compare corresponding quantities by exact cross-products."""
    first = components(left)
    second = components(right)

    if len(first) != len(second):
        return False

    return all(
        a * second[0] == b * first[0]
        for a, b in zip(first, second)
    )


def relative_to(parts, index):
    """Express all parts relative to one selected quantity."""
    values = components(parts)

    if type(index) is not int or not 0 <= index < len(values):
        raise ValueError("Unknown ratio component")

    return [reduced(value / values[index]) for value in values]


def fractions_of_whole(parts):
    """Express each quantity as a fraction of their combined total."""
    values = components(parts)
    total = sum(values)
    return [reduced(value / total) for value in values]


# ---- Equal-sized piles -----------------------------------------------

def pile_counts(parts):
    """Preserve the actual number of piles chosen for a drawing."""
    components(parts)

    if any(type(part) is not int for part in parts):
        raise TypeError("Draw piles using positive integer counts")

    return tuple(parts)


def piles(parts, known_piles, known_amount):
    """Recover every share from the value of a known number of piles."""
    counts = pile_counts(parts)

    if type(known_piles) is not int or known_piles <= 0:
        raise ValueError("The known pile count must be positive")

    amount = positive(known_amount)
    unit = amount / known_piles
    shares = [count * unit for count in counts]

    return {
        "parts": list(counts),
        "known_piles": known_piles,
        "known_amount": reduced(amount),
        "total_piles": sum(counts),
        "unit": reduced(unit),
        "shares": [reduced(share) for share in shares],
        "total": reduced(sum(shares)),
    }


def from_total(parts, total):
    """Share a given total using the supplied partition."""
    counts = pile_counts(parts)
    return piles(counts, sum(counts), total)


def from_shares(parts, indices, amount):
    """Use one known share or a known combination of shares."""
    counts = pile_counts(parts)

    if not isinstance(indices, (tuple, list)) or not indices:
        raise ValueError("Choose at least one known share")

    if any(
        type(index) is not int or not 0 <= index < len(counts)
        for index in indices
    ):
        raise ValueError("Unknown share")

    if len(indices) != len(set(indices)):
        raise ValueError("A known share was counted twice")

    known = sum(counts[index] for index in indices)
    result = piles(counts, known, amount)
    result["known_indices"] = list(indices)
    return result


def from_difference(parts, first, second, difference):
    """Use the positive difference between two distinct shares."""
    counts = pile_counts(parts)

    for index in (first, second):
        if type(index) is not int or not 0 <= index < len(counts):
            raise ValueError("Unknown share")

    gap = abs(counts[first] - counts[second])

    if gap == 0:
        raise ValueError("Equal shares cannot determine a pile value")

    result = piles(counts, gap, difference)
    result["difference_indices"] = [first, second]
    return result


# ---- Combining ratios ------------------------------------------------

def combine(left, right):
    """Combine A:B and B:C by matching the shared quantity B."""
    first = simplify(left)
    second = simplify(right)

    if len(first) != 2 or len(second) != 2:
        raise ValueError("Combine two two-part ratios")

    common = common_multiple(first[1], second[0])
    left_factor = common // first[1]
    right_factor = common // second[0]

    aligned_left = [part * left_factor for part in first]
    aligned_right = [part * right_factor for part in second]

    combined = [
        aligned_left[0],
        common,
        aligned_right[1],
    ]

    return {
        "left": representation(left),
        "right": representation(right),
        "common": common,
        "left_factor": left_factor,
        "right_factor": right_factor,
        "aligned_left": aligned_left,
        "aligned_right": aligned_right,
        "combined": combined,
        "simplest": simplify(combined),
    }