"""Opening teaching sequence for right-angled trigonometry.

Role: plan, generate · Part of: questionbank/trigonometry · Pure

Identify sides before choosing a relationship.
No lengths, substitution, calculator work or equation solving.
"""

from . import trig_triangle as triangle
from . import ladder_kit
from .claim_check import judgement


TOPIC = "Trigonometry"
KEY = "trigonometry.right"
VERSION = 1

PREFIX = "geometry.trig_right."

STAGES = (
    ("Two sides of a triangle",
     "Label P and Q using O, A or H. Use the marked angle.",
     ("identify",)*4),
    ("Finding the adjacent side",
     "Label P and Q using O, A or H.",
     ("identify",)*4),
    ("The two shorter sides",
     "Label P and Q using O, A or H.",
     ("identify",)*4),
    ("Moving the marked angle",
     "Compare each pair of triangles. What changes?",
     ("identify", "identify", "identify", "identify")),
    ("Triangles in different positions",
     "Use the marked angle to identify each side.",
     ("identify", "identify", "identify", "check_sides")),
    ("Choosing a relationship",
     "Use SOH CAH TOA. Choose sine, cosine or tangent.",
     ("choose", "choose", "choose", "check_ratio")),
)

IDENTIFY = "Label P and Q using O, A or H."
CHOOSE = "Which ratio connects the two labelled sides?"
RATIO_NAMES = {"sin": "Sine", "cos": "Cosine", "tan": "Tangent"}

REASONS = {
    "O": "faces the marked angle",
    "A": "touches the marked angle and is not the hypotenuse",
    "H": "faces the right angle",
}


def expected_form(stage, position):
    return PREFIX + STAGES[stage-1][2][position-1]


def instruction(stage):
    return STAGES[stage-1][1]


def values(rng, authored):
    if rng is None:
        return authored
    return rng.choice((
        (5, 3), (6, 5), (7, 4), (7, 5),
        (8, 5), (8, 7), (9, 5), (9, 7),
        (10, 7), (11, 6), (11, 8), (12, 7),
    ))


def choose(rng, authored, options):
    return authored if rng is None else rng.choice(options)


def item(code, prompt, figure, result, model, explanation):
    return {
        "version": VERSION,
        "form": PREFIX + code,
        "expression": prompt,
        "prompt": [prompt],
        "figure": figure,
        "result": result,
        "trig_model": model,
        "solution": [result, explanation],
        "teaching_steps": [
            {"kind": "text", "value": explanation},
            {"kind": "text", "value": result},
        ],
    }


def identify(model, ref, marked, rotation=0, reflected=False,
             check=False, rng=None):
    figure, answer = triangle.identification(
        model, ref, marked, rotation, reflected)

    result = "P = %s, Q = %s" % (answer["P"], answer["Q"])
    reason = "P %s. Q %s." % (
        REASONS[answer["P"]], REASONS[answer["Q"]])

    q = item(
        "check_sides" if check else "identify",
        IDENTIFY, figure, result,
        {"task": "identify", "answer": answer,
         "reference": ref, "marked": list(marked)},
        reason,
    )

    if check:
        wrong = "P = %s, Q = %s" % (answer["Q"], answer["P"])
        return judgement(q, wrong, reason, rng, name="Mia")
    return q


def by_role(rng, authored, ref, pair, rotation, reflected=False,
            check=False):
    model = triangle.triangle(*values(rng, authored))
    lookup = triangle.sides(ref)
    marked = tuple(lookup[r] for r in pair)

    if rng is not None and rng.choice((False, True)):
        marked = marked[::-1]

    return identify(model, ref, marked, rotation, reflected, check, rng)


def opposite_hypotenuse(rng):
    return [
        by_role(rng, (4, 3), 1, "OH", 0),
        by_role(rng, (7, 4), 1, "HO", 0, True),
        by_role(rng, (6, 5), 2, "OH", 0),
        by_role(rng, (8, 5), 2, "HO", 0, True),
    ]


def adjacent_hypotenuse(rng):
    return [
        by_role(rng, (5, 3), 1, "AH", 0),
        by_role(rng, (7, 5), 1, "HA", 0, True),
        by_role(rng, (9, 7), 2, "HA", 0),
        by_role(rng, (8, 7), 2, "AH", 0, True),
    ]


def shorter_sides(rng):
    return [
        by_role(rng, (6, 4), 1, "OA", 0),
        by_role(rng, (9, 5), 2, "AO", 0, True),
        by_role(rng, (7, 5), 2, "OA", 90),
        by_role(rng, (8, 5), 1, "AO", 180),
    ]


def moving_angle(rng):
    rows = []
    for authored, rotation, reflected, marked in (
        ((11, 7), 0, True, (1, 2)),
        ((9, 6), 90, True, (0, 2)),
    ):
        model = triangle.triangle(*values(rng, authored))
        first = choose(rng, 1, (1, 2))
        if rng is not None and rng.choice((False, True)):
            marked = marked[::-1]

        for ref in (first, triangle.other(first)):
            rows.append(identify(model, ref, marked, rotation, reflected))

    return rows


def unfamiliar(rng):
    angles = (22, 38, 117, 154, 205, 248, 302, 337)
    rotations = (24, 138, 215, 322) if rng is None else rng.sample(angles, 4)
    return [
        by_role(rng, (7, 4), 2, "HO", rotations[0]),
        by_role(rng, (5, 4), 1, "AO", rotations[1], True),
        by_role(rng, (9, 7), 2, "AH", rotations[2], True),
        by_role(rng, (11, 8), 1, "OA", rotations[3], check=True),
    ]


def selection(rng, authored, ref, pair, rotation, reflected=False,
              check=False):
    model = triangle.triangle(*values(rng, authored))
    figure, name = triangle.selection(
        model, ref, pair, rotation, reflected)

    top, bottom = triangle.RATIOS[name]
    result = RATIO_NAMES[name]
    reason = "%s uses the %s and the %s." % (
        triangle.MNEMONICS[name],
        triangle.NAMES[top], triangle.NAMES[bottom])

    q = item(
        "check_ratio" if check else "choose",
        CHOOSE, figure, result,
        {"task": "choose", "ratio": name, "roles": list(pair)},
        reason,
    )

    if check:
        wrong = "Cosine" if name == "sin" else "Sine"
        return judgement(q, wrong, reason, rng,
                         reference=False, name="Sam")
    return q


def choosing(rng):
    return [
        selection(rng, (4, 3), 1, "OH", 0),
        selection(rng, (7, 5), 1, "AH", 0, True),
        selection(rng, (8, 5), 2, "OA", 90),
        selection(rng, (11, 7), 2, "OH", 180, True, True),
    ]


BUILDERS = (
    opposite_hypotenuse,
    adjacent_hypotenuse,
    shorter_sides,
    moving_angle,
    unfamiliar,
    choosing,
)


def sections(seed):
    yield from ladder_kit.vary(
        "trigonometry.right.foundations",
        BUILDERS, STAGES, seed, expected_form)