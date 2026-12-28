"""What a question gives a student, read from its words and its diagram.

Role: clean · Part of: questionbank/teaching_cards · Pure

    givens(question)     a set of facts, such as

        ("angle", "82°")                  a label printed on an angle
        ("angle at centre", "164°")       paired with one on the circle that
        ("angle on circle", "82°")        stands on the same two points
        ("sector", 72, 5)                 its angle, and its radius
        ("sector angle", 72)
        ("right triangle", 9, 12, 15)     two of these are given, or drawn
        ("shorter sides", 9, 12)          both are given, so 15 is wanted
        ("segment", 30, 12)               cut off by a chord: its angle at the
                                          centre, and the radius
        ("cuboid", 15, 20, 60)            its three edges
        ("hypotenuse", 14, 60)            and an angle, in degrees
        ("polygon", 11)                   its number of sides
        ("length scale", 4)               between two similar shapes
        ("blank row", "sin(θ)")           a table row left to complete
        ("sequence", 7, 4)                7, 11, 15, …: its start and step, from
                                          three terms or more, or its rule
        ("quadratic sequence", 2, 0, 1)   3, 9, 19, 33, …, which is 2n² + 1
        ("line", 2, -3)                   y = 2x - 3, from its equation, its
                                          graph, its table or two points

Bags, trials and trees are in chance_givens.py. Lists, tables, charts and
samples are in data_givens.py, triangles with angles in trig_givens.py, ratios
in ratio_givens.py, quadratics in quadratic_givens.py, and lines, parallels and
bearings in angle_givens.py, circles in circle_givens.py, and bars of fractions
in fraction_givens.py. Similar lengths are in similar_givens.py, and
shapes with a perimeter are in perimeter_givens.py. Vectors are in
vector_givens.py. A
transformation is read with its grid, in transform_givens.py.

Teaching cards use this to find a question that asks what a card works out.
Many questions print their numbers only on the diagram, and some have no
diagram of their own: the stage shares one. teaching_plans.every_question
hands that one over.

It reads what is there. It never decides whether a question repeats a card:
that needs the kind of question too. See teaching_cards.Mark.

To add a kind of figure, write a reader and put it in READERS.
"""

from fractions import Fraction
from itertools import combinations
from math import dist, isclose, isqrt
import re

from . import (
    angle_givens, chance_givens, circle_givens, data_givens, fraction_givens,
    perimeter_givens, quadratic_givens, ratio_givens, similar_givens,
    transform_givens, trig_givens, vector_givens)

WORDS = {"triangle": 3, "quadrilateral": 4, "pentagon": 5, "hexagon": 6,
         "heptagon": 7, "octagon": 8, "nonagon": 9, "decagon": 10,
         "hendecagon": 11, "dodecagon": 12}
NAMED = re.compile(r"\b(%s)s?\b" % "|".join(WORDS), re.I)
LENGTHS = ("length", "height", "width", "edge", "depth", "perimeter", "radius",
           "diameter")
AREAS = ("area",)
VOLUMES = ("volume", "mass", "capacity")


# ---- Numbers -----------------------------------------------------------

def number(text):
    """5 from "5 cm", or None for x, 3√2 and words."""
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(?:mm|cm|m|km)?\s*", str(text))
    return Fraction(match[1]) if match else None


def tidy(value):
    """A whole number as an int, so that facts compare simply."""
    value = Fraction(value).limit_denominator(1000)
    return int(value) if value.denominator == 1 else value


def root(value, power):
    """The exact square or cube root of a fraction, or None."""
    def whole(n):
        found = isqrt(n) if power == 2 else round(n ** (1 / 3))
        return found if found ** power == n else None
    top, bottom = whole(value.numerator), whole(value.denominator)
    return Fraction(top, bottom) if top and bottom else None


def scale(small, large, power=1):
    """The length scale fact for two matching measures, or nothing."""
    if not small or not large:
        return set()
    ratio = Fraction(large) / Fraction(small)
    ratio = root(max(ratio, 1 / ratio), power) if power > 1 else max(
        ratio, 1 / ratio)
    return {("length scale", tidy(ratio))} if ratio and ratio != 1 else set()


def right_triangle(one, two, longest=None):
    """From two shorter sides, or from one of them and the longest."""
    if longest is None:
        square = one * one + two * two
    else:
        one, square = one or two, longest * longest
        square -= one * one
    other = root(Fraction(square), 2) if square > 0 else None
    if other is None:
        return set()
    sides = (one, two, other) if longest is None else (one, other, longest)
    facts = {("right triangle",) + tuple(map(tidy, sorted(sides)))}
    if longest is None:
        facts.add(("shorter sides",) + tuple(map(tidy, sorted((one, two)))))
    return facts


# ---- Figures -----------------------------------------------------------

def composite(figure):
    """Labelled angles. One at O pairs with one on the circle when both stand
    on the same two points. 112° in another theorem has no such partner."""
    facts, corners = set(), {True: [], False: []}
    for angle in figure.get("angles", ()):
        a, corner, b = angle["vertices"]
        corners[corner == "O"].append(({a, b}, angle.get("label")))
        if angle.get("label"):
            facts.add(("angle", angle["label"]))
    for ends, label in corners[True]:
        for others, second in corners[False]:
            if ends == others:
                facts.add(("angle at centre", label))
                facts.add(("angle on circle", second))
    return ({fact for fact in facts if fact[1]} | parallel_scale(figure)
            | angle_givens.named(figure))


def parallel_scale(figure):
    """Two parallel sides of similar triangles, compared."""
    facts, points = set(), figure["points"]
    for group in figure.get("parallels", ()):
        for (a, b), (c, d) in combinations(group["edges"], 2):
            facts |= scale(
                *(Fraction(dist(points[p], points[q])).limit_denominator(1000)
                  for p, q in ((a, b), (c, d))))
    return facts


def round_shape(figure):
    """Every shaded sector: straight in to the centre, and round an arc.
    An arc with nothing else is a segment. Its chord closes it."""
    facts = set()
    for fill in figure.get("fills", ()):
        path = fill["path"]
        if (fill.get("tone") != "none" and len(path) == 1
                and isinstance(path[0], dict)
                and abs(path[0]["sweep"]) < 360):
            facts.add(("segment", tidy(abs(path[0]["sweep"])),
                       tidy(path[0]["radius"])))
        if fill.get("tone") == "none" or len(path) != 2:
            continue
        arc = next((part for part in path if isinstance(part, dict)), None)
        if arc and list(arc["centre"]) in path:
            sweep = tidy(abs(arc["sweep"]))
            facts |= {("sector angle", sweep),
                      ("sector", sweep, tidy(arc["radius"]))}
    return facts


def triangle(figure):
    """A single right-angled triangle, from the two sides it labels."""
    right = figure["right"]
    legs = [number(side.get("label")) for side in figure["sides"]
            if right in side["ends"]]
    longest = next(number(side.get("label")) for side in figure["sides"]
                   if right not in side["ends"])
    known = [leg for leg in legs if leg]
    if len(known) == 2:
        return right_triangle(*known)
    return right_triangle(known[0], None, longest) if known and longest else set()


def squares(figure):
    return right_triangle(*map(Fraction, figure["legs"]))


def trapezium(figure):
    """The triangle left when the rectangle is cut away."""
    given = {key: number(text) for key, text in figure["labels"].items()}
    over = (given["base"] - given["short"]
            if given.get("base") and given.get("short") else None)
    known = [side for side in (over, given.get("height")) if side]
    if len(known) == 2:
        return right_triangle(*known)
    slope = given.get("slope")
    return right_triangle(known[0], None, slope) if known and slope else set()


def shape(figure):
    """Right-angled triangles in a larger drawing. A flat one is measured from
    its points. A solid is drawn at a slant, so its labels are used."""
    facts, points = set(), figure["points"]
    edges = [(segment["ends"], number(segment.get("label")))
             for segment in figure["segments"]]
    labelled = [(ends, value) for ends, value in edges if value]
    for (one, a), (two, b) in combinations(labelled, 2):
        if set(one) & set(two):
            facts |= right_triangle(a, b)
            if a != b:
                facts |= right_triangle(min(a, b), None, max(a, b))
    flat = labelled and all(
        isclose(dist(points[p], points[q]), value, abs_tol=.01)
        for (p, q), value in labelled)
    for corners in combinations(points.values(), 3) if flat else ():
        for tip in range(3):
            base = [corner for i, corner in enumerate(corners) if i != tip]
            facts |= halves(corners[tip], *base)
    return facts | cuboid(figure)


def cuboid(figure):
    """Its bottom is ABCD, with E above A. The edges may not be labelled."""
    if not set("ABCDEFGH") <= set(figure["points"]):
        return set()
    edges = {frozenset(segment["ends"]): number(segment.get("label"))
             for segment in figure["segments"]}
    found = []
    for matching in (("AB", "CD", "EF", "GH"), ("BC", "AD", "FG", "EH"),
                     ("AE", "BF", "CG", "DH")):
        found += [value for value in (edges.get(frozenset(ends))
                                      for ends in matching) if value][:1]
    return ({("cuboid",) + tuple(map(tidy, sorted(found)))}
            if len(found) == 3 else set())


def halves(tip, one, two):
    """The right-angled triangles made by dropping a line from the tip."""
    wide = dist(one, two)
    if not wide:
        return set()
    along = sum((t - a) * (b - a) for t, a, b in zip(tip, one, two)) / wide
    high = max(dist(tip, one) ** 2 - along ** 2, 0) ** .5
    facts = set()
    for base in (abs(along), abs(wide - along)):
        whole = [round(part) for part in (base, high)]
        if all(whole) and isclose(base, whole[0], abs_tol=1e-4) and isclose(
                high, whole[1], abs_tol=1e-4):
            facts |= {fact for fact in right_triangle(*map(Fraction, whole))
                      if fact[0] == "right triangle"}    # drawn, not given
    return facts


def grid(figure):
    """Points as they are named, and the lines that are drawn."""
    points = [point for point in figure.get("points", ())
              if isinstance(point, dict)]
    facts = {fact for one, two in combinations(points, 2)
             for fact in apart((one["x"], one["y"]), (two["x"], two["y"]))}
    for drawn in figure.get("lines", ()):
        facts |= line(Fraction(drawn["m"]), Fraction(drawn["c"]))
    return facts


def apart(one, two):
    across, up = (abs(Fraction(a) - Fraction(b)) for a, b in zip(one, two))
    return right_triangle(across, up) if across and up else set()


# ---- Sequences and lines -----------------------------------------------

def signed(text):
    """-3, 0.5 or 2/3 as a fraction, or None for anything else."""
    text = str(text).strip().replace("−", "-")
    return Fraction(text) if re.fullmatch(
        r"-?\d+(?:\.\d+|/[1-9]\d*)?", text) else None


def pattern(terms):
    """What kind of sequence these terms begin, and the numbers in it."""
    steps = [b - a for a, b in zip(terms, terms[1:])]
    if len(terms) >= 3 and len(set(steps)) == 1:
        return {("sequence", tidy(terms[0]), tidy(steps[0]))} if steps[0] else set()
    second = {b - a for a, b in zip(steps, steps[1:])}
    if len(terms) >= 4 and len(second) == 1:
        a = second.pop() / 2                 # an² + bn + c
        b = steps[0] - 3 * a
        return {("quadratic sequence",) + tuple(
            map(tidy, (a, b, terms[0] - a - b)))}
    return set()


def linear(text, letter="x"):
    """(m, c) from "2x - 3", "5 - x" or "(2/3)x", or None if it is not one."""
    text = re.sub(r"\((\d+/\d+)\)", r"\1", text.replace("−", "-"))
    text = text.replace(" ", "")
    one = r"(?:\d+(?:\.\d+|/[1-9]\d*)?%s?|%s)" % (letter, letter)
    if not re.fullmatch(r"-?%s(?:[+-]%s)?" % (one, one), text):
        return None
    parts = re.findall(r"([+-]?)(%s)" % one, text)
    total = {True: Fraction(0), False: Fraction(0)}
    if len({part.endswith(letter) for _, part in parts}) != len(parts):
        return None
    for sign, part in parts:
        size = Fraction(part.rstrip(letter) or 1)
        total[part.endswith(letter)] += -size if sign == "-" else size
    return total[True], total[False]


def line(m, c):
    return {("line", tidy(m), tidy(c))}


def line_through(one, two):
    (a, b), (c, d) = (tuple(map(Fraction, point)) for point in (one, two))
    return line((d - b) / (c - a), b - a * (d - b) / (c - a)) if a != c else set()


def sequence(figure):
    if figure["study"] == "table":
        cells = [signed(cell) for cell in figure["rows"][1][1:]]
        return pattern([cell for cell in cells if cell is not None])
    return listed(figure.get("text", "")) if figure["study"] == "given" else set()


def listed(text):
    """A list of terms, such as "7, 11, 15, …". A gap ends it."""
    facts, number = set(), r"-?\d+(?:\.\d+|/\d+)?"
    for run in re.findall(r"(?<![\d(])%s(?:, %s){2,}" % (number, number),
                          text.replace("−", "-")):
        facts |= pattern([Fraction(term) for term in run.split(", ")])
    return facts


def values(figure):
    """A completed table of values that is a straight line."""
    pairs = [(signed(x), signed(y)) for x, y in
             zip(figure["inputs"], figure.get("outputs", ()))]
    pairs = [pair for pair in pairs if None not in pair]
    lines = [line_through(*two) for two in zip(pairs, pairs[1:])]
    return lines[0] if lines and all(one == lines[0] for one in lines) else set()


def polygon(figure):
    return {("polygon", figure["sides"])}


def polygons(figure):
    return {("polygon", sides) for sides in figure["polygons"]}


def similar(figure):
    study = figure["study"]
    if study == "table":
        return scale_in_table(figure["rows"])
    if study == "plane":
        return composite(figure["shape"])
    if study == "cone":
        return scale(figure["cut"], figure["height"])
    items = figure.get("cards") or figure.get("solids") or ()
    facts = set()
    for item in items:                       # one solid, built from small ones
        for count in set(item.get("cells") or ()):
            facts |= scale(1, count)
    for one, two in combinations(items, 2):
        ratios = {Fraction(b).limit_denominator(1000)
                  / Fraction(a).limit_denominator(1000)
                  for a, b in zip(one["size"], two["size"])}
        if len(ratios) == 1:
            facts |= scale(1, ratios.pop())
    return facts


def measure(text):
    """A length, area, volume or mass in one small unit, so they compare."""
    match = re.fullmatch(r"\s*([\d,.]+)\s*(\S*)\s*", str(text))
    if not match:
        return None
    units = {"mm": Fraction(1, 10), "m": 100, "km": 100000,
             "m²": 10000, "m³": 1000000, "litres": 1000, "litre": 1000,
             "kg": 1000, "tonnes": 1000000}
    return Fraction(match[1].replace(",", "")) * units.get(match[2], 1)


def scale_in_table(rows):
    facts = set()
    for name, *cells in rows[1:]:
        values = [measure(cell) for cell in cells]
        if len(values) != 2 or not all(values):
            continue
        name = name.lower()
        power = (1 if any(word in name for word in LENGTHS) else
                 2 if any(word in name for word in AREAS) else
                 3 if any(word in name for word in VOLUMES) else 0)
        if power:
            facts |= scale(*values, power)
    return facts


def exact(figure):
    if figure["study"] == "table":
        return {("blank row", row[0]) for row in figure["rows"][1:]
                if "" in row[1:]}
    if figure["study"] == "plane":
        return composite(figure["shape"]) | hypotenuse(figure["shape"])
    return {
        ("angle", "%s°" % figure["angle"])} if "angle" in figure else set()


def hypotenuse(shape):
    """The longest side of a right-angled triangle, with each angle on it."""
    facts = set()
    for a, corner, b in shape.get("rights", ()):
        longest = next((number(segment.get("label"))
                        for segment in shape["segments"]
                        if set(segment["ends"]) == {a, b}), None)
        for angle in shape.get("angles", ()):
            size = re.fullmatch(r"(\d+)°", str(angle.get("label")))
            if longest and size and angle["vertices"][1] in (a, b):
                facts.add(("hypotenuse", tidy(longest), int(size[1])))
    return facts


READERS = {
    "composite_geometry": composite, "round_shape": round_shape,
    "right_triangle": triangle, "pythagoras_squares": squares,
    "right_trapezium": trapezium, "pythagoras_shape": shape,
    "coordinate_grid": grid, "polygon_fan": polygon,
    "polygon_exterior": polygon, "polygon_fit": polygons,
    "similarity": similar, "exact_trig": exact,
    "sequences": sequence, "value_table": values,
    "probability": chance_givens.drawing,
    "probability_tree": chance_givens.tree,
    "averages_table": lambda figure: (
        chance_givens.table(figure) | data_givens.table(figure["rows"])),
    "averages_towers": data_givens.towers, "statistics": data_givens.drawing,
    # Their sides and angles are found with the words, by trig_givens.
    "triangle_geometry": lambda figure: set(),
    "triangle_comparison": lambda figure: set(),
    # A ratio question carries its numbers, so ratio_givens reads those.
    "ratio": lambda figure: set(),
    # The words say what is done to the shape, so transform_givens reads both.
    "transform": lambda figure: set(),
    "vectors": lambda figure: set(),               # and so does vector_givens
    **quadratic_givens.FIGURES, **angle_givens.FIGURES,
    **fraction_givens.FIGURES, **perimeter_givens.FIGURES,
}
TRIANGLES = ("right_triangle", "right_trapezium", "triangle_geometry",
             "triangle_comparison", "bearing_map", "composite_geometry")


# ---- Words -------------------------------------------------------------

def words(text, wanted):
    plain = text.replace("−", "-")
    facts = set()
    for reader in (chance_givens, data_givens, angle_givens):
        if wanted is None or wanted & reader.KINDS:
            facts |= reader.words(plain)
    for name in NAMED.findall(plain):
        facts.add(("polygon", WORDS[name.lower()]))
    for sides in re.findall(r"\b(\d+)(?:-sided| sides)\b", plain):
        facts.add(("polygon", int(sides)))
    if re.search(r"\b(?:a|the) (?:regular )?square\b(?! (?:of|root|number|metre|"
                 r"centimetre|unit))", plain, re.I):
        facts.add(("polygon", 4))
    edges = re.search(r"\bcuboid (?:measures|has edges) (\d+)(?:,| by) (\d+)"
                      r"(?: and| by) (\d+)\b", plain)
    if edges:
        facts.add(("cuboid",) + tuple(sorted(map(int, edges.groups()))))
    angle = re.search(r"\bangle of (\d+)° and an arc of (\d+)π", plain)
    if angle:
        facts.add(("arc and angle", int(angle[2]), int(angle[1])))
    # A ladder, a ramp or a string: how long it is, and its angle.
    sloping = re.search(r"\b(\d+) m long\b", plain)
    angle = re.search(r"\bat (\d+)° to\b", plain)
    if sloping and angle:
        facts.add(("hypotenuse", int(sloping[1]), int(angle[1])))
    for a, b in re.findall(r"(\d+)² \+ (\d+)²", plain):
        facts |= right_triangle(Fraction(a), Fraction(b))
    match = re.search(r"\bsides (\d+), (\d+) and (\d+)\b", plain)
    if match:
        one, two, longest = sorted(map(Fraction, match.groups()))
        if one ** 2 + two ** 2 == longest ** 2:
            facts |= right_triangle(one, two)
    corners = re.findall(r"\((-?\d+), (-?\d+)\)", plain)
    if len(corners) == 2:
        facts |= apart(*corners)
        if re.search(r"\bline\b", plain, re.I):
            facts |= line_through(*corners)
    for side in re.findall(r"\by = ([-+/().\dx ]*[\dx])(?![\w²³(])", plain):
        found = linear(side.rstrip(". "))
        facts |= line(*found) if found else set()
    for rule in re.findall(r"\bnth term (?:of (?:a|the|this) sequence )?(?:of |is )?"
                           r"([-+/().\dn ]*[\dn])(?![\w²³(])", plain):
        found = linear(rule, "n")
        if found and found[0]:
            facts.add(("sequence", tidy(sum(found)), tidy(found[0])))
    facts |= listed(plain)
    sector = re.search(r"\bsector\b", plain, re.I)
    if sector:
        angles = re.findall(r"\bangle (?:of|is) (\d+)°", plain)
        radii = re.findall(r"\bradius (?:of|is) (\d+)", plain)
        facts |= {("sector angle", int(angle)) for angle in angles}
        facts |= {("sector", int(angle), int(radius))
                  for angle in angles for radius in radii}
    for factor in re.findall(r"\bscale factor (?:of )?(\d+)\b", plain):
        facts |= scale(1, int(factor))
    for factor in re.findall(r"\blengths?\b[^.]*?\b(\d+) times\b", plain):
        facts |= scale(1, int(factor))
    for word, factor in (("doubled", 2), ("halved", 2), ("tripled", 3)):
        if re.search(r"\b(?:length|edge|side)\b[^.]*\b%s\b" % word, plain):
            facts |= scale(1, factor)
    return facts


def givens(question, wanted=None):
    """Everything the question gives, in words and on the page.

    wanted is a set of kinds, such as {"sequence", "line"}. Every fact of those
    kinds is found, and a reader that can give none of them is skipped, which is
    much quicker. Other kinds may be missing, so only look for these."""
    said = " ".join(str(line) for line in question.get("prompt", ()))
    facts = words(said, wanted)
    figure = question.get("figure") or question.get("stage_figure")
    if figure and figure.get("kind") == "right_triangle" and "right" not in figure:
        figure = None                    # its sides are in x. Nothing to read
    reader = READERS.get(figure.get("kind")) if figure else None
    facts |= reader(figure) if reader else set()
    plain = said.replace("−", "-")
    drawn = bool(figure) and figure.get("kind") in TRIANGLES
    if wanted is None or wanted & trig_givens.KINDS:
        facts |= trig_givens.words(plain, drawn)
    if drawn:
        facts |= trig_givens.drawing(figure, plain)
        if wanted is None or wanted & circle_givens.KINDS:
            facts |= circle_givens.drawing(figure, plain)
    if wanted is None or wanted & quadratic_givens.KINDS:
        facts |= quadratic_givens.words([
            str(line).replace("−", "-") for line in question.get("prompt", ())])
    facts |= ratio_givens.facts(question)
    if wanted is None or wanted & similar_givens.KINDS:
        facts |= similar_givens.facts(question)
    if wanted is None or wanted & vector_givens.KINDS:
        facts |= vector_givens.facts(question)
    if wanted is None or wanted & transform_givens.KINDS:
        facts |= transform_givens.facts(question)
    return facts | chance_givens.asked(said, facts)
