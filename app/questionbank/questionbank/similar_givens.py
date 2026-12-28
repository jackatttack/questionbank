"""What a question on similar lengths gives: two sides that match.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("matching", 12, 30)       a side and its match on another shape, in a table
                               or on two shapes the same way up
    ("turned", 17, 34)         the same, on two separate triangles
    ("cut side", 8, 12)        a triangle with a line across it. One side is cut
                               into these two parts, from the top. AB = 20 cm
                               and AD = 8 cm is the same one
    ("crossing", 10, 15)       two triangles that meet where two lines cross

The smaller number comes first, except in a cut side. Which sides match is
measured from the drawing, so letters and turned pages make no difference.
"""

from fractions import Fraction
from itertools import combinations
from math import dist, isclose
import re

KINDS = {"matching", "turned", "cut side", "crossing"}
LENGTH = re.compile(r"\s*(\d+(?:\.\d+)?) (?:cm|m|mm)\s*")


def size(text):
    found = LENGTH.fullmatch(str(text or ""))
    if not found:
        return None
    value = Fraction(found[1])
    return int(value) if value.denominator == 1 else value


def matched(kind, one, two):
    one, two = size(one), size(two)
    return {(kind,) + tuple(sorted((one, two)))} if one and two else set()


def table(rows):
    """Two shapes, as two rows or as two columns."""
    facts = set()
    pairs = [row[1:] for row in rows[1:]] if len(rows[0]) == 3 else (
        list(zip(*(row[1:] for row in rows[1:]))) if len(rows) == 3 else [])
    for one, two in pairs:
        if str(one).split()[1:] == str(two).split()[1:]:       # the same unit
            facts |= matched("matching", one, two)
    return facts


def cards(items):
    facts = set()
    for one, two in combinations(items, 2):
        across, up = (b / a for a, b in zip(one["size"], two["size"]))
        if isclose(across, up):
            facts |= matched("matching", one["across"], two["across"])
            facts |= matched("matching", one["up"], two["up"])
    return facts


def plane(shape, beside=()):
    """beside is what is printed next to the picture, such as "AB = 20 cm"."""
    at, facts = shape["points"], set()
    sides = {frozenset(side["ends"]): side.get("label")
             for side in shape["segments"]}
    whole = {frozenset(line[:2]): size(line[5:]) for line in beside
             if re.match(r"[A-Z]{2} = ", line)}
    long = lambda side: dist(*(at[name] for name in side))
    for p, q, r in ((p, q, r) for q in at for p in at for r in at):
        one, two = frozenset((p, q)), frozenset((q, r))
        if len({p, q, r}) == 3 and one in sides and two in sides and isclose(
                long(one) + long(two), dist(at[p], at[r]), abs_tol=1e-6):
            # q is on the way from p to r. The top is where another side is
            # cut as well. On a crossing, neither end is.
            if "O" in at:
                facts |= matched("crossing", sides[one], sides[two])
            elif sum(p in side for side in sides) == 2 and sum(
                    q in side for side in sides) == 3:
                tops = [name for name in at if sum(
                    name in side for side in sides) == 2]
                if cut_too(at, sides, p, q) and tops:
                    first, second = size(sides[one]), size(sides[two])
                    both = whole.get(frozenset((p, r)))
                    if both and first:
                        second = second or both - first
                    elif both and second:
                        first = both - second
                    if first and second:
                        facts.add(("cut side", first, second))
    triangles = [names for names in combinations(sorted(at), 3) if all(
        frozenset(pair) in sides for pair in combinations(names, 2))]
    for one, two in combinations(triangles, 2):
        if set(one) & set(two):
            continue
        a, b = ([frozenset(pair) for pair in combinations(names, 2)]
                for names in (one, two))
        times = sum(map(long, b)) / sum(map(long, a))
        for side in a:
            for other in b:
                if isclose(long(side) * times, long(other), rel_tol=1e-6):
                    facts |= matched("turned", sides[side], sides[other])
    return facts


def cut_too(at, sides, top, cut):
    """Whether the line from cut goes to the other side that leaves top."""
    return any(top not in side and cut in side and any(
        frozenset((top, end)) in sides for end in side - {cut})
        for side in sides)


def words(plain):
    facts = set()
    for one, two in re.findall(
            r"\bside of the \w+ \w+ is (\S+ cm) and the matching side of the \w+ "
            r"\w+ is (\S+ cm)\b", plain):
        facts |= matched("matching", one, two)
    return facts


def facts(question):
    figure = question.get("figure") or question.get("stage_figure") or {}
    found = words(" ".join(str(line) for line in question.get("prompt", ())))
    if figure.get("kind") != "similarity":
        return found
    study = figure["study"]
    if study == "table":
        found |= table(figure["rows"])
    elif study == "cards":
        found |= cards(figure["cards"])
    elif study == "plane":
        found |= plane(figure["shape"], figure.get("givens", ()))
    return found
