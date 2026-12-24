"""Simplifying expressions: teaching plan (draft v1).

Role: plan · Part of: questionbank/simplifying · Pure

Collecting like terms first, then the reasoning that guards it, then
perimeters, then products, ending with a mixed review that sets adding
beside multiplying. Every form is Foundation-eligible (grades 1-5);
the ladder ends where Expanding brackets begins.
"""

TOPIC = "Simplifying expressions"
KEY = "simplifying.full"
VERSION = 1

SKILLS = {
    "collect": "collect",
    "products": "products",
}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Collecting one letter",
     "collect.positive collect.positive collect.positive collect.subtract",
     "Simplify each expression by collecting like terms."),
    ("Subtracting and the hidden 1",
     "collect.subtract collect.subtract collect.implicit_one "
     "collect.implicit_one",
     "Simplify. Remember that a letter on its own means 1 of it."),
    ("Letters and numbers",
     "collect.constants collect.constants collect.two_variables "
     "collect.two_variables",
     "Collect each family of like terms separately."),
    ("Negative terms",
     "collect.negative collect.negative collect.negative collect.cancel",
     "Keep each sign with the term that follows it."),
    ("Powers and products",
     "collect.powers collect.powers collect.products collect.products",
     "Only terms with the same letters and the same powers are like terms."),
    ("Fractions of a letter",
     "collect.fractions collect.fractions collect.fractions "
     "collect.fractions",
     "Give coefficients as fractions in their simplest form."),
    ("Mistakes and missing terms",
     "collect.error collect.error collect.missing collect.missing",
     "Explain each mistake. Then find each missing term."),
    ("Perimeters",
     "collect.perimeter collect.perimeter collect.perimeter "
     "collect.perimeter",
     "Write each perimeter as a simplified expression."),
    ("Multiplying terms",
     "products.coefficient products.coefficient products.squared "
     "products.squared",
     "Multiply the numbers, then the letters."),
    ("Several letters and signs",
     "products.multiple products.multiple products.signed products.signed",
     "Simplify each product. Work out the sign first."),
    ("Dividing and powers",
     "products.quotient products.quotient products.powers products.powers",
     "Simplify. Use index notation."),
    ("Combined products and area",
     "products.combined products.combined products.area products.area",
     "Simplify fully. Write each area as a single term."),
    ("Mixed: adding or multiplying?",
     "collect.negative products.signed collect.powers products.quotient",
     "Decide whether to collect or to multiply. Then simplify."),
)


def form_id(code):
    skill, form = code.split(".")
    return "algebra." + SKILLS[skill] + "." + form


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Simplifying stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Simplifying position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]