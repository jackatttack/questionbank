"""Shared pieces for the Statistics ladders: questions, charts and case data.

Role: contracts, generate · Part of: questionbank/statistics · Pure

Every builder takes rng. None gives the authored Set A; a Random gives a
fresh set, as in Probability (probability_work holds pick, chosen and need).
Counts are whole numbers and every other value is an exact Fraction. Drawing
data is turned into floats only when it goes into a figure.

Figures are public drawing data with kind "statistics" and a study name:

    chart      axes, with any of bars, lines, dots and guides. A chart with
               axes only is a blank for the student
    cards      values in boxes, in the order given, with optional names
    dots       one dot for each observation above its value
    pictogram  rows of symbols, a fraction of one shown as part of a symbol
    table      rows of text; the first row is headings, "" is an empty box and
               "tally 7" prints seven tally marks
    stem       a stem and leaf diagram. "left" makes it back to back, and
               "blank" leaves only the stems for the student
    boxes      box plots on one shared scale. A row is [name, five values,
               look]; no values leaves an empty row to draw in. "show" names
               the parts of an unfinished plot: ends, box, median, whiskers.
               An x axis with "only" prints just those numbers
    pies       one or more pie charts. A sector is [name, degrees, note], in
               order clockwise from the top. No sectors is a blank circle with
               one radius, and "true" prints a radius of 35 mm to measure
    tiles      rectangles [name, width, height] made from equal square tiles
    numbered   1 to "count" in rows of ten, such as houses on a list, with any
               "chosen" numbers marked
    given      a line or two of facts that the whole stage shares
    panels     small charts side by side, each with a "title"
    set        several of these, one under another

A figure marked "above" is printed once over the stage. "with" holds facts a
question also needs when it is printed on its own.

A chart's x axis has "labels" for categories, or low, high, step and minor for
a scale. Its y axis always has a scale. Bars are [slot, place, places, bottom,
top, look], so two series share a slot side by side and a stack shares a place.
A line of points can have "mark" "cross". A histogram has "blocks" [left,
right, height, look] on an x axis with a scale.
Looks are "a" (green), "b" (orange) and "c" (pale).
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from random import Random

from .expanding_questions import words
from .standard_form_model import full


WORDS = ("no", "one", "two", "three", "four", "five", "six", "seven", "eight",
         "nine", "ten", "eleven", "twelve")


# ---- Questions -------------------------------------------------------

def asker(plan):
    """A question builder for one ladder's plan."""

    def question(code, prompt, result, steps=(), figure=None, worked=None):
        lines = [prompt] if isinstance(prompt, str) else list(prompt)
        item = {
            "form": plan.form_id(code),
            "version": plan.VERSION,
            "expression": lines[-1],
            "prompt": lines,
            "result": str(result),
            "teaching_steps": [words(step) for step in steps],
        }
        if figure is not None:
            item["figure"] = figure
        if worked is not None:
            item["explanation_figure"] = worked
        return item
    return question


# ---- Numbers as text -------------------------------------------------

def num(value):
    """An exact decimal with a proper minus sign."""
    return full(value)


def listed(values):
    return ", ".join(num(v) for v in values)


def joined(items):
    """a, b and c."""
    items = [str(i) for i in items]
    return items[0] if len(items) == 1 else "%s and %s" % (
        ", ".join(items[:-1]), items[-1])


def ratio(top, bottom):
    """A fraction as printed: 6/20 stays 6/20."""
    return "%d/%d" % (top, bottom)


def simplest(top, bottom):
    value = F(top, bottom)
    return "%d/%d" % (value.numerator, value.denominator)


def percent(top, bottom):
    return num(F(100 * top, bottom)) + "%"


def finite(value, places=2):
    """Whether a value ends within some decimal places."""
    return (F(value) * 10 ** places).denominator == 1


def rounded(value, places):
    """Rounded half up, as taught."""
    size = 10 ** places
    return F((F(value) * size * 2 + 1) // 2, size)


def median(values):
    values = sorted(values)
    middle = len(values) // 2
    return F(values[middle]) if len(values) % 2 else (
        F(values[middle - 1]) + F(values[middle])) / 2


def halves(values):
    """The lower and upper halves of a list, without a lone middle value."""
    values, size = sorted(values), len(values) // 2
    return values[:size], values[-size:]


def five_numbers(values):
    """Smallest, lower quartile, median, upper quartile, largest."""
    lower, upper = halves(values)
    return (F(min(values)), median(lower), median(values), median(upper),
            F(max(values)))


def ordinal(n):
    ending = "th" if 10 <= n % 100 <= 20 else {
        1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return "%d%s" % (n, ending)


# ---- Classes ---------------------------------------------------------

def between(low, high, letter):
    """One class, closed at the lower end: 4 ≤ t < 8."""
    return "%s ≤ %s < %s" % (num(low), letter, num(high))


def classes(edges, letter):
    return [between(a, b, letter) for a, b in zip(edges, edges[1:])]


def grouped(values, edges):
    """How many values are in each class [low, high)."""
    return [sum(a <= v < b for v in values)
            for a, b in zip(edges, edges[1:])]


def middles(edges):
    return [F(a + b, 2) for a, b in zip(edges, edges[1:])]


# ---- Figures ---------------------------------------------------------

def picture(study, **data):
    figure = {"kind": "statistics", "study": study}
    figure.update(data)
    return figure


def above(figure):
    return dict(figure, above=True)


def on_card(figure, *lines):
    """The panel to use on a preview card, where a question needs only part of
    the one over the page."""
    return dict(figure, card=given(*lines))


def beside(figure, *facts):
    """A question's own figure, with facts to repeat when it stands alone."""
    return dict(figure, **{"with": list(facts)})


def together(*parts):
    return picture("set", parts=list(parts))


def table(rows):
    return picture("table", rows=[[str(c) for c in row] for row in rows])


def given(*lines):
    return picture("given", lines=list(lines))


def cards(values, names=None, columns=None):
    figure = picture("cards", values=[str(v) for v in values])
    if names:
        figure["names"] = list(names)
    if columns:
        figure["columns"] = columns
    return figure


def categories(labels, title, groups=None, lines=False):
    """Named spaces. lines adds a line up each space, for plotting points."""
    axis = {"labels": [str(label) for label in labels], "title": title}
    if groups:
        axis["groups"] = [list(group) for group in groups]
    if lines:
        axis["lines"] = True
    return axis


def scale(title, high, step, minor=None, low=0, numbers=True):
    """A linear axis. step separates labels and minor separates grid lines."""
    axis = {"title": title, "low": float(low), "high": float(high),
            "step": float(step), "minor": float(minor or step)}
    if not numbers:
        axis["numbers"] = False
    return axis


def chart(x, y, bars=(), lines=(), key=(), guides=(), tall=None):
    figure = picture("chart", x=x, y=y, bars=[list(b) for b in bars],
                     lines=[dict(line) for line in lines],
                     key=[list(k) for k in key],
                     guides=[[float(v) for v in g] for g in guides])
    if tall:
        figure["tall"] = tall
    return figure


def single(values, look="a", start=0):
    """One bar for each value. None leaves that space empty."""
    return [[start + i, 0, 1, 0.0, float(v), look]
            for i, v in enumerate(values) if v is not None]


def paired(first, second):
    """Two bars side by side in every space."""
    return [[i, place, 2, 0.0, float(v), look]
            for place, (values, look) in enumerate(((first, "a"),
                                                    (second, "b")))
            for i, v in enumerate(values) if v is not None]


def stacked(slot, *parts):
    """Parts of one bar, from the bottom up."""
    bars, base = [], 0
    for size, look in zip(parts, "ab"):
        bars.append([slot, 0, 1, float(base), float(base + size), look])
        base += size
    return bars


def series(values, look="a", join=True):
    """Points at spaces 0, 1, 2 …, in order."""
    return {"points": [[float(i), float(v)] for i, v in enumerate(values)],
            "look": look, "join": join}


def points(pairs, look="a", join=True):
    """Points at given x and y values, on an x axis with a scale."""
    return {"points": [[float(x), float(y)] for x, y in pairs],
            "look": look, "join": join}


def fit(slope, start, low, high, top=None, bottom=0):
    """The line y = slope x + start, cut off where it leaves the graph."""
    ends = [F(low), F(high)]
    for limit in (top, bottom):
        if slope and limit is not None:
            cut = F(limit - start) / slope
            if ends[0] < cut < ends[1]:
                beyond = slope * ends[1] + start
                off = beyond > top if limit == top else beyond < limit
                ends[1 if off else 0] = cut
    line = points([(x, slope * x + start) for x in ends], "b")
    return dict(line, bare=True)


def panels(*charts, large=False):
    figure = picture("panels", charts=list(charts))
    if large:
        figure["large"] = True
    return figure


def histogram(edges, heights, x, y, shade=(), tall=None):
    """Touching bars. A height of None leaves that class empty.

    shade holds extra pieces (left, right, height) picked out in orange.
    """
    figure = chart(x, y, tall=tall)
    figure["blocks"] = [
        [float(a), float(b), float(h), "a"]
        for a, b, h in zip(edges, edges[1:], heights) if h is not None] + [
        [float(a), float(b), float(h), "b"] for a, b, h in shade]
    return figure


def boxes(x, *rows, show=None):
    """Rows are (name, five values, look). None in place of values is blank."""
    figure = picture("boxes", x=x, rows=[
        [name, [float(v) for v in five or ()], look]
        for name, five, look in rows])
    if show:
        figure["show"] = list(show)
    return figure


def box_scale(title, *summaries):
    """A scale that every box fits on, with a little room at each end."""
    values = [v for five in summaries for v in five]
    low, high = min(values), max(values)
    step = next(s for s, most in ((2, 32), (5, 50), (10, 10 ** 6))
                if high - low <= most)
    halves = step == 2 and any(F(2 * v).denominator == 1 != F(v).denominator
                               for v in values)
    start, end = step * (low // step), step * -(-high // step)
    if start == low and low > 0:
        start -= step
    if end == high:
        end += step
    return scale(title, end, step, F(1, 2) if halves else 1 if step < 10
                 else 2, low=start)


def tiles(*shapes):
    return picture("tiles", shapes=[list(s) for s in shapes])


def stem(stems, leaves, keys, left=None, names=(), blank=False):
    """leaves has one list of digits for each stem, smallest first."""
    figure = picture("stem", stems=list(stems), keys=list(keys))
    if blank:
        figure.update(leaves=[[] for _ in stems], keys=[], blank=True)
        return figure
    figure["leaves"] = [list(row) for row in leaves]
    if left:
        figure["left"] = [list(row) for row in left]
        figure["names"] = list(names)
    return figure


def numbered(count, chosen=()):
    """A list of numbers to take a sample from."""
    return picture("numbered", count=count, chosen=list(chosen))


def pie(sectors=(), title="", slices=0):
    """One pie chart. slices draws that many equal, unnamed sectors."""
    return {"title": title, "slices": slices, "sectors": [
        [name, float(degrees), str(note)] for name, degrees, note in sectors]}


def pies(*charts, true=False):
    figure = picture("pies", pies=list(charts))
    if true:
        figure["true"] = True
    return figure


def dots(labels, counts, title, room=None, look="a"):
    """A dot plot. counts of None leaves it blank, with room for some dots."""
    return picture("dots", labels=[str(v) for v in labels], title=title,
                   counts=list(counts or [0] * len(labels)),
                   room=room or max(counts), look=look)


def pictogram(rows, each=None, thing=""):
    """rows are (label, symbols); None leaves a row for the student."""
    figure = picture("pictogram", rows=[
        [label, None if size is None else float(size)] for label, size in rows])
    if each is not None:
        figure["key"] = "%s %s" % (num(each), thing)
    return figure


# ---- Case data that several ladders share ----------------------------

JOURNEYS = ("Bus", "Walk", "Cycle")
SIZES = (18, 20, 24, 30, 36, 40, 45, 60)


def travel(seed):
    """Classes T and U: more pupils cycle in T, but a smaller share of it."""
    if seed == 0:
        return (12, 10, 8), (9, 5, 6)
    rng = Random("statistics.travel.%d" % seed)
    while True:
        large, small = sorted(rng.sample(SIZES, 2), reverse=True)
        groups = []
        for size in (large, small):
            a = rng.randint(3, size - 6)
            b = rng.randint(3, size - 3 - a) if size - 3 - a >= 3 else 0
            groups.append((a, b, size - a - b))
        t, u = groups
        gaps = sorted(abs(x - y) for x, y in zip(t, u))
        if (min(t + u) >= 3 and max(t + u) <= 24 and t[2] > u[2]
                and F(t[2], large) < F(u[2], small) and gaps[2] > gaps[1]):
            return t, u


# Service R: 40 waiting times. Its grouped table, histogram and cumulative
# frequency graph all come from here, so one set always tells one story.
WAITS = (1, 2, 2, 3, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 8, 8, 9, 9,
         10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 17, 18, 19,
         20, 21, 22, 23)
WAIT_EDGES = (0, 4, 8, 16, 24)


def quantile(edges, counts, part):
    """A value read from straight joins on a cumulative graph."""
    goal, before = part * sum(counts), 0
    for low, high, count in zip(edges, edges[1:], counts):
        if count and before + count >= goal:
            return low + (goal - before) * F(high - low, count)
        before += count


@lru_cache(maxsize=None)
def waiting(seed):
    """(times in order, class edges, counts) for service R."""
    if seed == 0:
        return WAITS, WAIT_EDGES, (4, 12, 16, 8)
    rng = Random("statistics.waiting.%d" % seed)
    while True:
        size = rng.choice((1, 1, 2, 3))
        edges = tuple(size * e for e in WAIT_EDGES)
        counts = [rng.choice((2, 4, 6, 8)), rng.choice((8, 10, 12, 14)),
                  rng.choice((12, 16, 20)), 0]
        counts[3] = 40 - sum(counts)
        if counts[3] not in (4, 8, 12):
            continue
        reads = [quantile(edges, counts, F(k, 4)) for k in (1, 2, 3)]
        if not all(finite(r, 1) for r in reads) or counts[2] <= counts[1]:
            continue
        times = []
        for low, high, count in zip(edges, edges[1:], counts):
            times += [rng.randint(max(low, 1), high - 1)
                      for _ in range(count)]
        estimate = sum(m * c for m, c in zip(middles(edges), counts))
        if estimate != sum(times) and max(
                times.count(t) for t in times) <= 5:
            return tuple(sorted(times)), edges, tuple(counts)


def densities(edges, counts):
    return [F(c, b - a) for a, b, c in zip(edges, edges[1:], counts)]


# The first two classes span 8 or 10 and the last two 16 or 20, so that joined
# classes still have a tidy height.
SERVICE_EDGES = (
    (0, 4, 8, 16, 24), (0, 6, 8, 18, 24), (0, 8, 10, 22, 26),
    (0, 4, 8, 20, 24), (0, 6, 8, 20, 28), (0, 8, 10, 20, 30),
    (0, 8, 10, 20, 26), (0, 6, 10, 20, 26), (0, 4, 8, 20, 28),
    (0, 8, 10, 22, 30))


def quartiles(edges, counts):
    return [quantile(edges, counts, F(k, 4)) for k in (1, 2, 3)]


@lru_cache(maxsize=None)
def class_counts(edges, total):
    """Every set of whole counts whose histogram heights are all halves."""
    widths = [b - a for a, b in zip(edges, edges[1:])]
    found = []
    for halves in product(range(1, 9), range(1, 13), range(1, 9),
                          range(1, 6)):
        doubled = [h * w for h, w in zip(halves, widths)]
        if sum(doubled) != 2 * total or any(d % 2 for d in doubled):
            continue
        counts = tuple(d // 2 for d in doubled)
        if all(finite(q, 1) for q in quartiles(edges, counts)):
            found.append(counts)
    return found


def service_shape(edges, counts):
    """The tallest bar is not the largest class, and the middle is in the
    third class."""
    heights, half = densities(edges, counts), sum(counts) // 2
    return (heights[1] == max(heights) and heights.count(heights[1]) == 1
            and counts[2] == max(counts) and counts[2] > counts[1]
            and counts[0] + counts[1] < half - 1
            and half + 1 < half * 2 - counts[3]
            and finite(F(counts[0] + counts[1], edges[2]), 2)
            and finite(F(counts[2] + counts[3], edges[4] - edges[2]), 2))


@lru_cache(maxsize=None)
def service_shapes(edges, total):
    return [c for c in class_counts(edges, total) if service_shape(edges, c)]


def shorter(edges, first, counts):
    """Whether these counts give shorter waits that vary less."""
    a, b, c = quartiles(edges, first)
    low, middle, high = quartiles(edges, counts)
    return (middle < b and high - low < c - a and counts[3] < counts[2]
            and sum(counts[:2]) > sum(first[:2]))


@lru_cache(maxsize=None)
def service(seed):
    """(times in order, class edges, counts) for service R in the Higher
    ladders. Set A has the same 40 times as waiting(0)."""
    if seed == 0:
        return waiting(0)
    rng = Random("statistics.service.%d" % seed)
    while True:
        edges, total = rng.choice(SERVICE_EDGES), rng.choice((40, 60, 80))
        shapes = service_shapes(edges, total)
        if not shapes:
            continue
        counts = rng.choice(shapes)
        times = sorted(rng.randint(max(low, 1), high - 1)
                       for low, high, count in zip(edges, edges[1:], counts)
                       for _ in range(count))
        estimate = sum(m * c for m, c in zip(middles(edges), counts))
        if (estimate != sum(times)
                and estimate / total != quartiles(edges, counts)[1]
                and any(shorter(edges, counts, c)
                        for c in class_counts(edges, total))):
            return tuple(times), edges, counts


def second_service(seed):
    """(edges, counts) for service S: as many people as R, and shorter waits
    that vary less."""
    _, edges, first = service(seed)
    if seed == 0:
        return edges, (8, 16, 12, 4)
    rng = Random("statistics.second.%d" % seed)
    return edges, rng.choice([c for c in class_counts(edges, sum(first))
                              if shorter(edges, first, c)])
