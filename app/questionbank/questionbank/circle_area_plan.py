"""Circles and sectors: teaching plan (v1).

Role: plan · Part of: questionbank/measures · Pure

Built to docs/MEASURES_CIRCLES.txt, whose STATUS says how its stages map to
these. Stages 7, 14, 16 and 19 use ideas from docs/LESSON_IDEAS.txt.
"""

TOPIC = "Circles and sectors"
KEY = "area.circles"
VERSION = 1
PREFIX = "geometry.circle_area."

EXACT = "Leave π in your answers."
ONE_PLACE = "Give answers to 1 decimal place."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Parts of a circle", "parts parts names names",
     "O is the centre. AB is a straight line through O."),
    ("Rolling a wheel", "ratio ratio names around",
     "In one full turn, a wheel rolls a distance equal to its "
     "circumference."),
    ("Circumference", "around around radius around_decimal",
     "Circumference = π × diameter."),
    ("From a circle to a rectangle", "rearrange rearrange rearrange "
     "rearrange", "A circle is cut into equal sectors. The sectors are put "
     "side by side, pointing up and down in turn. " + EXACT),
    ("Area of a circle", "area area radius area_decimal",
     "Area = π × radius²."),
    ("Half and quarter circles", "part_area part_edge part_area part_edge",
     EXACT + " The perimeter is the whole way round, with the straight "
     "edges."),
    ("Circles in real problems", "applied applied applied applied",
     "Give lengths and areas to 1 decimal place."),
    ("Fractions of a circle", "fraction arc sector sector_edge",
     EXACT + " Find the fraction of the full turn first."),
    ("The larger sector", "fraction arc sector sector_edge",
     EXACT + " The shaded sector is the larger one."),
    ("Sectors with a calculator", "arc sector sector_edge error", ONE_PLACE),
    ("Working backwards", "find_angle find_angle find_radius find_radius",
     "Each question is about a different sector."),
    ("Rings", "area ring ring error",
     EXACT + " Both circles have the same centre."),
    ("Semicircular ends", "compound compound compound compound",
     "This shape is a rectangle with a semicircle on each end. For the "
     "first three questions, lengths are in cm. Give exact answers in terms "
     "of π."),
    ("A circle in a square", "parts compound compound compound",
     EXACT + " The circle touches all four sides of the square."),
    ("Three semicircles", "parts compound compound proof",
     "Each side of a right-angled triangle is the diameter of a "
     "semicircle. " + EXACT),
    ("Mixed problems", "mixed mixed mixed mixed",
     "Give exact answers. Keep π where needed."),
    ("Using a circle theorem first", "theorem theorem theorem theorem",
     "A, B and C are on a circle with centre O. Give the angle exactly and "
     "explain your reasoning. Round lengths and areas to 1 decimal place."),
    ("Between a chord and an arc", "sector segment segment segment",
     EXACT + " O is the centre of the circle. A segment is the part between "
     "a chord and its arc."),
    ("Segments at any angle", "sector segment segment segment",
     "The area of a triangle is ½ab sin(C)."),
    ("Challenge: overlapping circles", "proof overlap overlap overlap",
     "Challenge. Work without a calculator."),
)
FOUNDATION = 16


def form_id(code):
    return PREFIX + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Circles and sectors stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Circles and sectors position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
