"""Facts cards for the Probability family.

Role: content · Part of: questionbank/facts · Pure

What each part of a card means: cards.py. How to write one:
docs/FACTS_CARDS.txt.
"""

from .cards import card, fact, group, idea, mistake, mistakes


FOUNDATIONS = card(
    "probability.foundations",
    idea("Successful over possible", 'P("red") = {3/10}',
         "Count the outcomes you {want}, over {all} the outcomes there are. "
         "They must be {equally likely}.",
         picture="chance_bag"),
    group("What a probability tells you",
          fact("The scale", "0 <= P <= 1",
               "0 is {impossible}. 1 is {certain}.",
               picture="chance_scale"),
          fact("It adds up to 1", 'P("not" A) = {1 - P(A)}',
               "{Take from 1}: $1 - 0.4 - 0.35 = {0.25}$", picture="chance_strip",
               check="1-0.4-0.35 ~ 0.25")),
    group("Using a probability",
          fact("Find the part", '"part" = {P times "total"}',
               "0.15 of 80 counters are red.",
               "$0.15 times 80 = {12}$", check="0.15*80 ~ 12"),
          fact("Find the total", '"total" = {"part" div P}',
               "Or build up to {100%}.",
               "15% is 12, 5% is 4, 100% is {80}", check="12/0.15 ~ 80"),
          fact("Expected number", '"expected" = {P times "trials"}',
               "{On average}. Not a promise.",
               "$0.2 times 50 = {10}$", check="0.2*50 ~ 10")),
    group("When nobody tells you the probability",
          fact("Relative frequency",
               '{"times it happened"/"number of trials"}',
               "An {estimate}. 7 heads out of 10 could be luck. 70 out of 100 "
               "is the same share, but {stronger evidence} that a coin is "
               "biased.", picture="same_share")),
    mistakes("Watch out",
             mistake("“It does or it doesn’t”",
                     'P("rain") = 0.5',
                     'P("rain") = {"needs evidence"}',
),
             mistake("Then take a red counter out", 'P("red") = 3 \\/ 10 "again"',
                     'P("red") = {2 \\/ 9}',
                     check="(3-1)/(10-1) ~ 2/9")))


TREES = card(
    "probability.trees",
    idea("Tell the story", '"red then blue" = {3/5 times 2/4}',
         "Three red, two blue. Draw twice without replacement. "
         "After red, {four} counters remain, including {two blue}.", panel="3/5 times 2/4 = {6/20}"),
    group("Read a tree",
          fact("One fork", 'p + q = {1}', "Use the branches from {one point}."),
          fact("One history", '"AND" arrow {times}', "{Multiply} along a route."),
          fact("Different histories", '"OR" arrow {+}', "{Add} routes that cannot happen together.")),
    group("One of each",
          fact("Red then blue", '3/5 times 2/4 = {6/20}', "Remove {red} first.", check="3/5*2/4 ~ 6/20"),
          fact("Blue then red", '2/5 times 3/4 = {6/20}', "Remove {blue} first.", check="2/5*3/4 ~ 6/20"),
          fact("Either order", '6/20 + 6/20 = {12/20}', "Count {both} orders.", check="6/20+6/20 ~ 12/20")),
    group("Choose a shorter route",
          fact("At least one", '1 - P("none")', "Subtract the chance of {no successes} from 1."),
          fact("Stop on success", 'S, F S, F F S, F F F',
               "With up to three tries, {stop} each path at its first success.")),
    mistakes("Check the model",
             mistake("Replacing a red before drawing again", 'P(R) = 2/4', 'P(R) = {3/5}'),
             mistake("Two fair tosses, exactly one head", '1/4', '{2/4}', "HT or TH.", check="1/4 !~ 2/4")))


CARDS = (FOUNDATIONS, TREES)
