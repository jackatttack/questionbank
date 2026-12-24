"""Proposed Expanding brackets v2 teaching progression.

Role: settings · Part of: questionbank/expanding · Pure

Authoring draft. The existing published ladder remains unchanged.
"""

from .progression import Progression
from .connections import Placement


TOPIC = "Expanding brackets"
KEY = "expanding.full"
VERSION = 2

FOUNDATION_STAGES = 18
MAIN_STAGES = 24

SURD_FORMS = {
    "surd.single": "number.surd_expand.single",
    "surd.double": "number.surd_expand.double",
    "surd.collect": "number.surd_expand.collect",
    "surd.conjugate": "number.surd_expand.conjugate",
    "surd.proof": "number.surd_application.proof",
}

PLACEMENTS = tuple(
    Placement("expanding.surds", form, TOPIC)
    for form in SURD_FORMS.values()
)

SKILLS = {
    "one": "expand",
    "collect": "expand_collect",
    "two": "expand_double",
    "poly": "expand_polynomial",
}


DISTRIBUTION = (
    (
        "One bracket",
        "one.positive one.positive one.positive one.coefficient",
    ),
    (
        "Area and distribution",
        "one.area_partition one.area_partition one.coefficient one.error",
    ),
    (
        "Subtraction and reversed terms",
        "one.subtract one.coefficient one.reversed one.two_variables",
    ),
    (
        "Negative multipliers",
        "one.negative_one one.negative one.double_negative one.sign_error",
    ),
    (
        "A variable outside",
        "one.variable one.monomial one.monomial one.monomial",
    ),
    (
        "Several variables and terms",
        "one.two_variables one.three_terms one.three_terms one.monomial",
    ),
    (
        "Fractional multipliers",
        "one.fraction one.fraction one.fraction one.fraction",
    ),
)


COLLECTING = (
    (
        "Expand and collect",
        "collect.outside_term collect.two_positive collect.two_positive collect.two_signed",
    ),
    (
        "Subtracting entire brackets",
        "collect.subtract_bracket collect.subtract_bracket collect.two_signed collect.cancel_variable",
    ),
    (
        "Collecting quadratic terms",
        "collect.quadratic collect.quadratic collect.quadratic collect.quadratic",
    ),
    (
        "Missing terms and misconceptions",
        "one.missing_multiplier one.missing_inside one.error one.sign_error",
    ),
    (
        "Perimeter and cost",
        "collect.perimeter collect.cost collect.perimeter collect.cost",
    ),
)


PRODUCTS = (
    (
        "Two brackets and multiplication grids",
        "two.grid two.grid two.positive two.positive",
    ),
    (
        "Controlling the signs",
        "two.positive two.mixed_sign two.mixed_sign two.negative",
    ),
    (
        "Coefficients in both brackets",
        "two.one_coefficient two.one_coefficient two.two_coefficients two.two_coefficients",
    ),
    (
        "Squares and conjugate brackets",
        "two.square two.square two.difference two.square_error",
    ),
    (
        "Algebraic areas",
        "two.rectangle two.rectangle two.cutout two.difference",
    ),
    (
        "Mixed consolidation",
        "one.monomial collect.two_signed two.mixed_sign two.square",
    ),
)


HIGHER = (
    (
        "Nested brackets and two variables",
        "collect.nested collect.nested two.two_variables two.two_variables",
    ),
    (
        "A quadratic times a linear bracket",
        "poly.quadratic_linear poly.quadratic_linear poly.quadratic_linear poly.quadratic_linear",
    ),
    (
        "Three brackets and cubes",
        "poly.three_monic poly.three_monic poly.three_signed poly.cube",
    ),
    (
        "Expanding with surds",
        "surd.single surd.double surd.collect surd.conjugate",
    ),
    (
        "Volumes and identities",
        "poly.volume poly.volume two.missing_coefficient poly.cubic_identity",
    ),
    (
        "Connected reasoning and proof",
        "collect.equivalence two.compare_areas two.missing_coefficient poly.cubic_identity",
    ),
    (
        "Mathematical challenge",
        "poly.three_signed surd.collect surd.proof poly.cubic_identity",
    ),
)


PARTS = (
    ("Understanding distribution", DISTRIBUTION),
    ("Expanding and collecting", COLLECTING),
    ("Products", PRODUCTS),
    ("Higher extension", HIGHER),
)

STAGES = tuple(
    stage
    for _, group in PARTS
    for stage in group
)

PROGRESSION = Progression(FOUNDATION_STAGES, len(STAGES))


def form_id(code):
    if code in SURD_FORMS:
        return SURD_FORMS[code]

    skill, form = code.split(".")
    return "algebra." + SKILLS[skill] + "." + form


def stages():
    for title, codes in STAGES:
        yield title, tuple(form_id(code) for code in codes.split())


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Expanding stage")

    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Expanding position")

    return form_id(STAGES[stage-1][1].split()[position-1])


def planned_groups():
    return [
        (title, [{"form": identity} for identity in identities])
        for title, identities in stages()
    ]