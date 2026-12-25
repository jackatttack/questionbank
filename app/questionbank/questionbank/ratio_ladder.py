"""Assemble the Ratio teaching sequence, block by block.

Role: plan · Part of: questionbank/ratio · Pure

Registered while incomplete so every new block can be reviewed in
Worksheet Studio as it lands: the teacher's working rule for this
project (15 December 2026). Add each finished block to BLOCKS.
"""

from . import ratio_plan as plan
from . import ratio_understanding, ratio_simplifying, ratio_sharing
from . import ratio_scaling, ratio_percentages, ratio_rates
from . import ratio_changing, ratio_proportion, ratio_algebraic
from . import ratio_exact, ratio_review


TOPIC = plan.TOPIC
VERSION = plan.VERSION
KEY = plan.KEY
OLDER = True         # ratio_family has the ladders to use now
PLACEMENTS = plan.PLACEMENTS

BLOCKS = (
    ratio_understanding,
    ratio_simplifying,
    ratio_sharing,
    ratio_scaling,
    ratio_percentages,
    ratio_rates,
    ratio_changing,
    ratio_proportion,
    ratio_algebraic,
    ratio_exact,
    ratio_review,
)


def sections(seed):
    """Every block's stages, yielded in ratio_plan order."""
    found = {}
    for block in BLOCKS:
        for title, rows in block.sections(seed):
            found[title] = (title, rows)

    if len(found) != len(plan.STAGES):
        raise ValueError("Ratio blocks and plan disagree")

    for title, _ in plan.STAGES:
        yield found[title]