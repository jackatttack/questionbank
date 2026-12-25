"""Surds and exact values practice, key and preview cards.

Role: present · Part of: worksheet_studio/surds · Pure

Laid out exactly like the Formulae and Algebraic fractions papers,
through substitution_paper.compose: its converter prints √ roots, π,
stacked fractions and × or ÷ between them. Only the title and the
plan's stage instructions differ.
"""

from questionbank import surds_plan as plan

from . import substitution_paper as base


TITLE = "Surds and exact values"
# Stage 22 of the second edition asks for exact answers once, at the top.
ONCE = {2: {22: ("exact ", "Give x in its simplest form.")}}


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    from questionbank import surds_v2

    if sheet["ladder"] != plan.KEY:
        raise ValueError("Expected Surds and exact values")
    selected = {1: plan, 2: surds_v2}[sheet["version"]]
    return base.compose(sheet, selected, TITLE, style, key, cards,
                        grades, stages, once=ONCE.get(sheet["version"]))