"""A quick copy of plain data, so a question owns everything it holds.

Role: clean · Part of: questionbank · Pure

    from .copying import copied

The same result as copy.deepcopy for what questions are made of: dicts, lists,
tuples, text and numbers. Anything else goes to deepcopy itself. The one
difference is that a list used twice becomes two lists, so changing one part of
a question can never change another.
"""

from copy import deepcopy
from fractions import Fraction

NEVER_CHANGE = frozenset((str, int, float, bool, type(None), Fraction))


def copied(value):
    kind = type(value)
    if kind in NEVER_CHANGE:
        return value
    if kind is dict:
        return {name: copied(part) for name, part in value.items()}
    if kind is list:
        return [copied(part) for part in value]
    if kind is tuple:
        return tuple([copied(part) for part in value])
    return deepcopy(value)
