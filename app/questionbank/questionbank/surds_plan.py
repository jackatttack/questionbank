"""Surds and exact values: teaching plan (draft v1).

Role: plan · Part of: questionbank/surds · Pure

Square numbers first (√(4 × 9) = √4 × √9, but √9 + √16 is not √25),
then simplifying, coefficients inside a root and comparing sizes,
collecting, multiplying and dividing, expanding one and two brackets and
conjugate pairs, rationalising (single surds, then conjugates), exact
values with π, connected problems, and a mixed review whose heading does
not name the method. Surd forms are Higher and non-calculator; the exact
π forms are cross-tier, so no Foundation boundary is published.
"""

TOPIC = "Surds and exact values"
KEY = "surds.full"
VERSION = 1

SKILLS = {
    "surds": "surds",
    "expand": "surd_expand",
    "rat": "rationalise",
    "apply": "surd_application",
    "exact": "exact",
}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Numbers first: roots of products",
     "surds.number_first surds.number_first surds.number_first surds.false_rule",
     "Square numbers first. The root of a product splits into a product of "
     "roots; the root of a sum does not."),
    ("Simplifying surds",
     "surds.simplify surds.simplify surds.simplify surds.simplify",
     "Simplify each surd. Look for a square factor: 4, 9, 16, 25, ..."),
    ("Bigger square factors",
     "surds.simplify surds.simplify surds.prime surds.prime",
     "Simplify fully. Use the largest square factor."),
    ("A number inside the root",
     "surds.inside surds.inside surds.compare surds.compare",
     "Write each as a single square root. Use this to compare sizes without "
     "a calculator."),
    ("Collecting like surds",
     "surds.collect surds.collect surds.collect surds.collect",
     "Collect like surds. Only the same root can be collected."),
    ("Simplify, then collect",
     "surds.simplify_collect surds.simplify_collect surds.simplify_collect "
     "surds.simplify_collect",
     "Simplify each surd first, then collect like surds."),
    ("Multiplying",
     "surds.multiply surds.multiply surds.multiply surds.multiply",
     "Multiply, then simplify fully. √a × √b = √(ab)."),
    ("Dividing",
     "surds.divide surds.divide surds.divide surds.mixed",
     "Divide, then simplify fully. √a ÷ √b = √(a ÷ b)."),
    ("One bracket",
     "expand.single expand.single expand.single expand.single",
     "Expand the bracket and simplify. Remember √a × √a = a."),
    ("Two brackets and squares",
     "expand.double expand.double expand.square expand.square",
     "Expand and simplify. Collect the whole numbers and the surds."),
    ("Conjugate pairs",
     "expand.conjugate expand.conjugate expand.conjugate expand.collect",
     "Expand and simplify. In a conjugate pair the surds cancel."),
    ("Rationalising",
     "rat.single rat.single rat.single rat.numerator",
     "Rationalise the denominator: multiply the top and the bottom by the "
     "surd. Simplify fully."),
    ("Rationalising with a conjugate",
     "rat.conjugate rat.conjugate rat.conjugate rat.target",
     "Multiply the top and the bottom by the conjugate of the denominator. "
     "Simplify fully."),
    ("Exact values with π",
     "exact.pi_sum exact.pi_product exact.circle exact.compare",
     "Give the first three answers in terms of π."),
    ("Using surds",
     "apply.area apply.rectangle apply.triangle apply.equation",
     "Give every answer exactly, in its simplest form."),
    ("Mixed review",
     "surds.simplify_collect surds.multiply rat.single expand.double",
     "Decide which method to use. Simplify fully."),
)


def form_id(code):
    skill, form = code.split(".")
    return "number." + SKILLS[skill] + "." + form


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Surds stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Surds position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]