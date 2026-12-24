"""Factorising v3: a gentler linear start before quadratics.

Role: plan · Part of: questionbank/ladders · Pure

Teacher's notes (17 Dec): v2's start was too steep and reached
quadratics too soon. v3 opens with the five foundation stages (numbers
first, expanding in reverse, taking out a number, the highest common
factor, a letter as the factor), keeps v2's Highest common factors and
Three terms stages, adds the linear review, then continues with v2
unchanged from quadratics on. v2's old first stage is dropped.
21 stages, 84 questions. v2 stays registered for saved sets.
"""

from . import factorising_v2 as previous
from . import factorising_foundations as foundations
from .factorising_mixed import signature


TOPIC = "Factorising"
VERSION = 3
KEY = "factorising.full"

ATTEMPTS = 200
STAGE_COUNT = 21


def assemble(old, new):
    """New 1-5, v2 HCF and three terms, new review, then v2 from quadratics."""
    return new[:5] + old[1:3] + new[5:] + old[3:]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")
    old = list(previous.sections(seed))
    for attempt in range(ATTEMPTS):
        variant = seed if attempt == 0 else seed + attempt * 100003
        groups = assemble(old, list(foundations.sections(variant)))
        visible = [signature(q) for _, rows in groups for q in rows]
        if len(set(visible)) == len(visible):
            break
        if seed == 0:
            raise ValueError("Factorising v3 Set A repeats a question")
    else:
        raise ValueError("Could not construct fresh Factorising v3")
    if len(groups) != STAGE_COUNT:
        raise ValueError("Expected %d Factorising stages" % STAGE_COUNT)
    yield from groups