"""Facts cards for the ladders that were split from longer ones.

Role: content · Part of: questionbank/facts · Pure

Each takes the rows of the long ladder's card that it needs, and adds its
own. What each part of a card means: cards.py. How to write one:
docs/FACTS_CARDS.txt.
"""

from .algebra import STRAIGHT_LINES
from .cards import (
    card, fact, group, idea, mistake, mistakes, row, rules, step, steps,
    table)
from .geometry import SIMILARITY
from .number import FRACTIONS, STANDARD_FORM


# ---- Standard form ---------------------------------------------------

WRITING, CALCULATING, READING = STANDARD_FORM.groups[:3]
NOT_YET, ADDED_POWERS = STANDARD_FORM.groups[3].facts

STANDARD_FORM_WRITING = card(
    "standard_form.writing",
    STANDARD_FORM.opening,
    WRITING,
    group("Powers of ten",
          fact("Multiply by 10", "4.07 times 10 = {40.7}",
               "Every digit moves one place {left}.",
               check="4.07*10 ~ 40.7"),
          fact("Divide by 10", "4.07 div 10 = {0.407}",
               "Every digit moves one place {right}.",
               check="4.07/10 ~ 0.407"),
          fact("The sign of the power",
               "10^0 = {1} quad quad 10^(-2) = {0.01}",
               "A negative power of 10 lies between {0} and 1.",
               check="10**0 ~ 1; 10**-2 ~ 0.01")),
    group("Comparing",
          fact("Powers first", "9.8 times 10^4 < 1.2 times 10^5",
               "For positive values, compare {powers} first, then the "
               "{numbers}."),
          fact("Small numbers", "6 times 10^(-8) < 6 times 10^(-5)",
               "$-8$ is {less} than $-5$."),
          fact("How many times as large?",
               "(3 times 10^5) div (3 times 10^2) = {1000}",
               "{Divide} one by the other.",
               check="3*10**5/(3*10**2) ~ 1000")),
    mistakes("Watch out", NOT_YET,
             mistake("Counting zeros, not digits", "5300 = 5.3 times 10^2",
                     "5300 = {5.3 times 10^3}",
                     check="5300 !~ 5.3*10**2; 5300 ~ 5.3*10**3")))

STANDARD_FORM_CALCULATING = card(
    "standard_form.calculating",
    rules("Three rules", *CALCULATING.facts),
    group("Why the operation matters",
          fact("Add like units", "3 times 10^2 + 2 times 10^2 = {5 times 10^2}",
               "Three hundreds plus two hundreds make {five} hundreds.",
               check="3*10**2+2*10**2 ~ 5*10**2"),
          fact("Multiply the units", "(3 times 10^2) times (2 times 10^2) = {6 times 10^4}",
               "Each hundred has two factors of 10. Together there are {four}.",
               check="3*10**2*2*10**2 ~ 6*10**4")),
    group("Putting it back in standard form",
          fact("Too large", "24 times 10^7 = {2.4 times 10^8}",
               "÷ 10 in front, so the power goes {up} 1.",
               check="24*10**7 ~ 2.4*10**8"),
          fact("Too small", "0.25 times 10^4 = {2.5 times 10^3}",
               "× 10 in front, so the power goes {down} 1.",
               check="0.25*10**4 ~ 2.5*10**3")),
    group("Rounding and calculators",
          fact("Calculator display", '"4.2E−6" = {4.2 times 10^(-6)}',
               "E means {times ten to the power}."),
          fact("Rounding", "3.7421 times 10^7 approx {3.74 times 10^7}",
               "Round the {number in front}. Check it is still below 10."),
          fact("Rounding up to ten", "9.96 times 10^5 approx {1.0 times 10^6}",
               "To 2 significant figures, 9.96 becomes {10}.")),
    mistakes("Watch out", ADDED_POWERS,
             mistake("Subtracting a negative", "10^5 div 10^(-3) = 10^2",
                     "10^5 div 10^(-3) = {10^8}",
                     check="10**5/10**-3 !~ 10**2; 10**5/10**-3 ~ 10**8")))

STANDARD_FORM_PROBLEMS = card(
    "standard_form.problems",
    rules("What the question needs",
          fact("Speed", '"time" = {"distance" / "speed"}',
               "Light: about $3 times 10^5$ km/s. For an echo, {halve} the "
               "time."),
          fact("Density", '"density" = {"population" / "area"}',
               "Find the {totals} first when regions are joined."),
          fact("Magnification", '"image length" / "actual length"',
               "Put both lengths in the {same unit} first.")),
    table("Small units",
          ("Prefix", "Means", "For example"),
          row("milli", "$10^({-3})$", "1 mm = $10^({-3})$ metres"),
          row("micro", "$10^({-6})$", "3 µm = $3 times 10^({-6})$ metres"),
          row("nano", "$10^({-9})$", "1 ns = $10^({-9})$ seconds")),
    group("Area, volume and estimates",
          fact("Square", "(4 times 10^(-3))^2 = {1.6 times 10^(-5)}",
               "Square {both} parts.", check="(4*10**-3)**2 ~ 1.6*10**-5"),
          fact("Cube", "(4 times 10^(-3))^3 = {6.4 times 10^(-8)}",
               "Cube {both} parts.", check="(4*10**-3)**3 ~ 6.4*10**-8"),
          fact("Estimate", "4.87 times 10^5 approx {5 times 10^5}",
               "Round to {one} significant figure first.")),
    group("Bounds",
          fact("Error interval",
               "{4.15 times 10^3} <= L < {4.25 times 10^3}",
               "For $4.2 times 10^3$ to {two significant figures}.",
               higher=True),
          fact("Largest quotient", 'a div b',
               "Use the {upper} bound of a and the {lower} bound of b.",
               higher=True)))


# ---- Fractions -------------------------------------------------------

EQUAL_VALUE, SAME_PIECES, OF_A_FRACTION = FRACTIONS.groups[0].facts
OF_AMOUNTS = FRACTIONS.groups[1]

FRACTIONS_UNDERSTANDING = card(
    "fractions.understanding",
    idea("Equal value", "2/3 = 8/{12}",
         "Multiply or divide the top and the bottom by {the same number}.",
         "$36/24 = {3/2}$", picture="fraction_grid",
         check="2/3 ~ 8/12; 36/24 ~ 3/2"),
    group("More than one whole",
          fact("To an improper fraction",
               "2 3/4 = (2 times 4 + 3)/4 = {11/4}",
               "How many {quarters} are there altogether?",
               check="2+3/4 ~ 11/4"),
          fact("To a mixed number", "17/5 = {3 2/5}",
               "$17 div 5 = 3$ remainder {2}.", check="17/5 ~ 3+2/5")),
    group("Which is larger?",
          fact("Compare", "5/8 = 15/24 quad quad 2/3 = {16/24}",
               "Make the {bottoms} the same.",
               check="5/8 ~ 15/24; 2/3 ~ 16/24"),
          fact("Same top", "3/8 {<} 3/5",
               "Eighths are {smaller} than fifths."),
          fact("In between", "2/5 < {9/20} < 1/2",
               "Use a {larger} common denominator: 8/20 and 10/20.",
               check="2/5 ~ 8/20; 1/2 ~ 10/20")),
    OF_AMOUNTS,
    mistakes("Watch out",
             mistake("Crossing out digits", "26/39 = 2/9", "26/39 = {2/3}",
                     check="26/39 !~ 2/9; 26/39 ~ 2/3"),
             mistake("Adding to both parts", "2/3 = 3/4", "2/3 = {4/6}",
                     check="2/3 !~ 3/4; 2/3 ~ 4/6")))

FRACTIONS_CALCULATING = card(
    "fractions.calculating",
    FRACTIONS.opening,
    group("To keep in mind", SAME_PIECES, OF_A_FRACTION,
          fact("Exchange one whole", "5 1/4 = 4 {5/4}",
               "One whole is {4/4}.", "$5 1/4 - 2 3/4 = {2 1/2}$",
               check="5+1/4 ~ 4+5/4; 5+1/4-(2+3/4) ~ 2+1/2"),
          fact("Signs", "-3/5 times (-10/9) = {2/3}",
               "Two negatives multiply to a {positive}.",
               check="-3/5*(-10/9) ~ 2/3")),
    FRACTIONS.groups[2])

FRACTIONS_PROBLEMS = card(
    "fractions.problems",
    rules("Fractions of what?",
          fact("What is left", "1 - 2/5 = {3/5}",
               "Find the fraction that {remains} first.",
               check="1-2/5 ~ 3/5"),
          fact("Then a fraction of that", "3/4 times 2/3 = {1/2}",
               "“Of the rest” means {multiply} by what was left.",
               check="3/4*2/3 ~ 1/2"),
          fact("Back to the start", '3/5 "of" square = 36',
               "Divide by {3} to find one fifth, then multiply by {5}.",
               "$36 div 3 times 5 = {60}$", check="36/3*5 ~ 60")),
    group("Comparing close fractions",
          fact("Distance from 1", "7/8 {<} 8/9",
               "7/8 is 1/8 away from 1. 8/9 is only {1/9} away.",
               higher=True),
          fact("A fraction over a fraction",
               "(a/b)/(c/d) = a/b times {d/c}",
               "The long line means {divide}.", higher=True,
               check="(a/b)/(c/d) ~ a/b*d/c")),
    group("Exact decimals",
          fact("Terminating", "0.375 = 375/1000 = {3/8}",
               "Use {place value}, then simplify.",
               check="375/1000 ~ 3/8"),
          fact("Recurring", "0.overline(27) = 27/99 = {3/11}",
               "Two digits repeat, so divide by {99}.", higher=True,
               check="27/99 ~ 3/11")),
    mistakes("Watch out",
             mistake("Adding both fractions of a whole",
                     "1/3 + 1/4 = 7/12",
                     "1/3 + {1/4 times 2/3} = {1/2}",
                     "1/3 is spent, then 1/4 of the rest.",
                     check="1/3+1/4*2/3 ~ 1/2")))


# ---- Straight lines --------------------------------------------------

PARALLEL, PERPENDICULAR, MIDPOINT = STRAIGHT_LINES.groups[2].facts

LINES_EQUATIONS = card(
    "straight_lines.equations",
    STRAIGHT_LINES.opening,
    STRAIGHT_LINES.groups[0],
    STRAIGHT_LINES.groups[1],
    group("Using an equation",
          fact("Is the point on it?", "(3, 7)",
               "Put {x = 3} into $y = 2 x + 1$. You get {7}, so it is.",
               check="2*3+1 ~ 7"),
          fact("Rearranging", "4 x - 2 y = 10 => y = {2 x - 5}",
               "Read m and c only when it starts {y =}.",
               check="4*x-2*(2*x-5) ~ 10"),
          PARALLEL))

LINES_PERPENDICULAR = card(
    "straight_lines.perpendicular",
    rules("At right angles, and halfway",
          fact("Perpendicular", "m_1 times m_2 = {-1}",
               "{Flip} it and {change the sign}.",
               "$2/3 -> {-3/2}$", check="2/3*-3/2 ~ -1"),
          MIDPOINT,
          fact("The other end", "A(1, 7), M(4, 3) => B {(7, -1)}",
               "Repeat the {movement} from A to M.",
               check="(1+7)/2 ~ 4; (7-1)/2 ~ 3")),
    steps("The perpendicular bisector of $(2, 1)$ and $(6, 9)$",
          step('"midpoint" = {(4, 5)}', "It passes through the {middle}.",
               check="(2+6)/2 ~ 4; (1+9)/2 ~ 5"),
          step("m = (9 - 1)/(6 - 2) = 2, quad m_2 = {-1/2}",
               "The {perpendicular} gradient.",
               check="(9-1)/(6-2) ~ 2; 2*-1/2 ~ -1"),
          step("5 = -1/2 (4) + c => c = {7}",
               "Put in the {midpoint}, not A or B.", check="-1/2*4+7 ~ 5")),
    group("Where lines cross",
          fact("Each other", "2 x + 1 = -2 x + 5",
               "Make the {right-hand sides} equal, then solve.",
               "$x = {1}$", check="2*1+1 ~ -2*1+5"),
          fact("The axes", "x = 0 quad quad y = 0",
               "Put $x = 0$ to cross the {y-axis}, and $y = 0$ to cross the "
               "{x-axis}."),
          fact("The triangle", 'A = 1/2 times {"base" times "height"}',
               "Use the two {intercepts}. Lengths are positive.")),
    group("Proving",
          fact("On one line", "m_(A B) = {m_(B C)}",
               "The {same} gradient, and a point in common."),
          fact("A right angle at B", "m_(A B) times m_(B C) = {-1}",
               "Find {both} gradients first.")))


# ---- Similarity ------------------------------------------------------

SIMILAR_LENGTHS = card(
    "similarity.lengths",
    idea("Same shape, different size", 'k = {"new length" / "old length"}',
         "Every length is {multiplied} by the same number. Every angle "
         "{stays the same}.", picture="triangle_in_triangle"),
    group("Scale factors",
          fact("Bigger", "12 div 8 = {3/2}", "More than 1: an {enlargement}.",
               check="12/8 ~ 3/2"),
          fact("Smaller", "8 div 12 = {2/3}", "Less than 1: a {reduction}.",
               check="8/12 ~ 2/3"),
          fact("Perimeter", '"perimeter" times {k}',
               "A perimeter is a {length}.")),
    SIMILARITY.groups[1],
    group("Are they similar?",
          fact("Triangles", '"equal angles"',
               "Two pairs of equal {angles} are enough."),
          fact("Other shapes", '"angles and sides"',
               "Equal angles {and} the {same scale factor} for every side.")),
    mistakes("Watch out",
             mistake("Adding instead", '"6 by 4" -> "8 by 6"',
                     '"6 by 4" -> {"9 by 6"}',
                     "Both sides × 1.5, not + 2.",
                     check="6*1.5 ~ 9; 4*1.5 ~ 6")))

SIMILAR_VOLUMES = card(
    "similarity.volumes",
    SIMILARITY.opening,
    SIMILARITY.groups[2],
    group("Going between them",
          fact("Lengths 2 : 3", '"areas" {4 : 9}', "{Square} each part."),
          fact("The same lengths", '"volumes" {8 : 27}',
               "{Cube} each part."),
          fact("The part left over", '"areas" 4 : 9 => {4 : 5}',
               "Small triangle to the {trapezium}: $9 - 4$.",
               check="9-4 ~ 5")),
    SIMILARITY.groups[3])


CARDS = (STANDARD_FORM_WRITING, STANDARD_FORM_CALCULATING,
         STANDARD_FORM_PROBLEMS, FRACTIONS_UNDERSTANDING,
         FRACTIONS_CALCULATING, FRACTIONS_PROBLEMS, LINES_EQUATIONS,
         LINES_PERPENDICULAR, SIMILAR_LENGTHS, SIMILAR_VOLUMES)
