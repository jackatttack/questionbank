"""Assemble the Fractions teaching sequence.

Role: plan · Part of: questionbank/fractions · Pure
"""

from . import fraction_plan as plan
from . import fraction_meaning
from . import fraction_equivalence
from . import fraction_magnitude
from . import fraction_quantities
from . import fraction_additive
from . import fraction_multiplication
from . import fraction_division
from . import fraction_consolidation
from . import progression

import hashlib
import json


TOPIC = plan.TOPIC
VERSION = plan.VERSION
KEY = plan.KEY
PLACEMENTS = plan.PLACEMENTS
STAGES = plan.STAGES
OLDER = True         # shorter_ladders has the ladders to use now

FOUNDATION = (
    fraction_meaning,
    fraction_equivalence,
    fraction_magnitude,
    fraction_quantities,
    fraction_additive,
    fraction_multiplication,
    fraction_division,
    fraction_consolidation,
)

FOUNDATION_PROGRESSION = progression.Progression(39, 39)


def signature(item):
    data = [item["prompt"], item.get("figure")]
    raw = json.dumps(
        data, sort_keys=True, separators=(",", ":")
    ).encode()
    return hashlib.sha256(raw).hexdigest()


def assemble(modules, seed, start=1, reserved=()):
    """Regenerate only the block responsible for a collision."""
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    seen = set(reserved)
    stage = start
    output = []

    for module in modules:
        for attempt in range(200):
            candidate = seed + attempt * 1000003
            groups = list(module.sections(candidate))

            signatures = [
                signature(item)
                for _, rows in groups
                for item in rows
            ]

            if (
                len(signatures) == len(set(signatures))
                and seen.isdisjoint(signatures)
            ):
                break

            if seed == 0:
                raise ValueError(
                    "Authored Set A collision in " + module.__name__
                )
        else:
            raise ValueError(
                "Unable to assemble " + module.__name__
            )

        for title, rows in groups:
            expected = plan.STAGES[stage - 1][0]
            if title != expected:
                raise ValueError(
                    "Stage %d title mismatch: %s / %s"
                    % (stage, title, expected)
                )

            if len(rows) != 4:
                raise ValueError("Expected four questions in " + title)

            for position, item in enumerate(rows, 1):
                wanted = plan.expected_form(stage, position)
                if item["form"] != wanted:
                    raise ValueError(
                        "Stage %d position %d: %s / %s"
                        % (stage, position, item["form"], wanted)
                    )

            output.append((title, rows))
            stage += 1

        seen.update(signatures)

    return output


def foundation(seed):
    groups = assemble(FOUNDATION, seed)

    if len(groups) != 39:
        raise ValueError("Expected 39 Foundation stages")

    return groups


def foundation_sheet(bank, seed):
    """Build a lesson-ready Foundation snapshot independently."""
    from . import ladders, connections

    groups = foundation(seed)

    progression.validate(
        bank, groups, FOUNDATION_PROGRESSION
    )

    sections = []
    for title, rows in groups:
        for item in rows:
            connections.check_placement(
                bank, TOPIC, item, PLACEMENTS
            )
            item["id"] = ladders.digest(item)

        sections.append({
            "title": title,
            "questions": rows,
        })

    sheet = {
        "topic": TOPIC,
        "ladder": "fractions.foundation",
        "version": VERSION,
        "seed": seed,
        "sections": sections,
    }

    sheet["id"] = ladders.digest(sheet)
    return sheet
def sections(seed):
    """Return the complete 45-stage Fractions ladder."""
    from . import fraction_extension

    base = foundation(seed)
    reserved = {
        signature(item)
        for _, rows in base
        for item in rows
    }

    higher = assemble(
        (fraction_extension,),
        seed,
        start=40,
        reserved=reserved,
    )

    groups = base + higher

    if len(groups) != 45:
        raise ValueError("Expected 45 Fractions stages")

    yield from groups
