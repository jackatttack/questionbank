"""What a quadratic question gives: its curve, its equation, its area.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("quadratic", 1, 10, 21)            y = x² + 10x + 21, whichever way it is
                                        written: (x + 7)(x + 3), (x + 5)² - 4,
                                        or as a graph
    ("quadratic equation", 2, -9, 4)    2x² - 9x + 4 = 0, before or after it is
                                        rearranged, with no common factor and
                                        a positive x² term
    ("roots", -2, 5)                    given in words
    ("meets", 1, -4, -5)                a curve and a line, by the equation
                                        that says where they meet
    ("border", 8, 13)                   a picture with a border round it
    ("rectangle perimeter", 36)

diagram_givens.givens calls these. An equation says what is being solved, and
a quadratic says which curve or expression it is. A card can ask for either.
"""

from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm
import re

KINDS = {"quadratic", "quadratic equation", "roots", "meets", "border",
         "rectangle perimeter"}
RUN = re.compile(r"[-+−=0-9x²()/. y□]+")
PIECE = re.compile(r"\s*(\d+(?:\.\d+)?|[-+()²/]|x)")


def plain(value):
    return int(value) if value.denominator == 1 else value


# ---- Reading an expression ---------------------------------------------

def times(one, two):
    total = [Fraction(0)] * (len(one) + len(two) - 1)
    for i, a in enumerate(one):
        for j, b in enumerate(two):
            total[i + j] += a * b
    return total


def add(one, two, sign=1):
    wide = max(len(one), len(two))
    one, two = (part + [Fraction(0)] * (wide - len(part)) for part in (one, two))
    return [a + sign * b for a, b in zip(one, two)]


class Reader:
    """Numbers, x, brackets, squares and a number underneath. Nothing else."""

    def __init__(self, text):
        self.parts, at = [], 0
        while at < len(text):
            found = PIECE.match(text, at)
            if not found:
                raise ValueError(text)
            self.parts.append(found[1])
            at = found.end()

    def next(self):
        return self.parts[0] if self.parts else ""

    def take(self):
        return self.parts.pop(0)

    def total(self):
        sign = -1 if self.next() == "-" else 1
        if self.next() in ("+", "-"):
            self.take()
        value = add([Fraction(0)], self.product(), sign)
        while self.next() in ("+", "-"):
            sign = -1 if self.take() == "-" else 1
            value = add(value, self.product(), sign)
        return value

    def product(self):
        value = self.power()
        while self.next() and self.next() not in ("+", "-", ")"):
            if self.next() == "/":
                self.take()
                value = [part / Fraction(self.take()) for part in value]
            else:
                value = times(value, self.power())
        return value

    def power(self):
        part = self.take() if self.parts else ""
        if part == "(":
            value = self.total()
            if self.next() != ")":
                raise ValueError("no closing bracket")
            self.take()
        elif part == "x":
            value = [Fraction(0), Fraction(1)]
        elif part[:1].isdigit():
            value = [Fraction(part)]
        else:
            raise ValueError(part)
        while self.next() == "²":
            self.take()
            value = times(value, value)
        return value


@lru_cache(maxsize=4096)
def read(text):
    """(c, b, a) and so on, or None when it is not made of these pieces."""
    try:
        reader = Reader(text)
        value = reader.total()
    except (ValueError, IndexError, ZeroDivisionError):
        return None
    while len(value) > 1 and not value[-1]:
        value.pop()
    return None if reader.parts else tuple(value)


# ---- What it means -----------------------------------------------------

def curve(value):
    c, b, a = value
    return {("quadratic", plain(a), plain(b), plain(c))}


def equation(value, name="quadratic equation"):
    """The same equation, however it was arranged or multiplied."""
    if len(value) != 3:
        return set()
    size = lcm(*(part.denominator for part in value))
    whole = [int(part * size) for part in value]
    size = gcd(*whole) * (-1 if whole[2] < 0 else 1)
    c, b, a = (part // size for part in whole)
    return {(name, a, b, c)}


def meetings(rules):
    """Where each curve meets each line, or another curve."""
    facts = set()
    for i, one in enumerate(rules):
        for two in rules[i + 1:]:
            facts |= equation(tuple(trim(add(list(one), list(two), -1))), "meets")
    return facts


def trim(value):
    while len(value) > 1 and not value[-1]:
        value.pop()
    return value


@lru_cache(maxsize=8192)
def in_line(text):
    """(facts, the rules y = ... that it gives) for one line of a question."""
    facts, rules = set(), []
    for run in RUN.findall(text):
        # "Use y = x². " and "2 and 7. " have words round them.
        sides = [side.strip(" .") for side in run.split("=")]
        values = [read(side) for side in sides]
        for value in values:
            if value and len(value) == 3:
                facts |= curve(value)
        for one, two in zip(zip(sides, values), zip(sides[1:], values[1:])):
            if one[0] == "y" and two[1]:
                rules.append(two[1])
            elif one[1] and two[1]:
                facts |= equation(tuple(trim(
                    add(list(one[1]), list(two[1]), -1))))
    return frozenset(facts), tuple(rules)


NUMBER = r"(-?\d+(?:\.\d+)?)"


def words(lines):
    """From each line of a question, with its minus signs made plain."""
    facts, rules, said = set(), [], " ".join(lines)
    if "x" in said:
        for text in lines:
            found = in_line(text)
            facts |= found[0]
            rules += found[1]
    facts |= meetings(rules)
    for one, two in re.findall(
            r"\b(?:roots?(?: of a quadratic)?(?: are)?|crosses the x-axis at) %s"
            r" and %s" % (NUMBER, NUMBER), said):
        facts.add(("roots",) + tuple(sorted(
            plain(Fraction(part)) for part in (one, two))))
    for one, two in re.findall(r"\bphotograph is (\d+) cm by (\d+) cm", said):
        facts.add(("border",) + tuple(sorted((int(one), int(two)))))
    for size in re.findall(r"\brectangle has a perimeter of (\d+) cm", said):
        facts.add(("rectangle perimeter", int(size)))
    return facts


def graph(figure):
    """Every curve that is drawn, and where a line crosses it."""
    facts, rules = set(), []
    plot = figure.get("plot") or {}
    for drawn in plot.get("curves", ()):
        value = tuple(map(Fraction, reversed(drawn["rule"])))
        if len(value) == 3 and value[2]:
            facts |= curve(value)
            rules.append(value)
    for m, c in plot.get("lines", ()):
        rules.append((Fraction(c), Fraction(m)))
    return facts | meetings(rules)


def border(figure):
    return {("border",) + tuple(sorted((figure["width"], figure["height"])))}


def nothing(figure):
    """Its numbers are in the words of the question too, or it has none."""
    return set()


# For diagram_givens.READERS. missing_corner and copies show half of the middle
# term. The expression they belong to is in every question that has them.
FIGURES = {
    "graph_task": graph, "border": border,
    "three_forms": lambda figure: set().union(
        *(in_line(form.replace("−", "-"))[0] for form in figure["forms"])),
    "formula_example": lambda figure: set(
        in_line(figure["equation"].replace("−", "-"))[0]),
    **dict.fromkeys(("missing_corner", "copies", "shape_choice", "formula_card",
                     "rectangle_area", "circle_graph"), nothing),
}
