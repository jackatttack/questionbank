"""Number teaching cards: factors, fractions, percentages and surds.

Role: content · Part of: questionbank/teaching_cards · Pure
"""
from fractions import Fraction

from .teaching_card import Card


NUMBER_CORE = (
    Card("primes", "factors.full", "Prime numbers",
         "Which, if any, are prime?\nHow do you know?",
         ("Is 87 prime", "87 is prime", "Is 89 prime")),
    Card("hcf", "factors.full", "HCF & LCM",
         "Find the HCF and LCM\nof these two numbers.", ("36 and 90",)),
    Card("pick_powers", "factors.full", "HCF & LCM",
         "Find the HCF and LCM.\nDon't work out A or B first.",
         ("2⁴ × 5 … 2² × 5²", "80 and 100")),
    Card("add_fractions", "fractions.calculating", "Adding fractions",
         "What is the total?", ("3/5 + 1/4", "1/4 + 3/5")),
    Card("add_mixed", "fractions.calculating", "Adding mixed numbers",
         "Give your answer as a mixed number.",
         ("1 2/3 + 2 1/2", "2 1/2 + 1 2/3")),
    Card("multiply", "fractions.calculating", "Multiplying fractions",
         "Give your answer in its simplest form.", ("2/3 × 3/5", "3/5 × 2/3")),
    Card("divide", "fractions.calculating", "Dividing fractions",
         "Give your answer in its simplest form.", ("3/5 ÷ 2/3",)),
    Card("build", "percentages.full", "Percentage of an amount",
         "Work it out without a calculator.", ("35% of 60", "35% of £60")),
    Card("one_factor", "percentages.full", "One multiplier",
         "What number multiplies the original price?", ("Increase by 20%",)),
    Card("sale_pair", "percentages.full", "Two sales",
         "What percentage does each shop take off?", ("× 0.8", "× 0.2")),
    Card("price_return", "percentages.full", "The return journey",
         "What is the percentage change each way?",
         ("£48 to £60", "£60 to £48")),
    Card("reverse", "percentages.full", "Reverse percentages",
         "What was the price before the sale?", ("30% off … £84",), 2),
    Card("change", "percentages.full", "Percentage change",
         "Will you finish where you started?\nWhat will you have?",
         ("£100. It rises by 50%, then falls by 50%",)),
    Card("interest", "percentages.full", "Simple or compound?",
         "How much with each type of interest?\nHow far apart are the two totals?",
         ("£160 at 50%", "50% a year")),
    Card("surds", "surds.full", "Surds", "Simplify fully.", ("√117",)),
    Card("root_groups", "surds.full", "Equal lengths",
         "How long is the whole strip?", ("2√13 + 3√13",)),
    Card("hidden_root", "surds.full", "A hidden match",
         "Can these lengths be collected?", ("√52 + √13",)),
    Card("root_square", "surds.full", "Length and area",
         "What is the total length?\nWhat is the area of the square?",
         ("√13 + √13", "√13 × √13")),
    Card("root_pair", "surds.full", "Opposite signs",
         "Expand and simplify.", ("(5 + √13)(5 - √13)",)),
    Card("rationalise", "surds.full", "A root on the bottom",
         "Simplify, so that there is\nno root on the bottom.", ("26/(√13)",), 2),
)


def interest_blocks(start=160, rate=Fraction(1, 2), years=4):
    """One row per year including year zero. Principal first, then each gain."""
    simple = compound = (start,)
    yield simple, compound
    for _ in range(years):
        simple += (start * rate,)
        compound += (sum(compound) * rate,)
        yield simple, compound