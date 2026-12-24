"""Right-angled trigonometry teaching sequence.

Role: plan, generate · Part of: questionbank/trigonometry · Pure

Side identification, ratio choice and equation construction precede
numerical rehearsal and finding unknown lengths. Each teaching block
has its own stable variation sequence.
"""

from . import trig_foundations as opening
from . import trig_equations as equations
from . import trig_lengths as solving
from . import trig_angles as inverse
from . import trig_trapezium as trapezium
from . import ladder_kit


TOPIC = opening.TOPIC
KEY = opening.KEY
VERSION = opening.VERSION
STAGES = (opening.STAGES + equations.STAGES
          + solving.STAGES + inverse.STAGES
          + trapezium.STAGES)
BUILDERS = opening.BUILDERS + equations.BUILDERS


def expected_form(stage, position):
    return opening.PREFIX + STAGES[stage-1][2][position-1]


def instruction(stage):
    return STAGES[stage-1][1]


def sections(seed):
    """Keep linked examples aligned as the amount of support changes."""
    from random import Random

    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    if seed == 0:
        builders = BUILDERS
    else:
        shared = Random("trigonometry.right.links.%d" % seed)
        angles = shared.sample(equations.ANGLES, 3)
        lengths = shared.sample(equations.LENGTHS, 3)
        references = [shared.choice((1, 2)) for _ in range(3)]
        rotations = [shared.choice(equations.ROTATIONS) for _ in range(3)]
        reflections = [shared.choice((False, True)) for _ in range(3)]

        def linked(builder, code):
            def generate(rng):
                rows = builder(rng)
                for i, name in enumerate(("sin", "cos", "tan")):
                    rows[i] = equations.build(
                        code, name, angles[i], references[i],
                        rotations[i], reflections[i],
                        None if code in ("relationship", "angle_equation")
                        else lengths[i],
                        code != "denominator_equation",
                    )
                return rows
            return generate

        builders = list(BUILDERS)
        for stage, code in (
            (8, "relationship"),
            (9, "angle_equation"),
            (10, "part_equation"),
            (11, "numerator_equation"),
            (12, "denominator_equation"),
        ):
            builders[stage-1] = linked(BUILDERS[stage-1], code)

    yield from ladder_kit.vary(
        "trigonometry.right.foundations",
        builders, STAGES, seed, expected_form)

    length_groups = list(solving.sections(seed))
    yield from length_groups

    previous = {
        ladder_kit.signature(q)
        for title, rows in length_groups
        for q in rows
    }

    for attempt in range(120):
        angle_seed = seed + attempt * 1000003
        groups = list(inverse.sections(angle_seed))
        marks = {
            ladder_kit.signature(q)
            for title, rows in groups
            for q in rows
        }
        if not previous.intersection(marks):
            yield from groups
            break
        if seed == 0:
            raise ValueError("Repeated authored trigonometry question")

    else:
        raise ValueError("Could not obtain distinct angle practice")

    yield from trapezium.sections(seed)