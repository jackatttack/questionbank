"""Recovering angles from known relationships and measured sides.

Role: plan, generate · Part of: questionbank/trigonometry · Pure

Introduce inverse functions before asking students to choose them.
All diagram answers are calculated from the displayed side lengths.
"""

from fractions import Fraction as F
from math import asin, acos, atan, degrees, radians, sin, cos, tan, sqrt

from . import trig_triangle as triangle
from . import trig_lengths as lengths
from . import trig_foundations as opening
from . import ladder_kit
from .claim_check import judgement


FIRST_STAGE = 22
PREFIX = opening.PREFIX
INVERSE = {"sin": asin, "cos": acos, "tan": atan}
DIRECT = {"sin": sin, "cos": cos, "tan": tan}
NAMES = {"sin": "sine", "cos": "cosine", "tan": "tangent"}
ROTATIONS = (18, 32, 72, 118, 148, 204, 235, 302, 325)
DECIMALS = tuple(range(45, 86))
TANGENTS = tuple(range(55, 171))

STAGES = (
    ("Reversing a relationship",
     "Use each given fact to find the acute angle to the nearest degree.",
     ("reverse_angle",)*4),
    ("Using inverse functions",
     "Use degree mode. Find each acute angle to one decimal place.",
     ("inverse_decimal",)*4),
    ("From a fraction to an angle",
     "Enter the whole fraction before rounding. Give one decimal place.",
     ("inverse_fraction",)*4),
    ("Finding a marked angle",
     "Write the ratio, then find the marked angle to one decimal place.",
     ("angle_diagram",)*4),
    ("Angles in different positions",
     "Find the marked angle to one decimal place. Show your working.",
     ("angle_rotated",)*4),
    ("Checking an angle",
     "Check each angle to one decimal place. Explain and correct any mistake.",
     ("check_angle",)*4),
    ("What is missing?",
     "Find each unknown length or angle to one decimal place.",
     ("mixed_target",)*4),
)


def expected_form(stage, position):
    return PREFIX + STAGES[stage-FIRST_STAGE][2][position-1]


def instruction(stage):
    return STAGES[stage-FIRST_STAGE][1]


def pick(rng, authored, pool):
    return authored if rng is None else rng.choice(pool)


def solve(name, ratio):
    ratio = float(ratio)
    if ratio <= 0 or (name != "tan" and ratio >= 1):
        raise ValueError("Expected a valid acute-angle ratio")
    value = degrees(INVERSE[name](ratio))
    if not 0 < value < 90:
        raise ValueError("Expected an acute angle")
    return value


def final(value):
    return "θ ≈ %.1f°" % value


def inverse_text(name, value):
    return "θ = %s⁻¹(%s)" % (name, value)


def relation(name, value):
    return "%s(θ) = %s" % (name, value)


def reversal(name, angle):
    value = DIRECT[name](radians(angle))

    if name == "sin" and angle == 30:
        shown = "0.5"
    elif name == "cos" and angle == 60:
        shown = "0.5"
    elif name == "tan" and angle == 45:
        shown = "1"
    else:
        shown = "%.4f" % value

    exact = (name, angle) in (("sin", 30), ("cos", 60), ("tan", 45))
    sign = "=" if exact else "≈"
    given = "%s(%d°) %s %s" % (name, angle, sign, shown)
    target = "%s(θ) %s %s" % (name, sign, shown)

    result = "θ = %d°" % angle if exact else "θ ≈ %d°" % angle
    if exact:
        reason = (
            "The same %s value corresponds to the same acute angle."
            % NAMES[name])
    else:
        reason = (
            "The two %s values agree to four decimal places. "
            "The angles agree to the nearest degree."
            % NAMES[name])

    q = lengths.item(
        "reverse_angle",
        ["Find the acute angle. Use the fact shown. Give the nearest degree.",
         given, target],
        result,
        {"task": "reverse_angle", "ratio": name,
         "given_angle": angle, "displayed_ratio": shown,
         "exact": exact, "answer": angle},
        [lengths.maths(given), lengths.maths(target),
         lengths.words(reason), lengths.maths(result)])

    q["solution"] = [result, reason]
    return q


def reversing(rng):
    return [
        reversal("sin", 30),
        reversal("cos", 60),
        reversal("tan", 45),
        reversal(pick(rng, "sin", ("sin", "cos", "tan")),
                 pick(rng, 38, (32, 34, 36, 38, 42, 48, 52, 56))),
    ]


def supplied(code, name, shown):
    ratio = F(shown)
    answer = solve(name, ratio)
    equation = relation(name, shown)
    inverse = inverse_text(name, shown)
    result = final(answer)

    reason = "Use inverse %s to recover the angle." % NAMES[name]
    steps = [
        lengths.maths(equation),
        lengths.words(reason),
        lengths.maths(inverse),
        lengths.maths(result),
    ]

    q = lengths.item(
        code, ["Find the acute angle. Use an inverse function. "
               "Give 1 decimal place.", equation],
        result,
        {"task": "inverse_angle", "ratio": name,
         "displayed_ratio": shown, "value": str(ratio),
         "answer": answer, "angle_unit": "degrees",
         "rounding": {"decimal_places": 1}},
        steps)
    q["solution"] = [result, reason]
    return q


def decimals(rng):
    examples = (
        ("sin", "0.5"),
        ("cos", "0.7"),
        ("tan", "1.2"),
        ("sin", "0.82"),
    )

    rows = []
    for name, shown in examples:
        if rng is not None:
            pool = TANGENTS if name == "tan" else DECIMALS
            shown = lengths.number(F(rng.choice(pool), 100))
        rows.append(supplied("inverse_decimal", name, shown))
    return rows


def available_pairs(name):
    """Choose from valid displayed lengths without rejecting whole stages."""
    result = []
    for denominator in range(7, 25):
        candidates = (
            range(4, 29) if name == "tan"
            else range(3, denominator))
        for numerator in candidates:
            if numerator == denominator:
                continue
            angle = solve(name, F(numerator, denominator))
            if 27 <= angle <= 63:
                result.append((numerator, denominator))

    if not result:
        raise ValueError("No suitable angle examples for " + name)
    return tuple(result)


PAIRS = {
    name: available_pairs(name)
    for name in ("sin", "cos", "tan")
}


def pair(rng, name, authored):
    return authored if rng is None else rng.choice(PAIRS[name])


def fractions(rng):
    examples = (
        ("sin", (3, 5)),
        ("cos", (5, 8)),
        ("tan", (7, 4)),
        ("cos", (9, 13)),
    )

    rows = []
    for name, authored in examples:
        a, b = pair(rng, name, authored)
        rows.append(supplied(
            "inverse_fraction", name, "%d/%d" % (a, b)))
    return rows


def geometry(name, top, bottom, ref):
    """Reconstruct the two legs from the displayed lengths."""
    if min(top, bottom) <= 0:
        raise ValueError("Positive side lengths required")

    if name == "sin":
        if top >= bottom:
            raise ValueError("Hypotenuse must be longest")
        opposite = top
        adjacent = sqrt(bottom*bottom-top*top)
    elif name == "cos":
        if top >= bottom:
            raise ValueError("Hypotenuse must be longest")
        adjacent = top
        opposite = sqrt(bottom*bottom-top*top)
    elif name == "tan":
        opposite, adjacent = top, bottom
    else:
        raise ValueError("Unknown trigonometric function")

    if ref == 1:
        return triangle.triangle(adjacent, opposite)
    return triangle.triangle(opposite, adjacent)


def diagram(code, name, pair_values, ref, rotation=0,
            reflected=False, misconception=None, rng=None,
            reference=False, pupil="Sam"):
    a, b = pair_values
    model = geometry(name, a, b, ref)
    top, bottom = triangle.RATIOS[name]
    lookup = triangle.sides(ref)
    ratio = F(a, b)
    answer = solve(name, ratio)

    if not 25 <= answer <= 65:
        raise ValueError("Angle outside introductory drawing range")

    shown = "%d/%d" % (a, b)
    equation = relation(name, shown)
    inverse = inverse_text(name, shown)
    result = final(answer)

    figure = triangle.drawing(
        model, ref,
        {lookup[top]: str(a), lookup[bottom]: str(b)},
        rotation, reflected, "θ")

    reason = "Use %s, then inverse %s." % (
        triangle.MNEMONICS[name], NAMES[name])

    steps = [
        lengths.words("Use %s." % triangle.MNEMONICS[name]),
        lengths.maths(equation),
        lengths.words("Use inverse %s in degree mode." % NAMES[name]),
        lengths.maths(inverse),
        lengths.maths(result),
    ]

    q = lengths.item(
        code,
        ["Find the marked angle to one decimal place."],
        result,
        {"task": "angle_diagram", "ratio": name,
         "top": a, "bottom": b,
         "reference": ref, "geometry": model,
         "equation": equation, "answer": answer,
         "angle_unit": "degrees",
         "rounding": {"decimal_places": 1},
         "slots": {
             "numerator_side": lookup[top],
             "denominator_side": lookup[bottom],
             "angle_vertex": ref,
         }},
        steps, figure)

    q["solution"] = [result, reason]

    if misconception is None:
        return q

    if misconception == "reverse":
        if name != "tan":
            raise ValueError("Use tangent for reciprocal contrast")
        wrong = final(solve("tan", F(b, a)))
        explanation = (
            "Tangent uses opposite divided by adjacent. "
            "Divide %d by %d before using inverse tangent." % (a, b))
    elif misconception == "direct":
        wrong = final(DIRECT[name](radians(float(ratio))))
        explanation = (
            "The side ratio is already known. Use inverse %s "
            "to find the angle." % NAMES[name])
    elif misconception == "radians":
        wrong = final(INVERSE[name](float(ratio)))
        explanation = (
            "The answer is required in degrees. "
            "Use degree mode before applying inverse %s." % NAMES[name])
    elif misconception == "obtuse":
        wrong = final(180-answer)
        explanation = (
            "The other two angles in a right-angled triangle "
            "must both be acute.")
    else:
        raise ValueError("Unknown angle misconception")

    if wrong == result:
        raise ValueError("The proposed error must change the answer")

    q["trig_model"]["misconception"] = misconception
    return judgement(q, wrong, explanation, rng,
                     reference=reference, name=pupil)


def diagrams(rng):
    examples = (
        ("sin", (3, 5)),
        ("cos", (5, 8)),
        ("tan", (7, 4)),
        ("sin", (8, 13)),
    )
    rows = []
    for i, (name, authored) in enumerate(examples):
        values = pair(rng, name, authored)
        rows.append(diagram(
            "angle_diagram", name, values,
            pick(rng, (1, 1, 1, 2)[i], (1, 2)),
            rotation=0,
            reflected=pick(rng, i % 2 == 1, (False, True))))
    return rows


def rotated(rng):
    examples = (
        ("tan", (5, 7)),
        ("sin", (7, 12)),
        ("cos", (9, 14)),
        ("tan", (11, 8)),
    )
    rows = []
    for i, (name, authored) in enumerate(examples):
        values = pair(rng, name, authored)
        rows.append(diagram(
            "angle_rotated", name, values,
            pick(rng, (1, 2, 1, 2)[i], (1, 2)),
            pick(rng, (32, 118, 204, 325)[i], ROTATIONS),
            pick(rng, i % 2 == 0, (False, True))))
    return rows


def checking(rng):
    examples = (
        ("tan", (4, 7), "reverse", False, "Mia"),
        ("sin", (6, 10), "direct", True, "Sam"),
        ("cos", (7, 11), "radians", False, "Ali"),
        ("sin", (8, 15), "obtuse", False, "Jo"),
    )
    rows = []
    for i, (name, authored, error, correct, pupil) in enumerate(examples):
        values = pair(rng, name, authored)
        rows.append(diagram(
            "check_angle", name, values,
            pick(rng, (1, 2, 2, 1)[i], (1, 2)),
            pick(rng, (0, 90, 180, 270)[i], ROTATIONS),
            pick(rng, i % 2 == 0, (False, True)),
            error, rng, correct, pupil))
    return rows


def mixed(rng):
    rows = [
        lengths.trig(
            "mixed_target", "cos",
            pick(rng, 38, lengths.ANGLES),
            pick(rng, 13, lengths.LENGTHS),
            True, 1, 0, False, True),
        diagram(
            "mixed_target", "tan",
            pair(rng, "tan", (9, 7)),
            2, pick(rng, 32, ROTATIONS), True),
        lengths.trig(
            "mixed_target", "sin",
            pick(rng, 52, lengths.ANGLES),
            pick(rng, 11, lengths.LENGTHS),
            False, 2, 180, True, True),
        diagram(
            "mixed_target", "cos",
            pair(rng, "cos", (8, 15)),
            1, pick(rng, 235, ROTATIONS), False),
    ]
    if rng is not None:
        rng.shuffle(rows)
    return rows


BUILDERS = (
    reversing,
    decimals,
    fractions,
    diagrams,
    rotated,
    checking,
    mixed,
)


def sections(seed):
    plan = (None,)*(FIRST_STAGE-1) + STAGES
    yield from ladder_kit.vary(
        "trigonometry.right.angles",
        BUILDERS, plan, seed, expected_form,
        first_stage=FIRST_STAGE, attempts=1000)