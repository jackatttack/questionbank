"""What a perimeter question gives: the lengths that are written on its shape.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("rectangle", "2x + 3", "x + 2")     its two sides, in either order
    ("corner", "2x + 1", "x + 3")        a rectangle with a corner cut out. Its
                                         whole width, and one part of it. The
                                         other part gives the same fact
    ("cut-out", "23", "13", "x")         a gap in the top edge. The width, the
                                         height, and how deep the gap is
    ("equal", ("9", "2x - 1"), ("12", "x + 6"))    two with equal perimeters
    ("half circle", "3x")                its radius
    ("rounded end", "11", "3x")          a rectangle with half a circle on it

The perimeter itself is not here. Two questions that differ only in that have
the same working until the last few lines, so they count as the same.
"""

import re


def plain(label):
    return str(label).replace("−", "-").strip()


def linear(label):
    """(2, 1) from "2x + 1", or None."""
    text = plain(label).replace(" ", "")
    found = re.fullmatch(r"(?:([-+]?\d*)x)?([-+]?\d+)?", text)
    if not text or not found:
        return None
    many = found[1]
    many = 0 if many is None else int(many + "1" if many in ("", "+", "-") else many)
    return many, int(found[2] or 0)


def written(many, more):
    front = {0: "", 1: "x", -1: "-x"}.get(many, "%dx" % many)
    if not front or not more:
        return front or str(more)
    return "%s %s %d" % (front, "-" if more < 0 else "+", abs(more))


def one(figure):
    labels = {name: plain(words) for name, words in figure["labels"].items()}
    shape = figure["shape"]
    if shape == "rectangle":
        return {("rectangle",) + tuple(sorted((labels["width"],
                                               labels["height"])))}
    if shape == "corner":
        whole, part = linear(labels["width"]), linear(labels["cut_width"])
        rest = [written(whole[0] - part[0], whole[1] - part[1])] if (
            whole and part) else []
        return {("corner", labels["width"], piece)
                for piece in [labels["cut_width"]] + rest}
    if shape == "notch":
        return {("cut-out", labels["width"], labels["height"], labels["depth"])}
    if shape == "semicircle":
        return {("half circle", labels["radius"])}
    if shape == "single_cap":
        return {("rounded end", labels["straight_length"], labels["radius"])}
    return set()


def two(figure):
    shapes = [shape for shape in figure["shapes"] if shape["shape"] == "rectangle"]
    if len(shapes) < 2:
        return set()
    return {("equal",) + tuple(sorted(tuple(sorted(map(plain, (
        shape["labels"]["width"], shape["labels"]["height"])))) for shape in shapes))}


FIGURES = {"perimeter": one, "curved_boundary": one, "perimeter_pair": two}
