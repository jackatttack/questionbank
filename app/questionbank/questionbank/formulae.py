"""Formulae v1, Foundation stages: using formulae, then changing the subject.

Role: generate · Part of: questionbank/formulae · Pure

Stages 1-4 use and write formulae: substitution with negatives and
decimals, units and fixed charges, writing formulae from words and
comparing two of them. Stages 5-13 change the subject: one inverse
operation, then two, negative terms, brackets, a subject in the
denominator, squares and roots, cubes, checking a rearrangement by
substitution, and a mixed review. Stages 14-18 (Higher) collect a
repeated subject: on both sides, after expanding, in a fraction and
squared, then a mixed review ending with a find-the-mistake.

Each stage builder takes rng (None gives the authored Set A) and returns
four questions. Formulae use the plain notation the Substitution paper
prints: 3x, (y - 2)/3, √(E/5), ∛V. tests/smoke_formulae.py checks every
answer independently with SymPy, so a prompt and its answer must agree.

Wording (teacher, 17 Dec): every prompt says exactly what to find and,
where it matters, in which units.
"""

from fractions import Fraction as F

from . import formulae_plan as plan
from . import ladder_kit
from .expanding_questions import maths, words
from .substitution import show, substituted


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

PAIRS = (("y", "x"), ("p", "q"), ("m", "n"), ("k", "t"), ("a", "b"),
         ("w", "z"))                                        # (formula letter, subject)
TRIPLES = (("P", "Q", "R"), ("T", "a", "b"), ("y", "m", "n"), ("A", "B", "C"),
           ("W", "c", "d"))
PRODUCTS = (("V", "I", "R"), ("F", "m", "a"), ("d", "s", "t"), ("P", "I", "V"),
            ("A", "l", "w"))                               # V = IR, make I
RATES = (("s", "d", "t"), ("D", "m", "V"), ("a", "v", "t"), ("I", "V", "R"),
         ("p", "F", "A"))                                  # s = d/t, make d
SUMS = (("P", "a", "b"), ("C", "n", "k"), ("T", "x", "y"))        # P = 2a + b, make a
LINES = (("v", "u", "a", "t"), ("C", "f", "r", "n"), ("y", "c", "m", "x"),
         ("T", "a", "d", "n"), ("W", "s", "p", "h"))       # v = u + at, make t
DIFFERENCES = (("A", "c", "d"), ("y", "k", "x"), ("P", "m", "n"))  # A = c - 2d, make d
BRACKETS = (("P", "l", "w"), ("T", "a", "b"), ("y", "m", "n"))   # P = 2(l + w)
SPEEDS = (("s", "d", "t"), ("a", "v", "t"), ("I", "V", "R"),
          ("c", "n", "p"))                                 # s = d/t, make t
DENSITIES = (("P", "F", "A"), ("D", "m", "V"), ("p", "F", "A"),
             ("k", "w", "h"))                              # P = F/A, make A
SQUARES = (("A", "r"), ("y", "x"), ("k", "m"), ("E", "c"), ("S", "n"))
ENERGIES = (("E", "v"), ("y", "x"), ("P", "n"))
ROOTS = (("T", "L"), ("y", "x"), ("p", "q"))
CUBES = (("V", "x"), ("y", "a"), ("k", "n"), ("A", "s"), ("m", "r"))
NAMES = ("Jo", "Sam", "Priya", "Ali", "Kim")

SHAPES = (
    ("A rectangle is l cm long and w cm wide. Write a formula for its "
     "perimeter, P cm.", "P = 2l + 2w", ("l", "w"),
     lambda v: 2 * v["l"] + 2 * v["w"],
     "Add all four sides: two lengths and two widths."),
    ("A square has sides of length x cm. Write a formula for its "
     "perimeter, P cm.", "P = 4x", ("x",),
     lambda v: 4 * v["x"],
     "A square has four equal sides."),
    ("An isosceles triangle has two sides of length a cm and a base of "
     "length b cm. Write a formula for its perimeter, P cm.", "P = 2a + b",
     ("a", "b"), lambda v: 2 * v["a"] + v["b"],
     "Add the two equal sides and the base."),
    ("An equilateral triangle has sides of length s cm. Write a formula for "
     "its perimeter, P cm.", "P = 3s", ("s",),
     lambda v: 3 * v["s"],
     "An equilateral triangle has three equal sides."),
    ("A rectangle is x cm wide and twice as long as it is wide. Write a "
     "formula for its perimeter, P cm.", "P = 6x", ("x",),
     lambda v: 6 * v["x"],
     "The length is 2x, so P = 2x + 2x + x + x."),
)


# ---- Small helpers ------------------------------------------------------

def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def pick(rng, reference, options):
    return reference if rng is None else rng.choice(options)


def whole(rng, reference, low, high):
    return reference if rng is None else rng.randint(low, high)


def two_of(rng, reference, low, high):
    return reference if rng is None else tuple(rng.sample(range(low, high + 1), 2))


def times(k, letter):
    """3x, x (never 1x), 0.05m."""
    return letter if k == 1 else show(k) + letter


def and_list(parts):
    parts = list(parts)
    if len(parts) == 1:
        return parts[0]
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def money(value, pence=False):
    """£40, £1.50; pence=True always shows two decimal places."""
    value = F(value)
    if value.denominator == 1 and not pence:
        return "£%d" % value
    hundredths = value * 100
    need(hundredths.denominator == 1)
    return "£%d.%02d" % divmod(int(hundredths), 100)


def teaching(*lines):
    """Alternate words and maths: an instruction, then the line it gives."""
    return [words(line) if index % 2 == 0 else maths(line)
            for index, line in enumerate(lines)]


def item(code, prompt, answer, model, steps):
    return {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": model.get("formula", prompt[-1]),
        "prompt": list(prompt),
        "result": answer,
        "formula_model": model,
        "teaching_steps": steps,
    }


# ---- Using formulae ------------------------------------------------------

def value(code, formula, subject, values, rule, intro=()):
    """Substitute given values into a formula."""
    given = {name: F(raw) for name, raw in values}
    texts = {name: show(given[name]) for name in given}
    answer = F(rule(given))
    rhs = formula.split(" = ", 1)[1]
    ask = "Work out the value of %s when %s." % (
        subject, and_list("%s = %s" % (name, texts[name]) for name, _ in values))
    return item(
        code, list(intro) + [formula, ask], "%s = %s" % (subject, show(answer)),
        {"task": "value", "formula": formula,
         "values": {name: str(v) for name, v in given.items()},
         "shown": texts, "answer": str(answer)},
        teaching("Substitute the values into the formula.",
                 "%s = %s" % (subject, substituted(rhs, texts)),
                 "Work it out.",
                 "%s = %s" % (subject, show(answer))),
    )


def meaning(code, rate, fixed):
    need(rate != fixed)
    formula = "C = %dh + %d" % (rate, fixed)
    return item(
        code,
        ["The cost, C pounds, of hiring a bike for h hours is given by",
         formula,
         "What does the %d stand for? What does the %d stand for?" % (fixed, rate)],
        "%d is a fixed charge of £%d, paid however long the bike is hired. "
        "%d is the cost of £%d for each hour." % (fixed, fixed, rate, rate),
        {"task": "meaning", "formula": formula, "numbers": [fixed, rate]},
        [words("The %d is added once, whatever the value of h." % fixed),
         words("The %d is multiplied by h, so it is paid for every hour." % rate)],
    )


def time_unit(code, speed, minutes):
    hours = F(minutes, 60)
    distance = speed * hours
    return item(
        code,
        ["d = st",
         "d is the distance in km, s is the speed in km/h and t is the time "
         "in hours.",
         "Work out d when s = %d and t = %d minutes." % (speed, minutes)],
        "d = %s km" % show(distance),
        {"task": "value", "formula": "d = st",
         "values": {"s": str(speed), "t": str(hours)}, "shown": {"s": str(speed)},
         "answer": str(distance),
         "converted": {"t": [str(minutes), "minutes", "hours"]}},
        teaching("Change the time into hours first: %d minutes = %s hours."
                 % (minutes, show(hours)),
                 "d = %d × %s" % (speed, show(hours)),
                 "Work it out.",
                 "d = %s" % show(distance)),
    )


def length_unit(code, metres, width):
    length = F(metres) * 100
    area = length * width
    return item(
        code,
        ["A = lw",
         "A is the area of a rectangle in cm². l is its length and w is its "
         "width, both in cm.",
         "Work out A when l = %s m and w = %d cm." % (show(F(metres)), width)],
        "A = %s cm²" % show(area),
        {"task": "value", "formula": "A = lw",
         "values": {"l": str(length), "w": str(width)}, "shown": {"w": str(width)},
         "answer": str(area),
         "converted": {"l": [str(F(metres)), "m", "cm"]}},
        teaching("Change the length into centimetres first: %s m = %s cm."
                 % (show(F(metres)), show(length)),
                 "A = %s × %d" % (show(length), width),
                 "Work it out.",
                 "A = %s" % show(area)),
    )


def charge(code, lines, letter, fixed, rate, amount, amount_words, noun):
    """A fixed fee plus a rate: write the formula, then use it."""
    formula = "C = %s + %s" % (times(rate, letter), show(fixed))
    cost = rate * amount + fixed
    points = [[{letter: str(n)}, str(rate * n + fixed)] for n in (1, 2, amount)]
    return item(
        code, lines,
        "%s. For %s, C = %s × %d + %s = %s, so the %s is %s." % (
            formula, amount_words, show(rate), amount, show(fixed), show(cost),
            noun, money(cost)),
        {"task": "construct", "formula": formula, "points": points},
        teaching("The fixed fee is added once. The rate is multiplied by %s."
                 % letter, formula,
                 "Substitute %s = %d." % (letter, amount),
                 "C = %s × %d + %s = %s" % (show(rate), amount, show(fixed),
                                           show(cost))),
    )


def construct(code, lines, formula, letters, rule, reason):
    samples = ((1, 2), (3, 5), (4, 7))
    points = [[{n: str(s) for n, s in zip(letters, sample)},
               str(rule({n: F(s) for n, s in zip(letters, sample)}))]
              for sample in samples]
    return item(code, lines, formula,
                {"task": "construct", "formula": formula, "points": points},
                [words(reason), maths(formula)])


def compare(code, fixed, rate_a, rate_b, minutes):
    plan_a = "C = %s + %s" % (show(fixed), times(rate_a, "m"))
    plan_b = "C = %s" % times(rate_b, "m")
    cost_a = fixed + rate_a * minutes
    cost_b = rate_b * minutes
    need(cost_a != cost_b)
    cheaper = "A" if cost_a < cost_b else "B"
    return item(
        code,
        ["Two phone plans charge C pounds for m minutes of calls.",
         "Plan A:  " + plan_a,
         "Plan B:  " + plan_b,
         "Which plan is cheaper for %d minutes? Show your working." % minutes],
        "Plan A costs %s and Plan B costs %s, so Plan %s is cheaper." % (
            money(cost_a, True), money(cost_b, True), cheaper),
        {"task": "compare", "plans": {"A": plan_a, "B": plan_b},
         "values": {"m": str(minutes)},
         "costs": {"A": str(cost_a), "B": str(cost_b)}, "cheaper": cheaper},
        teaching("Substitute m = %d into Plan A." % minutes,
                 "C = %s + %s × %d = %s" % (show(fixed), show(rate_a), minutes,
                                          show(cost_a)),
                 "Substitute m = %d into Plan B." % minutes,
                 "C = %s × %d = %s" % (show(rate_b), minutes, show(cost_b))),
    )


# ---- Changing the subject: families ---------------------------------------

def subject(code, formula, letter, answer, moves, positive=False):
    ask = "Make %s the subject of the formula." % letter
    if positive:
        ask += " %s is positive." % letter
    full = "%s = %s" % (letter, answer)
    return item(code, [ask, formula], full,
                {"task": "subject", "formula": formula, "subject": letter,
                 "answer": full},
                teaching(*moves))


def on_left(letter):
    return "Write it with %s on the left." % letter


def add_constant(code, out, sub, k):
    return subject(code, "%s = %s + %d" % (out, sub, k), sub,
                   "%s - %d" % (out, k),
                   ("Subtract %d from both sides." % k, "%s - %d = %s" % (out, k, sub),
                    on_left(sub), "%s = %s - %d" % (sub, out, k)))


def subtract_constant(code, out, sub, k):
    return subject(code, "%s = %s - %d" % (out, sub, k), sub,
                   "%s + %d" % (out, k),
                   ("Add %d to both sides." % k, "%s + %d = %s" % (out, k, sub),
                    on_left(sub), "%s = %s + %d" % (sub, out, k)))


def add_letter(code, out, first, sub):
    return subject(code, "%s = %s + %s" % (out, first, sub), sub,
                   "%s - %s" % (out, first),
                   ("Subtract %s from both sides." % first,
                    "%s - %s = %s" % (out, first, sub),
                    on_left(sub), "%s = %s - %s" % (sub, out, first)))


def take_from(code, out, sub, k):
    return subject(code, "%s = %d - %s" % (out, k, sub), sub,
                   "%d - %s" % (k, out),
                   ("Add %s to both sides." % sub, "%s + %s = %d" % (out, sub, k),
                    "Subtract %s from both sides." % out,
                    "%s = %d - %s" % (sub, k, out)))


def multiple(code, out, sub, k):
    return subject(code, "%s = %s" % (out, times(k, sub)), sub,
                   "%s/%d" % (out, k),
                   ("Divide both sides by %d." % k, "%s/%d = %s" % (out, k, sub),
                    on_left(sub), "%s = %s/%d" % (sub, out, k)))


def product(code, out, sub, other):
    return subject(code, "%s = %s%s" % (out, sub, other), sub,
                   "%s/%s" % (out, other),
                   ("Divide both sides by %s." % other,
                    "%s/%s = %s" % (out, other, sub),
                    on_left(sub), "%s = %s/%s" % (sub, out, other)))


def fraction(code, out, sub, k):
    return subject(code, "%s = %s/%d" % (out, sub, k), sub,
                   "%d%s" % (k, out),
                   ("Multiply both sides by %d." % k, "%d%s = %s" % (k, out, sub),
                    on_left(sub), "%s = %d%s" % (sub, k, out)))


def over_letter(code, out, sub, other):
    return subject(code, "%s = %s/%s" % (out, sub, other), sub,
                   "%s%s" % (out, other),
                   ("Multiply both sides by %s." % other,
                    "%s%s = %s" % (out, other, sub),
                    on_left(sub), "%s = %s%s" % (sub, out, other)))


def two_step(code, out, sub, a, b):
    return subject(code, "%s = %s + %d" % (out, times(a, sub), b), sub,
                   "(%s - %d)/%d" % (out, b, a),
                   ("Subtract %d from both sides." % b,
                    "%s - %d = %s" % (out, b, times(a, sub)),
                    "Divide both sides by %d." % a,
                    "%s = (%s - %d)/%d" % (sub, out, b, a)))


def multiple_plus_letter(code, out, sub, other, k):
    return subject(code, "%s = %s + %s" % (out, times(k, sub), other), sub,
                   "(%s - %s)/%d" % (out, other, k),
                   ("Subtract %s from both sides." % other,
                    "%s - %s = %s" % (out, other, times(k, sub)),
                    "Divide both sides by %d." % k,
                    "%s = (%s - %s)/%d" % (sub, out, other, k)))


def plus_product(code, out, first, coefficient, sub):
    return subject(code, "%s = %s + %s%s" % (out, first, coefficient, sub), sub,
                   "(%s - %s)/%s" % (out, first, coefficient),
                   ("Subtract %s from both sides." % first,
                    "%s - %s = %s%s" % (out, first, coefficient, sub),
                    "Divide both sides by %s." % coefficient,
                    "%s = (%s - %s)/%s" % (sub, out, first, coefficient)))


def divided_minus(code, out, sub, k, c):
    return subject(code, "%s = %s/%d - %d" % (out, sub, k, c), sub,
                   "%d(%s + %d)" % (k, out, c),
                   ("Add %d to both sides." % c, "%s + %d = %s/%d" % (out, c, sub, k),
                    "Multiply both sides by %d." % k,
                    "%s = %d(%s + %d)" % (sub, k, out, c)))


def minus_multiple(code, out, sub, c, k, leading=False):
    formula = ("%s = -%s + %d" % (out, times(k, sub), c) if leading
               else "%s = %d - %s" % (out, c, times(k, sub)))
    term = times(k, sub)
    return subject(code, formula, sub, "(%d - %s)/%d" % (c, out, k),
                   ("Add %s to both sides, so the %s term is positive." % (term, sub),
                    "%s + %s = %d" % (out, term, c),
                    "Subtract %s from both sides." % out,
                    "%s = %d - %s" % (term, c, out),
                    "Divide both sides by %d." % k,
                    "%s = (%d - %s)/%d" % (sub, c, out, k)))


def letter_minus_multiple(code, out, first, sub, k):
    term = times(k, sub)
    return subject(code, "%s = %s - %s" % (out, first, term), sub,
                   "(%s - %s)/%d" % (first, out, k),
                   ("Add %s to both sides, so the %s term is positive." % (term, sub),
                    "%s + %s = %s" % (out, term, first),
                    "Subtract %s from both sides." % out,
                    "%s = %s - %s" % (term, first, out),
                    "Divide both sides by %d." % k,
                    "%s = (%s - %s)/%d" % (sub, first, out, k)))


def bracket(code, out, sub, k, c, sign):
    undo, back = (("Subtract", "-") if sign == "+" else ("Add", "+"))
    return subject(code, "%s = %d(%s %s %d)" % (out, k, sub, sign, c), sub,
                   "%s/%d %s %d" % (out, k, back, c),
                   ("Divide both sides by %d." % k,
                    "%s/%d = %s %s %d" % (out, k, sub, sign, c),
                    "%s %d %s both sides." % (undo, c, "from" if sign == "+" else "to"),
                    "%s = %s/%d %s %d" % (sub, out, k, back, c)))


def bracket_letters(code, out, first, second, k, subject_first=True):
    sub, other = (first, second) if subject_first else (second, first)
    return subject(code, "%s = %d(%s + %s)" % (out, k, first, second), sub,
                   "%s/%d - %s" % (out, k, other),
                   ("Divide both sides by %d." % k,
                    "%s/%d = %s + %s" % (out, k, first, second),
                    "Subtract %s from both sides." % other,
                    "%s = %s/%d - %s" % (sub, out, k, other)))


def expand_bracket(code, out, sub, k, m, c):
    need(m >= 2)
    return subject(code, "%s = %d(%s - %d)" % (out, k, times(m, sub), c), sub,
                   "(%s + %d)/%d" % (out, k * c, k * m),
                   ("Expand the bracket first.",
                    "%s = %s - %d" % (out, times(k * m, sub), k * c),
                    "Add %d to both sides." % (k * c),
                    "%s + %d = %s" % (out, k * c, times(k * m, sub)),
                    "Divide both sides by %d." % (k * m),
                    "%s = (%s + %d)/%d" % (sub, out, k * c, k * m)))


def denominator_letter(code, out, top, sub):
    return subject(code, "%s = %s/%s" % (out, top, sub), sub,
                   "%s/%s" % (top, out),
                   ("Multiply both sides by %s." % sub,
                    "%s%s = %s" % (out, sub, top),
                    "Divide both sides by %s." % out,
                    "%s = %s/%s" % (sub, top, out)))


def reciprocal(code, out, sub, k):
    return subject(code, "%s = %d/%s" % (out, k, sub), sub,
                   "%d/%s" % (k, out),
                   ("Multiply both sides by %s." % sub,
                    "%s%s = %d" % (sub, out, k),
                    "Divide both sides by %s." % out,
                    "%s = %d/%s" % (sub, k, out)))


def shifted(code, out, sub, k, c, sign):
    undo, back = (("Subtract", "-") if sign == "+" else ("Add", "+"))
    return subject(code, "%s = %d/(%s %s %d)" % (out, k, sub, sign, c), sub,
                   "%d/%s %s %d" % (k, out, back, c),
                   ("Multiply both sides by (%s %s %d)." % (sub, sign, c),
                    "%s(%s %s %d) = %d" % (out, sub, sign, c, k),
                    "Divide both sides by %s." % out,
                    "%s %s %d = %d/%s" % (sub, sign, c, k, out),
                    "%s %d %s both sides." % (undo, c, "from" if sign == "+" else "to"),
                    "%s = %d/%s %s %d" % (sub, k, out, back, c)))


def square(code, out, sub, k):
    root_words = ("Take the square root of both sides. %s is positive, so use "
                  "the positive root." % sub)
    if k == 1:
        return noted(subject(
            code, "%s = %s²" % (out, sub), sub, "√%s" % out,
            (root_words, "%s = √%s" % (sub, out)), positive=True), root_words)
    return noted(subject(
        code, "%s = %d%s²" % (out, k, sub), sub, "√(%s/%d)" % (out, k),
        ("Divide both sides by %d." % k, "%s/%d = %s²" % (out, k, sub),
         root_words, "%s = √(%s/%d)" % (sub, out, k)), positive=True),
        "Divide both sides by %d first. %s" % (k, root_words))


def root(code, out, sub, k=None):
    never = "%s is a square root, so it is never negative." % out
    if k is None:
        return noted(subject(
            code, "%s = √%s" % (out, sub), sub, "%s²" % out,
            ("Square both sides.", "%s² = %s" % (out, sub),
             on_left(sub), "%s = %s²" % (sub, out))),
            "Square both sides. " + never)
    return noted(subject(
        code, "%s = √(%s/%d)" % (out, sub, k), sub, "%d%s²" % (k, out),
        ("Square both sides.", "%s² = %s/%d" % (out, sub, k),
         "Multiply both sides by %d." % k, "%s = %d%s²" % (sub, k, out))),
        "Square both sides, then multiply by %d. %s" % (k, never))


def noted(q, reason):
    """The question with a line for the key to print under its answer."""
    return dict(q, solution=[q["result"], reason])


def cube(code, out, sub, k):
    root_words = "Take the cube root of both sides."
    if k == 1:
        return subject(code, "%s = %s³" % (out, sub), sub, "∛%s" % out,
                       (root_words, "%s = ∛%s" % (sub, out)))
    return subject(code, "%s = %d%s³" % (out, k, sub), sub, "∛(%s/%d)" % (out, k),
                   ("Divide both sides by %d." % k, "%s/%d = %s³" % (out, k, sub),
                    root_words, "%s = ∛(%s/%d)" % (sub, out, k)))


def check_wrong(code, name, u, a, t):
    """Jo divides only u by a: the check shows it fails."""
    v = u + a * t
    claimed = F(v) - F(u, a)
    need(claimed != t)
    return item(
        code,
        ["%s makes t the subject of the formula" % name,
         "v = u + at",
         "%s's answer is  t = v - u/a" % name,
         "Check the answer by substituting u = %d, a = %d and t = %d. Is %s "
         "correct? If not, give the correct formula." % (u, a, t, name)],
        "%s is not correct. With u = %d, a = %d and t = %d, v = %d + %d × %d = "
        "%d. %s's formula gives %d - %s = %s, not %d. The correct formula is "
        "t = (v - u)/a." % (name, u, a, t, u, a, t, v, name, v, show(F(u, a)),
                            show(claimed), t),
        {"task": "check", "formula": "v = u + at", "subject": "t",
         "claimed": "t = v - u/a",
         "values": {"u": str(u), "a": str(a), "t": str(t)}, "correct": False},
        teaching("Work out v from the original formula.",
                 "v = %d + %d × %d = %d" % (u, a, t, v),
                 "Put v, u and a into the answer.",
                 "t = %d - %s = %s" % (v, show(F(u, a)), show(claimed)),
                 "This is not %d, so the answer is wrong. Subtract u first, "
                 "then divide by a." % t,
                 "t = (v - u)/a"),
    )


def check_right(code, name, l, w):
    """Sam's rearrangement is right: the check confirms it."""
    p = 2 * (l + w)
    return item(
        code,
        ["%s makes l the subject of the formula" % name,
         "P = 2(l + w)",
         "%s's answer is  l = P/2 - w" % name,
         "Check the answer by substituting l = %d and w = %d. Is %s correct? "
         "If not, give the correct formula." % (l, w, name)],
        "%s is correct. With l = %d and w = %d, P = 2(%d + %d) = %d, and %s's "
        "formula gives %d/2 - %d = %d, which is l." % (
            name, l, w, l, w, p, name, p, w, l),
        {"task": "check", "formula": "P = 2(l + w)", "subject": "l",
         "claimed": "l = P/2 - w", "values": {"l": str(l), "w": str(w)},
         "correct": True},
        teaching("Work out P from the original formula.",
                 "P = 2(%d + %d) = %d" % (l, w, p),
                 "Put P and w into the answer.",
                 "l = %d/2 - %d = %d" % (p, w, l),
                 "This matches l = %d, so the answer is correct." % l,
                 "l = P/2 - w"),
    )


# ---- Higher: a repeated subject ------------------------------------------
#
# Every worked solution follows one rhythm: clear brackets or fractions,
# collect the terms with the new subject on one side, factorise it out,
# divide. Numerators with more than one term are bracketed so the paper
# prints the whole fraction.

def collect_both(code, first, second, low, high):
    """ax + 3 = bx + 7."""
    need(high > low)
    gap = high - low
    return subject(code, "%sx + %d = %sx + %d" % (first, low, second, high), "x",
                   "%d/(%s - %s)" % (gap, first, second),
                   ("Subtract %sx from both sides." % second,
                    "%sx - %sx + %d = %d" % (first, second, low, high),
                    "Subtract %d from both sides." % low,
                    "%sx - %sx = %d" % (first, second, gap),
                    "Factorise: x is a common factor.",
                    "x(%s - %s) = %d" % (first, second, gap),
                    "Divide both sides by (%s - %s)." % (first, second),
                    "x = %d/(%s - %s)" % (gap, first, second)))


def collect_letter_constant(code, first, k, c, last):
    """kx + 5 = 3x + m."""
    return subject(code, "%sx + %d = %dx + %s" % (first, c, k, last), "x",
                   "(%s - %d)/(%s - %d)" % (last, c, first, k),
                   ("Subtract %dx and %d from both sides." % (k, c),
                    "%sx - %dx = %s - %d" % (first, k, last, c),
                    "Factorise the left side.",
                    "x(%s - %d) = %s - %d" % (first, k, last, c),
                    "Divide both sides by (%s - %d)." % (first, k),
                    "x = (%s - %d)/(%s - %d)" % (last, c, first, k)))


def collect_with_output(code, out, k, coefficient, c):
    """y + 2x = ax + 5."""
    return subject(code, "%s + %dx = %sx + %d" % (out, k, coefficient, c), "x",
                   "(%d - %s)/(%d - %s)" % (c, out, k, coefficient),
                   ("Subtract %sx and %s from both sides." % (coefficient, out),
                    "%dx - %sx = %d - %s" % (k, coefficient, c, out),
                    "Factorise the left side.",
                    "x(%d - %s) = %d - %s" % (k, coefficient, c, out),
                    "Divide both sides by (%d - %s)." % (k, coefficient),
                    "x = (%d - %s)/(%d - %s)" % (c, out, k, coefficient)))


def collect_to_zero(code, first, second, constant):
    """ax - b = cx."""
    return subject(code, "%sx - %s = %sx" % (first, constant, second), "x",
                   "%s/(%s - %s)" % (constant, first, second),
                   ("Subtract %sx from both sides, then add %s to both sides."
                    % (second, constant),
                    "%sx - %sx = %s" % (first, second, constant),
                    "Factorise the left side.",
                    "x(%s - %s) = %s" % (first, second, constant),
                    "Divide both sides by (%s - %s)." % (first, second),
                    "x = %s/(%s - %s)" % (constant, first, second)))


def two_brackets(code, first, second, p, q):
    """a(x + 2) = b(x - 1)."""
    left, right = times(p, first), times(q, second)
    return subject(code, "%s(x + %d) = %s(x - %d)" % (first, p, second, q), "x",
                   "(%s + %s)/(%s - %s)" % (left, right, second, first),
                   ("Expand both brackets.",
                    "%sx + %s = %sx - %s" % (first, left, second, right),
                    "Collect the x terms on the right and the other terms on "
                    "the left.",
                    "%s + %s = %sx - %sx" % (left, right, second, first),
                    "Factorise the right side.",
                    "%s + %s = x(%s - %s)" % (left, right, second, first),
                    "Divide both sides by (%s - %s)." % (second, first),
                    "x = (%s + %s)/(%s - %s)" % (left, right, second, first)))


def number_bracket(code, k, first, second, c):
    """3(x + p) = q(x - 2)."""
    left, right = "%d%s" % (k, first), times(c, second)
    return subject(code, "%d(x + %s) = %s(x - %d)" % (k, first, second, c), "x",
                   "(%s + %s)/(%s - %d)" % (left, right, second, k),
                   ("Expand both brackets.",
                    "%dx + %s = %sx - %s" % (k, left, second, right),
                    "Collect the x terms on the right and the other terms on "
                    "the left.",
                    "%s + %s = %sx - %dx" % (left, right, second, k),
                    "Factorise the right side.",
                    "%s + %s = x(%s - %d)" % (left, right, second, k),
                    "Divide both sides by (%s - %d)." % (second, k),
                    "x = (%s + %s)/(%s - %d)" % (left, right, second, k)))


def output_bracket(code, out, c):
    """y(x - 1) = x + 4."""
    return subject(code, "%s(x - 1) = x + %d" % (out, c), "x",
                   "(%s + %d)/(%s - 1)" % (out, c, out),
                   ("Expand the bracket.",
                    "x%s - %s = x + %d" % (out, out, c),
                    "Collect the x terms on the left and the other terms on "
                    "the right.",
                    "x%s - x = %s + %d" % (out, out, c),
                    "Factorise the left side.",
                    "x(%s - 1) = %s + %d" % (out, out, c),
                    "Divide both sides by (%s - 1)." % out,
                    "x = (%s + %d)/(%s - 1)" % (out, c, out)))


def bracket_rate(code, first, a, b, last):
    """k(2x + 1) = 3x - m."""
    need(a >= 2)
    return subject(code, "%s(%dx + 1) = %dx - %s" % (first, a, b, last), "x",
                   "(%s + %s)/(%d - %d%s)" % (last, first, b, a, first),
                   ("Expand the bracket.",
                    "%d%sx + %s = %dx - %s" % (a, first, first, b, last),
                    "Collect the x terms on the right and the other terms on "
                    "the left.",
                    "%s + %s = %dx - %d%sx" % (last, first, b, a, first),
                    "Factorise the right side.",
                    "%s + %s = x(%d - %d%s)" % (last, first, b, a, first),
                    "Divide both sides by (%d - %d%s)." % (b, a, first),
                    "x = (%s + %s)/(%d - %d%s)" % (last, first, b, a, first)))


def linear_fraction(code, out, sub, a, b, c):
    """y = (3x + 1)/4."""
    need(a >= 2)
    return subject(code, "%s = (%s + %d)/%d" % (out, times(a, sub), b, c), sub,
                   "(%d%s - %d)/%d" % (c, out, b, a),
                   ("Multiply both sides by %d." % c,
                    "%d%s = %s + %d" % (c, out, times(a, sub), b),
                    "Subtract %d from both sides." % b,
                    "%d%s - %d = %s" % (c, out, b, times(a, sub)),
                    "Divide both sides by %d." % a,
                    "%s = (%d%s - %d)/%d" % (sub, c, out, b, a)))


def reciprocal_sum(code, total, first, sub):
    """1/f = 1/u + 1/v, make v."""
    return subject(code, "1/%s = 1/%s + 1/%s" % (total, first, sub), sub,
                   "(%s%s)/(%s - %s)" % (total, first, first, total),
                   ("Subtract 1/%s from both sides." % first,
                    "1/%s = 1/%s - 1/%s" % (sub, total, first),
                    "Write the right side as a single fraction.",
                    "1/%s = (%s - %s)/(%s%s)" % (sub, first, total, total, first),
                    "Turn both sides upside down.",
                    "%s = (%s%s)/(%s - %s)" % (sub, total, first, first, total)))


def fraction_shift(code, out, p, q):
    """y = (x + 2)/(x - 3)."""
    qy = times(q, out)
    return subject(code, "%s = (x + %d)/(x - %d)" % (out, p, q), "x",
                   "(%s + %d)/(%s - 1)" % (qy, p, out),
                   ("Multiply both sides by (x - %d)." % q,
                    "%s(x - %d) = x + %d" % (out, q, p),
                    "Expand the bracket.",
                    "x%s - %s = x + %d" % (out, qy, p),
                    "Collect the x terms on the left and the other terms on "
                    "the right.",
                    "x%s - x = %s + %d" % (out, qy, p),
                    "Factorise the left side.",
                    "x(%s - 1) = %s + %d" % (out, qy, p),
                    "Divide both sides by (%s - 1)." % out,
                    "x = (%s + %d)/(%s - 1)" % (qy, p, out)))


def fraction_scale(code, out, a, p, q):
    """y = (2x - 1)/(x + 4)."""
    need(a >= 2)
    qy = times(q, out)
    return subject(code, "%s = (%dx - %d)/(x + %d)" % (out, a, p, q), "x",
                   "(%s + %d)/(%d - %s)" % (qy, p, a, out),
                   ("Multiply both sides by (x + %d)." % q,
                    "%s(x + %d) = %dx - %d" % (out, q, a, p),
                    "Expand the bracket.",
                    "x%s + %s = %dx - %d" % (out, qy, a, p),
                    "Collect the x terms on the right and the other terms on "
                    "the left.",
                    "%s + %d = %dx - x%s" % (qy, p, a, out),
                    "Factorise the right side.",
                    "%s + %d = x(%d - %s)" % (qy, p, a, out),
                    "Divide both sides by (%d - %s)." % (a, out),
                    "x = (%s + %d)/(%d - %s)" % (qy, p, a, out)))


def squares_both(code, p, q):
    """3x² + a = x² + b, x positive."""
    need(p > q)
    gap = p - q
    squared = "x²" if gap == 1 else "%dx²" % gap
    answer = "√(b - a)" if gap == 1 else "√((b - a)/%d)" % gap
    moves = ["Subtract %s and a from both sides." % times(q, "x²"),
             "%s = b - a" % squared]
    if gap > 1:
        moves += ["Divide both sides by %d." % gap, "x² = (b - a)/%d" % gap]
    moves += ["Take the square root of both sides. Use the positive root.",
              "x = " + answer]
    return subject(code, "%s + a = %s + b" % (times(p, "x²"), times(q, "x²")),
                   "x", answer, moves, positive=True)


def squares_letters(code, first, k, c, last):
    """kx² - 5 = 2x² + m."""
    return subject(code, "%sx² - %d = %dx² + %s" % (first, c, k, last), "x",
                   "√((%s + %d)/(%s - %d))" % (last, c, first, k),
                   ("Subtract %dx² from both sides, then add %d to both sides."
                    % (k, c),
                    "%sx² - %dx² = %s + %d" % (first, k, last, c),
                    "Factorise the left side.",
                    "x²(%s - %d) = %s + %d" % (first, k, last, c),
                    "Divide both sides by (%s - %d)." % (first, k),
                    "x² = (%s + %d)/(%s - %d)" % (last, c, first, k),
                    "Take the square root of both sides. Use the positive root.",
                    "x = √((%s + %d)/(%s - %d))" % (last, c, first, k)),
                   positive=True)


def squares_fraction(code, out, c):
    """y = (x² + 1)/(x² - 1)."""
    cy = times(c, out)
    return subject(code, "%s = (x² + %d)/(x² - %d)" % (out, c, c), "x",
                   "√((%s + %d)/(%s - 1))" % (cy, c, out),
                   ("Multiply both sides by (x² - %d)." % c,
                    "%s(x² - %d) = x² + %d" % (out, c, c),
                    "Expand the bracket.",
                    "x²%s - %s = x² + %d" % (out, cy, c),
                    "Collect the x² terms on the left and the other terms on "
                    "the right.",
                    "x²%s - x² = %s + %d" % (out, cy, c),
                    "Factorise the left side.",
                    "x²(%s - 1) = %s + %d" % (out, cy, c),
                    "Divide both sides by (%s - 1)." % out,
                    "x² = (%s + %d)/(%s - 1)" % (cy, c, out),
                    "Take the square root of both sides. Use the positive root.",
                    "x = √((%s + %d)/(%s - 1))" % (cy, c, out)),
                   positive=True)


def squares_ratio(code, out, first):
    """y = (ax²)/(x² + 1)."""
    return subject(code, "%s = (%sx²)/(x² + 1)" % (out, first), "x",
                   "√(%s/(%s - %s))" % (out, first, out),
                   ("Multiply both sides by (x² + 1).",
                    "%s(x² + 1) = %sx²" % (out, first),
                    "Expand the bracket.",
                    "x²%s + %s = %sx²" % (out, out, first),
                    "Collect the x² terms on the right.",
                    "%s = %sx² - x²%s" % (out, first, out),
                    "Factorise the right side.",
                    "%s = x²(%s - %s)" % (out, first, out),
                    "Divide both sides by (%s - %s)." % (first, out),
                    "x² = %s/(%s - %s)" % (out, first, out),
                    "Take the square root of both sides. Use the positive root.",
                    "x = √(%s/(%s - %s))" % (out, first, out)),
                   positive=True)


def check_fraction(code, name, p, q):
    """A sign slip when collecting: (y + 1) where (y - 1) belongs."""
    x = q + 1                      # x - q = 1, so y is a whole number
    y = x + p
    qy = times(q, "y")
    claimed = F(q * y + p, y + 1)
    need(claimed != x)
    return item(
        code,
        ["%s makes x the subject of the formula" % name,
         "y = (x + %d)/(x - %d)" % (p, q),
         "%s's answer is  x = (%s + %d)/(y + 1)" % (name, qy, p),
         "Use x = %d to test %s's answer. If it fails, find the correct "
         "formula." % (x, name)],
        "%s is not correct. With x = %d, y = (%d + %d)/(%d - %d) = %d. %s's "
        "formula gives (%d × %d + %d)/(%d + 1) = %s, not %d. Collecting the x "
        "terms gives x(y - 1), so the correct formula is x = (%s + %d)/(y - 1)."
        % (name, x, x, p, x, q, y, name, q, y, p, y, show(claimed), x, qy, p),
        {"task": "check", "formula": "y = (x + %d)/(x - %d)" % (p, q),
         "subject": "x", "claimed": "x = (%s + %d)/(y + 1)" % (qy, p),
         "values": {"x": str(x)}, "correct": False},
        teaching("Work out y from the original formula.",
                 "y = (%d + %d)/(%d - %d) = %d" % (x, p, x, q, y),
                 "Put y = %d into the answer." % y,
                 "x = (%d × %d + %d)/(%d + 1) = %s" % (q, y, p, y, show(claimed)),
                 "This is not %d, so the answer is wrong. Collecting the x "
                 "terms gives x(y - 1)." % x,
                 "x = (%s + %d)/(y - 1)" % (qy, p)),
    )


# ---- Teaching stages ---------------------------------------------------------

def using(rng):
    a, b = two_of(rng, (7, 4), 3, 12)
    l, w = two_of(rng, (8, 5), 3, 12)
    u, acc, t = ((3, 2, 5) if rng is None else
                 (rng.randint(2, 10), rng.randint(2, 6), rng.randint(2, 8)))
    rate = whole(rng, 5, 3, 9)
    fixed = pick(rng, 12, (8, 10, 12, 15, 20))
    return [
        value("formula.direct", "P = 2a + 2b", "P", [("a", a), ("b", b)],
              lambda v: 2 * v["a"] + 2 * v["b"]),
        value("formula.direct", "A = lw", "A", [("l", l), ("w", w)],
              lambda v: v["l"] * v["w"]),
        value("formula.direct", "v = u + at", "v",
              [("u", u), ("a", acc), ("t", t)],
              lambda v: v["u"] + v["a"] * v["t"]),
        meaning("formula.meaning", rate, fixed),
    ]


def negatives_decimals(rng):
    c, k, x = ((5, 2, -3) if rng is None else
               (rng.randint(2, 9), rng.randint(2, 5), -rng.randint(2, 6)))
    celsius = pick(rng, -10, (-5, -10, -15, -20, -25, -30))
    l, w = (("2.5", "1.2") if rng is None else
            (rng.choice(("1.5", "2.5", "3.5", "4.5")),
             rng.choice(("1.2", "0.4", "2.4", "0.6"))))
    pl, pw = (("3.5", "1.25") if rng is None else
              (rng.choice(("2.5", "3.5", "4.5", "6.5")),
               rng.choice(("1.25", "0.75", "2.25", "1.5"))))
    return [
        value("formula.negative", "y = %d - %dx" % (c, k), "y", [("x", x)],
              lambda v: c - k * v["x"]),
        value("formula.negative", "F = 1.8C + 32", "F", [("C", celsius)],
              lambda v: F(9, 5) * v["C"] + 32,
              intro=("This formula changes a temperature in °C into °F.",)),
        value("formula.decimal", "A = lw", "A", [("l", l), ("w", w)],
              lambda v: v["l"] * v["w"]),
        value("formula.decimal", "P = 2(l + w)", "P", [("l", pl), ("w", pw)],
              lambda v: 2 * (v["l"] + v["w"])),
    ]


def units_charges(rng):
    speed = pick(rng, 60, (40, 50, 60, 80))
    minutes = pick(rng, 30, (15, 30, 45, 90))
    metres = pick(rng, "1.2", ("1.2", "1.5", "0.8", "2.5"))
    width = pick(rng, 40, (25, 30, 40, 60))
    p_fixed = pick(rng, 40, (30, 35, 40, 45, 50, 60))
    p_rate = pick(rng, 25, (20, 25, 30, 35, 40))
    hours = whole(rng, 3, 2, 5)
    t_fixed = whole(rng, 3, 2, 5)
    t_rate = pick(rng, F(3, 2), (F(3, 2), F(2), F(5, 2), F(9, 5)))
    miles = whole(rng, 8, 4, 12)
    return [
        time_unit("formula.unit", speed, minutes),
        length_unit("formula.unit", metres, width),
        charge("formula.fixed_charge",
               ["A plumber charges a call-out fee of %s, plus %s for each hour "
                "of work." % (money(p_fixed), money(p_rate)),
                "Write a formula for the total charge, C pounds, for h hours "
                "of work.",
                "Use your formula to work out the charge for %d hours of work."
                % hours],
               "h", p_fixed, p_rate, hours, "%d hours" % hours, "charge"),
        charge("formula.fixed_charge",
               ["A taxi charges a fixed fee of %s, plus %s for each mile."
                % (money(t_fixed), money(t_rate)),
                "Write a formula for the cost, C pounds, of a journey of m "
                "miles.",
                "Use your formula to work out the cost of a journey of %d "
                "miles." % miles],
               "m", t_fixed, t_rate, miles, "%d miles" % miles, "cost"),
    ]


def writing(rng):
    price = whole(rng, 8, 5, 15)
    shape = pick(rng, SHAPES[0], SHAPES)
    older = whole(rng, 3, 2, 9)
    fixed = whole(rng, 10, 5, 15)
    rate_a = F(whole(rng, 5, 3, 6), 100)
    rate_b = F(whole(rng, 10, 8, 12), 100)
    minutes = pick(rng, 150, (100, 150, 200, 250, 300))
    sentence, formula, letters, rule, reason = shape
    return [
        construct("formula.construct",
                  ["Cinema tickets cost £%d each." % price,
                   "Write a formula for the total cost, T pounds, of n tickets."],
                  "T = %dn" % price, ("n",), lambda v: price * v["n"],
                  "Each ticket costs £%d, so n tickets cost %d × n." % (price, price)),
        construct("formula.construct", [sentence], formula, letters, rule, reason),
        construct("formula.construct",
                  ["Sam is s years old. His sister is %d years older than him."
                   % older,
                   "Write a formula for the total, T, of their two ages."],
                  "T = 2s + %d" % older, ("s",),
                  lambda v: v["s"] + (v["s"] + older),
                  "His sister is s + %d, so T = s + s + %d." % (older, older)),
        compare("formula.comparison", fixed, rate_a, rate_b, minutes),
    ]


def adding(rng):
    first = pick(rng, PAIRS[0], PAIRS)
    second = pick(rng, PAIRS[1], PAIRS)
    triple = pick(rng, TRIPLES[0], TRIPLES)
    last = pick(rng, ("T", "n"), (("T", "n"), ("y", "x"), ("p", "q")))
    return [
        add_constant("subject.addition", *first, whole(rng, 7, 2, 12)),
        subtract_constant("subject.addition", *second, whole(rng, 4, 2, 12)),
        add_letter("subject.addition", *triple),
        take_from("subject.addition", *last, whole(rng, 12, 10, 30)),
    ]


def multiplying(rng):
    first = pick(rng, ("A", "b"), (("A", "b"), ("y", "x"), ("P", "s")))
    third = pick(rng, ("m", "n"), PAIRS)
    return [
        multiple("subject.product", *first, whole(rng, 4, 2, 9)),
        product("subject.product", *pick(rng, PRODUCTS[0], PRODUCTS)),
        fraction("subject.quotient", *third, whole(rng, 5, 2, 9)),
        over_letter("subject.quotient", *pick(rng, RATES[0], RATES)),
    ]


def two_steps(rng):
    return [
        two_step("subject.two_step", *pick(rng, ("y", "x"), PAIRS),
                 whole(rng, 3, 2, 9), whole(rng, 2, 1, 12)),
        multiple_plus_letter("subject.two_step", *pick(rng, SUMS[0], SUMS),
                             whole(rng, 2, 2, 5)),
        plus_product("subject.two_step", *pick(rng, LINES[0], LINES)),
        divided_minus("subject.two_step", *pick(rng, ("y", "x"), PAIRS),
                      whole(rng, 4, 2, 6), whole(rng, 3, 1, 9)),
    ]


def negatives(rng):
    return [
        minus_multiple("subject.negative", *pick(rng, ("y", "x"), PAIRS),
                       whole(rng, 10, 5, 20), whole(rng, 2, 2, 6)),
        minus_multiple("subject.negative", *pick(rng, ("p", "q"), PAIRS),
                       whole(rng, 3, 1, 9), whole(rng, 4, 2, 6)),
        minus_multiple("subject.negative", *pick(rng, ("y", "x"), PAIRS),
                       whole(rng, 6, 2, 15), whole(rng, 3, 2, 6), leading=True),
        letter_minus_multiple("subject.negative",
                              *pick(rng, DIFFERENCES[0], DIFFERENCES),
                              whole(rng, 2, 2, 5)),
    ]


def brackets(rng):
    return [
        bracket("subject.bracket", *pick(rng, ("y", "x"), PAIRS),
                whole(rng, 3, 2, 9), whole(rng, 2, 1, 9), "+"),
        bracket_letters("subject.bracket", *pick(rng, BRACKETS[0], BRACKETS),
                        whole(rng, 2, 2, 4)),
        bracket("subject.bracket",
                *pick(rng, ("A", "b"), (("A", "b"), ("y", "x"), ("C", "n"))),
                whole(rng, 5, 2, 9), whole(rng, 4, 1, 9), "-"),
        expand_bracket("subject.bracket", *pick(rng, ("y", "x"), PAIRS),
                       whole(rng, 4, 2, 5), whole(rng, 2, 2, 4),
                       whole(rng, 1, 1, 9)),
    ]


def denominators(rng):
    return [
        denominator_letter("subject.denominator", *pick(rng, SPEEDS[0], SPEEDS)),
        reciprocal("subject.denominator", *pick(rng, ("y", "x"), PAIRS),
                   whole(rng, 12, 2, 24)),
        denominator_letter("subject.denominator",
                           *pick(rng, DENSITIES[0], DENSITIES)),
        shifted("subject.denominator", *pick(rng, ("y", "x"), PAIRS),
                whole(rng, 6, 2, 12), whole(rng, 1, 1, 5), "+"),
    ]


def squares_roots(rng):
    return [
        square("subject.square", *pick(rng, SQUARES[0], SQUARES), 1),
        square("subject.square", *pick(rng, ENERGIES[0], ENERGIES),
               whole(rng, 5, 2, 9)),
        root("subject.root", *pick(rng, ("y", "x"), PAIRS)),
        root("subject.root", *pick(rng, ROOTS[0], ROOTS), whole(rng, 10, 2, 20)),
    ]


def cubes_checking(rng):
    names = ("Jo", "Sam") if rng is None else tuple(rng.sample(NAMES, 2))
    return [
        cube("subject.cube", *pick(rng, CUBES[0], CUBES), 1),
        cube("subject.cube",
             *pick(rng, ("V", "a"), (("V", "a"), ("y", "x"), ("m", "r"))),
             whole(rng, 2, 2, 9)),
        check_wrong("subject.check", names[0], whole(rng, 2, 1, 9),
                    whole(rng, 3, 2, 6), whole(rng, 4, 2, 9)),
        check_right("subject.check", names[1], whole(rng, 5, 2, 12),
                    whole(rng, 3, 1, 9)),
    ]


def mixed(rng):
    return [
        two_step("subject.two_step",
                 *pick(rng, ("C", "n"), (("C", "n"), ("y", "x"), ("T", "m"))),
                 whole(rng, 5, 2, 9), whole(rng, 20, 5, 30)),
        minus_multiple("subject.negative", *pick(rng, ("y", "x"), PAIRS),
                       whole(rng, 8, 5, 20), whole(rng, 3, 2, 6)),
        bracket_letters("subject.bracket",
                        *pick(rng, ("A", "b", "c"),
                              (("A", "b", "c"), ("P", "m", "n"), ("y", "a", "x"))),
                        whole(rng, 3, 2, 6), subject_first=False),
        shifted("subject.denominator", *pick(rng, ("y", "x"), PAIRS),
                whole(rng, 20, 6, 24), whole(rng, 2, 1, 6), "-"),
    ]


def both_sides(rng):
    low = whole(rng, 3, 1, 9)
    high = low + whole(rng, 4, 1, 9)
    return [
        collect_both("repeat.both_sides",
                     *pick(rng, ("a", "b"), (("a", "b"), ("p", "q"), ("m", "n"))),
                     low, high),
        collect_letter_constant("repeat.both_sides",
                                pick(rng, "k", ("k", "a", "p")),
                                whole(rng, 3, 2, 9), whole(rng, 5, 1, 12),
                                pick(rng, "m", ("m", "b", "t"))),
        collect_with_output("repeat.both_sides", pick(rng, "y", ("y", "p", "T")),
                            whole(rng, 2, 2, 9), "a", whole(rng, 5, 1, 12)),
        collect_to_zero("repeat.both_sides",
                        *pick(rng, ("a", "c", "b"),
                              (("a", "c", "b"), ("p", "r", "q"), ("m", "n", "k"),
                               ("u", "w", "v"), ("s", "t", "r")))),
    ]


def expanding_first(rng):
    return [
        two_brackets("repeat.brackets",
                     *pick(rng, ("a", "b"), (("a", "b"), ("p", "q"), ("m", "n"))),
                     whole(rng, 2, 2, 6), whole(rng, 1, 1, 5)),
        number_bracket("repeat.brackets", whole(rng, 3, 2, 6),
                       *pick(rng, ("p", "q"), (("p", "q"), ("a", "b"), ("m", "k"))),
                       whole(rng, 2, 1, 6)),
        output_bracket("repeat.brackets", pick(rng, "y", ("y", "p", "k")),
                       whole(rng, 4, 2, 12)),
        bracket_rate("repeat.brackets", pick(rng, "k", ("k", "a", "p")),
                     whole(rng, 2, 2, 4), whole(rng, 3, 2, 9),
                     pick(rng, "m", ("m", "b", "q"))),
    ]


def subject_fractions(rng):
    return [
        linear_fraction("subject.compound_fraction",
                        *pick(rng, ("y", "x"), PAIRS),
                        whole(rng, 3, 2, 9), whole(rng, 1, 1, 9),
                        whole(rng, 4, 2, 9)),
        reciprocal_sum("subject.compound_fraction",
                       *pick(rng, ("f", "u", "v"),
                             (("f", "u", "v"), ("R", "a", "b"), ("T", "p", "q"),
                              ("k", "m", "n")))),
        fraction_shift("repeat.denominator", pick(rng, "y", ("y", "p", "k")),
                       whole(rng, 2, 1, 9), whole(rng, 3, 1, 6)),
        fraction_scale("repeat.denominator", pick(rng, "y", ("y", "p", "k")),
                       whole(rng, 2, 2, 5), whole(rng, 1, 1, 9),
                       whole(rng, 4, 1, 6)),
    ]


def squared_terms(rng):
    p, q = (3, 1) if rng is None else sorted(rng.sample(range(1, 7), 2),
                                             reverse=True)
    first, last = pick(rng, ("k", "m"), (("k", "m"), ("a", "b"), ("p", "t")))
    return [
        squares_both("repeat.quadratic", p, q),
        squares_letters("repeat.quadratic", first, whole(rng, 2, 2, 6),
                        whole(rng, 5, 1, 12), last),
        squares_fraction("repeat.quadratic", pick(rng, "y", ("y", "p", "k")),
                         whole(rng, 1, 1, 5)),
        squares_ratio("repeat.quadratic", pick(rng, "y", ("y", "p", "T")),
                      pick(rng, "a", ("a", "b", "c"))),
    ]


def higher_review(rng):
    name = pick(rng, "Ali", NAMES)
    return [
        collect_to_zero("repeat.both_sides",
                        *pick(rng, ("p", "r", "q"),
                              (("p", "r", "q"), ("a", "c", "b"), ("m", "n", "k"),
                               ("u", "w", "v"), ("s", "t", "r")))),
        output_bracket("repeat.brackets", pick(rng, "k", ("y", "p", "k")),
                       whole(rng, 7, 2, 12)),
        fraction_shift("repeat.denominator", pick(rng, "y", ("y", "p", "k")),
                       whole(rng, 5, 1, 9), whole(rng, 2, 1, 6)),
        check_fraction("subject.check", name, whole(rng, 2, 1, 9),
                       whole(rng, 3, 1, 6)),
    ]


# ---- Public teaching stages ---------------------------------------------------

BUILDERS = (
    using,
    negatives_decimals,
    units_charges,
    writing,
    adding,
    multiplying,
    two_steps,
    negatives,
    brackets,
    denominators,
    squares_roots,
    cubes_checking,
    mixed,
    both_sides,
    expanding_first,
    subject_fractions,
    squared_terms,
    higher_review,
)


signature = ladder_kit.signature


def sections(seed):
    if len(BUILDERS) != len(plan.STAGES):
        raise ValueError("Formulae builders and plan disagree")
    yield from ladder_kit.vary(
        "formulae", BUILDERS, plan.STAGES, seed, plan.expected_form)