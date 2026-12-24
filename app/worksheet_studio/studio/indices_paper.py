"""Laws of indices practice, key and preview cards.

Role: present · Part of: worksheet_studio/indices · Pure

Laid out like Substitution and Formulae, through substitution_paper.compose:
the shared converter prints superscript indices (2⁵, a⁻³, 3ⁿ) as Typst
powers. Shared fractional notation follows the teacher selections
recorded in indices_notation_lab.py and INDICES_TEACHING_PLAN.txt.
"""

from questionbank import indices_plan as plan

from . import substitution_paper as base


TITLE = "Laws of indices"


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    if sheet["ladder"] != plan.KEY:
        raise ValueError("Expected Laws of indices")
    return base.compose(sheet, plan, TITLE, style, key, cards, grades, stages)