"""Substitution: teaching plan (draft v1).

Role: plan · Part of: questionbank/substitution · Pure

One term, then linear expressions, two letters, negative values,
decimals and fractions; then powers, brackets, fractions and roots
where order of operations matters; then tables, mistakes, formulas and
comparisons; ending with a mixed review. Every form here is
Foundation-eligible. evaluate.undefined (Higher only) is left for a
later Higher extension.
"""

TOPIC = "Substitution"
KEY = "substitution.full"
VERSION = 1

SKILLS = {
    "substitute": "substitute",
    "evaluate": "evaluate",
}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("One term",
     "substitute.single substitute.single substitute.single "
     "substitute.zero",
     "Work out the value of each expression."),
    ("Linear expressions",
     "substitute.linear substitute.linear substitute.linear "
     "substitute.linear",
     "Substitute, then multiply before you add or subtract."),
    ("Two letters",
     "substitute.two_variables substitute.two_variables "
     "substitute.two_variables substitute.zero",
     "Replace every letter with its value."),
    ("Negative values",
     "substitute.negative substitute.negative substitute.subtract_negative "
     "substitute.subtract_negative",
     "Put negative values in brackets when you substitute."),
    ("Decimals and fractions",
     "substitute.decimal substitute.decimal substitute.fraction "
     "substitute.fraction",
     "Work without a calculator. Show each step."),
    ("Squares",
     "evaluate.positive_square evaluate.positive_square "
     "evaluate.negative_square evaluate.negative_square",
     "Square only what the power belongs to. A negative number squared "
     "is positive."),
    ("Brackets",
     "evaluate.brackets evaluate.brackets evaluate.brackets "
     "evaluate.brackets",
     "Work out each bracket first."),
    ("Fractions in expressions",
     "evaluate.quotient evaluate.quotient evaluate.denominator "
     "evaluate.denominator",
     "Work out the top and the bottom first, then divide."),
    ("Roots and three letters",
     "evaluate.root evaluate.root evaluate.three_variables "
     "evaluate.three_variables",
     "Work out what is under the root sign first."),
    ("Tables and mistakes",
     "substitute.table substitute.table substitute.error substitute.error",
     "Complete each table. Then explain each mistake."),
    ("Formulas and comparisons",
     "evaluate.formula_decimal evaluate.formula_decimal evaluate.compare "
     "evaluate.compare",
     "You may use a calculator for the formulas."),
    ("Mixed review",
     "evaluate.negative_square evaluate.brackets evaluate.quotient "
     "evaluate.compare",
     "Choose the order of operations carefully."),
)


def form_id(code):
    skill, form = code.split(".")
    return "algebra." + SKILLS[skill] + "." + form


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Substitution stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Substitution position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]