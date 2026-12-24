"""Contracts for curriculum references and mathematical question forms.

Role: contracts · Part of: questionbank/curriculum · Pure

Stable identifiers allow skills and question forms to be shared by
worksheets, lessons, interactive boards and assessment.
"""
from dataclasses import dataclass
from typing import Tuple


# ---- Rules (do not tune) ---------------------------------------------

TIERS = ('foundation', 'higher')
CALCULATOR_MODES = ('non_calculator', 'calculator', 'either')
OBJECTIVES = ('AO1', 'AO2', 'AO3')
REVIEW_STATES = ('draft', 'checked', 'approved')
BUILD_STATES = ('planned', 'legacy', 'implemented', 'tested')


@dataclass(frozen=True)
class Specification:
    """One reference in a qualification's content specification."""

    code: str
    title: str
    tier_scope: str
    qualification: str = 'edexcel_gcse_1ma1'


@dataclass(frozen=True)
class Skill:
    """A reusable mathematical capability."""

    id: str
    title: str
    area: str
    topic: str
    prerequisites: Tuple[str, ...] = ()


@dataclass(frozen=True)
class QuestionForm:
    """One mathematical task with its own teaching classification.

    Grade ranges are estimates. The tier tuple states eligibility.
    Calculator describes the intended paper suitability.
    Requires lists additional skills used by this form.
    Renders describe mathematical representations, not UI frameworks.
    """

    id: str
    title: str
    skill: str
    specification: Tuple[str, ...]
    tiers: Tuple[str, ...]
    grades: Tuple[int, int]
    calculator: str
    marks: Tuple[int, int]
    objectives: Tuple[str, ...]
    requires: Tuple[str, ...]
    renders: Tuple[str, ...]
    models: Tuple[str, ...]
    legacy: Tuple[str, ...] = ()
    build_state: str = 'planned'
    review_state: str = 'draft'


def validate_form(form, skills, specification):
    """Reject incomplete or inconsistent form metadata."""

    if not form.id or not form.title.strip():
        raise ValueError('A form needs an id and a title')

    if form.skill not in skills:
        raise ValueError('Unknown primary skill: ' + form.skill)

    if not form.specification:
        raise ValueError('Missing specification: ' + form.id)

    for code in form.specification:
        if code not in specification:
            raise ValueError('Unknown specification code: ' + code)
        if ('foundation' in form.tiers
                and specification[code].tier_scope == 'H'):
            raise ValueError('Higher-only content in Foundation: ' + code)

    if not form.tiers or not set(form.tiers).issubset(TIERS):
        raise ValueError('Invalid tier: ' + form.id)

    if form.calculator not in CALCULATOR_MODES:
        raise ValueError('Invalid calculator mode: ' + form.id)

    if not 1 <= form.grades[0] <= form.grades[1] <= 9:
        raise ValueError('Invalid grade range: ' + form.id)

    if not 1 <= form.marks[0] <= form.marks[1]:
        raise ValueError('Invalid mark range: ' + form.id)

    if not form.objectives or not set(form.objectives).issubset(OBJECTIVES):
        raise ValueError('Invalid assessment objective: ' + form.id)

    if not form.renders or not form.models:
        raise ValueError('Missing representation: ' + form.id)

    for skill_id in form.requires:
        if skill_id not in skills or skill_id == form.skill:
            raise ValueError('Invalid prerequisite: ' + skill_id)

    if form.review_state not in REVIEW_STATES:
        raise ValueError('Invalid review state: ' + form.id)

    if form.build_state not in BUILD_STATES:
        raise ValueError('Invalid build state: ' + form.id)

    return True