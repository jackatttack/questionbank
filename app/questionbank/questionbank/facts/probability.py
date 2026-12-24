"""Facts cards for the Probability family.

Role: content · Part of: questionbank/facts · Pure

What each part of a card means: cards.py. How to write one:
docs/FACTS_CARDS.txt.
"""

from .cards import big, card, fact, group


FOUNDATIONS = card(
    "probability.foundations",
    big("Successful over possible", 'P("red") = {3/10}',
        "Count the outcomes you {want}, over {all} the outcomes there are.",
        picture="chance_bag"),
    group("Reading a probability",
          fact("The scale", "0 <= P <= 1",
               "0 is {impossible}. 1 is {certain}.",
               picture="chance_scale"),
          fact("A share", "0.35 = 35/100 = {35%}",
               "It means 35 in every {100}.", picture="chance_square",
               check="0.35 ~ 35/100"),
          fact("It adds up to 1", 'P("not" A) = {1 - P(A)}',
               "Something has to happen. To find a missing one, {subtract from "
               "1}.", "$1 - 0.4 - 0.35 = {0.25}$", picture="chance_strip",
               check="1-0.4-0.35 ~ 0.25")),
    group("Using a probability",
          fact("Find the part", '"part" = {P times "total"}',
               "The probability is the {share}.",
               "$0.15 times 80 = {12}$", check="0.15*80 ~ 12"),
          fact("Find the total", '"total" = {"part" div P}',
               "Or build up to {100%}.",
               "15% is 12, 5% is 4, 100% is {80}", check="12/0.15 ~ 80"),
          fact("Expected number", '"expected" = {P times "trials"}',
               "What happens {on average}. It is not a promise.",
               "$1/6 times 120 = {20}$", check="1/6*120 ~ 20")),
    group("When nobody tells you",
          fact("Relative frequency", '{"times it happened"/"number of trials"}',
               "Use it to {estimate} the probability."),
          fact("Evidence", '7/10 quad "or" quad 70/100',
               "The same proportion, but {more trials} are stronger "
               "evidence.")))

CARDS = (FOUNDATIONS,)
