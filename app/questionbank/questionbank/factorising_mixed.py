"""Authored mixed practice for the second Factorising edition.

Role: generate · Part of: questionbank/algebra · Pure

Mixed stages require students to recognise the mathematical
structure without being told which factorisation method to use.
"""

from random import Random
from math import gcd

from .factorisation import (
    common,
    monic,
    quadratic,
    difference,
    repeated,
)


# ---- Foundation consolidation -----------------------------------------

def foundation_a():
    return [
        common("combined", 6, "x", [
            (2, "x"), (-3, ""),
        ]),
        monic("negative_constant", 2, -9),
        difference("monic", 1, 8),
        common("variables", 3, "xy", [
            (2, "x"), (5, "y"),
        ]),
        monic("square", -8, -8),
        monic("reordered", -3, -4),
        common("three_terms", 5, "x", [
            (3, "x"), (-4, "y"), (2, ""),
        ]),
    ]


def foundation_random(r):
    pick = r.randint

    a, b = sorted(r.sample(range(2, 13), 2))
    c, d = sorted(r.sample(range(2, 11), 2))
    root = r.choice((-1, 1)) * pick(3, 14)

    return [
        common("combined", pick(2, 9), "x", [
            (2, "x"),
            (-r.choice((3, 5, 7, 9, 11)), ""),
        ]),
        monic("negative_constant", a, -b),
        difference("monic", 1, pick(3, 22)),
        common("variables", pick(2, 9), "xy", [
            (2, "x"),
            (r.choice((3, 5, 7, 9, 11)), "y"),
        ]),
        monic("square", root, root),
        monic("reordered", -c, -d),
        common("three_terms", pick(2, 9), "x", [
            (3, "x"), (-pick(2, 9), "y"),
            (r.choice((2, 4, 5, 7, 8)), ""),
        ]),
    ]


# ---- Higher consolidation ---------------------------------------------

def higher_a():
    return [
        quadratic("signed", 3, -4, 2, -3),
        difference("variables", 4, 3, variables=True),
        quadratic("common_first", 2, -3, 1, 5, scale=6),
        quadratic("perfect_square", 5, -2, 5, -2),
    ]


def higher_random(r):
    pick = r.randint

    first = r.choice((1, 2, 4, 5, 7, 8))
    second = r.choice((1, 3, 5, 7, 9))

    lead, constant = r.choice([
        (lead, constant)
        for lead in range(2, 8)
        for constant in range(2, 12)
        if gcd(lead, constant) == 1
    ])

    p = r.choice((1, 3, 5, 7, 9))
    q = pick(2, 9)

    square_a, square_b = r.choice([
        (a, b)
        for a in range(2, 8)
        for b in range(1, 11)
        if gcd(a, b) == 1
    ])

    square_b *= r.choice((-1, 1))

    return [
        quadratic("signed", 3, -first, 2, -second),
        difference(
            "variables", lead, constant,
            variables=True,
        ),
        quadratic(
            "common_first", 2, -p, 1, q,
            scale=pick(2, 9),
        ),
        quadratic(
            "perfect_square",
            square_a, square_b,
            square_a, square_b,
        ),
    ]


# ---- Additional Higher technique --------------------------------------

def higher_bridge(r):
    """A further opportunity to recognise successive factorisation."""
    a = r.choice((2, 3, 4, 5))
    b = r.choice([
        n for n in range(1, 10)
        if gcd(a, n) == 1
    ])

    return difference(
        "common", a, b,
        scale=r.randint(2, 9),
    )


def signature(item):
    return (
        str(item.get("prompt", item["expression"])),
        str(item.get("figure")),
    )


def fresh(seed, occupied=(), reserved=()):
    """Return twelve new items without repeating visible prompts."""
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    forbidden = set(occupied) | set(reserved)
    r = Random(173117 + seed * 1000003)

    if seed == 0:
        candidates = (
            foundation_a()
            + [difference("common", 2, 5, scale=3)]
            + higher_a()
        )

        visible = [signature(q) for q in candidates]

        if len(set(visible)) != len(visible):
            raise ValueError("Repeated authored mixed question")

        overlap = forbidden.intersection(visible)
        if overlap:
            raise ValueError(
                "Authored mixed question already present: %s"
                % sorted(overlap)
            )

        return candidates

    for attempt in range(2000):
        candidates = (
            foundation_random(r)
            + [higher_bridge(r)]
            + higher_random(r)
        )

        visible = [signature(q) for q in candidates]

        if (
            len(set(visible)) == len(visible)
            and forbidden.isdisjoint(visible)
        ):
            return candidates

    raise ValueError("Could not construct distinct mixed questions")


def stages(seed, original):
    """Prepare the revised Foundation finish and Higher mixed stage."""
    original = list(original)

    if len(original) != 11:
        raise ValueError("Expected eleven original Factorising stages")

    existing = [
        item for _, rows in original for item in rows
    ]

    occupied = {signature(q) for q in existing}

    reserved = (
        {signature(q) for q in fresh(0)}
        if seed else set()
    )

    added = fresh(seed, occupied, reserved)

    reverse_hcf = original[10][1][0]

    if reverse_hcf["form"] != "algebra.factor_common.reverse":
        raise ValueError("Expected the original reverse HCF problem")

    return {
        "foundation": [
            ("Mixed practice", added[:4]),
            ("Mixed consolidation", added[4:7] + [reverse_hcf]),
        ],
        "higher_bridge": added[7],
        "higher": (
            "Higher · Mixed practice",
            added[8:12],
        ),
    }