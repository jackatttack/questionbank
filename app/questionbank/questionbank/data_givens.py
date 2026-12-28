"""What a statistics question gives: its data, however the page shows them.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("list", 1, 2, 3, 4, 6, 8)       the values, in order. From cards, towers,
                                     a list, or a table of frequencies
    ("middle pair", 3, 4)            of an even list
    ("total", 36, 12)                what the values add to, and how many
    ("classes", (0, 4, 8), …)        start, end and frequency of every class,
                                     from a table, a histogram or a running
                                     total on a graph
    ("class", 6, 24)                 the width and the frequency of one
    ("tiles", 24)                    in one rectangle
    ("five numbers", 1, 3, 5, 8, 9)  a box plot
    ("part", 7, 18)                  7 out of 18 of them
    ("sector", 120, 48)              its angle, in a pie chart of 48
    ("symbol", 6, 7/2)               what one is worth, and how many are drawn
    ("bars", 52, 56, 60)             where the axis starts, then the heights
    ("pairs", (2, 3), (3, 5), …)     the points of a scatter graph
    ("mean", 8, 4)                   how many, and their mean
    ("all but one", 30, 3, 4, 5, 8)  the total, then the values that are known
    ("systematic", 48, 12, 3)        from this many, this many, starting here
    ("strata", 12, 8, 16, 24)        sample size, then the size of each group
    ("sample", 15, 24)               is from chance_givens.py

diagram_givens.givens calls these. The same data in another form give the same
fact, so a table can repeat a card that shows a graph.
"""

from fractions import Fraction
import re

COUNTS = {word: number for number, word in enumerate(
    "one two three four five six seven eight nine ten eleven twelve".split(), 1)}
NUMBER = r"-?\d+(?:\.\d+)?"
CLASS = re.compile(r"\s*(%s) ≤ [a-z] < (%s)\s*" % (NUMBER, NUMBER))
LIST = re.compile(r"(?<![\d.(])%s(?:, %s){2,}(?: and %s)?(?![\d,])"
                  % (NUMBER, NUMBER, NUMBER))
HOW_MANY = r"\b(%s|\d+)\b" % "|".join(COUNTS)
# Everything words() can give. diagram_givens skips it for a card that wants
# none of these.
KINDS = {"mean", "all but one", "systematic", "part", "list", "middle pair",
         "total"}
MOST = 200                   # values in a table worth writing out


def value(text):
    """A number as an int where it is whole, or None for anything else."""
    if not re.fullmatch(NUMBER, str(text).strip()):
        return None
    found = Fraction(str(text).strip())
    return int(found) if found.denominator == 1 else found


def tidy(number):
    found = Fraction(number).limit_denominator(1000)
    return int(found) if found.denominator == 1 else found


def count(word):
    return COUNTS.get(word.lower()) or int(word)


# ---- Data --------------------------------------------------------------

def listed(values):
    values = sorted(values)
    facts = {("list",) + tuple(values), ("total", tidy(sum(values)), len(values))}
    if values and len(values) % 2 == 0:
        half = len(values) // 2
        facts.add(("middle pair",) + tuple(values[half - 1:half + 1]))
    return facts


def grouped(rows):
    rows = tuple(tuple(map(tidy, row)) for row in rows)
    return {("classes",) + rows} | {("class", b - a, held) for a, b, held in rows}


def running(points):
    """The classes behind a graph of running totals, or behind its table."""
    if len(points) < 3 or points[0][1] != 0 or any(
            y > z for (_, y), (_, z) in zip(points, points[1:])):
        return set()
    return grouped((a, b, high - low) for (a, low), (b, high)
                   in zip(points, points[1:]))


def counted(pairs):
    """A table of values and how many times each one comes up."""
    if any(held is None or held != int(held) or held < 0 for _, held in pairs):
        return set()
    if not 0 < sum(held for _, held in pairs) <= MOST:
        return set()
    return listed(item for item, held in pairs for _ in range(int(held)))


def parts(counts):
    whole = sum(counts)
    return {("part", held, whole) for held in counts if held}


# ---- Tables ------------------------------------------------------------

def table(rows):
    """Any table. It may run down the page or across it."""
    facts = set()
    for across in (rows, [list(column) for column in zip(*rows)]):
        if len({len(row) for row in across}) != 1 or len(across) < 2:
            continue
        names = [str(row[0]) for row in across]
        cells = {name: [value(cell) for cell in row[1:]]
                 for name, row in zip(names, across)}
        spans = next(([CLASS.fullmatch(str(cell)) for cell in row[1:]]
                      for row in across if CLASS.fullmatch(str(row[-1]))), None)
        held = next((cells[name] for name in names if name in (
            "Frequency", "Arrivals", "Pupils", "People", "Runners")), None)
        full = held and None not in held
        if spans and all(spans) and full:
            facts |= grouped((value(span[1]), value(span[2]), number)
                             for span, number in zip(spans, held))
        first = cells[names[0]]
        if full and None not in first and names[0] not in ("Hour", "Section"):
            facts |= counted(list(zip(first, held)))
        limits = next((cells[name] for name in names
                       if name.startswith("Upper limit")), None)
        totals = cells.get("Cumulative frequency")
        if limits and totals and None not in limits + totals:
            facts |= running(list(zip(limits, totals)))
        for name in names[1:]:
            if name in ("Number", "Votes", "Frequency", "Members") and all(
                    cells[name]) and None in first:
                facts |= parts(cells[name])
        numeric = [row for row in cells.values() if row and None not in row]
        if len(numeric) == 2 and len(numeric[0]) > 2 and not held:
            facts.add(("pairs",) + tuple(sorted(zip(*numeric))))
    return facts


# ---- Drawings ----------------------------------------------------------

def chart(figure):
    facts = set()
    if figure.get("blocks"):
        facts |= grouped((a, b, Fraction(str(high)) * tidy(b - a))
                         for a, b, high, *_ in figure["blocks"])
    if figure.get("bars") and "labels" in figure["x"]:
        facts.add(("bars", tidy(figure["y"]["low"])) + tuple(
            tidy(bar[4]) for bar in figure["bars"]))
    for line in figure.get("lines", ()):
        points = [tuple(map(tidy, point)) for point in line["points"]]
        if "labels" in figure["x"] or line.get("bare"):
            continue
        if line["join"]:
            facts |= running(points)
        else:
            facts.add(("pairs",) + tuple(sorted(points)))
    return facts


def pies(figure, whole):
    facts = set()
    for pie in figure["pies"]:
        titled = re.search(r"(\d+) [a-z]", pie.get("title") or "")
        for _, angle, *_ in pie["sectors"]:
            size = int(titled[1]) if titled else whole
            if size:
                facts.add(("sector", tidy(angle), size))
    return facts


def pictogram(figure):
    worth = re.search(r"\d+", str(figure.get("key", "")))
    return {("symbol", int(worth[0]), tidy(drawn)) for _, drawn in figure["rows"]
            if worth and drawn}


def drawing(figure):
    """Everything in a figure, and in the parts of a set or a panel."""
    facts, study = set(), figure.get("study")
    said = " ".join(str(line) for line in figure.get("lines", ())
                    if isinstance(line, str))
    inner = [part for name in ("parts", "charts", "with")
             for part in figure.get(name) or () if isinstance(part, dict)]
    said += " ".join(line for part in inner if part.get("study") == "given"
                     for line in part["lines"])
    facts |= words(said)
    for part in inner:
        if part.get("study") == "pies":
            whole = re.search(r"\b(\d+) (?:[a-z]+ )?(?:people|pupils|visitors|"
                              r"students|members)\b(?! chose)", said)
            facts |= pies(part, int(whole[1]) if whole else 0)
        facts |= drawing(part)
        if part.get("study") == "table":
            wanted = re.search(r"sample of (\d+)", said)
            sizes = next((row[1:] for row in part["rows"] + [
                list(column) for column in zip(*part["rows"])]
                if row[0] == "Members"), None)
            if wanted and sizes and None not in map(value, sizes):
                facts.add(("strata", int(wanted[1])) + tuple(
                    sorted(map(value, sizes))))
    if figure.get("table"):
        facts |= table(figure["table"]["rows"])
    if study == "chart":
        facts |= chart(figure)
    elif study == "table":
        facts |= table(figure["rows"])
    elif study == "tiles":
        facts |= {("tiles", wide * high) for _, wide, high in figure["shapes"]}
    elif study == "boxes":
        facts |= {("five numbers",) + tuple(map(tidy, five))
                  for _, five, *_ in figure["rows"] if len(five) == 5}
    elif study == "pictogram":
        facts |= pictogram(figure)
    elif study == "pies":
        facts |= pies(figure, 0)
    elif study == "cards":
        values = [value(item) for item in figure["values"]]
        if None not in values and len(values) > 2:
            facts |= listed(values)
    elif study == "stem" and not figure.get("blank"):
        facts |= listed(10 * stem + leaf for stem, leaves in zip(
            figure["stems"], figure["leaves"]) for leaf in leaves
            ) if all(isinstance(row, list) for row in figure["leaves"]) else set()
    return facts


def towers(figure):
    if figure.get("classes"):
        return grouped(figure["classes"])
    return listed(figure["values"]) if len(figure.get("values", ())) > 2 else set()


# ---- Words -------------------------------------------------------------

def means(plain):
    """Eight people have a mean age of 14. Seven towers each have height 5."""
    found = [(count(many), value(mean)) for many, mean in re.findall(
        HOW_MANY + r"(?: [a-z]+){0,4}? (?:has|have|with)(?: a)? mean"
        r"(?: [a-z]+)*?(?: of| is)? (%s)" % NUMBER, plain, re.I)]
    found += [(count(many), value(mean)) for many, mean in re.findall(
        HOW_MANY + r" equal towers each have height (%s)" % NUMBER, plain, re.I)]
    found += [(count(many), value(mean)) for many, mean in re.findall(
        r"contains? " + HOW_MANY + r" [a-z]+ with (?:a )?mean [a-z]+ (?:of )?(%s)"
        % NUMBER, plain, re.I)]
    both = re.search(r"\bTwo groups each contain " + HOW_MANY, plain)
    pair = re.search(r"mean [a-z]+ are (%s) and (%s)" % (NUMBER, NUMBER), plain)
    if both and pair:
        found += [(count(both[1]), value(mean)) for mean in pair.groups()]
    return [(many, mean) for many, mean in found if many > 1]


def missing(plain, found):
    """The known values, and what all of them must add up to."""
    facts = set()
    known = re.search(r"of the [a-z]+ are ([\d., ]+ and [\d.]+)", plain)
    whole = re.search(HOW_MANY + r" [a-z]+ have a total of (%s)" % NUMBER, plain,
                      re.I)
    totals = [many * mean for many, mean in found if mean is not None]
    if whole:
        totals.append(value(whole[2]))
    if known:
        values = [value(item) for item in re.findall(NUMBER, known[1])]
        facts |= {("all but one", total) + tuple(sorted(values))
                  for total in totals}
    for listed_, mean in re.findall(
            r"((?:%s, )+)?(?:%s and )?x,?(?: with mean| is) (%s)"
            % (NUMBER, NUMBER, NUMBER), plain):
        run = re.search(r"((?:%s, )*%s(?:, | and ))x" % (NUMBER, NUMBER), plain)
        if run:
            values = [value(item) for item in re.findall(NUMBER, run[1])]
            facts.add(("all but one", value(mean) * (len(values) + 1))
                      + tuple(sorted(values)))
    return facts


def chosen(plain):
    """Samples: in equal steps, or a part of each group."""
    facts = set()
    steps = re.search(r"list has (\d+) .*?sample of (\d+) .*?in equal steps.*?"
                      r"first is number (\d+)", plain)
    if steps:
        facts.add(("systematic",) + tuple(map(int, steps.groups())))
    groups = re.search(r"There are (\d+) ([a-z]+) and (\d+) ([a-z]+)\b.*?"
                       r"(\d+) \2 and (\d+) \4\b", plain)
    if groups:
        one, other = int(groups[1]), int(groups[3])
        for part, whole in ((int(groups[5]), one), (int(groups[6]), other)):
            facts |= {("part", part, whole), ("part", whole - part, whole)}
    slices = re.search(r"\b(\d+) [a-z ]+?\b(?:went|live|are)\b.*?one equal slice.*?"
                       r"\b(\d+) of them", plain)
    if slices:
        facts.add(("part", int(slices[2]), int(slices[1])))
    return facts


def words(plain):
    facts, found = set(), means(plain)
    facts |= {("mean",) + pair for pair in found}
    facts |= missing(plain, found) | chosen(plain)
    for run in LIST.findall(plain):
        values = [value(item) for item in re.findall(NUMBER, run)]
        if len(values) > 3:
            facts |= listed(values)
    return facts
