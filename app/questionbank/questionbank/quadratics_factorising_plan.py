"""Quadratic factorisation: teaching plan (v1, all 30 stages).

Role: plan · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_FACTORISING.txt (18 Dec 2026). See where the
three terms come from, list the pieces, search monic then non-monic
quadratics, learn from attempts, and finally meet a quadratic that no
integer brackets can make. Existing factorising forms are reused;
quadratics_catalogue adds the parts of the search they lack.
"""


TOPIC = "Factorising"
KEY = "quadratics.factorising"
VERSION = 1

BLOCKS = (
    ("A", "Understanding the pieces", 1, 5),
    ("B", "Searching monic quadratics", 6, 12),
    ("C", "Special forms and review", 13, 16),
    ("D", "Non-monic quadratics", 17, 24),
    ("E", "Reasoning and independent search", 25, 28),
    ("F", "The limits of factorisation", 29, 30),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Where do the three terms come from?",
     "factor_search.products factor_search.products "
     "factor_search.products factor_search.products",
     "Every question uses the same two brackets."),
    ("Just the middle terms",
     "factor_search.middle factor_search.middle "
     "factor_search.middle factor_search.middle",
     "Only two of the four products contain x. Find those two and combine them."),
    ("Just the constant",
     "factor_search.constant factor_search.constant "
     "factor_search.constant factor_search.explain",
     "The constant is the number term, with its sign."),
    ("Predict the signs",
     "factor_search.signs factor_search.signs "
     "factor_search.signs factor_search.signs",
     "Do not work out the numbers. Use the signs in each quadratic."),
    ("Finding the available pieces",
     "factor_search.pairs factor_search.pairs "
     "factor_search.pairs factor_search.pairs",
     "Search from 1 upwards. Stop when the pairs meet."),
    ("Which pair adds correctly?",
     "factor_search.pairs factor_search.pairs "
     "factor_search.pairs factor_search.explain",
     "The product stays the same. Look at how the sum changes."),
    ("Building the brackets",
     "factor_monic.positive factor_monic.positive "
     "factor_monic.positive factor_monic.positive",
     "Find two numbers with the right product and the right sum."),
    ("Both negative",
     "factor_monic.negative_middle factor_monic.negative_middle "
     "factor_monic.negative_middle factor_monic.error",
     "Look back at the last stage. What needs to change?"),
    ("Which pair has the right difference?",
     "factor_search.pairs factor_search.pairs "
     "factor_search.pairs factor_search.explain",
     "Subtract the smaller number in each pair from the larger one."),
    ("Opposite signs",
     "factor_monic.negative_constant factor_monic.negative_constant "
     "factor_monic.negative_constant factor_monic.negative_constant",
     "One number is positive and one is negative. Decide which is which."),
    ("Same pieces, different signs",
     "factor_monic.negative_constant factor_monic.negative_constant "
     "factor_monic.positive factor_monic.negative_middle",
     "The same two numbers work every time. Only the signs change."),
    ("Learning from an attempt",
     "factor_search.middle factor_search.attempt "
     "factor_search.attempt factor_search.attempt",
     "An attempt that fails still tells you what to try next."),
    ("When the two pieces are the same",
     "factor_search.products factor_monic.square "
     "factor_monic.square factor_search.explain",
     "The two numbers in a factor pair can be equal."),
    ("When the middle terms disappear",
     "factor_search.products factor_search.explain "
     "difference_squares.monic difference_squares.monic",
     "Look at what happens to the two x terms."),
    ("First look for a common factor",
     "factor_common.combined factor_search.fully "
     "factor_search.fully factor_search.explain",
     "Take out the highest common factor first. Then check whether you can go further."),
    ("Independent review",
     "factor_monic.negative_constant factor_monic.square "
     "factor_search.fully factor_search.explain",
     "Decide how to start each one."),
    ("More pieces at the front",
     "factor_search.leading factor_search.leading "
     "factor_search.leading factor_search.leading",
     "Look only at the first term in each bracket."),
    ("Cross-products",
     "factor_search.cross factor_search.cross "
     "factor_search.cross factor_search.cross",
     "Find the two products containing x, then combine them."),
    ("Two possible arrangements",
     "factor_search.leading factor_search.leading "
     "factor_search.arrangements factor_non_monic.positive",
     "Every question uses the same quadratic."),
    ("Four possible arrangements",
     "factor_search.leading factor_search.leading "
     "factor_search.arrangements factor_non_monic.positive",
     "Every question uses the same quadratic."),
    ("Positive coefficients independently",
     "factor_non_monic.positive factor_non_monic.positive "
     "factor_non_monic.positive factor_non_monic.positive",
     "List the pieces, try an arrangement and check the middle term."),
    ("Both constants negative",
     "factor_non_monic.signed factor_non_monic.signed "
     "factor_non_monic.signed factor_search.repair",
     "Look back at the last stage. What needs to change?"),
    ("Which sign wins?",
     "factor_search.cross factor_search.cross "
     "factor_search.cross factor_search.repair",
     "Work out both cross-products before you decide on the sign."),
    ("Opposite signs independently",
     "factor_non_monic.signed factor_non_monic.signed "
     "factor_non_monic.signed factor_non_monic.signed",
     "Check only the middle term each time you try an arrangement."),
    ("What should we try next?",
     "factor_search.repair factor_search.repair "
     "factor_search.repair factor_search.repair",
     "Use each attempt to decide what to do next."),
    ("Factorise fully",
     "factor_non_monic.common_first difference_squares.coefficient "
     "factor_non_monic.common_first difference_squares.common",
     "Look for more than one useful feature."),
    ("Finding every possibility",
     "factor_search.every_value factor_search.every_value "
     "factor_search.every_value factor_search.every_value",
     "Show how you know that you have found them all."),
    ("Mixed review",
     "factor_non_monic.positive factor_non_monic.signed "
     "factor_search.sides difference_squares.common",
     "Decide how to start each one."),
    ("What happens this time?",
     "factor_monic.positive factor_monic.positive "
     "factor_monic.positive factor_search.exhaust",
     "Keep a record of every pair you check."),
    ("What have we actually established?",
     "factor_search.exhaust factor_search.exhaust "
     "factor_search.exhaust factor_search.exhaust",
     "Decide exactly what each piece of working proves."),
)


def form_id(code):
    return "algebra." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Quadratic factorisation stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Quadratic factorisation position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Quadratic factorisation stage")
