"""Clearer words for a published question, chosen as it is printed.

Role: clean · Part of: questionbank · Pure

    plainer(ladder, version, line)    the same line, as a student should read it

A question's own words are part of its ID, so they can never be edited: saved
sheets and reviews would no longer match. The numbers here always come from the
question. A line that is not listed is printed as it was written.

To reword something, add (what it says, what it should say) to its edition and
give the stage a row in review_queue.REWORDED. Write for a 15 year old: short
sentences, and one instruction at a time. Keep words that an exam uses, and say
what they mean.
"""
from functools import lru_cache
import re


# ---- The words (editable) ----------------------------------------------

LINEAR = (
    # Stage 18
    (r"Three consecutive integers have a sum of (\d+)\. Find the smallest integer\.",
     r"Three consecutive whole numbers add up to \1. (Consecutive means in a "
     r"row, like 4, 5, 6.) Find the smallest number."),
    (r"The sum of three consecutive odd integers is (\d+)\. Find the largest of "
     r"the three integers\.",
     r"Three consecutive odd numbers add up to \1. (They are in a row, like "
     r"5, 7, 9.) Find the largest number."),
    # Stage 23
    (r"Construct a linear equation with this solution\.",
     r"Make up an equation that has this solution."),
    (r"Use a positive coefficient of x on each side\. The coefficients must "
     r"differ by (\d+)\. Show that your equation works\.",
     r"Put x on both sides. Both coefficients of x must be positive, and one "
     r"must be \1 more than the other. Show that your equation works."),
    # Stage 25
    (r"They obtain (x = -?\d+)\. Explain why this answer is invalid and state "
     r"the correct solution set\.",
     r"They get \1. Explain why x cannot have this value. How many solutions "
     r"does the equation have?"),
    # Stage 22
    (r"Consider the equation (.+)\.", r"Here is the equation \1."),
    (r"Does this equation have exactly the same solution\? Justify your answer\.",
     r"Does this equation have exactly the same solution? How do you know?"),
)

# The trees say win and lose. trees_paper.py prints the letters W and L.
GAMES = (r"Two independent games\. Win \(W\) or miss \(M\)\. "
         r"Win chances are (\d+/10) then (\d+/10)\. ")
YOU_PLAY = (r"You play two games. The probability that you win the first is \1. "
            r"The probability that you win the second is \2. "
            r"The games are independent. ")
W_AND_L = "W means win and L means lose. "
ORDERS = (
    ("WW", "win both games"), ("WM", "win the first game and lose the second"),
    ("MW", "lose the first game and win the second"), ("MM", "lose both games"))
COIN = r"(Toss a fair coin twice independently\. )"
SAME = r"Find the probability that "

TREES = (
    # Stage 2
    (COIN + r"A list reads ([HT, ]+)\. Which history is missing\? "
     r"Give its probability\.",
     r"\1Here are three of the four possible results: \2. What is the missing "
     r"one? Find its probability."),
    # Stage 4
    (COIN + r"List the routes for matching results and find their total chance\.",
     r"\1Write down every way that both tosses can be the same. "
     + SAME + "they are the same."),
    (COIN + r"List the routes for different results and find their total chance\.",
     r"\1Write down every way that the tosses can be different. "
     + SAME + "they are different."),
    (COIN + r"List the routes for at least one (head|tail) and find their total "
     r"chance\.",
     r"\1Write down every way to get at least one \2. "
     r"Find the probability of getting at least one \2."),
    # Stage 5
    (COIN + r"Write the histories beside the tips\. (Then complete .*)",
     r"\1Write the result at the end of each branch, such as HT. \2"),
    # Stages 6 to 8
    (r"Read the highlighted route \(W win, M miss\)\. Describe it and find its "
     r"chance\.",
     W_AND_L + "Describe the highlighted route in words. Find its probability."),
    (GAMES + r"Fill each question mark\.",
     YOU_PLAY + W_AND_L + "Work out the missing probabilities."),
    (r"Each fork has two outcomes\. Fill each question mark\.",
     r"Work out the missing probabilities."),
    # Stages 9 and 10
    *((GAMES + r"Draw and label a tree\. Find P\(%s\)\." % route,
       YOU_PLAY + "Draw a tree and label its branches. " + SAME
       + "you %s." % words) for route, words in ORDERS),
    *((GAMES + r"Find the chance of %s in order\." % route,
       YOU_PLAY + SAME + "you %s." % words) for route, words in ORDERS),
    # Stage 11
    (r"(Two independent lamps work with probabilities .*\. )Find the chance both "
     r"work \(W\) rather than fail \(F\)\.",
     r"\1" + SAME + "both lamps work."),
    # Stages 12 to 15
    (GAMES + r"Find the chance of exactly one win\.",
     YOU_PLAY + SAME + "you win exactly one game."),
    (GAMES + r"Find the chance of matching results\.",
     YOU_PLAY + SAME + "you win both games or lose both games."),
    (GAMES + r"Find the chance of different results\.",
     YOU_PLAY + SAME + "you win one game and lose the other."),
    (GAMES + r"List all routes with at least one win and add their chances\.",
     YOU_PLAY + "Write down every way to win at least one game. " + SAME
     + "you win at least one game."),
    (GAMES + r"Find the chance of at least one win using just one route\.",
     YOU_PLAY + SAME + "you win at least one game. "
     "Can you do it with only one route?"),
    # Stage 17
    (r"(A bag holds .* counters\. )Remove one (red|blue)\. What remains\? Find the "
     r"chance the next random draw is (red|blue)\.",
     r"\1A \2 counter is taken out and not put back. How many of each colour are "
     r"left? The next counter is picked at random. " + SAME + r"it is \3."),
    # Stage 20
    (r"(A team wins .* after a loss\. )Find the chance of one win\.",
     r"\1" + SAME + "they win exactly one game."),
    # Stage 22
    (r"A lock opens with chance (\d+/10) on each independent try\. Stop when it "
     r"opens or after three tries\. List all complete histories \(S opens, F "
     r"fails\)\. Are they equally likely\?",
     r"The probability that a lock opens is \1 on each try. The tries are "
     r"independent. You stop when it opens, or after three tries. S means it "
     r"opens and F means it doesn't. Write down every way this could go. Are "
     r"they all equally likely?"),
    # Stage 24
    (r"Each independent shot scores with chance (\d+/10)\. Stop on scoring\. How "
     r"much does allowing a third shot increase the chance of scoring compared "
     r"with two\?",
     r"The probability that you score is \1 on each shot. The shots are "
     r"independent. You stop when you score. You could be allowed two shots or "
     r"three. How much bigger is the probability of scoring with three?"),
    # Stage 28
    (r"An alarm rings on 9/10 of fire days and 1/10 of other days\. The "
     r"probability of fire is (\d+/100)\. Find the probability it rings\.",
     r"The probability of a fire is \1. If there is a fire, the probability that "
     r"the alarm rings is 9/10. If there isn't, it is 1/10. " + SAME
     + "the alarm rings."),
)

BEARINGS = (
    # Stage 5. On its own, the question has to say what to do.
    (r"The bearing of ([A-Z]) from ([A-Z])\.",
     r"Draw a line joining \2 and \1, and a north line, to show the bearing of "
     r"\1 from \2."),
    # Stages 11 and 12
    (r"(A route is \d+° (?:clockwise beyond (?:south|west)|west of north)\.)",
     r"\1 What is its bearing?"),
    # Stage 24
    (r"A student draws both legs of a two-stage journey starting from ([A-Z])\.",
     r"A journey has two parts. A student measures both of them from \1."),
    (r"When would that be correct, and when not\?",
     r"When is that right, and when is it wrong?"),
)

EXPANDING = (
    # Stage 16. Only one term is missing.
    (r"A student claims this is true for every value of x\.",
     r"A student says this is true for every value of x."),
    (r"Find a counterexample\. Then explain which terms the student has missed\.",
     r"Find a value of x that shows this is wrong. Which term has the student "
     r"missed?"),
    # Stage 24
    (r"Explain why checking one value of x is insufficient\.",
     r"Why is it not enough to try just one value of x?"),
    # Stage 25
    (r"Choose an efficient order of multiplication and explain your choice\.",
     r"Which two brackets will you multiply first? Explain why."),
)

FACTORISING = (
    # Stage 11
    (r"Check this proposed factorisation\.", r"A student factorised this."),
    (r"Explain the error and correct it\.",
     r"What did they get wrong? Correct it."),
    # Stage 12
    (r"Both sides have the form x plus a positive integer\. Find the two side "
     r"lengths\.",
     r"Each side is x plus a whole number. Find the two side lengths."),
    # Stage 20
    (r"State when your rearrangement is valid\.",
     r"When does your answer not work?"),
    (r"State all excluded values of x\.", r"Which values of x are not allowed?"),
)

QUADRATIC_BRACKETS = (
    # Stage 17
    (r"Two brackets multiply to give this leading term\. Find every possible pair "
     r"of positive front terms\.",
     r"Two brackets are multiplied. This is the first term of the answer. What "
     r"could the first term in each bracket be? Find every pair of positive "
     r"terms."),
    # Stage 30
    (r"Can this be factorised into integer brackets\? Justify your answer\.",
     r"Can this be factorised into brackets with whole numbers in them? How do "
     r"you know?"),
)

QUADRATIC_SOLVING = (
    # Stage 24
    (r"Investigate whether integer brackets can solve this equation\.",
     r"Can you solve this equation by factorising?"),
)

LINES = (
    # Stage 2
    (r"(Plot the points .+) on a 4-quadrant grid\.",
     r"\1 on a grid with all 4 quadrants."),
    (r"What do you notice about their positions\?",
     r"What do you notice about where they are?"),
    # Stage 13
    (r"Give the signed change in y for each unit increase in x\.",
     r"How much does y change when x goes up by 1? Put a minus sign if it goes "
     r"down."),
    # Stage 24
    (r"(Plot .+) on the grid and draw the horizontal and vertical construction "
     r"between them\.",
     r"\1 on the grid. Draw a right-angled triangle between them."),
)

AVERAGES = (
    # Stage 15
    (r"Can the total be determined\? Explain\.",
     r"Can they work out the total? Explain."),
    # Stage 16
    (r"A student says the missing number in (.+), x, with mean (\d+), must be \d+ "
     r"because the mean is \d+\.",
     r"The numbers \1 and x have a mean of \2. A student says x must be \2, "
     r"because the mean is \2."),
    (r"Check the conclusion and the reasoning\.",
     r"Is their answer right? Is their reason right?"),
    # Stages 20 and 22
    (r"How many observations are there\?", r"How many scores are there?"),
    (r"Write out the observations represented by this table\.",
     r"Use the table to write out the full list."),
    # Stage 24
    (r"Improve this into a comparison about (the .+), supported by numerical "
     r"evidence\.",
     r"What does that tell you about \1? Use numbers from the data."),
    # Stage 25
    (r"A student concludes that (.+)\.", r"A student says that \1."),
    (r"Use the data to assess this claim\.",
     r"Is the student right? Use the data to explain."),
    # Stage 28
    (r"Construct two different sets of five positive integers with the same mean "
     r"and median but different ranges\.",
     r"Write two different sets of five positive whole numbers. They need the same "
     r"mean and the same median, but different ranges."),
)

METHOD = (
    r"(A student crosses out .+) Is the answer correct\? Is the method valid\? "
    r"Explain\.",
    r"\1 Is the answer right? Is the method right? Explain.")
FRACTION_PROBLEMS = (
    METHOD,
    (r"(Find \d+ different fractions) strictly (between .+)", r"\1 \2"),
)

ESTABLISH = (
    (r"What can you establish about the (?:remaining|other) two angles\?",
     r"What can you say about the other two angles?"),
)

WORDS = {
    ("linear.full", 3): LINEAR,
    ("probability.trees", 1): TREES,
    ("bearings.full", 1): BEARINGS,
    ("expanding.full", 2): EXPANDING,
    ("factorising.full", 3): FACTORISING,
    ("quadratics.factorising", 1): QUADRATIC_BRACKETS,
    ("quadratics.solving", 1): QUADRATIC_SOLVING,
    ("straight_lines.equations", 1): LINES,
    ("averages.full", 1): AVERAGES,
    ("fractions.problems", 1): FRACTION_PROBLEMS,
    ("fractions.understanding", 1): (METHOD,),
    ("factors.full", 1): (
        (r"Is (\d+) prime\? Justify your answer\.",
         r"Is \1 prime? How do you know?"),),
    ("angles.foundations", 1): ESTABLISH,
    ("angles.triangles", 1): ESTABLISH,
}


@lru_cache(maxsize=None)
def patterns(ladder, version):
    return tuple((re.compile(said), better)
                 for said, better in WORDS.get((ladder, version), ()))


def plainer(ladder, version, line):
    for said, better in patterns(ladder, version):
        if said.fullmatch(line):
            return said.sub(better, line)
    return line
