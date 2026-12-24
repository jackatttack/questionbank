"""Similarity stages 20 to 40: areas, volumes, mass, capacity and units.

Role: generate · Part of: questionbank/similarity · Pure

Counting comes before each rule: tiles across and rows down for k², then
cubes in a layer and layers for k³. The same counting gives the unit
conversions in stages 33 to 36. A builder is called with rng None for the
authored Set A, as in similarity.py.
"""

from fractions import Fraction as F
import math

from .geometry_composite import interpolate
from .probability_work import chosen, need, pick
from .similarity_work import (
    card, cards, crossing, crossing_figure, factor, nested, nested_figure,
    picture, places, question, ratio, show, solid, table, times, unit)



# Ratios of lengths, small then large, in their simplest form.
PAIRS = ((1, 2), (2, 3), (1, 3), (3, 4), (2, 5), (3, 5), (1, 4), (4, 5))
# The same, for a small triangle with its length printed inside the drawing.
LABELLED = ((1, 2), (2, 3), (3, 4), (3, 5), (4, 5))


# ---- F. How many copies cover the face? ------------------------------

def tiles(rng):
    a, b = chosen(rng, (3, 2), lambda r: (r.randint(2, 9), r.randint(2, 7)))
    need(a != b)
    small, large = a * b, 4 * a * b

    def drawn(cuts=None):
        return cards(card("Tile", a, b, unit(a), unit(b)),
                     card("Large rectangle", 2 * a, 2 * b, unit(2 * a),
                          unit(2 * b), cuts), above=not cuts)
    fig = drawn()
    return [
        question("count_tiles",
                 "How many tiles fit along the bottom of the large rectangle?",
                 "2", ["%d ÷ %d = 2" % (2 * a, a)], fig),
        question("count_tiles",
                 "How many rows of tiles fit in the large rectangle?", "2",
                 ["%d ÷ %d = 2" % (2 * b, b)], fig),
        question("count_tiles",
                 "How many tiles cover the large rectangle?", "4",
                 ["2 rows of 2 make 4."], fig, worked=drawn((2, 2))),
        question("area_check",
                 "Find the area of each rectangle. Then divide to check how "
                 "many tiles cover the large rectangle.",
                 "%s, %s and 4 tiles" % (unit(small, "cm²"),
                                        unit(large, "cm²")),
                 ["%d × %d = %d" % (a, b, small),
                  "%d × %d = %d" % (2 * a, 2 * b, large),
                  "%d ÷ %d = 4" % (large, small)], fig)]


def another_row(rng):
    a, b, k = chosen(rng, (2, 5, 3), lambda r: (
        r.randint(2, 9), r.randint(2, 9), r.choice((3, 4))))
    need(a != b)
    fig = cards(card("Original", b, a, unit(b), unit(a)))
    return [
        question("scale_up",
                 "The rectangle is enlarged by scale factor %d. Write down the "
                 "length and width of the enlargement." % k,
                 "%d cm by %d cm" % (k * a, k * b),
                 ["%d × %d = %d and %d × %d = %d" % (
                     a, k, k * a, b, k, k * b)], fig),
        question("count_tiles",
                 "How many copies of the original rectangle would cover the "
                 "enlargement with scale factor %d?" % k, str(k * k),
                 ["%d rows of %d make %d." % (k, k, k * k)], fig,
                 worked=cards(card("Enlargement", k * b, k * a,
                                   unit(k * b), unit(k * a), (k, k)),
                              above=False)),
        question("area_predict",
                 "A student says that %d copies cover the enlargement with "
                 "scale factor %d, because %d + %d = %d. Explain the mistake."
                 % (2 * k, k, k, k, 2 * k),
                 "There are %d rows with %d in each row, so multiply." % (k, k),
                 ["%d × %d = %d, not %d + %d" % (k, k, k * k, k, k)], fig),
        question("area_rule",
                 "Every length of a shape is multiplied by k. What is its area "
                 "multiplied by? Explain.", "k²",
                 ["The length and the width are each multiplied by k.",
                  "k × k = k². This works for every shape, because any area "
                  "comes from two lengths multiplied together."], fig)]


def areas_without_sides(rng):
    (p, q), t, left = chosen(rng, ((2, 5), 3, 60), lambda r: (
        r.choice(PAIRS), r.randint(2, 9), r.randrange(20, 100, 10)))
    small, large = t * p * p, t * q * q
    need(large <= 400)
    fig = table(["", "Small badge", "Large badge"],
                ["Ratio of lengths", str(p), str(q)],
                ["Area", unit(small, "cm²"), ""])
    return [
        question("compare_areas",
                 "Write the ratio of the areas, small : large.",
                 "%d : %d" % (p * p, q * q),
                 ["Square each part: %d² : %d²" % (p, q)], fig),
        question("area_scale", "Find the area of the large badge.",
                 unit(large, "cm²"),
                 ["%d parts are %s, so 1 part is %s." % (
                     p * p, unit(small, "cm²"), unit(t, "cm²"))
                  if p > 1 else "1 part is %s." % unit(t, "cm²"),
                  "%d × %d = %d" % (q * q, t, large)], fig),
        question("area_extra",
                 "How much larger is the area of the large badge than the area "
                 "of the small badge?", unit(large - small, "cm²"),
                 ["%d − %d = %d" % (large, small, large - small)], fig),
        question("area_percent",
                 "A different logo is made smaller. Its width is now %d%% of "
                 "the original width, and its shape stays the same. What "
                 "percentage of the original area is left?" % left,
                 show(F(left * left, 100)) + "%",
                 ["The length scale factor is %s." % show(F(left, 100)),
                  "%s² = %s" % (show(F(left, 100)),
                                show(F(left * left, 10000)))])]


# ---- G. Work back from area ------------------------------------------

def recover_a_length(rng):
    (p, q), t, m = chosen(rng, ((3, 5), 3, 4), lambda r: (
        r.choice(PAIRS), r.randint(2, 8), r.randint(2, 8)))
    small, large = t * p * p, t * q * q
    high = places(F(p * t, m), 2)                # height of the small panel
    need(F(1, 6) <= F(t, m * m) < 1 and large <= 400)
    around = [places(2 * (r * m + F(r * t, m)), 1) for r in (p, q)]
    need(high > 0 and around[1] != large)
    fig = table(["", "Small panel", "Large panel"],
                ["Area", unit(small, "cm²"), unit(large, "cm²")],
                ["Width", unit(p * m), ""],
                ["Perimeter", "", unit(around[1])])
    f = F(q, p)
    return [
        question("compare_areas",
                 "Write the ratio of the areas, small : large, in its simplest "
                 "form.", "%d : %d" % (p * p, q * q),
                 ["Divide %d and %d by %d." % (small, large, t)], fig),
        question("length_from_area",
                 "Find the ratio of the lengths, small : large.",
                 "%d : %d" % (p, q),
                 ["Square root each part of the area ratio."], fig),
        question("length_from_area", "Find the width of the large panel.",
                 unit(q * m), [times(p * m, f)], fig),
        question("length_from_area", "Find the perimeter of the small panel.",
                 unit(around[0]),
                 ["A perimeter is a length, so use the ratio of the lengths.",
                  times(around[1], 1 / f)], fig)]


def right_triangle(p, q, tall, wide):
    """N with a right angle at B, in the plan's plate F."""
    a, b, c = (0.0, float(tall)), (0.0, 0.0), (float(wide), 0.0)
    return {"A": a, "B": b, "C": c, "D": interpolate(a, b, p / q),
            "E": interpolate(a, c, p / q)}


SPLIT = [{"vertices": "ADE", "tone": "green"},
         {"vertices": "DBCE", "tone": "peach"}]


def the_part_left(rng):
    (p, q), m, t = chosen(rng, ((3, 5), 2, 4), lambda r: (
        r.choice(PAIRS), r.randint(2, 5), r.randint(2, 6)))
    ab, whole = q * m, t * q * q
    wide = F(2 * whole, ab)
    need(1 <= wide / ab <= 2 and whole <= 400)
    small = t * p * p
    points = right_triangle(p, q, ab, wide)
    labels = {"AD": unit(p * m)}
    givens = ["AB = " + unit(ab), "Area of triangle ABC = "
              + unit(whole, "cm²")]
    fig = nested_figure(points, labels, givens)
    return [
        question("compare_lengths",
                 "Write the ratio of lengths, triangle ADE : triangle ABC, in "
                 "its simplest form.", "%d : %d" % (p, q),
                 ["AD : AB = %d : %d" % (p * m, ab)], fig),
        question("area_scale", "Find the area of triangle ADE.",
                 unit(small, "cm²"),
                 ["The ratio of the areas is %d : %d." % (p * p, q * q),
                  "%d ÷ %d × %d = %d" % (whole, q * q, p * p, small)], fig),
        question("area_remaining", "Find the area of the trapezium DBCE.",
                 unit(whole - small, "cm²"),
                 ["%d − %d = %d" % (whole, small, whole - small)], fig,
                 worked=nested_figure(points, labels, fills=SPLIT,
                                      above=False)),
        question("area_parts",
                 "Write the ratio, area of triangle ADE : area of trapezium "
                 "DBCE, in its simplest form.", ratio(small, whole - small),
                 ["%d : %d" % (small, whole - small)], fig)]


def start_with_parts(rng):
    (p, q), m, t = chosen(rng, ((2, 3), 4, 6), lambda r: (
        r.choice(LABELLED), r.randint(2, 7), r.randint(2, 9)))
    small, strip, whole = t * p * p, t * (q * q - p * p), t * q * q
    base, tall = q * m, F(2 * whole, q * m)
    need(F(1, 2) <= tall / base <= F(5, 4) and whole <= 300 and p * m > 2)
    lean = float(base) * (0.375 if rng is None else rng.uniform(.25, .7))
    a, b, c = (lean, float(tall)), (0.0, 0.0), (float(base), 0.0)
    points = {"A": a, "B": b, "C": c, "D": interpolate(a, b, p / q),
              "E": interpolate(a, c, p / q)}
    fig = nested_figure(points, {"DE": unit(p * m)}, [
        "Area of triangle ADE = " + unit(small, "cm²"),
        "Area of trapezium DBCE = " + unit(strip, "cm²")])
    return [
        question("area_from_total", "Find the area of triangle ABC.",
                 unit(whole, "cm²"),
                 ["%d + %d = %d" % (small, strip, whole)], fig,
                 worked=nested_figure(points, {"DE": unit(p * m)},
                                      fills=SPLIT, above=False)),
        question("compare_areas",
                 "Write the ratio, area of triangle ADE : area of triangle "
                 "ABC, in its simplest form.", "%d : %d" % (p * p, q * q),
                 ["Divide %d and %d by %d." % (small, whole, t)], fig),
        question("length_from_area", "Find the length of BC.", unit(base),
                 ["The ratio of the lengths is %d : %d." % (p, q),
                  times(p * m, F(q, p))], fig),
        question("part_of_side", "What fraction of AB is DB?",
                 "%d/%d" % (F(q - p, q).numerator, F(q - p, q).denominator),
                 ["AD is %d/%d of AB." % (p, q),
                  "1 − %d/%d = %d/%d" % (p, q, q - p, q)], fig)]


# ---- H. How many fit inside? -----------------------------------------

def chocolate(rng):
    edge, mass = chosen(rng, (2, 10), lambda r: (
        r.randint(1, 6), r.randrange(5, 65, 5)))
    big = 2 * edge
    fig = picture("solids", above=True, solids=[
        solid("Small cube", (edge,) * 3, edge=unit(edge),
              note=unit(mass, "g")),
        solid("Large cube", (big,) * 3, edge=unit(big), note="? g")])
    return [
        question("volume_predict",
                 "The small cube has a mass of %d g. Predict the mass of the "
                 "large cube, and say how you decided." % mass,
                 "Any prediction with a reason",
                 ["Do not mark this as right or wrong. Compare it with the "
                  "last answer in this stage."], fig),
        question("count_cubes",
                 "How many of the small cubes would cover the bottom of the "
                 "large cube?", "4", ["2 across and 2 back"], fig),
        question("count_cubes",
                 "How many layers of small cubes would fill the large cube?",
                 "2", ["%d ÷ %d = 2" % (big, edge)], fig),
        question("mass_scale",
                 "Find the mass of the large cube. Explain your answer.",
                 unit(8 * mass, "g"),
                 ["2 layers of 4 make 8 cubes.",
                  "8 × %d = %d" % (mass, 8 * mass)], fig,
                 worked=picture("layers", size=[big] * 3, cells=[2, 2, 2],
                                note="4 cubes"))]


def hidden_centre(rng):
    n = pick(rng, 3, (3, 4, 5))
    inside = (n - 2) ** 3
    fig = picture("solids", above=True, solids=[
        solid("", (n,) * 3, cells=(n,) * 3)])
    return [
        question("count_cubes", "How many small cubes are in the bottom layer?",
                 str(n * n), ["%d × %d = %d" % (n, n, n * n)], fig),
        question("count_cubes",
                 "How many small cubes are in the whole of the large cube?",
                 str(n ** 3), ["%d layers of %d" % (n, n * n),
                               "%d × %d = %d" % (n, n * n, n ** 3)], fig),
        question("hidden_cubes",
                 "The outside of the large cube is painted, underneath as "
                 "well. How many of the small cubes have no paint on them?",
                 str(inside),
                 ["Take away the outside layer on every side.",
                  "%d − 2 = %d" % (n, n - 2) if n > 3 else
                  "Only the cube in the very centre is left.",
                  "%d × %d × %d = %d" % (n - 2, n - 2, n - 2, inside)], fig,
                 worked=picture("plans", count=n)),
        question("volume_rule",
                 "Every length of a solid is multiplied by k. What is its "
                 "volume multiplied by? Explain.", "k³",
                 ["A layer has k² copies and there are k layers.",
                  "k² × k = k³. This also works for fractions, because three "
                  "lengths are each multiplied by k."], fig)]


def volumes_without_cubes(rng):
    (a, b, h), (p, q) = chosen(rng, ((3, 4, 6), (2, 3)), lambda r: (
        (r.randint(2, 8), r.randint(2, 8), r.randint(3, 12)),
        r.choice(PAIRS)))
    f = F(q, p)
    space, skin = a * b * h, 2 * (a * b + b * h + a * h)
    high = places(h * f, 1)
    large, outside = places(space * f ** 3, 1), places(skin * f ** 2, 1)
    need(large <= 3000 and (rng is None or large != outside))
    fig = table(["", "Small solid", "Large solid"],
                ["Height", unit(h), unit(high)],
                ["Volume", unit(space, "cm³"), ""],
                ["Surface area", unit(skin, "cm²"), ""])
    return [
        question("scale_factor",
                 "Find the length scale factor from the small solid to the "
                 "large solid.", factor(f),
                 ["%s ÷ %d = %s" % (show(high), h, factor(f))], fig),
        question("compare_volumes",
                 "Find the volume scale factor from the small solid to the "
                 "large solid.", factor(f ** 3),
                 ["Cube the length scale factor.",
                  power(f, 3)], fig),
        question("volume_scale", "Find the volume of the large solid.",
                 unit(large, "cm³"), [times(space, f ** 3, "cm³")], fig),
        question("surface_scale", "Find the surface area of the large solid.",
                 unit(outside, "cm²"),
                 ["Surface area is an area, so square the length scale "
                  "factor.", power(f, 2),
                  times(skin, f ** 2, "cm²")], fig)]


def power(f, n):
    """(3/2)³ = 27/8, or 3³ = 27."""
    raised = {2: "²", 3: "³"}[n]
    base = str(f) if f.denominator == 1 else "(%s)" % factor(f)
    return "%s%s = %s" % (base, raised, factor(f ** n))


def undo_volume(rng):
    (p, q), t, m = chosen(rng, ((2, 3), 16, 6), lambda r: (
        r.choice(PAIRS[:5]), r.randint(2, 20), r.randint(2, 9)))
    need(t * q ** 3 <= 1500 and q * m <= 40)
    small, large = t * p ** 3, t * q ** 3
    fig = table(["", "Small solid", "Large solid"],
                ["Volume", unit(small, "cm³"), unit(large, "cm³")],
                ["Edge", "", unit(q * m)])
    return [
        question("compare_volumes",
                 "Write the ratio of the volumes, small : large, in its "
                 "simplest form.", "%d : %d" % (p ** 3, q ** 3),
                 ["Divide %d and %d by %d." % (small, large, t)], fig),
        question("length_from_volume",
                 "Find the ratio of the lengths, small : large.",
                 "%d : %d" % (p, q),
                 ["Cube root each part of the volume ratio."], fig),
        question("length_from_volume",
                 "An edge of the large solid is %d cm. Find the matching edge "
                 "of the small solid." % (q * m), unit(p * m),
                 [times(q * m, F(p, q))], fig),
        question("surface_scale",
                 "Find the ratio of the surface areas, small : large.",
                 "%d : %d" % (p * p, q * q),
                 ["Square each part of the length ratio."], fig)]


# ---- I. Mass and capacity --------------------------------------------

def giant_statue(rng):
    high, mass = chosen(rng, (30, F(3)), lambda r: (
        r.randrange(15, 60, 5), F(r.randint(3, 16), 2)))
    tall = F(high * 10, 100)
    fig = table(["", "Model statue", "Giant statue"],
                ["Height", unit(high), unit(tall, "m")],
                ["Mass", unit(mass, "kg"), ""])
    return [
        question("scale_factor",
                 "Find the length scale factor from the model to the giant "
                 "statue.", "10",
                 ["%s = %s" % (unit(tall, "m"), unit(high * 10)),
                  "%d ÷ %d = 10" % (high * 10, high)], fig),
        question("mass_scale",
                 "How many times as heavy as the model is the giant statue?",
                 "1000 times",
                 ["The same material means mass changes in the same way as "
                  "volume.", "10³ = 1000"], fig),
        question("mass_scale",
                 "Find the mass of the giant statue, in tonnes. 1 tonne = "
                 "1000 kg.", unit(mass, "tonnes"),
                 ["%s × 1000 = %s" % (show(mass), unit(mass * 1000, "kg"))],
                 fig),
        question("hollow",
                 "The giant statue is made hollow instead. Is it still 1000 "
                 "times as heavy as the solid model? Explain.",
                 "No. It has less material than a solid statue.",
                 ["The scale factor for mass needs the same material all the "
                  "way through both statues."], fig)]


SMALLER = {2: "halved", 3: "divided by 3", 4: "divided by 4",
           5: "divided by 5", 10: "divided by 10"}
MORE = {2: "doubled", 3: "multiplied by 3", 4: "multiplied by 4",
        5: "multiplied by 5"}


def what_changed(rng):
    a, (b, d), c, e = chosen(rng, (2, (2, 2), 2, 2), lambda r: (
        r.choice((2, 3, 4, 5, 10)),
        r.choice(((2, 2), (2, 4), (3, 3), (4, 2), (4, 4), (3, 2), (5, 5))),
        r.choice(tuple(MORE)), r.choice(tuple(MORE))))
    heavier = F(b ** 3, d)
    return [
        question("mass_change",
                 "Every length of a solid model is %s. The material stays the "
                 "same. What fraction of the mass is left?" % SMALLER[a],
                 "1/%d" % a ** 3,
                 ["The length scale factor is 1/%d." % a,
                  power(F(1, a), 3)]),
        question("mass_change",
                 "Every length of a solid is %s, and its density is %s. "
                 "What is its mass multiplied by?" % (MORE[b], SMALLER[d]),
                 factor(heavier),
                 ["The volume is multiplied by %d³ = %d." % (b, b ** 3),
                  "Mass = density × volume",
                  "%d ÷ %d = %s" % (b ** 3, d, factor(heavier))]),
        question("volume_one_way",
                 "Only the height of a cuboid is %s. The length and the width "
                 "stay the same. What is the volume multiplied by?" % MORE[c],
                 str(c),
                 ["Only one of the three lengths changes, so the new cuboid is "
                  "not similar to the old one."]),
        question("paint",
                 "Every edge of a cube is %s. How many times as much paint is "
                 "needed to cover the outside? The paint is equally thick on both cubes."
                 % MORE[e], "%d times" % e ** 2,
                 ["Paint covers an area.", "%d² = %d" % (e, e * e)])]


def fill_the_tank(rng):
    (p, q), t, m = chosen(rng, ((2, 5), 1, 12), lambda r: (
        r.choice(((2, 3), (2, 5), (3, 4), (3, 5), (4, 5), (2, 7), (3, 7))),
        r.randint(1, 3), r.randint(4, 15)))
    small, large = t * p ** 3, t * q ** 3
    loads, left = divmod(large, small)
    need(large <= 400 and q * m <= 90 and left)
    fig = table(["", "Small tank", "Large tank"],
                ["Capacity", unit(small, "litres"), unit(large, "litres")],
                ["Inside depth", unit(p * m), ""])
    steps = ["%d ÷ %d is between %d and %d." % (large, small, loads,
                                                loads + 1),
             "%d × %d = %d" % (loads, small, loads * small)]
    return [
        question("length_from_volume",
                 "Find the ratio of the inside lengths, small : large.",
                 "%d : %d" % (p, q),
                 (["The ratio of the capacities is %d : %d." % (
                     p ** 3, q ** 3)] if t > 1 else [])
                 + ["Cube root each part of the capacity ratio."], fig),
        question("length_from_volume", "Find the inside depth of the large "
                 "tank.", unit(q * m), [times(p * m, F(q, p))], fig),
        question("full_loads",
                 "The small tank is filled and emptied into the large tank, "
                 "again and again. How many times can this be done before the "
                 "large tank would overflow?", str(loads), steps, fig),
        question("volume_left",
                 "The large tank has been given as many full loads from the "
                 "small tank as it can hold. How many more litres are needed "
                 "to fill it?", unit(left, "litre" if left == 1 else "litres"),
                 ["%d − %d = %d" % (large, loads * small, left)], fig)]


# ---- J. One object, new units ----------------------------------------

def square_metre(rng):
    area = chosen(rng, F(12, 5), lambda r: places(
        F(r.choice([n for n in range(2, 95) if n % 10]), 10), 1))
    fig = picture("grids", above=True)
    return [
        question("square_units",
                 "How many of the 1 cm squares fit along one side of the "
                 "square metre?", "100", ["1 m = 100 cm"], fig),
        question("square_units",
                 "How many rows of 1 cm squares fit in the square metre?",
                 "100", ["The other side is also 100 cm."], fig),
        question("square_units", "Write 1 m² in cm².", "10,000 cm²",
                 ["100 × 100 = 10,000"], fig),
        question("convert_area", "Write %s in cm²." % unit(area, "m²"),
                 unit(area * 10000, "cm²"),
                 ["%s × 10,000 = %s" % (show(area), show(area * 10000))], fig)]


def guess_before_stacking(rng):
    fig = picture("solids", above=True, solids=[
        solid("", (1, 1, 1), edge="1 m")])
    return [
        question("cube_predict",
                 "Predict how many of the 1 cm cubes will fill the large cube. "
                 "Say how you decided.", "Any prediction with a reason",
                 ["Do not mark this as right or wrong. Compare it with the "
                  "last answer in this stage."], fig),
        question("cube_count", "How many 1 cm cubes cover the bottom of the "
                 "large cube?", "10,000", ["100 × 100 = 10,000"], fig),
        question("cube_count", "How many layers of 1 cm cubes fill the large "
                 "cube?", "100", ["1 m = 100 cm"], fig),
        question("cubic_metre", "Write 1 m³ in cm³.", "1,000,000 cm³",
                 ["100 × 100 × 100 = 1,000,000", "This is one million."], fig,
                 worked=picture("solids", solids=[
                     solid("", (1, 1, 1), (10, 10, 10), "1 m",
                           "Each block is 10 cm long")]))]


def litres_in_a_cube(rng):
    space = chosen(rng, F(75, 1000), lambda r: F(
        r.choice([n for n in range(12, 98) if n % 10]),
        r.choice((1000, 1000, 100))))
    fig = picture("solids", above=True, separate=True, solids=[
        solid("", (1, 1, 1), (10, 10, 10), "10 cm"),
        solid("", (1, 1, 1), (10, 10, 10), "1 m")])
    return [
        question("litres_cube",
                 "A cube has inside edges of 10 cm. How many litres does it "
                 "hold?", "1 litre",
                 ["10 × 10 × 10 = 1000, so it holds 1000 cm³.",
                  "1000 cm³ is 1000 mL, which is 1 litre."], fig),
        question("cube_count",
                 "How many 10 cm cubes fit along one edge of a 1 m cube?",
                 "10", ["100 ÷ 10 = 10"], fig),
        question("litres_metre", "Write 1 m³ in litres.", "1000 litres",
                 ["10 × 10 × 10 = 1000 cubes, and each holds 1 litre."], fig),
        question("convert_capacity", "Write %s in millilitres."
                 % unit(space, "m³"), unit(space * 1000000, "mL"),
                 ["1 m³ is 1,000,000 mL.",
                  "%s × 1,000,000 = %s" % (show(space),
                                           show(space * 1000000))], fig)]


def reverse_conversions(rng):
    a, b, c = chosen(rng, (F(9, 2), F(7, 2), F(62, 100)), lambda r: (
        F(r.choice([n for n in range(12, 99) if n % 10]), 10),
        F(r.choice([n for n in range(12, 99) if n % 10]), 10),
        F(r.choice([n for n in range(12, 99) if n % 10]), 100)))
    wide, back, high = chosen(rng, (80, 50, F(4, 10)), lambda r: (
        r.randrange(50, 130, 10), r.randrange(30, 80, 5),
        F(r.randint(2, 9), 10)))
    up = high * 100
    litres = places(F(wide * back) * up / 1000, 0)
    need(wide > back)
    return [
        question("convert_area", "Write %s in m²." % unit(a * 10000, "cm²"),
                 unit(a, "m²"), ["1 m² is 10,000 cm².",
                                 "%s ÷ 10,000 = %s" % (show(a * 10000),
                                                       show(a))]),
        question("convert_volume", "Write %s in cm³." % unit(b * 1000, "mm³"),
                 unit(b, "cm³"),
                 ["1 cm³ is 10 × 10 × 10 = 1000 mm³.",
                  "%s ÷ 1000 = %s" % (show(b * 1000), show(b))]),
        question("convert_volume", "Write %s in m³." % unit(c * 1000000, "cm³"),
                 unit(c, "m³"),
                 ["1 m³ is 1,000,000 cm³.",
                  "%s ÷ 1,000,000 = %s" % (show(c * 1000000), show(c))]),
        question("tank_litres",
                 "The inside of a tank is a cuboid, %d cm long, %d cm wide and "
                 "%s m high. How many litres does it hold?" % (
                     wide, back, show(high)), unit(litres, "litres"),
                 ["%s = %s" % (unit(high, "m"), unit(up)),
                  "%d × %d × %s = %s" % (wide, back, show(up),
                                         unit(wide * back * up, "cm³")),
                  "%s ÷ 1000 = %s" % (show(wide * back * up),
                                      show(litres))])]


# ---- K. Mixed examination practice -----------------------------------

def which_quantity(rng):
    (p, q), m, t = chosen(rng, ((3, 5), 6, 2), lambda r: (
        r.choice(PAIRS), r.randint(4, 9), r.randint(2, 9)))
    # No logo can have more area than a circle of the same perimeter.
    need(t * p * p * 12.6 <= (p * m) ** 2 and t * q * q <= 400)
    n, grams = chosen(rng, (20, 250), lambda r: (
        r.choice((10, 20, 30, 40, 50)), r.randrange(50, 500, 50)))
    heavy = places(F(grams * n ** 3, 1000), 0)
    need(heavy <= 12000)
    (u, v), s = chosen(rng, ((3, 4), 15), lambda r: (
        r.choice(((1, 2), (2, 3), (3, 4), (2, 5), (3, 5), (4, 5))),
        r.randint(2, 40)))
    need(200 <= s * v ** 3 <= 2500 and s * v ** 3 % 10 == 0)
    side = pick(rng, 30, (20, 30, 40, 50, 60, 70, 80, 90, 120))
    back = F(u, v)
    return [
        question("area_scale",
                 "Two logos are similar. Their perimeters are %d cm and %d cm. "
                 "The area of the smaller logo is %d cm². Find the area of the "
                 "larger logo." % (p * m, q * m, t * p * p),
                 unit(t * q * q, "cm²"),
                 ["Length scale factor: %d ÷ %d = %s" % (
                     q * m, p * m, factor(F(q, p))),
                  "Area scale factor: " + power(F(q, p), 2),
                  times(t * p * p, F(q * q, p * p), "cm²")]),
        question("mass_scale",
                 "A solid model of a stone is made of the same material as the "
                 "stone. The scale is 1 : %d. The model has a mass of %d g. "
                 "Find the mass of the stone, in kilograms." % (n, grams),
                 unit(heavy, "kg"),
                 ["Mass scale factor: %d³ = %s" % (n, show(n ** 3)),
                  times(grams, n ** 3, "g"),
                  "%s ÷ 1000 = %s" % (show(grams * n ** 3), show(heavy))]),
        question("volume_scale",
                 "Two bottles are similar on the inside. Their inside heights "
                 "are in the ratio %d : %d. The larger bottle holds %d mL. "
                 "Find how much the smaller bottle holds." % (u, v, s * v ** 3),
                 unit(s * u ** 3, "mL"),
                 ["Volume scale factor: " + power(back, 3),
                  times(s * v ** 3, back ** 3, "mL")]),
        question("square_side",
                 "A square has an area of %s. Find the length of one side, in "
                 "centimetres." % unit(F(side * side, 10000), "m²"),
                 unit(side),
                 ["Square root: the side is %s." % unit(F(side, 100), "m"),
                  "%s × 100 = %d" % (show(F(side, 100)), side)])]


CUBES = (F(11, 10), F(12, 10), F(13, 10), F(14, 10), F(15, 10), F(9, 10),
         F(8, 10), F(7, 10), F(6, 10), F(1, 2))


def work_backwards(rng):
    (p, q), t = chosen(rng, ((7, 10), 2), lambda r: (
        r.choice(PAIRS + ((7, 10), (5, 6), (5, 7), (3, 10))),
        r.randint(2, 12)))
    need(t * q * q <= 500 and q >= 3)
    n, area = chosen(rng, (50, 24), lambda r: (
        r.choice((20, 25, 50, 100)), r.randint(8, 60)))
    real = places(F(area * n * n, 10000), 1)
    need(1 <= real <= 60)
    (u, v), m, s = chosen(rng, ((2, 3), 4, 5), lambda r: (
        r.choice(PAIRS), r.randint(2, 7), r.randint(2, 9)))
    ab, cd, total = u * m, v * m, s * (u * u + v * v)
    small = s * u * u
    tall = F(2 * small, ab)
    need(F(2, 5) <= tall / ab <= 1 and ab >= 4 and total <= 300)
    k = pick(rng, F(12, 10), CUBES)
    gap = abs(k ** 3 - 1) * 100
    up = k > 1
    ao = math.hypot(float(ab) / 2, float(tall))
    cross = crossing_figure(
        crossing(ao, ao, ab, F(v, u)),
        {"AB": unit(ab), "CD": unit(cd)}, above=False)
    return [
        question("surface_to_volume",
                 "Two solids are similar. Their surface areas are %d cm² and "
                 "%d cm². Find the ratio of their volumes, small : large." % (
                     t * p * p, t * q * q), "%d : %d" % (p ** 3, q ** 3),
                 ["Areas %d : %d" % (p * p, q * q),
                  "Lengths %d : %d" % (p, q),
                  "Cube each part of the length ratio."]),
        question("plan_area",
                 "A plan has a scale of 1 : %d. A floor has an area of %d cm² "
                 "on the plan. Find the real area of the floor, in m²." % (
                     n, area), unit(real, "m²"),
                 ["Area scale factor: %d² = %s" % (n, show(n * n)),
                  times(area, n * n, "cm²"),
                  "%s ÷ 10,000 = %s" % (show(area * n * n), show(real))]),
        question("area_parts",
                 "AB is parallel to CD. AD and BC are straight lines that "
                 "cross at O. The two triangles have a total area of %d cm². "
                 "Find the area of the smaller triangle." % total,
                 unit(small, "cm²"),
                 ["Lengths %d : %d, so areas %d : %d" % (u, v, u * u, v * v),
                  "%d ÷ %d = %d for each part" % (total, u * u + v * v, s)]
                 + (["%d × %d = %d" % (u * u, s, small)] if u > 1 else []),
                 cross),
        question("percent_from_mass",
                 "Two solids are similar and made of the same material. The "
                 "second solid is %s%% %s than the first. Find the percentage "
                 "%s in length from the first solid to the second." % (
                     show(gap), "heavier" if up else "lighter",
                     "increase" if up else "decrease"),
                 show(abs(k - 1) * 100) + "%",
                 ["The mass is multiplied by %s." % show(k ** 3),
                  "The cube root of %s is %s." % (show(k ** 3), show(k)),
                  "%s is a %s of %s%%." % (
                      show(k), "rise" if up else "fall",
                      show(abs(k - 1) * 100))])]


# ---- L. Connected reasoning ------------------------------------------

def missing_top(rng):
    (p, q), m, v = chosen(rng, ((1, 3), 10, 50), lambda r: (
        r.choice(((1, 2), (1, 3), (2, 3), (2, 5), (3, 5), (1, 4), (3, 4))),
        r.randint(3, 12), r.randrange(4, 60, 2)))
    high, cut = q * m, p * m
    whole, top = v * q ** 3, v * p ** 3
    radius = math.sqrt(3 * whole / (math.pi * high))
    need(12 <= high <= 40 and whole <= 6000)
    need(.18 <= radius / high <= .7)
    half = high * .5 ** (1 / 3)
    answer = math.floor(half * 10 + .5) / 10
    need(abs(half * 10 % 1 - .5) > .02)
    fig = picture("cone", above=True, height=high, cut=cut, radius=radius,
                  labels=[unit(high), unit(cut)],
                  note="Whole cone: " + unit(whole, "cm³"))
    f = F(p, q)
    return [
        question("cone_removed",
                 "Find the volume of the small cone that is removed.",
                 unit(top, "cm³"),
                 ["Length scale factor: %d ÷ %d = %s" % (cut, high, factor(f)),
                  "Volume scale factor: " + power(f, 3),
                  times(whole, f ** 3, "cm³")], fig),
        question("cone_left",
                 "Find the volume that is left after the small cone is "
                 "removed.", unit(whole - top, "cm³"),
                 ["%d − %d = %d" % (whole, top, whole - top)], fig),
        question("compare_faces",
                 "Find the ratio, area of the cut face : area of the original "
                 "base.", "%d : %d" % (p * p, q * q),
                 ["Lengths %d : %d" % (p, q),
                  "Square each part. Both faces are circles."], fig),
        question("cone_half",
                 "Start again with a whole cone of height %d cm. How far from "
                 "the tip should the cut be, so that exactly half of the "
                 "volume is removed? Give your answer to 1 decimal place."
                 % high, "%.1f cm" % answer,
                 ["The volume scale factor is 1/2.",
                  "The length scale factor is the cube root of 1/2, which is "
                  "about 0.7937.", "%d × 0.7937 ≈ %.1f" % (high, answer)],
                 fig)]


def design_decisions(rng):
    (p, q), m, x = chosen(rng, ((2, 3), 4, 12), lambda r: (
        r.choice(LABELLED), r.randint(2, 6), r.randint(2, 18)))
    db = places(F(x * (q - p), p), 0)
    de, bc = p * m, q * m
    need(db != x and x + db <= 30 and 2 <= de <= 24)
    long = x + db
    slope = chosen(rng, F(5, 6), lambda r: F(r.randint(8, 12), 10))
    ac = long * slope
    need(abs(long - ac) < bc * F(9, 10) and bc < F(9, 10) * (long + ac))
    need(F(2, 3) <= F(bc) / long <= F(8, 5))
    nest = nested_figure(
        nested(long, ac, bc, F(p, q)),
        {"AD": "x cm", "DB": unit(db), "DE": unit(de), "BC": unit(bc)},
        above=False)
    (u, v), t = chosen(rng, ((3, 4), 12), lambda r: (
        r.choice(((1, 2), (2, 3), (3, 4), (2, 5), (3, 5), (4, 5))),
        r.randint(2, 15)))
    a, b = t * u * u, t * v * v
    need(b <= 500)
    k, mass = chosen(rng, (2, 250), lambda r: (
        r.choice((2, 3, 4, 5)), r.choice((40, 50, 80, 120, 125, 200, 250,
                                          300, 400, 500))))
    limit = places(F(mass * k ** 3, 1000), 1)
    need(limit <= 30)
    g = pick(rng, 2, (2, 3, 4))
    return [
        question("side_equation",
                 "DE is parallel to BC. Form an equation and solve it to find "
                 "x.", str(x),
                 ["AD matches AB, and AB = x + %d." % db,
                  "x/(x + %d) = %d/%d" % (db, de, bc),
                  "%dx = %d(x + %d)" % (q, p, db) if p > 1 else
                  "%dx = x + %d" % (q, db),
                  ("x = %d" % x) if q - p == 1 else
                  "%dx = %d, so x = %d" % (q - p, p * db, x)], nest),
        question("area_difference",
                 "Two solids are similar. Their volumes are in the ratio "
                 "%d : %d. The difference between their surface areas is "
                 "%d cm². Find both surface areas." % (
                     u ** 3, v ** 3, b - a),
                 "%d cm² and %d cm²" % (a, b),
                 ["Lengths %d : %d, so areas %d : %d" % (u, v, u * u, v * v),
                  "The difference is %d − %d = %d parts." % (
                      v * v, u * u, v * v - u * u),
                  "%d ÷ %d = %d for each part" % (b - a, v * v - u * u, t)]),
        question("mass_limit",
                 "A solid ornament has a mass of %d g. A larger, similar "
                 "ornament is made of the same material. Its mass must not be "
                 "more than %s kg. Find the largest possible length scale "
                 "factor." % (mass, show(limit)), str(k),
                 ["%s kg = %s g" % (show(limit), show(limit * 1000)),
                  "%s ÷ %d = %d" % (show(limit * 1000), mass, k ** 3),
                  "The cube root of %d is %d." % (k ** 3, k)]),
        question("capacity_per_area",
                 "Every length of a closed box is %s, inside and outside. "
                 "Explain why the capacity for each square centimetre of "
                 "outside surface is also %s." % (MORE[g], MORE[g]),
                 "The capacity is multiplied by %d but the surface area only "
                 "by %d." % (g ** 3, g ** 2),
                 ["%d³ = %d and %d² = %d" % (g, g ** 3, g, g * g),
                  "%d ÷ %d = %d" % (g ** 3, g ** 2, g),
                  "For any scale factor k this is k³ ÷ k² = k."])]


BUILDERS = (
    tiles, another_row, areas_without_sides, recover_a_length, the_part_left,
    start_with_parts, chocolate, hidden_centre, volumes_without_cubes,
    undo_volume, giant_statue, what_changed, fill_the_tank, square_metre,
    guess_before_stacking, litres_in_a_cube, reverse_conversions,
    which_quantity, work_backwards, missing_top, design_decisions,
)
