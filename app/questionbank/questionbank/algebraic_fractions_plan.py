"""Algebraic fractions: teaching plan (draft v1). Higher throughout.

Role: plan · Part of: questionbank/algebraic_fractions · Pure

Two blocks, each opened with the same steps on ordinary fractions
(teacher, 17 Dec: a numerical version first primes the skill).
Simplifying: numbers, single terms, a common factor, quadratics, the
difference of two squares, opposite brackets, non-monic quadratics,
then excluded values and two classic mistakes. Operations: numbers,
like and numerical denominators, adding and subtracting over linear
denominators, a shared factor, multiplying, dividing, and a mixed stage
ending with two "show that" questions. Every form is Higher, so there is
no Foundation boundary.
"""

TOPIC = "Algebraic fractions"
KEY = "algebraic_fractions.full"
VERSION = 1

SKILLS = {
    "simplify": "algebraic_fraction",
    "ops": "fraction_operations",
}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Numbers first: cancelling",
     "simplify.number_first simplify.number_first simplify.number_first "
     "simplify.number_first",
     "Ordinary fractions first. Only common factors cancel, never numbers "
     "that are added."),
    ("Cancelling single terms",
     "simplify.monomial simplify.monomial simplify.monomial "
     "simplify.monomial",
     "Simplify fully. Cancel common numbers, then common letters."),
    ("Taking out a common factor",
     "simplify.linear simplify.linear simplify.linear simplify.linear",
     "Factorise the top and the bottom, then simplify fully."),
    ("Factorising quadratics",
     "simplify.quadratic simplify.quadratic simplify.quadratic "
     "simplify.quadratic",
     "Factorise the top and the bottom, then cancel any common bracket."),
    ("Difference of two squares",
     "simplify.squares simplify.squares simplify.squares simplify.squares",
     "Use x² - a² = (x - a)(x + a), then simplify fully."),
    ("Opposite brackets",
     "simplify.opposite simplify.opposite simplify.opposite "
     "simplify.opposite",
     "Brackets like (2 - x) and (x - 2) are opposites: (2 - x) = -(x - 2). "
     "Simplify fully."),
    ("Non-monic quadratics",
     "simplify.non_monic simplify.non_monic simplify.non_monic "
     "simplify.non_monic",
     "Factorise the top and the bottom, then simplify fully."),
    ("Excluded values and mistakes",
     "simplify.excluded simplify.excluded simplify.error simplify.error",
     "Answer every part. A value of x that makes the bottom zero cannot be "
     "used."),
    ("Numbers first: the four operations",
     "ops.number_first ops.number_first ops.number_first ops.number_first",
     "Work these out with ordinary fractions. The next stages use the same "
     "steps with letters. Give each answer in its simplest form."),
    ("Like and numerical denominators",
     "ops.same_denominator ops.same_denominator ops.numeric ops.numeric",
     "Write each as a single fraction in its simplest form."),
    ("Adding with x in the denominator",
     "ops.linear ops.linear ops.linear ops.linear",
     "Write each as a single fraction in its simplest form. Multiply the "
     "denominators to make a common one."),
    ("Subtracting with x in the denominator",
     "ops.subtract ops.subtract ops.subtract ops.subtract",
     "Write each as a single fraction in its simplest form. Bracket the "
     "second top before you subtract."),
    ("Denominators with a shared factor",
     "ops.shared_factor ops.shared_factor ops.shared_factor "
     "ops.shared_factor",
     "Factorise each denominator first. Use the simplest common "
     "denominator, then simplify fully."),
    ("Multiplying",
     "ops.multiply ops.multiply ops.multiply ops.multiply",
     "Multiply, then simplify fully. Factorise first so that common factors "
     "cancel."),
    ("Dividing",
     "ops.divide ops.divide ops.divide ops.divide",
     "Flip the second fraction and multiply. Then simplify fully."),
    ("Mixed and show that",
     "ops.combined ops.combined ops.show ops.show",
     "Simplify the first two fully. Show that the last two statements are "
     "true."),
)


def form_id(code):
    skill, form = code.split(".")
    return "algebra." + SKILLS[skill] + "." + form


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Algebraic fractions stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Algebraic fractions position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]