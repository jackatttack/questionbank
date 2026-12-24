"""Complete Linear equations and Perimeter connection ladder.

Role: plan · Part of: questionbank/perimeter · Pure

Rectilinear, curved and diagnostic families have independent seeds.
Geometry owns the teaching placement of this edition.
"""

from random import Random

from . import connections
from . import perimeter_ladder
from . import perimeter_curves
from . import perimeter_errors


TOPIC = "Perimeter"
AREA = "Geometry"
VERSION = 1
KEY = "perimeter.linear"

PLACEMENTS = (
    connections.Placement(
        "linear.perimeter",
        "algebra.linear_model.perimeter",
        TOPIC,
    ),
    connections.Placement(
        "linear.perimeter",
        "algebra.linear_model.equal_perimeters",
        TOPIC,
    ),
)


def signature(item):
    return str((item["prompt"], item["figure"]))


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Choose a non-negative integer seed")

    groups = list(perimeter_ladder.sections(seed))
    groups.extend(
        perimeter_curves.sections(Random(seed + 401009))
    )
    groups.extend(
        perimeter_errors.sections(Random(seed + 503003))
    )

    if len(groups) != 12:
        raise ValueError("Expected twelve perimeter teaching stages")

    seen = set()

    for title, rows in groups:
        if len(rows) != 4:
            raise ValueError("Expected four questions in " + title)

        for item in rows:
            visible = signature(item)
            if visible in seen:
                raise ValueError("Repeated perimeter question")
            seen.add(visible)

            if "demand" not in item:
                raise ValueError("Missing teaching demand")

        yield title, rows