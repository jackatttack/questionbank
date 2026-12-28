"""What a trigonometry question gives: the sides and angles of its triangles.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("ratio", "sin", 37, "x", 19)       sin 37° = x/19, from a labelled
                                        right-angled triangle or an equation
    ("inverse", "tan", 4/5)             tan θ = 4/5, or 12/15, or 0.8
    ("two angles and a side", 42, 11, 68)     11 is opposite 42°, and 68° is
                                              another angle
    ("two sides and an angle", 68, 14, 9)     14 is opposite 68°, and 9 is
                                              another side
    ("arms", 60, 8, 13)                 two sides, and the angle between them
    ("three sides", 8, 13, 16)
    ("area and arm", 26, 13, 30)        the area, one side, and the angle
                                        between it and the side that is wanted

diagram_givens.givens calls these. A triangle in a larger drawing is found
too, and so is one that is only described. An angle that follows from the
other two counts as given, and so does a right angle.
"""

from fractions import Fraction
from itertools import combinations, permutations
from math import acos, atan2, degrees, dist, isclose
import re

NUMBER = r"\d+(?:\.\d+)?"
UNIT = r" ?(?:mm|cm|km|m)\b(?!²)"
# Everything words() can give. diagram_givens skips it for a card that wants
# none of these.
KINDS = {"ratio", "inverse", "two angles and a side", "two sides and an angle",
         "arms", "three sides", "area and arm"}
RATIOS = {("opposite", "hypotenuse"): "sin", ("adjacent", "hypotenuse"): "cos",
          ("opposite", "adjacent"): "tan"}


def number(text):
    """13 from "13 cm" or "13°", or None for x and for words."""
    found = re.fullmatch(r"\s*(%s)(?:%s|°)?\s*" % (NUMBER, UNIT), str(text))
    if not found:
        return None
    value = Fraction(found[1])
    return int(value) if value.denominator == 1 else value


# ---- Any triangle ------------------------------------------------------

def triangle(sides, angles):
    """sides and angles each hold three values, and None for one that is not
    known. Side i is opposite angle i."""
    angles = list(angles)
    if angles.count(None) == 1:
        gap = angles.index(None)
        angles[gap] = 180 - sum(angle for angle in angles if angle)
    facts = set()
    for i, j, k in permutations(range(3)):
        if angles[i] and sides[i]:
            if angles[j]:
                facts.add(("two angles and a side", angles[i], sides[i], angles[j]))
            if sides[j]:
                facts.add(("two sides and an angle", angles[i], sides[i], sides[j]))
        if angles[i] and sides[j] and sides[k]:
            facts.add(("arms", angles[i]) + tuple(sorted((sides[j], sides[k]))))
    if all(sides):
        facts.add(("three sides",) + tuple(sorted(sides)))
    return facts


def along(points, corner, one, two):
    """Whether two points are in the same direction from a corner."""
    if one == two:
        return True
    if not points:
        return False
    (x, y), a, b = (points[name] for name in (corner, one, two))
    ways = [atan2(p[1] - y, p[0] - x) for p in (a, b)]
    return isclose(ways[0], ways[1], abs_tol=1e-6)


def in_line(points, corner, one, two):
    if not points:
        return one == two
    return abs(turn(points[corner], points[one], points[two])) < 1e-6


def network(names, points, sides, angles, area=None):
    """Every triangle among named points. sides has {two names: length} and
    angles has [(one arm, corner, other arm, size)]."""
    facts = set()
    for three in combinations(names, 3):
        if points and abs(turn(*(points[name] for name in three))) < 1e-9:
            continue                                    # they are in a line
        lengths, sizes = [], []
        for name in three:
            one, two = (other for other in three if other != name)
            lengths.append(sides.get(frozenset((one, two))))
            sizes.append(next((size for a, corner, b, size in angles
                               if corner == name and (
                                   along(points, name, one, a)
                                   and along(points, name, two, b)
                                   or along(points, name, one, b)
                                   and along(points, name, two, a))), None))
            if sizes[-1] is None and any(
                    size == 90 and corner == name and (
                        in_line(points, name, one, a)
                        and in_line(points, name, two, b)
                        or in_line(points, name, one, b)
                        and in_line(points, name, two, a))
                    for a, corner, b, size in angles):
                sizes[-1] = 90            # the other side of a right angle
        facts |= triangle(lengths, sizes)
        for i in range(3) if area else ():
            for j in range(3):
                if i != j and sizes[i] and lengths[j]:
                    facts.add(("area and arm", area, lengths[j], sizes[i]))
    return facts


def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


# ---- Figures -----------------------------------------------------------

def right_triangle(figure):
    """One right-angled triangle, with its marked angle."""
    right, marked = figure["right"], figure.get("reference")
    if marked is None:
        return set()
    angle, labels = number(figure.get("angle_label")), {}
    for side in figure["sides"]:
        name = ("hypotenuse" if right not in side["ends"] else
                "adjacent" if marked in side["ends"] else "opposite")
        labels[name] = side.get("label")
    return ratios(labels, angle)


def ratios(labels, angle):
    facts = set()
    for (top, bottom), name in RATIOS.items():
        one, two = labels.get(top), labels.get(bottom)
        if not one or not two:
            continue
        above, below = number(one), number(two)
        if above and below:
            facts.add(("inverse", name, Fraction(above) / Fraction(below)))
        elif angle and (above or below):
            facts.add(("ratio", name, angle, above or "x", below or "x"))
    return facts


def trapezium(figure):
    """The triangle left when the rectangle is cut away."""
    labels = figure["labels"]
    base, short = number(labels.get("base")), number(labels.get("short"))
    angle = number((figure.get("angle") or {}).get("label"))
    run = base - short if base and short else None
    if not (run and angle):
        return set()
    return ratios({"adjacent": str(run), "opposite": labels.get("height", "x"),
                   "hypotenuse": labels.get("slope", "x")}, angle)


def named(figure, said):
    """The points, sides and angles of a drawing with letters on it, together
    with what its words say about them."""
    kind = figure["kind"]
    points, sides, angles = figure.get("points"), {}, []
    if kind == "triangle_geometry":
        names = figure["vertices"]
        for vertex, label in figure["sides"].items():
            sides[frozenset(set(names) - {vertex})] = number(label)
        for vertex in names:
            one, two = (name for name in names if name != vertex)
            size = 90 if vertex in figure["rights"] else number(
                figure["angles"].get(vertex))
            if size:
                angles.append((one, vertex, two, size))
    elif kind == "bearing_map":
        points = {place["name"]: (place["x"], place["y"])
                  for place in figure["places"]}
        for one, corner, two in permutations(points, 3):
            if one < two:
                angles.append((one, corner, two, round(
                    opening(points[one], points[corner], points[two]), 1)))
    else:
        for segment in figure.get("segments", ()):
            sides[frozenset(segment["ends"])] = number(segment.get("label"))
        for angle in figure.get("angles", ()):
            size = number(angle.get("label"))
            if size:
                angles.append((*angle["vertices"], size))
        angles += [(*corners, 90) for corners in figure.get("rights", ())]
    names = list(points)
    told, turns = letters(said)
    return names, points, {**sides, **told}, angles + turns


def opening(one, corner, two):
    a, b, c = dist(corner, two), dist(corner, one), dist(one, two)
    return degrees(acos(max(-1, min(1, (a * a + b * b - c * c) / (2 * a * b)))))


def drawing(figure, said=""):
    kind = figure["kind"]
    if kind == "right_triangle":
        return right_triangle(figure)
    if kind == "right_trapezium":
        return trapezium(figure)
    if kind == "triangle_comparison":
        return set().union(*(drawing(one, said) for one in figure["figures"]))
    return network(*named(figure, said), area_in(said))


# ---- Words -------------------------------------------------------------

def area_in(said):
    found = re.search(r"\barea\b[^.]*? is (%s) (?:cm|m|km)²" % NUMBER, said)
    return number(found[1]) if found else None


def letters(said):
    """Sides and angles by their letters: AB = 12 km, and angle ABC = 48°."""
    sides = {frozenset(ends): number(size) for ends, size in re.findall(
        r"\b([A-Z]{2}) = (%s)%s" % (NUMBER, UNIT), said)}
    sides.update((frozenset(ends), number(size)) for size, *ends in re.findall(
        r"\b(%s)%s from ([A-Z]) to ([A-Z])\b" % (NUMBER, UNIT), said))
    angles = [(*corners, number(size)) for corners, size in re.findall(
        r"\b[Aa]ngle ([A-Z]{3}) (?:=|is) (%s)°" % NUMBER, said)]
    three = re.search(r"\btriangle ([A-Z]{3})\b", said)
    if three:
        for corner, size in re.findall(
                r"\b[Aa]ngle ([A-Z]) (?:=|is) (%s)°" % NUMBER, said):
            if corner in three[1]:
                one, two = three[1].replace(corner, "")
                angles.append((one, corner, two, number(size)))
    for a, b in re.findall(r"\b([A-Z]{2}) = ([A-Z]{2})\b(?! =)", said):
        one, two = frozenset(a), frozenset(b)
        if sides.get(one) or sides.get(two):
            sides[one] = sides[two] = sides.get(one) or sides.get(two)
    return sides, angles


def equations(plain):
    """sin(35°) = x/12, x/sin(60°) = 8/sin(40°), and longer formulas."""
    facts, value = set(), "(%s|x)" % NUMBER
    for name, angle, one, two in re.findall(
            r"\b(sin|cos|tan)\((%s)°\) = %s/%s" % (NUMBER, value, value), plain):
        above, below = number(one), number(two)
        if bool(above) != bool(below):
            facts.add(("ratio", name, number(angle), above or "x", below or "x"))
    for name, one, two in re.findall(
            r"\b(sin|cos|tan)\([θx]\) = (%s)(?:/(%s))?" % (NUMBER, NUMBER), plain):
        facts.add(("inverse", name, Fraction(one) / Fraction(two or 1)))
    pair = r"%s/sin\((%s)°\)" % (value, NUMBER)
    for one, a, two, b in re.findall(r"%s = %s" % (pair, pair), plain):
        for side, angle, other in ((one, a, b), (two, b, a)):
            if number(side):
                facts.add(("two angles and a side", number(angle), number(side),
                           number(other)))
    for other, angle, side in re.findall(
            r"sin\(x\)/(%s) = sin\((%s)°\)/(%s)" % (NUMBER, NUMBER, NUMBER), plain
            ) + [(a, c, b) for a, b, c in re.findall(
                r"(%s)/sin\(x\) = (%s)/sin\((%s)°\)" % (NUMBER, NUMBER, NUMBER),
                plain)]:
        facts.add(("two sides and an angle", *map(number, (angle, side, other))))
    for one, two, angle in re.findall(
            r"\b(%s) × (%s) × (?:sin|cos)\((%s)°\)" % (NUMBER, NUMBER, NUMBER),
            plain):
        facts.add(("arms", number(angle), *sorted(map(number, (one, two)))))
    return facts


def described(plain):
    """A triangle with no letters and no drawing."""
    facts = set()
    size = r"(%s)%s" % (NUMBER, UNIT)
    three = re.search(r"\bsides of %s, %s and %s" % (size, size, size), plain)
    if three:
        facts.add(("three sides", *sorted(map(number, three.groups()))))
    two = re.search(r"\b%s(?: long)? and (?:the other is )?%s" % (size, size), plain)
    both = re.search(r"\btwo sides of %s" % size, plain)
    arms = two.groups() if two else (both[1], both[1]) if both else ()
    between = re.search(r"\bangle\b[^.]*? (?:between|of)\b[^.]*?(%s)°" % NUMBER,
                        plain)
    if arms and between and not three:
        facts.add(("arms", number(between[1]), *sorted(map(number, arms))))
    area = area_in(plain)
    side = re.search(r"\bOne side is %s" % size, plain)
    if area and side and between:
        facts.add(("area and arm", area, number(side[1]), number(between[1])))
    return facts


def words(plain, drawn=False):
    facts = equations(plain) | described(plain)
    sides, angles = letters(plain)
    if not drawn and sides and angles:
        names = sorted(set("".join("".join(ends) for ends in sides))
                       | {name for angle in angles for name in angle[:3]})
        facts |= network(names, None, sides, angles, area_in(plain))
    return facts
