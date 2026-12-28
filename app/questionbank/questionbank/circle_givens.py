"""What a circle diagram gives, and which angle or length it wants.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("in a semicircle", 34)        a triangle on a diameter, given one of the
                                   two smaller angles. 56 is the same triangle
    ("same segment", 47)           given one angle, find another that stands on
                                   the same chord, on the same side
    ("opposite", 47)               the same, but across the chord
    ("chord", 20, 21, 29)          centre to chord, half the chord, the radius
    ("tangent and chord", 38)      the radius and the chord. 52 is the same one
    ("tangent length", 19)         one of two tangents from a point
    ("two tangents", 66)           the angle between them, and a base angle
    ("alternate", 53)              from the tangent to the triangle, or back
    ("other ray", 66)              the angle on the wrong side of the tangent
    ("inside point", 47)           one corner of the triangle is not on the circle
    ("double, then radii", 58)     an angle on the circle and one in triangle
                                   OAB. The one on the circle is always named
    ("parallel tangent", 47)       the tangent is parallel to a chord
    ("on a diameter", 9, 40, 41)   the three sides, when two are given

Everything is measured from the points, so the letters and a turned page make
no difference. An angle may be given in words, as in "Angle TAB = 48°".
"""

from math import atan2, degrees, dist, isclose
import re

KINDS = {"in a semicircle", "same segment", "opposite", "chord",
         "tangent and chord", "tangent length", "two tangents", "alternate",
         "other ray", "inside point", "double, then radii", "parallel tangent",
         "on a diameter"}
LENGTH = re.compile(r"(\d+(?:\.\d+)?) cm")


def whole(value):
    return round(value) if isclose(value, round(value), abs_tol=.01) else round(
        value, 3)


class Circle:
    """The points of one diagram, sorted into what they are."""

    def __init__(self, figure):
        self.at = figure["points"]
        centre, edge = figure["circles"][0]
        self.centre, self.radius = centre, dist(self.at[centre], self.at[edge])
        self.rim = {name for name, place in self.at.items()
                    if isclose(dist(place, self.at[centre]), self.radius,
                               abs_tol=.001)}

    def size(self, a, corner, b):
        (x, y), (u, v), (p, q) = (self.at[name] for name in (corner, a, b))
        found = abs(degrees(atan2(v - y, u - x) - atan2(q - y, p - x))) % 360
        return whole(min(found, 360 - found))

    def touches(self, corner, end):
        """Whether the line from corner, on the circle, is a tangent."""
        return (corner in self.rim and end not in self.rim and end != self.centre
                and self.size(self.centre, corner, end) == 90)

    def diameter(self, a, b):
        return {a, b} <= self.rim and isclose(
            dist(self.at[a], self.at[b]), 2 * self.radius, abs_tol=.001)

    def same_side(self, a, b, one, two):
        (x, y), (u, v) = self.at[a], self.at[b]
        side = [(u - x) * (self.at[p][1] - y) - (v - y) * (self.at[p][0] - x)
                for p in (one, two)]
        return side[0] * side[1] > 0


def named(figure, plain):
    """Two lists of (end, corner, end): the angles given, and those wanted."""
    given, wanted = [], []
    for angle in figure.get("angles", ()):
        if not angle.get("reflex"):
            number = re.match(r"\d", str(angle.get("label") or ""))
            (given if number else wanted).append(tuple(angle["vertices"]))
    points = figure["points"]
    for name in re.findall(r"\bangle ([A-Z]{3}) (?:=|is) \d+°", plain, re.I):
        if set(name) <= set(points):
            given.append(tuple(name))
    for name in re.findall(r"\bfind (?:the size of )?angle ([A-Z]{3})\b", plain,
                           re.I):
        if set(name) <= set(points):
            wanted.append(tuple(name))
    known = {(frozenset((a, b)), c) for a, c, b in given}
    return given, [(a, c, b) for a, c, b in wanted
                   if (frozenset((a, b)), c) not in known]


def pair(circle, one, two):
    """What joins an angle that is given to one that is wanted."""
    (a, c, b), (d, f, e) = one, two
    size, rim = circle.size(a, c, b), circle.rim
    ends, others = {a, b}, {d, e}
    facts = set()
    if {a, b, c, f} <= rim and c != f and ends == others:
        near = circle.same_side(a, b, c, f)
        facts.add(("same segment" if near else "opposite", size))
    if {a, b, c, d, e, f} <= rim and c != f and ends | {c} == others | {f}:
        if circle.diameter(c, f):
            facts.add(("in a semicircle", min(size, 90 - size)))
    if c == f and circle.centre in ends | others:
        far = (ends | others) - {circle.centre} - rim
        if len(ends & others) == 1 and ends & others <= rim and any(
                circle.touches(c, end) for end in far):
            facts.add(("tangent and chord", min(size, 90 - size)))
    for (p, corner, q), (u, other, v) in ((one, two), (two, one)):
        line = [end for end in (p, q) if circle.touches(corner, end)]
        if len(line) == 1 and {u, v, other} <= rim:
            chord = {corner} | ({p, q} - set(line))
            if chord == {u, v}:
                same = circle.size(u, other, v) == circle.size(p, corner, q)
                facts.add(("alternate" if same else "other ray", size))
        if (corner in rim and {p, q} <= rim and circle.centre in (u, v)
                and {u, v, other} - {circle.centre} == {p, q}):
            facts.add(("double, then radii", circle.size(p, corner, q)))
        if circle.touches(p, corner) and circle.touches(q, corner) and (
                {u, v, other} == {p, q, corner}):
            facts.add(("two tangents", circle.size(p, corner, q)))
    return facts


def lengths(circle, figure, plain):
    facts, at, radius = set(), circle.at, circle.radius
    printed = [found for text in [plain] + [
        str(side.get("label") or "") for side in figure.get("segments", ())]
        for found in LENGTH.findall(text)]
    if not printed:
        return facts
    for side in figure.get("segments", ()):
        a, b = side["ends"]
        for p, touch in ((a, b), (b, a)):
            value = LENGTH.match(str(side.get("label") or ""))
            others = [name for name in circle.rim - {touch}
                      if circle.touches(name, p)]
            if value and circle.touches(touch, p) and others:
                facts.add(("tangent length", whole(float(value[1]))))
    values = {float(value) for value in printed}
    names = sorted(circle.rim)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            half = dist(at[a], at[b]) / 2
            if circle.diameter(a, b):
                for c in circle.rim - {a, b}:
                    sides = [dist(at[a], at[c]), dist(at[b], at[c]), 2 * radius]
                    if sum(min(abs(s - v) for v in values) < .001
                           for s in sides + [radius]) >= 2:
                        facts.add(("on a diameter",) + tuple(
                            sorted(map(whole, sides))))
            elif len(names) == 2 or "M" in at:
                away = max(radius ** 2 - half ** 2, 0) ** .5
                found = [any(abs(way - v) < .001 for v in values for way in ways)
                         for ways in ((away,), (half, 2 * half),
                                      (radius, 2 * radius))]
                if sum(found) >= 2:
                    facts.add(("chord",) + tuple(map(whole, (away, half, radius))))
    return facts


def drawing(figure, plain):
    if figure.get("kind") != "composite_geometry" or not figure.get("circles"):
        return set()
    circle = Circle(figure)
    given, wanted = named(figure, plain)
    facts = lengths(circle, figure, plain)
    for one in given:
        for two in wanted:
            facts |= pair(circle, one, two)
        a, corner, b = one
        line = [end for end in (a, b) if circle.touches(corner, end)]
        chord = [end for end in (a, b) if end in circle.rim]
        if line and chord:
            size = circle.size(*one)
            sides = [set(side["ends"]) for side in figure.get("segments", ())]
            if any({corner, name} in sides and {chord[0], name} in sides
                   for name in set(circle.at) - circle.rim - {circle.centre}):
                facts.add(("inside point", size))
            if any(line[0] in edge for group in figure.get("parallels", ())
                   for edge in group["edges"]):
                facts.add(("parallel tangent", min(size, 180 - size)))
    return facts
