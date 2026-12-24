"""Worded modelling stages for Linear equations.

Role: clean · Part of: questionbank/linear · Pure

Each situation preserves the equation, the meaning of x and the
expression for the quantity actually requested.
"""

from fractions import Fraction

from .linear_model import reduce_expression
from .linear_questions import problem, linear, term, display


# ---- Context questions ------------------------------------------------


def context(key, prompt, left, right, x, meaning,
            requested, answer, unit="", explanation=""):
    """Build a contextual question and verify the interpreted answer."""
    item = problem("model", key, left, right, expected=x)
    actual = reduce_expression(requested).at(x)
    if actual != Fraction(answer):
        raise ValueError("Incorrect contextual answer: " + prompt)

    final = str(actual) + (" " + unit if unit else "")
    item.update(
        prompt=[prompt],
        context=True,
        variable_meaning=meaning,
        requested_expression=requested,
        final_value=str(actual),
        unit=unit,
        result=final,
        solution=[
            item["expression"],
            "Let x represent %s. Solving gives x = %s. %s"
            % (meaning, x, explanation or ("The answer is " + final + ".")),
        ],
    )
    return item


def number_questions(r):
    pick = r.randint

    a = pick(2, 7)
    b = pick(3, 14)
    x = pick(4, 16)
    total = a * x + b
    first = context(
        "number",
        "I think of a number. I multiply it by %d and add %d. "
        "The result is %d. What was my number?" % (a, b, total),
        linear(a, b), total, x,
        "the original number", "x", x,
    )

    x = pick(5, 20)
    difference = pick(3, 12)
    total = 2 * x + difference
    second = context(
        "sum",
        "Two numbers have a sum of %d. The larger is %d more than "
        "the smaller. Find the larger number." % (total, difference),
        "x + (x + %d)" % difference, total, x,
        "the smaller number", linear(1, difference), x + difference,
        explanation="The larger number is %d." % (x + difference),
    )

    x = pick(5, 28)
    total = 3 * x + 3
    third = context(
        "consecutive",
        "Three consecutive integers have a sum of %d. "
        "Find the smallest integer." % total,
        "x + (x + 1) + (x + 2)", total, x,
        "the smallest integer", "x", x,
        explanation="The integers are %d, %d and %d." % (x, x + 1, x + 2),
    )

    x = 2 * pick(3, 18) + 1
    total = 3 * x + 6
    fourth = context(
        "consecutive",
        "The sum of three consecutive odd integers is %d. "
        "Find the largest of the three integers." % total,
        "x + (x + 2) + (x + 4)", total, x,
        "the smallest odd integer", linear(1, 4), x + 4,
        explanation="The integers are %d, %d and %d. The largest is %d."
        % (x, x + 2, x + 4, x + 4),
    )
    return [first, second, third, fourth]


def quantity_questions(r):
    pick = r.randint

    x = pick(5, 18)
    difference = pick(2, 8)
    total = 3 * x + difference
    first = context(
        "sum",
        "Amir and Jess collect cards. Jess has %d more than twice "
        "as many cards as Amir. Together they have %d cards. "
        "How many cards does Jess have?" % (difference, total),
        "x + (2*x + %d)" % difference, total, x,
        "the number of cards Amir has",
        linear(2, difference), 2 * x + difference, "cards",
        "Jess has %d cards." % (2 * x + difference),
    )

    # Teacher note (17 Dec): plain sharing needs no equation. Here the ratio
    # changes to equal numbers, so an equation does the work.
    first_ratio, second_ratio = r.choice([
        (2, 3), (2, 5), (3, 4), (3, 5), (4, 7), (5, 8)
    ])
    x = pick(3, 12)
    added = (second_ratio - first_ratio) * x
    second = context(
        "ratio",
        "Red and blue counters are in the ratio %d : %d. When %d more red "
        "counters are added, there are the same number of red and blue "
        "counters. How many blue counters are there?"
        % (first_ratio, second_ratio, added),
        "%s + %d" % (term(first_ratio), added),
        term(second_ratio), x,
        "the value of one ratio part",
        term(second_ratio), second_ratio * x, "counters",
        "There are %d blue counters." % (second_ratio * x),
    )

    x = pick(7, 18)
    extra = pick(2, 7)
    total = 5 * x + extra
    third = context(
        "ratio",
        "Initially, the numbers of red and blue beads are in the ratio "
        "2 : 3. Another %d red beads are added. There are now %d beads "
        "altogether. How many red beads are there now?" % (extra, total),
        "2*x + %d + 3*x" % extra, total, x,
        "one part of the original ratio",
        linear(2, extra), 2 * x + extra, "beads",
        "The original number of red beads was %d. There are now %d."
        % (2 * x, 2 * x + extra),
    )

    x = pick(6, 16)
    gap = pick(3, 8)
    total = x + (x + gap) + 2 * (x + gap)
    fourth = context(
        "sum",
        "Maya has some stickers. Leo has %d more stickers than Maya. "
        "Sam has twice as many stickers as Leo. Between them they have "
        "%d stickers. How many stickers does Sam have?" % (gap, total),
        "x + (x + %d) + 2*(x + %d)" % (gap, gap), total, x,
        "the number of stickers Maya has",
        "2*(x + %d)" % gap, 2 * (x + gap), "stickers",
        "Leo has %d stickers, so Sam has %d."
        % (x + gap, 2 * (x + gap)),
    )
    return [first, second, third, fourth]


def applied_questions(r):
    pick = r.randint

    x = 5 * pick(10, 24)
    difference = 5 * pick(2, 7)
    pens, pencils = r.sample(range(2, 7), 2)
    total = pens * x + pencils * (x - difference)
    first = context(
        "money",
        "A pencil costs %dp less than a pen. %d pens and %d pencils "
        "cost £%d.%02d altogether. Find the cost of one pencil in pence."
        % (difference, pens, pencils, total // 100, total % 100),
        "%s + %d*(x - %d)" % (term(pens), pencils, difference),
        total, x,
        "the price of a pen in pence",
        linear(1, -difference), x - difference, "pence",
        "One pencil costs %dp." % (x - difference),
    )

    x = pick(6, 15)
    years = x
    second = context(
        "ages",
        "Aisha is three times as old as Ben. In %d years, Aisha will "
        "be twice as old as Ben. How old is Aisha now?" % years,
        linear(3, years), "2*(x + %d)" % years, x,
        "Ben's current age",
        term(3), 3 * x, "years",
        "Aisha is currently %d years old." % (3 * x),
    )

    years = pick(3, 10)
    x = 2 * years
    third = context(
        "ages",
        "Noah is twice as old as Eva. %d years ago, Noah was three "
        "times as old as Eva. How old is Eva now?" % years,
        linear(2, -years), "3*(x - %d)" % years, x,
        "Eva's current age", "x", x, "years",
        "Eva is now %d years old." % x,
    )

    low_rate = pick(2, 5)
    high_rate = low_rate + pick(2, 5)
    low_fee = pick(3, 10)
    x = pick(4, 12)
    high_fee = low_fee + (high_rate - low_rate) * x
    cost = high_fee + low_rate * x
    fourth = context(
        "tariffs",
        "Bike hire company A charges £%d plus £%d per hour. "
        "Company B charges £%d plus £%d per hour. "
        "For how many hours do the two companies charge the same amount? "
        "Calculate this amount."
        % (high_fee, low_rate, low_fee, high_rate),
        linear(low_rate, high_fee), linear(high_rate, low_fee), x,
        "the number of hours",
        linear(low_rate, high_fee), cost, "pounds",
        "Both companies charge £%d for %d hours." % (cost, x),
    )
    fourth["result"] = "%d hours, £%d" % (x, cost)
    return [first, second, third, fourth]


def sections(random):
    yield "Numbers and relationships", number_questions(random)
    yield "Sharing and comparing quantities", quantity_questions(random)
    yield "Money, ages and competing costs", applied_questions(random)