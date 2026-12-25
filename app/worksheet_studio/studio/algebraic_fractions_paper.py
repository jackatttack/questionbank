"""Algebraic fractions practice, key and preview cards.

Role: present · Part of: worksheet_studio/algebraic_fractions · Pure

Laid out exactly like the Formulae paper and built the same way, through
substitution_paper.compose: its converter prints (x² + 5x + 6)/(x + 2)
as a stacked fraction and × or ÷ between fractions. Only the title and
the plan's stage instructions differ.
"""

from questionbank import algebraic_fractions_plan as plan

from . import substitution_paper as base


TITLE = "Algebraic fractions"


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    from questionbank import algebraic_fractions_v2
    # v3 is v2 with one more stage, so one module serves both.
    plans = {1: plan, 2: algebraic_fractions_v2, 3: algebraic_fractions_v2}
    if sheet["ladder"] != plan.KEY:
        raise ValueError("Expected Algebraic fractions")
    edition = plans[sheet["version"]]
    return base.compose(sheet, edition, TITLE, style, key, cards, grades, stages,
                        once={32: ("Simplify fully.",)})