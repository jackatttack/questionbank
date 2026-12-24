"""Factorising v2 with mixed consolidation and connected challenges.

Role: plan · Part of: questionbank/ladders · Pure
"""

from . import factorising_ladder as original
from . import factorising_mixed as mixed
from . import factorising_connected as connected


TOPIC = "Factorising"
VERSION = 2
KEY = "factorising.full"


def assemble(seed):
    groups = list(original.sections(seed))
    extra = mixed.stages(seed, groups)

    yield from groups[:7]
    yield from extra["foundation"]
    yield from groups[7:10]

    title, rows = groups[10]

    yield title, [extra["higher_bridge"]] + rows[1:]
    yield extra["higher"]
    yield from connected.sections(seed)


def signatures(groups):
    return [
        mixed.signature(q)
        for _, rows in groups
        for q in rows
    ]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = list(assemble(0))

    if seed == 0:
        groups = reference
    else:
        reserved = set(signatures(reference))

        for attempt in range(1000):
            candidate = seed + attempt * 1000003
            groups = list(assemble(candidate))
            visible = signatures(groups)

            if (
                len(set(visible)) == len(visible)
                and reserved.isdisjoint(visible)
            ):
                break
        else:
            raise ValueError("Could not construct fresh Factorising v2")

    if len(groups) != 16:
        raise ValueError("Expected sixteen Factorising stages")

    visible = signatures(groups)

    if len(set(visible)) != 64:
        raise ValueError("Expected 64 distinct Factorising prompts")

    for title, rows in groups:
        if len(rows) != 4:
            raise ValueError("Expected four questions in " + title)
        yield title, rows