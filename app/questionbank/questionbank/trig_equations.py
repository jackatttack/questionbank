"""From choosing a trigonometric ratio to constructing an equation.

Role: plan, generate · Part of: questionbank/trigonometry · Pure

Each question ends at the equation. Rearranging and evaluating
trigonometric functions belong to the next teaching block.
"""

from math import cos, radians, sin

from . import trig_foundations as opening
from . import trig_triangle as triangle
from . import ladder_kit
from .claim_check import judgement


FIRST_STAGE = 7
PREFIX = opening.PREFIX
ANGLES = (28, 30, 32, 35, 36, 38, 40, 42, 48, 50, 52, 55, 58, 60)
LENGTHS = tuple(range(4, 21))
ROTATIONS = (0, 90, 180, 270)
FUNCTIONS = ("sin", "cos", "tan")

STAGES = (
    ("Which relationship?",
     "Choose sine, cosine or tangent for each triangle.",
     ("choose",)*4),
    ("Writing the relationship",
     "Write the trigonometric relationship using the side letters.",
     ("relationship",)*4),
    ("Putting in the angle",
     "Use the marked angle. Keep the side letters.",
     ("angle_equation",)*4),
    ("Putting in a length",
     "Replace the known side with its length. Keep the other letter.",
     ("part_equation",)*4),
    ("An unknown above the line",
     "Write an equation for x. Stop before solving.",
     ("numerator_equation",)*4),
    ("An unknown below the line",
     "Write an equation for x. Stop before solving.",
     ("denominator_equation",)*4),
    ("Building equations independently",
     "Choose the relationship and write the equation. Do not solve.",
     ("equation", "equation", "equation", "check_equation")),
)


def expected_form(stage, position):
    return PREFIX + STAGES[stage-FIRST_STAGE][2][position-1]


def instruction(stage):
    return STAGES[stage-FIRST_STAGE][1]


def pick(rng, authored, pool):
    return authored if rng is None else rng.choice(pool)


def equation(name, angle, first, second):
    return "%s(%s) = %s/%s" % (name, angle, first, second)


def from_angle(degrees, ref, known_role=None, length=None):
    """Scale a unit-hypotenuse triangle from an explicit given."""
    theta = radians(degrees)
    values = {"O": sin(theta), "A": cos(theta), "H": 1.0}

    if known_role is not None:
        scale = length / values[known_role]
        values = {k: v*scale for k, v in values.items()}

    if ref == 1:
        model = triangle.triangle(values["A"], values["O"])
    else:
        model = triangle.triangle(values["O"], values["A"])

    return model


def independent_choice(rng):
    names = ["tan", "sin", "cos", "tan"]
    if rng is not None:
        names = list(FUNCTIONS) + [rng.choice(FUNCTIONS)]
        rng.shuffle(names)

    rows = []
    for i, name in enumerate(names):
        pair = triangle.RATIOS[name]
        ref = pick(rng, (2, 1, 2, 1)[i], (1, 2))
        rotation = pick(rng, (32, 116, 203, 320)[i],
                        (18, 32, 68, 116, 148, 203, 240, 320))
        reflected = pick(rng, i % 2 == 1, (False, True))
        rows.append(opening.selection(
            rng, ((7, 4), (9, 7), (8, 5), (11, 8))[i],
            ref, pair, rotation, reflected))
    return rows


def build(code, name, degrees, ref, rotation, reflected,
          length=None, unknown_top=True, check=False, rng=None):
    top, bottom = triangle.RATIOS[name]
    lookup = triangle.sides(ref)
    unknown = top if unknown_top else bottom
    known = bottom if unknown_top else top

    model = from_angle(
        degrees, ref, known if length is not None else None, length)

    theta = "θ" if code == "relationship" else "%d°" % degrees
    labels = {top: top, bottom: bottom}

    if length is not None:
        labels[known] = str(length)

    if code in ("numerator_equation", "denominator_equation",
                "equation", "check_equation"):
        labels[unknown] = "x"

    visible = {lookup[role]: value for role, value in labels.items()}
    figure = triangle.drawing(
        model, ref, visible, rotation, reflected, theta)

    result = equation(name, theta, labels[top], labels[bottom])
    symbolic = equation(name, theta, top, bottom)

    if code == "relationship":
        prompt = "Write the relationship using the two side letters."
    elif code == "angle_equation":
        prompt = "Write the relationship using the marked angle."
    elif code == "part_equation":
        prompt = "Write the relationship using the given length."
    else:
        prompt = "Write an equation for x. Do not solve."

    reason = "Use %s. The %s goes above the %s." % (
        triangle.MNEMONICS[name],
        triangle.NAMES[top], triangle.NAMES[bottom])

    record = {
        "task": code,
        "ratio": name,
        "reference": ref,
        "angle": degrees if theta != "θ" else None,
        "known_role": known if length is not None else None,
        "known_length": length,
        "unknown_role": unknown if "x" in labels.values() else None,
        "top": top,
        "bottom": bottom,
        "geometry": model,
    }

    q = opening.item(code, prompt, figure, result, record, reason)
    q["teaching_steps"] = [
        {"kind": "text", "value": reason},
        {"kind": "maths", "value": symbolic},
    ]

    if result != symbolic:
        q["teaching_steps"].append(
            {"kind": "maths", "value": result})

    if check:
        wrong = equation(name, theta, labels[bottom], labels[top])
        return judgement(q, wrong, reason, rng, name="Ali")

    return q


def make_stage(rng, code, examples):
    rows = []

    for i, example in enumerate(examples):
        name, degree, length, top, ref, rotation, reflected = example

        if rng is not None:
            degree = rng.choice(ANGLES)
            if length is not None:
                length = rng.choice(LENGTHS)
            ref = rng.choice((1, 2))
            reflected = rng.choice((True, False))
            if code in ("equation", "check_equation"):
                rotation = rng.choice((0, 32, 90, 148, 180, 235, 270, 325))
            else:
                rotation = rng.choice(ROTATIONS)

        check = code == "equation" and i == 3
        actual_code = "check_equation" if check else code

        rows.append(build(
            actual_code, name, degree, ref, rotation, reflected,
            length, top, check, rng))

    return rows


def relationships(rng):
    return make_stage(rng, "relationship", (
        ("sin", 35, None, True, 1, 0, False),
        ("cos", 40, None, True, 1, 0, True),
        ("tan", 50, None, True, 2, 90, False),
        ("sin", 32, None, True, 2, 180, False),
    ))


def angles(rng):
    return make_stage(rng, "angle_equation", (
        ("sin", 35, None, True, 1, 0, False),
        ("cos", 40, None, True, 1, 0, True),
        ("tan", 50, None, True, 2, 90, False),
        ("cos", 28, None, True, 2, 180, True),
    ))


def lengths(rng):
    return make_stage(rng, "part_equation", (
        ("sin", 35, 12, True, 1, 0, False),
        ("cos", 40, 15, True, 1, 0, True),
        ("tan", 50, 8, True, 2, 90, False),
        ("sin", 30, 5, False, 1, 180, False),
    ))


def numerator(rng):
    return make_stage(rng, "numerator_equation", (
        ("sin", 35, 12, True, 1, 0, False),
        ("cos", 40, 15, True, 1, 0, True),
        ("tan", 50, 8, True, 2, 90, False),
        ("cos", 32, 11, True, 2, 180, False),
    ))


def denominator(rng):
    return make_stage(rng, "denominator_equation", (
        ("sin", 35, 12, False, 1, 0, False),
        ("cos", 40, 15, False, 1, 0, True),
        ("tan", 50, 8, False, 2, 90, False),
        ("tan", 28, 7, False, 1, 180, True),
    ))


def independent(rng):
    examples = [
        ("tan", 38, 14, True, 2, 32, False),
        ("sin", 52, 9, False, 1, 180, True),
        ("cos", 30, 16, True, 2, 270, False),
        ("tan", 55, 6, False, 1, 325, True),
    ]

    if rng is not None:
        names = list(FUNCTIONS) + [rng.choice(FUNCTIONS)]
        rng.shuffle(names)
        positions = [True, True, False, False]
        rng.shuffle(positions)
        examples = [
            (names[i], degree, length, positions[i], ref, rotation, flip)
            for i, (_, degree, length, _, ref, rotation, flip)
            in enumerate(examples)
        ]

    return make_stage(rng, "equation", examples)


BUILDERS = (
    independent_choice,
    relationships,
    angles,
    lengths,
    numerator,
    denominator,
    independent,
)


def sections(seed):
    combined = opening.STAGES + STAGES
    yield from ladder_kit.vary(
        "trigonometry.right.equations",
        BUILDERS, combined, seed, expected_form,
        first_stage=FIRST_STAGE)