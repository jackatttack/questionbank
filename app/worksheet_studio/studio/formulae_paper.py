"""Formulae practice, key and preview cards.

Role: present · Part of: worksheet_studio/formulae · Pure

Laid out exactly like the Substitution paper and built from it: the same
maths converter (3x, (y - 2)/3 as a fraction, √ and ∛ roots), question
cells, keys and stage ranges, through substitution_paper.compose. Only
the title and the plan's stage instructions differ, and an answer key says
its reasons as moves.
"""

from questionbank import formulae_plan as plan, inequality_moves

from . import substitution_paper as base


TITLE = "Formulae"


def as_moves(sheet):
    """A copy to print from. The sheet itself is never changed."""
    def said(question):
        if "solution" not in question:
            return question
        first, reason, *rest = question["solution"]
        return dict(question, solution=(
            first, inequality_moves.formula(reason), *rest))
    return dict(sheet, sections=[
        dict(group, questions=[said(q) for q in group["questions"]])
        for group in sheet["sections"]])


def source(sheet, style, key=False, cards=False, grades=True, stages=None):
    from questionbank import formulae_v2

    if sheet["ladder"] != plan.KEY:
        raise ValueError("Expected Formulae")
    plans = {1: plan, 2: formulae_v2}
    selected = plans[sheet["version"]]
    if key:
        sheet = as_moves(sheet)
    return base.compose(sheet, selected, TITLE, style, key, cards,
                        grades, stages)