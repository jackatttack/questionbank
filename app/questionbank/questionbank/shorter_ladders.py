"""Ladders made shorter, and long ladders split into smaller ones.

Role: plan · Part of: questionbank/ladders · Pure

    Right-angled trigonometry v2     22 stages, from 34
    Simplifying expressions v3       26 stages, from 40
    Linear simultaneous equations v2 32 stages, from 40

    Standard form     72 stages into 31, 23 and 13
    Fractions         45 stages into 17, 17 and 11
    Straight lines    44 stages into 29 and 14
    Similarity        40 stages into 19 and 21

shorter.py explains the rows. The reasons are in docs/LADDER_LENGTHS.txt.
"""

from . import fraction_ladder, similarity, simplifying_v2
from . import simultaneous_linear, standard_form, straight_lines_v2, trig_right
from .shorter import Part, Shorter


def stages(first, last):
    """These stages of the long ladder, as they are."""
    return tuple(range(first, last + 1))


# ---- Right-angled trigonometry ---------------------------------------

TRIGONOMETRY = Shorter(trig_right, 2, (
    ("Naming the sides", "1.1 2.1 3.1 2.3",
     "Mark H opposite the right angle. Of the two remaining sides, O is "
     "opposite the marked angle and A is beside it. Label P and Q."),
    4,
    5,
    ("Choosing sine, cosine or tangent", "6.1 7.1 7.3 6.4",
     "Use SOH CAH TOA. Choose sine, cosine or tangent."),
    ("Building the relationship", "8.1 9.2 10.3 10.4",
     "Write the sine, cosine or tangent relationship for each triangle. Use "
     "the angle and lengths you are given."),
    11,
    ("An unknown under the line", "12.1 12.2 12.3 13.4",
     "Write an equation for x. Stop before solving."),
    ("Multiplying to find x", "14.1 15.1 15.3 15.4",
     "Multiply both sides by the number under x. Use degree mode, and give "
     "one decimal place if the answer is not exact."),
    16,
    ("Dividing to find x", "18.1 19.1 19.3 19.4",
     "Multiply both sides by x first, then divide. Use degree mode, and "
     "give one decimal place if the answer is not exact."),
    20,
    21,
    ("From a ratio back to an angle", "22.1 22.4 23.2 23.3",
     "Find each acute angle."),
    24,
    ("Finding an angle in a triangle", "25.1 25.3 26.2 26.4",
     "Write the ratio, then find the marked angle to one decimal place."),
    27,
    28,
    ("The height of a trapezium", "29.1 30.1 30.2 30.4",
     "Lengths are in cm. Give heights to 1 decimal place."),
    31,
    32,
    33,
    34,
))


# ---- Simplifying expressions -----------------------------------------

SIMPLIFYING = Shorter(simplifying_v2, 3, (
    ("Adding like terms", "1.1 1.3 2.1 2.3",
     "Simplify. Count how many of the letter there are."),
    3,
    ("Subtracting like terms", "4.1 4.3 5.1 5.3",
     "Simplify. Work from left to right. A letter on its own is 1 of that "
     "letter."),
    6,
    ("Letters and numbers together", "7.1 7.4 8.1 8.3",
     "Simplify. Collect the letters, and collect the numbers separately."),
    ("Two letters", "9.1 9.3 10.1 10.4",
     "Simplify. Collect each letter separately, and any numbers."),
    ("Negative answers and starts", "11.1 11.3 12.1 12.3",
     "Simplify. Keep each sign with the term that follows it."),
    ("Cancelling and mixed signs", "13.1 13.4 14.1 14.3",
     "Simplify. Collect each type of term. Some of them may cancel."),
    15,
    16,
    17,
    ("Find the mistake, find the missing term", "18.1 18.2 18.4 38.4",
     "Explain each mistake. Then find each missing term."),
    19,
    20,
    ("Writing and multiplying", "21.1 21.3 22.1 22.3",
     "Write each product without a multiplication sign. Put the number "
     "first."),
    ("The same letter again", "23.1 23.3 25.1 25.3",
     "Simplify. Multiply any numbers first, then write the letters as a "
     "power."),
    ("Different letters together", "24.1 24.3 26.1 26.3",
     "Simplify. Multiply the numbers, then the letters. Use powers for "
     "repeated letters."),
    27,
    ("Dividing terms", "28.1 28.3 29.2 29.4",
     "Simplify. Divide the numbers, then cancel any letter on both sides "
     "of ÷."),
    30,
    ("What does the power cover?", "35.1 35.2 31.2 31.4",
     "Simplify. A power outside a bracket applies to everything inside it."),
    32,
    ("Areas and perimeters", "33.1 33.4 36.3 36.4",
     "Check which one each question asks for."),
    34,
    39,
    40,
))


# ---- Linear simultaneous equations -----------------------------------

SIMULTANEOUS = Shorter(simultaneous_linear, 2, (
    ("Pairs that make an equation true", "1.1 1.3 2.1 2.4",
     "Every question uses the same equation. In a pair such as (6, 4), the "
     "first number is x and the second is y."),
    3,
    4,
    5,
    ("Which terms match?", "7.1 7.2 7.3 6.4",
     "Find the matching terms. Say if you would add or subtract to eliminate "
     "them. If nothing matches, say so. Do not solve."),
    8,
    ("One unknown, then the other", "9.1 9.3 10.2 10.4",
     "For the first two pairs, eliminate one letter and stop after finding "
     "the other. For the last two, use the given value of x to find y."),
    ("Solve each pair", "11.1 11.2 11.3 12.4",
     "Solve each pair of simultaneous equations. Give both values and check "
     "your answers."),
    ("Signs after elimination", "13.1 13.2 14.1 14.3",
     "Solve each pair. Take care with the signs."),
    15,
    16,
    ("Multiply every term", "17.1 17.2 18.2 18.4",
     "What happens to an equation when you have two or three of everything?"),
    19,
    20,
    21,
    ("Multiply both equations", "22.2 22.3 23.1 23.4",
     "Multiply to make the matching coefficients equal in size. Write the "
     "new terms or equations. Stop before solving."),
    24,
    25,
    26,
    ("Put them in order, then solve", "27.2 27.4 28.2 28.4",
     "Write the x term, then the y term, then the number on the right. If "
     "there are two equations, solve them."),
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
))

# ---- Standard form, in three -----------------------------------------

STANDARD_FORM = (
    Part(standard_form, "standard_form.writing", "Writing standard form",
         stages(1, 22) + (
        ("Writing standard form: practice", "23"),
    ) + stages(24, 34)),
    Part(standard_form, "standard_form.calculating",
         "Calculating in standard form", stages(35, 53) + (
        ("Calculating in standard form: practice", "54"),
    ) + stages(55, 58) + (
        ("Calculating with a calculator: practice", "65"),
    )),
    Part(standard_form, "standard_form.problems", "Using standard form",
         stages(59, 64) + (
        ("Using standard form: practice 1", "66"),
        ("Using standard form: practice 2", "67"),
    ) + stages(68, 71) + (
        ("Using standard form: practice 3", "72"),
    )),
)


# ---- Fractions, in three ---------------------------------------------

FRACTIONS = (
    Part(fraction_ladder, "fractions.understanding",
         "Understanding fractions", stages(1, 17)),
    Part(fraction_ladder, "fractions.calculating",
         "Calculating with fractions", stages(18, 34)),
    Part(fraction_ladder, "fractions.problems", "Fraction problems",
         stages(35, 45)),
)


# ---- Straight lines, in two ------------------------------------------

STRAIGHT_LINES = (
    Part(straight_lines_v2, "straight_lines.equations",
         "Equations of straight lines", stages(1, 19) + (
        ("Reading an equation from a graph", "20.1 20.2 21.1 21.4",
         "Find the equation of each line. Explain your answer to the last "
         "question."),
    ) + stages(22, 29) + (
        ("Equations of straight lines: review", "30"),
    )),
    Part(straight_lines_v2, "straight_lines.perpendicular",
         "Perpendicular lines and midpoints", stages(31, 41) + (
        ("Perpendicular lines and midpoints: review", "42"),
        43, 44,
    )),
)


# ---- Similarity, in two ----------------------------------------------

SIMILARITY = (
    Part(similarity, "similarity.lengths", "Similar shapes: lengths",
         stages(1, 19)),
    Part(similarity, "similarity.volumes",
         "Similar shapes: areas and volumes", stages(20, 40)),
)

SHORTENED = (TRIGONOMETRY, SIMPLIFYING, SIMULTANEOUS)
PARTS = STANDARD_FORM + FRACTIONS + STRAIGHT_LINES + SIMILARITY
LADDERS = SHORTENED + PARTS
