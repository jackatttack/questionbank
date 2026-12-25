"""Fractions, percentages and ratio together: teaching plan (v1).

Role: plan · Part of: questionbank/number · Pure

Eighteen stages of problems where two or three of these meet. The skills
themselves are taught in Fractions, Percentages and the Ratio ladders. The
kinds of problem come from the multi-step part of docs/LESSON_IDEAS.txt, with
new numbers, contexts and wording. Stages 16 to 18 are Higher.
"""

TOPIC = "Fractions, percentages and ratio"
KEY = "number.mixed"
VERSION = 1
PREFIX = "number.mixed."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("The same share in different words", "compare compare share_error "
     "compare", "Write every share in the same form before you compare."),
    ("Two shares of one whole", "one_whole one_whole one_whole find_whole",
     "Both shares in each question are shares of the same whole."),
    ("A share of a share", "nested nested nested share_error",
     "Before each calculation, identify the whole."),
    ("Start from a ratio", "from_ratio from_ratio from_ratio from_ratio",
     "Use the ratio first. Then find the share you need."),
    ("Share it, then spend it", "spend spend spend spend",
     "Show each step of your working."),
    ("Round up or round down?", "rounding rounding rounding rounding",
     "Think about what your answer means before you round it."),
    ("The ratio gives the cost", "ratio_cost ratio_cost ratio_cost "
     "ratio_cost", "Find how much of each thing there is first."),
    ("Watch the units", "units units units units",
     "Change to the same unit first."),
    ("One change, then another", "two_changes two_changes two_changes "
     "share_error", "The second change is a share of the new amount."),
    ("Pay and overtime", "pay pay pay pay",
     "Work out each part of the pay on its own."),
    ("Buying and selling", "profit profit profit profit",
     "Percentage profit compares the profit with the cost."),
    ("Three shares in one question", "three_shares three_shares "
     "three_shares three_shares",
     "Keep a note of how much is left after each step."),
    ("Organise the groups", "groups groups groups groups",
     "A table or a diagram can help you keep track."),
    ("Only whole numbers will do", "whole_numbers whole_numbers "
     "whole_numbers whole_numbers",
     "You cannot have part of a person or part of a counter."),
    ("Mixed practice", "nested ratio_cost two_changes profit",
     "Decide what to find first."),
    ("Working back to the whole", "work_back work_back work_back work_back",
     "Write the amount you know as a share of the whole."),
    ("No total given", "no_total no_total no_total no_total",
     "Choose a convenient total or use fractions."),
    ("Challenge: shares with letters", "letters letters letters letters",
     "Challenge. Write an equation when you can."),
)


def form_id(code):
    return PREFIX + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid mixed number stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid mixed number position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
