"""What an angles or bearings question gives, and which angle it wants.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("on a line", 49, 64)          the angles that are known on a straight line
    ("opposite", 57)               two lines cross. 57° is given, and the angle
                                   that is wanted is across from it
    ("beside", 57)                 the same, but the one wanted is next to it
    ("corresponding", 60)          a line across two parallel lines. The angle
    ("alternate", 60)              that is given, and where the one that is
    ("co-interior", 60)            wanted sits
    ("other pair", 60)             such as two that are both outside
    ("every angle", 60)            the same drawing, and more than one is wanted
    ("two crossing lines", 53, 72) two of them across the same parallel lines
    ("apex", 72)                   an isosceles triangle, given its top angle
    ("far angles", 43, 66)         a triangle with a side extended at the other
                                   corner
    ("bend", 34, 39)               between parallel lines, from each one to the
                                   bend. 141° there is the same bend as 39°
    ("triangle between", 51, 68)   a triangle with its base on one parallel line
                                   and its top on the other
    ("rectangle diagonals", 37)    with either side. 53° is the same rectangle
    ("expressions", "2x + 6", "3x + 24")     two angles written in x
    ("west of north", 36)
    ("bearing", 59)                a bearing that is given
    ("two legs", 52, 126)          A to B, then B to C
    ("one leg", 16, 60)            how far, and its bearing

diagram_givens.givens calls these. A drawing is measured from its own points,
so that a label in another place, or a page turned round, reads the same.
"""

from fractions import Fraction
from math import atan2, degrees, dist, isclose
import re

NUMBER = r"\d+(?:\.\d+)?"
KINDS = {"on a line", "opposite", "beside", "corresponding", "alternate",
         "co-interior", "other pair", "every angle", "two crossing lines", "apex",
         "far angles", "bend", "triangle between", "rectangle diagonals",
         "expressions", "west of north", "bearing", "two legs", "one leg"}


def size(label):
    """57 from "57°", or None for x, U1 and (3x + 6)°."""
    found = re.fullmatch(r"\s*0*(%s)\s*°?\s*" % NUMBER, str(label))
    if not found:
        return None
    value = Fraction(found[1])
    return int(value) if value.denominator == 1 else value


def in_x(label):
    """"3x + 6" from "(3x + 6)°", or None for a number or a plain name."""
    text = str(label).replace("−", "-").strip("()° ")
    return text if re.fullmatch(r"\d*x(?: [-+] \d+)?|\d+ [-+] \d*x", text) else None


def expressions(labels):
    found = [text for text in map(in_x, labels) if text]
    return ({("expressions",) + tuple(sorted(found))}
            if len(found) == 2 and found != ["x", "x"] else set())


# ---- Rays from one point -----------------------------------------------

def rays(figure):
    arcs = figure.get("arcs", ())
    known = [(arc, 90 if arc.get("right") else size(arc.get("label")))
             for arc in arcs]
    facts = expressions(arc.get("label") for arc in arcs)
    given = [value for _, value in known if value]
    if (len(arcs) > 2 and given and sum(arc["sweep"] for arc in arcs) == 180):
        facts.add(("on a line",) + tuple(sorted(given)))
    turns = sorted(ray % 360 for ray in figure["rays"])
    if len(turns) == 4 and turns[2] - turns[0] == turns[3] - turns[1] == 180:
        for arc, value in known:
            for other, nothing in known if value else ():
                if nothing is None:
                    apart = (other["start"] - arc["start"]) % 360
                    facts.add(("opposite" if apart == 180 else "beside", value))
    return facts


# ---- Parallel lines ----------------------------------------------------

def parallel(figure):
    """1 to 4 go clockwise round a crossing from the top right. U is the upper
    crossing and L the lower, so U2, U3, L1 and L4 are between the lines."""
    labels = {name: label for name, label in figure["labels"].items() if label}
    facts = expressions(labels.values())
    given = {name: size(label) for name, label in labels.items() if size(label)}
    wanted = [name for name in labels if name not in given]
    if figure.get("parallels") != 2 or len(given) != 1 or not figure.get("marks"):
        return facts
    (name, value), = given.items()
    if len(wanted) != 1:
        return facts | {("every angle", value)}
    other, inside = wanted[0], {"U2", "U3", "L1", "L4"}
    places = {name[1], other[1]}
    if name[0] == other[0]:
        kind = "opposite" if places in ({"1", "3"}, {"2", "4"}) else "beside"
    elif name[1] == other[1]:
        kind = "corresponding"
    elif {name, other} <= inside:
        kind = "alternate" if places in ({"1", "3"}, {"2", "4"}) else "co-interior"
    else:
        kind = "other pair"
    return facts | {(kind, value)}


def crossings(figure):
    return {("two crossing lines",) + tuple(sorted(
        (figure["acute1"], figure["acute2"])))}


# ---- Triangles ---------------------------------------------------------

def triangle(figure):
    """Its corners are A, B and C. A side is extended at C. ticks name the
    corner before each equal side, so 0 and 2 meet at A."""
    labels = [size(label) for label in figure["labels"]]
    facts = expressions(figure["labels"])
    if sorted(figure.get("ticks", ())) == [0, 2] and labels[0]:
        facts.add(("apex", labels[0]))
    if figure.get("extend_c") and labels[0] and labels[1]:
        facts.add(("far angles",) + tuple(sorted(labels[:2])))
    return facts


# ---- Named points ------------------------------------------------------

def turn(points, a, corner, b):
    (x, y), (u, v), (p, q) = (points[name] for name in (corner, a, b))
    found = abs(degrees(atan2(v - y, u - x) - atan2(q - y, p - x))) % 360
    return round(min(found, 360 - found), 3)


def whole(value):
    return round(value) if isclose(value, round(value), abs_tol=.02) else value


def on_line(points, name, ends):
    (x, y), (a, b), (c, d) = points[name], *(points[end] for end in ends)
    return abs((c - a) * (y - b) - (d - b) * (x - a)) < 1e-6 * max(
        dist((a, b), (c, d)), 1)


def named(figure):
    points = figure.get("points", {})
    labels = [angle.get("label") for angle in figure.get("angles", ())]
    facts = expressions(labels)
    known = [angle["vertices"] for angle in figure.get("angles", ())
             if size(angle.get("label"))]
    edges = [set(segment["ends"]) for segment in figure.get("segments", ())
             if segment.get("role") != "guide"]
    for group in figure.get("parallels", ()):
        for one in group["edges"]:
            for two in group["edges"]:
                facts |= between(points, edges, one, two, known)
    return facts | rectangle(points, edges, known)


def between(points, edges, one, two, known):
    """A bend, or a triangle, between two parallel lines."""
    if one == two or len(known) < 2:
        return set()
    facts = set()
    top = {name for name in points if on_line(points, name, one)}
    foot = {name for name in points if on_line(points, name, two)}
    joined = lambda name, line: sorted(
        other for edge in edges if name in edge for other in edge - {name}
        if other in line)
    slope = lambda corner, bend, line: min(
        (lambda found: min(found, 180 - found))(turn(points, end, corner, bend))
        for end in line if end != corner)
    for name in points:
        up, down = joined(name, top), joined(name, foot)
        if name not in top | foot and len(up) == len(down) == 1:
            facts.add(("bend",) + tuple(sorted(map(whole, (
                slope(up[0], name, one), slope(down[0], name, two))))))
        if name in top and len(down) == 2 and not set(down) & top:
            b, c = down
            facts.add(("triangle between",) + tuple(sorted(map(whole, (
                turn(points, name, b, c), turn(points, name, c, b))))))
    return facts


def rectangle(points, edges, known):
    if not {"A", "B", "C", "D"} <= set(points) or not (
            {"A", "C"} in edges and {"B", "D"} in edges) or not known:
        return set()
    if any(not isclose(turn(points, *corner), 90, abs_tol=.01)
           for corner in ("DAB", "ABC", "BCD")):
        return set()
    found = turn(points, "B", "A", "C")
    return {("rectangle diagonals", whole(min(found, 90 - found)))}


# ---- Bearings ----------------------------------------------------------

def compass(figure):
    small, facts = figure.get("small") or {}, set()
    if small.get("from") == 0 and size(small.get("label")) and any(
            ray["bearing"] > 180 for ray in figure.get("rays", ())):
        facts.add(("west of north", size(small["label"])))
    return facts


def journey(figure):
    return {("bearing", size(turn["label"])) for turn in figure.get("turns", ())
            if turn.get("directed") and size(turn.get("label")) is not None}


# ---- Words -------------------------------------------------------------

def words(plain):
    facts, number = set(), "(%s)" % NUMBER
    legs = re.findall(r"\bon a bearing of (\d{3})°", plain)
    facts |= {("bearing", int(leg)) for leg in legs}
    facts |= {("bearing", int(leg)) for leg in re.findall(
        r"\bbearing of [A-Z] from [A-Z] is (\d{3})°", plain)}
    if len(legs) == 2:
        facts.add(("two legs",) + tuple(map(int, legs)))
    for far, leg in re.findall(
            r"\b%s km on a bearing of (\d{3})°" % number, plain):
        facts.add(("one leg", size(far), int(leg)))
    for found in re.findall(r"\b%s° west of north" % number, plain):
        facts.add(("west of north", size(found)))
    for found in re.findall(r"\b(?:apex angle|apex angle [A-Z] =) (?:of )?%s°"
                            % number, plain):
        if "sosceles" in plain or "AB = AC" in plain:
            facts.add(("apex", size(found)))
    pair = re.search(r"\b(?:angles|are) (\d*x(?: [-+] \d+)?) and "
                     r"(\d*x(?: [-+] \d+)?)(?= |\.|$)", plain)
    if pair:
        facts |= expressions(pair.groups())
    return facts


FIGURES = {
    "angle_rays": rays, "parallel_lines": parallel, "parallel_multi": crossings,
    "angle_triangle": triangle, "bearing_compass": compass,
    "bearing_map": journey,
    # A page to draw on, an angle to measure, and shapes whose words say it all.
    **dict.fromkeys(("bearing_canvas", "angle_pair", "parallel_quad"),
                    lambda figure: set()),
}
