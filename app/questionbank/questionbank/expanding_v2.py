"""Complete Expanding brackets v2 teaching sequence.

Role: plan · Part of: questionbank/expanding · Pure
"""

from . import expanding_plan as plan
from . import expanding_distribution as distribution
from . import expanding_collect as collecting
from . import expanding_products as products
from . import expanding_polynomials as polynomials
from . import expanding_surds as surds
from . import expanding_reasoning as reasoning

from .expanding_questions import signature


TOPIC = plan.TOPIC
VERSION = plan.VERSION
KEY = plan.KEY
PLACEMENTS = plan.PLACEMENTS
PROGRESSION = plan.PROGRESSION


def assemble(seed):
    groups = []

    for module in (distribution, collecting, products):
        groups.extend(module.sections(seed))

    higher, polynomial_challenge = polynomials.generated(seed)

    for stage, rows in enumerate(higher, 19):
        groups.append((plan.STAGES[stage-1][0], rows))

    exact = surds.questions(seed)

    groups.append((plan.STAGES[21][0], exact[:4]))

    connected = reasoning.generated(seed)

    groups.append((plan.STAGES[22][0], connected[0]))
    groups.append((plan.STAGES[23][0], connected[1]))

    groups.append((
        plan.STAGES[24][0],
        [
            polynomial_challenge,
            exact[4],
            exact[5],
            connected[2][0],
        ],
    ))

    return groups


def signatures(groups):
    return [
        signature(q)
        for _, rows in groups
        for q in rows
    ]


def validate(groups):
    if len(groups) != 25:
        raise ValueError("Expected 25 Expanding stages")

    for stage, (title, rows) in enumerate(groups, 1):
        if title != plan.STAGES[stage-1][0]:
            raise ValueError("Stage title mismatch: " + title)

        if len(rows) != 4:
            raise ValueError("Expected four questions in " + title)

        for position, q in enumerate(rows, 1):
            if q["form"] != plan.expected_form(stage, position):
                raise ValueError(
                    "Unexpected form at stage %d position %d"
                    % (stage, position)
                )

            if not q.get("teaching_steps"):
                raise ValueError("Missing teaching steps")

    visible = signatures(groups)

    if len(visible) != 100 or len(set(visible)) != 100:
        raise ValueError("Expected 100 unique visible questions")


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    reference = assemble(0)
    validate(reference)

    if seed == 0:
        groups = reference
    else:
        reserved = set(signatures(reference))

        for attempt in range(200):
            candidate = seed + 1000003*attempt
            groups = assemble(candidate)
            visible = signatures(groups)

            if len(set(visible)) != 100:
                continue

            if reserved.isdisjoint(visible):
                break
        else:
            raise ValueError("Could not assemble fresh Expanding v2")

    validate(groups)

    yield from groups