"""Linear equations from inverse operations to modelling and reasoning.

Role: clean · Part of: questionbank/linear · Pure

The main edition contains technique, contextual modelling and reasoning.
Geometry connections have their own separately authored progression.
"""

from random import Random

from . import linear_technique, linear_modelling, linear_reasoning
from . import linear_rational

TOPIC = "Linear equations"
VERSION = 3


def make(seed):
    random = Random(seed)
    yield from linear_technique.sections(random)
    yield from linear_modelling.sections(random)
    yield from linear_reasoning.sections(random)
    yield from linear_rational.sections(Random(seed + 731921))


def signature(item):
    return str(item.get("prompt", item.get("display", item["expression"])))


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Choose a non-negative integer seed")

    for attempt in range(200):
        groups = list(make(seed + attempt * 1000003))
        prompts = [
            signature(question)
            for _, rows in groups
            for question in rows
        ]
        if len(prompts) == len(set(prompts)):
            yield from groups
            return

    raise ValueError("Could not construct a distinct Linear equations set")