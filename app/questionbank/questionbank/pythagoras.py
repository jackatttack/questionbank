"""Pythagoras v1, Blocks A-B: the opening, finding a missing length, exact
answers, hidden triangles, distance, connected triangles and circles
(stages 1-22).

Role: generate · Part of: questionbank/pythagoras · Pure

Built to docs/PYTHAGORAS_TEACHING_PLAN.txt: can I see or make a
right-angled triangle, do I know two of its sides, can I use them to find
the third? Every builder takes rng: None returns the authored Set A; a
Random gives a fresh set that keeps each position's teaching purpose.

Triangles are trig_triangle's "right_triangle" figures, drawn by
worksheet_studio's trig_scene, so Pythagoras looks like Trigonometry
(teacher's pick A1): reference None leaves the angle arc off and "names"
puts letters at the vertices. Stage 3's squares are a "pythagoras_squares"
figure (pick B3, unit squares) and stage 4's non-right triangle a
"general_triangle" (pick C1). A figure marked shared is printed once beside
its stage. Stages 6 and 7 use the same four triangles in every set:
sections draws them once per seed. tests/smoke_pythagoras.py re-derives
every answer from the drawing and the printed numbers.
"""

import math
from random import Random

from . import pythagoras_plan as plan
from . import trig_triangle
from . import ladder_kit
from .surds import rt
from .straight_lines_v2 import grid


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
SAME_STAGES = (1,)        # stage 29 was added after them


# ---- Settings (editable) ---------------------------------------------

FAMILIAR = ((3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17))
TRIPLES = FAMILIAR + (                      # (shorter, shorter, hypotenuse)
    (7, 24, 25), (9, 12, 15), (12, 16, 20), (20, 21, 29),
    (10, 24, 26), (12, 35, 37), (15, 20, 25), (9, 40, 41),
)
LETTER_SETS = ("ABC", "PQR", "XYZ", "LMN", "DEF")
TURNS = (0, 35, 90, 140, 180, 215, 270, 310)     # drawing rotations, degrees
UPRIGHT = (0, 35, 325)                           # turns for a first example

# Stages 6-7, Set A: (shorter side, shorter side, turn, reflected).
SET_A_LINK = ((4, 3, 0, False), (12, 5, 0, True), (8, 6, 140, False),
              (15, 8, 0, False))


# ---- Small shared pieces ---------------------------------------------

def need(condition):
    """An unlucky draw: ladder_kit retries with another rng."""
    if not condition:
        raise ValueError("redraw")


def question(code, prompt, result, steps=(), figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id("pythagoras." + code),
        "expression": lines[0],
        "prompt": lines,
        "result": str(result),
        "steps": list(steps),
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def simplest(n):
    """n = a²d with d square-free: (a, d)."""
    for a in range(math.isqrt(n), 1, -1):
        if n % (a * a) == 0:
            return a, n // (a * a)
    return 1, n


def is_square(n):
    return math.isqrt(n) ** 2 == n


def safe_round(value):
    """True unless value sits within 0.001 of a tie at 1 decimal place."""
    return abs((value * 10) % 1 - 0.5) > 0.01


def trimmed(value):
    """7.2111 as '7.211…' (cut, not rounded)."""
    text = "%.4f" % value
    return text[:-1] + "…"


# ---- Figure data (public) ----------------------------------------------

def tri(legs, labels, turn=0, flip=False, names=None, angle=None,
        shared=False):
    """A right triangle drawn by trig_scene.

    legs    (a, b): a from the right angle (vertex 0) to vertex 1, b to 2
    labels  "a", "b", "h" -> printed text; a missing key is unlabelled
    angle   (vertex, text) marks one acute angle
    """
    model = trig_triangle.triangle(*legs)
    figure = {
        "kind": "right_triangle",
        "vertices": trig_triangle.vertices(model, turn, flip),
        "right": trig_triangle.RIGHT,
        "reference": None,
        "sides": [
            {"ends": [1, 2], "label": labels.get("h")},
            {"ends": [0, 2], "label": labels.get("b")},
            {"ends": [0, 1], "label": labels.get("a")},
        ],
        "angle_label": None,
    }
    if angle:
        figure["reference"], figure["angle_label"] = angle
    if names:
        figure["names"] = list(names)
    if shared:
        figure["shared"] = True
    return figure


def triple_tri(t, hide, turn=0, flip=False, swap=False):
    """An integer triangle with x on the hypotenuse ("h") or a shorter side."""
    p, q, r = t
    if swap:
        p, q = q, p
    labels = {"a": str(p), "b": str(q), "h": str(r)}
    labels["h" if hide == "h" else "b"] = "x"
    return tri((p, q), labels, turn, flip)


def case_tri(case, first, second, turn=0, flip=False, swap=False):
    """case "legs": shorter sides first and second, x the hypotenuse.
    case "hyp": hypotenuse first, shorter side second, x the other side."""
    if case == "legs":
        legs = (first, second)
        labels = {"a": str(first), "b": str(second), "h": "x"}
    else:
        legs = (second, math.sqrt(first * first - second * second))
        labels = {"a": str(second), "b": "x", "h": str(first)}
    if swap:
        legs = legs[::-1]
        labels["a"], labels["b"] = labels["b"], labels["a"]
    return tri(legs, labels, turn, flip)


def squares_figure(areas=False, shared=False):
    """Stage 3: squares on the sides of the 3-4-5 triangle, unit squares drawn."""
    figure = {"kind": "pythagoras_squares", "legs": [3, 4], "areas": areas}
    if shared:
        figure["shared"] = True
    return figure


def general(base, near, degrees, labels):
    """A triangle with no right angle: sides base and near from vertex 0,
    the angle between them marked. Drawing coordinates, y down."""
    turn = math.radians(degrees)
    extent = max(base, near)
    return {
        "kind": "general_triangle",
        "vertices": [
            [0.0, 0.0],
            [round(base / extent, 12), 0.0],
            [round(near * math.cos(turn) / extent, 12),
             round(-near * math.sin(turn) / extent, 12)],
        ],
        "sides": [
            {"ends": [1, 2], "label": labels.get("far")},
            {"ends": [0, 2], "label": labels.get("near")},
            {"ends": [0, 1], "label": labels.get("base")},
        ],
        "angle": {"at": 0, "label": "%d°" % degrees},
    }


def level_turn(legs):
    """The turn that lays the hypotenuse flat with the right angle on top."""
    model = trig_triangle.triangle(*legs)
    v = trig_triangle.vertices(model)
    base = -math.degrees(math.atan2(v[2][1] - v[1][1], v[2][0] - v[1][0]))
    for turn in (base, base + 180):
        w = trig_triangle.vertices(model, turn % 360)
        if w[0][1] < w[1][1] - 1e-9:
            return turn % 360
    raise ValueError("No level turn")


# ---- The opening (stages 1-4) ------------------------------------------

def s01_belong(rng):
    # The 3-4-5 anchor stays fixed in every set, as the plan allows.
    shown = tri((4, 3), {"a": "4", "b": "3", "h": "5"}, shared=True)
    return [
        question("squares", ["Work out 3², 4² and 5²."], "9, 16 and 25",
                 ["3² = 3 × 3 = 9", "4² = 4 × 4 = 16", "5² = 5 × 5 = 25"],
                 shown),
        question("squares", ["Add the squares of the two shorter sides."],
                 "3² + 4² = 9 + 16 = 25",
                 ["The two shorter sides are 3 and 4."]),
        question("squares",
                 ["Compare this total with the square of the longest side."],
                 "They are equal: 9 + 16 = 25, and 5² = 25.",
                 ["The longest side is 5."]),
        question("error",
                 ["A student says the rule for this triangle is 3 + 4 = 5.",
                  "Explain the mistake and write the correct rule."],
                 "The lengths do not add: 3 + 4 = 7, not 5. It is the squares "
                 "that add: 3² + 4² = 5².",
                 ["9 + 16 = 25"]),
    ]


def s02_just_those(rng):
    if rng is None:
        checks = ((5, 12, 13), (6, 8, 10), (8, 15, 17))
        wrong = (3, 4, 6)
    else:
        checks = tuple(rng.sample(TRIPLES[1:], 3))
        base = rng.choice(FAMILIAR)
        wrong = (base[0], base[1], base[2] + rng.choice((-1, 1, 2)))
        need(wrong[2] > wrong[1] and wrong[0] + wrong[1] > wrong[2])
    rows = []
    for a, b, c in checks:
        rows.append(question(
            "triple", ["Check whether %d² + %d² = %d²." % (a, b, c)],
            "Yes: %d + %d = %d, and %d² = %d." % (a * a, b * b, c * c, c, c * c),
            ["%d² = %d, %d² = %d and %d² = %d." % (a, a * a, b, b * b, c, c * c)]))
    a, b, c = wrong
    rows.append(question(
        "triple",
        ["Does %d² + %d² = %d²?" % (a, b, c),
         "What does this tell you about a triangle with sides %d, %d and %d?"
         % (a, b, c)],
        "No: %d + %d = %d, but %d² = %d. A triangle with sides %d, %d and %d "
        "is not right-angled." % (a * a, b * b, a * a + b * b, c, c * c, a, b, c),
        ["A few examples that work do not prove a rule; one that fails shows "
         "the triangle is not right-angled."]))
    return rows


def s03_squares(rng):
    other = (5, 12, 13) if rng is None else rng.choice(TRIPLES[1:])
    a, b, c = other
    shown = squares_figure(shared=True)
    worked = squares_figure(areas=True)
    return [
        question("square_areas",
                 ["Find the area of each of the two smaller squares."],
                 "9 and 16 square units",
                 ["A square's area is its side length squared: 3 × 3 = 9 and "
                  "4 × 4 = 16."], shown, worked),
        question("square_areas", ["Find the area of the largest square."],
                 "25 square units", ["5 × 5 = 25"]),
        question("square_areas",
                 ["Explain how the areas of the three squares are related."],
                 "The two smaller areas add to the largest: 9 + 16 = 25."),
        question("square_areas",
                 ["Another right-angled triangle has squares on its two shorter "
                  "sides with areas %d and %d." % (a * a, b * b),
                  "Find the area of the square on its longest side, then the "
                  "length of that side."],
                 "%d square units; the side is %d." % (c * c, c),
                 ["%d + %d = %d" % (a * a, b * b, c * c),
                  "√%d = %d, because %d × %d = %d." % (c * c, c, c, c, c * c)]),
    ]


def s04_can_we(rng):
    if rng is None:
        both, hyp_leg = (6, 8, 10), (5, 12, 13)
        side, degrees = 10, 35
        base, near, included = 9, 7, 70
        turns, flips = (0, 35, 0), (False, True, False)
    else:
        both, hyp_leg = rng.sample(TRIPLES, 2)
        side, degrees = rng.randint(6, 15), rng.randint(25, 65)
        base = rng.randint(6, 12)
        near = rng.randint(4, 12)
        need(near != base)
        included = rng.choice(list(range(45, 76)) + list(range(105, 121)))
        turns = tuple(rng.choice(TURNS) for _ in range(3))
        flips = tuple(rng.random() < 0.4 for _ in range(3))
    turn = math.radians(degrees)
    one_side = tri((side * math.cos(turn), side * math.sin(turn)),
                   {"h": str(side), "a": "x"}, turns[2], flips[2],
                   angle=(1, "%d°" % degrees))
    no_right = general(base, near, included,
                       {"base": str(base), "near": str(near), "far": "x"})
    prompt = ["Can Pythagoras find x directly from the lengths given? Explain."]
    return [
        question("can_use", prompt,
                 "Yes. The two shorter sides are known, so Pythagoras can find "
                 "the hypotenuse x.",
                 ["Pythagoras needs a right angle and two known sides."],
                 triple_tri(both, "h", turns[0], flips[0])),
        question("can_use", prompt,
                 "Yes. The hypotenuse and one shorter side are known, so "
                 "Pythagoras can find the other shorter side.",
                 ["Pythagoras needs a right angle and two known sides."],
                 triple_tri(hyp_leg, "leg", turns[1], flips[1])),
        question("can_use", prompt,
                 "No. Only one side length is known, and Pythagoras needs two. "
                 "Trigonometry could find x using the angle.",
                 ["An angle is not a length."], one_side),
        question("can_use", prompt,
                 "No. No right angle is marked, so Pythagoras does not apply.",
                 ["Never assume an angle is 90° because it looks close."],
                 no_right),
    ]


# ---- Finding a missing length (stages 5-10) ------------------------------

def named(letters, right_index):
    """Vertex names in figure order: the right angle first."""
    right = letters[right_index]
    return [right] + [c for c in letters if c != right]


def s05_which_side(rng):
    if rng is None:
        specs = (("ABC", 2, (4, 3), 0, False), ("ABC", 0, (3, 4.5), 140, False),
                 ("PQR", 1, (4, 3.2), 30, True), ("XYZ", 2, (4, 3), None, False))
    else:
        specs = []
        for i, letters in enumerate(rng.sample(LETTER_SETS, 4)):
            legs = (rng.choice((3, 4, 5)), rng.choice((2.5, 3, 3.5, 4)))
            if i == 0:
                turn = rng.choice(UPRIGHT)
            elif i == 3:
                turn = None
            else:
                turn = rng.choice(TURNS)
            flip = i == 2 or (i == 1 and rng.random() < 0.3)
            specs.append((letters, rng.randrange(3), legs, turn, flip))
    rows = []
    for i, (letters, right, legs, turn, flip) in enumerate(specs):
        names = named(letters, right)
        if turn is None:
            turn, flip = level_turn(legs), False
        figure = tri(legs, {}, turn, flip, names=names)
        hyp = "".join(sorted(names[1:]))
        if i < 3:
            rows.append(question(
                "hypotenuse", ["Which side is the hypotenuse?"], hyp,
                ["The right angle is at %s. The hypotenuse is the side "
                 "opposite it: %s." % (names[0], hyp)], figure))
        else:
            rows.append(question(
                "error",
                ["A student says the hypotenuse is always the sloping side.",
                 "Use this triangle to explain why the student is wrong."],
                "The hypotenuse is the side opposite the right angle. Here that "
                "is %s, which is horizontal, not sloping." % hyp, [], figure))
    return rows


def linked(seed):
    """The four triangles stages 6 and 7 share, drawn once per seed."""
    if seed == 0:
        return SET_A_LINK
    rng = Random("pythagoras.links.%d" % seed)
    turns = (rng.choice(UPRIGHT), rng.choice(UPRIGHT),
             rng.choice((90, 140, 215, 270)), rng.choice(TURNS))
    rows = []
    for (p, q, _), turn in zip(rng.sample(TRIPLES, 4), turns):
        if rng.random() < 0.5:
            p, q = q, p
        rows.append((p, q, turn, rng.random() < 0.3))
    return tuple(rows)


def s06_equation(rng, link):
    rows = []
    for i, (a, b, turn, flip) in enumerate(link):
        figure = tri((a, b), {"a": str(a), "b": str(b), "h": "x"}, turn, flip)
        small, big = sorted((a, b))
        equation = "%d² + %d² = x²" % (small, big)
        if i < 3:
            rows.append(question(
                "equation", ["Write an equation for x."], equation,
                ["x is opposite the right angle, so x is the hypotenuse."],
                figure))
        else:
            rows.append(question(
                "error",
                ["A student writes x² + %d² = %d²." % (small, big),
                 "Explain the mistake and write the correct equation."],
                "x is opposite the right angle, so x is the hypotenuse and its "
                "square stands alone: %s." % equation, [], figure))
    return rows


def s07_hypotenuse(rng, link):
    rows = []
    for i, (a, b, turn, flip) in enumerate(link):
        figure = tri((a, b), {"a": str(a), "b": str(b), "h": "x"}, turn, flip)
        small, big = sorted((a, b))
        total = a * a + b * b
        x = math.isqrt(total)
        prompt = ["Find x."]
        if i == 0:
            prompt.append("Start from %d² + %d² = x²." % (small, big))
        elif i == 1:
            prompt.append("Work out x² first.")
        rows.append(question(
            "hypotenuse_find", prompt, "x = %d" % x,
            ["x² = %d² + %d² = %d + %d = %d" % (small, big, small * small,
                                                big * big, total),
             "x² = %d is not the answer yet: x = √%d = %d" % (total, total, x)],
            figure))
    return rows


def s08_shorter_side(rng):
    # A deliberate return to the familiar 3-4-5 triangle in every set.
    shown = tri((4, 3), {"a": "x", "b": "3", "h": "5"}, shared=True)
    swapped = tri((4, 3), {"a": "4", "b": "x", "h": "5"}, 180)
    return [
        question("leg_find", ["Complete: 9 + __ = 25."], "16",
                 ["25 − 9 = 16"], shown),
        question("leg_find", ["Complete 3² + x² = 5².", "Find x² only."],
                 "x² = 16", ["9 + x² = 25", "x² = 25 − 9 = 16"]),
        question("leg_find", ["Now find x."], "x = 4",
                 ["x² = 16, so x = √16 = 4"]),
        question("leg_find",
                 ["The hypotenuse is 5 and one shorter side is 4.",
                  "Find the other shorter side, x."],
                 "x = 3",
                 ["x² = 5² − 4² = 25 − 16 = 9", "x = √9 = 3",
                  "The equation has not changed; only the unknown has moved."],
                 swapped),
    ]


def s09_independent(rng):
    if rng is None:
        picks = ((5, 12, 13), (8, 6, 10), (15, 8, 17), (7, 24, 25))
        turns, flips = (0, 90, 215, 0), (False, False, True, False)
    else:
        picks = []
        for p, q, r in rng.sample(TRIPLES, 4):
            picks.append((q, p, r) if rng.random() < 0.5 else (p, q, r))
        turns = tuple(rng.choice(TURNS) for _ in range(4))
        flips = tuple(rng.random() < 0.4 for _ in range(4))
    rows = []
    for i, (known, answer, hyp) in enumerate(picks):
        figure = triple_tri((known, answer, hyp), "leg", turns[i], flips[i])
        difference = hyp * hyp - known * known
        if i < 3:
            rows.append(question(
                "leg_find", ["Find x."], "x = %d" % answer,
                ["x is a shorter side, so subtract: x² = %d² − %d² = %d − %d = %d"
                 % (hyp, known, hyp * hyp, known * known, difference),
                 "x = √%d = %d" % (difference, answer)], figure))
        else:
            rows.append(question(
                "error",
                ["A student adds the squares: %d² + %d² = %d."
                 % (hyp, known, hyp * hyp + known * known),
                 "Explain the mistake, then find x."],
                "x is a shorter side, so the squares must be subtracted: "
                "x² = %d − %d = %d, so x = %d. Adding would make x longer than "
                "the hypotenuse, which is impossible."
                % (hyp * hyp, known * known, difference, answer), [], figure))
    return rows


def calculation(case, first, second):
    if case == "legs":
        small, big = sorted((first, second))
        return "x² = %d² + %d²" % (small, big)
    return "x² = %d² − %d²" % (first, second)


def pair(rng):
    small = rng.randint(3, 11)
    return small, rng.randint(small + 2, 14)


def s10_add_or_subtract(rng):
    if rng is None:
        specs = (("legs", 7, 9), ("hyp", 12, 7), ("legs", 4, 11), ("hyp", 11, 4))
        turns, swaps = (0, 90, 215, 310), (False, False, True, False)
    else:
        p1, q1 = pair(rng)
        p2, q2 = pair(rng)
        p, q = pair(rng)
        # Q3 and Q4 use the same two numbers: once as the shorter sides, once
        # as hypotenuse and shorter side. The contrast is the point.
        specs = (("legs", p1, q1), ("hyp", q2, p2), ("legs", p, q), ("hyp", q, p))
        need(len({frozenset(s[1:]) for s in specs[:3]}) == 3)
        need({p2, q2} != {p, q} and {p1, q1} != {p, q})
        turns = tuple(rng.sample(TURNS, 4))
        swaps = tuple(rng.random() < 0.5 for _ in range(4))
    rows = []
    for (case, first, second), turn, swap in zip(specs, turns, swaps):
        why = ("Both shorter sides are known, so add their squares."
               if case == "legs" else
               "The hypotenuse is known, so subtract the shorter side's square "
               "from the hypotenuse's square.")
        rows.append(question(
            "add_subtract", ["Write the calculation for x²."],
            calculation(case, first, second), [why],
            case_tri(case, first, second, turn, False, swap)))
    return rows


# ---- Independence and exact answers (stages 11-14) ----------------------

def s11_not_integer(rng):
    if rng is None:
        specs = (("legs", 4, 6), ("legs", 7, 9), ("hyp", 12, 7), ("hyp", 11, 4))
        turns, swaps = (0, 140, 35, 270), (False, True, False, False)
    else:
        specs = []
        for case in ("legs", "legs", "hyp", "hyp"):
            small, big = pair(rng)
            if case == "legs":
                specs.append(("legs", small, big))
            else:
                specs.append(("hyp", big, small))
        need(len({s[1:] for s in specs}) == 4)
        turns = tuple(rng.sample(TURNS, 4))
        swaps = tuple(rng.random() < 0.5 for _ in range(4))
    rows = []
    for (case, first, second), turn, swap in zip(specs, turns, swaps):
        if case == "legs":
            square = first * first + second * second
            working = "x² = %d² + %d² = %d + %d = %d" % (
                min(first, second), max(first, second),
                min(first, second) ** 2, max(first, second) ** 2, square)
        else:
            square = first * first - second * second
            working = "x² = %d² − %d² = %d − %d = %d" % (
                first, second, first * first, second * second, square)
        need(not is_square(square) and safe_round(math.sqrt(square)))
        root = math.sqrt(square)
        rows.append(question(
            "non_integer", ["Find x to 1 decimal place."],
            "x = √%d ≈ %.1f" % (square, root),
            [working, "x = √%d = %s ≈ %.1f" % (square, trimmed(root), root)],
            case_tri(case, first, second, turn, False, swap)))
    return rows


def s12_checking(rng):
    if rng is None:
        picks = ((6, 8, 10), (5, 12, 13), (8, 15, 17), (8, 6, 10))
        turns = (0, 90, 35, 215)
    else:
        picks = list(rng.sample(TRIPLES, 4))
        for i in (1, 3):
            if rng.random() < 0.5:
                p, q, r = picks[i]
                picks[i] = (q, p, r)
        turns = tuple(rng.sample(TURNS, 4))
    ask = "Is the student right? Explain."
    (a1, b1, c1), (l2, x2, h2), (a3, b3, c3), (l4, x4, h4) = picks
    return [
        question("check", ["A student says x = %d." % (c1 * c1), ask],
                 "No. %d is x², not x: x = √%d = %d." % (c1 * c1, c1 * c1, c1),
                 ["x² = %d + %d = %d" % (a1 * a1, b1 * b1, c1 * c1)],
                 triple_tri(picks[0], "h", turns[0])),
        question("check",
                 ["A student writes x = √(%d² − %d²) = %d." % (h2, l2, x2), ask],
                 "Yes. x is a shorter side, so subtracting is right: "
                 "√(%d − %d) = √%d = %d." % (h2 * h2, l2 * l2, x2 * x2, x2),
                 [], triple_tri(picks[1], "leg", turns[1])),
        question("check",
                 ["A student writes x = √(%d² + %d²) = %d + %d = %d."
                  % (a3, b3, a3, b3, a3 + b3), ask],
                 "No. A square root does not split over an addition: "
                 "√(%d + %d) = √%d = %d, not %d."
                 % (a3 * a3, b3 * b3, c3 * c3, c3, a3 + b3),
                 [], triple_tri(picks[2], "h", turns[2])),
        question("check", ["A student says x = %d or x = −%d." % (x4, x4), ask],
                 "Not quite. Both numbers solve x² = %d, but a length cannot be "
                 "negative, so x = %d." % (x4 * x4, x4),
                 ["x² = %d − %d = %d" % (h4 * h4, l4 * l4, x4 * x4)],
                 triple_tri(picks[3], "leg", turns[3])),
    ]


def near_miss(rng):
    a, b, c = rng.choice(TRIPLES)
    c += rng.choice((-1, 1, 2))
    need(c > b and a + b > c)
    return a, b, c


def s13_converse(rng):
    if rng is None:
        first, miss, third, student = (3, 4, 5), (6, 8, 11), (8, 15, 17), (9, 12, 16)
    else:
        first, third = rng.sample(TRIPLES, 2)
        miss, student = near_miss(rng), near_miss(rng)
        need(miss != student)
    ask = "Is it right-angled? Show how you know."
    a, b, c = first
    p, q, r = miss
    s, t, u = third
    d, e, f = student
    return [
        question("converse", ["A triangle has sides %d, %d and %d." % (a, b, c), ask],
                 "Yes: %d² + %d² = %d + %d = %d = %d²." % (a, b, a * a, b * b, c * c, c)),
        question("converse", ["A triangle has sides %d, %d and %d." % (p, q, r), ask],
                 "No: %d² + %d² = %d, but %d² = %d."
                 % (p, q, p * p + q * q, r, r * r)),
        question("converse", ["A triangle has sides %d, %d and %d." % (t, u, s), ask],
                 "Yes. The longest side is %d: %d² + %d² = %d + %d = %d = %d²."
                 % (u, s, t, s * s, t * t, u * u, u),
                 ["The sides can be given in any order: find the longest first."]),
        question("error",
                 ["A triangle has sides %d, %d and %d." % (d, e, f),
                  "A student compares %d² + %d² with %d². Explain the mistake, "
                  "then test the triangle correctly." % (e, f, d)],
                 "The squares of the two shorter sides must be compared with the "
                 "square of the longest side, %d. %d² + %d² = %d + %d = %d, but "
                 "%d² = %d, so the triangle is not right-angled."
                 % (f, d, e, d * d, e * e, d * d + e * e, f, f * f)),
    ]


def surd_steps(square):
    a, d = simplest(square)
    if a == 1:
        return []
    return ["√%d = √%d × √%d = %s" % (square, a * a, d, rt(a, d))]


def s14_exact(rng):
    if rng is None:
        plain, equal, (hyp, leg), (inside, whole) = (1, 1), 3, (10, 5), (7, 3)
        turns, swaps = (0, 90, 35, 215), (False, False, False, True)
    else:
        plain = rng.choice(((1, 1), (1, 2), (2, 3), (1, 3), (1, 4), (2, 5), (3, 5)))
        equal = rng.randint(2, 7)
        hyp = rng.randint(5, 16)
        leg = rng.randint(2, hyp - 1)
        need(simplest(hyp * hyp - leg * leg)[0] > 1
             and simplest(hyp * hyp - leg * leg)[1] > 1)
        whole = rng.randint(2, 6)
        outer = rng.randint(whole + 1, whole + 4)
        inside = outer * outer - whole * whole
        need(not is_square(inside))
        turns = tuple(rng.sample(TURNS, 4))
        swaps = tuple(rng.random() < 0.5 for _ in range(4))
    prompt = ["Find x as an exact value."]

    p, q = plain
    first = p * p + q * q
    second = 2 * equal * equal
    third = hyp * hyp - leg * leg
    fourth = inside + whole * whole

    def legs_tri(a, b, a_text, b_text, i):
        legs, labels = (a, b), {"a": a_text, "b": b_text, "h": "x"}
        if swaps[i]:
            legs = legs[::-1]
            labels["a"], labels["b"] = labels["b"], labels["a"]
        return tri(legs, labels, turns[i])

    return [
        question("exact", prompt, "x = " + rt(*simplest(first)),
                 ["x² = %d² + %d² = %d" % (p, q, first), "x = √%d" % first],
                 legs_tri(p, q, str(p), str(q), 0)),
        question("exact", prompt, "x = " + rt(*simplest(second)),
                 ["x² = %d² + %d² = %d" % (equal, equal, second)]
                 + surd_steps(second),
                 legs_tri(equal, equal, str(equal), str(equal), 1)),
        question("exact", prompt, "x = " + rt(*simplest(third)),
                 ["x² = %d² − %d² = %d" % (hyp, leg, third)] + surd_steps(third),
                 case_tri("hyp", hyp, leg, turns[2], False, swaps[2])),
        question("exact", prompt, "x = %d" % math.isqrt(fourth),
                 ["(√%d)² = %d" % (inside, inside),
                  "x² = %d + %d = %d, so x = %d"
                  % (inside, whole * whole, fourth, math.isqrt(fourth))],
                 legs_tri(math.sqrt(inside), whole, "√%d" % inside, str(whole), 3)),
    ]


# ---- Block B figure data (public) ----------------------------------------
#
# "pythagoras_shape": named points in maths coordinates (y up, any scale),
# the segments drawn between them (optional label, role and a point to keep
# the label away from), fills, right-angle marks, equal-length ticks, an
# optional circle and dots. worksheet_studio's pythagoras_scene draws it in
# the gallery style the teacher picked (D1, D3, C3, E1, F1, F2).

SMALL = ((3, 4), (4, 3), (6, 8), (8, 6))         # grid moves that fit a page
POOL = tuple(                                    # every triple up to 50
    (a, b, math.isqrt(a * a + b * b))
    for a in range(3, 41) for b in range(a + 1, 49)
    if is_square(a * a + b * b) and math.isqrt(a * a + b * b) <= 50)


def seg(a, b, label=None, role="boundary", away=None):
    row = {"ends": [a, b], "role": role}
    if label is not None:
        row["label"] = label
    if away:
        row["away"] = away
    return row


def shape(points, segments, names=(), fills=(), rights=(), circle=None,
          dots=(), ticks=(), offsets=None, shared=False):
    figure = {
        "kind": "pythagoras_shape",
        "points": {key: [round(float(x), 9), round(float(y), 9)]
                   for key, (x, y) in points.items()},
        "segments": list(segments),
    }
    if names:
        figure["names"] = list(names)
    if fills:
        figure["fills"] = [{"corners": list(c), "tone": t} for c, t in fills]
    if rights:
        figure["rights"] = [list(r) for r in rights]
    if circle:
        figure["circle"] = {"centre": circle[0], "through": circle[1]}
    if dots:
        figure["dots"] = list(dots)
    if ticks:
        figure["ticks"] = [{"ends": list(e), "count": n} for e, n in ticks]
    if offsets:
        figure["offsets"] = {k: list(v) for k, v in offsets.items()}
    if shared:
        figure["shared"] = True
    return figure


def rectangle(across, up, labels, shade=False):
    """D1: a rectangle and its diagonal PR; shade marks the triangle PQR."""
    points = {"P": (0, 0), "Q": (across, 0), "R": (across, up), "S": (0, up)}
    segments = [seg("P", "Q", labels.get("across")),
                seg("Q", "R", labels.get("up")), seg("R", "S"), seg("S", "P"),
                seg("P", "R", labels.get("diagonal"), away="Q")]
    if shade:
        return shape(points, segments, fills=((("P", "Q", "R"), "green"),),
                     rights=(("Q", "P", "R"),))
    return shape(points, segments)


def isosceles(half, tall, side, base, height=None):
    """D3: an isosceles triangle already cut in half by its height AM."""
    points = {"B": (0, 0), "C": (2 * half, 0), "A": (half, tall), "M": (half, 0)}
    segments = [seg("A", "B", side), seg("A", "C"),
                seg("B", "C", base, away="A"),
                seg("A", "M", height, "construction", away="C")]
    return shape(points, segments,
                 fills=((("A", "B", "M"), "green"), (("A", "M", "C"), "peach")),
                 rights=(("M", "C", "A"),),
                 ticks=((("A", "B"), 1), (("A", "C"), 1)))


def trapezium(short, run, height, labels, support="hidden"):
    """trapezium_scene's right trapezium, with no angle marked."""
    base = short + run
    extent = max(base, height)
    corners = [(0, 0), (base, 0), (short, -height), (0, -height)]
    if support == "shown":
        corners.append((short, 0))
    figure = {
        "kind": "right_trapezium",
        "vertices": [[round(x / extent, 12), round(y / extent, 12)]
                     for x, y in corners],
        "boundary": [
            {"id": "base", "ends": [0, 1]},
            {"id": "slope", "ends": [1, 2]},
            {"id": "short", "ends": [2, 3]},
            {"id": "height", "ends": [3, 0]},
        ],
        "labels": dict(labels),
        "right_angles": [0, 3],
        "support": support,
    }
    if support == "shown":
        figure["construction"] = {"ends": [2, 4], "right": 4}
    return figure


def coord(value):
    return str(value).replace("-", "−")


def at(p):
    return "(%s, %s)" % (coord(p[0]), coord(p[1]))


def bracketed(value):
    return "(%s)" % coord(value) if value < 0 else coord(value)


def num(value):
    return "%d" % value if float(value).is_integer() else "%g" % value


def plane(points):
    """Equal x and y ranges holding every point and the origin, with a
    square to spare, so the grid's squares stay square."""
    xs = [p[0] for p in points] + [0]
    ys = [p[1] for p in points] + [0]
    lo_x, hi_x = min(xs) - 1, max(xs) + 1
    lo_y, hi_y = min(ys) - 1, max(ys) + 1
    span = max(hi_x - lo_x, hi_y - lo_y)
    return (lo_x, lo_x + span), (lo_y, lo_y + span)


# ---- What can we find? (stages 15-18) ------------------------------------

def hidden_link(seed):
    """The four shapes stages 15 and 16 share, drawn once per seed."""
    if seed == 0:
        return {"rect": (8, 6), "rect2": (5, 12, 13), "iso": (6, 8, 10),
                "trap": (8, 6, 8, 10)}
    rng = Random("pythagoras.hidden.%d" % seed)
    a, b, c, d = rng.sample(TRIPLES[:10], 4)
    rect = (a[1], a[0]) if rng.random() < 0.5 else (a[0], a[1])
    rect2 = (min(b[:2]), max(b[:2]), b[2])           # width, length, diagonal
    iso = c if rng.random() < 0.5 else (c[1], c[0], c[2])   # half, height, side
    run, tall = (d[0], d[1]) if rng.random() < 0.5 else (d[1], d[0])
    return {"rect": rect, "rect2": rect2, "iso": iso,
            "trap": (rng.randint(4, 12), run, tall, d[2])}


def s15_hidden(rng, link):
    across, up = link["rect"]
    width, length, diagonal = link["rect2"]
    half, tall, side = link["iso"]
    short, run, height, slope = link["trap"]
    trap_labels = {"base": str(short + run), "short": str(short),
                   "height": str(height)}
    prompt = ["Find a right-angled triangle in this shape. Which length could "
              "it help you find?"]
    return [
        question("hidden", prompt,
                 "The diagonal. It is the hypotenuse of a right-angled triangle "
                 "with shorter sides %d and %d." % (across, up), [],
                 rectangle(across, up, {"across": str(across), "up": str(up)},
                           shade=True)),
        question("hidden", prompt,
                 "The width. The diagonal, %d, is the hypotenuse and the length, "
                 "%d, is one shorter side." % (diagonal, length), [],
                 rectangle(length, width, {"across": str(length),
                                           "diagonal": str(diagonal)})),
        question("hidden", prompt,
                 "The height. Each half is a right-angled triangle with "
                 "hypotenuse %d and base %d, half of %d." % (side, half, 2 * half),
                 [], isosceles(half, tall, str(side), str(2 * half))),
        question("hidden", prompt,
                 "The sloping side. A perpendicular from the top corner makes a "
                 "right-angled triangle with height %d and base %d − %d = %d."
                 % (height, short + run, short, run), [],
                 trapezium(short, run, height, trap_labels),
                 trapezium(short, run, height,
                           dict(trap_labels, run=str(run)), "shown")),
    ]


def s16_put_to_work(rng, link):
    across, up = link["rect"]
    width, length, diagonal = link["rect2"]
    half, tall, side = link["iso"]
    short, run, height, slope = link["trap"]
    first = math.isqrt(across * across + up * up)
    perimeter = (short + run) + short + height + slope
    trap_labels = {"base": str(short + run), "short": str(short),
                   "height": str(height), "slope": "x"}
    return [
        question("hidden_use", ["Find the length of the diagonal, x."],
                 "x = %d" % first,
                 ["x² = %d² + %d² = %d" % (across, up, first * first),
                  "x = √%d = %d" % (first * first, first)],
                 rectangle(across, up, {"across": str(across), "up": str(up),
                                        "diagonal": "x"}, shade=True)),
        question("hidden_use", ["Find the width x, then the area of the "
                                "rectangle."],
                 "x = %d; area %d square units." % (width, width * length),
                 ["x² = %d² − %d² = %d, so x = %d"
                  % (diagonal, length, width * width, width),
                  "Area = %d × %d = %d square units" % (length, width,
                                                        width * length)],
                 rectangle(length, width, {"across": str(length), "up": "x",
                                           "diagonal": str(diagonal)})),
        question("hidden_use", ["Find the height h, then the area of the "
                                "triangle."],
                 "h = %d; area %d square units." % (tall, half * tall),
                 ["Each half has hypotenuse %d and base %d." % (side, half),
                  "h² = %d² − %d² = %d, so h = %d" % (side, half, tall * tall, tall),
                  "Area = ½ × %d × %d = %d square units" % (2 * half, tall,
                                                            half * tall)],
                 isosceles(half, tall, str(side), str(2 * half), "h")),
        question("hidden_use", ["Find the sloping side x, then the perimeter of "
                                "the trapezium."],
                 "x = %d; perimeter %d units." % (slope, perimeter),
                 ["The horizontal difference is %d − %d = %d."
                  % (short + run, short, run),
                  "x² = %d² + %d² = %d, so x = %d" % (run, height, slope * slope,
                                                      slope),
                  "Perimeter = %d + %d + %d + %d = %d units"
                  % (short + run, short, height, slope, perimeter)],
                 trapezium(short, run, height, trap_labels),
                 trapezium(short, run, height,
                           dict(trap_labels, run=str(run)), "shown")),
    ]


def s17_grid(rng):
    if rng is None:
        a, b, c = (1, 2), (5, 2), (1, 5)
        p, q = (-2, -1), (4, 7)
    else:
        across, up = rng.choice(SMALL)
        a = (rng.randint(-4, 3), rng.randint(-4, 3))
        b = (a[0] + rng.choice((1, -1)) * across, a[1])
        c = (a[0], a[1] + rng.choice((1, -1)) * up)
        dx, dy = rng.choice(SMALL)
        p = (rng.randint(-5, 2), rng.randint(-5, 2))
        q = (p[0] + rng.choice((1, -1)) * dx, p[1] + rng.choice((1, -1)) * dy)
        need(all(-7 <= v <= 7 for v in b + c + q))
    ab, ac = abs(b[0] - a[0]), abs(c[1] - a[1])
    bc = math.isqrt(ab * ab + ac * ac)
    pq_x, pq_y = abs(q[0] - p[0]), abs(q[1] - p[1])
    pq = math.isqrt(pq_x * pq_x + pq_y * pq_y)

    x_range, y_range = plane([a, b, c])
    named = [a + ("A",), b + ("B",), c + ("C",)]
    shown = grid(points=named, x_range=x_range, y_range=y_range)
    shown["shared"] = True
    worked = grid(points=named, segments=[a + b, a + c, b + c],
                  right_angles=[a + b + c], x_range=x_range, y_range=y_range)
    x_range, y_range = plane([p, q])
    corner = (q[0], p[1])
    pair_named = [p + ("P",), q + ("Q",)]
    pair = grid(points=pair_named, x_range=x_range, y_range=y_range)
    pair_worked = grid(points=pair_named, segments=[p + corner, corner + q, p + q],
                       right_angles=[corner + p + q], x_range=x_range,
                       y_range=y_range)
    return [
        question("grid_distance",
                 ["A%s and B%s are marked on the grid." % (at(a), at(b)),
                  "Find the length AB."],
                 "AB = %d" % ab,
                 ["A and B have the same y-coordinate: count across, %d." % ab],
                 shown),
        question("grid_distance", ["C%s is also marked." % at(c),
                                   "Find the length AC."],
                 "AC = %d" % ac,
                 ["A and C have the same x-coordinate: count up or down, %d." % ac]),
        question("grid_distance",
                 ["Use the right angle at A to find the length BC."],
                 "BC = %d" % bc,
                 ["AB and AC meet at a right angle at A, so BC is a hypotenuse.",
                  "BC² = %d² + %d² = %d, so BC = %d" % (ab, ac, bc * bc, bc)],
                 worked=worked),
        question("grid_distance",
                 ["P%s and Q%s are marked on the grid." % (at(p), at(q)),
                  "Find the distance PQ."],
                 "PQ = %d" % pq,
                 ["Across %d and up or down %d from P to Q make a right-angled "
                  "triangle." % (pq_x, pq_y),
                  "PQ² = %d² + %d² = %d, so PQ = %d" % (pq_x, pq_y, pq * pq, pq)],
                 pair, pair_worked),
    ]


def change_steps(first, second):
    dx, dy = second[0] - first[0], second[1] - first[1]
    return dx, dy, [
        "Horizontal change: %s − %s = %s; vertical change: %s − %s = %s"
        % (coord(second[0]), bracketed(first[0]), coord(dx),
           coord(second[1]), bracketed(first[1]), coord(dy)),
        "Distance² = %s² + %s² = %d" % (bracketed(dx), bracketed(dy),
                                        dx * dx + dy * dy),
    ]


def s18_no_grid(rng):
    if rng is None:
        pairs = (((2, 3), (5, 7)), ((-3, 2), (2, 14)), ((4, -1), (-2, 7)),
                 ((1, 2), (5, 8)))
    else:
        pairs = []
        for i in range(3):
            p, q, _ = rng.choice(TRIPLES[:6])
            if rng.random() < 0.5:
                p, q = q, p
            start = (rng.randint(-6, 6), rng.randint(-6, 6))
            step = -p if i == 2 else p       # Q3 moves left: a negative change
            pairs.append((start, (start[0] + step, start[1] + q)))
        need(any(v < 0 for v in pairs[1][0] + pairs[1][1]))
        across, up = rng.randint(2, 8), rng.randint(2, 8)
        a, d = simplest(across * across + up * up)
        need(a > 1 and d > 1)
        start = (rng.randint(-5, 5), rng.randint(-5, 5))
        pairs.append((start, (start[0] + across, start[1] + up)))
        need(len(set(pairs)) == 4)
    rows = []
    for i, (first, second) in enumerate(pairs):
        dx, dy, steps = change_steps(first, second)
        square = dx * dx + dy * dy
        if i == 0:
            rows.append(question(
                "distance",
                ["Find the distance between %s and %s." % (at(first), at(second)),
                 "First fill in the horizontal change and the vertical change."],
                "Horizontal change %s, vertical change %s, distance %d."
                % (coord(dx), coord(dy), math.isqrt(square)),
                steps + ["Distance = √%d = %d" % (square, math.isqrt(square))]))
        elif i < 3:
            extra = (["(%s)² = %d: a square is never negative, so the sign does "
                      "not matter." % (coord(dx), dx * dx)] if dx < 0 else [])
            rows.append(question(
                "distance",
                ["Find the distance between %s and %s." % (at(first), at(second))],
                "Distance %d" % math.isqrt(square),
                steps + extra + ["Distance = √%d = %d" % (square, math.isqrt(square))]))
        else:
            rows.append(question(
                "exact",
                ["Find the exact distance between %s and %s." % (at(first),
                                                                at(second))],
                "Distance √%d = %s" % (square, rt(*simplest(square))),
                steps + surd_steps(square)
                + ["In general, distance = √((x₂ − x₁)² + (y₂ − y₁)²): "
                   "Pythagoras on the hidden right-angled triangle."]))
    return rows


# ---- Connected geometry and circles (stages 19-22) -----------------------

def s19_connected(rng):
    if rng is None:
        bd, tall, ab, dc, ac = 5, 12, 13, 16, 20
    else:
        first = rng.choice(POOL)
        tall = rng.choice(first[:2])
        bd, ab = first[0] + first[1] - tall, first[2]
        others = [t for t in POOL if tall in t[:2] and t != first]
        need(others)
        second = rng.choice(others)
        dc, ac = second[0] + second[1] - tall, second[2]
        need(bd + dc <= 45 and 0.3 * (bd + dc) <= tall <= 1.6 * (bd + dc))
    base = bd + dc
    area = base * tall / 2
    figure = shape(
        {"B": (0, 0), "D": (bd, 0), "C": (base, 0), "A": (bd, tall)},
        [seg("A", "B", str(ab)), seg("B", "D", str(bd), away="A"),
         seg("D", "C", str(dc), away="A"), seg("C", "A"),
         seg("A", "D", role="construction")],
        names=("A", "B", "C", "D"),
        fills=((("A", "B", "D"), "green"), (("A", "D", "C"), "peach")),
        rights=(("D", "C", "A"),), shared=True)
    return [
        question("connected_plan",
                 ["Which right-angled triangle can you use first? Explain why."],
                 "Triangle ABD. It has a right angle at D and two known sides, "
                 "AB = %d and BD = %d, so AD can be found." % (ab, bd), [], figure),
        question("connected", ["Find AD."], "AD = %d" % tall,
                 ["AD² = %d² − %d² = %d − %d = %d" % (ab, bd, ab * ab, bd * bd,
                                                       tall * tall),
                  "AD = √%d = %d" % (tall * tall, tall)]),
        question("connected", ["Find AC."], "AC = %d" % ac,
                 ["Triangle ADC has a right angle at D.",
                  "AC² = %d² + %d² = %d, so AC = %d" % (tall, dc, ac * ac, ac)]),
        question("connected",
                 ["Find the perimeter and the area of triangle ABC."],
                 "Perimeter %d units; area %s square units."
                 % (ab + base + ac, num(area)),
                 ["Perimeter = AB + BC + CA = %d + %d + %d = %d. AD is inside "
                  "the triangle, so it is not part of the perimeter."
                  % (ab, base, ac, ab + base + ac),
                  "Area = ½ × %d × %d = %s square units" % (base, tall, num(area))]),
    ]


def semicircle(diameter, near, names, labels, right):
    """E1: a triangle on a diameter, third corner on the circle."""
    a, b, c = names
    r = diameter / 2
    far = math.sqrt(diameter * diameter - near * near)
    points = {a: (-r, 0), b: (r, 0), "O": (0, 0),
              c: (-r + near * near / diameter, near * far / diameter)}
    return shape(points,
                 [seg(a, b, labels.get("diameter"), away=c),
                  seg(a, c, labels.get("near")), seg(c, b, labels.get("far"))],
                 names=names, fills=(((a, b, c), "green"),),
                 rights=((c, a, b),) if right else (), circle=("O", a),
                 dots=("O",))


def s20_semicircle(rng):
    if rng is None:
        first, second, third, fourth = (5, 12, 13), (5, 12, 13), (8, 15, 17), (6, 8, 10)
    else:
        first, second, third, fourth = rng.sample(TRIPLES[:10], 4)
        if rng.random() < 0.5:
            second = (second[1], second[0], second[2])
        if rng.random() < 0.5:
            fourth = (fourth[1], fourth[0], fourth[2])
    p2, x2, d2 = second
    p3, q3, d3 = third
    p4, x4, d4 = fourth
    return [
        question("semicircle",
                 ["AB is a diameter of the circle and C is on the circle.",
                  "Which angle is 90°? Explain how you know."],
                 "Angle ACB. The angle in a semicircle is a right angle.", [],
                 semicircle(first[2], first[0], ("A", "B", "C"), {}, False)),
        question("semicircle", ["AB is a diameter. Find BC."], "BC = %d" % x2,
                 ["Angle ACB = 90°, so the diameter AB is the hypotenuse.",
                  "BC² = %d² − %d² = %d, so BC = %d" % (d2, p2, x2 * x2, x2)],
                 semicircle(d2, p2, ("A", "B", "C"),
                            {"diameter": str(d2), "near": str(p2), "far": "x"},
                            True)),
        question("semicircle",
                 ["PQ is a diameter of a different circle and R is on the circle.",
                  "Find the radius of the circle."],
                 "Radius %s" % num(d3 / 2),
                 ["Angle PRQ = 90°, so PQ² = %d² + %d² = %d and PQ = %d."
                  % (p3, q3, d3 * d3, d3),
                  "The radius is half the diameter: %d ÷ 2 = %s." % (d3, num(d3 / 2))],
                 semicircle(d3, p3, ("P", "Q", "R"),
                            {"near": str(p3), "far": str(q3)}, True)),
        question("error",
                 ["A student uses the radius, %s, as the hypotenuse." % num(d4 / 2),
                  "Explain the mistake, then find x."],
                 "The hypotenuse is opposite the right angle at C: that is the "
                 "diameter, %d, not the radius. x = √(%d² − %d²) = %d."
                 % (d4, d4, p4, x4), [],
                 semicircle(d4, p4, ("A", "B", "C"),
                            {"diameter": str(d4), "near": str(p4), "far": "x"},
                            True)),
    ]


def tangent(radius, distance, labels, right):
    """F1: radius OT, tangent PT, centre line OP."""
    length = math.sqrt(distance * distance - radius * radius)
    t = (radius * radius / distance, radius * length / distance)
    p = (distance, 0)
    beyond = (t[0] + (t[0] - p[0]) * 0.3, t[1] + (t[1] - p[1]) * 0.3)
    return shape({"O": (0, 0), "T": t, "P": p, "E": beyond},
                 [seg("O", "T", labels.get("radius"), "construction", away="P"),
                  seg("T", "P", labels.get("tangent"), away="O"),
                  seg("T", "E"),
                  seg("O", "P", labels.get("distance"), away="T")],
                 names=("O", "T", "P"), fills=((("O", "T", "P"), "green"),),
                 rights=(("T", "O", "P"),) if right else (),
                 circle=("O", "T"), dots=("O",))


def s21_tangent(rng):
    if rng is None:
        first, second, third, fourth = (5, 12, 13), (5, 12, 13), (8, 15, 17), (6, 8, 10)
    else:
        first, second, third, fourth = rng.sample(TRIPLES[:10], 4)
        if rng.random() < 0.5:
            second = (second[1], second[0], second[2])
        if rng.random() < 0.5:
            third = (third[1], third[0], third[2])
    r2, t2, d2 = second
    r3, t3, d3 = third
    r4, t4, d4 = fourth
    return [
        question("tangent",
                 ["PT is a tangent to the circle at T, and O is the centre.",
                  "Which angle must be 90°? Explain."],
                 "Angle OTP. A tangent is perpendicular to the radius at the point "
                 "where it touches the circle.", [],
                 tangent(first[0], first[2], {}, False)),
        question("tangent", ["Find the length of the tangent PT."],
                 "PT = %d" % t2,
                 ["Angle OTP = 90°, so OP is the hypotenuse.",
                  "PT² = %d² − %d² = %d, so PT = %d" % (d2, r2, t2 * t2, t2)],
                 tangent(r2, d2, {"radius": str(r2), "distance": str(d2),
                                  "tangent": "x"}, True)),
        question("tangent", ["Find OP."], "OP = %d" % d3,
                 ["Angle OTP = 90°.",
                  "OP² = %d² + %d² = %d, so OP = %d" % (r3, t3, d3 * d3, d3)],
                 tangent(r3, d3, {"radius": str(r3), "tangent": str(t3),
                                  "distance": "x"}, True)),
        question("tangent",
                 ["A circle has diameter %d. P is %d from the centre." % (2 * r4, d4),
                  "Find the length of the tangent from P to the circle."],
                 "The radius is %d. PT = √(%d² − %d²) = %d." % (r4, d4, r4, t4),
                 ["The radius is half the diameter.",
                  "The radius meets the tangent at a right angle, so OP is the "
                  "hypotenuse."],
                 tangent(r4, d4, {}, True)),
    ]


def chord(radius, half, offset, labels, fill=False, radii=True):
    """F2: chord AB, perpendicular OM from the centre, radius OA."""
    segments = [seg("A", "B", labels.get("chord"), away="O"),
                seg("O", "M", labels.get("offset"), "construction", away="B")]
    if radii:
        segments.append(seg("O", "A", labels.get("radius"), "construction",
                            away="M"))
    if fill:
        segments.append(seg("O", "B", None, "construction"))
    return shape({"O": (0, 0), "A": (-half, -offset), "B": (half, -offset),
                  "M": (0, -offset)},
                 segments, names=("O", "A", "B", "M"),
                 fills=((("O", "A", "M"), "green"), (("O", "M", "B"), "peach"))
                 if fill else (),
                 rights=(("M", "B", "O"),), circle=("O", "A"), dots=("O",),
                 offsets={"M": (-14, -12)})


def s22_chords(rng):
    if rng is None:
        first, second, third, fourth = (12, 5, 13), (12, 5, 13), (8, 6, 10), (15, 8, 17)
    else:
        picks = rng.sample(TRIPLES[:10], 4)
        first, second, third, fourth = [
            (t[1], t[0], t[2]) if rng.random() < 0.5 else t for t in picks]
    h2, o2, r2 = second
    h3, o3, r3 = third
    h4, o4, r4 = fourth
    return [
        question("chord",
                 ["O is the centre of the circle and OM is perpendicular to the "
                  "chord AB.", "Explain why AM = MB."],
                 "OA and OB are both radii, so triangles OAM and OBM are "
                 "congruent right-angled triangles. So AM = MB: the perpendicular "
                 "from the centre cuts the chord in half.", [],
                 chord(first[2], first[0], first[1], {}, fill=True)),
        question("chord", ["Find the length of the chord AB."],
                 "AM = %d, so AB = %d." % (h2, 2 * h2),
                 ["AM² = %d² − %d² = %d, so AM = %d" % (r2, o2, h2 * h2, h2),
                  "M is the midpoint of AB, so AB = 2 × %d = %d." % (h2, 2 * h2)],
                 chord(r2, h2, o2, {"radius": str(r2), "offset": str(o2)})),
        question("chord", ["Find OM, the distance from the centre to the chord."],
                 "OM = %d" % o3,
                 ["AM is half the chord: %d ÷ 2 = %d." % (2 * h3, h3),
                  "OM² = %d² − %d² = %d, so OM = %d" % (r3, h3, o3 * o3, o3)],
                 chord(r3, h3, o3, {"radius": str(r3), "chord": str(2 * h3),
                                    "offset": "x"})),
        question("error",
                 ["The radius is %d." % r4,
                  "A student uses the whole chord, %d, as one of the shorter "
                  "sides. Explain the mistake, then find OM." % (2 * h4)],
                 "The right-angled triangle OAM uses half the chord, %d, not the "
                 "whole chord. OM = √(%d² − %d²) = %d." % (h4, r4, h4, o4), [],
                 chord(r4, h4, o4, {"chord": str(2 * h4), "offset": "x"},
                       radii=False)),
    ]


# ---- Three-dimensional geometry (stages 23-25) ---------------------------
#
# Solids keep their true 3D vertices in figure["solid"]; the drawing is an
# oblique view, not to scale (gallery picks G2, G3). Right angles are only
# marked on the true-shape triangle drawn beside the solid, never on the
# projection, where they would mislead.

DEPTH, DEPTH_ANGLE = 0.5, 35
CUBOIDS = ((3, 4, 12), (4, 3, 12), (6, 8, 24), (8, 6, 24), (9, 12, 20),
           (12, 9, 20), (12, 16, 15), (16, 12, 15), (12, 16, 21))
CUBOID_EDGES = (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"),
                ("E", "F"), ("F", "G"), ("G", "H"), ("H", "E"),
                ("A", "E"), ("B", "F"), ("C", "G"), ("D", "H"))
EDGE_AWAY = {"AB": "E", "BC": "A", "AE": "B"}
LONG_DIAGONALS = ((2, 3, 6, 7), (1, 4, 8, 9), (2, 6, 9, 11), (4, 4, 7, 9),
                  (6, 6, 7, 11), (3, 4, 12, 13), (2, 10, 11, 15))


def drawn(length):
    """Solids are drawn not to scale: long edges are tamed."""
    return math.sqrt(length)


def project(x, y, z):
    turn = math.radians(DEPTH_ANGLE)
    return (x + y * DEPTH * math.cos(turn), z + y * DEPTH * math.sin(turn))


def centre_of(points):
    return (sum(p[0] for p in points) / len(points),
            sum(p[1] for p in points) / len(points))
def name_offsets(flat, names, centre, gap=15):
    """Screen offsets that push each vertex name away from the solid."""
    offsets = {}
    for name in names:
        dx, dy = flat[name][0] - centre[0], flat[name][1] - centre[1]
        size = math.hypot(dx, dy) or 1
        offsets[name] = (round(gap * dx / size, 2), round(-gap * dy / size + 6, 2))
    return offsets


def cuboid(dims, labels, plane=False, face=False, space=False, extract=None,
           shared=False):
    """A cuboid ABCDEFGH (E above A); extract draws triangle ACG beside it."""
    a, b, h = dims
    true = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, b, 0), "D": (0, b, 0),
            "E": (0, 0, h), "F": (a, 0, h), "G": (a, b, h), "H": (0, b, h)}
    da, db, dh = drawn(a), drawn(b), drawn(h)
    flat = {k: project(x * da / a, y * db / b, z * dh / h)
            for k, (x, y, z) in true.items()}
    segments = [seg(p, q, labels.get(p + q),
                    "guide" if "D" in (p, q) else "boundary",
                    away=EDGE_AWAY.get(p + q))
                for p, q in CUBOID_EDGES]
    if face or plane:
        segments.append(seg("A", "C", labels.get("AC"),
                            "construction" if space else "highlight", away="B"))
    if space:
        segments.append(seg("A", "G", labels.get("AG"), "highlight", away="E"))
    names = list("ABCDEFGH")
    offsets = name_offsets(flat, names, centre_of(list(flat.values())))
    fills = [(("A", "C", "G", "E"), "peach")] if plane else []
    rights, display = [], {}
    if extract is not None:
        scale = dh / h
        left = max(x for x, _ in flat.values()) + 0.9
        across = math.hypot(a, b) * scale
        flat.update({"A2": (left, 0), "C2": (left + across, 0),
                     "G2": (left + across, dh)})
        segments += [seg("A2", "C2", extract.get("AC"), away="G2"),
                     seg("C2", "G2", extract.get("CG"), away="A2"),
                     seg("A2", "G2", extract.get("AG"), "highlight", away="C2")]
        fills.append((("A2", "C2", "G2"), "peach"))
        rights.append(("C2", "A2", "G2"))
        names += ["A2", "C2", "G2"]
        offsets.update({"A2": (-12, 16), "C2": (12, 16), "G2": (12, -6)})
        display = {"A2": "A", "C2": "C", "G2": "G"}
    figure = shape(flat, segments, names=names, fills=fills, rights=rights,
                   offsets=offsets, shared=shared)
    figure["solid"] = {"vertices": {k: list(v) for k, v in true.items()},
                       "drawn": "not to scale"}
    if display:
        figure["display"] = display
    return figure


def pyramid(side, height, labels, extract=None):
    """A right square-based pyramid PQRSV over centre M; extract draws VMP."""
    true = {"P": (0, 0, 0), "Q": (side, 0, 0), "R": (side, side, 0),
            "S": (0, side, 0), "V": (side / 2, side / 2, height),
            "M": (side / 2, side / 2, 0)}
    ds, dh = drawn(side), drawn(height) * 1.3
    flat = {k: project(x * ds / side, y * ds / side, z * dh / height)
            for k, (x, y, z) in true.items()}
    segments = [seg("P", "Q", labels.get("PQ"), away="R"), seg("Q", "R"),
                seg("R", "S", role="guide"), seg("S", "P", role="guide"),
                seg("V", "Q"), seg("V", "R"), seg("V", "S", role="guide"),
                seg("V", "M", role="guide"), seg("M", "P", role="guide"),
                seg("V", "P", labels.get("VP"), "highlight", away="Q")]
    names = ["P", "Q", "R", "S", "V", "M"]
    offsets = name_offsets(flat, names[:5], centre_of([flat[k] for k in "PQRSV"]))
    offsets["M"] = (13, 4)
    fills, rights, display = [], [], {}
    if extract is not None:
        scale = dh / height
        left = max(x for x, _ in flat.values()) + 0.9
        corner = side / math.sqrt(2) * scale
        flat.update({"M2": (left, 0), "P2": (left + corner, 0),
                     "V2": (left, height * scale)})
        segments += [seg("M2", "P2", extract.get("MP"), away="V2"),
                     seg("M2", "V2", extract.get("VM"), away="P2"),
                     seg("V2", "P2", extract.get("VP"), "highlight", away="M2")]
        fills.append((("M2", "P2", "V2"), "green"))
        rights.append(("M2", "P2", "V2"))
        names += ["M2", "P2", "V2"]
        offsets.update({"M2": (-12, 16), "P2": (12, 16), "V2": (-12, -6)})
        display = {"M2": "M", "P2": "P", "V2": "V"}
    figure = shape(flat, segments, names=names, fills=fills, rights=rights,
                   dots=("M",), offsets=offsets)
    figure["solid"] = {"vertices": {k: list(v) for k, v in true.items()},
                       "drawn": "not to scale"}
    if display:
        figure["display"] = display
    return figure


def cuboid_link(seed):
    """The cuboid stages 23 and 24 share, drawn once per seed."""
    if seed == 0:
        return (3, 4, 12)
    return Random("pythagoras.cuboid.%d" % seed).choice(CUBOIDS)


def s23_which_triangle(rng, link):
    a, b, h = link
    edges = {"AB": str(a), "BC": str(b), "AE": str(h)}
    return [
        question("solid_name",
                 ["Name the diagonal across the bottom face, starting at A."],
                 "AC", ["It joins opposite corners of the face ABCD."],
                 cuboid(link, edges, shared=True)),
        question("solid_name",
                 ["Name the space diagonal from A: the one that passes through "
                  "the inside of the cuboid."],
                 "AG", ["G is the corner furthest from A."]),
        question("solid_triangle",
                 ["Which right-angled triangle has sides AC, CG and AG?",
                  "Where is its right angle?"],
                 "Triangle ACG, with the right angle at C.",
                 ["CG is vertical and AC lies flat on the bottom face, so they "
                  "meet at a right angle."],
                 worked=cuboid(link, edges, plane=True, space=True, extract={})),
        question("solid_triangle",
                 ["Explain why AB, BC and AG cannot be the three sides of one "
                  "triangle."],
                 "AB and BC meet at B. The side that joins their other ends is "
                 "AC, not AG. AG belongs to triangle ACG."),
    ]


def s24_across(rng, link):
    a, b, h = link
    across = math.isqrt(a * a + b * b)
    space = math.isqrt(across * across + h * h)
    if rng is None:
        p, q, r = 6, 8, 24
    else:
        p, q, r = rng.choice([c for c in CUBOIDS if c != link])
    longest = math.isqrt(p * p + q * q + r * r)
    figure = cuboid(link, {"AB": str(a), "BC": str(b), "AE": str(h)},
                    plane=True, space=True, extract={"CG": str(h)}, shared=True)
    return [
        question("solid_length", ["Find AC."], "AC = %d" % across,
                 ["AC² = %d² + %d² = %d, so AC = %d"
                  % (a, b, across * across, across)], figure),
        question("solid_length", ["Find AG."], "AG = %d" % space,
                 ["Triangle ACG has its right angle at C.",
                  "AG² = AC² + CG² = %d² + %d² = %d, so AG = %d"
                  % (across, h, space * space, space)]),
        question("solid_formula", ["Show that AG² = %d² + %d² + %d²." % (a, b, h)],
                 "AG² = AC² + CG², and AC² = %d² + %d². So AG² = %d² + %d² + %d²."
                 % (a, b, a, b, h),
                 ["Put the first calculation inside the second: there is no "
                  "need to round AC."]),
        question("solid_length",
                 ["A cuboid measures %d by %d by %d." % (p, q, r),
                  "Find the length of its longest diagonal."],
                 "The longest diagonal is %d." % longest,
                 ["√(%d² + %d² + %d²) = √%d = %d"
                  % (p, q, r, longest * longest, longest)]),
    ]


def s25_further(rng):
    if rng is None:
        cube, (a, b, diagonal), (side, height) = 5, (5, 12, 15), (6, 4)
    else:
        cube = rng.randint(2, 9)
        a = rng.randint(2, 9)
        b = rng.randint(a + 1, 12)
        diagonal = math.isqrt(a * a + b * b) + rng.randint(1, 4)
        need(not is_square(diagonal * diagonal - a * a - b * b))
        side, height = rng.choice((4, 6, 8, 10)), rng.randint(2, 8)
    face = 2 * cube * cube
    inside = diagonal * diagonal - a * a - b * b
    half_diagonal = side * side // 2
    edge = half_diagonal + height * height
    return [
        question("solid_exact",
                 ["The cube has edges of length %d." % cube,
                  "Find the diagonal AC of the bottom face exactly."],
                 "AC = " + rt(*simplest(face)),
                 ["AC² = %d² + %d² = %d" % (cube, cube, face)] + surd_steps(face),
                 cuboid((cube, cube, cube), {"AB": str(cube), "AC": "x"},
                        face=True)),
        question("solid_exact",
                 ["Find the space diagonal AG of the same cube exactly."],
                 "AG = " + rt(*simplest(3 * cube * cube)),
                 ["AG² = AC² + CG² = %d + %d = %d" % (face, cube * cube,
                                                      3 * cube * cube)]
                 + surd_steps(3 * cube * cube),
                 cuboid((cube, cube, cube), {"AB": str(cube), "AG": "x"},
                        plane=True, space=True,
                        extract={"AC": rt(*simplest(face)), "CG": str(cube),
                                 "AG": "x"})),
        question("solid_exact",
                 ["A cuboid has edges %d, %d and h. Its space diagonal AG is %d."
                  % (a, b, diagonal), "Find h exactly."],
                 "h = " + rt(*simplest(inside)),
                 ["AG² = %d² + %d² + h², so h² = %d − %d − %d = %d"
                  % (a, b, diagonal * diagonal, a * a, b * b, inside)]
                 + surd_steps(inside),
                 cuboid((a, b, math.sqrt(inside)),
                        {"AB": str(a), "BC": str(b), "AE": "h",
                         "AG": str(diagonal)}, plane=True, space=True)),
        question("solid_exact",
                 ["The pyramid has a square base PQRS of side %d. Its top V is %d "
                  "directly above M, the centre of the base." % (side, height),
                  "Find the length of the sloping edge VP exactly."],
                 "VP = " + rt(*simplest(edge)),
                 ["M is the centre, so MP is half the diagonal of the base: "
                  "MP² = %d" % half_diagonal,
                  "VP² = MP² + VM² = %d + %d = %d" % (half_diagonal,
                                                      height * height, edge)]
                 + surd_steps(edge)
                 + ["VP is a sloping edge, to a corner. The slant height goes to "
                    "the middle of a side and is shorter."],
                 pyramid(side, height, {"PQ": str(side)},
                         {"MP": rt(*simplest(half_diagonal)),
                          "VM": str(height), "VP": "x"})),
    ]


# ---- Algebra, review and challenge (stages 26-28) ------------------------

def s26_algebra(rng):
    if rng is None:
        (known, hidden, hyp) = (4, 3, 5)
        equal_hyp = 10
        (p, q, r), k = (3, 4, 5), 4
        m, n = 5, 1
    else:
        t = rng.choice(TRIPLES[:8])
        hidden_index = rng.randrange(2)
        hidden, known, hyp = t[hidden_index], t[1 - hidden_index], t[2]
        equal_hyp = rng.choice(range(4, 21, 2))
        p, q, r = rng.choice(((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)))
        if rng.random() < 0.5:
            p, q = q, p
        k = rng.randint(2, 5)
        m, n = rng.choice(((3, 1), (5, 1), (7, 1), (6, 2), (8, 2)))
    half = equal_hyp * equal_hyp // 2
    answer = (m * m - n * n) // (2 * n)
    return [
        question("algebraic", ["Find x."], "x = %d" % hidden,
                 ["x² + %d² = %d²" % (known, hyp),
                  "x² + %d = %d" % (known * known, hyp * hyp),
                  "x² = %d, so x = %d" % (hidden * hidden, hidden)],
                 tri((hidden, known), {"a": "x", "b": str(known), "h": str(hyp)})),
        question("algebraic", ["Find x exactly."], "x = " + rt(*simplest(half)),
                 ["x² + x² = %d²" % equal_hyp,
                  "2x² = %d, so x² = %d" % (equal_hyp * equal_hyp, half)]
                 + surd_steps(half),
                 tri((equal_hyp / math.sqrt(2), equal_hyp / math.sqrt(2)),
                     {"a": "x", "b": "x", "h": str(equal_hyp)}, 35)),
        question("algebraic", ["Find x."], "x = %d" % k,
                 ["(%dx)² + (%dx)² = %d²" % (p, q, r * k),
                  "%dx² + %dx² = %d" % (p * p, q * q, (r * k) ** 2),
                  "%dx² = %d, so x² = %d and x = %d"
                  % (r * r, (r * k) ** 2, k * k, k)],
                 tri((p * k, q * k), {"a": "%dx" % p, "b": "%dx" % q,
                                      "h": str(r * k)}, 310)),
        question("algebraic", ["Find x."], "x = %d" % answer,
                 ["x² + %d² = (x + %d)²" % (m, n),
                  "x² + %d = x² + %dx + %d" % (m * m, 2 * n, n * n),
                  "The x² terms cancel: %d = %dx + %d, so x = %d"
                  % (m * m, 2 * n, n * n, answer)],
                 tri((answer, m), {"a": "x", "b": str(m), "h": "x + %d" % n},
                     180)),
    ]


def s27_what_can_we_find(rng):
    if rng is None:
        (width, length, diagonal) = (8, 15, 17)
        (diameter, near) = (20, 16)
        p, q = (-1, 3), (7, 9)
        (x, y, z, d), claim = (2, 3, 6, 7), 7
    else:
        t = rng.choice(TRIPLES[:8])
        width, length, diagonal = min(t[:2]), max(t[:2]), t[2]
        c = rng.choice(TRIPLES[:8])
        diameter, near = c[2], rng.choice(c[:2])
        dx, dy = rng.choice(((6, 8), (8, 6)))
        p = (rng.randint(-5, 2), rng.randint(-5, 2))
        q = (p[0] + dx, p[1] + rng.choice((1, -1)) * dy)
        x, y, z, d = rng.choice(LONG_DIAGONALS)
        claim = d if rng.random() < 0.5 else d + rng.choice((-1, 1))
    far = math.isqrt(diameter * diameter - near * near)
    area = near * far / 2
    gap = math.isqrt((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)
    mid = ((p[0] + q[0]) // 2, (p[1] + q[1]) // 2)
    total = x * x + y * y + z * z
    if claim == d:
        verdict = ("Correct: %d² + %d² + %d² = %d + %d + %d = %d = %d²."
                   % (x, y, z, x * x, y * y, z * z, total, d))
    else:
        verdict = ("Not quite: %d² + %d² + %d² = %d, so the longest diagonal is "
                   "√%d = %d, not %d." % (x, y, z, total, total, d, claim))
    return [
        question("mixed", ["Find the width of the rectangle, then its area."],
                 "Width %d; area %d square units." % (width, width * length),
                 ["First fact: the diagonal makes a right-angled triangle.",
                  "Width² = %d² − %d² = %d, so the width is %d"
                  % (diagonal, length, width * width, width)],
                 rectangle(length, width, {"across": str(length),
                                           "diagonal": str(diagonal)})),
        question("mixed", ["AB is a diameter. Find the area of triangle ABC."],
                 "BC = %d; area %s square units." % (far, num(area)),
                 ["First fact: the angle in a semicircle is 90°, so angle C is "
                  "a right angle.",
                  "BC² = %d² − %d² = %d, so BC = %d" % (diameter, near,
                                                        far * far, far),
                  "Area = ½ × %d × %d = %s" % (near, far, num(area))],
                 semicircle(diameter, near, ("A", "B", "C"),
                            {"diameter": str(diameter), "near": str(near)},
                            False)),
        question("mixed",
                 ["P%s and Q%s." % (at(p), at(q)),
                  "Find the distance PQ and the midpoint of PQ."],
                 "Distance %d; midpoint %s." % (gap, at(mid)),
                 ["From P to Q, move %d right and %d %s."
                  % (q[0] - p[0], abs(q[1] - p[1]),
                     "up" if q[1] >= p[1] else "down"),
                  "Distance = √(%d² + %d²) = %d" % (abs(q[0] - p[0]),
                                                    abs(q[1] - p[1]), gap),
                  "Midpoint: add and halve each coordinate."]),
        question("mixed",
                 ["A cuboid measures %d by %d by %d." % (x, y, z),
                  "A student says its longest diagonal is %d. Decide whether the "
                  "student is right, and show why." % claim],
                 verdict,
                 ["First fact: the longest diagonal squared is the sum of the "
                  "three squared edges."]),
    ]


def s28_challenge(rng):
    if rng is None:
        diagonal = 12
        a, k, c = 8, 7, 17
    else:
        diagonal = rng.randint(6, 16)
        t = rng.choice([t for t in TRIPLES[1:10]])
        a, k, c = t[0], t[1] - t[0], t[2]
    area = diagonal * diagonal / 2
    side = diagonal / math.sqrt(2)
    constant = (k * k - c * c) // 2
    square_figure = shape({"P": (0, 0), "Q": (side, 0), "R": (side, side),
                           "S": (0, side)},
                          [seg("P", "Q"), seg("Q", "R"), seg("R", "S"),
                           seg("S", "P"),
                           seg("P", "R", str(diagonal), away="Q")])
    return [
        question("challenge",
                 ["A square has a diagonal of length %d." % diagonal,
                  "Find its exact area without working out the side length "
                  "first."],
                 "Area %s square units." % num(area),
                 ["Call the side x: x² + x² = %d²" % diagonal,
                  "2x² = %d, so x² = %s" % (diagonal * diagonal, num(area)),
                  "The area is x², so no square root is needed."],
                 square_figure),
        question("challenge",
                 ["A right-angled triangle has three consecutive whole-number "
                  "side lengths. Its shortest side is x.",
                  "Write the equation x must satisfy, and simplify it."],
                 "x² + (x + 1)² = (x + 2)², which simplifies to x² − 2x − 3 = 0.",
                 ["The sides are x, x + 1 and x + 2; the longest is the "
                  "hypotenuse.",
                  "x² + x² + 2x + 1 = x² + 4x + 4"]),
        question("challenge",
                 ["Solve x² − 2x − 3 = 0.",
                  "Which solution gives a real triangle? What is the triangle?"],
                 "(x − 3)(x + 1) = 0, so x = 3 or x = −1. A length cannot be "
                 "negative, so x = 3: the triangle is 3, 4, 5.",
                 ["We are back where the ladder began."]),
        question("challenge",
                 ["A right-angled triangle has shorter sides x and x + %d and "
                  "hypotenuse %d." % (k, c), "Find the lengths of its sides."],
                 "x² + (x + %d)² = %d gives x² + %dx − %d = 0, so "
                 "(x + %d)(x − %d) = 0. x = %d: the sides are %d, %d and %d."
                 % (k, c * c, k, -constant, a + k, a, a, a, a + k, c),
                 ["Expand: x² + x² + %dx + %d = %d" % (2 * k, k * k, c * c),
                  "Halve: x² + %dx − %d = 0" % (k, -constant),
                  "The negative root is not a length."],
                 tri((a, a + k), {"a": "x", "b": "x + %d" % k, "h": str(c)}, 35)),
    ]
def s29_backwards(rng):
    """A perimeter gives an area, or an area gives a perimeter."""
    if rng is None:
        (half, tall, side), (run, height, slope), top = (8, 15, 17), (
            6, 8, 10), 10
        (short, long, edge), (width, length, across) = (5, 12, 13), (6, 8, 10)
    else:
        pool = [t for t in POOL if t[2] <= 30 and t[1] <= 3 * t[0]]
        half, tall, side = rng.choice(pool)
        if rng.random() < .5:
            half, tall = tall, half
        run, height, slope = rng.choice(pool)
        top = rng.randint(6, 16)
        short, long, edge = rng.choice(pool)
        width, length, across = rng.choice(pool)
        used = [tuple(sorted((half, tall))), (run, height), (short, long),
                (width, length)]
        need(len(set(used)) == 4 and .5 <= height / (top + run) <= 1.2)
    base = 2 * half
    around = base + 2 * side
    bottom = top + run
    area = height * (top + bottom) / 2
    lozenge = shape(
        {"A": (0, short), "B": (long, 0), "C": (0, -short), "D": (-long, 0)},
        [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"),
         seg("A", "C", str(2 * short), "construction", away="D")],
        names="ABCD",
        ticks=((("A", "B"), 1), (("B", "C"), 1), (("C", "D"), 1),
               (("D", "A"), 1)))
    total = width + length
    box = width * length
    return [
        question("backwards",
                 ["This isosceles triangle has a perimeter of %d cm. Its base "
                  "is %d cm." % (around, base), "Find its area."],
                 "%d cm²" % (half * tall),
                 ["Each equal side = (%d − %d) ÷ 2 = %d" % (around, base,
                                                          side),
                  "Height² = %d² − %d² = %d, so the height is %d" % (
                      side, half, tall * tall, tall),
                  "Area = %d × %d ÷ 2 = %d" % (base, tall, half * tall)],
                 shape({"B": (0, 0), "C": (base, 0), "A": (half, tall)},
                       [seg("A", "B"), seg("A", "C"),
                        seg("B", "C", str(base), away="A")],
                       ticks=((("A", "B"), 1), (("A", "C"), 1))),
                 isosceles(half, tall, str(side), str(base), str(tall))),
        question("backwards",
                 ["This trapezium has an area of %s cm²." % num(area),
                  "Find its perimeter."], "%d cm" % (
                      top + bottom + height + slope),
                 ["%d × (%d + b) ÷ 2 = %s, so the longer parallel side b is "
                  "%d" % (height, top, num(area), bottom),
                  "Slope² = %d² + (%d − %d)² = %d, so the slope is %d" % (
                      height, bottom, top, slope * slope, slope),
                  "%d + %d + %d + %d = %d" % (
                      top, bottom, height, slope,
                      top + bottom + height + slope)],
                 trapezium(top, run, height,
                           {"short": str(top), "height": str(height)}),
                 trapezium(top, run, height,
                           {"short": str(top), "height": str(height),
                            "base": str(bottom), "slope": str(slope)},
                           "shown")),
        question("backwards",
                 ["ABCD is a rhombus with a perimeter of %d cm. The diagonal "
                  "AC is %d cm." % (4 * edge, 2 * short),
                  "Find the area of the rhombus."],
                 "%d cm²" % (2 * short * long),
                 ["Each side = %d ÷ 4 = %d" % (4 * edge, edge),
                  "The diagonals cross at right angles and cut each other in "
                  "half.",
                  "Half of BD: √(%d² − %d²) = %d" % (edge, short, long),
                  "Area = 4 × (%d × %d ÷ 2) = %d" % (short, long,
                                                   2 * short * long)],
                 lozenge),
        question("backwards",
                 ["A rectangle has a perimeter of %d cm and a diagonal of "
                  "%d cm." % (2 * total, across),
                  "Find its area. You do not need the length and the width."],
                 "%d cm²" % box,
                 ["Let the sides be a and b. Then a + b = %d and a² + b² = "
                  "%d" % (total, across * across),
                  "(a + b)² = a² + b² + 2ab, so %d = %d + 2ab" % (
                      total * total, across * across),
                  "ab = (%d − %d) ÷ 2 = %d" % (total * total,
                                              across * across, box)],
                 rectangle(length, width, {"diagonal": str(across)})),
    ]


# ---- Assembly ------------------------------------------------------------

BUILDERS = (
    s01_belong, s02_just_those, s03_squares, s04_can_we,
    s05_which_side, s06_equation, s07_hypotenuse, s08_shorter_side,
    s09_independent, s10_add_or_subtract,
    s11_not_integer, s12_checking, s13_converse, s14_exact,
    s15_hidden, s16_put_to_work, s17_grid, s18_no_grid,
    s19_connected, s20_semicircle, s21_tangent, s22_chords,
    s23_which_triangle, s24_across, s25_further,
    s26_algebra, s27_what_can_we_find, s28_challenge, s29_backwards,
)

# Linked stages share data drawn once per seed. Each group has its own
# seeded draw, so adding a group never changes another group's sets.
LINK_MAKERS = {
    s06_equation: linked, s07_hypotenuse: linked,
    s15_hidden: hidden_link, s16_put_to_work: hidden_link,
    s23_which_triangle: cuboid_link, s24_across: cuboid_link,
}

signature = ladder_kit.signature


def sections(seed):
    made = {}
    builders = []
    for builder in BUILDERS:
        maker = LINK_MAKERS.get(builder)
        if maker is None:
            builders.append(builder)
            continue
        if maker not in made:
            made[maker] = maker(seed)
        builders.append(lambda rng, b=builder, link=made[maker]: b(rng, link))
    yield from ladder_kit.vary(
        "pythagoras", builders, plan.STAGES, seed, plan.expected_form)