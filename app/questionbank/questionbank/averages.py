"""Averages and range v1: towers, measures and equal sharing.

Role: generate · Part of: questionbank/averages · Pure

Built to docs/AVERAGES_TEACHING_PLAN.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose.

Linked builders also take the reference collection that stages 1, 2,
4 Q1, 5 Q1, 7 Q1, 8 (and later 11) share. sections() draws it once per
seed from its own named Random, so it never depends on another stage
having been generated first.

Figures are public drawing data (kind "averages_towers"); a figure marked
shared is printed once under the stage instruction. explanation_figure
is the private answer-key drawing. Study codes follow the teacher-reviewed
gallery (worksheet_studio/averages_gallery_lab.py):

    A1 towers in original order     A2 towers in ascending order
    B1 repeated height              B2 middle position
    B3 gap between the extremes     D2 surplus blocks and empty spaces
    D4 before and after sharing     E1 central pair    E2 halfway
    C1 all four measures (key)      F1 equal towers    F2 folded total
    G1 before and after a join      G2 the new value as extra blocks
    H1/H2 bars on one shared scale, one observation changed
    I1/I2 scores grouped by value (I2 in the key)
    J1/J2 unknown heights in each class, then midpoints (J2 in the key)
Tables are public "averages_table" figures; blank cells are for the student.

All 28 stages (blocks A-I) are implemented.
"""

from fractions import Fraction as F
from functools import partial
from random import Random

from . import averages_model as model
from . import averages_plan as plan
from . import ladder_kit
from .expanding_questions import maths, words


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

TALLEST = 10                    # tallest reference tower: units stay readable
REFERENCE_MEANS = (4, 5, 6)     # equal heights the reference collection shares to
SET_A_REFERENCE = {"values": (6, 3, 9, 4, 2, 8, 3), "ask": 3}

ORDINALS = {2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth",
            7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth",
            11: "eleventh", 12: "twelfth", 13: "thirteenth"}
NUMBER_WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
                7: "seven", 8: "eight", 9: "nine", 10: "ten",
                11: "eleven", 12: "twelve"}
TIMES = {2: "twice", 3: "three times"}


# ---- Small shared pieces ---------------------------------------------

def need(condition):
    """An unlucky draw: ladder_kit retries with another rng."""
    if not condition:
        raise ValueError("redraw")


def chosen(rng, authored, make, tries=200):
    """Set A's authored value, or a fresh one drawn by make(rng).

    make rejects an unlucky draw with need(); it is retried here, a
    bounded number of times, so one tight position does not force the
    whole stage to be redrawn.
    """
    if rng is None:
        return authored
    for _ in range(tries):
        try:
            return make(rng)
        except ValueError:
            continue
    raise ValueError("redraw")


def unordered(values):
    values = list(values)
    return values != sorted(values) and values != sorted(values, reverse=True)


def text(value):
    """An exact number as text: 7, 5.5, -4, 3.375."""
    value = F(value)
    sign = "-" if value < 0 else ""
    value = abs(value)
    if value.denominator == 1:
        return sign + str(value.numerator)
    for places in range(1, 7):
        scaled = value * 10 ** places
        if scaled.denominator == 1:
            whole, part = divmod(scaled.numerator, 10 ** places)
            return "%s%d.%0*d" % (sign, whole, places, part)
    raise ValueError("Not a terminating decimal: %s" % value)


def bracketed(value):
    return "(%s)" % text(value) if F(value) < 0 else text(value)


def listed(values):
    return ", ".join(text(v) for v in values)


def sum_line(values):
    """6 + 3 + 9, with negative values after the first in brackets."""
    return " + ".join(text(v) if i == 0 else bracketed(v)
                      for i, v in enumerate(values))


def total_step(values):
    return maths("%s = %s" % (sum_line(values), text(model.total(values))))


def share_step(values):
    return maths("%s ÷ %d = %s" % (text(model.total(values)), len(values),
                                   text(model.mean(values))))


def question(code, prompt, result, steps, task, figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": lines[-1],
        "prompt": lines,
        "result": str(result),
        "teaching_steps": list(steps),
        "averages_model": task,
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def task(name, values, **extra):
    data = {"task": name, "values": [text(v) for v in values]}
    data.update(extra)
    return data


# ---- Figure data (public) ----------------------------------------------

def towers(values, study, shared=False, **marks):
    """Unit-block towers, one per observation, in the order given.

    marks (all optional): repeated=value, middle=[positions],
    extremes=True, level=height, surplus=True, before_after=True,
    pair=[positions], halfway="text". Positions are 1-based.
    """
    figure = {"kind": "averages_towers", "study": study,
              "values": [int(v) for v in values]}
    figure.update(marks)
    if shared:
        figure["shared"] = True
    return figure


# ---- The reference collection ------------------------------------------

def reference(seed):
    """The tower collection the linked stages share, drawn once per seed.

    Seven towers, one value repeated (the mode), an integer mean that no
    observation equals, and mean, median, mode and range all different.
    "ask" is the 1-based tower stage 1 Q2 asks about (a value seen once).
    """
    if seed == 0:
        return SET_A_REFERENCE
    rng = Random("averages.reference.%d" % seed)
    for _ in range(4000):
        share = rng.choice(REFERENCE_MEANS)
        repeated = rng.randint(2, 8)
        others = rng.sample([v for v in range(1, TALLEST + 1) if v != repeated], 4)
        last = 7 * share - 2 * repeated - sum(others)
        values = [repeated, repeated] + others + [last]
        if not 1 <= last <= TALLEST or last == repeated or last in others:
            continue
        if share in values:
            continue
        measures = {share, model.median(values), repeated, model.spread(values)}
        if len(measures) < 4:
            continue
        rng.shuffle(values)
        if not unordered(values):
            continue
        asks = [p for p in range(2, 7) if values.count(values[p - 1]) == 1]
        if not asks:
            continue
        return {"values": tuple(values), "ask": rng.choice(asks)}
    raise ValueError("No reference collection for seed %d" % seed)


# ---- Fresh data makers -------------------------------------------------

def with_mean(rng, size, low, high, means):
    """Distinct whole numbers in [low, high] whose mean is in means."""
    share = rng.choice(list(means))
    values = [rng.randint(low, high) for _ in range(size - 1)]
    last = size * share - sum(values)
    values.append(last)
    need(low <= last <= high)
    need(len(set(values)) == size)
    rng.shuffle(values)
    return tuple(values)


def make_find(rng):
    size = rng.choice((5, 7))
    repeated = rng.randint(2, 8)
    others = rng.sample([v for v in range(1, 10) if v != repeated], size - 2)
    values = [repeated, repeated] + others
    need(values.count(max(values)) == 1 and values.count(min(values)) == 1)
    rng.shuffle(values)
    need(unordered(values))
    return tuple(values)


def make_one_mode(rng):
    count = rng.choice((2, 3))
    value = rng.randint(1, 9)
    others = rng.sample([v for v in range(1, 10) if v != value], 7 - count)
    values = [value] * count + others
    rng.shuffle(values)
    need(unordered(values))
    return tuple(values)


def make_two_modes(rng):
    a, b = sorted(rng.sample(range(1, 13), 2))
    others = rng.sample([v for v in range(1, 13) if v not in (a, b)], 3)
    return tuple(sorted([a, a, b, b] + others))


def make_no_mode(rng):
    return tuple(sorted(rng.sample(range(1, 21), 5)))


def make_ordered_five(rng):
    return tuple(sorted(rng.sample(range(1, 21), 5)))


def make_unordered_five(rng):
    values = rng.sample(range(1, 21), 5)
    need(unordered(values))
    return tuple(values)


def make_misplaced_middle(rng):
    """Unordered, and the entry written in the middle is not the median."""
    values = rng.sample(range(1, 16), 5)
    need(unordered(values))
    need(values[2] != model.median(values))
    return tuple(values)


def make_equal_centre(rng):
    centre = rng.randint(3, 9)
    low = sorted(rng.sample(range(1, centre), 2))
    high = sorted(rng.sample(range(centre + 1, 16), 2))
    return tuple(low + [centre, centre] + high)


def make_split_centre(rng, odd):
    """Distinct central pair: odd gap gives a half midpoint, even gap a whole."""
    a = rng.randint(3, 9)
    b = a + (rng.choice((1, 3, 5)) if odd else rng.choice((2, 4, 6)))
    low = sorted(rng.sample(range(1, a), 2))
    high = sorted(rng.sample(range(b + 1, 19), 2))
    return tuple(low + [a, b] + high)


def make_unordered_six(rng):
    values = rng.sample(range(1, 16), 6)
    need(unordered(values))
    need(model.median(values).denominator == 1)
    return tuple(values)


def make_spread_five(rng):
    values = rng.sample(range(10, 31), 5)
    need(unordered(values))
    return tuple(values)


def make_temperatures(rng):
    cold = rng.choice((1, 2))
    values = rng.sample(range(-9, 0), cold) + rng.sample(range(1, 13), 5 - cold)
    rng.shuffle(values)
    need(unordered(values))
    return tuple(values)


def make_all_equal(rng):
    return (rng.randint(2, 20),) * rng.choice((4, 5, 6))


def make_fractional_mean(rng):
    values = sorted(rng.sample(range(1, 13), 4))
    need(sum(values) % 4 != 0)
    return tuple(values)


def make_with_zero(rng):
    share = rng.randint(2, 7)
    a, b = rng.randint(1, 12), rng.randint(1, 12)
    c = 4 * share - a - b
    need(1 <= c <= 12)
    values = [0, a, b, c]
    need(len(set(values)) == 4)
    rng.shuffle(values)
    return tuple(values)


def make_decimals(rng):
    """Four one-decimal-place values (none whole) whose mean has one place."""
    target = rng.randint(20, 45)
    tenths = [rng.randint(10, 60) for _ in range(3)]
    last = 4 * target - sum(tenths)
    tenths.append(last)
    need(10 <= last <= 60)
    need(all(t % 10 for t in tenths))
    need(len(set(tenths)) == 4)
    return tuple(F(t, 10) for t in tenths)


def make_signed(rng):
    """Positive and negative values; about a third of means are negative."""
    share = rng.randint(-4, -1) if rng.random() < 1 / 3 else rng.randint(1, 4)
    choices = [v for v in range(-12, 13) if v]
    values = [rng.choice(choices) for _ in range(3)]
    last = 4 * share - sum(values)
    values.append(last)
    need(-12 <= last <= 12 and last != 0)
    need(len(set(values)) == 4)
    need(min(values) < 0 < max(values))
    return tuple(values)


# ---- Worked wording ------------------------------------------------------

def mode_text(values):
    found = model.modes(values)
    return "No mode" if not found else " and ".join(text(v) for v in found)


def mode_steps(values):
    counts = model.frequencies(values)
    found = model.modes(values)
    if not found:
        return [words("Every value appears once, so there is no mode.")]
    times = TIMES.get(counts[found[0]], "%d times" % counts[found[0]])
    if len(found) == 1:
        return [words("%s appears %s. No other value appears as often."
                      % (text(found[0]), times))]
    return [words("%s each appear %s, more often than any other value, so "
                  "both are modes." % (" and ".join(text(v) for v in found),
                                       times))]


def median_steps(values):
    ordered = model.ordered(values)
    size = len(ordered)
    steps = []
    if tuple(values) != ordered:
        steps.append(words("Put the observations in order first."))
        steps.append(maths(listed(ordered)))
    if size % 2:
        place = (size + 1) // 2
        steps.append(words("There are %d observations. The %s is the middle, "
                           "with %d on each side." % (size, ORDINALS[place],
                                                      size // 2)))
    else:
        a, b = (ordered[p - 1] for p in model.middle_positions(size))
        steps.append(words("There are %d observations, so two share the "
                           "middle." % size))
        steps.append(maths("(%s + %s) ÷ 2 = %s"
                           % (text(a), text(b), text(model.median(values)))))
    return steps


def range_steps(values):
    hi, lo = max(values), min(values)
    return [maths("%s - %s = %s" % (text(hi), bracketed(lo),
                                    text(model.spread(values))))]


def mean_steps(values):
    return [total_step(values), share_step(values)]


# ---- A. Seeing and organising observations -------------------------------

def s01_towers(rng, link):
    values = link["values"]
    ask = link["ask"]
    size = len(values)
    repeated = model.modes(values)[0]
    figure = towers(values, "A1", shared=True)
    return [
        question("observations", ["How many people recorded a score?"], size,
                 [words("Each tower is one person, so count the towers: %d."
                        % size)],
                 task("count", values), figure),
        question("observations",
                 ["What score did the %s person record?" % ORDINALS[ask]],
                 values[ask - 1],
                 [words("Count the blocks in the %s tower from the left: %d."
                        % (ORDINALS[ask], values[ask - 1]))],
                 task("position", values, position=ask), figure),
        question("observations", ["Which score appears more than once?"],
                 repeated,
                 [words("Two towers have height %d. Every other height "
                        "appears once." % repeated)],
                 task("repeated", values), figure),
        question("observations", ["How many points were scored altogether?"],
                 model.total(values),
                 [total_step(values),
                  words("This is the total of the scores, not the number of "
                        "people.")],
                 task("total", values), figure),
    ]


def s02_order(rng, link):
    values = link["values"]
    ordered = model.ordered(values)
    size = len(values)
    figure = towers(values, "A1", shared=True)
    middle = model.median(values)
    return [
        question("ordering", ["Write the scores in ascending order."],
                 listed(ordered),
                 [words("Start with the shortest tower and finish with the "
                        "tallest."), maths(listed(ordered))],
                 task("order", values), figure, worked=towers(ordered, "A2")),
        question("ordering", ["Which score is now in the middle?"], text(middle),
                 [maths(listed(ordered)),
                  words("There are %d scores. The %s is the middle, with %d on "
                        "each side." % (size, ORDINALS[(size + 1) // 2],
                                        size // 2))],
                 task("middle", values), figure),
        question("ordering",
                 ["How many blocks taller is the tallest tower than the "
                  "shortest?"],
                 text(model.spread(values)), range_steps(values),
                 task("gap", values), figure),
        question("conserve",
                 ["Has putting the towers in order changed the total? "
                  "Explain."],
                 "No. Every observation is still there exactly once, so the "
                 "total is still %s." % text(model.total(values)),
                 [words("Ordering moves whole towers. It does not add or "
                        "remove any blocks."), total_step(ordered)],
                 task("order_total", values), figure),
    ]


def s03_find(rng):
    values = chosen(rng, (5, 8, 2, 5, 7), make_find)
    size = len(values)
    total = model.total(values)
    ordered = model.ordered(values)
    hi, lo = max(values), min(values)
    repeated = model.modes(values)[0]
    figure = towers(values, "A1", shared=True)
    facts = [
        "There are %d observations." % size,
        "The greatest value is %d." % hi,
        "The smallest value is %d." % lo,
        "The value %d appears twice." % repeated,
        "The total is %d." % total,
        "The difference between the extremes is %d." % (hi - lo),
    ]
    return [
        question("describe",
                 ["Write down three facts you can discover from the towers."],
                 "Any three correct facts, for example: " + " ".join(facts),
                 [words("Accept any correct, meaningful deduction.")],
                 task("facts", values, facts=facts), figure),
        question("ordering",
                 ["Put the towers in order and identify the middle height."],
                 "%s. Middle height %s." % (listed(ordered),
                                            text(model.median(values))),
                 median_steps(values), task("order_middle", values), figure),
        question("conserve",
                 ["If each tower is given one extra block, what happens to "
                  "the total number of blocks?"],
                 "It increases by %d, from %d to %d." % (size, total,
                                                          total + size),
                 [words("%d towers each gain one new block." % size),
                  maths("%d + %d = %d" % (total, size, total + size))],
                 task("add_each", values), figure),
        question("conserve",
                 ["A student moves two blocks from the tallest tower to the "
                  "shortest tower. What happens to the total?"],
                 "It stays %d. The same blocks have only been moved." % total,
                 [words("Moving blocks between towers does not add or remove "
                        "any.")],
                 task("move_two", values), figure),
    ]


# ---- B. Mode, median and range -------------------------------------------

def s04_mode(rng, link):
    first = model.ordered(link["values"])
    second = chosen(rng, (7, 4, 6, 7, 2, 7, 5), make_one_mode)
    third = chosen(rng, (1, 2, 2, 4, 5, 5, 8), make_two_modes)
    fourth = chosen(rng, (3, 7, 8, 11, 14), make_no_mode)
    rows = []
    figures = (towers(first, "B1", repeated=model.modes(first)[0]),
               towers(second, "A1"), None, None)
    for values, figure in zip((first, second, third, fourth), figures):
        rows.append(question("mode", ["Find the mode.", listed(values)],
                             mode_text(values), mode_steps(values),
                             task("mode", values), figure))
    return rows


def s05_median_odd(rng, link):
    first = model.ordered(link["values"])
    second = chosen(rng, (4, 7, 9, 12, 15), make_ordered_five)
    third = chosen(rng, (11, 3, 7, 15, 6), make_unordered_five)
    fourth = chosen(rng, (8, 2, 10, 5, 3), make_misplaced_middle)
    centre = (len(first) + 1) // 2
    rows = [
        question("median_odd", ["Find the median.", listed(first)],
                 text(model.median(first)), median_steps(first),
                 task("median", first), towers(first, "B2", middle=[centre])),
    ]
    for values in (second, third):
        rows.append(question("median_odd", ["Find the median.", listed(values)],
                             text(model.median(values)), median_steps(values),
                             task("median", values)))
    written = fourth[2]
    true = model.median(fourth)
    rows.append(question(
        "error",
        ["A student says the median of %s is %s because it is written in the "
         "middle." % (listed(fourth), text(written)),
         "Explain and correct the answer."],
        "The observations must be put in order first: %s. The median is %s, "
        "not %s." % (listed(model.ordered(fourth)), text(true), text(written)),
        median_steps(fourth),
        task("median_claim", fourth, claimed=text(written))))
    return rows


def s06_median_even(rng):
    first = chosen(rng, (2, 4, 5, 5, 8, 10), make_equal_centre)
    second = chosen(rng, (2, 3, 4, 8, 9, 12), partial(make_split_centre, odd=False))
    third = chosen(rng, (2, 3, 4, 7, 8, 9), partial(make_split_centre, odd=True))
    fourth = chosen(rng, (13, 6, 9, 2, 8, 4), make_unordered_six)
    rows = []
    for values in (first, second, third, fourth):
        figure = worked = None
        if values is third:
            pair = list(model.middle_positions(len(values)))
            figure = towers(values, "E1", pair=pair)
            worked = towers(values, "E2", pair=pair,
                            halfway=text(model.median(values)))
        rows.append(question("median_even", ["Find the median.", listed(values)],
                             text(model.median(values)), median_steps(values),
                             task("median", values), figure, worked))
    return rows


def s07_range(rng, link):
    first = model.ordered(link["values"])
    second = chosen(rng, (18, 12, 25, 14, 20), make_spread_five)
    third = chosen(rng, (-4, 2, 7, -1, 5), make_temperatures)
    fourth = chosen(rng, (6, 6, 6, 6, 6), make_all_equal)
    rows = [
        question("range", ["Find the range.", listed(first)],
                 text(model.spread(first)), range_steps(first),
                 task("range", first), towers(first, "B3", extremes=True)),
        question("range", ["Find the range.", listed(second)],
                 text(model.spread(second)), range_steps(second),
                 task("range", second)),
        question("range",
                 ["Find the range of these temperatures in degrees Celsius.",
                  listed(third)],
                 "%s degrees Celsius" % text(model.spread(third)),
                 range_steps(third)
                 + [words("Subtracting a negative temperature adds its size.")],
                 task("range", third, unit="degrees Celsius")),
        question("range", ["Find the range.", listed(fourth)],
                 text(model.spread(fourth)),
                 range_steps(fourth)
                 + [words("Every value is the same, so there is no spread.")],
                 task("range", fourth)),
    ]
    return rows


# ---- C. Mean and equal sharing --------------------------------------------

def s08_move(rng, link):
    values = model.ordered(link["values"])
    size = len(values)
    level = int(model.mean(values))
    above = [v - level for v in values if v > level]
    below = [level - v for v in values if v < level]
    figure = towers(values, "D2", shared=True, level=level, surplus=True)
    count_word = NUMBER_WORDS[size]
    return [
        question("redistribute",
                 ["How many blocks are above the proposed height of %d?" % level],
                 sum(above),
                 [maths("%s = %d" % (" + ".join(str(v) for v in above),
                                     sum(above)))],
                 task("surplus", values, level=level), figure),
        question("redistribute",
                 ["How many empty spaces are below the proposed height?"],
                 sum(below),
                 [maths("%s = %d" % (" + ".join(str(v) for v in below),
                                     sum(below)))],
                 task("deficit", values, level=level), figure),
        question("redistribute",
                 ["Can all %s towers reach height %d without adding or "
                  "removing any blocks? Explain." % (count_word, level)],
                 "Yes. The %d spare blocks exactly fill the %d empty spaces."
                 % (sum(above), sum(below)),
                 [words("Spare blocks above the line: %d. Empty spaces below "
                        "it: %d." % (sum(above), sum(below)))],
                 task("can_equalise", values, level=level), figure),
        question("redistribute",
                 ["Draw or complete the new collection of equal towers.",
                  "What is the mean height?"],
                 "%s towers of height %d. The mean is %d."
                 % (count_word.capitalize(), level, level),
                 [words("Moving blocks keeps the total: %s blocks shared "
                        "equally by %d towers." % (text(model.total(values)),
                                                   size)),
                  share_step(values)],
                 task("equalise", values, level=level), figure,
                 worked=towers(values, "D4", level=level, before_after=True)),
    ]


def s09_share(rng):
    first = chosen(rng, (2, 4, 6, 8),
                   lambda r: with_mean(r, 4, 1, 10, range(3, 8)))
    second = chosen(rng, (3, 5, 7, 9, 11),
                    lambda r: with_mean(r, 5, 1, 15, range(4, 11)))
    third = chosen(rng, (2, 4, 5, 7), make_fractional_mean)
    share = model.mean(third)
    return [
        question("mean",
                 ["Four towers have heights %s." % listed(first),
                  "Find the total, then share it equally."],
                 "Total %s. Mean %s." % (text(model.total(first)),
                                         text(model.mean(first))),
                 mean_steps(first), task("share", first),
                 towers(first, "A1")),
        question("mean", ["Find the mean.", listed(second)],
                 text(model.mean(second)), mean_steps(second),
                 task("mean", second)),
        question("mean", ["Find the mean.", listed(third)], text(share),
                 mean_steps(third), task("mean", third)),
        question("error",
                 ["A student says the mean of %s cannot be %s because nobody "
                  "scored %s." % (listed(third), text(share), text(share)),
                  "Is this correct? Explain."],
                 "No. Sharing the total equally can give a value that nobody "
                 "recorded. The mean is %s." % text(share),
                 mean_steps(third)
                 + [words("The mean is an equal share, not one of the scores.")],
                 task("mean_claim", third, claimed=text(share))),
    ]


def s10_independent(rng):
    first = chosen(rng, (12, 18, 21, 9, 15),
                   lambda r: with_mean(r, 5, 5, 30, range(12, 21)))
    second = chosen(rng, (0, 4, 7, 5), make_with_zero)
    third = chosen(rng, (F("2.4"), F("3.6"), F("4.2"), F("1.8")), make_decimals)
    fourth = chosen(rng, (-5, -2, 3, 8), make_signed)
    notes = (
        [],
        [words("The 0 is still an observation, so it counts: divide by %d."
               % len(second))],
        [words("Line up the decimal points when you add.")],
        [words("Adding a negative value lowers the total.")],
    )
    return [
        question("mean", ["Find the mean.", listed(values)],
                 text(model.mean(values)), mean_steps(values) + note,
                 task("mean", values))
        for values, note in zip((first, second, third, fourth), notes)
    ]


# ---- Contexts (editable) ---------------------------------------------

# Stage 13 Q1: (situation, what the mode identifies).
MODE_CONTEXTS = (
    ("A shoe shop wants to know which shoe size is requested most often.",
     "the most frequently requested size"),
    ("A café wants to know which sandwich filling is chosen most often.",
     "the most popular filling. A filling is not a number, so the mode is "
     "the only average that works"),
    ("A school wants to know which after-school club pupils join most often.",
     "the most popular club. A club is not a number, so the mode is the "
     "only average that works"),
    ("A bakery wants to know which loaf size customers buy most often.",
     "the size bought most often"),
)

# Stage 13 Q4: (claim, verdict). Every claim says "always" or "never".
CLAIMS = (
    ("A student says the median is always more useful than the mean because "
     "it is less affected by extreme values.",
     "No. The best measure depends on the purpose. For example, the mean lets "
     "you recover the total when you know how many values there are."),
    ("A student says the mean is always the best average because it uses "
     "every value.",
     "No. The best measure depends on the purpose. One extreme value can pull "
     "the mean away from a typical value, and for choices such as favourite "
     "colours only the mode works."),
    ("A student says the mode is never useful because it ignores most of the "
     "data.",
     "No. The mode is the right choice when you need the most common value, "
     "such as the most requested size."),
)

# Stage 14 Q3: (things, measure, unit, mean range, question).
TOTAL_CONTEXTS = (
    ("people", "age", "years", (11, 17), "Find the total of their ages."),
    ("plants", "height", "cm", (12, 40), "Find the total height of the plants."),
    ("bags", "mass", "kg", (3, 9), "Find the total mass of the bags."),
)
PARCELS = ("parcels", "boxes", "suitcases")


# ---- Words for counts ----------------------------------------------------

def count_word(n):
    return NUMBER_WORDS.get(n, str(n))


def count_title(n):
    word = count_word(n)
    return word[0].upper() + word[1:]


def article(word):
    return "An" if word[0] in "aeiou" else "A"


def listed_and(values, unit=""):
    items = [unit + text(v) for v in values]
    return ", ".join(items[:-1]) + " and " + items[-1]


# ---- Fresh data makers for D-F ------------------------------------------

def make_outlier(rng):
    """Five evenly spaced values (mean = median), then one end moved by a
    multiple of 5 so the mean moves by a whole number and the median stays."""
    step = rng.choice((1, 2))
    centre = rng.randint(10, 40)
    base = tuple(centre + (i - 2) * step for i in range(5))
    change = 5 * rng.randint(4, 8)
    if rng.random() < 0.6:
        return base, base[:4] + (base[4] + change,), "high", change
    need(base[0] - change >= 1)
    return base, (base[0] - change,) + base[1:], "low", change


def make_earnings(rng):
    usual = [10 * v for v in sorted(rng.sample(range(30, 61), 4))]
    return tuple(usual + [100 * rng.randint(20, 30)])


def make_context_total(rng):
    context = rng.choice(TOTAL_CONTEXTS)
    return context, rng.randint(5, 12), rng.randint(*context[3])


def make_parcels(rng):
    tenths = rng.choice([t for t in range(11, 50) if t % 10])
    return rng.randint(4, 9), F(tenths, 10), rng.choice(PARCELS)


def make_relation(rng):
    return rng.randint(3, 9), rng.randint(3, 12)


def make_missing(rng):
    share = rng.randint(5, 10)
    known = tuple(rng.randint(2, 12) for _ in range(4))
    missing = 5 * share - sum(known)
    need(1 <= missing <= 15)
    return known, share, missing


def make_mean_x(rng):
    share = rng.randint(8, 16)
    known = tuple(rng.randint(5, 20) for _ in range(4))
    need(1 <= 5 * share - sum(known) <= 25)
    return known, share


def make_claim_missing(rng):
    """Half the time copying the mean happens to give the right number."""
    share = rng.randint(5, 12)
    if rng.random() < 0.5:
        a, b = rng.randint(2, 15), rng.randint(2, 15)
        c = 3 * share - a - b
        need(2 <= c <= 15)
    else:
        a, b, c = (rng.randint(2, 15) for _ in range(3))
        x = 4 * share - a - b - c
        need(1 <= x <= 20 and x != share)
    return (a, b, c), share


def make_add(rng):
    size = rng.randint(3, 6)
    share = rng.randint(4, 12)
    after = share + rng.choice((1, 2, -1))
    added = (size + 1) * after - size * share
    need(0 <= added <= 25 and added != share)
    return size, share, added


def make_remove(rng):
    size = rng.randint(5, 8)
    share = rng.randint(10, 18)
    after = share + rng.choice((-2, -1, 1, 2))
    removed = size * share - (size - 1) * after
    need(1 <= removed <= 30)
    return size, share, removed


def make_unchanged(rng):
    """The added number equals the mean (claim right) or misses it by the
    new group size, so the new mean is still whole (claim wrong)."""
    size = rng.randint(5, 9)
    share = rng.randint(6, 15)
    if rng.random() < 0.5:
        return size, share, share
    value = share + rng.choice((-1, 1)) * (size + 1)
    need(value >= 1)
    return size, share, value


def make_two_means(rng):
    size = rng.randint(3, 6)
    before = rng.randint(4, 9)
    after = before + rng.choice((1, -1, 2))
    need(1 <= after <= 10)
    new = (size + 1) * after - size * before
    need(1 <= new <= 20 and new not in (before, after))
    return size, before, after


def make_join(rng):
    size = rng.randint(6, 11)
    before = rng.randint(145, 165)
    after = before + rng.choice((-3, -2, -1, 1, 2, 3))
    need(130 <= (size + 1) * after - size * before <= 190)
    return size, before, after


def make_leave(rng):
    size = rng.randint(8, 12)
    before = rng.randint(15, 30)
    after = before + rng.choice((-2, -1, 1, 2))
    need(12 <= size * before - (size - 1) * after <= 45)
    return size, before, after


def make_groups(rng):
    size = rng.randint(3, 8)
    a, b = rng.sample(range(8, 25), 2)
    need((a + b) % 2 == 0 and (a + 2 * b) % 3 == 0)
    return size, a, b


def make_class(rng):
    whole = rng.randint(20, 32)
    share = rng.randint(10, 20)
    part = rng.randint(6, whole - 6)
    part_mean = rng.randint(6, 22)
    rest = whole * share - part * part_mean
    need(rest % (whole - part) == 0)
    rest_mean = rest // (whole - part)
    need(5 <= rest_mean <= 30 and rest_mean not in (part_mean, share))
    return whole, share, part, part_mean


# ---- D. Choosing and interpreting measures -------------------------------

def s11_measures(rng, link):
    values = link["values"]
    ordered = model.ordered(values)
    mode = model.modes(values)[0]
    share = model.mean(values)
    figure = towers(values, "A1", shared=True)
    worked = towers(ordered, "C1", repeated=mode,
                    middle=[(len(values) + 1) // 2], level=int(share))
    return [
        question("mode", ["Find the mode."], mode_text(values),
                 mode_steps(values), task("mode", values), figure),
        question("median_odd", ["Find the median."], text(model.median(values)),
                 median_steps(values), task("median", values), figure),
        question("mean", ["Find the mean."], text(share), mean_steps(values),
                 task("mean", values), figure),
        question("range", ["Find the range."], text(model.spread(values)),
                 range_steps(values), task("range", values), figure,
                 worked=worked),
    ]


def s12_outlier(rng):
    base, changed, side, change = chosen(
        rng, ((12, 13, 14, 15, 16), (12, 13, 14, 15, 46), "high", 30),
        make_outlier)
    high = side == "high"
    scale = max(base + changed)
    position = 5 if high else 1
    givens = ["A: " + listed(base), "B: " + listed(changed)]
    mean_a, median_a = model.mean(base), model.median(base)
    mean_b, median_b = model.mean(changed), model.median(changed)
    others = [v for i, v in enumerate(changed) if i != position - 1]
    which, moved = ("final", "increased") if high else ("first", "decreased")
    data = task("outlier", changed, base=[text(v) for v in base], side=side,
                change=change)
    return [
        question("outlier", givens + ["Find the mean and median of A."],
                 "Mean %s, median %s." % (text(mean_a), text(median_a)),
                 mean_steps(base) + median_steps(base), data,
                 towers(base, "H1", scale=scale)),
        question("outlier",
                 givens + ["The %s observation has %s by %d." % (which, moved, change),
                           "Predict which of the mean and median will change. "
                           "Explain before calculating."],
                 "The mean %s because the total %s by %d. The median stays %s "
                 "because the middle value has not changed."
                 % ("increases" if high else "decreases",
                    "increases" if high else "decreases", change,
                    text(median_a)),
                 [words("Changing an end value changes the total, so the equal "
                        "share changes. The middle position still holds the "
                        "same value.")],
                 data),
        question("outlier", givens + ["Find the mean and median of B."],
                 "Mean %s, median %s." % (text(mean_b), text(median_b)),
                 mean_steps(changed) + median_steps(changed), data,
                 towers(changed, "H2", scale=scale, changed=position),
                 worked=towers(changed, "H2", scale=scale, changed=position,
                               mean=text(mean_b), median=text(median_b))),
        question("outlier",
                 givens + ["Which average better represents a typical value "
                           "in B? Explain."],
                 "The median, %s. Four of the five values lie between %s and "
                 "%s; the one %s value pulls the mean %s to %s."
                 % (text(median_b), text(min(others)), text(max(others)),
                    "large" if high else "small", "up" if high else "down",
                    text(mean_b)),
                 [words("A typical value should sit among most of the data.")],
                 data),
    ]


def s13_choose(rng):
    context = chosen(rng, MODE_CONTEXTS[0], lambda r: r.choice(MODE_CONTEXTS))
    pay = chosen(rng, (410, 430, 440, 460, 2600), make_earnings)
    games = chosen(rng, (12, 18, 9, 16, 20),
                   lambda r: with_mean(r, 5, 5, 30, range(10, 21)))
    claim = chosen(rng, CLAIMS[0], lambda r: r.choice(CLAIMS))
    pay_median, pay_mean = model.median(pay), model.mean(pay)
    game_total, game_mean = model.total(games), model.mean(games)
    return [
        question("choose", [context[0], "Which average should it use, and why?"],
                 "The mode. It identifies %s." % context[1],
                 [words("The question asks which is most common: that is the "
                        "mode.")],
                 task("choose_mode", [])),
        question("choose",
                 ["Five weekly earnings are %s." % listed_and(pay, "£"),
                  "Choose an average to describe a typical week's earnings."],
                 "The median, £%s. The unusually large earning raises the mean "
                 "to £%s." % (text(pay_median), text(pay_mean)),
                 [words("In order, the middle earning is £%s." % text(pay_median)),
                  maths("%s ÷ 5 = %s" % (text(model.total(pay)), text(pay_mean)))],
                 task("choose_median", pay)),
        question("choose",
                 ["A team scored %s points in five games." % listed_and(games),
                  "A coach wants one average that can be multiplied by five to "
                  "recover the total. Which should be used?"],
                 "The mean. The total is %s and the mean is %s: %s × 5 = %s."
                 % (text(game_total), text(game_mean), text(game_mean),
                    text(game_total)),
                 mean_steps(games), task("choose_mean", games)),
        question("choose", [claim[0], "Do you agree? Explain."], claim[1],
                 [words("Each average answers a different question.")],
                 task("choose_claim", [])),
    ]


# ---- E. Recovering totals and missing values -----------------------------

def s14_total(rng, link):
    size = len(link["values"])
    level = int(model.mean(link["values"]))
    total = size * level
    context, people, age = chosen(rng, (TOTAL_CONTEXTS[0], 8, 14),
                                  make_context_total)
    things, measure, unit, _, ask = context
    parcels, share, item = chosen(rng, (6, F(5, 2), "parcels"), make_parcels)
    return [
        question("total",
                 ["%s equal towers each have height %d." % (count_title(size), level),
                  "How many blocks are there altogether?"],
                 total, [maths("%d × %d = %d" % (size, level, total))],
                 task("total", [], n=size, m=level),
                 towers([level] * size, "F1"),
                 worked=towers([total], "F2", share=level)),
        question("total",
                 ["%s scores have a mean of %d." % (count_title(size), level),
                  "What is their total?"],
                 "%d. The total is the same even if the scores were not equal."
                 % total,
                 [words("The mean is the equal share, so the total is %d equal "
                        "shares of %d." % (size, level)),
                  maths("%d × %d = %d" % (size, level, total))],
                 task("total", [], n=size, m=level)),
        question("total",
                 ["%s %s have a mean %s of %d %s." % (count_title(people), things,
                                                     measure, age, unit), ask],
                 "%d %s" % (people * age, unit),
                 [maths("%d × %d = %d" % (people, age, people * age))],
                 task("total", [], n=people, m=age, unit=unit)),
        question("total",
                 ["%s %s have a mean mass of %s kg." % (count_title(parcels), item,
                                                        text(share)),
                  "What is their combined mass?"],
                 "%s kg" % text(parcels * share),
                 [maths("%d × %s = %s" % (parcels, text(share),
                                          text(parcels * share)))],
                 task("total", [], n=parcels, mean=text(share))),
    ]


def s15_relationship(rng):
    size, share = chosen(rng, (6, 8), make_relation)
    total = size * share
    other = 3 if size != 3 else 6
    low, high = sorted((other, size))
    data = task("relationship", [], n=size, m=share)
    return [
        question("relationship",
                 ["%s numbers have a total of %d." % (count_title(size), total),
                  "Find their mean."],
                 share, [maths("%d ÷ %d = %d" % (total, size, share))], data),
        question("relationship",
                 ["%s numbers have a mean of %d." % (count_title(size), share),
                  "Find their total."],
                 total, [maths("%d × %d = %d" % (size, share, total))], data),
        question("relationship",
                 ["Some numbers have a total of %d and a mean of %d." % (total, share),
                  "How many numbers are there?"],
                 size, [maths("%d ÷ %d = %d" % (total, share, size))], data),
        question("relationship",
                 ["A student knows that the mean of some numbers is %d, but not "
                  "how many numbers there are." % share,
                  "Can the total be determined? Explain."],
                 "No. For example, %s numbers with mean %d total %d, while %s "
                 "numbers with mean %d total %d."
                 % (count_word(low), share, low * share, count_word(high), share,
                    high * share),
                 [words("Total = mean × number of values, so the number of "
                        "values is needed.")],
                 data),
    ]


def s16_missing(rng):
    known, share, missing = chosen(rng, ((6, 9, 7, 10), 8, 8), make_missing)
    total = 5 * share
    known_x, mean_x = chosen(rng, ((12, 15, 8, 11), 12), make_mean_x)
    x = 5 * mean_x - sum(known_x)
    claim_known, claim_mean = chosen(rng, ((4, 9, 11), 8), make_claim_missing)
    claim_total = 4 * claim_mean
    claim_x = claim_total - sum(claim_known)
    if claim_x == claim_mean:
        verdict = ("The conclusion is correct, but the reasoning is not. The "
                   "required total is %d and the known numbers total %d, so the "
                   "missing number is %d. It equals the mean here only because "
                   "the other numbers balance around %d."
                   % (claim_total, sum(claim_known), claim_x, claim_mean))
    else:
        verdict = ("The conclusion is wrong. The required total is %d and the "
                   "known numbers total %d, so the missing number is %d, not %d."
                   % (claim_total, sum(claim_known), claim_x, claim_mean))
    four = "Four of the scores are %s." % listed_and(known)
    take_away = maths("%d - %d = %d" % (total, sum(known), missing))
    return [
        question("missing",
                 ["Five scores have a total of %d." % total, four,
                  "Find the missing score."],
                 missing, [take_away],
                 task("missing", [], known=list(known), total=total)),
        question("missing",
                 ["Five scores have a mean of %d." % share, four,
                  "Find the missing score."],
                 missing,
                 [maths("5 × %d = %d" % (share, total)), take_away],
                 task("missing", [], known=list(known), mean=share)),
        question("missing",
                 ["The mean of %s and x is %d." % (", ".join(text(v) for v in known_x),
                                                   mean_x),
                  "Find x."],
                 x,
                 [maths("5 × %d = %d" % (mean_x, 5 * mean_x)),
                  maths("%d - %d = %d" % (5 * mean_x, sum(known_x), x))],
                 task("missing", [], known=list(known_x), mean=mean_x)),
        question("error",
                 ["A student says the missing number in %s, x, with mean %d, "
                  "must be %d because the mean is %d."
                  % (listed(claim_known), claim_mean, claim_mean, claim_mean),
                  "Check the conclusion and the reasoning."],
                 verdict,
                 [maths("4 × %d = %d" % (claim_mean, claim_total)),
                  maths("%d - %d = %d" % (claim_total, sum(claim_known), claim_x))],
                 task("missing_claim", [], known=list(claim_known), mean=claim_mean)),
    ]


# ---- F. Changing and combining groups ------------------------------------

def s17_change(rng):
    size, share, added = chosen(rng, (4, 6, 11), make_add)
    removed_size, removed_mean, removed = chosen(rng, (6, 14, 19), make_remove)
    claim_size, claim_mean, value = chosen(rng, (7, 12, 12), make_unchanged)
    new_total = size * share + added
    joined = ["%s scores have a mean of %d." % (count_title(size), share),
              "%s %s score of %d is added." % (article(ORDINALS[size + 1]),
                                               ORDINALS[size + 1], added)]
    rest = removed_size * removed_mean - removed
    claim_new = F(claim_size * claim_mean + value, claim_size + 1)
    nth = ORDINALS[claim_size + 1]
    if value == claim_mean:
        verdict = ("Correct. (%d + %d) ÷ %d = %s. The new number equals the "
                   "mean, so the equal share does not change."
                   % (claim_size * claim_mean, value, claim_size + 1,
                      text(claim_new)))
    else:
        verdict = ("Not correct. (%d + %d) ÷ %d = %s, so the mean %s. Only a "
                   "new number equal to the mean keeps it the same."
                   % (claim_size * claim_mean, value, claim_size + 1,
                      text(claim_new),
                      "rises" if value > claim_mean else "falls"))
    return [
        question("change_group", joined + ["Find the new total."], new_total,
                 [maths("%d × %d + %d = %d" % (size, share, added, new_total))],
                 task("change", [], n=size, m=share, added=added)),
        question("change_group",
                 joined + ["Find the new mean of the %s scores."
                           % count_word(size + 1)],
                 text(F(new_total, size + 1)),
                 [maths("%d × %d + %d = %d" % (size, share, added, new_total)),
                  maths("%d ÷ %d = %s" % (new_total, size + 1,
                                          text(F(new_total, size + 1))))],
                 task("change", [], n=size, m=share, added=added)),
        question("change_group",
                 ["%s test scores have a mean of %d." % (count_title(removed_size),
                                                        removed_mean),
                  "A score of %d is removed." % removed, "Find the new mean."],
                 text(F(rest, removed_size - 1)),
                 [maths("%d × %d - %d = %d" % (removed_size, removed_mean,
                                               removed, rest)),
                  maths("%d ÷ %d = %s" % (rest, removed_size - 1,
                                          text(F(rest, removed_size - 1))))],
                 task("change", [], n=removed_size, m=removed_mean,
                      removed=removed)),
        question("error",
                 ["A group of %s numbers has mean %d." % (count_word(claim_size),
                                                        claim_mean),
                  "%s %s number, %d, is added." % (article(nth), nth, value),
                  "A student says the mean stays the same. Is this correct? "
                  "Explain."],
                 verdict,
                 [maths("%d × %d = %d" % (claim_size, claim_mean,
                                          claim_size * claim_mean))],
                 task("change_claim", [], n=claim_size, m=claim_mean, value=value)),
    ]


def s18_two_means(rng):
    size, before, after = chosen(rng, (4, 6, 7), make_two_means)
    join_size, join_before, join_after = chosen(rng, (8, 154, 156), make_join)
    leave_size, leave_before, leave_after = chosen(rng, (10, 17, 16), make_leave)
    first, second = size * before, (size + 1) * after
    lines = ["%s scores have a mean of %d." % (count_title(size), before),
             "%s scores have a mean of %d." % (count_title(size + 1), after)]
    picture = dict(after=[after] * (size + 1))
    height = (join_size + 1) * join_after - join_size * join_before
    age = leave_size * leave_before - (leave_size - 1) * leave_after
    nth = ORDINALS[join_size + 1]
    return [
        question("two_means", lines + ["Find each total."],
                 "%d and %d." % (first, second),
                 [maths("%d × %d = %d" % (size, before, first)),
                  maths("%d × %d = %d" % (size + 1, after, second))],
                 task("two_means", [], n=size, m1=before, m2=after),
                 towers([before] * size, "G1", **picture)),
        question("two_means",
                 lines + ["The %s scores are the original %s scores and one new "
                          "score. Find the new score."
                          % (count_word(size + 1), count_word(size))],
                 second - first,
                 [words("Both totals are available, and the only difference is "
                        "the new score."),
                  maths("%d - %d = %d" % (second, first, second - first))],
                 task("two_means", [], n=size, m1=before, m2=after),
                 worked=towers([before] * size, "G2", **picture)),
        question("two_means",
                 ["%s students have a mean height of %d cm."
                  % (count_title(join_size), join_before),
                  "%s %s student joins and the mean becomes %d cm."
                  % (article(nth), nth, join_after),
                  "Find the %s student's height." % nth],
                 "%d cm" % height,
                 [maths("%d × %d - %d × %d" % (join_size + 1, join_after,
                                              join_size, join_before)),
                  maths("= %d - %d = %d" % ((join_size + 1) * join_after,
                                            join_size * join_before, height))],
                 task("two_means", [], n=join_size, m1=join_before, m2=join_after)),
        question("two_means",
                 ["The mean age of %s players is %d years."
                  % (count_word(leave_size), leave_before),
                  "One player leaves and the mean age of the remaining %s players "
                  "is %d years." % (count_word(leave_size - 1), leave_after),
                  "Find the age of the player who left."],
                 "%d years" % age,
                 [maths("%d × %d - %d × %d" % (leave_size, leave_before,
                                              leave_size - 1, leave_after)),
                  maths("= %d - %d = %d" % (leave_size * leave_before,
                                            (leave_size - 1) * leave_after, age))],
                 task("two_means", [], n=leave_size, m1=leave_before,
                      m2=leave_after)),
    ]


def s19_combine(rng):
    size, a, b = chosen(rng, (5, 12, 18), make_groups)
    whole, share, part, part_mean = chosen(rng, (30, 14, 12, 11), make_class)
    equal = F(a + b, 2)
    weighted = F(size * a + 2 * size * b, 3 * size)
    unequal = ["One group contains %s pupils with mean score %d." % (count_word(size), a),
               "Another contains %s pupils with mean score %d."
               % (count_word(2 * size), b)]
    rest = whole * share - part * part_mean
    rest_mean = F(rest, whole - part)
    data = task("combine", [], n=size, a=a, b=b)
    return [
        question("combine",
                 ["Two groups each contain %s pupils." % count_word(size),
                  "Their mean scores are %d and %d." % (a, b),
                  "Find their combined mean."],
                 text(equal),
                 [maths("%d × %d + %d × %d = %d" % (size, a, size, b,
                                                    size * (a + b))),
                  maths("%d ÷ %d = %s" % (size * (a + b), 2 * size, text(equal)))],
                 data),
        question("combine", unequal + ["Find their combined mean."], text(weighted),
                 [maths("%d × %d + %d × %d = %d" % (size, a, 2 * size, b,
                                                    size * a + 2 * size * b)),
                  maths("%d ÷ %d = %s" % (size * a + 2 * size * b, 3 * size,
                                          text(weighted)))],
                 data),
        question("error",
                 unequal + ["A student says the combined mean is (%d + %d) ÷ 2 = %s."
                            % (a, b, text(equal)),
                            "Explain why this method works for two groups of "
                            "equal size but fails here."],
                 "The groups are not the same size. The mean of %d belongs to "
                 "twice as many pupils, so it counts twice: the combined mean is "
                 "%s, not %s." % (b, text(weighted), text(equal)),
                 [words("Return to the totals: each group's total is its size "
                        "times its mean.")],
                 data),
        question("combine",
                 ["A class of %d has a mean score of %d." % (whole, share),
                  "%s pupils have a mean score of %d." % (count_title(part), part_mean),
                  "Find the mean score of the other %s pupils."
                  % count_word(whole - part)],
                 text(rest_mean),
                 [maths("%d × %d = %d" % (whole, share, whole * share)),
                  maths("%d × %d = %d" % (part, part_mean, part * part_mean)),
                  maths("%d - %d = %d" % (whole * share, part * part_mean, rest)),
                  maths("%d ÷ %d = %s" % (rest, whole - part, text(rest_mean)))],
                 task("combine_rest", [], N=whole, M=share, p=part, a=part_mean)),
    ]
# ---- G. Frequency tables and estimates -------------------------------------

SET_A_SCORES = (2, 2, 2, 3, 3, 5, 5, 5)

# Grouped contexts: (heading, letter, unit, plural noun).
GROUPED_CONTEXTS = (
    ("Time", "t", "minutes", "times"),
    ("Mass", "m", "kg", "masses"),
    ("Height", "h", "cm", "heights"),
)


def terminating(value):
    """True when the exact value has a finite decimal (denominator 2^a 5^b)."""
    d = F(value).denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


def make_scores(rng):
    values = sorted(rng.sample(range(1, 10), 3))
    counts = [rng.randint(1, 4) for _ in values]
    need(len(set(counts)) > 1)
    data = tuple(v for v, c in zip(values, counts) for _ in range(c))
    need(terminating(model.mean(data)))
    return data


def scores(seed):
    """The raw scores stages 20 and 21 share, drawn once per seed."""
    if seed == 0:
        return SET_A_SCORES
    rng = Random("averages.scores.%d" % seed)
    for _ in range(4000):
        try:
            return make_scores(rng)
        except ValueError:
            continue
    raise ValueError("No scores for seed %d" % seed)


def table(rows, header_row=False, header_column=False):
    """A public table figure; empty strings are cells for the student."""
    return {"kind": "averages_table",
            "rows": [[c if isinstance(c, str) else text(c) for c in row]
                     for row in rows],
            "header_row": header_row, "header_column": header_column}


def across(name, pairs, blank=False):
    """Values along the top, frequencies underneath."""
    return table([[name] + [v for v, _ in pairs],
                  ["Frequency"] + ["" if blank else f for _, f in pairs]],
                 header_column=True)


def class_text(low, high, letter):
    return "%s ≤ %s < %s" % (text(low), letter, text(high))


def grouped_table(classes, context):
    heading, letter, unit, _ = context
    return table([["%s %s (%s)" % (heading, letter, unit), "Frequency"]]
                 + [[class_text(lo, hi, letter), f] for lo, hi, f in classes],
                 header_row=True)


def grouped_picture(classes, study, shared=False, attached=None):
    figure = {"kind": "averages_towers", "study": study,
              "classes": [[lo, hi, f] for lo, hi, f in classes]}
    if attached is not None:
        figure["table"] = attached
    if shared:
        figure["shared"] = True
    return figure


def value_at(pairs, position):
    for value, first, last in model.table_positions(pairs):
        if first <= position <= last:
            return value
    raise ValueError("Position outside the table")


def make_goals(rng):
    top = rng.choice((3, 4))
    counts = [rng.randint(1, 5)] + [rng.randint(0, 6) for _ in range(top)]
    need(10 <= sum(counts) <= 20)
    pairs = tuple(zip(range(top + 1), counts))
    need(terminating(model.table_mean(pairs)))
    return pairs


def make_listing(rng):
    start = rng.randint(1, 3)
    counts = [rng.randint(1, 3) for _ in range(4)]
    need(sum(counts) % 2 == 1)
    return tuple(zip(range(start, start + 4), counts))


def make_crossing(rng):
    """Even count; the two middle positions hold different values."""
    start = rng.randint(1, 4)
    pairs = tuple((start + 2 * i, rng.randint(1, 5)) for i in range(4))
    size = model.table_count(pairs)
    need(size % 2 == 0 and 8 <= size <= 14)
    need(value_at(pairs, size // 2) != value_at(pairs, size // 2 + 1))
    return pairs


def make_within(rng):
    """Even count; both middle positions in one value; one mode. Sometimes a
    zero-frequency value sits at the top, to be ignored for the range."""
    start = rng.randint(1, 5)
    pairs = tuple((start + 2 * i, rng.randint(1, 9)) for i in range(4))
    size = model.table_count(pairs)
    need(size % 2 == 0 and 14 <= size <= 26)
    need(value_at(pairs, size // 2) == value_at(pairs, size // 2 + 1))
    need(len(model.table_modes(pairs)) == 1)
    if rng.random() < 1 / 3:
        pairs = pairs + ((start + 8, 0),)
    return pairs


def make_grouped(rng, avoid=None):
    context = rng.choice([c for c in GROUPED_CONTEXTS if c is not avoid])
    width = rng.choice((5, 10, 20))
    start = rng.choice((0, width, 2 * width))
    size = 3 if avoid is None else rng.choice((3, 4))
    classes = tuple((start + i * width, start + (i + 1) * width,
                     rng.randint(1, 6)) for i in range(size))
    need(terminating(model.grouped_estimate(classes)))
    return context, classes


def span_steps(pairs):
    steps = []
    for value, first, last in model.table_positions(pairs):
        where = ("position %d" % first if first == last
                 else "positions %d-%d" % (first, last))
        steps.append(words("%s occupies %s." % (text(value), where)))
    return steps


def middle_words(pairs):
    size = model.table_count(pairs)
    places = model.middle_positions(size)
    if len(places) == 1:
        return words("There are %d observations, so the middle is position %d."
                     % (size, places[0]))
    return words("There are %d observations, so the middle positions are %d "
                 "and %d." % (size, places[0], places[1]))


def s20_frequency(rng, link):
    data = link["scores"]
    pairs = list(model.frequencies(data).items())
    distinct = [v for v, _ in pairs]
    size = len(data)
    figure = towers(data, "I1", shared=True)
    line = "Scores: " + listed(data)
    return [
        question("frequency_table", [line, "How many observations are there?"],
                 size, [words("Count every score, including repeats: %d." % size)],
                 task("count", data), figure),
        question("frequency_table", [line, "Complete the frequency table."],
                 "Frequencies %s (for scores %s)."
                 % (listed([f for _, f in pairs]), listed(distinct)),
                 [words("Count how many times each score appears.")],
                 task("tabulate", data), across("Score", pairs, blank=True),
                 worked=across("Score", pairs)),
        question("frequency_table", [line, "Which score or scores are most frequent?"],
                 mode_text(data), mode_steps(data), task("mode", data), figure),
        question("error",
                 [line,
                  "A student adds the score column of the frequency table and "
                  "gets %s." % text(sum(distinct)),
                  "Explain why this does not give the total of the %s scores."
                  % count_word(size)],
                 "Each different score has been counted only once, but some "
                 "scores occur more than once. Each must be counted as often as "
                 "it occurs: the total is %s." % text(model.total(data)),
                 [total_step(data)], task("column_sum", data), figure),
    ]


def s21_table_mean(rng, link):
    data = link["scores"]
    pairs = list(model.frequencies(data).items())
    products = [v * f for v, f in pairs]
    total = sum(products)
    size = len(data)
    share = model.mean(data)
    goals = chosen(rng, ((0, 2), (1, 3), (2, 4), (3, 1)), make_goals)
    goal_total = model.table_total(goals)
    goal_count = model.table_count(goals)
    goal_mean = model.table_mean(goals)
    goal_table = across("Goals", goals)
    with_products = table([["Score", "Frequency", "Product"]]
                          + [[v, f, ""] for v, f in pairs], header_row=True)
    plain = table([["Score", "Frequency"]] + [[v, f] for v, f in pairs],
                  header_row=True)
    full = table([["Score", "Frequency", "Product"]]
                 + [[v, f, p] for (v, f), p in zip(pairs, products)]
                 + [["Total", size, total]], header_row=True)
    rows = len(goals)
    return [
        question("table_mean", ["Use the frequency table to complete the products."],
                 listed_and(products),
                 [words("Product = score × frequency.")]
                 + [maths("%s × %d = %s" % (text(v), f, text(v * f)))
                    for v, f in pairs],
                 task("products", data), with_products, worked=towers(data, "I2")),
        question("table_mean", ["Find the total and the mean."],
                 "Total %s. Mean %s ÷ %d = %s." % (text(total), text(total), size,
                                                   text(share)),
                 [maths("%s = %s" % (" + ".join(text(p) for p in products),
                                     text(total))),
                  maths("%s ÷ %d = %s" % (text(total), size, text(share)))],
                 task("table_mean", data), plain, worked=full),
        question("table_mean", ["Find the mean number of goals."],
                 "%s goals" % text(goal_mean),
                 [words("A score of 0 adds nothing to the total, but those games "
                        "still count."),
                  maths("%s = %s" % (" + ".join(text(v * f) for v, f in goals),
                                     text(goal_total))),
                  maths("%s ÷ %d = %s" % (text(goal_total), goal_count,
                                          text(goal_mean)))],
                 task("table_mean", []), goal_table),
        question("error",
                 ["A student divides the total number of goals by %s because "
                  "there are %s possible scores in the table."
                  % (count_word(rows), count_word(rows)),
                  "Explain and correct the method."],
                 "There are %d observations, not %d. Divide %s by %d: the mean "
                 "is %s goals." % (goal_count, rows, text(goal_total), goal_count,
                                   text(goal_mean)),
                 [words("The frequencies add up to the number of observations.")],
                 task("table_claim", []), goal_table),
    ]


def s22_table_median(rng):
    first = chosen(rng, ((1, 2), (2, 3), (3, 1), (4, 1)), make_listing)
    crossing = chosen(rng, ((2, 2), (4, 3), (6, 4), (8, 1)), make_crossing)
    within = chosen(rng, ((3, 4), (5, 7), (7, 6), (9, 3)), make_within)
    expanded = model.expand(first)
    size = len(expanded)
    cross_size = model.table_count(crossing)
    a = value_at(crossing, cross_size // 2)
    b = value_at(crossing, cross_size // 2 + 1)
    zero_note = ([words("A value with frequency 0 does not occur, so it cannot "
                        "be an extreme.")]
                 if any(f == 0 for _, f in within) else [])
    return [
        question("table_median",
                 ["Write out the observations represented by this table."],
                 listed(expanded),
                 [words("Write each value as many times as its frequency.")],
                 task("expand", []), across("Value", first)),
        question("table_median",
                 ["Find the median without writing the list again."],
                 "There are %d observations. The %s is %s."
                 % (size, ORDINALS[(size + 1) // 2], text(model.table_median(first))),
                 [middle_words(first)] + span_steps(first),
                 task("table_median", []), across("Value", first)),
        question("table_median", ["Find the median."],
                 text(model.table_median(crossing)),
                 [middle_words(crossing)] + span_steps(crossing)
                 + [maths("(%s + %s) ÷ 2 = %s" % (text(a), text(b),
                                                  text(model.table_median(crossing))))],
                 task("table_median", []), across("Value", crossing)),
        question("table_median", ["Find the mode, median and range."],
                 "Mode %s. Median %s. Range %s."
                 % (text(model.table_modes(within)[0]),
                    text(model.table_median(within)),
                    text(model.table_spread(within))),
                 [middle_words(within)] + span_steps(within) + zero_note,
                 task("table_summary", []), across("Value", within)),
    ]


def s23_grouped(rng):
    context, classes = chosen(
        rng, (GROUPED_CONTEXTS[0], ((0, 10, 2), (10, 20, 3), (20, 30, 2))),
        make_grouped)
    other, second = chosen(
        rng, (GROUPED_CONTEXTS[1], ((20, 30, 3), (30, 40, 5), (40, 50, 2))),
        partial(make_grouped, avoid=context))
    heading, letter, unit, plural = context
    shared = grouped_picture(classes, "J1", shared=True,
                             attached=grouped_table(classes, context))
    low, high, _ = classes[1]
    step = (high - low) // 5
    middles = [model.midpoint(lo, hi) for lo, hi, _ in classes]
    estimate = model.grouped_estimate(classes)
    size = sum(f for _, _, f in classes)
    weighted = sum(f * model.midpoint(lo, hi) for lo, hi, f in classes)
    other_estimate = model.grouped_estimate(second)
    return [
        question("grouped",
                 ["Can we work out the exact %s from the table?" % plural,
                  "Give two different possible %s in the middle class." % plural],
                 "No. For example, %s and %s %s." % (text(low + step),
                                                    text(high - step), unit),
                 [words("Any value with %s is possible."
                        % class_text(low, high, letter))],
                 task("possible", []), shared),
        question("grouped", ["Find the midpoint of each class."],
                 "%s %s" % (listed_and(middles), unit),
                 [maths("(%s + %s) ÷ 2 = %s" % (text(lo), text(hi),
                                                text(model.midpoint(lo, hi))))
                  for lo, hi, _ in classes],
                 task("midpoints", []), shared),
        question("grouped",
                 ["Use the midpoints to estimate the mean %s." % heading.lower(),
                  "Explain why your answer is only an estimate."],
                 "%s %s. The exact values are unknown, so each one has been "
                 "represented by its class midpoint." % (text(estimate), unit),
                 [maths("%s = %s" % (" + ".join("%d × %s" % (f, text(model.midpoint(lo, hi)))
                                                for lo, hi, f in classes),
                                     text(weighted))),
                  maths("%s ÷ %d = %s" % (text(weighted), size, text(estimate)))],
                 task("estimate", []), shared,
                 worked=grouped_picture(classes, "J2")),
        question("grouped", ["Estimate the mean %s." % other[0].lower()],
                 "%s %s" % (text(other_estimate), other[2]),
                 [words("Use each class midpoint, multiply by its frequency, add, "
                        "then divide by the total frequency.")],
                 task("estimate", []), grouped_table(second, other)),
    ]
# ---- H. Comparing distributions --------------------------------------------

COMPARE_CONTEXTS = (
    {"intro": "Two groups complete the same sprint.", "measure": "time",
     "unit": " s", "lower": True, "which": "Which group was generally faster?",
     "better": "was generally faster", "consistent": "recorded more consistent times",
     "people": "runners", "centre": (10, 20), "spread": (1, 8)},
    {"intro": "Two groups take the same test.", "measure": "mark",
     "unit": " marks", "lower": False, "which": "Which group generally scored higher?",
     "better": "generally scored higher", "consistent": "had more consistent marks",
     "people": "students", "centre": (30, 80), "spread": (5, 30)},
    {"intro": "Two groups take part in a long jump.", "measure": "distance",
     "unit": " cm", "lower": False, "which": "Which group generally jumped further?",
     "better": "generally jumped further", "consistent": "had more consistent jumps",
     "people": "jumpers", "centre": (150, 300), "spread": (10, 60)},
)

# Stage 25 Q2: (what is filled, measure, unit, median range).
MACHINES = (("bags", "mass", "g", (495, 510)),
            ("bottles", "volume", "ml", (745, 760)))


def other_group(name, names=("A", "B")):
    return names[1] if name == names[0] else names[0]


def make_summary(rng):
    context = rng.choice(COMPARE_CONTEXTS)
    a = rng.randint(*context["centre"])
    b = a + rng.choice((-1, 1)) * rng.randint(2, 6)
    need(context["centre"][0] <= b <= context["centre"][1])
    spread_a, spread_b = rng.sample(range(context["spread"][0],
                                          context["spread"][1] + 1), 2)
    return context, (a, spread_a), (b, spread_b)


def make_teams(rng):
    red, blue = rng.sample(range(10, 31), 2)
    red_range, blue_range = rng.sample(range(3, 15), 2)
    return (red, red_range), (blue, blue_range)


def make_machines(rng):
    machine = rng.choice(MACHINES)
    first, second = rng.sample(range(2, 12), 2)
    return machine, rng.randint(*machine[3]), first, second


def make_lists(rng):
    """Two lists of five times. About a third of the time the faster group is
    entirely faster (the claim is true); otherwise the lists overlap."""
    if rng.random() < 0.3:
        fast = sorted(rng.sample(range(8, 16), 5))
        slow = sorted(rng.sample(range(fast[-1] + 1, 27), 5))
        pair = [fast, slow]
        rng.shuffle(pair)
        a, b = pair
    else:
        a = sorted(rng.sample(range(8, 26), 5))
        b = sorted(rng.sample(range(8, 26), 5))
        fast, slow = (a, b) if a[2] < b[2] else (b, a)
        need(min(slow) < max(fast))
    need(a[2] != b[2] and a[-1] - a[0] != b[-1] - b[0])
    return tuple(a), tuple(b)


def s24_compare(rng):
    context, (median_a, range_a), (median_b, range_b) = chosen(
        rng, (COMPARE_CONTEXTS[0], (12, 4), (15, 2)), make_summary)
    unit = context["unit"]
    medians = {"A": median_a, "B": median_b}
    ranges = {"A": range_a, "B": range_b}
    better = "A" if (median_a < median_b) == context["lower"] else "B"
    worse = other_group(better)
    steady = "A" if range_a < range_b else "B"
    figure = table([["", "Median %s" % context["measure"], "Range"],
                    ["Group A", "%d%s" % (median_a, unit), "%d%s" % (range_a, unit)],
                    ["Group B", "%d%s" % (median_b, unit), "%d%s" % (range_b, unit)]],
                   header_row=True)
    figure["shared"] = True
    gap = abs(median_a - median_b)
    smaller = medians[better] < medians[worse]
    data = task("summary", [])
    return [
        question("compare", [context["intro"], context["which"]],
                 "Group %s." % better,
                 [words("Compare the medians: %d%s and %d%s."
                        % (median_a, unit, median_b, unit))], data, figure),
        question("compare",
                 [context["intro"], "Complete the comparison:",
                  "Group %s %s because ..." % (better, context["better"])],
                 "its median %s was %d%s compared with %d%s for Group %s."
                 % (context["measure"], medians[better], unit, medians[worse], unit,
                    worse),
                 [words("Make a comparison. Back it up with data.")], data, figure),
        question("compare",
                 [context["intro"],
                  "Which group %s? Support the comparison with data."
                  % context["consistent"]],
                 "Group %s was more consistent because its range was %d%s compared "
                 "with %d%s for Group %s." % (steady, ranges[steady], unit,
                                             ranges[other_group(steady)], unit,
                                             other_group(steady)),
                 [words("A smaller range means the results were closer together.")],
                 data, figure),
        question("compare",
                 [context["intro"],
                  'A student writes, "Group %s has a %s median."'
                  % (better, "smaller" if smaller else "larger"),
                  "Improve this into a comparison about the %s, supported by "
                  "numerical evidence." % context["people"]],
                 "Group %s %s because its median %s was %d%s %s (%d%s compared "
                 "with %d%s)." % (better, context["better"], context["measure"], gap,
                                  unit, "lower" if smaller else "higher",
                                  medians[better], unit, medians[worse], unit),
                 [words("Say what the numbers mean for the %s, then give the "
                        "numbers." % context["people"])], data, figure),
    ]


def s25_compare(rng):
    (red, red_range), (blue, blue_range) = chosen(rng, ((18, 9), (15, 4)),
                                                  make_teams)
    machine, centre, spread_a, spread_b = chosen(rng, (MACHINES[0], 502, 8, 3),
                                                 make_machines)
    list_a, list_b = chosen(rng, ((10, 11, 12, 13, 14), (9, 12, 14, 16, 19)),
                            make_lists)
    means = {"Red": red, "Blue": blue}
    ranges = {"Red": red_range, "Blue": blue_range}
    lead = "Red" if red > blue else "Blue"
    steady = "Red" if red_range < blue_range else "Blue"
    team_text = ("%s scored higher on average because its mean was %d compared "
                 "with %d. %s was %smore consistent because its range was %d "
                 "compared with %d."
                 % (lead, means[lead], means[other_group(lead, ("Red", "Blue"))],
                    steady, "also " if steady == lead else "", ranges[steady],
                    ranges[other_group(steady, ("Red", "Blue"))]))
    things, measure, unit, _ = machine
    tighter = "A" if spread_a < spread_b else "B"
    looser = other_group(tighter)
    spreads = {"A": spread_a, "B": spread_b}
    lists = {"A": list_a, "B": list_b}
    medians = {k: model.median(v) for k, v in lists.items()}
    spans = {k: model.spread(v) for k, v in lists.items()}
    fast = "A" if medians["A"] < medians["B"] else "B"
    slow = other_group(fast)
    consistent = "A" if spans["A"] < spans["B"] else "B"
    list_text = ("%s is generally faster, median %s s compared with %s s. %s is "
                 "%smore consistent by range, %s s compared with %s s."
                 % (fast, text(medians[fast]), text(medians[slow]), consistent,
                    "also " if consistent == fast else "", text(spans[consistent]),
                    text(spans[other_group(consistent)])))
    if max(lists[fast]) < min(lists[slow]):
        verdict = ("True. The slowest person in %s took %d seconds, faster than "
                   "the fastest person in %s at %d seconds."
                   % (fast, max(lists[fast]), slow, min(lists[slow])))
    elif min(lists[slow]) < min(lists[fast]):
        verdict = ("False. A person in %s finished in %d seconds, faster than "
                   "even the fastest person in %s." % (slow, min(lists[slow]), fast))
    else:
        verdict = ("False. A person in %s finished in %d seconds, faster than a "
                   "person in %s who took %d seconds."
                   % (slow, min(lists[slow]), fast, max(lists[fast])))
    given = ["Compare the completion times in seconds.",
             "A: " + listed(list_a), "B: " + listed(list_b)]
    return [
        question("compare", ["Two teams take the same test.", "Make two comparisons."],
                 team_text, [words("One comparison of the average, one of the "
                                   "spread, each backed up with data.")],
                 task("teams", []),
                 table([["", "Mean mark", "Range"], ["Red", red, red_range],
                        ["Blue", blue, blue_range]], header_row=True)),
        question("compare",
                 ["Two machines fill %s." % things,
                  "Compare the typical %s and the consistency." % measure],
                 "Both have the same median %s of %d %s. Machine %s is more "
                 "consistent by range, %d %s compared with %d %s."
                 % (measure, centre, unit, tighter, spreads[tighter], unit,
                    spreads[looser], unit),
                 [words("Equal medians: the difference is in the spread.")],
                 task("machines", []),
                 table([["", "Median %s" % measure, "Range"],
                        ["Machine A", "%d %s" % (centre, unit), "%d %s" % (spread_a, unit)],
                        ["Machine B", "%d %s" % (centre, unit), "%d %s" % (spread_b, unit)]],
                       header_row=True)),
        question("compare", given, list_text,
                 median_steps(list_a) + median_steps(list_b),
                 task("lists", [])),
        question("error",
                 given[1:] + ["A student concludes that every person in %s was "
                              "faster than every person in %s." % (fast, slow),
                              "Use the data to assess this claim."],
                 verdict,
                 [words("Compare the slowest time in %s with the fastest time in %s."
                        % (fast, slow))],
                 task("lists_claim", [])),
    ]


# ---- I. Reconstruction and reasoning ---------------------------------------

BLANK = "□"


def template_text(template):
    return ", ".join(BLANK if v is None else text(v) for v in template)


def clue_text(clues):
    parts = ["the %s is %s" % (name, text(value)) for name, value in clues]
    sentence = parts[0] if len(parts) == 1 else (", ".join(parts[:-1])
                                                 + " and " + parts[-1])
    return sentence[0].upper() + sentence[1:] + "."


def with_blanks(values, places):
    return tuple(None if i in places else v for i, v in enumerate(values))


def make_median_blank(rng):
    return tuple(sorted(rng.sample(range(1, 21), 5)))


def make_range_blank(rng):
    return tuple(sorted(rng.sample(range(2, 21), 5))), rng.choice((0, 4))


def make_mode_blank(rng):
    base = sorted(rng.sample(range(1, 21), 4))
    mode = rng.choice(base)
    values = tuple(sorted(base + [mode]))
    place = rng.choice([i for i, v in enumerate(values) if v == mode])
    template = with_blanks(values, {place})
    need(model.completions(template, 30, mode=mode) == (values,))
    need(len(model.completions(template, 30)) > 1)
    return values, place


def make_mean_blank(rng):
    values = tuple(sorted(rng.sample(range(1, 21), 5)))
    need(sum(values) % 5 == 0)
    place = rng.randrange(5)
    need(len(model.completions(with_blanks(values, {place}), 30)) > 1)
    return values, place


def make_pair_clue(rng, open_too=False):
    """[a, ?, m, ?, e]: the mode m is the centre and one blank; the mean fixes
    the other. open_too also needs several completions without the mode."""
    mode = rng.randint(4, 12)
    low = rng.randint(1, mode - 1)
    high = rng.randint(mode + 2, mode + 10)
    if rng.random() < 0.5:
        values = (low, mode, mode, rng.randint(mode + 1, high - 1), high)
    else:
        values = (low, rng.randint(low + 1, mode - 1) if mode - low > 1 else 0,
                  mode, mode, high)
        need(values[1] > low)
    need(sum(values) % 5 == 0)
    template = with_blanks(values, {1, 3})
    share = sum(values) // 5
    need(model.completions(template, high, mean=share, mode=mode) == (values,))
    if open_too:
        need(len(model.completions(template, high, mean=share)) >= 2)
    return values


def make_three(rng):
    """[a, ?, m, ?, e]-style with three blanks: the centre is median and mode."""
    centre = rng.randint(4, 12)
    low = rng.randint(1, centre - 1)
    high = rng.randint(centre + 3, centre + 10)
    if rng.random() < 0.5:
        values = (low, centre, centre, rng.randint(centre + 1, high - 1), high)
    else:
        values = (low, rng.randint(low, centre - 1), centre, centre, high)
        need(values[1] != low)
    need(sum(values) % 5 == 0)
    template = with_blanks(values, {1, 2, 3})
    need(model.completions(template, high, mean=sum(values) // 5,
                           median=centre, mode=centre) == (values,))
    return values


def make_impossible(rng):
    """Median c, range R and mean M force extremes that are half numbers."""
    centre = rng.randint(5, 12)
    a = rng.randint(2, centre - 1)
    b = rng.randint(centre + 1, centre + 6)
    twice = rng.choice(range(1, 2 * a, 2))        # 2x, an odd number
    spread = rng.randint(-(-(2 * b - twice) // 2), -(-(2 * b - twice) // 2) + 8)
    total = twice + spread + a + b + centre       # 2x + R + known entries
    need(total % 5 == 0)
    share = total // 5
    template = (None, a, None, b, None)
    need(model.completions(template, 60, mean=share, median=centre,
                           spread=spread) == ())
    return a, centre, b, spread, share, F(twice, 2)


def make_six(rng):
    values = tuple(sorted(rng.randint(1, 16) for _ in range(6)))
    found = model.modes(values)
    need(len(found) == 1 and values.count(found[0]) == 2)
    need((values[2] + values[3]) % 2 == 0 and sum(values) % 6 == 0)
    need(values[0] < values[1] and values[4] < values[5])
    template = with_blanks(values, {1, 2, 3, 4})
    need(model.completions(template, values[5], mean=sum(values) // 6,
                           median=(values[2] + values[3]) // 2,
                           mode=found[0]) == (values,))
    return values


def make_bound(rng):
    """Median M and mean N: impossible when 1 + 1 + 3M > 5N."""
    centre = rng.randint(4, 12)
    smallest = 2 + 3 * centre
    if rng.random() < 0.5:
        share = rng.randint(max(1, centre // 3), (smallest - 1) // 5)
        need(5 * share < smallest)
    else:
        share = rng.randint(-(-smallest // 5), -(-smallest // 5) + 4)
    need(share != centre)
    return centre, share


def s26_backwards(rng):
    first = chosen(rng, (2, 5, 7, 9, 12), make_median_blank)
    second, end = chosen(rng, ((3, 5, 7, 8, 14), 4), make_range_blank)
    third, place = chosen(rng, ((2, 4, 4, 9, 12), 2), make_mode_blank)
    fourth, gap = chosen(rng, ((3, 5, 8, 11, 13), 2), make_mean_blank)
    spread = model.spread(second)
    share = sum(fourth) // 5
    known = sum(fourth) - fourth[gap]
    if end == 4:
        range_step = maths("%d + %d = %d" % (second[0], spread, second[4]))
    else:
        range_step = maths("%d - %d = %d" % (second[4], spread, second[0]))
    mode = third[place]
    return [
        question("reverse",
                 [template_text(with_blanks(first, {2})),
                  "The median is %d." % first[2], "Find the missing number."],
                 first[2],
                 [words("The median is the middle entry, so the missing number is "
                        "%d." % first[2])],
                 task("reverse", [])),
        question("reverse",
                 [template_text(with_blanks(second, {end})),
                  "The range is %d." % spread, "Find the missing number."],
                 second[end],
                 [words("The range is largest minus smallest."), range_step],
                 task("reverse", [])),
        question("reverse",
                 [template_text(with_blanks(third, {place})),
                  "The unique mode is %d." % mode, "Find the missing number."],
                 mode,
                 [words("For %d to be the only mode it must appear twice, so the "
                        "missing number is %d." % (mode, mode))],
                 task("reverse", [])),
        question("reverse",
                 [template_text(with_blanks(fourth, {gap})),
                  "The mean is %d." % share, "Find the missing number."],
                 fourth[gap],
                 [maths("5 × %d = %d" % (share, 5 * share)),
                  maths("%d - %d = %d" % (5 * share, known, fourth[gap]))],
                 task("reverse", [])),
    ]


def s27_clues(rng):
    pair = chosen(rng, (2, 6, 6, 9, 12), make_pair_clue)
    three = chosen(rng, (2, 6, 6, 8, 13), make_three)
    a, centre, b, spread, share, low = chosen(
        rng, (4, 7, 9, 10, 7, F(5, 2)), make_impossible)
    six = chosen(rng, (2, 5, 5, 9, 13, 14), make_six)

    pair_total = sum(pair)
    pair_missing = pair[1] + pair[3]
    pair_mode = pair[2]
    three_total = sum(three)
    three_rest = three[1] + three[3]
    six_total = sum(six)
    six_middle = six[2] + six[3]
    six_outer = six[1] + six[4]
    extremes = 5 * share - (a + centre + b)
    six_mode = model.modes(six)[0]
    return [
        question("clues",
                 [template_text(with_blanks(pair, {1, 3})),
                  clue_text((("mode", pair_mode), ("mean", pair_total // 5))),
                  "Find both missing numbers."],
                 "The total is %d, so the missing pair totals %d. One must be %d "
                 "for the mode, so the other is %d. Completed list: %s."
                 % (pair_total, pair_missing, pair_mode, pair_missing - pair_mode,
                    listed(pair)),
                 [maths("5 × %d = %d" % (pair_total // 5, pair_total))],
                 task("clues", [])),
        question("clues",
                 [template_text(with_blanks(three, {1, 2, 3})),
                  clue_text((("median", three[2]), ("mode", three[2]),
                             ("mean", three_total // 5))),
                  "Find all three missing numbers."],
                 "The middle entry is the median, %d. The total is %d, so the other "
                 "two missing entries total %d. One is %d for the mode, leaving %d. "
                 "Completed list: %s." % (three[2], three_total, three_rest,
                                          three[2], three_rest - three[2],
                                          listed(three)),
                 [maths("5 × %d = %d" % (three_total // 5, three_total))],
                 task("clues", [])),
        question("clues",
                 [template_text((None, a, None, b, None)),
                  clue_text((("median", centre), ("range", spread), ("mean", share))),
                  "Can the missing numbers be positive integers? Explain your answer."],
                 "No. The centre is %d. The extremes total %d - %d = %d and differ by "
                 "%d. This gives %s and %s, which are not whole numbers, so no such "
                 "list of positive integers exists."
                 % (centre, 5 * share, a + centre + b, extremes, spread, text(low),
                    text(low + spread)),
                 [words("Two numbers with total %d and difference %d: the smaller "
                        "is (%d - %d) ÷ 2." % (extremes, spread, extremes, spread))],
                 task("clues", [])),
        question("clues",
                 [template_text(with_blanks(six, {1, 2, 3, 4})),
                  clue_text((("median", six_middle // 2), ("mode", six_mode),
                             ("mean", six_total // 6))),
                  "Find all four missing numbers."],
                 "The total is %d and the middle pair totals %d, so the second and "
                 "fifth entries total %d. Only one choice keeps the list in order "
                 "with the single mode %d. Completed list: %s."
                 % (six_total, six_middle, six_outer, six_mode, listed(six)),
                 [maths("6 × %d = %d" % (six_total // 6, six_total)),
                  words("Try the possible pairs and check the mode each time.")],
                 task("clues", [])),
    ]


def s28_enough(rng):
    values = chosen(rng, (2, 6, 6, 9, 12), partial(make_pair_clue, open_too=True))
    centre_value = chosen(rng, 5, lambda r: r.randint(5, 12))
    centre, share = chosen(rng, (8, 5), make_bound)
    template = with_blanks(values, {1, 3})
    mean_value = sum(values) // 5
    found = model.completions(template, values[4], mean=mean_value)
    pair = values[1] + values[3]
    firsts = [row[1] for row in found]
    only_two = len(found) == 2
    opening = ("The positive integers %s are in ascending order and have mean %d. "
               "Numbers can repeat."
               % (template_text(template), mean_value))
    narrow = (centre_value - 2, centre_value - 1, centre_value, centre_value + 1,
              centre_value + 2)
    wide = (centre_value - 4, centre_value - 1, centre_value, centre_value + 1,
            centre_value + 4)
    smallest = 2 + 3 * centre
    if smallest > 5 * share:
        bound = ("No. The last three values are at least %d. The first two are at "
                 "least 1. The smallest possible total is 1 + 1 + %d + %d + %d = %d, "
                 "but a mean of %d needs a total of %d."
                 % (centre, centre, centre, centre, smallest, share, 5 * share))
    else:
        last = 5 * share - 2 - 2 * centre
        bound = ("Yes. For example, 1, 1, %d, %d, %d has median %d and mean %d."
                 % (centre, centre, last, centre, share))
    return [
        question("enough", [opening, "Find two different possible completed lists."],
                 "%s%s and %s. Both total %d. %s"
                 % ("" if only_two else "For example, ", listed(found[0]),
                    listed(found[1]), 5 * mean_value,
                    "These are the only two lists." if only_two
                    else "Other answers are possible."),
                 [words("The missing pair totals %d. To keep the order, the first "
                        "missing number can only be from %d to %d."
                        % (pair, min(firsts), max(firsts)))],
                 task("enough", [])),
        question("enough",
                 [opening, "Add the condition that the unique mode is %d. Is the "
                  "list now determined?" % values[2]],
                 "Yes. The missing pair totals %d. One must be %d, so the other is "
                 "%d. Completed list: %s."
                 % (values[1] + values[3], values[2], values[1] + values[3] - values[2],
                    listed(values)),
                 [words("The mode removes every choice except one.")],
                 task("enough", [])),
        question("enough",
                 ["Construct two different sets of five positive integers with the "
                  "same mean and median but different ranges."],
                 "For example, %s (mean %d, median %d, range 4) and %s (mean %d, "
                 "median %d, range 8). Accept any valid construction."
                 % (listed(narrow), centre_value, centre_value, listed(wide),
                    centre_value, centre_value),
                 [words("Keep the total and the middle value; move the ends apart "
                        "by the same amount.")],
                 task("enough", [])),
        question("enough",
                 ["Five positive integers are written in ascending order.",
                  "Their median is %d and their mean is %d." % (centre, share),
                  "Can this happen? Explain."],
                 bound,
                 [words("Find the smallest total the median allows.")],
                 task("enough", [])),
    ]
# ---- Public teaching stages ---------------------------------------------

BUILDERS = (
    s01_towers, s02_order, s03_find,
    s04_mode, s05_median_odd, s06_median_even, s07_range,
    s08_move, s09_share, s10_independent,
    s11_measures, s12_outlier, s13_choose,
    s14_total, s15_relationship, s16_missing,
    s17_change, s18_two_means, s19_combine,
    s20_frequency, s21_table_mean, s22_table_median, s23_grouped,
    s24_compare, s25_compare,
    s26_backwards, s27_clues, s28_enough,
)

# Builders that take the per-seed link (reference collection and scores).
LINKED = (s01_towers, s02_order, s04_mode, s05_median_odd, s07_range, s08_move,
          s11_measures, s14_total, s20_frequency, s21_table_mean)

signature = ladder_kit.signature


def sections(seed):
    link = dict(reference(seed))
    link["scores"] = scores(seed)
    builders = [partial(b, link=link) if b in LINKED else b for b in BUILDERS]
    yield from ladder_kit.vary(
        "averages", builders, plan.STAGES, seed, plan.expected_form,
        stage_numbers=range(1, len(BUILDERS) + 1),
        retry=(ValueError, ZeroDivisionError))