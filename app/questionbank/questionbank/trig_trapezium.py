"""Connected right-angled trigonometry through a trapezium.

Role: model, plan, generate · Part of: questionbank/trigonometry · Pure

The same four trapezia persist through the first five stages.
The final stage withdraws the construction.

Physical coordinates and intermediate values remain private.
Public figures contain normalised vertices and explicit givens.
"""

from math import cos, radians, tan, hypot, isfinite
from random import Random

from . import trig_triangle
from . import trig_lengths as lengths
from . import trig_foundations as opening
from . import ladder_kit
from .claim_check import judgement


FIRST_STAGE = 29
PREFIX = opening.PREFIX

ANGLES = (32, 34, 35, 36, 38, 40, 42, 48, 50, 52, 54, 55, 56)
SHORT = tuple(range(5, 15))
RUNS = tuple(range(5, 14))

AUTHORED = (
    (8, 6, 35, False),
    (10, 8, 40, False),
    (7, 9, 50, True),
    (12, 7, 55, True),
)

INDEPENDENT = (
    (9, 7, 38, False),
    (11, 9, 48, True),
    (8, 10, 42, True),
    (13, 8, 52, False),
)

STAGES = (
    ("Finding the horizontal difference",
     "Find the horizontal side of each marked triangle. Lengths are in cm.",
     ("trap_difference",)*4),

    ("Finding the perpendicular height",
     "Find the height in cm. Give your answer to one decimal place.",
     ("trap_height",)*4),

    ("Finding the sloping side",
     "Find the sloping side in cm. Give your answer to one decimal place.",
     ("trap_slope",)*4),

    ("Around the outside",
     "Find each perimeter in cm. Round only the final answer to one decimal place.",
     ("trap_perimeter", "trap_perimeter",
      "trap_perimeter", "check_trap_perimeter")),

    ("Using the height",
     "Find each area in square centimetres. Round only the final answer to one decimal place.",
     ("trap_area", "trap_area", "trap_area", "check_trap_area")),

    ("Working independently",
     "Lengths are in cm. Show your working and give final answers to one decimal place.",
     ("trap_independent", "trap_independent",
      "trap_independent", "check_trap_independent")),
)

TASKS = ("difference", "height", "slope", "perimeter", "area")

PROMPTS = {
    "difference": "Find the horizontal side of the marked triangle.",
    "height": "Find the perpendicular height.",
    "slope": "Find the length of the sloping side.",
    "perimeter": "Find the perimeter.",
    "area": "Find the area.",
}

SYMBOLS = {
    "difference": "d",
    "height": "h",
    "slope": "s",
    "perimeter": "P",
    "area": "A",
}


def expected_form(stage, position):
    return PREFIX + STAGES[stage-FIRST_STAGE][2][position-1]


def instruction(stage):
    return STAGES[stage-FIRST_STAGE][1]


def physical(short, run, angle, reflected=False):
    """Build an actual right trapezium from the visible measurements.

    A and B form the longer parallel side.
    D and C form the shorter parallel side.
    E is the perpendicular projection of C onto AB.
    Triangle EBC supplies the trigonometric relationships.
    """
    if any(type(v) is not int for v in (short, run, angle)):
        raise ValueError("Expected integer displayed measurements")
    if min(short, run) <= 0:
        raise ValueError("Expected positive base lengths")
    if not 0 < angle < 90:
        raise ValueError("Expected an acute angle")
    if type(reflected) is not bool:
        raise TypeError("Expected a reflection flag")

    base = short + run
    theta = radians(angle)
    height = run * tan(theta)
    slope = run / cos(theta)

    if not all(isfinite(v) and v > 0 for v in (height, slope)):
        raise ValueError("Invalid trapezium dimensions")

    points = [
        [0.0, 0.0],
        [float(base), 0.0],
        [float(short), -height],
        [0.0, -height],
        [float(short), 0.0],
    ]

    if reflected:
        points = [[base-x, y] for x, y in points]

    triangle = trig_triangle.triangle(run, height)

    return {
        "short": short,
        "base": base,
        "run": run,
        "angle": angle,
        "reflected": reflected,
        "height": height,
        "slope": slope,
        "perimeter": short + base + height + slope,
        "area": (short + base) * height / 2,
        "vertices": points,
        "boundary": [[0, 1], [1, 2], [2, 3], [3, 0]],
        "construction": [2, 4],
        "triangle": triangle,
        "triangle_vertices": [4, 1, 2],
        "reference": 1,
    }


def public_figure(model, task, support):
    """Reveal only the requested construction and labels."""
    if support not in ("shown", "hint", "hidden"):
        raise ValueError("Unknown construction support")

    extent = max(model["base"], model["height"])
    count = 5 if support == "shown" else 4

    vertices = [
        [round(x/extent, 12), round(y/extent, 12)]
        for x, y in model["vertices"][:count]
    ]

    labels = {
        "base": str(model["base"]),
        "short": str(model["short"]),
    }

    if task == "difference":
        labels["run"] = "d"
    elif task == "height":
        labels["height"] = "h"
    elif task == "slope":
        labels["slope"] = "s"

    figure = {
        "kind": "right_trapezium",
        "vertices": vertices,
        "boundary": [
            {"id": "base", "ends": [0, 1]},
            {"id": "slope", "ends": [1, 2]},
            {"id": "short", "ends": [2, 3]},
            {"id": "height", "ends": [3, 0]},
        ],
        "labels": labels,
        "right_angles": [0, 3],
        "angle": {
            "vertex": 1,
            "arms": [0, 2],
            "label": "%d°" % model["angle"],
        },
        "support": support,
    }

    if support == "shown":
        figure["construction"] = {
            "ends": [2, 4],
            "right": 4,
        }
    elif support == "hint":
        figure["hint_vertex"] = 2

    return figure


def measure(task, value):
    if task == "difference":
        return "d = %d cm" % value

    unit = "cm²" if task == "area" else "cm"
    return "%s ≈ %.1f %s" % (SYMBOLS[task], value, unit)


def working(model, task):
    """Retain an ordered path with unrounded intermediate expressions."""
    short = model["short"]
    base = model["base"]
    run = model["run"]
    angle = model["angle"]
    steps = []

    def words(value):
        steps.append(lengths.words(value))

    def maths(value):
        steps.append(lengths.maths(value))

    words("The rectangle has the same width at the top and bottom.")
    maths("d = %d − %d = %d" % (base, short, run))

    if task in ("height", "perimeter", "area"):
        if task == "height":
            words("The height is opposite the marked angle.")
            maths("tan(%d°) = h/%d" % (angle, run))
        maths("h = %d × tan(%d°)" % (run, angle))

    if task in ("slope", "perimeter"):
        if task == "slope":
            words("The sloping side is the hypotenuse.")
            maths("cos(%d°) = %d/s" % (angle, run))
        maths("s = %d/cos(%d°)" % (run, angle))

    if task == "perimeter":
        words("Add the four outside edges. Keep the full calculator values.")
        maths("P = %d + %d + h + s" % (base, short))

    elif task == "area":
        words("Use the perpendicular height and the two parallel sides.")
        maths("A = (%d + %d) × h/2" % (base, short))

    value = model["run"] if task == "difference" else model[task]
    result = measure(task, value)
    maths(result)

    return result, steps


def correction(q, model, task, rng, reference=False):
    if task == "perimeter":
        wrong = model["perimeter"] + model["height"]
        reason = (
            "The internal perpendicular is a construction line. "
            "Only the four outside edges contribute to the perimeter.")
        mistake = "internal_edge"
    elif task == "area":
        wrong = (model["base"] + model["short"]) * model["slope"] / 2
        reason = (
            "The height must be perpendicular to the parallel sides. "
            "The sloping side cannot be used as the height.")
        mistake = "sloping_height"
    else:
        raise ValueError("Unsupported trapezium correction")

    proposed = measure(task, wrong)
    if proposed == q["result"]:
        raise ValueError("The misconception must change the answer")

    q["trig_model"]["misconception"] = mistake
    return judgement(
        q, proposed, reason, rng,
        reference=reference,
        name="Mia" if task == "area" else "Sam")


def build(spec, task, support="shown", check=False,
          rng=None, independent=False, reference=False):
    if task not in TASKS:
        raise ValueError("Unknown trapezium task")

    model = physical(*spec)
    figure = public_figure(model, task, support)
    result, steps = working(model, task)

    code = "trap_independent" if independent else "trap_" + task
    if check:
        code = "check_" + code

    prompt = [PROMPTS[task]]
    if independent:
        prompt[0] += " Give your answer to one decimal place."

    value = model["run"] if task == "difference" else model[task]

    private = {
        "task": "trapezium",
        "target": task,
        "geometry": model,
        "answer": value,
        "unit": "cm²" if task == "area" else "cm",
        "rounding": {
            "decimal_places": 0 if task == "difference" else 1,
        },
        "slots": {
            "parallel_sides": ["base", "short"],
            "opposite": "construction",
            "adjacent": "run",
            "hypotenuse": "slope",
            "reference_vertex": 1,
        },
    }

    q = lengths.item(
        code, prompt, result, private, steps, figure)

    q["solution"] = [
        result,
        next(step["value"] for step in reversed(steps)
             if step["kind"] == "text"),
    ]

    if check:
        return correction(q, model, task, rng, reference)

    return q


def suitable(spec):
    model = physical(*spec)
    ratio = model["height"]/model["base"]
    return (
        0.28 <= ratio <= 0.78
        and model["run"]/model["base"] >= 0.30
        and model["short"]/model["base"] >= 0.30
        and model["height"] >= 3
    )


def examples(seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    if seed == 0:
        return AUTHORED, INDEPENDENT

    rng = Random("trigonometry.right.trapezium.%d" % seed)
    specs = []
    known = set()

    for attempt in range(1000):
        short = rng.choice(SHORT)
        run = rng.choice(RUNS)
        angle = rng.choice(ANGLES)

        key = short, run, angle
        if key in known:
            continue

        reflected = len(specs) % 4 >= 2
        spec = short, run, angle, reflected

        if not suitable(spec):
            continue

        specs.append(spec)
        known.add(key)

        if len(specs) == 8:
            return tuple(specs[:4]), tuple(specs[4:])

    raise ValueError("Insufficient distinct trapezia")


def sections(seed):
    shared, fresh = examples(seed)
    rng = None if seed == 0 else Random(
        "trigonometry.right.trapezium.claims.%d" % seed)

    seen = set()

    for index, task in enumerate(TASKS):
        rows = []

        for position, spec in enumerate(shared):
            support = "shown"
            if task == "area":
                support = "hint"

            check = (
                position == 3 and task in ("perimeter", "area"))

            rows.append(build(
                spec, task, support, check, rng,
                reference=task == "area"))

        for position, q in enumerate(rows, 1):
            assert q["form"] == expected_form(
                FIRST_STAGE+index, position)
            mark = ladder_kit.signature(q)
            if mark in seen:
                raise ValueError("Repeated trapezium question")
            seen.add(mark)

        yield STAGES[index][0], rows

    targets = ["height", "slope", "area", "perimeter"]
    if rng is not None:
        first = targets[:3]
        rng.shuffle(first)
        targets[:3] = first

    rows = []
    for i, (spec, task) in enumerate(zip(fresh, targets)):
        q = build(
            spec, task, "hidden", i == 3, rng,
            independent=True, reference=False)

        assert q["form"] == expected_form(34, i+1)
        mark = ladder_kit.signature(q)
        if mark in seen:
            raise ValueError("Repeated independent trapezium")
        seen.add(mark)
        rows.append(q)

    yield STAGES[-1][0], rows