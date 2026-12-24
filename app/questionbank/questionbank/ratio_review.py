"""Ratio mixed reviews: Foundation before the boundary, Higher at the end.

Role: clean · Part of: questionbank/ratio · Pure

RATIO_DESIGN asks for authored mixed consolidation before the
Foundation boundary and towards the end of the Higher progression.
Each review question is generated fresh by the stage builder that
teaches it, chosen in ratio_plan as (block, stage, position), so the
mathematics, figures and private models are exactly those of the
original family and its smoke test verifies it.

Neighbouring questions come from different blocks on purpose: the
student has to recognise the method rather than repeat the last one.
Every seed, including seed 0, draws fresh values so Set A never
repeats a question from the block it came from.
"""

from random import Random
import hashlib
import json

from . import ratio_plan
from . import ratio_understanding, ratio_simplifying, ratio_sharing
from . import ratio_scaling, ratio_percentages, ratio_rates
from . import ratio_changing, ratio_proportion, ratio_algebraic
from . import ratio_exact


MODULES = {
    "understanding": ratio_understanding,
    "simplifying": ratio_simplifying,
    "sharing": ratio_sharing,
    "scaling": ratio_scaling,
    "percentages": ratio_percentages,
    "rates": ratio_rates,
    "changing": ratio_changing,
    "proportion": ratio_proportion,
    "algebraic": ratio_algebraic,
    "exact": ratio_exact,
}

REVIEWS = tuple(zip(
    ratio_plan.FOUNDATION_REVIEW + ratio_plan.HIGHER_REVIEW,
    ratio_plan.FOUNDATION_PICKS + ratio_plan.HIGHER_PICKS,
))


def pick(block, stage, position, rng):
    rows = MODULES[block].BUILDERS[stage - 1](rng)
    return rows[position - 1]


def signature(item):
    raw = json.dumps(
        [item["prompt"], item.get("figure")],
        sort_keys=True, separators=(",", ":"),
    ).encode()
    return hashlib.sha256(raw).hexdigest()


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    # Every prompt the source blocks show for this seed is off limits,
    # since the whole sheet must never repeat a visible question.
    used = set()
    for block in sorted({choice[0] for _, picks in REVIEWS
                         for choice in picks}):
        for _, rows in MODULES[block].sections(seed):
            used.update(prompt_key(item) for item in rows)

    for index, (row, picks) in enumerate(REVIEWS):
        stage = ratio_plan.stage_number(row)
        title = row[0]

        for attempt in range(120):
            rng = Random("ratio.review.%d.%d.%d" % (index, seed, attempt))
            try:
                rows = [pick(*choice, rng) for choice in picks]
            except ValueError:
                continue

            keys = [prompt_key(item) for item in rows]
            if len(set(keys)) == len(keys) and not used.intersection(keys):
                break
        else:
            raise ValueError("Could not build " + title)

        expected = [
            ratio_plan.expected_form(stage, position)
            for position in range(1, len(rows) + 1)
        ]
        if [item["form"] for item in rows] != expected:
            raise ValueError("Unexpected teaching sequence in " + title)

        used.update(keys)
        yield title, rows


def prompt_key(item):
    return json.dumps(item["prompt"], sort_keys=True)