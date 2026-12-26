"""Short reasoning tasks shared by homework and the facts reader.

Role: content · Part of: questionbank/worksheets · Pure

Each set has one question and explanation per level. Odd sheet numbers
use A, even numbers B. Keep both sets stable for saved answer keys.
"""

from . import reasoning_data, reasoning_number

LABELS = ("Start", "Connect", "Challenge")


# Short discussions for spare space after the last exercise. Each pair
# holds a student prompt and a teacher explanation. No extra stage numbers.
SET_A = {
    **reasoning_data.SET_A,
    **reasoning_number.SET_A,
    "standard_form.calculating": {
        "easy": (
            "Sam says 3 × 10⁴ + 2 × 10⁴ = 5 × 10⁸. Explain the mistake using "
            "the words ‘ten thousand’. What would the product be?",
            "Three lots of ten thousand plus two lots make five lots, or "
            "5 × 10⁴. Only the product adds the powers here, giving 6 × 10⁸."),
        "medium": (
            "A pupil writes 4 × 10⁵ + 3 × 10⁴ = 7 × 10⁵. Rewrite both amounts "
            "as multiples of ten thousand. How does that help you check the sum?",
            "40 lots plus 3 lots make 43 lots of ten thousand. "
            "43 × 10⁴ = 4.3 × 10⁵. The original sum treats the units as equal."),
        "hard": (
            "Two numbers in standard form have coefficients 4 and 3. Their product "
            "is 1.2 × 10⁸. Find three possible pairs of integer powers and "
            "explain what all your pairs have in common.",
            "The coefficients multiply to 12. Writing 12 as 1.2 × 10 raises "
            "the power by one, so the powers must sum to 7. Examples are "
            "(2, 5), (3, 4) and (8, −1)."),
    },
    "simultaneous.linear": {
        "easy": (
            "Two numbers add to 17 and differ by 5. Without finding both "
            "numbers, explain what adding the two equations would tell you.",
            "Write the larger number first in the subtraction. The smaller "
            "number cancels, leaving twice the larger number equal to 22."),
        "medium": (
            "Solve 3x + 2y = 16 and 2x + 3y = 14. Can you find the sum "
            "and the difference of the unknowns before finding either value?",
            "Adding gives 5x + 5y = 30, so x + y = 6. Subtracting gives "
            "x − y = 2. Combining these gives x = 4 and y = 2."),
        "hard": (
            "Choose a method for each pair and explain your first step. "
            "A. y = 2x − 1 and 3x + y = 14.    B. 3x + 2y = 16 and "
            "5x − 2y = 16. Solve both pairs.",
            "A. Substitute for y to get 5x = 15, so x = 3 and y = 5. "
            "B. Add to cancel the y terms. Then 8x = 32, so x = 4 and y = 2."),
    },
    "ratio.problems": {
        "easy": (
            "There are 3 red counters for every 5 blue counters. A pupil "
            "says three fifths of all the counters are red. Explain the mistake.",
            "The 5 counts blue counters only. There are 8 parts altogether, "
            "so three eighths are red."),
        "medium": (
            "The ratio of red to blue counters is 3 : 5. Could there be "
            "exactly 42 counters? Give the nearest possible totals either side.",
            "Whole counters come in groups of 8 because 3 : 5 is in simplest "
            "form. The possible totals either side of 42 are 40 and 48."),
        "hard": (
            "Red and blue counters are in the ratio 3 : 5. Adding four of "
            "each gives a ratio of 2 : 3. How many were there originally? "
            "Explain why the ratio changed even though the difference stayed fixed.",
            "The difference was two original parts but is now one new part. "
            "Each new part is twice as large. Red rose from three original "
            "parts to four, so one original part is 4. There were 12 + 20 = 32."),
    },
    "percentages.full": {
        "easy": (
            "Which is greater, 25% of 48 or 50% of 24? Explain without a calculator.",
            "They are equal. A quarter of 48 and half of 24 are both 12."),
        "medium": (
            "A £60 coat is reduced to £45. A pupil divides 15 by 45 to find the "
            "percentage decrease. Which amount should they use and why?",
            "Compare the £15 saving with the original £60. The decrease is "
            "15 ÷ 60 = 0.25, or 25%."),
        "hard": (
            "A price rises by 20% and then falls by 20%. Does it return to the "
            "starting price? Explain for any positive price.",
            "The second change acts on a larger amount. The combined multiplier "
            "is 1.2 × 0.8 = 0.96, so the price falls by 4% overall."),
    },
    "fractions.calculating": {
        "easy": (
            "A pupil adds two fifths and one fifth to get three tenths. "
            "Explain the mistake using the size of each piece.",
            "The pieces are still fifths. Counting two pieces and one more "
            "gives three fifths. Changing to tenths would halve each piece."),
        "medium": (
            "Is one half plus two fifths greater or less than 1? "
            "Explain how far the sum is from 1.",
            "Two fifths is four tenths, one tenth short of a half. "
            "The sum is nine tenths, so it falls short by one tenth."),
        "hard": (
            "Starting with three quarters, multiply by two thirds and then "
            "divide by one half. Do those steps cancel? What would you "
            "divide by instead to get back to three quarters?",
            "The product is one half, so the result is 1. To undo "
            "multiplication by two thirds, divide by two thirds."),
    },
    "indices.full": {
        "easy": (
            "A pupil says 3⁴ means 3 × 4. Write the product it really represents. "
            "How many multiplication signs do you need?",
            "3⁴ = 3 × 3 × 3 × 3 = 81. Four factors need three multiplication signs."),
        "medium": (
            "Explain why 5⁰ is 1 by working out 5³ ÷ 5³ in two different ways.",
            "Any non-zero number divided by itself gives 1. Subtracting "
            "the indices gives 5⁰, so 5⁰ = 1."),
        "hard": (
            "A pupil claims that raising 16 to the power three quarters gives "
            "12. What operation did they use instead? Find the correct value.",
            "They multiplied by three quarters. The fourth root of 16 is 2. "
            "Cubing it gives 8."),
    },
}


SET_B = {
    **reasoning_data.SET_B,
    **reasoning_number.SET_B,
    "standard_form.calculating": {
        "easy": (
            "Two pupils get 6 × 10³ and 6 × 10⁶. One worked out "
            "3 × 10³ + 3 × 10³. Could the other have multiplied those "
            "same numbers? Explain.",
            "The sum is 6 × 10³. The product is 9 × 10⁶ because both "
            "coefficients must be multiplied. Neither pupil has that product."),
        "medium": (
            "A pupil writes 8 × 10⁻³ − 2 × 10⁻⁴ = 6 × 10⁻³. "
            "Use the same power of ten for both terms to correct the answer.",
            "The first term is 80 × 10⁻⁴. Taking away 2 × 10⁻⁴ leaves "
            "78 × 10⁻⁴, which is 7.8 × 10⁻³."),
        "hard": (
            "A number with coefficient 2 in standard form is divided by one "
            "with coefficient 5. The result is 4 × 10⁻³. Give two possible "
            "pairs of powers, numerator first.",
            "2 ÷ 5 = 0.4, so the quotient before adjusting is 0.4 × 10⁻². "
            "The first power minus the second is −2. Examples are (1, 3) "
            "and (−4, −2)."),
    },
    "simultaneous.linear": {
        "easy": (
            "Given 4x + y = 19 and 4x − y = 5, which operation finds y "
            "without finding x? Explain the sign.",
            "Subtract the second equation from the first. The x terms cancel "
            "and y − (−y) = 2y, so 2y = 14 and y = 7."),
        "medium": (
            "Solve 2x + 3y = 18 and 4x + 5y = 32. Which equation would "
            "you double? Explain why that helps.",
            "Double the first to get 4x + 6y = 36. Subtracting the second "
            "leaves y = 4, so x = 3."),
        "hard": (
            "Solve x = 3y + 2 and 2x − y = 19. Then replace the second "
            "equation with 2x − 6y = 4. What changes?",
            "Substitution gives 5y = 15, so y = 3 and x = 11. The replacement "
            "is twice the first equation rearranged. Every point on that line works."),
    },
    "ratio.problems": {
        "easy": (
            "A box contains only blue and yellow beads. Two sevenths are "
            "blue. A pupil gives the blue to yellow ratio as 2 : 7. Correct it.",
            "The seven parts include both colours. Five parts are yellow, "
            "so blue to yellow is 2 : 5."),
        "medium": (
            "Red and blue counters are in the ratio 6 : 9. A pupil says "
            "there cannot be 25 counters because 25 is not a multiple of 15. "
            "Do you agree?",
            "No. The simplest ratio is 2 : 3. Five groups of five give "
            "10 red and 15 blue counters, which have the required ratio."),
        "hard": (
            "Red and blue beads are in the ratio 2 : 5. Adding six red beads "
            "changes the ratio to 4 : 7. How many blue beads are there? "
            "Which quantity stays fixed?",
            "The blue count stays fixed. Rewrite the ratios as 14 : 35 and "
            "20 : 35. Six extra red beads match six parts, so there are 35 blue beads."),
    },
    "percentages.full": {
        "easy": (
            "Find 15% of £80 in two ways. How could knowing 10% help you?",
            "10% is £8 and 5% is £4, giving £12. Alternatively subtract "
            "5% from 20%, giving £16 − £4 = £12."),
        "medium": (
            "A score rises from 40 to 50 and later falls back to 40. "
            "Are the percentage changes the same size?",
            "The rise is 10 out of 40, or 25%. The fall is 10 out of 50, "
            "or 20%. The starting score changes."),
        "hard": (
            "After a 20% discount, a bicycle costs £240. A pupil adds 20% "
            "to get the old price. Explain why that fails and find the old price.",
            "£240 represents 80% of the old price. Divide by 0.8 to get £300. "
            "The missing £60 is 25% of the discounted price."),
    },
    "fractions.calculating": {
        "easy": (
            "A whole bar is cut into eight equal pieces. Five eighths are "
            "left. You eat one eighth of the original bar. What fraction "
            "is left? Give two equivalent answers.",
            "Four of the eight pieces remain. Four eighths is one half."),
        "medium": (
            "A pupil says a third plus a quarter is two sevenths. "
            "Show why the answer must be greater than a half.",
            "A third is greater than a quarter, so the sum exceeds two "
            "quarters. In twelfths it is four plus three, giving seven twelfths."),
        "hard": (
            "How many portions of three eighths of a litre can be poured "
            "from two and a quarter litres? Explain without using a reciprocal.",
            "Two and a quarter litres is eighteen eighths. Three eighths "
            "fit into eighteen eighths six times, so there are six portions."),
    },
    "indices.full": {
        "easy": (
            "Which is larger, 2⁵ or 5²? Explain why swapping the base "
            "and the power changes the calculation.",
            "Five factors of 2 give 32. Two factors of 5 give 25. "
            "The base tells you which number is repeated, so 2⁵ is larger."),
        "medium": (
            "A pupil claims 2⁻³ = −8. Continue the pattern 2², 2¹, 2⁰ "
            "to show what happens as the power decreases.",
            "Divide by 2 each time. After 4, 2 and 1 come one half, "
            "one quarter and one eighth. All the values stay positive."),
        "hard": (
            "Which is larger, 27 to the power two thirds or 32 to the "
            "power three fifths? Explain without a calculator.",
            "The cube root of 27 is 3, giving 3² = 9. The fifth root of "
            "32 is 2, giving 2³ = 8. The first value is larger."),
    },
}


def discussion(key, level, number):
    """Return the same prompt and explanation for both halves of a sheet."""
    tasks = SET_A if number % 2 else SET_B
    return tasks.get(key, {}).get(level)
