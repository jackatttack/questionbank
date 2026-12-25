"""Formulae: teaching plan (draft v1). Foundation 1-13, Higher 14-18.

Role: plan · Part of: questionbank/formulae · Pure

Using formulae first (substitution with negatives, decimals and units,
fixed charges, writing and comparing formulae), then changing the subject:
one inverse operation, two, negative terms, brackets, a subject in the
denominator, squares and roots, cubes, checking by substitution and a
mixed review. Every form here is Foundation-eligible; the Higher block
(a repeated subject) follows.
"""

TOPIC = "Formulae"
KEY = "formulae.full"
VERSION = 1

SKILLS = {
    "formula": "formula",
    "subject": "subject",
    "repeat": "subject_repeated",
}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Using a formula",
     "formula.direct formula.direct formula.direct formula.meaning",
     "Substitute the values into each formula. In the last question, "
     "explain what each number stands for."),
    ("Negative and decimal values",
     "formula.negative formula.negative formula.decimal formula.decimal",
     "Put negative values in brackets when you substitute. Work without a "
     "calculator."),
    ("Units and charges",
     "formula.unit formula.unit formula.fixed_charge formula.fixed_charge",
     "Change units first when they do not match the formula. Use the "
     "letters given in each question."),
    ("Writing formulae",
     "formula.construct formula.construct formula.construct "
     "formula.comparison",
     "Write each formula using the letters given."),
    ("Changing the subject: adding and subtracting",
     "subject.addition subject.addition subject.addition subject.addition",
     "Do the same to both sides until the new subject is on its own."),
    ("Multiplying and dividing",
     "subject.product subject.product subject.quotient subject.quotient",
     "Undo a multiplication by dividing both sides, and a division by "
     "multiplying both sides."),
    ("Two steps",
     "subject.two_step subject.two_step subject.two_step subject.two_step",
     "Undo the operations in reverse order: adding or subtracting first, "
     "then multiplying or dividing."),
    ("Negative terms",
     "subject.negative subject.negative subject.negative subject.negative",
     "First move the term with the new subject to the side where it is "
     "positive."),
    ("Brackets",
     "subject.bracket subject.bracket subject.bracket subject.bracket",
     "Divide by the number outside the bracket, or expand the bracket "
     "first."),
    ("The subject in a denominator",
     "subject.denominator subject.denominator subject.denominator "
     "subject.denominator",
     "Multiply both sides by the denominator first."),
    ("Squares and square roots",
     "subject.square subject.square subject.root subject.root",
     "For a positive number, taking the square root reverses squaring. To "
     "remove a square root, square both sides."),
    ("Cubes and checking",
     "subject.cube subject.cube subject.check subject.check",
     "A cube root undoes a cube. Check a rearrangement by substituting "
     "numbers into both formulae."),
    ("Mixed review",
     "subject.two_step subject.negative subject.bracket subject.denominator",
     "Decide what to undo first. Then make the letter shown the subject."),
    ("Higher - The subject on both sides",
     "repeat.both_sides repeat.both_sides repeat.both_sides repeat.both_sides",
     "Collect every term with the new subject on one side, then factorise "
     "it out."),
    ("Higher - Expanding first",
     "repeat.brackets repeat.brackets repeat.brackets repeat.brackets",
     "Expand the brackets, collect the terms with the new subject, then "
     "factorise."),
    ("Higher - The subject in a fraction",
     "subject.compound_fraction subject.compound_fraction "
     "repeat.denominator repeat.denominator",
     "Multiply by the denominator first. When the new subject appears "
     "twice, collect and factorise."),
    ("Higher - Squared terms",
     "repeat.quadratic repeat.quadratic repeat.quadratic repeat.quadratic",
     "Collect the squared terms, factorise, then take the positive square "
     "root."),
    ("Higher - Mixed review and find the mistake",
     "repeat.both_sides repeat.brackets repeat.denominator subject.check",
     "Choose the method for each formula. In the last question, check the "
     "answer by substituting."),
)


def form_id(code):
    skill, form = code.split(".")
    return "algebra." + SKILLS[skill] + "." + form


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Formulae stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Formulae position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]