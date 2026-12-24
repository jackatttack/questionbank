"""Formulae practice, key and preview cards.

Role: present · Part of: worksheet_studio/formulae · Pure

Laid out exactly like the Substitution paper and built from it: the same
maths converter (3x, (y - 2)/3 as a fraction, √ and ∛ roots), question
cells, keys and stage ranges, through substitution_paper.compose. Only
the title and the plan's stage instructions differ.
"""

from questionbank import formulae_plan as plan

from . import substitution_paper as base


TITLE = "Formulae"


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    from questionbank import formulae_v2

    if sheet["ladder"] != plan.KEY:
        raise ValueError("Expected Formulae")
    plans = {1: plan, 2: formulae_v2}
    selected = plans[sheet["version"]]
    return base.compose(sheet, selected, TITLE, style, key, cards,
                        grades, stages)