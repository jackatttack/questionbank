"""The drawings on facts cards, made from each ladder's own figures.

Role: content · Part of: questionbank/facts · Pure

    draw("star_trek")               -> (ladder, figure) for the facts page
    draw("star_trek", recall=True)  -> the same with the answers as ?

Every function takes hide. Wrap a label in hide() when it gives the fact
away: it prints as it is on the facts page and as ? on the recall page. A
picture that would show the answer another way, such as a right angle mark,
should leave that out when hide.recall is true.

A figure is an ordinary public figure, exactly as a question carries it,
and ladder says whose drawing code prints it. Nothing here draws.
"""

import math

from .. import circle_tangents as tangents
from .. import circle_theorems as circles
from .. import exact_trig_work as special
from .. import geometry_constructions as geo
from .. import similarity_work as similar
from .. import transform_work as moves
from .. import vector_work as routes
from .. import statistics_work as stats
from ..circle_theorems import given, wanted
from ..geometry_figure import figure, segment
from ..pythagoras import cuboid as solid


class Hide:
    def __init__(self, recall):
        self.recall = recall

    def __call__(self, label):
        return "?" if self.recall else label


PICTURES = {}


def picture(ladder):
    """Register a drawing under its function's name."""
    def keep(function):
        PICTURES[function.__name__] = (ladder, function)
        return function
    return keep


def draw(name, recall=False):
    ladder, function = PICTURES[name]
    return ladder, function(Hide(recall))


# ---- Transformations -------------------------------------------------

@picture("transformation.combine")
def two_mirrors(hide):
    start = moves.points((-1, 1), (-3, 1), (-1, 3))
    half = moves.flip(start, ("x", 0))
    end = moves.flip(half, ("x", 4))
    return moves.grid([-4, 12, -1, 5], shapes=[
        moves.shape(half, "middle"), moves.shape(start),
        moves.shape(end, "image")],
        mirrors=[moves.mirror(("x", 0), name=False),
                 moves.mirror(("x", 4), name=False)])


@picture("vector.full")
def round_the_triangle(hide):
    return routes.triangle(routes.TRIANGLES[0], "ab", route="AOB")


# ---- Similarity ------------------------------------------------------

@picture("similarity.full")
def doubled_cube(hide):
    cells = None if hide.recall else (2, 2, 2)
    return similar.picture("solids", solids=[
        similar.solid("", (1, 1, 1)), similar.solid("", (2, 2, 2), cells)])


@picture("similarity.full")
def triangle_in_triangle(hide):
    return similar.nested_figure(similar.nested(8, 12, 15, .55), above=False)


@picture("similarity.full")
def triangles_crossing(hide):
    return similar.crossing_figure(similar.crossing(5, 6, 9, 1.3),
                                   above=False)


# ---- Number, ratio and averages --------------------------------------

@picture("factors.full")
def factor_tree(hide):
    return {"kind": "factor_tree", "study": "B1", "tree": {
        "value": 60, "children": [
            {"value": 6, "children": [{"value": None if hide.recall else 2},
                                      {"value": None if hide.recall else 3}]},
            {"value": 10, "children": [{"value": None if hide.recall else 2},
                                       {"value": None if hide.recall else 5}]},
        ]}}


def factor_towers(study, mode):
    return {"kind": "factor_towers", "study": study, "numbers": [24, 36],
            "mode": mode, "coloured": True}


@picture("factors.full")
def factor_hcf(hide):
    return factor_towers("D2", "plain") if hide.recall else factor_towers(
        "D3", "hcf")


@picture("factors.full")
def factor_lcm(hide):
    return factor_towers("D2", "plain") if hide.recall else factor_towers(
        "D4", "lcm")


@picture("fractions.full")
def fraction_grid(hide):
    return {"shape": "grid", "parts": 12, "shaded": list(range(8)),
            "rows": 3, "rotation": 0}


@picture("ratio.full")
def ratio_piles(hide):
    return {"shape": "piles", "arrangement": "line", "per_pile": None,
            "above": "£60", "groups": [
                {"name": "", "colour": "green", "piles": 2,
                 "value": hide("£24")},
                {"name": "", "colour": "orange", "piles": 3,
                 "value": hide("£36")}]}


TOWERS = [2, 3, 3, 4, 6, 8, 9]


def towers(study, **more):
    return dict({"kind": "averages_towers", "study": study,
                 "values": TOWERS}, **more)


@picture("averages.full")
def mean_level(hide):
    return towers("A2") if hide.recall else towers("D2", level=5, surplus=True)


@picture("averages.full")
def mode_towers(hide):
    return towers("A2") if hide.recall else towers("B1", repeated=3)


@picture("averages.full")
def median_towers(hide):
    return towers("A2") if hide.recall else towers("B2", middle=[4])


@picture("averages.full")
def range_towers(hide):
    return towers("A2") if hide.recall else towers("B3", extremes=True)


# ---- Statistics ------------------------------------------------------

@picture("statistics.displays")
def ticket_symbols(hide):
    return stats.pictogram([("Thu", 3.5)], 4, "tickets")


@picture("statistics.displays")
def club_bar(hide):
    return stats.chart(
        stats.categories(("Juniors, then seniors",), ""),
        stats.scale("", 24, 8, 2), stats.stacked(0, 14, 8), tall=92)


@picture("statistics.displays")
def five_days(hide):
    line = stats.series([20, 28, 24, 36, 32])
    return stats.chart(
        stats.categories(range(1, 6), ""), stats.scale("", 40, 20),
        lines=() if hide.recall else [line], tall=92)


@picture("statistics.pie")
def class_pie(hide):
    note = "" if hide.recall else "%d°"
    return stats.pies(stats.pie([
        (name, size, note and note % size) for name, size in (
            ("Bus", 144), ("Walk", 120), ("Cycle", 96))]))


@picture("statistics.sampling")
def every_sixth(hide):
    return stats.numbered(60, () if hide.recall else range(4, 61, 6))


@picture("statistics.histogram")
def queue_times(hide):
    return stats.histogram(
        (0, 4, 8, 16, 24), (1, 3, 2, 1),
        stats.scale("Time (minutes)", 24, 4),
        stats.scale("Frequency density", 4, 1), tall=132)


@picture("statistics.box")
def two_boxes(hide):
    return stats.boxes(
        stats.scale("Time (minutes)", 24, 4, 1),
        ("R", (1, 6, 10, 15, 23), "a"), ("S", (2, 4, 7, 12, 20), "b"))


# ---- Probability -----------------------------------------------------

def chance(study, **data):
    return dict({"kind": "probability", "study": study}, **data)


@picture("probability.foundations")
def chance_bag(hide):
    bag = chance("counters", items="BRBGGRGBRB")
    return bag if hide.recall else dict(bag, wanted="R")


@picture("probability.foundations")
def chance_scale(hide):
    return chance("scale") if hide.recall else chance("scale", words="ends")


@picture("probability.foundations")
def chance_strip(hide):
    parts = [("0.4", "A", "green", 0.4), ("0.35", "B", "orange", 0.35),
             (hide("0.25"), "C", "hidden", 0.25)]
    return chance("strip", total="1", parts=[
        {"share": share, "inside": inside, "under": under, "look": look}
        for inside, under, look, share in parts])


# ---- Algebra ---------------------------------------------------------

@picture("expanding.full")
def area_model(hide):
    return {"shape": "area_partition", "height": "a", "widths": ["b", "c"],
            "areas": [hide("ab"), hide("ac")]}


@picture("expanding.full")
def area_model_reverse(hide):
    return {"shape": "area_partition", "height": hide("a"),
            "widths": ["b", "c"], "areas": ["ab", "ac"]}


def brackets(hide, rows, columns, cells):
    return {"shape": "multiplication_grid", "rows": rows, "columns": columns,
            "cells": [["?", "?"], ["?", "?"]] if hide.recall else cells}


@picture("expanding.full")
def double_brackets(hide):
    return brackets(hide, ["x", "2"], ["x", "3"], [["x²", "3x"], ["2x", "6"]])


@picture("expanding.full")
def square_brackets(hide):
    return brackets(hide, ["x", "3"], ["x", "3"], [["x²", "3x"], ["3x", "9"]])


@picture("expanding.full")
def cancel_brackets(hide):
    return brackets(hide, ["x", "3"], ["x", "-3"],
                    [["x²", "-3x"], ["3x", "-9"]])


@picture("straight_lines.full")
def line_gradient(hide):
    return {"kind": "coordinate_grid", "scene": "gradient_triangle",
            "m": "2", "c": "1", "x1": 0, "y1": 1, "x2": 2, "y2": 5,
            "run_label": "2", "rise_label": "4"}


# ---- Quadratics ------------------------------------------------------

@picture("simultaneous.linear")
def eliminate_y(hide):
    left = [{"rule": True}, {"row": [8, 0, 32]}]
    strike = {} if hide.recall else {"strike": "y"}
    return {"kind": "working", "size": 15, "lines": [
        dict({"row": [3, 2, 18]}, **strike),
        dict({"row": [5, -2, 14], "sign": "?" if hide.recall else "+"}, **strike),
    ] + ([] if hide.recall else left)}


def two_lines(*rules):
    return {"kind": "line_graph", "view": [-1, 7, -1, 7], "lines": [
        {"rule": list(rule), "style": style}
        for rule, style in zip(rules, ("first", "second"))]}


@picture("simultaneous.linear")
def lines_cross(hide):
    figure = two_lines((1, 1), (-1, 5))
    return figure if hide.recall else dict(figure, points=[[2, 3]])


@picture("simultaneous.linear")
def lines_parallel(hide):
    return two_lines((-1, 3), (-1, 5))


@picture("simultaneous.linear")
def lines_same(hide):
    return two_lines((-1, 5), (-1, 5))


@picture("quadratics.solving")
def zero_product(hide):
    return {"kind": "zero_product", "product": "(x - 3)(x - 8) = 0",
            "columns": [[None], [None]] if hide.recall else
                       [["x - 3 = 0", "x = 3"], ["x - 8 = 0", "x = 8"]]}


def graph(rule, view, points=(), notes=(), **more):
    return {"kind": "graph_task", "plot": dict(
        {"view": list(view), "curves": [{"rule": list(rule)}],
         "points": [list(p) for p in points],
         "notes": [{"at": list(at), "text": text, "place": place}
                   for at, text, place in notes]}, **more)}


@picture("quadratics.graphs")
def graph_up(hide):
    return graph((1, 0, -2), (-3, 3, -3, 5), ((0, -2),))


@picture("quadratics.graphs")
def graph_down(hide):
    return graph((-1, 0, 2), (-3, 3, -5, 3), ((0, 2),))


@picture("quadratics.square")
def missing_corner(hide):
    return {"kind": "missing_corner", "n": 3, "corner": not hide.recall}


@picture("quadratics.graphs")
def graph_forms(hide):
    return graph((1, -6, 5), (-1, 7, -5, 7),
                 ((0, 5), (1, 0), (5, 0), (3, -4)),
                 [((3, -4), hide("(3, -4)"), "right_low")])


# ---- Angles ----------------------------------------------------------

def arm(start, degrees, reach=5):
    return geo.polar(start, reach, degrees)


CENTRE = (0.0, 0.0)


@picture("angles.connected")
def on_a_line(hide):
    points = {"A": arm(CENTRE, 180), "B": arm(CENTRE, 0), "O": CENTRE,
              "C": arm(CENTRE, 62)}
    return figure(points, ["AB", "OC"], angles=[
        given("AOC", "a", tone="green"), given("COB", "b", tone="peach")])


@picture("angles.connected")
def around_a_point(hide):
    points = {"O": CENTRE, "A": arm(CENTRE, 90), "B": arm(CENTRE, 215),
              "C": arm(CENTRE, 330)}
    return figure(points, ["OA", "OB", "OC"], angles=[
        given("AOB", "a", tone="green"), given("BOC", "b", tone="peach"),
        given("COA", "c", tone="faint")])


@picture("angles.connected")
def opposite_angles(hide):
    points = {"A": arm(CENTRE, 155), "B": arm(CENTRE, 335), "O": CENTRE,
              "C": arm(CENTRE, 25), "D": arm(CENTRE, 205)}
    return figure(points, ["AB", "CD"], angles=[
        given("AOD", "a", tone="green"), given("COB", "b", tone="green")])


def parallel_lines(labels, highlight=None):
    row = {"kind": "parallel_lines", "acute": 62, "labels": labels,
           "shaded": list(labels), "marks": True, "parallels": 2}
    if highlight:
        row["highlight"] = highlight
    return row


@picture("angles.parallel")
def two_families(hide):
    pattern = {1: "a", 2: "b", 3: "a", 4: "b"}
    return parallel_lines({
        row + str(i): letter if row == "U" else hide(letter)
        for row in "UL" for i, letter in pattern.items()})


@picture("angles.parallel")
def corresponding(hide):
    return parallel_lines({"U1": "x", "L1": "y"}, "F")


@picture("angles.parallel")
def alternate(hide):
    return parallel_lines({"U3": "x", "L1": "y"}, "Z")


@picture("angles.parallel")
def co_interior(hide):
    return parallel_lines({"U4": "x", "L1": "y"}, "C")


def triangle(b, c, base=9.0):
    """A above BC, with these two base angles."""
    height = base / (1 / math.tan(math.radians(b))
                     + 1 / math.tan(math.radians(c)))
    return {"B": (0.0, 0.0), "C": (base, 0.0),
            "A": (height / math.tan(math.radians(b)), height)}


SIDES = ["AB", "BC", "CA"]


@picture("angles.connected")
def triangle_line(hide):
    return figure(triangle(62, 47), SIDES, angles=[
        given("CAB", "a", tone="green"), given("ABC", "b", tone="peach"),
        given("BCA", "c", tone="faint")])


@picture("angles.connected")
def apex_line(hide):
    points = triangle(58, 48)
    x, y = points["A"]
    points.update(D=(x - 5.4, y), E=(x + 5.4, y))
    return figure(points, SIDES + ["DE"], angles=[
        given("DAB", hide("b"), tone="peach"), given("CAB", "a", tone="green"),
        given("EAC", hide("c"), tone="faint"), given("ABC", "b", tone="peach"),
        given("BCA", "c", tone="faint")],
        parallels=[{"edges": ["DE", "BC"]}])


@picture("angles.connected")
def isosceles(hide):
    return figure(triangle(66, 66, 7.0), SIDES, angles=[
        given("ABC", "b", tone="green"), wanted("BCA", hide("c"), tone="green")],
        ticks=[{"edges": ["AB", "CA"]}])


@picture("angles.connected")
def equilateral(hide):
    return figure(triangle(60, 60, 7.0), SIDES, angles=[
        given(name, "a", tone="green") for name in ("ABC", "BCA", "CAB")],
        ticks=[{"edges": SIDES}])


@picture("angles.connected")
def triangle_exterior(hide):
    points = triangle(58, 64, 7.0)
    points["D"] = (11.5, 0.0)
    return figure(points, ["AB", "BD", "CA"], angles=[
        given("CAB", "a", tone="green"), given("ABC", "b", tone="peach"),
        wanted("ACD", hide("d"))])


def quad(points, letters, **more):
    corners = {"A": "DAB", "B": "ABC", "C": "BCD", "D": "CDA"}
    return figure(points, ["AB", "BC", "CD", "DA"] + more.pop("extra", []),
                  angles=[given(corners[k], letter, tone=tone)
                          for k, (letter, tone) in letters.items()], **more)


@picture("angles.connected")
def quadrilateral(hide):
    return quad({"A": (0.0, 0.0), "B": (8.5, 0.0), "C": (7.2, 5.4),
                 "D": (1.6, 6.2)},
                {"A": ("a", "green"), "B": ("b", "peach"),
                 "C": ("c", "green"), "D": ("d", "peach")})


@picture("angles.connected")
def parallelogram(hide):
    return quad({"A": (0.0, 0.0), "B": (7.5, 0.0), "C": (9.6, 5.2),
                 "D": (2.1, 5.2)},
                {"A": ("a", "green"), "C": ("c", "green")},
                parallels=[{"edges": ["AB", "DC"]},
                           {"edges": ["AD", "BC"], "count": 2}])


@picture("angles.connected")
def kite(hide):
    return quad({"A": (0.0, 0.0), "B": (4.0, -3.0), "C": (10.0, 0.0),
                 "D": (4.0, 3.0)},
                {"B": ("b", "green"), "D": ("d", "green")},
                ticks=[{"edges": ["AB", "AD"]},
                       {"edges": ["CB", "CD"], "count": 2}])


@picture("angles.polygons")
def polygon_fan(hide):
    return {"kind": "polygon_fan", "sides": 6,
            "show_diagonals": not hide.recall, "show_origin": True,
            "numbered": not hide.recall}


@picture("angles.polygons")
def polygon_walk(hide):
    return {"kind": "polygon_exterior", "sides": 5, "mode": "walk"}


@picture("angles.polygons")
def polygon_corner(hide):
    return {"kind": "polygon_exterior", "sides": 6, "mode": "single",
            "ext_label": "e", "int_label": "i"}


# ---- Bearings --------------------------------------------------------

def place(name, bearing, distance=4.2):
    return {"name": name, "x": distance * math.sin(math.radians(bearing)),
            "y": distance * math.cos(math.radians(bearing))}


A = {"name": "A", "x": 0.0, "y": 0.0}


@picture("bearings.full")
def bearing_back(hide):
    return {"kind": "bearing_map", "places": [A, place("B", 70, 5.0)],
            "legs": [{"from": "A", "to": "B", "style": "plain"}],
            "norths": [{"at": "A"}, {"at": "B"}],
            "turns": [{"at": "A", "to": "B", "label": "070°"},
                      {"at": "B", "to": "A", "label": hide("250°")}]}


@picture("angles.connected")
def bearing_norths(hide):
    points = {"A": (0.0, 0.0), "B": (6.0, 2.2), "N": (0.0, 6.0),
              "M": (6.0, 8.2)}
    return figure(points, ["AN", "BM", "AB"], names_visible="AB", angles=[
        given("NAB", "x", tone="green"), given("ABM", "y", tone="peach")],
        parallels=[{"edges": ["AN", "BM"]}])


# ---- Perimeter -------------------------------------------------------

@picture("angles.connected")
def rectangle_ab(hide):
    points = {"A": (0.0, 0.0), "B": (8.0, 0.0), "C": (8.0, 4.6),
              "D": (0.0, 4.6)}
    return figure(points, [
        segment("AB", label="a", away="C"), segment("BC", label="b", away="A"),
        segment("CD", label=hide("a"), away="A"),
        segment("DA", label=hide("b"), away="B")],
        rights=("DAB", "ABC", "BCD", "CDA"))


@picture("angles.connected")
def l_shape(hide):
    points = {"A": (0.0, 0.0), "B": (8.0, 0.0), "C": (8.0, 2.6),
              "D": (4.6, 2.6), "E": (4.6, 5.6), "F": (0.0, 5.6)}
    return figure(points, [
        segment("AB", label="a", away="E"), "BC",
        segment("CD", label="c", away="B"), "DE",
        segment("EF", label="b", away="A"), "FA"])


@picture("perimeter.linear")
def equal_perimeters(hide):
    def rectangle(width, height):
        return {"kind": "perimeter", "shape": "rectangle", "unit": "cm",
                "labels": {"width": width, "height": height}}
    return {"kind": "perimeter_pair", "unit": "cm",
            "shapes": [rectangle("2x", "6"), rectangle("x", "11")]}


def curved(shape, label="r", **more):
    return dict({"kind": "curved_boundary", "shape": shape,
                 "labels": {"radius": label}, "unit": ""}, **more)


@picture("perimeter.linear")
def circle_radius(hide):
    return curved("circle")


@picture("perimeter.linear")
def arc(hide):
    return curved("arc_only", angle=110)


@picture("perimeter.linear")
def semicircle(hide):
    return curved("semicircle")


# ---- Pythagoras and trigonometry -------------------------------------

@picture("pythagoras.full")
def squares_on_sides(hide):
    return {"kind": "pythagoras_squares", "legs": [3, 4],
            "areas": not hide.recall}


def right_angled(left, base, slope):
    return {"kind": "right_triangle",
            "vertices": [[0.0, 0.0], [1.0, 0.0], [0.0, -0.75]], "right": 0,
            "reference": None, "angle_label": None, "sides": [
                {"ends": [1, 2], "label": slope},
                {"ends": [0, 2], "label": left},
                {"ends": [0, 1], "label": base}]}


@picture("pythagoras.full")
def right_triangle(hide):
    return right_angled("6", "8", "c")


@picture("pythagoras.full")
def right_triangle_a(hide):
    return right_angled("a", "12", "13")


@picture("pythagoras.full")
def right_triangle_test(hide):
    row = right_angled("7", "24", "25")
    row["vertices"] = [[0.0, 0.0], [1.0, 0.0], [0.0, -7 / 24]]
    return row


@picture("trigonometry.exact")
def half_equilateral(hide):
    return special.equilateral("ABCD", cut=True, right=True, sides={
        "AB": hide("2"), "BD": hide("1"), "AD": hide("√3")},
        angles=[("ABD", hide("60°"))])


@picture("angles.connected")
def half_square(hide):
    points = {"A": (0.0, 0.0), "B": (5.0, 0.0), "C": (0.0, 5.0)}
    return figure(points, [
        segment("AB", label=hide("1"), away="C"),
        segment("AC", label=hide("1"), away="B"),
        segment("BC", label=hide("√2"), away="A")],
        rights=("BAC",), angles=[given("ABC", hide("45°"), tone="green")])


@picture("angles.connected")
def isosceles_height(hide):
    points = {"A": (-3.6, 0.0), "B": (3.6, 0.0), "C": (0.0, 6.0),
              "M": (0.0, 0.0)}
    return figure(points, [
        "AB", segment("AC", label="l", away="B"), "CB",
        segment("CM", role="construction", label="h", away="A")],
        rights=("CMB",), ticks=[{"edges": ["AM", "MB"]}])


@picture("angles.connected")
def distance(hide):
    points = {"A": (0.0, 0.0), "B": (7.0, 4.6), "C": (7.0, 0.0)}
    edges = [segment("AB", label="d", away="C")]
    if not hide.recall:
        edges += [segment("AC", role="construction"),
                  segment("CB", role="construction")]
    return figure(points, edges, names_visible="AB", dots="AB",
                  rights=() if hide.recall else ("ACB",))


@picture("pythagoras.full")
def cuboid(hide):
    row = dict(solid((8, 5, 4), {"AB": "a", "BC": "b", "CG": "c", "AG": "d"},
                     space=True))
    return dict(row, names=[])


@picture("angles.connected")
def trig_labels(hide):
    points = {"A": (0.0, 0.0), "B": (8.0, 0.0), "C": (8.0, 5.2)}
    return figure(points, [
        segment("AB", label=hide("adj"), away="C"),
        segment("BC", label=hide("opp"), away="A"),
        segment("AC", label=hide("hyp"), away="B")],
        rights=("ABC",), angles=[given("BAC", "θ", tone="peach")])


# ---- Circles ---------------------------------------------------------

@picture("circle.theorems")
def star_trek(hide):
    return circles.drawing(
        circles.star_trek(52, 6), "CA CB OA OB", "ABC", centre=True,
        angles=[given("ACB", "x", tone="green"),
                wanted("AOB", hide("2x"), tone="peach")])


@picture("circle.theorems")
def in_a_semicircle(hide):
    return circles.drawing(
        {"A": 180, "B": 0, "C": 62}, "AB CA CB", "ABC", centre=True,
        angles=[wanted("ACB", "?", tone="peach")] if hide.recall else (),
        right=() if hide.recall else ("ACB",), fills=[("ABC", "faint")])


@picture("circle.theorems")
def same_segment(hide):
    return circles.drawing(
        {"A": 212, "B": 328, "C": 112, "D": 50}, "CA CB DA DB", "ABCD",
        angles=[given("ACB", "x", tone="green"),
                wanted("ADB", hide("x"), tone="green")])


@picture("circle.theorems")
def cyclic(hide):
    return circles.quad_figure(
        {"A": 205, "B": 322, "C": 48, "D": 118},
        given("BAD", "a", tone="green"), wanted("BCD", "c", tone="peach"))


@picture("circle.theorems")
def cyclic_exterior(hide):
    return circles.quad_figure(
        {"A": 232, "B": 308, "C": 18, "D": 122},
        given("ADC", "x", tone="green"), wanted("CBE", hide("x"), tone="green"),
        shade=False, extend=True)


@picture("circle.theorems")
def half_chord(hide):
    return circles.chord_figure(12, -7, ticks=not hide.recall)


@picture("circle.theorems")
def two_radii(hide):
    return circles.drawing(
        {"A": 215, "B": 325}, "OA OB AB", "AB", centre=True, equal="OA OB",
        angles=[given("OAB", "x", tone="green"),
                wanted("OBA", hide("x"), tone="green")],
        fills=[("OAB", "faint")])


@picture("circle.theorems")
def radii_first(hide):
    return circles.drawing(
        {"A": 215, "B": 325}, "OA OB AB", "AB", centre=True, equal="OA OB",
        angles=[given("OAB", "x", tone="green"),
                wanted("OBA", hide("x"), tone="green"),
                given("AOB", "y", tone="peach")])


@picture("circle.tangents")
def tangent_radius(hide):
    return tangents.draw(
        tangents.tangent_points(), "UT OA", "UATO",
        angles=[wanted("OAT", "?", tone="peach")] if hide.recall else (),
        right=() if hide.recall else ("OAT",))


@picture("circle.tangents")
def equal_tangents(hide):
    return tangents.draw(
        tangents.two_tangents(62), "PA PB", "ABP",
        equal="" if hide.recall else "PA PB")


@picture("circle.tangents")
def tangent_halves(hide):
    return tangents.draw(
        tangents.two_tangents(62), "PA PB OP OA OB", "ABPO",
        angles=[given("APO", "x", tone="green"),
                wanted("BPO", hide("x"), tone="green")])


@picture("circle.tangents")
def tangent_kite(hide):
    return tangents.draw(
        tangents.two_tangents(62), "PA PB OA OB", "ABPO",
        angles=[given("APB", "x", tone="green"),
                given("AOB", "y", tone="peach")],
        right=() if hide.recall else ("OAP", "OBP"))


@picture("circle.tangents")
def alternate_segment(hide):
    return tangents.inscribed(
        56, 125, "UT AB AC BC", (0, False), given("TAB", "x", tone="green"),
        wanted("ACB", hide("x"), tone="green"))


@picture("circle.tangents")
def alternate_other(hide):
    return tangents.inscribed(
        56, 125, "UT AB AC BC", (0, False), given("UAC", "y", tone="peach"),
        wanted("ABC", hide("y"), tone="peach"))


# ---- Number, again ---------------------------------------------------

def part_of(top, bottom):
    return {"numerator": top, "denominator": bottom}


@picture("fractions.full")
def third_and_quarter(hide):
    return {"shape": "additive_bars", "operation": "+",
            "terms": [part_of(4, 12), part_of(3, 12)]}


@picture("fractions.full")
def fraction_of_fraction(hide):
    """Three columns out of four, and two rows out of three."""
    return {"shape": "grid", "parts": 12, "shaded": [0, 1, 2, 4, 5, 6],
            "rows": 3, "rotation": 0}


@picture("standard_form.full")
def ten_powers(hide):
    rows = [(3, "1000"), (2, "100"), (1, "10"), (0, "1"), (-1, "0.1"),
            (-2, "0.01"), (-3, "0.001")]
    return {"kind": "standard_form", "study": "powers", "rows": [
        [n, None if hide.recall and n < 1 else text] for n, text in rows]}


def percent_bar(name, extra, note, total=""):
    return {"name": name, "amount": 100.0, "text": "100%",
            "extra": float(extra), "extra_text": note, "total": total}


@picture("percentages.full")
def up_and_down(hide):
    return {"kind": "percentages", "study": "bars", "rows": [
        percent_bar("Up", 15, "+15%", hide("115%")),
        percent_bar("Down", -15, "−15%")]}


@picture("ratio.full")
def share_known(hide):
    return ratio_groups((2, "£24"), (3, "?"))


@picture("ratio.full")
def difference_known(hide):
    return ratio_groups((2, ""), (3, "£12 more"))


def ratio_groups(*rows, **more):
    return dict({"shape": "piles", "arrangement": "line", "per_pile": None,
                 "groups": [{"name": "", "colour": colour, "piles": piles,
                             "value": value}
                            for colour, (piles, value) in zip(
                                ("green", "orange"), rows)]}, **more)


@picture("averages.full")
def shared_out(hide):
    return {"kind": "averages_towers", "study": "F1", "values": [5] * 7}


@picture("averages.full")
def class_towers(hide):
    return {"kind": "averages_towers", "study": "J2",
            "classes": [[0, 10, 2], [10, 20, 3], [20, 30, 2]]}


@picture("averages.full")
def repeated_towers(hide):
    return {"kind": "averages_towers", "study": "I2",
            "values": [2, 2, 2, 3, 3, 5, 5, 5]}


# ---- Inequalities and sequences --------------------------------------

def ends(*parts):
    """(low, included?, high, included?) for each part. None has no end."""
    return {"kind": "inequalities", "study": "lines", "low": -4, "high": 4,
            "lines": [{"name": "", "parts": [
                {"from": low, "from_in": low_in, "to": high, "to_in": high_in}
                for low, low_in, high, high_in in parts]}]}


@picture("inequalities.full")
def open_end(hide):
    return ends((None, False, 2.0, False))


@picture("inequalities.full")
def closed_end(hide):
    return ends((-1.0, True, None, False))


@picture("inequalities.full")
def both_ends(hide):
    return ends((-2.0, False, 3.0, True))


@picture("inequalities.full")
def two_rays(hide):
    return ends((None, False, -2.0, False), (3.0, False, None, False))


@picture("inequalities.full")
def swapped_over(hide):
    return {"kind": "inequalities", "study": "reflect", "pair": [2, 5],
            "by": -1}


@picture("inequalities.full")
def shaded_side(hide):
    return {"kind": "inequalities", "study": "grid",
            "bounds": [["y", 2, 1, True]], "points": [],
            "shade": [[-3.0, -5.0], [5.0, -5.0], [5.0, 5.0], [2.0, 5.0]]}


@picture("inequalities.full")
def sign_curve(hide):
    return {"kind": "inequalities", "study": "curve", "rule": [1, -1, -6],
            "roots": [-2, 3]}


@picture("sequences.full")
def growing_tiles(hide):
    return {"kind": "sequences", "study": "tiles", "height": 3, "fixed": 1,
            "pictures": [1, 2, 3]}


# ---- Straight lines and quadratics, again -----------------------------

def line_grid(lines=(), points=(), low=-1, high=5, **more):
    """lines are (gradient, intercept). points are (x, y, name)."""
    return dict({
        "kind": "coordinate_grid", "scene": "plot", "x_range": [low, high],
        "y_range": [low, high], "triangles": [], "verticals": [],
        "lines": [{"m": str(m), "c": str(c)} for m, c in lines],
        "points": [list(p) for p in points]}, **more)


@picture("straight_lines.full")
def three_slopes(hide):
    return {"kind": "coordinate_grid", "scene": "sketches", "cases": [
        {"label": "A", "m": 1, "c": 1}, {"label": "B", "m": -1, "c": 1},
        {"label": "C", "m": 1, "c": -1}]}


def small_graph(rule, points=(), view=(-1, 5, -2, 5)):
    return graph(rule, view, points)


@picture("quadratics.graphs")
def meets_twice(hide):
    return small_graph((1, -4, 3), ((1, 0), (3, 0)))


@picture("quadratics.graphs")
def touches_once(hide):
    return small_graph((1, -4, 4), ((2, 0),))


@picture("quadratics.graphs")
def never_meets(hide):
    return small_graph((1, -4, 5.5))


@picture("quadratics.graphs")
def full_graph(hide):
    return graph((1, -4, 3), (-1, 5, -2, 6),
                 ((0, 3), (1, 0), (3, 0), (2, -1)),
                 [((2, -1), hide("(2, -1)"), "right_low")], axis=2)


@picture("quadratics.graphs")
def across_at_three(hide):
    row = graph((1, -4, 3), (-1, 5, -2, 6), ((0, 3), (4, 3)))
    row["plot"]["lines"] = [[0, 3]]
    return row


@picture("quadratics.square")
def lowest_point(hide):
    return graph((1, 6, 2), (-7, 1, -8, 3), ((-3, -7),),
                 [((-3, -7), hide("(-3, -7)"), "right_low")])


@picture("quadratics.connected")
def line_meets_curve(hide):
    row = graph((1, 0, 0), (-3, 3, -1, 7), ((2, 4), (-1, 1)))
    row["plot"]["lines"] = [[1, 2]]
    return row


@picture("quadratics.connected")
def line_meets_circle(hide):
    return {"kind": "circle_graph", "radius": 5, "lines": [[0, 3]],
            "points": [[4, 3], [-4, 3]]}


@picture("quadratics.connected")
def photo_border(hide):
    return {"kind": "border", "width": 10, "height": 6}


@picture("quadratics.solving")
def lost_solution(hide):
    return {"kind": "lost_root", "multiple": 9}


# ---- Angles, bearings and polygons, again -----------------------------

def opened(degrees, label=""):
    return {"kind": "angle_rays", "rays": [0, degrees], "arcs": [
        {"start": 0, "sweep": degrees, "accent": True, "label": label}]}


@picture("angles.foundations")
def acute_angle(hide):
    return opened(48)


@picture("angles.connected")
def right_angle(hide):
    return figure({"O": CENTRE, "A": arm(CENTRE, 0), "B": arm(CENTRE, 90)},
                  ["OA", "OB"], rights=("AOB",))


@picture("angles.foundations")
def obtuse_angle(hide):
    return opened(128)


@picture("angles.foundations")
def reflex_angle(hide):
    return opened(235)


@picture("angles.connected")
def right_corners(hide):
    points = {"A": (0.0, 0.0), "B": (7.5, 0.0), "C": (0.0, 5.2)}
    return figure(points, ["AB", "BC", "CA"], rights=("BAC",), angles=[
        given("ABC", "a", tone="green"), given("BCA", "b", tone="peach")])


@picture("angles.polygons")
def three_hexagons(hide):
    return {"kind": "polygon_fit", "polygons": [6, 6, 6]}


def facing(bearing, label, turn=True):
    row = {"kind": "bearing_map", "places": [A, place("B", bearing)],
           "legs": [{"from": "A", "to": "B"}], "norths": [{"at": "A"}]}
    if turn:
        row["turns"] = [{"at": "A", "to": "B", "label": label}]
    return row


@picture("bearings.full")
def from_north(hide):
    return facing(125, "", turn=False)


@picture("bearings.full")
def small_bearing(hide):
    return facing(65, hide("065°"))


@picture("bearings.full")
def large_bearing(hide):
    return facing(250, "250°")


@picture("perimeter.linear")
def rounded_end(hide):
    return {"kind": "curved_boundary", "shape": "single_cap", "unit": "",
            "labels": {"straight_length": "l", "radius": "r"}}


@picture("perimeter.linear")
def sector_edge(hide):
    return curved("sector", angle=110)


@picture("angles.connected")
def trig_height(hide):
    points = {"A": (0.0, 0.0), "B": (8.0, 0.0), "C": (3.0, 5.0),
              "M": (3.0, 0.0)}
    edges = ["AB", "AC", "CB"]
    if not hide.recall:
        edges.append(segment("CM", role="construction", label="h", away="A"))
    return figure(points, edges, rights=() if hide.recall else ("CMB",),
                  angles=[given("BAC", "θ", tone="peach")])


# ---- Transformations, again --------------------------------------------

def moved(start, end, limit=4, **more):
    return moves.grid(limit, shapes=[
        moves.shape(start), moves.shape(end, "image")], **more)


@picture("transformation.moves")
def slide_over(hide):
    start = moves.points((-3, 1), (-1, 1), (-3, 3))
    end = moves.slide(start, moves.point(4, -3))
    return moved(start, end, arrows=[moves.arrow(start[0], end[0], "middle")])


@picture("transformation.moves")
def fold_simple(hide):
    start, line = moves.points((1, 1), (4, 1), (1, 3)), ("x", 0)
    end = moves.flip(start, line)
    return moved(start, end, mirrors=[moves.mirror(line, name=False)],
                 links=[moves.link(p, q) for p, q in zip(start, end)])


def folded(line, start):
    start = moves.points(*start)
    return moved(start, moves.flip(start, line),
                 mirrors=[moves.mirror(line, name=False)])


@picture("transformation.moves")
def mirror_upright(hide):
    return folded(("x", 1), ((2, 0), (4, 0), (2, 3)))


@picture("transformation.moves")
def mirror_flat(hide):
    return folded(("y", 1), ((-3, 2), (1, 2), (-3, 4)))


@picture("transformation.moves")
def mirror_diagonal(hide):
    return folded("y = x", ((-3, 1), (-1, 1), (-3, 4)))


def turned(quarters, limit=4):
    start, o = moves.points((1, 1), (3, 1), (1, 2)), moves.point(0, 0)
    end = moves.spin(start, o, quarters)
    return moved(start, end, limit, pins=[moves.pin(o)],
                 turns=[moves.arc(o, start[1], quarters)],
                 links=[moves.link(o, start[1]), moves.link(o, end[1])])


@picture("transformation.turn")
def turn_anticlockwise(hide):
    return turned(1)


@picture("transformation.turn")
def turn_clockwise(hide):
    return turned(3)


@picture("transformation.turn")
def turn_half(hide):
    return turned(2)


@picture("transformation.turn")
def centre_halfway(hide):
    start, o = moves.points((1, 1), (3, 1), (1, 3)), moves.point(0, 0)
    end = moves.spin(start, o, 2)
    return moved(start, end, pins=[] if hide.recall else [moves.pin(o, "")],
                 links=[moves.link(p, q) for p, q in zip(start, end)])


@picture("transformation.turn")
def centre_bisectors(hide):
    start, o = moves.points((1, 1), (4, 1), (1, 3)), moves.point(0, 0)
    end = moves.spin(start, o, 1)
    return moved(start, end, pins=[] if hide.recall else [moves.pin(o, "")],
                 rules=[moves.rule(start[k], end[k]) for k in (1, 2)],
                 links=[moves.link(start[k], end[k]) for k in (1, 2)])


def grown(k, box, start=((2, 1), (4, 1), (2, 2)), hidden=False):
    start, o = moves.points(*start), moves.point(0, 0)
    end = moves.grow(start, o, k)
    rays = [moves.link(p if abs(k) < 1 else o, o if abs(k) < 1 else q)
            for p, q in zip(start, end)]
    if k < 0:
        rays = [moves.link(p, q) for p, q in zip(start, end)]
    return moved(start, end, list(box),
                 pins=[] if hidden else [moves.pin(o)], links=rays)


@picture("transformation.scale")
def made_smaller(hide):
    return grown(moves.F(1, 2), (-1, 9, -1, 5),
                 ((4, 2), (8, 2), (4, 4)))


@picture("transformation.scale")
def made_larger(hide):
    return grown(2, (-1, 9, -1, 5))


@picture("transformation.scale")
def other_side(hide):
    return grown(-1, (-5, 5, -3, 3))


@picture("transformation.scale")
def rays_back(hide):
    return grown(2, (-1, 9, -1, 5), hidden=hide.recall)


@picture("transformation.combine")
def crossed_mirrors(hide):
    start = moves.points((1, 1), (3, 1), (1, 2))
    half = moves.flip(start, ("x", 0))
    end = moves.flip(half, ("y", 0))
    return moves.grid(4, shapes=[
        moves.shape(half, "middle"), moves.shape(start),
        moves.shape(end, "image")],
        mirrors=[moves.mirror(("x", 0), name=False),
                 moves.mirror(("y", 0), name=False)])


@picture("transformation.combine")
def two_slides(hide):
    a = moves.point(-3, -2)
    b = moves.add(a, moves.point(1, 4))
    c = moves.add(b, moves.point(5, -1))
    return moves.grid(4, dots=[moves.dot(a), moves.dot(c, "", "image")],
                      arrows=[moves.arrow(a, b), moves.arrow(b, c),
                              moves.arrow(a, c, "image")])


def on_ab(part, hide):
    p = routes.along(routes.A, routes.B, part)
    return routes.triangle(routes.TRIANGLES[0], "ab", {"P": p},
                           split=("OP",))


@picture("vector.full")
def halfway_point(hide):
    return on_ab(moves.F(1, 2), hide)


@picture("vector.full")
def shared_point(hide):
    return on_ab(moves.F(3, 4), hide)


# ---- Statistics, again -------------------------------------------------

@picture("statistics.box")
def one_box(hide):
    return stats.boxes(stats.scale("Time (minutes)", 24, 4, 1),
                       ("", (1, 6, 10, 15, 23), "a"))


@picture("statistics.cumulative")
def three_quartiles(hide):
    line = dict(stats.points(zip((0, 4, 8, 16, 24), (0, 4, 16, 32, 40))),
                mark="cross")
    return stats.chart(
        stats.scale("Time (minutes)", 24, 4),
        stats.scale("Cumulative frequency", 40, 10), lines=[line],
        guides=() if hide.recall else [(6, 10), (10, 20), (15, 30)], tall=165)


def cloud(marks, line=None):
    lines = [stats.points(marks, join=False)]
    if line:
        lines.append(line)
    return stats.chart(stats.scale("", 10, 5, numbers=False),
                       stats.scale("", 10, 5, numbers=False), lines=lines,
                       tall=96)


@picture("statistics.scatter")
def goes_up(hide):
    return cloud(((1, 2), (2, 2.5), (3, 4), (4, 4), (5, 6), (6, 6), (7, 8),
                  (8, 7.5), (9, 9)))


@picture("statistics.scatter")
def goes_down(hide):
    return cloud(((1, 9), (2, 8), (3, 8), (4, 6), (5, 6), (6, 4.5), (7, 4),
                  (8, 2.5), (9, 2)))


@picture("statistics.scatter")
def goes_nowhere(hide):
    return cloud(((1, 5), (2, 8), (3, 2), (4, 6), (5, 9), (5.5, 3), (7, 7),
                  (8, 2), (9, 6)))


@picture("statistics.scatter")
def read_line(hide):
    marks = ((1, 13), (2, 13), (3, 17), (4, 17), (5, 21), (6, 21), (7, 25),
             (8, 25))
    return stats.chart(
        stats.scale("Hours", 10, 2), stats.scale("Mark", 30, 10),
        lines=[stats.points(marks, join=False), stats.fit(2, 10, 0, 10, 30)],
        guides=() if hide.recall else [(4.5, 19)], tall=165)


def two_bars(title, low, high, step):
    axis = stats.scale(title, high, step, low=low)
    bars = [[i, 0, 1, float(low), float(v), "a"]
            for i, v in enumerate((96, 100))]
    return stats.chart(stats.categories(("Mon", "Tue"), ""), axis, bars,
                       tall=92)


@picture("statistics.displays")
def axis_from_zero(hide):
    return two_bars("", 0, 120, 40)


@picture("statistics.displays")
def axis_cut_short(hide):
    return two_bars("", 95, 101, 2)


@picture("statistics.tables")
def leaves(hide):
    return stats.stem([1, 2, 3], [[2, 5, 8], [0, 3, 3, 7], [1, 4]],
                      ["1 | 2 means 12"])


@picture("statistics.tables")
def one_polygon(hide):
    return stats.chart(
        stats.scale("Mass (grams)", 40, 10), stats.scale("Frequency", 10, 5),
        lines=() if hide.recall else [
            stats.points(zip((5, 15, 25, 35), (3, 8, 6, 3)))], tall=92)


@picture("statistics.tables")
def sport_table(hide):
    return stats.table([["", "Swim", "Run", "Total"],
                        ["Junior", 7, 5, 12], ["Senior", 8, 10, 18],
                        ["Total", 15, 15, 30]])


@picture("statistics.histogram")
def part_of_bar(hide):
    return stats.histogram(
        (0, 4, 8, 16, 24), (1, 3, 2, 1),
        stats.scale("Time (minutes)", 24, 4),
        stats.scale("Frequency density", 4, 1),
        shade=() if hide.recall else ((8, 10, 2),), tall=165)


@picture("probability.foundations")
def same_share(hide):
    return chance("samples", tenths=7)


@picture("expanding.full")
def area_model_numbers(hide):
    return {"shape": "area_partition", "height": hide("4x"),
            "widths": ["2x", "3"], "areas": ["8x²", "12x"]}


@picture("straight_lines.full")
def flat_upright(hide):
    return line_grid([(0, 3)], verticals=[{"x": "3"}])


@picture("quadratics.square")
def highest_point(hide):
    return graph((-1, 2, 4), (-3, 5, -4, 6), ((1, 5),),
                 [((1, 5), hide("(1, 5)"), "right_low")])


@picture("quadratics.connected")
def room_area(hide):
    return {"kind": "rectangle_area", "labels": {"width": "x + 5",
                                                 "height": "x"}}
