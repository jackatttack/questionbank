"""Fractions Q49-68: quantities, complements and reverse reasoning.

Role: clean · Part of: questionbank/fractions · Pure

A fractional operator and its complement share one mathematical model.
The given quantity may represent the whole, the selected share or
the remaining share. Public drawings contain only authorised givens.
"""

from fractions import Fraction
from math import gcd
from random import Random

from . import fraction_plan
from .fraction_model import representation, reduced
from .fraction_questions import question, notation, working, illustration


# ---- Exact quantity relationships ------------------------------------

def quantity_model(a, b, whole):
    if type(a) is not int or type(b) is not int:
        raise TypeError("Expected integer fraction components")
    if a <= 0 or b <= 0:
        raise ValueError("Expected a positive fraction")

    whole = Fraction(whole)

    if whole <= 0:
        raise ValueError("Expected a positive whole")

    unit = whole / b
    selected = unit * a

    model = {
        "fraction": representation(a, b),
        "whole": reduced(whole),
        "unit_value": reduced(unit),
        "selected": reduced(selected),
    }

    if a <= b:
        model["remaining"] = reduced(whole - selected)

    return model


def format_amount(value, unit=""):
    value = Fraction(value)

    if unit == "£":
        pennies = value * 100
        if pennies.denominator != 1:
            raise ValueError("Money must have an exact penny value")

        if value.denominator == 1:
            return "£%d" % value.numerator

        pounds, pence = divmod(pennies.numerator, 100)
        return "£%d.%02d" % (pounds, pence)

    return str(value) + (" " + unit if unit else "")


def amount_figure(a, b, known, value, unit="", teaching=False):
    if a >= b:
        return None

    if known not in ("whole", "selected", "remaining"):
        raise ValueError("Unknown given quantity")

    return illustration(
        {
            "shape": "quantity_bar",
            "parts": b,
            "selected_parts": a,
            "known": known,
            "known_value": reduced(value),
            "unit": unit,
        },
        role="supporting",
        teaching=teaching,
    )


def completed_figure(model, unit):
    fraction = model["fraction"]
    if fraction["numerator"] >= fraction["denominator"]:
        return None

    return {
        "shape": "completed_quantity_bar",
        "parts": fraction["denominator"],
        "selected_parts": fraction["numerator"],
        "unit_value": model["unit_value"],
        "whole": model["whole"],
        "selected": model["selected"],
        "remaining": model["remaining"],
        "unit": unit,
    }


# ---- Forward operators -----------------------------------------------

def forward(a, b, whole, prompt=None, unit="", support=False,
            multiply=False):
    whole = Fraction(whole)
    model = quantity_model(a, b, whole)
    unit_value = whole / b
    answer = unit_value * a

    if multiply:
        code = "mul.integer"
        default = "Calculate %s × %s." % (notation(a, b), whole)
    else:
        code = "amount.unit" if a == 1 else "amount.non_unit"
        default = "Find %s of %s." % (notation(a, b), whole)

    model.update({
        "task": "forward",
        "requested": "selected",
        "unit": unit,
        "value": reduced(answer),
    })

    steps = [
        "Divide the amount into %d equal parts." % b,
        "%s ÷ %d = %s" % (whole, b, unit_value),
    ]

    if a != 1:
        steps.append(
            "Take %d parts." % a
        )
        steps.append(
            "%s × %d = %s" % (unit_value, a, answer)
        )

    if a > b:
        steps.append(
            "The fraction is greater than one, "
            "so the result exceeds the original amount."
        )

    final = format_amount(answer, unit)

    if answer.denominator != 1 and not unit:
        integer, remainder = divmod(answer.numerator, answer.denominator)
        if integer:
            final = "%s = %d %s" % (
                answer, integer,
                notation(remainder, answer.denominator),
            )

    steps.append(final)

    return question(
        code,
        prompt or default,
        format_amount(answer, unit),
        model,
        working(*steps),
        figure=amount_figure(a, b, "whole", whole, unit, support),
        explanation_figure=completed_figure(model, unit),
    )


def remaining(a, b, whole, prompt, unit, support=False):
    if not 0 < a < b:
        raise ValueError("Expected a proper fraction")

    whole = Fraction(whole)
    model = quantity_model(a, b, whole)
    amount = whole * Fraction(a, b)
    answer = whole - amount

    model.update({
        "task": "remaining",
        "requested": "remaining",
        "unit": unit,
        "value": reduced(answer),
    })

    return question(
        "amount.remaining",
        prompt,
        format_amount(answer, unit),
        model,
        working(
            "The fraction remaining is 1 - %s = %s."
            % (notation(a, b), notation(b - a, b)),
            "One part is %s ÷ %d = %s."
            % (whole, b, whole / b),
            "One part remains." if b - a == 1
            else "%d parts remain." % (b - a),
            *(
                ["%s × %d = %s" % (whole / b, b - a, answer)]
                if b - a > 1 else []
            ),
            "Alternatively, subtract %s from %s."
            % (format_amount(amount, unit), format_amount(whole, unit)),
            format_amount(answer, unit),
        ),
        figure=amount_figure(a, b, "whole", whole, unit, support),
        explanation_figure=completed_figure(model, unit),
    )


# ---- Reverse operators -----------------------------------------------

def reverse(a, b, known_value, prompt=None, unit="",
            known="selected", support=False):
    if not 0 < a < b:
        raise ValueError("Expected a proper fraction")

    if known not in ("selected", "remaining"):
        raise ValueError("Expected a known part")

    known_value = Fraction(known_value)
    count = a if known == "selected" else b - a
    one = known_value / count
    whole = one * b

    model = quantity_model(a, b, whole)
    model.update({
        "task": "reverse",
        "known": known,
        "known_value": reduced(known_value),
        "requested": "whole",
        "unit": unit,
        "value": reduced(whole),
    })

    steps = []

    if known == "remaining":
        steps.append(
            "The missing fraction is 1 - %s = %s."
            % (notation(a, b), notation(b - a, b))
        )
        if count == 1:
            steps.append(
                "The missing part is worth %s."
                % format_amount(known_value, unit)
            )
        else:
            steps.append(
                "The %d missing parts total %s."
                % (count, format_amount(known_value, unit))
            )
    else:
        if count == 1:
            steps.append(
                "One part is worth %s." % format_amount(known_value, unit)
            )
        else:
            steps.append(
                "The %d known parts total %s."
                % (count, format_amount(known_value, unit))
            )

    if count > 1:
        steps.append(
            "One part is %s ÷ %d = %s."
            % (known_value, count, one)
        )

    steps.extend([
        "The whole contains %d parts." % b,
        "%s × %d = %s" % (one, b, whole),
        format_amount(whole, unit),
    ])

    if prompt is None:
        prompt = (
            "%s of a number is %s. Find the number."
            % (notation(a, b), known_value)
        )

    return question(
        "amount.reverse",
        prompt,
        format_amount(whole, unit),
        model,
        working(*steps),
        figure=amount_figure(
            a, b, known, known_value, unit, support
        ),
        explanation_figure=completed_figure(model, unit),
    )


# ---- Comparing quantities --------------------------------------------

def comparison(left, right, prompt=None, unit="", labels=("A", "B")):
    a, b, first = left
    c, d, second = right

    first_value = Fraction(a * first, b)
    second_value = Fraction(c * second, d)
    difference = abs(first_value - second_value)

    if first_value == second_value:
        winner = "equal"
        result = "Equal at " + format_amount(first_value, unit) + "."
    else:
        winner = labels[0] if first_value > second_value else labels[1]
        if unit == "£":
            other = labels[1] if winner == labels[0] else labels[0]
            result = "%s saves %s more than %s." % (
                winner, format_amount(difference, unit), other
            )
        else:
            result = "%s is greater by %s." % (
                winner, format_amount(difference, unit)
            )

    if prompt is None:
        prompt = (
            "A is %s of %d. B is %s of %d. "
            "Compare A and B and find the difference."
            % (notation(a, b), first, notation(c, d), second)
        )

    model = {
        "task": "compare_amounts",
        "left": quantity_model(a, b, first),
        "right": quantity_model(c, d, second),
        "labels": list(labels),
        "winner": winner,
        "difference": reduced(difference),
        "unit": unit,
    }

    steps = [
        "%s = %d ÷ %d × %d = %s"
        % (labels[0], first, b, a, format_amount(first_value, unit)),
        "%s = %d ÷ %d × %d = %s"
        % (labels[1], second, d, c, format_amount(second_value, unit)),
    ]

    if difference:
        steps.append(
            "%s - %s = %s"
            % (
                max(first_value, second_value),
                min(first_value, second_value),
                difference,
            )
        )
    else:
        steps.append("The difference is zero.")

    steps.append(result)

    return question(
        "amount.compare",
        prompt,
        result,
        model,
        working(*steps),
    )


# ---- Stage 13: unit fractions ----------------------------------------

def unit_stage(total, denominator, numerator):
    return [
        forward(1, 2, total, support=True),
        forward(1, 3, total, support=True),
        forward(1, denominator, total),
        forward(numerator, denominator, total),
    ]


# ---- Stage 14: fractional and improper results ------------------------

def non_unit_stage(a, b, whole, offset, c, d, second, large, base):
    return [
        forward(a, b, whole, support=True),
        forward(a, b, whole + offset),
        forward(c, d, second),
        forward(large, b, base, multiply=True),
    ]


# ---- Stage 15: the requested quantity --------------------------------

def remaining_stage(first, second, route):
    a, b, money = first
    c, d, tank = second
    e, f, distance = route

    return [
        remaining(
            a, b, money,
            "A pupil spends %s of £%d. How much money remains?"
            % (notation(a, b), money),
            "£", True,
        ),
        remaining(
            c, d, tank,
            "A tank contains %d litres of water. "
            "%s of the water drains away. How much remains?"
            % (tank, notation(c, d)),
            "litres",
        ),
        forward(
            e, f, distance,
            "A journey is %d km long. Find %s of the distance."
            % (distance, notation(e, f)),
            "km",
        ),
        remaining(
            e, f, distance,
            "A route is %d km long. A runner completes %s of it. "
            "How much further must the runner travel?"
            % (distance, notation(e, f)),
            "km",
        ),
    ]


# ---- Stage 16: inverse and complement --------------------------------

def reverse_stage(a, b, known, capacity):
    fraction = notation(a, b)
    return [
        reverse(a, b, known, support=True),
        reverse(
            a, b, known,
            "A tank is %s full and contains %d litres. "
            "Find its capacity."
            % (fraction, known),
            "litres", support=True,
        ),
        remaining(
            a, b, capacity,
            "A full tank contains %d litres. "
            "It loses %s of its water. How much remains?"
            % (capacity, fraction),
            "litres",
        ),
        reverse(
            a, b, known,
            "A tank is %s full. It needs another %d litres "
            "to fill it. Find its capacity."
            % (fraction, known),
            "litres", known="remaining",
        ),
    ]


# ---- Stage 17: independent comparisons -------------------------------

def compare_stage(first, equal, inverse, applied):
    a, b, known = inverse
    left, right = applied
    p, q, money_a = left
    r, s, money_b = right

    return [
        comparison(*first),
        comparison(*equal),
        reverse(
            a, b, known,
            "After giving away %s of a collection of cards, "
            "a student has %d cards left. "
            "How many cards were in the original collection?"
            % (notation(a, b), known),
            "cards", known="remaining",
        ),
        comparison(
            left, right,
            "Amir saves %s of £%d. Beth saves %s of £%d. "
            "Compare their savings and find the difference."
            % (
                notation(p, q), money_a,
                notation(r, s), money_b,
            ),
            "£", ("Amir", "Beth"),
        ),
    ]


# ---- Reference set ---------------------------------------------------

def reference():
    return [
        unit_stage(36, 9, 4),
        non_unit_stage(3, 5, 40, 2, 7, 8, 36, 7, 30),
        remaining_stage(
            (3, 5, 40),
            (2, 3, 60),
            (3, 7, 84),
        ),
        reverse_stage(3, 5, 24, 75),
        compare_stage(
            ((3, 4, 40), (2, 3, 54)),
            ((3, 5, 40), (2, 3, 36)),
            (3, 8, 35),
            ((4, 7, 84), (5, 8, 80)),
        ),
    ]


# ---- Controlled seeded variation ------------------------------------

PAIRS = (
    (2, 3), (3, 4), (2, 5), (3, 5), (4, 5),
    (5, 6), (2, 7), (3, 7), (4, 7), (5, 7),
    (3, 8), (5, 8), (7, 8), (4, 9), (5, 9),
)


def generated(rng):
    denominator = rng.choice((4, 5, 6, 7, 8, 9, 10, 12))
    multiple = 6 * denominator // gcd(6, denominator)
    total = multiple * rng.randint(2, 5)

    unit = unit_stage(
        total, denominator, rng.randint(2, denominator - 1)
    )

    a, b = rng.choice(PAIRS)
    c, d = rng.choice(PAIRS)
    whole = b * rng.randint(5, 13)

    non_unit = non_unit_stage(
        a, b, whole, rng.randint(1, b - 1),
        c, d, d * rng.randint(3, 8) + rng.randint(1, d - 1),
        a + b, b * rng.randint(4, 14),
    )

    def integer_amount(low, high):
        p, q = rng.choice(PAIRS)
        return p, q, q * rng.randint(low, high)

    contexts = remaining_stage(
        integer_amount(5, 18),
        integer_amount(8, 24),
        integer_amount(6, 15),
    )

    p, q = rng.choice(PAIRS)
    known = p * (q - p) * rng.randint(2, 6)
    capacities = [
        q * multiple
        for multiple in range(5, 21)
        if q * multiple != Fraction(known * q, q - p)
        and q * multiple != Fraction(known * q, p)
    ]
    capacity = rng.choice(capacities)

    reverse_rows = reverse_stage(p, q, known, capacity)

    for _ in range(100):
        left = integer_amount(3, 12)
        right = integer_amount(3, 12)
        x = Fraction(left[0], left[1])
        y = Fraction(right[0], right[1])

        if (x - y) * (x * left[2] - y * right[2]) < 0:
            first = (left, right)
            break
    else:
        raise ValueError("Could not construct contrasting quantities")

    (u, v), (w, z) = rng.sample(PAIRS, 2)
    shared = u * w * rng.randint(1, 4)
    equal = (
        (u, v, shared * v // u),
        (w, z, shared * z // w),
    )

    p, q = rng.choice(PAIRS)
    inverse = (p, q, (q - p) * rng.randint(4, 16))

    for _ in range(100):
        left = integer_amount(5, 16)
        right = integer_amount(5, 16)

        if (
            left[:2] != right[:2]
            and left[2] != right[2]
            and Fraction(left[0] * left[2], left[1])
            != Fraction(right[0] * right[2], right[1])
        ):
            applied = (left, right)
            break
    else:
        raise ValueError("Could not create a savings comparison")

    return [
        unit,
        non_unit,
        contexts,
        reverse_rows,
        compare_stage(first, equal, inverse, applied),
    ]


def signatures(groups):
    return [
        tuple(item["prompt"])
        for rows in groups
        for item in rows
    ]


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    if seed == 0:
        groups = reference()
    else:
        reserved = set(signatures(reference()))

        for attempt in range(300):
            rng = Random("fractions.quantities.%d.%d" % (seed, attempt))
            groups = generated(rng)
            visible = signatures(groups)

            if len(set(visible)) == 20 and reserved.isdisjoint(visible):
                break
        else:
            raise ValueError("Could not construct fresh quantity stages")

    for offset, rows in enumerate(groups):
        stage = offset + 13
        title = fraction_plan.STAGES[stage - 1][0]

        if len(rows) != 4:
            raise ValueError("Expected four questions in " + title)

        for position, item in enumerate(rows, 1):
            expected = fraction_plan.expected_form(stage, position)
            if item["form"] != expected:
                raise ValueError(
                    "Unexpected form in %s: %s instead of %s"
                    % (title, item["form"], expected)
                )

        yield title, rows