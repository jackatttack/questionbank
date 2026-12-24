"""Quadratic graphs v1: all 28 stages (blocks A-F).

Role: generate · Part of: questionbank/quadratics · Pure

Built to docs/QUADRATICS_GRAPHS.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose. Graphs are built backwards from their roots
or turning point.

Figures have kind "graph_task" and hold a table, a plot or both.
    table  x, y (None is a blank), optional changes between outputs and
           focus, the columns to pick out in the key
    plot   view (x from, x to, y from, y to), then only what should be
           drawn: curves, segments, points, lines, levels, drops, axis, notes.
           sketch means axes with no scale. fine adds half-unit grid lines.
A student figure never holds a feature that the question asks for. The
curve's rule is there so that it can be drawn, and is never printed.
"""

from functools import partial
from random import Random

from . import ladder_kit
from . import quadratic_model as model
from . import quadratic_search as search
from . import quadratics_graphs_plan as plan
from .expanding_questions import maths, words
from .expansion import linear, polynomial, terms
from .factors_model import factor_pairs
from .quadratics_factorising import chosen, need, pair_list, two


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

SQUARE = (1, 0, 0)                       # y = x²
BLANK_AXES = {"view": [-5, 5, -5, 5], "sketch": True}
SET_A_LINK = {"linear": 2}               # y = x² + 2x, stages 8 and 9


# ---- Small shared pieces ---------------------------------------------

def question(code, prompt, result, steps=(), figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": lines[-1],
        "prompt": lines,
        "result": str(result),
        "teaching_steps": list(steps),
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def show(value):
    return str(model.plain(value))


def tenth(value):
    return "%.1f" % value


def at(x, y):
    return "(%s, %s)" % (show(x), show(y))


def outputs(rule, xs):
    return [model.plain(model.output(rule, x)) for x in xs]


def listed(values):
    return ", ".join(show(v) for v in values)


def points(rule, xs):
    return [[model.plain(x), y] for x, y in zip(xs, outputs(rule, xs))]


def rule_text(rule):
    return "y = " + polynomial(*rule)


def factored_text(a, p, q):
    """y = -(x - 2)(x - 6), y = x(x + 5) or y = 2(x - 3)²."""
    front = {1: "", -1: "-"}.get(a, str(a))
    if p == 0 or q == 0:
        return "y = %sx(%s)" % (front, linear(1, -(p + q)))
    left, right = "(%s)" % linear(1, -p), "(%s)" % linear(1, -q)
    return "y = " + front + left + ("²" if p == q else right)


def substituted(rule, x):
    """The substitution line, e.g. (-3)² + 2 × (-3) = 3."""
    a, b, c = rule
    inside = "(%d)" % x if x < 0 else str(x)
    text = "%s²" % inside if a == 1 else "%d × %s²" % (a, inside)
    if b:
        text += " %s %d × %s" % ("+" if b > 0 else "-", abs(b), inside)
    if c:
        text += " %s %d" % ("+" if c > 0 else "-", abs(c))
    return "%s = %s" % (text, show(model.output(rule, x)))


# ---- Figures ----------------------------------------------------------

def table(xs, ys, **extra):
    return dict({"x": list(xs), "y": list(ys)}, **extra)


def task(plot=None, values=None, shared=False):
    figure = {"kind": "graph_task"}
    if values is not None:
        figure["table"] = values
    if plot is not None:
        figure["plot"] = plot
    if shared:
        figure["shared"] = True
    return figure


def window(xs, ys):
    """A view around these values that always includes both axes."""
    left, right = min(list(xs) + [0]), max(list(xs) + [0])
    low, high = min(list(ys) + [0]), max(list(ys) + [0])
    pad = max(1, (high - low) // 10)
    return [int(left) - 1, int(right) + 1, int(low) - pad, int(high) + pad]


def around(rule, reach=3, extra=()):
    """A view centred on the turning point, wide enough to read."""
    h, _ = model.turning_point(rule)
    middle = h.numerator // h.denominator
    xs = list(range(middle - reach, middle + reach + 1 + (h.denominator > 1)))
    return window(xs + [0], outputs(rule, xs) + list(extra))


def curve(rule, view=None, domain=None, **extra):
    line = {"rule": list(rule)}
    if domain:
        line["domain"] = list(domain)
    return dict({"view": view or around(rule), "curves": [line]}, **extra)


def table_figures(rule, xs):
    """(student, key) for completing a table and drawing its graph."""
    ys = outputs(rule, xs)
    view = window(xs, ys)
    return (task({"view": view}, table(xs, [None] * len(xs))),
            task(curve(rule, view, (xs[0], xs[-1]), points=points(rule, xs)),
                 table(xs, ys)))


def note(x, y, text, place):
    return {"at": [model.plain(x), model.plain(y)], "text": text, "place": place}


def turn_note(rule):
    h, k = model.turning_point(rule)
    return note(h, k, at(h, k), ("left_" if h < 0 else "right_")
                + ("low" if rule[0] > 0 else "high"))


def sketch_answer(rule, turn=False):
    """Intercepts, and the turning point when asked, on unscaled axes."""
    a, _, c = rule
    found = [model.plain(round(x)) for x in model.crossings(rule)]
    h, k = model.turning_point(rule)
    xs = [0] + found + [float(h)]
    ys = [0, c, float(k)]
    wide, tall = max(xs) - min(xs), max(ys) - min(ys)
    outside = "below" if a > 0 else "above"
    # The free side of the y-axis is the one away from the turning point.
    notes = [note(0, c, show(c), ("left_" if h > 0 else "right_")
                  + ("low" if a > 0 else "high"))]
    if len(found) == 1:
        notes.append(note(found[0], 0, show(found[0]), outside))
    else:
        notes += [note(found[0], 0, show(found[0]), outside + "_left"),
                  note(found[1], 0, show(found[1]), outside + "_right")]
    marks = [[0, c]] + [[x, 0] for x in found]
    plot = {"view": [min(xs) - 0.22 * wide, max(xs) + 0.22 * wide,
                     min(ys) - 0.26 * tall, max(ys) + 0.26 * tall],
            "sketch": True, "curves": [{"rule": list(rule)}]}
    if turn:
        marks.append([model.plain(h), model.plain(k)])
        notes.append(turn_note(rule))
        plot["axis"] = model.plain(h)
    return task(dict(plot, points=marks, notes=notes))


# ---- Examples shared between stages ----------------------------------

def linked(seed):
    """What later stages return to, drawn once per seed."""
    constant, middle = search.shared_case(seed)
    link = {"unresolved": (1, middle, constant)}
    if seed == 0:
        link.update(SET_A_LINK)
    else:
        rng = Random("quadratics.graphs.linked.%d" % seed)
        link["linear"] = rng.choice((-4, -2, 2, 4))
    return link


# ---- Block A: discovering the parabola -------------------------------

def s01_square_input(rng):
    a, b = chosen(rng, (2, 3), lambda r: tuple(r.sample(range(2, 11), 2)))
    rule = "Use y = x²."
    rows = [question("output", [rule, "Find the output when x = %d. Write the "
                                "coordinate." % x],
                     "y = %d. The coordinate is %s." % (x * x, at(x, x * x)),
                     [maths(substituted(SQUARE, x))]) for x in (a, -a)]
    rows.append(question("output", [rule, "Find the outputs when x = %d and when "
                                    "x = -%d." % (b, b)],
                         "Both outputs are %d." % (b * b),
                         [maths(substituted(SQUARE, x)) for x in (b, -b)]))
    rows.append(question("explain", [rule, "What is the smallest possible output? "
                                     "Which input gives it?"],
                         "The smallest output is 0, when x = 0.",
                         [words("The square of any other number is positive.")]))
    return rows


def completed_table(code, prompt, rule, xs, hidden=None):
    """A table with some or all outputs blank, and the full one in the key."""
    ys = outputs(rule, xs)
    blanks = list(range(len(xs))) if hidden is None else sorted(hidden)
    shown = [None if i in blanks else y for i, y in enumerate(ys)]
    focus = [] if hidden is None else blanks
    return question(code, prompt, listed(ys[i] for i in blanks), (),
                    task(values=table(xs, shown)),
                    task(values=table(xs, ys, focus=focus)))


def s02_table(rng):
    top = chosen(rng, 4, lambda r: r.choice((3, 4, 5)))
    wide = chosen(rng, 3, lambda r: r.choice((3, 4)))
    n = chosen(rng, 4, lambda r: r.randint(3, 12))
    count = 2 * wide + 1
    hidden = chosen(rng, (1, 3, 4, 6),
                    lambda r: tuple(r.sample(range(count), 4)))
    need(count - 1 in hidden or 0 in hidden)
    ask = ["Complete the table for y = x²."]
    return [
        completed_table("table", ask, SQUARE, list(range(0, top + 1))),
        completed_table("table", ask, SQUARE, list(range(-top, 1))),
        completed_table("table", ask, SQUARE, list(range(-wide, wide + 1)), hidden),
        question("explain", ["For y = x², a student writes that x = -%d gives "
                             "y = -%d." % (n, n * n), "Explain the mistake."],
                 "The whole input is squared, so y = %d." % (n * n),
                 [maths("(-%d) × (-%d) = %d" % (n, n, n * n))]),
    ]


def changing_table(prompt, rule, xs):
    ys = outputs(rule, xs)
    steps = [b - a for a, b in zip(ys, ys[1:])]
    return question("changes", prompt,
                    "Outputs %s. Changes %s."
                    % (listed(ys), ", ".join("+%d" % s for s in steps)), (),
                    task(values=table(xs, [None] * len(xs),
                                      changes=[None] * len(steps))),
                    task(values=table(xs, ys, changes=steps)))


def s03_changes(rng):
    k = chosen(rng, 2, lambda r: r.randint(2, 6))
    a, b = chosen(rng, (1, 3), lambda r: (r.randint(0, 2), r.randint(3, 7)))
    xs = list(range(5))
    first, second = 2 * a + 1, 2 * b + 1
    ask = "Complete the table. Then write the change between each pair of outputs."
    return [
        changing_table([ask, "y = %dx" % k], (0, k, 0), xs),
        changing_table([ask, "y = x²"], SQUARE, xs),
        question("explain", ["Which rule gives a straight line, y = %dx or y = x²?" % k,
                             "Explain using the changes in the outputs."],
                 "y = %dx. The output goes up by %d every time x goes up by 1."
                 % (k, k), [words("For y = x² the changes get bigger.")]),
        question("explain",
                 ["For y = x², compare the increase in y from x = %d to x = %d with "
                  "the increase from x = %d to x = %d." % (a, a + 1, b, b + 1),
                  "What does this tell you about the graph?"],
                 "The increases are %d and %d. The graph gets steeper."
                 % (first, second),
                 [maths("%d - %d = %d" % ((a + 1) ** 2, a * a, first)),
                  maths("%d - %d = %d" % ((b + 1) ** 2, b * b, second))]),
    ]


def s04_first_drawing(rng):
    n = chosen(rng, 3, lambda r: r.choice((3, 4)))
    view = [-n - 1, n + 1, -1, n * n + 1]
    left = points(SQUARE, range(-n, 1))
    every = points(SQUARE, range(-n, n + 1))
    grid = task({"view": view}, shared=True)
    names = [at(*p) for p in left]
    code = "plot_first"
    drawn = curve(SQUARE, view, (-n, n), points=every)
    return [
        question(code, ["Plot the points %s and %s."
                        % (", ".join(names[:-1]), names[-1])],
                 "%d points plotted." % len(left), (), grid,
                 task({"view": view, "points": left})),
        question(code, ["Plot the points for y = x² when x = %s and %d."
                        % (listed(range(1, n)), n)],
                 ", ".join(at(x, x * x) for x in range(1, n + 1)), (), grid,
                 task({"view": view, "points": every})),
        question(code, ["Join all the points with a smooth curve. Describe the shape."],
                 "A smooth curve that opens upwards. It is called a parabola.",
                 (), grid, task(drawn)),
        question(code, ["Draw the line that splits the curve into two matching halves. "
                        "Write its equation."],
                 "x = 0, which is the y-axis.", (), grid,
                 task(dict(drawn, axis=0))),
    ]


def s05_correct_shape(rng):
    n = chosen(rng, 3, lambda r: r.choice((3, 4)))
    every = points(SQUARE, range(-n, n + 1))
    view = [-n - 1, n + 1, -1, n * n + 1]
    tall = [-n - 1, n + 1, -n * n - 1, n * n + 1]
    right = curve(SQUARE, view, (-n, n), points=every)
    x = n - 1
    cases = [
        (right, "Yes. The points are correct and the curve is smooth."),
        ({"view": view, "points": every, "segments": every},
         "No. The points are correct, but they should be joined with a smooth "
         "curve, not straight lines."),
        ({"view": tall,
          "curves": [{"rule": [-1, 0, 0], "domain": [-n, 0]},
                     {"rule": [1, 0, 0], "domain": [0, n]}],
          "points": [[p, p * abs(p)] for p in range(-n, n + 1)]},
         "No. Negative inputs also give positive outputs. For example, "
         "(-%d)² = %d." % (x, x * x)),
        (curve(SQUARE, view, (0, n), points=points(SQUARE, range(0, n + 1))),
         "No. The half for negative values of x is missing."),
    ]
    if rng is not None:
        rng.shuffle(cases)
    return [question("judge",
                     ["This should be the graph of y = x² from x = -%d to x = %d."
                      % (n, n), "Is it correct? Explain."],
                     answer, (), task(plot),
                     None if plot is right else task(right))
            for plot, answer in cases]


# ---- Block B: tables and plotting ------------------------------------

def s06_changing(rng):
    p, q = chosen(rng, (3, 2), lambda r: tuple(r.sample(range(1, 10), 2)))
    k = chosen(rng, 2, lambda r: r.randint(2, 5))
    xs = list(range(-2, 3))
    rows = [completed_table("table", ["Complete the table.", rule_text(rule)], rule, xs)
            for rule in ((1, 0, p), (1, 0, -q), (k, 0, 0), (-1, 0, 0))]
    rows[3]["teaching_steps"] = [
        words("Square first, then make the answer negative."),
        words("This is not the same as (-x)², which is never negative.")]
    return rows


def s07_supplied(rng):
    p, q = chosen(rng, (1, 4), lambda r: tuple(r.sample(range(1, 7), 2)))
    k, s = chosen(rng, (2, 1), lambda r: (r.choice((2, 3)), r.randint(1, 4)))
    t = chosen(rng, 5, lambda r: r.randint(4, 9))
    rows = []
    for rule, text, reach in (((1, 0, p), None, 3), ((1, 0, -q), None, 3),
                              ((k, 0, -s), None, 2), ((-1, 0, t), "y = %d - x²" % t, 3)):
        xs = list(range(-reach, reach + 1))
        blank, full = table_figures(rule, xs)
        blank["table"] = full.pop("table")
        rows.append(question("plot_table",
                             ["Plot the points and draw the graph.",
                              text or rule_text(rule)],
                             "Opens %s." % ("upwards" if rule[0] > 0 else "downwards"),
                             (), blank, full))
    return rows


def s08_linear_term(rng, link):
    b = link["linear"]
    rule = (1, b, 0)
    h = -b // 2
    n = chosen(rng, 3, lambda r: r.randint(2, 6))
    xs = list(range(h - 3, h + 4))
    use = "Use %s." % rule_text(rule)
    pairs = ["%d and %d" % (h - d, h + d) for d in (3, 2, 1)]
    return [
        question("output", [use, "Find y when x = %d." % n],
                 "y = %s" % show(model.output(rule, n)),
                 [maths(substituted(rule, n))]),
        question("output", [use, "Find y when x = -%d." % n],
                 "y = %s" % show(model.output(rule, -n)),
                 [maths(substituted(rule, -n))]),
        completed_table("table", ["Complete the table.", rule_text(rule)], rule, xs),
        question("explain",
                 ["Look at your table for %s." % rule_text(rule),
                  "Find two pairs of inputs that give equal outputs. Where is the "
                  "centre of the pattern?"],
                 "Any two of %s, %s, and %s. The centre is x = %d."
                 % (pairs[0], pairs[1], pairs[2], h),
                 [words("Each pair is the same distance from the centre.")]),
    ]


def make_moved(r, link):
    h = -link["linear"] // 2
    other = r.choice([n for n in (-3, -2, -1, 1, 2, 3) if n != h])
    return other


def make_between(r):
    """Whole-number roots with the turning point between whole numbers."""
    p, q = r.choice(((-3, 2), (-2, 3), (-4, 1), (-1, 4), (-2, 1), (-1, 2)))
    return p, q


def make_downward(r):
    p, q = r.choice(((-1, 3), (-3, 1), (0, 4), (-2, 2), (-4, 0), (1, 5)))
    return p, q


def s09_complete_plot(rng, link):
    b = link["linear"]
    h = -b // 2
    second = chosen(rng, 2, lambda r: make_moved(r, link))
    p, q = chosen(rng, (-3, 2), make_between)
    s, t = chosen(rng, (-1, 3), make_downward)
    middle = (s + t) // 2
    rows = []
    for rule, xs in (((1, b, 0), range(h - 3, h + 4)),
                     (model.from_turn(1, second, -h * h), range(second - 3, second + 4)),
                     (model.from_roots(1, p, q), range(p - 1, q + 2)),
                     (model.from_roots(-1, s, t), range(middle - 3, middle + 4))):
        xs = list(xs)
        blank, full = table_figures(rule, xs)
        rows.append(question("complete_plot",
                             ["Complete the table and draw the graph.",
                              rule_text(rule)],
                             "Outputs: %s" % listed(outputs(rule, xs)), (), blank, full))
    return rows


def s10_checking(rng, link):
    q = chosen(rng, 4, lambda r: r.randint(1, 9))
    where, slip = chosen(rng, (5, 1), lambda r: (
        r.choice((0, 1, 2, 4, 5, 6)), r.choice((-1, 1, 2))))
    first, xs = (1, 0, -q), list(range(-3, 4))
    wrong = outputs(first, xs)
    correct = wrong[where]
    wrong[where] += slip

    b = link["linear"]
    h = -b // 2
    second, inputs = (1, b, 0), list(range(h - 3, h + 4))
    spot, lift = chosen(rng, (5, 1), lambda r: (r.choice((0, 1, 5, 6)),
                                                r.choice((-1, 1))))
    marks = points(second, inputs)
    true = list(marks[spot])
    marks[spot] = [true[0], true[1] + lift]
    view = window(inputs, [y for _, y in marks])

    m = chosen(rng, 2, lambda r: r.choice([n for n in (-3, -2, 2, 3)]))
    third = model.from_turn(1, m, -1)
    row = list(range(m - 3, m + 4))

    p, s = chosen(rng, (-3, 2), make_between)
    last = model.from_roots(1, p, s)
    turn, low = model.turning_point(last)
    least = min(outputs(last, range(p, s + 1)))
    code = "check_graph"
    return [
        question(code, ["One output in this table is wrong. Find it and correct it.",
                        rule_text(first)],
                 "When x = %d, y should be %d." % (xs[where], correct),
                 [maths(substituted(first, xs[where]))],
                 task(values=table(xs, wrong)),
                 task(values=table(xs, outputs(first, xs), focus=[where]))),
        question(code, ["One point on this graph is plotted in the wrong place. Find it "
                        "and correct it.", rule_text(second)],
                 "%s should be %s." % (at(*marks[spot]), at(*true)),
                 [maths(substituted(second, true[0]))],
                 task(curve(second, view, (inputs[0], inputs[-1]), points=marks)),
                 task(curve(second, view, (inputs[0], inputs[-1]),
                            points=points(second, inputs)))),
        question(code, ["This is the graph of %s. A student says it must be wrong, "
                        "because it is not symmetrical about the y-axis."
                        % rule_text(third), "Are they right? Explain."],
                 "No. It is symmetrical about x = %d." % m,
                 [words("Every quadratic graph has a line of symmetry. It does not have "
                        "to be the y-axis.")],
                 task(curve(third, None, (row[0], row[-1]), points=points(third, row))),
                 task(curve(third, None, (row[0], row[-1]), points=points(third, row),
                            axis=m))),
        question(code, ["The smallest output in a table for %s is %d. A student says this "
                        "proves that the minimum is %d." % (rule_text(last), least, least),
                        "Work out y when x = %s. What does this show?" % show(turn)],
                 "y = %s, which is lower. The minimum can be between the values in a "
                 "table." % show(low),
                 [words("The table only checks some inputs. The graph includes them "
                        "all.")]),
    ]


# ---- Block C: reading information ------------------------------------

def make_near_roots(r):
    """Whole-number roots two or four apart, not at the origin."""
    p = r.randint(-4, 3)
    q = p + r.choice((2, 4))
    need(p != 0 and q != 0 and abs(p + q) <= 6 and p + q != 0)
    return p, q


def s11_axes(rng):
    c = chosen(rng, 2, lambda r: r.randint(1, 5))
    n = chosen(rng, 3, lambda r: r.choice((2, 3)))
    p, q = chosen(rng, (1, 3), make_near_roots)
    s, t = chosen(rng, (-1, 3), make_near_roots)
    need((p, q) != (s, t))
    rows = []
    for rule, ask in (((1, 0, c), "Write the coordinates of the y-intercept."),
                      ((1, 0, -n * n), "Write the coordinates of both x-intercepts."),
                      (model.from_roots(1, p, q), "Write the coordinates of every point "
                       "where the graph meets an axis."),
                      (model.from_roots(-1, s, t), "Write the coordinates of every point "
                       "where the graph meets an axis.")):
        zeros = [round(x) for x in model.crossings(rule)]
        found = [[0, rule[2]]] if "y-intercept" in ask else []
        found += [[x, 0] for x in zeros]
        if "every" in ask:
            found = [[0, rule[2]]] + [[x, 0] for x in zeros]
        rows.append(question("intercepts", [ask],
                             " and ".join(at(*p) for p in found) if len(found) < 3 else
                             "%s, %s and %s" % tuple(at(*p) for p in found), (),
                             task(curve(rule)), task(curve(rule, points=found))))
    return rows


def make_turn(r, steep=0):
    h = r.choice((-3, -2, -1, 1, 2, 3))
    return h, r.randint(-5, -1) if steep >= 0 else r.randint(1, 5)


def s12_turning(rng):
    c = chosen(rng, 4, lambda r: r.randint(1, 6))
    h, k = chosen(rng, (2, -3), make_turn)
    m, n = chosen(rng, (-1, 4), lambda r: make_turn(r, -1))
    p, q = chosen(rng, (3, -5), lambda r: (r.randint(1, 7), -r.randint(1, 9)))
    rows = []
    for rule, ask, answer in (
            ((1, 0, -c), "Write the coordinates of the lowest point. What is the minimum "
             "output?", "%s. The minimum output is %d." % (at(0, -c), -c)),
            (model.from_turn(1, h, k), "Write the coordinates of the lowest point. Which "
             "input gives it?", "%s. The input is %d." % (at(h, k), h)),
            (model.from_turn(-1, m, n), "Write the coordinates of the highest point. What "
             "is the maximum output?",
             "%s. The maximum output is %d." % (at(m, n), n))):
        x, y = model.turning_point(rule)
        rows.append(question("turning", [ask], answer, (), task(curve(rule)),
                             task(curve(rule, points=[[model.plain(x), model.plain(y)]],
                                        notes=[turn_note(rule)]))))
    rows.append(question("turning",
                         ["A graph opens upwards and has turning point %s. A student says "
                          "the minimum value is %d." % (at(p, q), p),
                          "Explain the mistake."],
                         "%d is the input. The minimum value is the output, %d." % (p, q),
                         [words("A minimum value is always a y-value.")]))
    return rows


def s13_symmetry(rng):
    c = chosen(rng, 2, lambda r: r.randint(1, 5))
    h = chosen(rng, 3, lambda r: r.choice((-3, -2, 2, 3)))
    axis, x, y = chosen(rng, (4, 1, 7), lambda r: (
        r.randint(2, 6), r.randint(-3, 1), r.randint(2, 12)))
    other, u, v = chosen(rng, (-2, 3, 8), lambda r: (
        -r.randint(1, 5), r.randint(0, 5), r.randint(2, 12)))
    need(y != v)
    first, second = (1, 0, -c), model.from_turn(1, h, -4)
    level = [[h - 2, 0], [h + 2, 0]]
    rows = [
        question("symmetry", ["Which line splits this graph into two matching halves? "
                              "Write its equation."], "x = 0, which is the y-axis.",
                 [words("The line is vertical, so its equation starts with x.")],
                 task(curve(first))),
        question("symmetry", ["Draw the axis of symmetry on this graph. Write its "
                              "equation."], "x = %d" % h,
                 [words("It is halfway between two points at the same height.")],
                 task(curve(second)),
                 task(curve(second, axis=h, points=level))),
    ]
    for line, a, b in ((axis, x, y), (other, u, v)):
        reach = a - line
        rows.append(question(
            "symmetry", ["A quadratic graph is symmetrical about x = %d. The point %s is "
                         "on the graph." % (line, at(a, b)),
                         "Find another point on the graph with the same output."],
            at(line - reach, b),
            [words("%s is %d away from the axis. Go %d the other way."
                   % ("x = %d" % a, abs(reach), abs(reach)))]))
    return rows


def halfway(p, q):
    total = "%d + %d" % (p, q) if q >= 0 else "%d - %d" % (p, -q)
    return [maths("%s = %d" % (total, p + q)),
            maths("%s ÷ 2 = %s" % ("(%d)" % (p + q) if p + q < 0 else p + q,
                                   show(model.Fraction(p + q, 2))))]


def s14_middle(rng):
    p, q = chosen(rng, (2, 8), lambda r: (lambda a, d: (a, a + 2 * d))(
        r.randint(1, 3), r.randint(2, 4)))
    s, t = chosen(rng, (-3, 7), lambda r: (lambda a, d: (-a, -a + 2 * d))(
        r.randint(1, 6), r.randint(4, 7)))
    u, v = chosen(rng, (-4, 1), lambda r: (lambda a, d: (-a, -a + d))(
        r.randint(1, 6), r.choice((3, 5, 7, 9))))
    middle = (p + q) // 2
    view = [-1, q + 2, -2, 2]
    given = "The roots of a quadratic are %d and %d." % (p, q)
    code = "midpoint"
    return [
        question(code, [given, "Mark them on the x-axis. Find the point halfway between "
                        "them."], at(middle, 0), halfway(p, q),
                 task({"view": view, "height": 150}),
                 task({"view": view, "height": 150,
                       "points": [[p, 0], [middle, 0], [q, 0]]})),
        question(code, [given, "Write the equation of its axis of symmetry."],
                 "x = %d" % middle,
                 [words("The axis goes through the point halfway between the roots.")]),
        question(code, ["A quadratic graph crosses the x-axis at %d and %d." % (s, t),
                        "Find its axis of symmetry."], "x = %d" % ((s + t) // 2),
                 halfway(s, t)),
        question(code, ["A quadratic has roots %d and %d." % (u, v),
                        "Find its axis of symmetry."],
                 "x = %s" % show(model.Fraction(u + v, 2)), halfway(u, v)),
    ]


def s15_how_many(rng):
    n = chosen(rng, 2, lambda r: r.choice((1, 2, 3)))
    c = chosen(rng, 2, lambda r: r.randint(1, 5))
    h = chosen(rng, 2, lambda r: r.choice((-3, -2, -1, 1, 2, 3)))
    ask = ["How many real roots does this quadratic have? Explain using the graph."]
    rows = []
    for rule, answer, found in (
            ((1, 0, -n * n), "Two. The graph crosses the x-axis at x = -%d and x = %d."
             % (n, n), [-n, n]),
            (SQUARE, "One. The graph touches the x-axis at x = 0.", [0]),
            ((1, 0, c), "No real roots. The graph never meets the x-axis.", []),
            (model.from_turn(-1, h, 0), "One. The graph touches the x-axis at x = %d."
             % h, [h])):
        rows.append(question("root_count", ask, answer,
                             [words("Touching the x-axis counts as a root.")]
                             if len(found) == 1 else (), task(curve(rule)),
                             task(curve(rule, points=[[x, 0] for x in found]))
                             if found else None))
    if rng is not None:
        rng.shuffle(rows)
    return rows


# ---- Block D: graphical solutions ------------------------------------

def reading(rule, view, level, fine=True, dropped=True):
    """A horizontal line at this output and the inputs beneath it."""
    marks = [[model.plain(round(x, 6)) if abs(x - round(x)) < 1e-9 else x, level]
             for x in model.crossings(rule, level)]
    plot = curve(rule, view, points=marks, levels=[level] if level else [],
                 fine=fine)
    if dropped and level:
        plot["drops"] = marks
    return task(plot)


def s16_input_from_output(rng):
    n = chosen(rng, 3, lambda r: r.choice((1, 2, 3, 4)))
    m = chosen(rng, 2, lambda r: r.choice((1, 2, 3)))
    level = chosen(rng, 7, lambda r: r.choice((2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14)))
    k = chosen(rng, 2, lambda r: r.randint(1, 9))
    need(m != n)
    view = [-5, 5, -3, 17]
    graph = task(curve(SQUARE, view, (-4, 4), fine=True, height=440), shared=True)
    root = tenth(model.crossings(SQUARE, level)[1])

    def worked(value):
        return reading(SQUARE, view, value)

    single = task(curve(SQUARE, view, (-4, 4), points=[[n, n * n]], fine=True,
                        drops=[[n, n * n]], across=[[n, n * n]]))
    return [
        question("read_graph", ["Use the graph to find the output when x = %d." % n],
                 n * n, [words("Start on the x-axis, go up to the curve, then across.")],
                 graph, single),
        question("read_graph", ["Find both inputs that give an output of %d." % (m * m)],
                 "x = -%d and x = %d" % (m, m),
                 [words("Start on the y-axis and go across to the curve both ways.")],
                 graph, worked(m * m)),
        question("estimate", ["Draw the line y = %d. Use it to estimate the solutions of "
                              "x² = %d." % (level, level)],
                 "x ≈ -%s and x ≈ %s" % (root, root),
                 [words("Answers close to these are fine.")], graph, worked(level)),
        question("explain", ["Explain why x² = -%d has no real solutions." % k],
                 "The graph never goes down to y = -%d. Its smallest output is 0." % k,
                 (), graph),
    ]


def make_solving_graph(r):
    """Whole-number roots either side of a whole-number axis."""
    h, reach = r.choice((-2, -1, 1, 2)), r.choice((2, 3))
    need(abs(h) != reach)
    level = r.randint(1, 4)
    need(int(level + reach * reach) not in (4, 9, 16))
    return h, reach, level


def s17_solving(rng):
    h, reach, level = chosen(rng, (1, 2, 2), make_solving_graph)
    rule = model.from_turn(1, h, -reach * reach)
    left = polynomial(*rule)
    view = around(rule, 4 if reach == 3 else 3, [level + 1])
    graph = task(curve(rule, view, fine=True, height=400), shared=True)
    rows = []
    for value in (0, rule[2], -reach * reach, level):
        found = model.crossings(rule, value)
        about = value == level
        text = " or ".join("x %s %s" % ("≈" if about else "=",
                                        tenth(x) if about else show(round(x)))
                           for x in found)
        ask = "Estimate the solutions." if about else "Solve this using the graph."
        rows.append(question("estimate" if about else "solve_graph",
                             [ask, "%s = %d" % (left, value)], text,
                             [words("Find where the graph has output %d." % value)],
                             graph, reading(rule, view, value)))
    return rows


def s18_review(rng):
    p, q = chosen(rng, (-2, 4), lambda r: r.choice(((-2, 4), (-4, 2), (-1, 5), (-5, 1),
                                                    (-3, 3))))
    h, k = chosen(rng, (-2, 5), lambda r: (r.choice((-3, -2, -1, 1, 2, 3)),
                                           r.randint(2, 6)))
    s, t = chosen(rng, (-5, 3), lambda r: (lambda a, d: (-a, -a + 2 * d))(
        r.randint(1, 7), r.randint(2, 6)))
    m = chosen(rng, -1, lambda r: r.choice((-3, -2, -1, 1, 2, 3)))
    need(s + t != 0)
    first = model.from_roots(1, p, q)
    xs = list(range(p - 1, q + 2))
    blank, full = table_figures(first, xs)
    second, last = model.from_turn(-1, h, k), model.from_turn(1, m, 0)
    return [
        question("complete_plot", ["Complete the table and draw the graph.",
                                   rule_text(first)],
                 "Outputs: %s" % listed(outputs(first, xs)), (), blank, full),
        question("turning", ["Write down the maximum value and the equation of the axis of "
                             "symmetry."],
                 "The maximum value is %d. The axis of symmetry is x = %d." % (k, h), (),
                 task(curve(second)),
                 task(curve(second, axis=h, points=[[h, k]], notes=[turn_note(second)]))),
        question("midpoint", ["A quadratic graph has roots %d and %d." % (s, t),
                              "Find the input at its turning point."],
                 "x = %d" % ((s + t) // 2), halfway(s, t)),
        question("root_count",
                 ["This is the graph of %s. A student says %s = 0 has no real solutions, "
                  "because the graph never crosses the x-axis."
                  % (rule_text(last), polynomial(*last)), "Are they correct? Explain."],
                 "No. The graph touches the x-axis at %s, so there is one solution, x = %d."
                 % (at(m, 0), m), (), task(curve(last)),
                 task(curve(last, points=[[m, 0]]))),
    ]


# ---- Block E: sketching through algebra ------------------------------

def s19_opening(rng):
    b, c = chosen(rng, (7, 4), lambda r: (r.randint(2, 9), r.randint(1, 9)))
    d, k = chosen(rng, (8, 3), lambda r: (r.randint(1, 12), r.randint(2, 6)))
    e, f, g = chosen(rng, (5, 2, 4), lambda r: (
        r.randint(1, 9), r.randint(2, 9), r.randint(2, 6)))
    shapes = {"kind": "shape_choice"}

    def row(text, squared, helped):
        up = squared > 0
        ask = ("Which shape will this graph have, A or B? Explain." if helped else
               "Will this graph open upwards or downwards? Explain.")
        opens = "upwards" if up else "downwards"
        answer = ("%s. It opens %s, because the x² term is %s." if helped else
                  "%s. The x² term is %s.")
        values = ("A" if up else "B", opens, "positive" if up else "negative")
        if not helped:
            values = (opens.capitalize(), values[2])
        return question("opening", [ask, "y = " + text], answer % values,
                        [words("The sign in front of x² decides the shape.")],
                        shapes if helped else None)

    return [
        row(polynomial(1, b, c), 1, True), row(polynomial(-1, b, c), -1, True),
        row("%d - %dx²" % (d, k), -k, False),
        row("%d - %dx + %dx²" % (e, f, g), g, False),
    ]


def s20_y_intercept(rng):
    a, b = chosen(rng, (3, 5), lambda r: tuple(r.sample(range(1, 10), 2)))
    k, m, c = chosen(rng, (2, 4, 7), lambda r: (
        r.randint(2, 5), r.randint(1, 9), r.randint(1, 9)))
    n, t = chosen(rng, (3, 12), lambda r: (r.randint(2, 6), r.randint(2, 15)))
    p, q = chosen(rng, (2, 5), lambda r: tuple(r.sample(range(1, 9), 2)))
    ask = "Find the y-intercept. Does the graph open upwards or downwards?"
    rows = []
    for text, value, up, line in (
            (polynomial(1, a, -b), -b, True, None),
            (polynomial(-k, -m, c), c, False, None),
            (polynomial(n, -t, 0), 0, True, None),
            ("(x + %d)(x - %d)" % (p, q), -p * q, True,
             "%d × (-%d) = -%d" % (p, q, p * q))):
        rows.append(question("y_intercept", [ask, "y = " + text],
                             "%s. It opens %s." % (at(0, value),
                                                   "upwards" if up else "downwards"),
                             [words("Put x = 0 into the rule.")]
                             + ([maths(line)] if line else [])))
    return rows


def s21_roots(rng):
    a, b = chosen(rng, (2, 6), two(1, 9))
    c, d = chosen(rng, (3, 4), lambda r: tuple(r.sample(range(1, 10), 2)))
    e = chosen(rng, 5, lambda r: r.choice([n for n in range(-9, 10) if abs(n) > 1]))
    k, f = chosen(rng, (2, 3), lambda r: (r.randint(2, 5), r.randint(1, 9)))
    ask = "Write the coordinates of every point where this graph meets the x-axis."
    rows = []
    for text, found, extra in (
            (factored_text(1, a, b), [a, b], "At least one bracket must be zero."),
            (factored_text(1, -c, d), [-c, d], "At least one bracket must be zero."),
            (factored_text(1, 0, -e), [0, -e], "x is a factor too, so x = 0 is a root."),
            (factored_text(k, f, f), [f],
             "%d is never zero, so the bracket must be. This is a repeated root." % k)):
        rows.append(question("x_intercepts", [ask, text],
                             " and ".join(at(x, 0) for x in found),
                             [words("On the x-axis, y = 0."), words(extra)]))
    return rows


def deep_enough(p, q):
    """The turning point sits clear of the roots when the sketch is drawn."""
    need(4 * p * q <= 5 * (q - p) ** 2)


def make_even_roots(r):
    """Roots with a whole-number midpoint."""
    p = r.randint(1, 4)
    q = p + r.choice((4, 6))
    deep_enough(p, q)
    return p, q


def make_signed_roots(r):
    p, q = -r.randint(1, 5), r.randint(1, 6)
    need((p + q) % 2 == 0 and p + q != 0)
    return p, q


def sketch(text, rule, turn=False):
    zeros = [round(x) for x in model.crossings(rule)]
    h, k = model.turning_point(rule)
    roots = ("Roots %d and %d." % tuple(zeros) if len(zeros) == 2 else
             "Repeated root %d." % zeros[0])
    result = "Opens %s. %s y-intercept %d." % (
        "upwards" if rule[0] > 0 else "downwards", roots, rule[2])
    steps = []
    if turn:
        result += " Turning point %s." % at(h, k)
        steps = [maths(factored_text(rule[0], *zeros)),
                 words("The axis of symmetry is x = %s." % show(h))]
    return question("sketch", ["Sketch this graph. Label the intercepts%s."
                               % (" and the turning point" if turn else ""), text],
                    result, steps, task(dict(BLANK_AXES)), sketch_answer(rule, turn))


def s22_factorised(rng):
    a, b = chosen(rng, (1, 5), make_even_roots)
    c, d = chosen(rng, (-2, 4), make_signed_roots)
    e, f = chosen(rng, (2, 6), make_even_roots)
    g = chosen(rng, -3, lambda r: r.choice((-5, -4, -3, -2, 2, 3, 4, 5)))
    return [sketch(factored_text(k, p, q), model.from_roots(k, p, q))
            for k, p, q in ((1, a, b), (1, c, d), (-1, e, f), (-1, g, g))]


def turn_steps(a, p, q):
    h = (p + q) // 2
    rule = model.from_roots(a, p, q)
    front = "" if a == 1 else "-" if a == -1 else "%d × " % a
    return [words("The roots are %d and %d, so the axis is x = %d." % (p, q, h)),
            maths("y = %s%d × (%d) = %s" % (front, h - p, h - q,
                                          show(model.output(rule, h))))]


def s23_turning(rng):
    p, q = chosen(rng, (1, 5), make_even_roots)
    s, t = chosen(rng, (-2, 4), make_signed_roots)
    u, v = chosen(rng, (2, 6), make_even_roots)
    first = factored_text(1, p, q)
    h, k = model.turning_point(model.from_roots(1, p, q))
    m, n = model.turning_point(model.from_roots(1, s, t))
    _, top = model.turning_point(model.from_roots(-1, u, v))
    code = "turn_algebra"
    return [
        question(code, ["Find the roots. Then use symmetry to find the input at the "
                        "turning point.", first],
                 "Roots %d and %d. The input is %s." % (p, q, show(h)),
                 [words("The turning point is halfway between the roots.")]),
        question(code, ["Substitute your input to find the coordinates of the turning "
                        "point.", first], at(h, k), turn_steps(1, p, q)[1:]),
        question(code, ["Find the coordinates of the turning point.",
                        factored_text(1, s, t)], at(m, n), turn_steps(1, s, t)),
        question(code, ["Find the maximum value of y.", factored_text(-1, u, v)],
                 show(top), turn_steps(-1, u, v)),
    ]


def make_multiple(r):
    """2(x - 1)(x - 3): a multiplier in front, and roots close to the y-axis."""
    p = r.choice((1, 2))
    q = p + r.choice((2, 4))
    deep_enough(p, q)
    return r.choice((2, 3)), p, q


def s24_expanded(rng):
    a, b = chosen(rng, (1, 5), make_even_roots)
    c, d = chosen(rng, (-4, 2), make_signed_roots)
    e, f = chosen(rng, (-1, 5), make_signed_roots)
    k, g, h = chosen(rng, (2, 1, 3), make_multiple)
    need((c, d) != (e, f))
    return [sketch(rule_text(rule), rule, turn=True)
            for rule in (model.from_roots(1, a, b), model.from_roots(1, c, d),
                         model.from_roots(-1, e, f), model.from_roots(k, g, h))]


# ---- Block F: connections and independent work -----------------------

def make_one_graph(r):
    h, reach = r.choice((-3, -2, 2, 3)), r.choice((1, 2, 3))
    need(abs(h) != reach)
    return h, reach


def s25_several(rng):
    h, reach = chosen(rng, (3, 2), make_one_graph)
    below = chosen(rng, 2, lambda r: r.randint(1, 4))
    rule = model.from_turn(1, h, -reach * reach)
    left, c, least = polynomial(*rule), rule[2], -reach * reach
    p, q = h - reach, h + reach
    view = around(rule, max(3, abs(h) + 1) if abs(h) < 3 else 3, [c + 1])
    graph = task(curve(rule, view, height=400), shared=True)
    far = sorted((0, 2 * h))
    return [
        question("solve_graph", ["Use the graph to solve", "%s = 0" % left],
                 "x = %d or x = %d" % (p, q), (), graph, reading(rule, view, 0, False)),
        question("solve_graph", ["Use the graph to solve", "%s = %d" % (left, c)],
                 "x = %d or x = %d" % tuple(far), (), graph,
                 reading(rule, view, c, False)),
        question("inequality", ["For which values of x is the output negative?"],
                 "%d < x < %d" % (p, q),
                 [words("The graph is below the x-axis between the roots.")], graph,
                 task(curve(rule, view, points=[[p, 0], [q, 0]]))),
        question("turning", ["What is the smallest possible output? Can the graph produce "
                             "an output of %d?" % (least - below)],
                 "The smallest output is %d. No, because %d is lower than that."
                 % (least, least - below), (), graph,
                 task(curve(rule, view, points=[[h, least]], notes=[turn_note(rule)]))),
    ]


def make_meeting(r):
    p, q = -r.randint(1, 3), r.randint(1, 3)
    need(p + q != 0)
    return p, q


def make_uneven_line(r):
    """A line whose meeting points with y = x² are not whole numbers."""
    m, c = r.choice((-2, -1, 1, 2)), r.randint(1, 6)
    need(int((m * m + 4 * c) ** 0.5) ** 2 != m * m + 4 * c)
    return m, c


def line_text(m, c):
    if m < 0 < c:
        return "%d - %s" % (c, terms([(-m, "x")]))
    return linear(m, c)


def s26_two_graphs(rng):
    p, q = chosen(rng, (-1, 2), make_meeting)
    m, c = chosen(rng, (-1, 4), make_uneven_line)
    t = chosen(rng, 1, lambda r: r.choice((-3, -2, -1, 1, 2, 3)))
    first, second, third = (p + q, -p * q), (m, c), (2 * t, -t * t)
    need(first != second)

    def picture(line, marks=None, fine=False):
        slope, start = line
        found = model.crossings((1, -slope, -start))
        reach = max(3, int(max(abs(x) for x in found)) + 1)
        view = [-reach - 1, reach + 1, -3, reach * reach + 1]
        plot = curve(SQUARE, view, lines=[[slope, start]], fine=fine)
        if marks:
            plot["points"] = [[x, x * x] for x in found]
        return task(plot)

    texts = [line_text(*line) for line in (first, second, third)]
    near = [tenth(x) for x in model.crossings((1, -m, -c))]
    code = "intersections"
    return [
        question(code, ["The graph shows y = x² and y = %s. Write the coordinates of the "
                        "points where they meet." % texts[0]],
                 "%s and %s" % (at(p, p * p), at(q, q * q)), (),
                 picture(first), picture(first, True)),
        question(code, ["The graphs of y = x² and y = %s meet at two points." % texts[0],
                        "Explain why the x-coordinates of those points solve x² = %s."
                        % texts[0]],
                 "At each point, both rules give the same output for the same input.",
                 [words("So x² and %s are equal for those values of x." % texts[0])]),
        question(code, ["The graph shows y = x² and y = %s. Use it to estimate the "
                        "solutions of x² = %s." % (texts[1], texts[1])],
                 "x ≈ %s and x ≈ %s" % tuple(near),
                 [words("Answers close to these are fine.")],
                 picture(second, fine=True), picture(second, True, True)),
        question(code, ["The graph shows y = x² and y = %s. How many times do they meet? "
                        "Where?" % texts[2]],
                 "Once, at %s." % at(t, t * t), (), picture(third), picture(third, True)),
    ]


def s27_find(rng):
    p, q = chosen(rng, (-2, 6), make_signed_roots)
    axis, x, y = chosen(rng, (-1, 3, 7), lambda r: (
        r.choice((-4, -3, -2, -1, 1, 2)), r.randint(3, 7), r.randint(2, 12)))
    k = chosen(rng, 2, lambda r: r.choice((2, 3)))
    s, t = chosen(rng, (-1, 3), make_signed_roots)
    least = chosen(rng, 2, lambda r: r.randint(1, 9))
    h, c = (p + q) // 2, p * q
    rule = model.from_roots(1, p, q)
    third = model.from_roots(-k, s, t)
    m, top = model.turning_point(third)
    brackets = factored_text(-k, t, s)
    ask, code = "What can you work out? Give reasons.", "find_all"
    return [
        question(code, ["A quadratic graph opens upwards. It has roots %d and %d, and it "
                        "goes through %s." % (p, q, at(0, c)), ask],
                 "Axis x = %d. The minimum is at x = %d. Another point is %s. The output "
                 "is negative between the roots." % (h, h, at(2 * h, c)),
                 [words("Going further: %s, so the minimum output is %s."
                        % (factored_text(1, p, q), show(model.output(rule, h))))]),
        question(code, ["A quadratic graph is symmetrical about x = %d. It goes through %s."
                        % (axis, at(x, y)), ask],
                 "Another point is %s. The turning point is at x = %d."
                 % (at(2 * axis - x, y), axis),
                 [words("There is not enough information to know which way it opens, or the "
                        "output at the turning point.")]),
        question(code, [ask, brackets],
                 "It opens downwards. Roots %d and %d. Axis x = %s. y-intercept %d. "
                 "Turning point %s. Maximum %s."
                 % (s, t, show(m), third[2], at(m, top), show(top)),
                 turn_steps(-k, s, t)[1:]),
        question(code, ["A quadratic graph opens upwards. Its minimum value is %d." % least,
                        ask],
                 "Every output is %d or more. The graph is always above the x-axis, so it "
                 "has no real roots." % least,
                 [words("There is not enough information to know the axis of symmetry or "
                        "the y-intercept.")]),
    ]


def s28_unresolved(rng, link):
    a, b = chosen(rng, (1, 5), make_even_roots)
    p, q, top = chosen(rng, (-6, 2, 8), lambda r: make_signed_roots(r)
                       + (r.randint(3, 12),))
    h, k = chosen(rng, (2, -3), lambda r: (r.choice((-3, -2, 2, 3)), -r.randint(1, 5)))
    gap = chosen(rng, 1, lambda r: r.randint(1, 3))
    third, last = model.from_turn(1, h, k), link["unresolved"]
    text = polynomial(*last)
    found = model.crossings(last)
    low = model.plain(model.turning_point(last)[1])
    view = [int(found[0]) - 2, 1, int(low) - 3, last[2] + 3]
    near = [tenth(x) for x in found]
    marks = [[x, 0] for x in found]
    middle = (p + q) // 2
    return [
        sketch(rule_text(model.from_roots(-1, a, b)), model.from_roots(-1, a, b), True),
        question("turn_algebra", ["A quadratic graph has roots %d and %d. Its maximum "
                                  "output is %d." % (p, q, top),
                                  "Find the coordinates of its turning point."],
                 at(middle, top), halfway(p, q)
                 + [words("The output at the turning point is the maximum.")]),
        question("no_solution",
                 ["This is the graph of %s. A student says %s = %d has two solutions."
                  % (rule_text(third), polynomial(*third), k - gap),
                  "Are they correct? Explain."],
                 "No. The smallest output is %d, so the graph never reaches %d. There are "
                 "no real solutions." % (k, k - gap), (),
                 task(curve(third)),
                 task(curve(third, points=[[h, k]], notes=[turn_note(third)]))),
        question("unresolved",
                 ["A student checks every factor pair of %d. They find no integer brackets "
                  "for %s = 0." % (last[2], text),
                  "Use the graph of y = %s to estimate the solutions. What does this tell "
                  "you about the student's search?" % text],
                 "x ≈ %s and x ≈ %s. There are two real solutions, but they are not "
                 "integers." % tuple(near),
                 [words("The search was correct. It showed that integer brackets cannot "
                        "work, not that there are no solutions."),
                  words("The factor pairs were %s." % pair_list(factor_pairs(last[2])))],
                 task(curve(last, view, fine=True)),
                 task(curve(last, view, points=marks, fine=True))),
    ]


# ---- Public teaching stages ------------------------------------------

BUILDERS = (
    s01_square_input, s02_table, s03_changes, s04_first_drawing, s05_correct_shape,
    s06_changing, s07_supplied, s08_linear_term, s09_complete_plot, s10_checking,
    s11_axes, s12_turning, s13_symmetry, s14_middle, s15_how_many,
    s16_input_from_output, s17_solving, s18_review,
    s19_opening, s20_y_intercept, s21_roots, s22_factorised, s23_turning, s24_expanded,
    s25_several, s26_two_graphs, s27_find, s28_unresolved,
)

# Builders that take the per-seed linked examples.
LINKED = (s08_linear_term, s09_complete_plot, s10_checking, s28_unresolved)

signature = ladder_kit.signature


def sections(seed):
    link = linked(seed)
    builders = [partial(b, link=link) if b in LINKED else b for b in BUILDERS]
    yield from ladder_kit.vary(
        "quadratics.graphs", builders, plan.STAGES, seed, plan.expected_form)
