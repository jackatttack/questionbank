"""Fractions Q113-132: division, interpretation and operation choice.

Role: clean · Part of: questionbank/fractions · Pure

Measurement division and ordinary rational arithmetic share exact
values but retain different teaching explanations. Contexts distinguish
a complete group count from the exact rational quotient.
"""

from fractions import Fraction
from random import Random
from math import gcd

from . import fraction_plan
from . import fraction_products as products
from . import fraction_additive as additive
from . import fraction_multiplication as multiplication
from .fraction_arithmetic import part, mixed, written, expression
from .fraction_model import value, reduced, measurement_division
from .fraction_questions import question, working, illustration


# ---- Division and reciprocal questions --------------------------------

def reciprocal(source, mixed_input=False):
    answer = products.reciprocal(source)
    original = written(source, mixed_input)
    result = written(answer)

    steps = []
    if original != written(source):
        steps.append(original + " = " + written(source))

    steps.extend([
        "Interchange the numerator and denominator.",
        result,
        "Check: %s × %s = 1" % (written(source), result),
    ])

    item = question(
        "div.reciprocal",
        "Find the reciprocal of " + original + ".",
        result,
        {
            "task": "reciprocal",
            "source": source,
            "value": answer,
            "mixed_input": mixed_input,
        },
        working(*steps),
    )
    item["calculator"] = "non_calculator"
    return item


def divide(family, left, right, mixed_numbers=False, prediction=False):
    model = products.product(left, right, "÷")
    calculation = expression([left, right], ["÷"], mixed_numbers)
    result = written(model["value"], mixed_numbers)

    model["mixed_input"] = mixed_numbers
    model["mixed_answer"] = mixed_numbers

    instruction = (
        "Calculate. Give a mixed number where appropriate."
        if mixed_numbers else "Calculate and simplify."
    )

    steps = []

    if prediction:
        instruction = (
            "Predict whether the answer is greater or smaller than "
            "the first number. Then calculate."
        )
        if not value(left) > 0 or not 0 < value(right) < 1:
            raise ValueError("Prediction needs a positive proper divisor")

        steps.append(
            "Dividing a positive number by a fraction between zero "
            "and one makes the answer greater."
        )
        model["prediction"] = "greater"
        result = "Greater. " + result

    if family == "signed":
        same_sign = (value(left) < 0) == (value(right) < 0)
        steps.append(
            "The signs are the same, so the quotient is positive."
            if same_sign else
            "The signs differ, so the quotient is negative."
        )

    steps.extend(products.calculation_steps(
        model,
        mixed_input=mixed_numbers,
        mixed_answer=mixed_numbers,
    ))

    item = question(
        "div." + family,
        instruction + " " + calculation,
        result,
        model,
        working(*steps),
    )

    item["prompt"] = [instruction, calculation]
    item["expression"] = calculation
    item["calculator"] = "non_calculator"
    return item


# ---- Measurement division ---------------------------------------------

def measurement(amount, portion, purpose):
    model = measurement_division(amount, portion)
    full = model["complete_portions"]
    remainder = model["remaining_units"]
    group = model["units_per_portion"]
    available = model["available_units"]
    denominator = model["units_per_whole"]
    result = written(model["quotient"], True)

    model["task"] = "measurement"
    model["purpose"] = purpose

    drawing = {
        "shape": "measurement_division",
        "amount": amount,
        "portion": portion,
    }

    explanation = dict(
        drawing,
        shape="completed_measurement_division",
        complete_portions=full,
        remaining_units=remainder,
        units_per_whole=denominator,
        units_per_portion=group,
        fraction_of_portion=model["fraction_of_portion"],
    )

    steps = [
        "Use equal units of 1/%d." % denominator,
        "%s contains %d of these units."
        % (written(amount), available),
        "Each portion contains %d unit%s."
        % (group, "" if group == 1 else "s"),
    ]

    if remainder:
        steps.append(
            "%d × %d + %d = %d"
            % (full, group, remainder, available)
        )
    else:
        steps.append(
            "%d ÷ %d = %d" % (available, group, full)
        )

    if purpose == "exact":
        if remainder:
            raise ValueError("Expected complete portions")

        prompt = "How many portions of size %s fit into %s?" % (
            written(portion), written(amount)
        )
        code = "div.capacity"
        steps.append("%d complete portions fit." % full)

    elif purpose == "explain":
        if not remainder or full < 1:
            raise ValueError("Expected a complete and a partial portion")

        prompt = (
            "Use the diagram to explain why %s ÷ %s "
            "is between %d and %d. Find its exact value."
            % (written(amount), written(portion), full, full + 1)
        )
        code = "div.why"

        steps.extend([
            "One complete portion fits."
            if full == 1 else "%d complete portions fit." % full,
            "The remaining amount is %s of the original whole."
            % written(model["remaining_amount"]),
            "This is %s of another portion."
            % written(model["fraction_of_portion"]),
            "%s ÷ %s = %s"
            % (written(amount), written(portion), result),
        ])

    elif purpose == "complete":
        if not remainder:
            raise ValueError("A remainder is required for interpretation")

        prompt = (
            "A ribbon is %s m long. Each decoration needs %s m of ribbon. "
            "How many complete decorations can be made? "
            "How much ribbon is left?"
            % (written(amount, True), written(portion))
        )
        code = "div.capacity"

        result = "%d complete decorations, %s m left." % (
            full, written(model["remaining_amount"])
        )

        steps.extend([
            "The exact quotient is %s." % written(model["quotient"], True),
            "Only complete decorations can be made.",
            "%d × %s = %s m"
            % (full, written(portion), full * value(portion)),
            "%s - %s = %s m"
            % (
                written(amount),
                full * value(portion),
                written(model["remaining_amount"]),
            ),
            result,
        ])
    else:
        raise ValueError("Unknown measurement interpretation")

    item = question(
        code,
        prompt,
        result,
        model,
        working(*steps),
        figure=illustration(
            drawing,
            role="essential" if purpose == "explain" else "supporting",
            teaching=purpose != "complete",
        ),
        explanation_figure=explanation,
    )
    item["calculator"] = "non_calculator"
    return item


# ---- Related teaching groups ------------------------------------------

def sharing_stage(first, integer_a, second, integer_b):
    rows = [
        divide("by_integer", first, part(integer_a)),
        divide("into_integer", part(integer_a), first),
        divide("by_integer", second, part(integer_b)),
        divide("into_integer", part(integer_b), second, prediction=True),
    ]

    rows[0]["prompt"][0] = (
        "A quantity is shared equally. Find the amount in each share."
    )

    rows[0]["teaching_steps"].insert(0, {
        "kind": "text",
        "value": (
            "Divide the quantity into %d equal parts and take one."
            % integer_a
        ),
    })

    return rows


def ordinary_stage(left, right, ribbon, length, final):
    return [
        divide("proper", left, right),
        divide("proper", right, left),
        measurement(ribbon, length, "complete"),
        divide("proper", *final),
    ]


def mixed_stage(first, second, signed_left, signed_right):
    return [
        divide("mixed", *first, mixed_numbers=True),
        divide("mixed", *second, mixed_numbers=True),
        divide("signed", signed_left, signed_right),
        divide(
            "signed",
            signed_left,
            part(
                -signed_right["numerator"],
                signed_right["denominator"],
            ),
        ),
    ]


def operation_stage(left, right):
    if not 0 < value(right) < value(left) < 1:
        raise ValueError("Expected two decreasing proper fractions")

    rows = [
        additive.add("different", left, right),
        additive.subtract("different", left, right),
        multiplication.multiply("proper", left, right),
        divide("proper", left, right),
    ]

    results = [value(row["fraction_model"]["value"]) for row in rows]

    if len(set(results)) != 4:
        raise ValueError("The comparison needs four distinct answers")

    first = rows[0]
    first["prompt"][0] = (
        "Before calculating these four answers, predict which will "
        "be greatest and which will be smallest. Then calculate."
    )

    greatest = results.index(max(results))
    smallest = results.index(min(results))
    names = ("addition", "subtraction", "multiplication", "division")

    rows[-1]["fraction_model"]["comparison"] = {
        "greatest": names[greatest],
        "smallest": names[smallest],
        "answers": [reduced(number) for number in results],
    }

    rows[-1]["teaching_steps"].append({
        "kind": "text",
        "value": (
            "Comparing all four results, %s gives the greatest answer "
            "and %s gives the smallest."
            % (names[greatest], names[smallest])
        ),
    })

    return rows


# ---- Reference material ----------------------------------------------

def reference():
    return [
        [
            measurement(part(3, 4), part(1, 8), "exact"),
            reciprocal(part(3, 5)),
            reciprocal(mixed(2, 1, 4), True),
            measurement(part(3, 4), part(1, 2), "explain"),
        ],
        sharing_stage(part(3, 4), 3, part(5, 6), 4),
        ordinary_stage(
            part(2, 3), part(4, 5),
            mixed(3, 3, 4), part(1, 2),
            (part(14, 15), part(7, 10)),
        ),
        mixed_stage(
            (mixed(2, 1, 4), mixed(1, 1, 2)),
            (mixed(3, 3, 5), mixed(1, 7, 20)),
            part(-5, 6), part(10, 9),
        ),
        operation_stage(part(3, 4), part(2, 5)),
    ]


# ---- Controlled variation --------------------------------------------

def proper_pairs(maximum=10):
    return [
        part(a, b)
        for b in range(2, maximum + 1)
        for a in range(1, b)
        if gcd(a, b) == 1
    ]


def understanding_stage(rng):
    amount = rng.choice([
        part(a, b)
        for b in range(3, 9)
        for a in range(2, b)
        if gcd(a, b) == 1
    ])

    denominator = amount["denominator"]
    portion = part(1, denominator * rng.choice((1, 2, 3)))

    for _ in range(100):
        d = rng.randint(4, 12)
        a = rng.randint(3, d - 1)
        b = rng.randint(2, a - 1)

        if a % b and gcd(a, d) == 1:
            partial_amount = part(a, d)
            partial_portion = reduced(Fraction(b, d))
            break
    else:
        raise ValueError("Could not create partial-group reasoning")

    return [
        measurement(amount, portion, "exact"),
        reciprocal(rng.choice(proper_pairs(10))),
        reciprocal(multiplication.mixed_choice(rng), True),
        measurement(partial_amount, partial_portion, "explain"),
    ]


def integer_stage(rng):
    fractions = proper_pairs(10)

    first = rng.choice([
        item for item in fractions
        if item["numerator"] >= 2
    ])
    integer_a = first["numerator"]

    for _ in range(100):
        second = rng.choice(fractions)
        integer_b = rng.randint(2, 9)

        if (
            second != first
            and (Fraction(integer_b) / value(second)).denominator > 1
        ):
            break
    else:
        raise ValueError("Could not construct a non-integer quotient")

    return sharing_stage(first, integer_a, second, integer_b)


def proper_stage(rng):
    fractions = proper_pairs(10)
    left, right = sorted(rng.sample(fractions, 2), key=value)

    for _ in range(200):
        length = rng.choice([
            part(1, 2), part(1, 3), part(1, 4),
            part(2, 3), part(3, 4), part(2, 5),
        ])
        ribbon = multiplication.mixed_choice(rng)
        quotient = value(ribbon) / value(length)

        if (
            quotient.denominator > 1
            and 2 < quotient < 12
            and measurement_division(ribbon, length)["units_per_whole"] <= 24
        ):
            break
    else:
        raise ValueError("Could not construct full portions and remainder")

    for _ in range(200):
        x, y = rng.sample(proper_pairs(16), 2)
        model = products.product(x, y, "÷")

        if (
            products.cancellation_count(model) > 0
            and value(model["value"]).denominator > 1
        ):
            break
    else:
        raise ValueError("Could not construct cancellation in division")

    return ordinary_stage(left, right, ribbon, length, (x, y))


def mixed_divisors(rng, cancellation=False):
    for _ in range(300):
        left = multiplication.mixed_choice(rng)
        right = multiplication.mixed_choice(rng)

        if value(left) <= value(right):
            continue

        model = products.product(left, right, "÷")

        if value(model["value"]).denominator == 1:
            continue

        if cancellation and not products.cancellation_count(model):
            continue

        return left, right

    raise ValueError("Could not construct mixed-number division")


def signed_stage(rng):
    left = rng.choice(proper_pairs(12))
    right = multiplication.mixed_choice(rng)

    return mixed_stage(
        mixed_divisors(rng),
        mixed_divisors(rng, cancellation=True),
        part(-left["numerator"], left["denominator"]),
        right,
    )


def comparison_stage(rng):
    for _ in range(300):
        left, right = sorted(
            rng.sample(proper_pairs(10), 2),
            key=value,
            reverse=True,
        )

        if left["denominator"] == right["denominator"]:
            continue

        a, b = value(left), value(right)
        if len({a + b, a - b, a * b, a / b}) == 4:
            return operation_stage(left, right)

    raise ValueError("Could not select four distinct operation results")


BUILDERS = (
    understanding_stage,
    integer_stage,
    proper_stage,
    signed_stage,
    comparison_stage,
)


def signature(item):
    return tuple(item["prompt"])


def sections(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    original = reference()
    reserved = {
        signature(item)
        for group in original
        for item in group
    }

    seen = set()

    for offset, builder in enumerate(BUILDERS):
        stage = 29 + offset
        title = fraction_plan.STAGES[stage - 1][0]

        if seed == 0:
            rows = original[offset]
        else:
            for attempt in range(300):
                rng = Random(
                    "fractions.division.%d.%d.%d"
                    % (stage, seed, attempt)
                )
                rows = builder(rng)
                visible = {signature(item) for item in rows}

                if (
                    len(visible) == 4
                    and visible.isdisjoint(reserved)
                    and visible.isdisjoint(seen)
                ):
                    break
            else:
                raise ValueError("Could not construct " + title)

        for position, item in enumerate(rows, 1):
            expected = fraction_plan.expected_form(stage, position)

            if item["form"] != expected:
                raise ValueError(
                    "Incorrect placement in %s: %s"
                    % (title, item["form"])
                )

            identity = signature(item)
            if identity in seen:
                raise ValueError("Repeated division prompt")

            seen.add(identity)

        yield title, rows