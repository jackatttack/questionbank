"""Finding lengths using right-angled trigonometry.

Role: plan, generate · Part of: questionbank/trigonometry · Pure

Numerical rehearsal precedes each rearrangement.
Displayed givens determine every answer.
Intermediate trigonometric values retain full precision.
"""

from fractions import Fraction as F
from math import cos, radians, sin, tan

from . import trig_triangle as triangle
from . import trig_equations as equations
from . import trig_foundations as opening
from . import ladder_kit
from .claim_check import judgement


FIRST_STAGE = 14
PREFIX = opening.PREFIX
FUNCTIONS = {"sin": sin, "cos": cos, "tan": tan}
ANGLES = (28, 30, 32, 35, 38, 40, 42, 48, 50, 52, 55, 58, 60)
LENGTHS = tuple(range(4, 25))
ROTATIONS = (0, 90, 180, 270)
FRACTIONS = (F(1, 2), F(1, 4), F(3, 4), F(1, 5),
             F(2, 5), F(3, 5), F(4, 5))

STAGES = (
    ("Multiplying to find x",
     "Solve each equation without a calculator.",
     ("number_top",)*4),
    ("Using a trigonometric value",
     "Use degree mode. Find x to one decimal place.",
     ("trig_top",)*4),
    ("Finding a missing length",
     "Write an equation, then find x to one decimal place.",
     ("length_top", "length_top", "length_top", "check_length_top")),
    ("What changes when x moves?",
     "Compare each pair. Predict which value of x is larger, then solve.",
     ("compare_top", "compare_bottom",
      "compare_top", "compare_bottom")),
    ("An unknown denominator",
     "Multiply both sides by x first. Then solve without a calculator.",
     ("number_bottom",)*4),
    ("Dividing by a trigonometric value",
     "Use degree mode. Find x to one decimal place.",
     ("trig_bottom",)*4),
    ("Finding a missing denominator",
     "Write an equation, then find x to one decimal place.",
     ("length_bottom", "length_bottom",
      "length_bottom", "check_length_bottom")),
    ("Which operation?",
     "Find x to one decimal place. Show your equation and working.",
     ("length_mixed",)*4),
)


def expected_form(stage, position):
    return PREFIX + STAGES[stage-FIRST_STAGE][2][position-1]


def instruction(stage):
    return STAGES[stage-FIRST_STAGE][1]


def words(value):
    return {"kind": "text", "value": value}


def maths(value):
    return {"kind": "maths", "value": value}


def number(value):
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return ("%0.8f" % float(value)).rstrip("0").rstrip(".")


def rounded(value):
    return "%.1f" % value


def item(code, prompt, result, model, steps, figure=None):
    q = {
        "version": 1,
        "form": PREFIX + code,
        "expression": prompt[-1],
        "prompt": list(prompt),
        "result": result,
        "trig_model": model,
        "teaching_steps": steps,
    }
    if figure is not None:
        q["figure"] = figure
    return q


def numeric(rate, length, top, compare=False):
    rate = F(rate)
    length = int(length)

    if not 0 < rate < 1 or length <= 0:
        raise ValueError("Expected a proper positive multiplier")

    a = number(rate)
    b = str(length)
    equation = "%s = %s" % (a, "x/"+b if top else b+"/x")
    value = rate*length if top else F(length)/rate

    if value.denominator != 1:
        raise ValueError("Use whole-number introductory answers")

    result = "x = " + number(value)
    code = ("compare_" if compare else "number_") + (
        "top" if top else "bottom")

    if top:
        steps = [
            maths(equation),
            words("Multiply both sides by %s." % b),
            maths("x = %s × %s" % (b, a)),
            maths(result),
        ]
        reason = "Multiply %s by %s." % (b, a)
    else:
        steps = [
            maths(equation),
            words("Multiply both sides by x."),
            maths("%sx = %s" % (a, b)),
            words("Divide both sides by %s." % a),
            maths("x = %s/%s" % (b, a)),
            maths(result),
        ]
        reason = "Multiply by x, then divide by %s." % a

    if compare:
        observation = (
            "Multiplying by a number between zero and one "
            "makes the original number smaller."
            if top else
            "Dividing by a number between zero and one "
            "makes the original number larger.")
        steps.append(words(observation))
        reason = observation

    q = item(
        code, ["Find x.", equation], result,
        {"task": "numeric_length", "rate": str(rate),
         "length": length, "unknown_top": top,
         "compare": compare, "answer": str(value)},
        steps)
    q["solution"] = [result, reason]
    return q


def numerical_values(rng, reference):
    if rng is None:
        return reference

    rate = rng.choice(FRACTIONS)
    multiple = rate.numerator * rate.denominator
    length = multiple * rng.randint(1, 5)

    if length > 60 or length < 2:
        raise ValueError("Keep introductory arithmetic manageable")

    return rate, length


def numerical_top(rng):
    pairs = (
        (F(1, 2), 12),
        (F(1, 4), 20),
        (F(3, 4), 16),
        (F(2, 5), 30),
    )
    return [numeric(*numerical_values(rng, pair), True)
            for pair in pairs]


def comparison(rng):
    rows = []
    for pair in ((F(1, 2), 18), (F(1, 4), 24)):
        rate, length = numerical_values(rng, pair)
        rows.append(numeric(rate, length, True, True))
        rows.append(numeric(rate, length, False, True))
    return rows


def numerical_bottom(rng):
    pairs = (
        (F(1, 2), 12),
        (F(1, 4), 20),
        (F(3, 4), 15),
        (F(2, 5), 14),
    )
    return [numeric(*numerical_values(rng, pair), False)
            for pair in pairs]


def trig(code, name, degrees, length, top, ref=1, rotation=0,
         reflected=False, diagram=False, check=False, rng=None):
    angle_text = "%d°" % degrees
    function = "%s(%s)" % (name, angle_text)
    first, second = triangle.RATIOS[name]
    known = second if top else first
    unknown = first if top else second
    k = str(length)

    ratio = FUNCTIONS[name](radians(degrees))
    value = length*ratio if top else length/ratio
    wrong_value = length/ratio if top else length*ratio

    if not 1 < value < 100:
        raise ValueError("Keep answers in a useful range")

    if rounded(value) == rounded(wrong_value):
        raise ValueError("Rearrangement must change the answer")

    equation = equations.equation(
        name, angle_text, "x" if top else k, k if top else "x")
    result = "x ≈ " + rounded(value)

    if top:
        reason = "Multiply both sides by %s." % k
        steps = [
            maths(equation),
            words(reason),
            maths("x = %s × %s" % (k, function)),
            maths(result),
        ]
    else:
        reason = "Multiply by x, then divide by %s." % function
        steps = [
            maths(equation),
            words("Multiply both sides by x."),
            maths("x × %s = %s" % (function, k)),
            words("Divide by %s." % function),
            maths("x = %s/%s" % (k, function)),
            maths(result),
        ]

    figure = None
    prompt = ["Find x to one decimal place.", equation]

    if diagram:
        geometry = equations.from_angle(degrees, ref, known, length)
        lookup = triangle.sides(ref)
        labels = {lookup[known]: k, lookup[unknown]: "x"}
        figure = triangle.drawing(
            geometry, ref, labels, rotation, reflected, angle_text)
        prompt = ["Find x to one decimal place."]
        steps.insert(0, words("Use %s." % triangle.MNEMONICS[name]))

    model = {
        "task": "trig_length",
        "ratio": name,
        "angle": degrees,
        "known_length": length,
        "known_role": known,
        "unknown_role": unknown,
        "unknown_top": top,
        "equation": equation,
        "answer": value,
        "rounding": {"decimal_places": 1},
        "angle_unit": "degrees",
        "operation": "multiply" if top else "divide",
    }

    if diagram:
        model["geometry"] = geometry
        model["reference"] = ref
        model["slots"] = {
            "numerator_side": lookup[first],
            "denominator_side": lookup[second],
            "angle_vertex": ref,
            "unknown_side": lookup[unknown],
        }

    q = item(code, prompt, result, model, steps, figure)
    q["solution"] = [result, reason]

    if check:
        proposed = "x ≈ " + rounded(wrong_value)
        explanation = (
            "The unknown is above the fraction line. "
            "Multiply %s by %s." % (k, function)
            if top else
            "The unknown is below the fraction line. "
            "Multiply by x first, then divide %s by %s."
            % (k, function))
        return judgement(
            q, proposed, explanation, rng,
            reference=not top, name="Jo" if top else "Ali")

    return q


def stage(rng, code, examples, diagram=False, check=False, mixed=False):
    rows = []
    positions = [True, False, False, True]

    if rng is not None and mixed:
        rng.shuffle(positions)

    for i, (name, angle, length, top) in enumerate(examples):
        ref = (1, 1, 2, 2)[i]
        rotation = (0, 0, 90, 180)[i]
        reflected = i % 2 == 1

        if rng is not None:
            angle = rng.choice(ANGLES)
            length = rng.choice(LENGTHS)
            ref = rng.choice((1, 2))
            rotation = rng.choice(ROTATIONS)
            reflected = rng.choice((True, False))

            if mixed:
                top = positions[i]

        correction = check and i == 3
        form = "check_" + code if correction else code

        rows.append(trig(
            form, name, angle, length, top,
            ref, rotation, reflected, diagram,
            correction, rng))

    return rows


def trig_top(rng):
    return stage(rng, "trig_top", (
        ("sin", 30, 12, True),
        ("cos", 60, 20, True),
        ("sin", 35, 12, True),
        ("tan", 40, 8, True),
    ))


def length_top(rng):
    return stage(rng, "length_top", (
        ("sin", 32, 14, True),
        ("cos", 38, 16, True),
        ("tan", 50, 9, True),
        ("sin", 42, 18, True),
    ), diagram=True, check=True)


def trig_bottom(rng):
    return stage(rng, "trig_bottom", (
        ("sin", 30, 12, False),
        ("cos", 60, 20, False),
        ("sin", 35, 12, False),
        ("tan", 40, 8, False),
    ))


def length_bottom(rng):
    return stage(rng, "length_bottom", (
        ("sin", 32, 14, False),
        ("cos", 38, 16, False),
        ("tan", 50, 9, False),
        ("cos", 55, 11, False),
    ), diagram=True, check=True)


def mixed(rng):
    return stage(rng, "length_mixed", (
        ("cos", 52, 17, True),
        ("tan", 36, 13, False),
        ("sin", 48, 10, False),
        ("tan", 58, 7, True),
    ), diagram=True, mixed=True)


BUILDERS = (
    numerical_top,
    trig_top,
    length_top,
    comparison,
    numerical_bottom,
    trig_bottom,
    length_bottom,
    mixed,
)


def sections(seed):
    plan = (None,)*(FIRST_STAGE-1) + STAGES
    yield from ladder_kit.vary(
        "trigonometry.right.lengths",
        BUILDERS, plan, seed, expected_form,
        first_stage=FIRST_STAGE, attempts=250)