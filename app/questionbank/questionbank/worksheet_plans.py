"""What goes on each homework worksheet: one Easy, Medium and Hard plan per ladder.

Role: settings · Part of: questionbank/worksheets · Pure

A worksheet is a different job from a ladder. A ladder is taught, one step
at a time. A worksheet is set as homework: short instructions, lots of
quick questions, no writing space.

Each level is a list of exercises, in the order they are printed.

    drill("1 3.1-2")       one numbered question with lettered parts
    problems("12.2 12.4")  worded questions, each with its own number
    stretch(drill("20"))   the same, printed under the Extension heading

The numbers point at the ladder. "3" is all of stage 3, "3.2" is its second
question and "3.1-3" its first three. Questions are drawn from fresh seeded
sets of those positions, so one position gives many different questions.

Levels
    easy     entry questions: early stages, or the first steps of a later one
    medium   the main content of the ladder, with nothing from Extension
    hard     the last stages of the ladder and an Extension section, with
             nothing from Easy. Where a ladder has Higher stages, mostly those

Every exercise is all Foundation or all Higher (progression.py), so a sheet
can mark its Higher exercises.

A ladder made shorter in shorter_ladders.py keeps its homework: the numbers
here are the stages of the long ladder, which still makes the questions.

The wording of an exercise is taken from the ladder's own questions. Give a
wording here only when the ladder has none (a bare expression) or when it
is written for teaching rather than for homework.
"""

LEVELS = ("easy", "medium", "hard")


# The optional final discussions and Apply activities live in reasoning.py.


# ---- Building blocks -------------------------------------------------

def drill(refs, say=None, most=12, whole=False, pictures=True):
    """Lettered parts under one instruction. most limits the parts.

    whole keeps each part's full sentence below the instruction.
    pictures=False leaves out drawings that only repeat the words.
    """
    return {"kind": "drill", "section": "practice", "refs": refs,
            "say": say, "most": most, "whole": whole,
            "pictures": pictures}


def problems(refs, most=4):
    """Separate worded questions, printed in full."""
    return {"kind": "problems", "section": "apply", "refs": refs,
            "say": None, "most": most, "whole": True,
            "pictures": True}


def stretch(exercise):
    """Move an exercise into the Extension section."""
    return dict(exercise, section="extension")


# ---- Repeated wording ------------------------------------------------

EXPAND = "Expand"
COLLECT = "Expand and simplify"
FACTORISE = "Factorise fully"
SOLVE = "Solve"
SIMPLIFY = "Simplify"
FULLY = "Simplify fully"
VALUE = "Work out the value of each expression"
SUBJECT = "Make the letter in brackets the subject of each formula"
POSITIVE = SUBJECT + ". Every letter is positive"
ONE_FRACTION = "Write as a single fraction in its simplest form"
FIND_X = "Find the value of x"
PERIMETER = "Find the value of x in each shape"
FIND_ANGLE = "Find the angle marked x"
FIND_BOTH = "Find the angles marked x and y"
ONE_PLACE = "Find x to one decimal place"
AREA_PLACE = ("Find the area to one decimal place. Lengths are in "
              "centimetres")
TWO_PLACES = "Solve. Give your answers to two decimal places"
EXACT = "Solve. Give exact answers"
NTH = "Find the nth term of each arithmetic sequence"
WITHOUT = "Find each amount without a calculator"
IN_FORM = "Write each number in standard form"
IN_FULL = "Write each answer as an ordinary number"
WORK_IN_FORM = "Work out each answer. Give it in standard form"
COMPARE_FORMS = "Write <, > or = in each box to make a correct statement"
SOLVE_PAIR = "Solve each pair of simultaneous equations"
EXACT_PAIR = SOLVE_PAIR + ". Give exact answers"
RATIO_X = "Find x"
AS_ONE_LINE = "Find the equation of each line"


# ---- Facts a ladder states above its questions -----------------------

# A ladder can tell the student something once, above a whole stage. A
# worksheet has no stages, so these facts are printed with the questions.
CENTRE = "O is the centre of each circle"
SHOWN_CENTRE = "Where O is shown, it is the centre"
TANGENT = "UT is a tangent to the circle at A"

# Keys are a stage, or a (stage, question) pair.
SIMPLIFIED = "Work out. Simplify your answers"

GIVENS = {
    "circle.theorems": {
        **dict.fromkeys((5, 8, 9, 11), CENTRE),
        14: "AB is a diameter of each circle and O is the centre",
        22: "ABE is a straight line",
        24: "O is the centre. Diagrams are not drawn to scale",
        27: SHOWN_CENTRE, 28: SHOWN_CENTRE,
    },
    "circle.tangents": {
        **dict.fromkeys((3, 4, 5), TANGENT + " and O is the centre"),
        8: "PA and PB are tangents. Diagrams are not drawn to scale",
        9: "PA and PB are tangents",
        10: "PA and PB are tangents and O is the centre",
        18: TANGENT, 19: TANGENT, 20: TANGENT, 21: TANGENT,
        (24, 1): "PA and PB are tangents",
        (24, 2): TANGENT,
    },
    "circle.connected": {
        **dict.fromkeys((3, 4, 5, 13, 16, 18), "O is the centre of the "
                                               "circle"),
        8: "AB is parallel to DC",
        9: "AC and BD cross at X",
        12: TANGENT + " and is parallel to BC",
        14: SHOWN_CENTRE, 17: SHOWN_CENTRE,
    },
    "angles.connected": {
        5: "PAQ is a straight line parallel to BC",
        6: "PAQ and RBCT are parallel straight lines",
        7: "AB is parallel to CD. AD and BC are straight lines",
        8: "Arrows show parallel lines and ticks show equal lengths",
        9: "The lines through A and B are parallel",
    },
    "pythagoras.full": {21: "O is the centre", 22: "O is the centre"},
    "averages.full": {
        26: "The numbers are in order, smallest first",
        27: "The numbers are positive whole numbers in order, smallest "
            "first. A mode that is given is the only mode",
    },
    "bearings.full": {
        (26, 3): "Give the bearing to the nearest degree",
        (26, 4): "Give the bearing to the nearest degree",
        27: "Give exact answers",
    },
    "statistics.box": {
        1: "Each card is one score. The scores are in order",
        **{(2, n): "The quartiles are the medians of the two halves"
           for n in (2, 3, 4)},
        8: "A smaller time is a faster time",
        11: "The scores are in order",
    },
    "statistics.scatter": {
        5: "Correlation is strong when the points are close to a line",
        7: "The graphs show the same points with different lines",
    },
    "statistics.pie": {
        9: "Someone says that every angle on this chart is exact",
        10: "The charts show how two classes travel to school",
        12: "At each sports day, each person chose one activity",
    },
    "statistics.tables": {
        1: "Each card shows the number of goals in one match",
        2: "The table shows the numbers on a pack of cards",
        12: "The table shows two samples of items",
        14: "A smaller time is a faster time",
    },
    "statistics.displays": {
        6: "The chart shows how the pupils in two classes travel to school",
        7: "Each bar is one club. The juniors are at the bottom",
        10: "Look carefully at where the vertical axis starts",
        11: "Give a reason for your answer",
        12: "Everyone entered one event only",
    },
    "inequalities.full": {
        3: "x is the number of people. Write an inequality for x",
        9: "Show all the solutions",
        17: "Is this pupil’s first step correct? Then solve the inequality",
        21: "Write an inequality for n, and use it to answer the question",
        25: "Describe all the values of x, and show them on the number line",
        28: "Shade the region that satisfies all three inequalities",
        29: "Use the graph to solve this inequality",
        31: "Find all the real values of x that satisfy this inequality",
    },
    "sequences.full": {
        3: "Each side of a square is one matchstick. Squares next to each "
           "other share a side",
        10: "Find the next two terms",
        11: "The sequence keeps adding the same amount",
        20: "This sequence is arithmetic",
        29: "Find the nth term of this quadratic sequence",
    },
    "transformation.moves": {
        8: "Triangle A′B′C′ is meant to be a translation of triangle ABC",
        10: "Triangle A′B′C′ is the image of triangle ABC after a translation",
        20: "One reflection takes A to A′ and B to B′",
    },
    "transformation.turn": {
        3: "Turn the triangle 90° anticlockwise about O",
        11: "Give the shortest turn",
        13: "A was rotated to A′. The angle is not known",
        14: "A was rotated to A′. The angle is not known",
        15: "One rotation takes A to A′ and B to B′",
        18: "One rotation takes A to A′, B to B′ and C to C′",
    },
    "transformation.scale": {
        3: "Start at O each time",
        11: "An enlargement takes A to A′ and B to B′",
        12: "An enlargement takes A to A′ and B to B′",
        25: "One enlargement takes A to A′ and B to B′",
    },
    "transformation.combine": {
        10: "P and Q are corners of the shape, and Q finishes at Q″",
        13: "Triangle ABC is rotated about (0, 0) and then translated. A "
            "finishes at P, B at Q and C at R",
    },
    "trigonometry.connected": {
        10: "Lengths are in centimetres",
        12: "ABCD is a rectangle",
    },
    "trigonometry.area": {
        1: "Lengths are in centimetres. AD is perpendicular to BC",
        2: "Lengths are in centimetres. AD is perpendicular to BC",
        3: "Lengths are in centimetres. AD is perpendicular to BC",
        7: "Lengths are in centimetres",
        11: "The two arms are in centimetres and stay the same length",
        17: "ABCD is a parallelogram. Lengths are in centimetres",
        18: "Lengths are in centimetres",
    },
    "area.circles": {
        1: "O is the centre",
        6: "Leave π in your answers",
        7: "Give lengths and areas to 1 decimal place",
        8: "Leave π in your answers",
        9: "Leave π in your answers",
        10: "Give answers to 1 decimal place",
        12: "Leave π in your answers",
        14: "The circle touches all four sides of the square. Leave π in "
            "your answers",
        15: "Each side of the triangle is the diameter of a semicircle. "
            "Leave π in your answers",
        16: "Give exact answers. Keep π where needed",
        17: "A, B and C are on a circle with centre O. Round lengths and "
            "areas to 1 decimal place",
        18: "O is the centre. Leave π in your answers",
        20: "Leave π in your answers",
    },
    "trigonometry.sine": {
        3: "CD is perpendicular to AB",
        8: "Lengths are in centimetres",
        9: "Lengths are in centimetres",
        10: "Lengths are in centimetres",
        12: "Each angle is between 0° and 180°",
        13: "Start at A and follow the ray. The circle marks every point at "
            "distance BC from C. Lengths are in centimetres",
        14: "Give answers to 1 decimal place",
        15: "Give answers to 1 decimal place",
        16: "Lengths are in centimetres. AC is a diagonal of ABCD",
        17: "Lengths are in centimetres. ACD and BCE are straight lines",
        20: "Lengths are in centimetres",
    },
    "trigonometry.cosine": {
        3: "Lengths are in centimetres. AB and AC stay the same length",
        5: "Lengths are in centimetres",
        8: "Lengths are in centimetres",
        23: "B is due east of A. Give the bearing to the nearest degree",
        24: "Lengths are in centimetres. AC is a diagonal of ABCD",
        25: "ABCD is a parallelogram. Lengths are in centimetres",
        26: "Lengths are in centimetres",
        27: "Lengths are in centimetres. Give answers to 1 decimal place",
    },
    "trigonometry.exact": {
        4: "This triangle is half of an equilateral triangle",
        5: "This triangle is half of an equilateral triangle",
        6: "This triangle is half of an equilateral triangle",
        8: "This triangle is half of a square",
        10: "OP = 1. PD is vertical and OD is horizontal",
        17: "θ is from 0° to 90°",
    },
    "vector.full": {
        3: "Start at S",
        16: "OABC is a parallelogram. M is the midpoint of AB",
        17: "M is the midpoint of OA",
        18: "M is the midpoint of AB",
        19: "P is on the line AB",
        20: "P is on the line AB",
        21: "AB is extended past B to C",
        22: "The vectors are not parallel, and neither is zero",
        23: "M is the midpoint of OA. N is the midpoint of OB",
        24: "M is on OA and N is on OB",
        25: "OAB is a triangle",
        26: "OAB is a triangle",
        27: "OABC is a parallelogram",
        28: "M is the midpoint of AB. N is the midpoint of OB. OM and AN "
            "cross at X",
        29: "M is the midpoint of AB. N is on OB. OM and AN cross at X",
        31: "OAB is a triangle",
    },
    "similarity.full": {
        4: "A drawing is enlarged. Its shape stays the same",
        5: "Two pennants are similar",
        6: "The two shapes are similar",
        7: "A drawing is reduced. Its shape stays the same",
        8: "The two rectangles are similar",
        9: "The two polygons are similar",
        10: "The model is similar to the real object",
        11: "Triangle ABC is similar to triangle PQR, with the letters in "
            "matching order",
        12: "The two triangles are similar",
        15: "DE is parallel to BC",
        16: "DE is parallel to BC",
        17: "AB is parallel to CD. AD and BC are straight lines that cross at O",
        18: "The pole and the tree are vertical and the ground is level. The "
            "shadows are measured at the same time",
        (22, 1): "The two badges are similar",
        (22, 2): "The two badges are similar",
        (22, 3): "The two badges are similar",
        23: "The two rectangular panels are similar",
        24: "DE is parallel to BC",
        25: "DE is parallel to BC",
        28: "The two solids are similar",
        29: "The two solids are similar",
        30: "Two solid statues are similar and made of the same material",
        32: "The two tanks are similar on the inside",
        39: "The top of a cone is cut off, parallel to its base",
    },
    "percentages.full": {
        24: "Find the original amount",
        27: "Simple interest is the same every year",
        29: "Give your answer to the nearest penny",
        31: "Give your answer to the nearest penny",
    },
    "standard_form.full": {
        **dict.fromkeys(((43, 1), (43, 2), (43, 3)),
                        "Use a speed of approximately 3 × 10⁸ metres per second for light"),
        59: "Light and radio signals travel at approximately 3 × 10⁵ km/s",
        61: "Two planets move in circles round the same star",
        64: "Estimate by first rounding to one significant figure",
        71: "Both sides of the rectangle are rounded to two significant "
            "figures",
    },
    "factors.full": {
        30: "Every unknown power is a whole number, 0 or more",
    },
}


# ---- Plans (editable) ------------------------------------------------

PLANS = {
    "expanding.full": {
        "easy": [
            drill("1", EXPAND),
            drill("3.1-2 3.4", EXPAND, 9),
            drill("4.1-3", EXPAND, 9),
            drill("5.1-2 6.1", EXPAND, 9),
            drill("8.1-3", COLLECT, 9),
            drill("13.3-4", COLLECT, 9),
            drill("12.1", "Write an expression for the perimeter of each "
                  "rectangle. Give your answer in its simplest form", 4),
        ],
        "medium": [
            drill("5.2-4 6.2-3", EXPAND),
            drill("7.1-3", EXPAND, 9),
            drill("8.3-4 9.1-3", COLLECT),
            drill("10.1-3", COLLECT, 9),
            drill("14", COLLECT),
            drill("15", COLLECT, 9),
            drill("16.1-3", COLLECT, 9),
            problems("12.2 12.4"),
        ],
        "hard": [
            drill("15.3-4 16.1-3", COLLECT, 6),
            drill("19.1-2", COLLECT, 6),
            drill("19.3-4", COLLECT, 6),
            drill("20.2-4", COLLECT, 6),
            drill("21.1-2", COLLECT, 6),
            drill("22.1-3", "Expand and simplify. Give exact answers", 6),
            stretch(drill("21.3-4", COLLECT, 6)),
            stretch(drill("23.1-2", "Write an expression for the volume of each "
                          "cuboid. Give your answer in its simplest form", 2)),
            stretch(problems("23.4 24.4 25.3-4", 4)),
        ],
    },
    "factorising.full": {
        "easy": [
            drill("3.3-4", FACTORISE),
            drill("4.1-2", FACTORISE, 9),
            drill("5.1-2", FACTORISE, 9),
            drill("5.3-4", FACTORISE, 9),
            drill("9.1-2", FACTORISE),
            drill("11.1-2", FACTORISE, 9),
        ],
        "medium": [
            drill("6", FACTORISE),
            drill("7.1-3", FACTORISE, 9),
            drill("9.3-4", FACTORISE, 9),
            drill("10.1-2", FACTORISE),
            drill("10.3-4", FACTORISE, 6),
            drill("13", FACTORISE),
            problems("12.1-2", 4),
        ],
        "hard": [
            drill("15", FACTORISE, 9),
            drill("16", FACTORISE, 9),
            drill("17", FACTORISE, 9),
            drill("19", FACTORISE, 8),
            drill("20.2", "Simplify fully", 6),
            stretch(drill("18.1-3", FACTORISE, 9)),
            stretch(problems("18.4 20.3-4 21.2-3", 6)),
        ],
    },
    "linear.full": {
        "easy": [
            drill("1 3.1", SOLVE),
            drill("2 3.2", SOLVE),
            drill("4.2-4", SOLVE, 9),
            drill("6.1 6.3", SOLVE, 9),
            drill("7.1-3", SOLVE, 9),
            drill("11.1", SOLVE, 6),
            problems("18.1-2", 4),
        ],
        "medium": [
            drill("5.2-4", SOLVE, 9),
            drill("6.2 6.4 15.1-2", SOLVE),
            drill("8", SOLVE),
            drill("9", SOLVE),
            drill("10.1 10.3", "Solve. Give exact answers", 6),
            drill("11.2-4", SOLVE, 9),
            drill("12.1-3", SOLVE, 9),
            problems("18.3-4 19.1-2"),
        ],
        "hard": [
            drill("13.3-4 15.4", SOLVE, 6),
            drill("14", SOLVE, 6),
            drill("16.2-4 17.4", SOLVE, 6),
            drill("24.2-4", SOLVE, 9),
            drill("25.1-2", SOLVE, 6),
            problems("19.3-4 20.2-4", 4),
            stretch(drill("25.2-3", SOLVE, 6)),
            stretch(problems("23.4 25.4", 4)),
        ],
    },
    "perimeter.linear": {
        "easy": [
            drill("1.2-4", PERIMETER, 6),
            drill("2.1-2", PERIMETER, 4),
            drill("3.1", "Find the overall width of each shape", 4),
            drill("8.1-2", "Find the value of x in each circle", 4),
        ],
        "medium": [
            drill("2.3-4", PERIMETER, 4),
            drill("3.3-4", "Find the overall height of each shape", 4),
            drill("4.3-4", PERIMETER, 4),
            drill("5.2-3", PERIMETER, 4),
            drill("8.3-4", "Find the value of x in each circle", 4),
        ],
        "hard": [
            drill("6.2-3", PERIMETER, 4),
            drill("7.3-4", "The two shapes in each part have equal perimeters. Find x, "
                  "then the perimeter", 2),
            drill("10.3-4", PERIMETER, 4),
            drill("11.1-2", PERIMETER, 4),
            stretch(drill("11.3-4", "Find x. Give your answer to two "
                          "decimal places", 4)),
        ],
    },
    "fractions.full": {
        "easy": [
            drill("6", FULLY),
            drill("4.4 5.2", "Find the missing number"),
            drill("8.4", "Write as an improper fraction", 8),
            drill("8.3", "Write as a mixed number", 8),
            drill("13.4 14.1", "Work out", 8),
            drill("18", "Work out. Simplify your answers"),
            drill("19", "Work out. Simplify your answers"),
            drill("26.2", "Work out. Simplify your answers", 8),
        ],
        "medium": [
            drill("7.1-2", FULLY, 8),
            drill("10.4", "Put these fractions in order, smallest first", 6),
            drill("20 21.1-2", "Work out. Simplify your answers"),
            drill("23.1-3", "Work out. Give mixed numbers as answers", 8),
            drill("24.1-3", "Work out. Give mixed numbers as answers", 8),
            drill("26.4 28.1-2", "Work out. Simplify your answers", 8),
            drill("30.2-3 31.1-2", "Work out. Simplify your answers"),
            problems("15.2 16.2 35.1 35.3"),
        ],
        "hard": [
            drill("22.1-2", "Work out. Simplify your answers", 6),
            drill("24.3-4", "Work out. Give mixed numbers as answers", 6),
            drill("28.2 32.1-2", "Work out. Give mixed numbers as answers", 6),
            drill("34", "Work out. Simplify your answers", 9),
            drill("41", "Work out. Simplify your answers", 6),
            problems("36.2 36.4 39.1 39.3", 4),
            stretch(drill("43.1-3", "Work out without a calculator. Give "
                          "your answers as fractions", 6)),
            stretch(drill("44.3 45.3", "Work out. Simplify your answers", 4)),
            stretch(problems("40.3 42.2 42.4 45.2 45.4", 6)),
        ],
    },
    "ratio.full": {
        "easy": [
            drill("10.2 10.4 11.1", FULLY),
            drill("12.2-3", FULLY, 9),
            drill("8.1-3", "Find the missing number"),
            drill("15.1", "Write in the form 1 : n", 8),
            drill("19.1-2", "Share", 8),
            problems("4.2 5.4 19.3-4 21.2 21.4 29.3 30.1", 8),
        ],
        "medium": [
            drill("13", FULLY),
            drill("14.1-2", FULLY, 8),
            drill("15.2", "Write in the form 1 : n", 8),
            drill("20.2 25.1-2", "Share", 9),
            drill("39.1-2", "Work out", 8, whole=True),
            problems("21.3 22.1-3 23.2-3 31.1 40.1 46.1 34.2", 10),
        ],
        "hard": [
            drill("72.1-3", RATIO_X, 6),
            drill("73.1-3", "Find each ratio in its simplest form", 6),
            drill("74", "Find the value of each expression", 6),
            drill("75.1-2", "Find the ratio x : y", 6),
            problems("24.2 42.2 43.2 51.1", 4),
            problems("59.1 59.3 60.3 66.3 67.1 67.3 69.1", 6),
            stretch(drill("76.1-3", "x and y are positive. Find the ratio x : y", 6)),
            stretch(problems("61.3 62.1 62.3 68.4 69.3-4 77.4", 6)),
        ],
    },
    "ratio.sharing": {
        "easy": [
            drill("9.2 9.4 10.1", FULLY),
            drill("11.2-3", FULLY, 9),
            drill("8.1-3", "Find the missing number"),
            drill("14.1", "Write in the form 1 : n", 8),
            drill("18.1-2", "Share", 8),
            problems("4.2 5.4 18.3-4 20.2 20.4", 6),
        ],
        "medium": [
            drill("12", FULLY),
            drill("13.1-2", FULLY, 8),
            drill("14.2", "Write in the form 1 : n", 8),
            drill("19.2 24.1-2", "Share", 9),
            problems("15.3 20.3 21.1-3 22.2-3 27.1", 8),
        ],
        "hard": [
            drill("13.3-4", FULLY, 6),
            drill("24.3", "Share", 4),
            problems("22.4 23.2 23.4 27.3", 4),
            problems("28.2 29.3 30.3-4", 4),
            stretch(problems("25.3-4 29.4 31.2-3", 6)),
        ],
    },
    "proportion.full": {
        "easy": [
            problems("2.3-4 3.1 3.3", 6),
            problems("4.2 5.2 6.1-2 9.1", 6),
            problems("12.1-2 13.1", 4),
        ],
        "medium": [
            problems("5.1 7.2 7.4 8.1", 6),
            problems("9.3-4 13.4 14.1-3", 6),
            problems("15.1 15.3 16.2 17.3 18.1 18.4", 6),
        ],
        "hard": [
            problems("8.2-4 18.2", 4),
            problems("22.1-3 23.1-3", 6),
            problems("25.1 25.3 26.1 26.3", 4),
            stretch(problems("22.4 27.1-3 28.3-4", 6)),
        ],
    },
    "number.mixed": {
        "easy": [
            problems("1.1-3 2.1-3", 6),
            problems("3.1-2 4.1-2 5.1-2", 6),
        ],
        "medium": [
            problems("2.4 3.3-4 4.4 5.3 7.1", 6),
            problems("6.2 7.3 8.1 9.2 9.4 10.1", 6),
        ],
        "hard": [
            problems("7.2 10.2 11.2-3 12.1-2", 6),
            problems("13.2-4 14.1-2 14.4", 6),
            stretch(problems("16.1 16.4 17.2 18.1", 4)),
        ],
    },
    "ratio.problems": {
        "easy": [
            drill("10.1", "Find each ratio in its simplest form", 6),
            problems("7.1 7.3-4 8.1", 6),
            problems("2.1 2.3 3.1-2 6.3", 6),
        ],
        "medium": [
            drill("9.1-3", RATIO_X, 6),
            drill("10.2-3", "Find each ratio in its simplest form", 6),
            problems("1.1 3.3 4.1 4.3", 6),
            problems("8.3 15.1-2", 3),
        ],
        "hard": [
            drill("11", "Find the value of each expression", 6),
            drill("12.1-2", "Find the ratio x : y", 6),
            problems("1.2-3 4.4 5.1 5.3", 5),
            stretch(drill("13.1-3", "x and y are positive. Find the ratio "
                          "x : y", 6)),
            stretch(problems("1.4 12.4 14.2 14.4", 4)),
        ],
    },
    "simplifying.full": {
        "easy": [
            drill("1 2.1-2", SIMPLIFY),
            drill("3 4.1-3", SIMPLIFY),
            drill("7", SIMPLIFY),
            drill("9.1-2", SIMPLIFY, 9),
            drill("21", SIMPLIFY),
            drill("22 23.1-2", SIMPLIFY),
            drill("28.1-2 29.1", SIMPLIFY, 8),
        ],
        "medium": [
            drill("5 11", SIMPLIFY),
            drill("8", SIMPLIFY, 9),
            drill("9.3-4 10", SIMPLIFY, 9),
            drill("14", SIMPLIFY, 9),
            drill("15", SIMPLIFY, 9),
            drill("24 25.3-4", SIMPLIFY),
            drill("26 27", SIMPLIFY),
            drill("28.3-4 29.2-4", SIMPLIFY),
            drill("19", "Write an expression for each perimeter. Give your "
                  "answer in its simplest form", 4),
        ],
        "hard": [
            drill("14.3-4 15.3-4", SIMPLIFY, 9),
            drill("17", SIMPLIFY, 8),
            drill("26.3-4 27.3-4", SIMPLIFY, 9),
            drill("30.2 30.4", SIMPLIFY, 8),
            drill("31.1 31.3-4", SIMPLIFY, 9),
            drill("32.1-2", SIMPLIFY, 6),
            drill("38.3-4", "Find the missing term", 6),
            stretch(drill("32.3-4", SIMPLIFY, 9)),
            stretch(drill("40.1", "Write an expression for each perimeter. Give your "
                          "answer in its simplest form", 2)),
            stretch(drill("40.2", "Write an expression for each area. Give your answer "
                          "in its simplest form", 2)),
        ],
    },
    "substitution.full": {
        "easy": [
            drill("1", VALUE),
            drill("2", VALUE),
            drill("3.1-2 3.4", VALUE, 9),
            drill("6", VALUE),
            drill("7.1-2", VALUE, 9),
            drill("16.1", VALUE, 8),
        ],
        "medium": [
            drill("3.3 4.2 7.3-4", VALUE, 9),
            drill("9", VALUE),
            drill("10 11.1-2", VALUE),
            drill("12", VALUE),
            drill("16.2-4 17.1", VALUE),
            drill("20", VALUE, 9),
            drill("22.1-2 23.1", VALUE, 8),
            drill("14.1-3", VALUE, 9),
        ],
        "hard": [
            drill("17.3-4 18", VALUE, 9),
            drill("19.4 21.2-4", VALUE, 9),
            drill("22.3-4 23.4", VALUE, 9),
            drill("15", VALUE, 6),
            drill("24.3-4", VALUE, 6),
            drill("26.3-4", VALUE, 6),
            drill("25.2 25.4", VALUE, 6),
            stretch(drill("30", "Which is larger?", 6, whole=True)),
            stretch(problems("29.3-4", 4)),
        ],
    },
    "formulae.full": {
        "easy": [
            drill("5", SUBJECT),
            drill("6", SUBJECT),
            drill("7.1 7.3", SUBJECT, 9),
            problems("1.1-3 4.1 4.3", 6),
        ],
        "medium": [
            drill("7.1 7.4 8", SUBJECT),
            drill("9", SUBJECT),
            drill("10", SUBJECT, 9),
            drill("11.1 11.3 12.1-3", SUBJECT),
            drill("13.1 14.1-3", SUBJECT, 8),
            drill("15.1-3", POSITIVE, 9),
            problems("2.1-4", 4),
        ],
        "hard": [
            drill("12 13.4 14.4", SUBJECT, 9),
            drill("16", POSITIVE, 6),
            drill("19", SUBJECT, 6),
            drill("20", SUBJECT, 6),
            drill("21", SUBJECT, 6),
            drill("23 24", SUBJECT, 9),
            stretch(drill("22", SUBJECT, 6)),
            stretch(drill("25", SUBJECT, 6)),
            stretch(drill("26.3-4 27.3-4", POSITIVE, 6)),
        ],
    },
    "algebraic_fractions.full": {
        "easy": [
            drill("2", FULLY),
            drill("3", FULLY),
            drill("4.1-3", FULLY, 8),
            drill("7.1 7.3-4", FULLY, 8),
            drill("8.1 8.3-4", FULLY, 8),
            drill("18", "Work out. Simplify your answers", 8),
            drill("19.1-3", ONE_FRACTION, 8),
        ],
        "medium": [
            drill("5 6.3-4", FULLY),
            drill("9 10.1-3", FULLY),
            drill("11", FULLY, 9),
            drill("12.1 12.3 14.1-2", FULLY, 9),
            drill("20.1-3 21.3", ONE_FRACTION),
            drill("22.1 22.3-4 23.1-2", ONE_FRACTION),
            drill("27", FULLY, 8),
            drill("29.1-2 29.4", FULLY, 9),
        ],
        "hard": [
            drill("13 14.3-4", FULLY, 9),
            drill("15.2-4", FULLY, 6),
            drill("16", FULLY, 6),
            drill("24", ONE_FRACTION, 6),
            drill("25", ONE_FRACTION, 6),
            drill("28", FULLY, 6),
            drill("30", FULLY, 6),
            stretch(drill("26", ONE_FRACTION, 6)),
            stretch(drill("31.1-2", FULLY, 4)),
            stretch(drill("32.1-3", FULLY, 4)),
            stretch(problems("31.3-4", 2)),
        ],
    },
    "surds.full": {
        "easy": [
            drill("3", FULLY, 12),
            drill("4.1-2", FULLY, 8),
            drill("6.1-2", "Write as the square root of a single number", 8),
            drill("7", FULLY),
            drill("11.1-2", FULLY, 8),
            drill("12.1-2", FULLY, 8),
        ],
        "medium": [
            drill("4", FULLY, 8),
            drill("5.2 6.2", "Write as the square root of a single number",
                  8),
            drill("8", FULLY),
            drill("9", FULLY, 9),
            drill("11.3-4 12.3", FULLY, 8),
            drill("13", COLLECT, 9),
            drill("15.1-2", COLLECT, 6),
            drill("17", "Rationalise the denominator", 8),
        ],
        "hard": [
            drill("9.3-4", FULLY, 6),
            drill("12.3-4", FULLY, 6),
            drill("15.2-4", COLLECT, 9),
            drill("16.3-4", COLLECT, 6),
            drill("18.2-4", "Rationalise the denominator", 9),
            drill("20.1-2", "Rationalise the denominator", 6),
            stretch(drill("20.3", "Rationalise the denominator", 4)),
            stretch(problems("20.4 22", 6)),
        ],
    },
    "trigonometry.area": {
        "easy": [
            drill("6", "Write an expression for the area. Lengths are in "
                  "centimetres", 4),
            drill("19.1", AREA_PLACE, 4),
            problems("1.3 5.4 10.1-2", 4),
        ],
        "medium": [
            drill("8", "Find the exact area. Lengths are in centimetres", 6),
            drill("13.3-4", "Find x. Give answers that are not whole numbers "
                  "to one decimal place", 4),
            problems("7.1-2 10.3-4 12.4 17.3", 6),
        ],
        "hard": [
            problems("16", 4),
            problems("11.4 15.4 17.4 18.4 19.3-4", 6),
            stretch(problems("20.1-2 20.4", 3)),
        ],
    },
    "area.circles": {
        "easy": [
            drill("3.1-2", "Find the circumference. Leave π in your answers",
                  6),
            drill("5.1-2", "Find the area. Leave π in your answers", 6),
            problems("3.3 5.3 7.1", 4),
        ],
        "medium": [
            drill("6.1 6.3", "Find the area", 4),
            drill("6.2 6.4", "Find the perimeter", 4),
            problems("7.2-4 8.2-3 12.3", 6),
        ],
        "hard": [
            problems("9.4 11.1 11.4 13.2 14.4 15.3 16.2-4", 8),
            stretch(problems("17.2 18.3 19.3-4", 4)),
        ],
    },
    "trigonometry.sine": {
        "easy": [
            drill("5.1-2", "Write an equation with x on top. Do not work out "
                  "x. Lengths are in centimetres", 4),
            drill("7", "Find x to one decimal place. Lengths are in "
                  "centimetres", 6),
            problems("8.1-3", 4),
        ],
        "medium": [
            drill("9.1-3", "Find x to one decimal place", 4),
            drill("10.1-3", "Find angle x to one decimal place", 4),
            problems("8.4 9.4 10.4 19.1 20.3", 5),
        ],
        "hard": [
            problems("14.4 15.3-4 16.2-3 19.2 19.4 20.4", 8),
            stretch(problems("17.4 21.2-4", 4)),
        ],
    },
    "trigonometry.cosine": {
        "easy": [
            drill("7", "Write an equation for x². Do not work it out", 4),
            drill("12.1-3", "Find the third side to one decimal place. "
                  "Lengths are in centimetres", 4),
            problems("5.4 8.1-2 12.4 19.1", 5),
        ],
        "medium": [
            drill("10.1-3", "Find the exact value of x. Lengths are in "
                  "centimetres", 4),
            drill("17", "Find the angle to one decimal place. Lengths are "
                  "in centimetres", 4),
            problems("18.4 19.2-3 22.2 27.3", 5),
        ],
        "hard": [
            problems("18.4 20.4 22.2 22.4 23.2 24.3 25.4 27.2-4", 8),
            stretch(problems("26.1 26.3 28.1 28.4", 4)),
        ],
    },
    "trigonometry.connected": {
        "easy": [
            drill("4", "Write an equation for h", 4),
            drill("6.1-2", ONE_PLACE, 4),
            problems("12.1-2 11.1", 4),
        ],
        "medium": [
            drill("6.3-4", ONE_PLACE, 4),
            drill("7.1-3", "Find angle x to one decimal place", 3),
            drill("9.1 9.3-4", ONE_PLACE, 3),
            problems("10.1 10.3 12.3-4", 4),
        ],
        "hard": [
            problems("9.2 10.3 11.3", 3),
            problems("13.1-3 14.1-4", 7),
            stretch(problems("15.2-4 16.2-3", 4)),
        ],
    },
    "trigonometry.right": {
        "easy": [
            drill("14", "Find x", 8),
            drill("15", ONE_PLACE, 8),
            drill("8", "Write the relationship using the two side letters",
                  4),
            drill("16.1-3", ONE_PLACE, 6),
        ],
        "medium": [
            drill("15.3-4 19.3-4", ONE_PLACE, 8),
            drill("16.1-3", ONE_PLACE, 4),
            drill("20.1-3", ONE_PLACE, 4),
            drill("23 24", "Find the acute angle to one decimal place", 8),
            drill("25", "Find the marked angle to one decimal place", 4),
        ],
        "hard": [
            drill("26", "Find the marked angle to one decimal place", 4),
            drill("30", "Find the perpendicular height of each trapezium. "
                  "Give your answer to one decimal place", 2),
            drill("31", "Find the length of each sloping side. Give your "
                  "answer to one decimal place", 2),
            stretch(drill("32.1-3", "Find the perimeter of each shape. Give "
                          "your answer to one decimal place", 4)),
            stretch(drill("33.1-3", "Find the area of each shape. Give your "
                          "answer to one decimal place", 4)),
        ],
    },
    "straight_lines.full": {
        "easy": [
            drill("1.1-3", "Find y and write the coordinate pair", 9),
            drill("22.1", "State the gradient and the y-intercept of each "
                  "line", 6),
            drill("29.1", "Write the equation of each line", 6),
            drill("11.1-2", "Find the gradient of each line", 4),
            drill("18.1-3", "Write the coordinates of the point where each "
                  "line crosses the y-axis", 4),
        ],
        "medium": [
            drill("22.1-2", "State the gradient and the y-intercept of each "
                  "line", 6),
            drill("24.1 24.3", AS_ONE_LINE, 6),
            drill("25.2-3", "Find the gradient of the line through each "
                  "pair of points", 9),
            drill("26.1-3", AS_ONE_LINE, 6),
            drill("27", "Write in the form y = mx + c. State the gradient "
                  "and the y-intercept", 9),
            drill("29.2-3", AS_ONE_LINE, 6),
            drill("21.1 21.3", "Find the equation of each line", 4),
        ],
        "hard": [
            drill("29.3-4", AS_ONE_LINE, 4),
            drill("32.2", "Each part gives the gradients of two lines. "
                  "Write the gradient of a line perpendicular to each one", 4),
            drill("33.2-4", AS_ONE_LINE, 6),
            drill("37.3", "Find the equation of the perpendicular bisector of AB", 4),
            drill("39.1-2", "Find the point where each pair of lines meet", 6),
            stretch(problems("40.4 41.2 41.4 42.3-4", 6)),
            stretch(problems("43.1-2 43.4 44.1-3", 6)),
        ],
    },
    "indices.full": {
        "easy": [
            drill("1.3", "Work out", 8),
            drill("2.1-2", "Write", 8),
            drill("5", SIMPLIFY),
            drill("8.1", SIMPLIFY, 8),
            drill("10.3", SIMPLIFY, 8),
            drill("6.1", SIMPLIFY, 8),
        ],
        "medium": [
            drill("5.3 6", SIMPLIFY),
            drill("8.2-3", SIMPLIFY, 8),
            drill("11.3", SIMPLIFY, 8),
            drill("13", SIMPLIFY, 9),
            drill("14.3", "Write as a fraction", 8),
            drill("15.2", SIMPLIFY, 8),
            drill("15.3", "Write with a positive index", 8),
            drill("16.1-2", "Work out. Give your answer as an ordinary "
                  "number", 8),
            drill("16.4", "Find the value of n", 6),
        ],
        "hard": [
            drill("13.2-3", SIMPLIFY, 6),
            drill("17.2-3 24.1", "Work out", 8),
            drill("22.3-4 23.4", "Work out", 8),
            drill("25", "Simplify. Every letter is a positive number", 8),
            drill("28.1 28.3-4", "Write", 6),
            drill("29.2-4", SOLVE, 6),
            stretch(drill("24.2 27.3", "Work out", 6)),
            stretch(drill("30 31.1", SOLVE, 6)),
            stretch(problems("31.2-4", 3)),
        ],
    },
    "bearings.full": {
        "easy": [
            drill("9", "Write each direction as a three-figure bearing", 9),
            drill("11", "Write each direction as a three-figure bearing",
                  9, pictures=False),
            drill("12", "Write each direction as a three-figure bearing",
                  9, pictures=False),
            drill("14.3-4", "What bearing are you facing after each turn?",
                  6),
        ],
        "medium": [
            drill("11.3-4 12.3", "Write each direction as a three-figure "
                  "bearing", 9, pictures=False),
            drill("17", "Find the bearing of A from B", 8),
            drill("22.1-2", "Find the interior angle at B", 4),
            problems("19.1 26.1", 4),
        ],
        "hard": [
            drill("22", "Find the interior angle at B", 6, pictures=False),
            problems("25.3 26.1 26.3-4", 6),
            stretch(problems("23.4 27.1 27.3 28.1", 6)),
        ],
    },
    "pythagoras.full": {
        "easy": [
            drill("5", "Name the hypotenuse of each triangle", 3),
            drill("7.3-4", FIND_X, 6),
            drill("9", FIND_X, 6),
        ],
        "medium": [
            drill("7.4 9", FIND_X, 6),
            drill("11", ONE_PLACE, 6),
            drill("13", "Is each triangle right-angled? Show how you know",
                  6),
            drill("18.2-3", "Find the distance between each pair of points",
                  6),
            drill("16.1", "Find the length of each diagonal", 2),
        ],
        "hard": [
            drill("14", "Find the exact value of x", 6),
            drill("18.4", "Find the exact distance between each pair of points", 6),
            drill("16.3", "Find the height of each triangle, then its area", 2),
            drill("26.1 26.3-4", FIND_X, 3),
            stretch(problems("21.2 21.4 25.3-4 28.1 28.4", 6)),
            stretch(problems("29", 4)),
        ],
    },
    "angles.foundations": {
        "easy": [
            drill("8", FIND_ANGLE, 6),
            drill("9.1-3", FIND_ANGLE, 6),
            drill("11.1-2", FIND_ANGLE, 6),
            drill("15.1-2", FIND_ANGLE, 6),
        ],
        "medium": [
            drill("10", FIND_ANGLE, 6),
            drill("11.1-3", FIND_ANGLE, 6),
            drill("12", FIND_ANGLE, 3),
            drill("16.1-3", "Write an equation for x", 3),
            problems("17.1-2", 4),
        ],
        "hard": [
            drill("12.3", FIND_ANGLE, 3),
            drill("16", "Write an equation for x, then solve it", 6),
            problems("17.2 18.2", 4),
            stretch(problems("17.3-4 18.4", 6)),
        ],
    },
    "angles.parallel": {
        "easy": [
            drill("7", FIND_ANGLE, 6),
            drill("8", FIND_ANGLE, 6),
            drill("9", FIND_ANGLE, 6),
        ],
        "medium": [
            drill("6 7.3 8.3 9.3", FIND_ANGLE, 6),
            drill("11", "Find x and give a reason", 6),
            drill("10", "Name the relationship between angles a and b", 3),
            problems("16.1-2 18.1-2", 4),
        ],
        "hard": [
            drill("14", "Are the two lines parallel? Give a reason", 3),
            problems("16.3-4 17.3-4", 6),
            stretch(problems("18.3 20.3", 4)),
        ],
    },
    "angles.triangles": {
        "easy": [
            drill("3", FIND_ANGLE, 6),
            drill("4", FIND_ANGLE, 6),
            drill("8", FIND_ANGLE, 3),
            drill("11.1-2", FIND_ANGLE, 3),
        ],
        "medium": [
            drill("7", "Find the other base angle and the apex angle", 3),
            drill("8", FIND_ANGLE, 3),
            drill("13.1-2", FIND_ANGLE, 6),
            drill("14.3-4", FIND_ANGLE, 3),
            problems("9.2-3 15.1-2", 4),
        ],
        "hard": [
            drill("13.2-3", FIND_ANGLE, 3),
            drill("14.3-4", FIND_ANGLE, 3),
            problems("15.3 16.2", 4),
            stretch(problems("16.4 17.1 17.3 18.4", 6)),
        ],
    },
    "angles.polygons": {
        "easy": [
            drill("5.3", "Each angle is an interior angle of a polygon. Find "
                  "the exterior angle next to it", 8),
            drill("5.4", "Each angle is an exterior angle of a polygon. Find "
                  "the interior angle next to it", 8),
            drill("4.1-2", FIND_X, 6),
            drill("7.1-2", FIND_X, 6),
            drill("12.2", "Each angle is an exterior angle of a regular "
                  "polygon. How many sides does the polygon have?", 6),
        ],
        "medium": [
            drill("4.1-2 7.1-2", FIND_X, 8),
            drill("12.1", "Find one interior angle of each regular polygon",
                  6),
            drill("12.2", "Each angle is an exterior angle of a regular "
                  "polygon. How many sides does the polygon have?", 8),
            drill("12.3", "Each angle is an interior angle of a regular "
                  "polygon. How many sides does the polygon have?", 8),
            drill("14.3", "Each number is the sum of the interior angles of "
                  "a polygon. How many sides does the polygon have?", 6),
            problems("4.3 7.3", 4),
        ],
        "hard": [
            drill("12.4", "Find the exterior and interior angle of each "
                  "regular polygon", 8),
            drill("13.1", "Can a regular polygon have an exterior angle of "
                  "this size? Give a reason", 6),
            problems("15.1-4 17.3", 6),
            stretch(problems("16.2-3", 4)),
            stretch(problems("18.3-4", 2)),
            stretch(problems("19", 4)),
        ],
    },
    "angles.connected": {
        "easy": [
            drill("5.1-2", FIND_ANGLE, 4),
            drill("5.3-4", FIND_ANGLE, 4),
            drill("8.1", FIND_ANGLE, 4),
        ],
        "medium": [
            drill("6.1-2", FIND_ANGLE, 4),
            drill("7.1-2", FIND_ANGLE, 4),
            drill("8.1-2", FIND_ANGLE, 4),
            drill("15.1-2", "Find x and the size of both marked angles", 4),
        ],
        "hard": [
            drill("7.3", FIND_BOTH, 2),
            drill("8.3", FIND_BOTH, 2),
            drill("9.3", FIND_ANGLE, 2),
            drill("15.3", "Find x and all three angles of each triangle", 2),
            stretch(problems("9.4 13.1-4 15.4 17.2-4", 6)),
        ],
    },
    "averages.full": {
        "easy": [
            drill("4.1-3", "Find the mode", 12, pictures=False),
            drill("5.2-3", "Find the median", 8),
            drill("6.1-2", "Find the median", 8),
            drill("7.1-2", "Find the range", 8, pictures=False),
            drill("9.2-3", "Find the mean", 12),
            problems("15.1-2", 4),
        ],
        "medium": [
            drill("5.3 6.4", "Find the median", 8),
            drill("7.3", "Find the range", 8),
            drill("10", "Find the mean", 12),
            drill("26.1-2", "Find the missing number", 6),
            problems("14.3-4 15.1-3 16.1-2 17.2", 8),
        ],
        "hard": [
            drill("16.3", "Find x", 6),
            drill("26.4", "Find the missing number", 6),
            drill("22.4", "Find the mode, the median and the range", 2),
            drill("23.4", "Estimate the mean for each table", 2),
            problems("18.3-4 19.2 19.4", 6),
            stretch(problems("27.1-2 27.4", 4)),
            stretch(problems("28.1 28.3-4", 3)),
        ],
    },
    "factors.full": {
        "easy": [
            drill("2.1-3", "List all the factors of each number", 8),
            drill("4.1", "Write the first five multiples of each number", 8),
            drill("7.2", "Which of these numbers are prime?", 4),
            drill("10.1 10.3", "Find the highest common factor (HCF) of each "
                  "pair", 12),
            drill("13.1 13.3", "Find the lowest common multiple (LCM) of "
                  "each pair", 12),
            drill("9.4", "Find all the common factors of each pair", 8),
        ],
        "medium": [
            drill("10.2 10.4 11.1", "Find the highest common factor (HCF) of "
                  "each pair", 9),
            drill("13.2 13.4 14.1", "Find the lowest common multiple (LCM) "
                  "of each pair", 9),
            drill("17.3-4", "Write as a product of prime factors in index "
                  "form", 9),
            drill("18.1-2", "Work out the number each product represents",
                  8),
            drill("22.2", "Find the HCF and the LCM of each pair", 6),
            problems("25.1-4", 6),
        ],
        "hard": [
            drill("24.1-2", "Find the HCF and the LCM of A and B", 6),
            drill("24.3-4", "Find the HCF and the LCM of each pair", 6),
            problems("25.3-4 26.4 28.4", 6),
            stretch(problems("27.1-4 29.1-3", 6)),
            stretch(problems("30.1-2 30.4", 4)),
        ],
    },
    "quadratics.factorising": {
        "easy": [
            drill("1.4", COLLECT, 6),
            drill("7.1-3", "Factorise", 12),
            drill("8.1-3", "Factorise", 12),
            drill("11.3-4", "Factorise", 8),
            drill("14.3", "Factorise", 8),
            drill("15.1", FACTORISE, 8),
        ],
        "medium": [
            drill("7.4", "Factorise", 6),
            drill("10", "Factorise", 12),
            drill("11", "Factorise", 12),
            drill("13.2-3", "Factorise", 8),
            drill("14.3-4", "Factorise", 8),
            drill("15.1-3", FACTORISE, 12),
        ],
        "hard": [
            drill("22.1-3", "Factorise", 9),
            drill("24", "Factorise", 12),
            drill("26", FACTORISE, 12),
            drill("28.1-2", "Factorise", 9),
            stretch(drill("27", "Find every positive integer k for which "
                          "each expression factorises into two brackets with "
                          "integer coefficients", 6)),
            stretch(problems("28.3 30.3", 4)),
        ],
    },
    "quadratics.solving": {
        "easy": [
            drill("2.1-2", SOLVE, 8),
            drill("3.1-3", SOLVE, 9),
            drill("8", "Find the value of x that makes each expression "
                  "equal to zero", 8),
            drill("10", SOLVE, 12),
            drill("11.1-2", SOLVE, 8),
            drill("13.3", SOLVE, 8),
        ],
        "medium": [
            drill("3.4 16.1", SOLVE, 8),
            drill("4.3", SOLVE, 8),
            drill("13.3-4", SOLVE, 12),
            drill("14.3-4", SOLVE, 9),
            drill("15.1-2 15.4", SOLVE, 9),
            drill("16.2-3", SOLVE, 9),
        ],
        "hard": [
            drill("17.2-4", SOLVE, 6),
            drill("18", SOLVE, 9),
            drill("20.2-3 23.3", SOLVE, 6),
            drill("21.1-2 23.2", SOLVE, 9),
            stretch(drill("19.4 21.3-4", SOLVE, 8)),
            stretch(problems("22.4", 2)),
        ],
    },
    "quadratics.graphs": {
        "easy": [
            drill("1.1-3", "Use y = x² to find each output", 6),
            drill("8.1-2", "Find the value of y", 6),
            drill("11.3-4", "Write the coordinates of every point where each "
                  "graph meets an axis", 4),
            drill("12.1", "Write the coordinates of the lowest point on each "
                  "graph", 2),
        ],
        "medium": [
            drill("20", "Find the y-intercept. Does each graph open upwards "
                  "or downwards?", 8),
            drill("14.2-4", "Find the axis of symmetry of each quadratic "
                  "graph", 6),
            drill("11.4", "Write the coordinates of every point where each "
                  "graph meets an axis", 2),
            drill("12.2-3", None, 4),
            problems("13.3-4 18.3", 4),
        ],
        "hard": [
            drill("21", "Write the coordinates of every point where each "
                  "graph meets the x-axis", 6),
            drill("23.3", "Find the coordinates of the turning point", 6),
            drill("23.4", "Find the maximum value of y", 6),
            drill("24.1-3", "Sketch each graph. Label the intercepts and the turning "
                  "point", 4, pictures=False),
            stretch(drill("24.4", "Sketch each graph. Label the intercepts and the "
                          "turning point", 2, pictures=False)),
            stretch(drill("27.1-3", "What can you work out about each graph? "
                          "Give reasons", 4)),
            stretch(problems("28.2", 2)),
        ],
    },
    "quadratics.formula": {
        "easy": [
            drill("1.2-4", "Write down a, b and c", 9),
            drill("2.2-3", "Write down a, b and c", 6),
            drill("4.2-4", "Substitute into the quadratic formula. Do not "
                  "work it out", 6),
            drill("6.1-3", "Solve with the quadratic formula", 9),
        ],
        "medium": [
            drill("6.3", "Solve with the quadratic formula", 6),
            drill("7", TWO_PLACES, 12),
            drill("8", TWO_PLACES, 12),
            drill("10.2-3", TWO_PLACES, 6),
        ],
        "hard": [
            drill("8", TWO_PLACES, 6),
            drill("10.3-4 11.3", TWO_PLACES, 9),
            drill("13.1-2", EXACT, 9),
            drill("14.1-3", "Work out b² - 4ac. How many different "
                  "real solutions does each equation have?", 6, pictures=False),
            stretch(drill("13.3", EXACT, 4)),
            stretch(problems("15.4 16.4", 2)),
        ],
    },
    "quadratics.square": {
        "easy": [
            drill("1.3", COLLECT, 8),
            drill("3.1-3", "Fill in the missing number", 6),
            drill("6.2-4", "Fill in the missing number", 9),
            drill("9.1", "Complete the square", 9),
            drill("16.1", "Find y when x = 0", 6),
        ],
        "medium": [
            drill("8.1-3", "Complete the square", 9),
            drill("9", "Complete the square", 9),
            drill("15.2-3", "What is the smallest possible value? Which "
                  "input gives it?", 6),
            drill("17.1-2", "Find the minimum value of y, and the value of x "
                  "that gives it", 6),
            drill("20.1-2", "Write down the coordinates of the turning "
                  "point", 6),
            drill("23.1-3", "Solve. Give exact answers", 9),
        ],
        "hard": [
            drill("13.1-3", "Complete the square", 9),
            drill("14", "Complete the square", 9),
            drill("19.3", "Complete the square. Then find the minimum value of y", 4),
            drill("19.4", "Complete the square. Then find the maximum value of y", 4),
            drill("25", "Solve by completing the square. Give exact answers", 9),
            drill("26", "Solve by completing the square. Give exact answers", 6),
            stretch(drill("29.3", "Solve by completing the square. Give exact answers",
                          4)),
            stretch(problems("28.2-3 29.4", 4)),
        ],
    },
    "quadratics.connected": {
        "easy": [
            drill("3.1-2", SOLVE, 9),
            drill("13.1", "Write the rule of each quadratic in factorised form "
                  "and in expanded form", 6),
            drill("9.3", SOLVE, 6),
            drill("15.3", "Find the coordinates of the points where each "
                  "pair of graphs meet", 6),
        ],
        "medium": [
            drill("3.3", EXACT, 6),
            drill("3.4", TWO_PLACES, 6),
            drill("8.3 15.1", None, 6),
            drill("10.1-2", "Find the coordinates of the points where each "
                  "pair of graphs meet", 6),
            problems("5.4 15.2", 4),
        ],
        "hard": [
            drill("10", "Find the coordinates of the points where each pair "
                  "of graphs meet", 6),
            drill("15.1", "Find the maximum value of each expression", 6),
            problems("5.4 7.4 15.2", 4),
            stretch(drill("11.4", "Each line meets y = x² exactly once. Find "
                          "the value of k", 3)),
            stretch(problems("17", 4)),
            stretch(problems("8.4 12.3 13.3-4 15.4", 6)),
        ],
    },
    "statistics.box": {
        "easy": [
            problems("2.1 2.2 2.3 5.1 5.2 5.3", 9),
            problems("1.3 1.4 2.4 5.4", 4),
        ],
        "medium": [
            problems("6.1 6.2 6.3 6.4 7.2 7.4 8.1 8.2", 9),
            problems("7.1 7.3 8.3 8.4", 4),
        ],
        "hard": [
            problems("9.1 9.3 11.3 11.4 12.1 12.2 12.3", 9),
            stretch(problems("12.4 13.2 13.3 14.1 14.2 14.4", 5)),
        ],
    },
    "statistics.cumulative": {
        "easy": [
            problems("2.2 3.2 3.3 4.1 4.2 4.3", 9),
            problems("4.4 5.2 5.4", 4),
        ],
        "medium": [
            problems("6.1 6.2 7.2 8.1 9.2", 9),
            problems("6.4 7.3 8.3 9.3", 4),
        ],
        "hard": [
            problems("8.4 11.1 11.2 11.3 12.2 12.3", 9),
            stretch(problems("12.4 13.3 13.4 14.2 14.4", 5)),
        ],
    },
    "statistics.histogram": {
        "easy": [
            problems("2.2 2.3 3.1 3.2 4.2 4.3", 9),
            problems("4.1 5.1 5.2", 4),
        ],
        "medium": [
            problems("4.4 6.1 6.2 7.1 7.2 8.1", 9),
            problems("6.3 10.1 10.2", 4),
        ],
        "hard": [
            problems("8.3 9.2 9.3 10.3 11.1 11.2 12.1", 9),
            stretch(problems("13.2 14.1 14.2 15.1 15.4", 5)),
        ],
    },
    "statistics.scatter": {
        "easy": [
            problems("1.2 1.3 2.1 3.1 4.4", 8),
            problems("1.4 2.2 2.4", 4),
        ],
        "medium": [
            problems("5.1 6.1 6.2 7.1 8.1 9.1", 9),
            problems("8.2 8.3 9.2 9.4", 5),
        ],
        "hard": [
            problems("10.2 10.3 11.2 11.3 12.1 12.4", 9),
            stretch(problems("11.4 13.2 13.3 13.4", 5)),
        ],
    },
    "statistics.sampling": {
        "easy": [
            problems("1.1 2.1 2.2 3.2 4.3 4.4 5.3", 9),
            problems("1.4 6.1 6.2", 4),
        ],
        "medium": [
            problems("3.3 7.1 7.2 8.1 8.4 9.1 9.2", 9),
            problems("9.4 10.1 10.3", 5),
        ],
        "hard": [
            problems("11.1 11.2 11.3 12.1 12.2 12.3 13.2", 9),
            stretch(problems("13.3 14.1 14.3 14.4", 5)),
        ],
    },
    "statistics.pie": {
        "easy": [
            problems("1.1 1.3 2.2 2.3 4.1", 8),
            problems("4.2 5.1", 4),
        ],
        "medium": [
            problems("6.3 7.1 7.2 8.1 8.2 10.1", 9),
            problems("6.1", 3),
        ],
        "hard": [
            problems("9.3 10.2 10.4 11.2 12.3", 9),
            stretch(problems("9.4 14.3 14.4", 4)),
        ],
    },
    "statistics.tables": {
        "easy": [
            problems("2.1 2.2 3.1 3.2 4.4 5.1 7.1", 9),
            problems("5.2 7.2", 4),
        ],
        "medium": [
            problems("3.4 4.3 5.4 6.3 7.3 8.3", 9),
            problems("8.4 9.4", 4),
        ],
        "hard": [
            problems("6.4 9.3 11.3 12.2 12.3 13.2", 9),
            stretch(problems("13.4 14.2 14.3", 4)),
        ],
    },
    "statistics.displays": {
        "easy": [
            problems("1.2 2.3 3.2 4.2 6.1 8.2", 9),
            problems("11.1-2", 3),
        ],
        "medium": [
            problems("5.3 6.2 7.3 8.3 9.2", 9),
            problems("11.3-4 13.4", 3),
        ],
        "hard": [
            problems("6.4 9.3 10.2 12.3 13.1 14.4", 9),
            stretch(problems("13.2 14.3", 3)),
        ],
    },
    "inequalities.full": {
        "easy": [
            drill("1.1-3", "Write < or > in each box", 6),
            drill("4", "Rewrite each inequality with x first", 6),
            drill("10", "List all the integer values of x", 4),
            drill("12", "Solve each inequality", 6),
            problems("3.1-3 6.4 7.1 7.3", 6),
        ],
        "medium": [
            drill("13", "Solve each inequality", 6),
            drill("15.2-4", "Solve each inequality", 6),
            drill("16", "Solve each inequality", 6),
            drill("18", "Solve each inequality", 4),
            problems("9.4 17.1 20.3 21.4", 4),
        ],
        "hard": [
            drill("19", "Solve each inequality", 4),
            drill("30", "Solve each inequality", 4),
            drill("33.2-4", "Solve each inequality", 3),
            problems("20.4 23.4", 2),
            problems("25.2 28.3 29.1 31.3", 4),
            stretch(problems("32.2-4", 3)),
        ],
    },
    "sequences.full": {
        "easy": [
            drill("4.1-2 4.4", "Write a possible next two terms, and say what "
                  "the rule is", 6),
            drill("5", "Each sequence is arithmetic. Write the next two "
                  "terms", 6),
            drill("6", "Each sequence is arithmetic. Find every missing term",
                  6),
            drill("8.1-3", "Name each kind of number, and write the next two",
                  3),
            drill("13.1-3", "Each rule is an nth term. Write the first four "
                  "terms, starting at n = 1", 6),
            problems("3.3 11.4", 2),
        ],
        "medium": [
            drill("9", "After the first two terms, add the previous two to "
                  "get the next. Find every missing term", 6),
            drill("16.2-4", NTH, 6),
            drill("17.2-4", NTH, 6),
            problems("10.4 19.1-2 20.4 21.1 23.3", 6),
        ],
        "hard": [
            drill("18.2 18.4", NTH, 4),
            drill("26.2-4", "Find the nth term of each quadratic sequence", 3),
            drill("28", "Find the nth term of each quadratic sequence", 4),
            problems("22.4 24.4", 2),
            problems("30.3-4 31.2 32.1", 4),
            stretch(problems("29.3 32.3-4", 3)),
        ],
    },
    "transformation.moves": {
        "easy": [
            drill("4", "Write each move as a column vector", 9),
            problems("2.3 5.2", 2),
            problems("6.1 7.1", 2),
            problems("11.1 13.1", 4),
        ],
        "medium": [
            problems("7.2-3 9.1", 4),
            problems("10.3 14.1", 4),
            problems("15.1-2 16.1 19.1", 5),
        ],
        "hard": [
            problems("18.1-2 19.3-4", 4),
            problems("23.1-3", 4),
            stretch(problems("24.1-4 23.4", 5)),
        ],
    },
    "transformation.turn": {
        "easy": [
            problems("2.1-4", 2),
            problems("4.1-3", 4),
            problems("5.2-4 6.2", 6),
        ],
        "medium": [
            problems("7.3-4 8.1", 4),
            problems("9.2-3 10.1-3", 4),
            problems("11.1-3 17.1-2", 5),
        ],
        "hard": [
            problems("19.1-2 21.1-2", 4),
            problems("20.1-4", 4),
            stretch(problems("22.1-2 23.1-2 24.1-3", 6)),
        ],
    },
    "transformation.scale": {
        "easy": [
            problems("2.2-3 3.2", 3),
            problems("4.1-3 5.3", 5),
            problems("6.3 7.3", 4),
        ],
        "medium": [
            problems("8.1-4 9.1", 5),
            problems("10.1-3 11.3-4 12.2-3", 5),
            problems("13.1-3 17.1-2", 5),
        ],
        "hard": [
            problems("15.1-4 17.3-4 18.1-3", 4),
            problems("21.2 21.4 24.3 26.1-3", 4),
            stretch(problems("27.1-3 28.1-4", 6)),
        ],
    },
    "transformation.combine": {
        "easy": [
            problems("1.2-3", 2),
            problems("3.1-4", 6),
            problems("5.1-3", 4),
            problems("8.1-3", 4),
        ],
        "medium": [
            problems("4.1 6.1 7.1", 3),
            problems("6.3-4 7.3-4", 4),
            problems("9.1-3", 4),
            problems("10.1 10.3 13.1-2", 4),
        ],
        "hard": [
            problems("11.1-4", 4),
            problems("12.1 14.1-3", 4),
            stretch(problems("15.1-4 16.1-4", 8)),
        ],
    },
    "trigonometry.exact": {
        "easy": [
            problems("4.4 5.4 8.1-3", 4),
            problems("13.1-4", 4),
            problems("16.1-4", 6),
        ],
        "medium": [
            problems("9.1 9.4 10.3-4", 4),
            problems("12.2-3", 2),
            problems("17.1-3", 6),
            problems("18.1-4", 6),
        ],
        "hard": [
            problems("19.1-2 20.1-4", 6),
            problems("22.1-4", 4),
            problems("23.1-4", 4),
            stretch(problems("21.2-3 24.3-4 25.3-4", 8)),
        ],
    },
    "vector.full": {
        "easy": [
            problems("1.1-2 2.1-2", 4),
            problems("3.1-3", 4),
            problems("4.1-3 6.2-3", 6),
        ],
        "medium": [
            problems("5.1-4 8.1-4", 6),
            problems("7.1-3", 2),
            problems("9.1-3 10.1-3", 6),
            problems("13.1-3 17.3-4", 4),
        ],
        "hard": [
            problems("20.1-3 23.3", 4),
            problems("25.3-4 27.3 29.3", 4),
            stretch(problems("31.1-4 32.1-4", 8)),
        ],
    },
    "similarity.full": {
        "easy": [
            problems("4.3 5.3 6.4 7.3", 8),
            problems("8.4 9.2 10.3 11.4", 8),
        ],
        "medium": [
            drill("33.4 36.1-3", "Change the units", 8, whole=True,
                  pictures=False),
            problems("13.1-3", 4),
            problems("15.4 16.3 17.4 18.2", 6),
            problems("22.2 23.3 24.2 25.3", 4),
        ],
        "hard": [
            problems("19.1-4 36.4", 4),
            problems("22.4 28.3 29.3 32.2", 4),
            problems("30.3 31.1-2 37.1-3", 4),
            stretch(problems("38.1-4 39.1 40.1-3", 8)),
        ],
    },
    "percentages.full": {
        "easy": [
            drill("3.2-4", "Write each fraction as a percentage", 8),
            drill("4.1-3 5.2", "Change each number to the form it asks for",
                  6, whole=True),
            drill("6 7.1-2 8.4", WITHOUT, 12, pictures=False),
            drill("11.1-2", "Write each calculation using a decimal "
                  "multiplier. Do not work it out", 4),
            drill("14.1-3", "Write the new amount as a percentage of the "
                  "original", 6),
            problems("13.2 13.4", 2),
        ],
        "medium": [
            drill("9 10.3", WITHOUT, 6),
            drill("12.2-3", "Find each amount. You may use a calculator", 4),
            drill("15", "Write the single multiplier for each change", 8),
            drill("17.1-3", "Find each new amount. You may use a calculator", 6),
            drill("19.1 19.3-4", "Write the first quantity as a percentage of "
                  "the second", 6),
            drill("21", "Find each percentage change. Say whether it is an "
                  "increase or a decrease", 6),
            problems("22.4 24.1-3 27.4", 5),
        ],
        "hard": [
            drill("16.2-4", "An amount is multiplied by each number. Write the "
                  "percentage change", 6),
            drill("25", "Find each original price. You may use a calculator",
                  6),
            drill("34.1-3", "An amount changes twice. Find the overall "
                  "percentage change", 6),
            problems("26.3 29.4 31.4 32.4", 4),
            problems("35.2-3", 3),
            stretch(problems("36.2-4", 3)),
        ],
    },
    "standard_form.full": {
        "easy": [
            drill("5.1-3", "Complete each calculation", 6),
            drill("12.2-4 13.3 17.3", IN_FORM, 12, pictures=False),
            drill("16.3 20.1-2", IN_FULL, 9),
            drill("30.3 31.2", COMPARE_FORMS, 8, pictures=False),
            drill("35.2 36.1", WORK_IN_FORM, 9),
        ],
        "medium": [
            drill("25.2-3 27.1-3", "Find each missing exponent", 6),
            drill("28", IN_FORM, 6),
            drill("33.2-4", "How many times as large is the first number as "
                  "the second?", 3),
            drill("40.2-3 41.3 45.2", WORK_IN_FORM, 8),
            problems("32.3", 2),
            problems("43.2 59.1", 3),
        ],
        "hard": [
            drill("51.4 53.4", WORK_IN_FORM, 4),
            drill("58.1-2 65.1 65.4", WORK_IN_FORM + " to three significant "
                  "figures. You may use a calculator", 4),
            drill("68.1-3", "Find the integer n", 6),
            problems("61.4 64.4", 2),
            problems("69.3-4", 3),
            stretch(problems("71.2 72.3", 2)),
        ],
    },
    # The parts of long ladders. The numbers are stages of the long one.
    "standard_form.writing": {
        "easy": [
            drill("5.1-3", "Complete each calculation", 6),
            drill("12.2-4 13.3 17.3", IN_FORM, 12, pictures=False),
            drill("16.3 20.1-2", IN_FULL, 9),
            drill("30.3 31.2", COMPARE_FORMS, 8, pictures=False),
        ],
        "medium": [
            drill("13.4 18.2-4", IN_FORM, 8, pictures=False),
            drill("20.3-4", IN_FULL, 6),
            drill("25.2-3 27.1-3", "Find each missing exponent", 6),
            drill("31.3-4", COMPARE_FORMS, 6, pictures=False),
            problems("32.1 32.3", 2),
        ],
        "hard": [
            drill("19", IN_FORM, 6, pictures=False),
            drill("26", "Find each missing number", 6),
            drill("28", IN_FORM, 6),
            drill("33.2-4", "How many times as large is the first number as "
                  "the second?", 6),
            stretch(problems("32.4 34.1-4", 4)),
        ],
    },
    "standard_form.calculating": {
        "easy": [
            drill("35.1-2 36.1", WORK_IN_FORM, 9),
            drill("39.1-3", WORK_IN_FORM, 9),
            drill("44.1-3", WORK_IN_FORM, 9),
        ],
        "medium": [
            drill("40.2-3 41.3 45.2", WORK_IN_FORM, 12),
            drill("46.2-3", WORK_IN_FORM, 6),
            drill("51.1 52.1 53.1", WORK_IN_FORM, 6),
            problems("43.1-2", 2),
        ],
        "hard": [
            drill("42.2 42.4 47.3-4", WORK_IN_FORM, 8),
            drill("51.4 52.4 53.4", WORK_IN_FORM, 6),
            drill("58.1-2 65.1 65.4", WORK_IN_FORM + " to three significant "
                  "figures. You may use a calculator", 6),
            stretch(problems("43.3-4", 3)),
        ],
    },
    "standard_form.problems": {
        "easy": [
            problems("59.1-2 60.1-2", 7),
            problems("63.1-2 66.1", 6),
        ],
        "medium": [
            problems("59.3-4 60.3-4", 6),
            problems("61.4 63.3-4", 4),
            problems("64.1-2 66.2-4", 4),
        ],
        "hard": [
            drill("68.1-3", "Find the integer n", 6),
            problems("64.4 67.4", 2),
            problems("69.3-4 70.4", 3),
            stretch(problems("68.4 71.2 72.2-4", 5)),
        ],
    },
    "fractions.understanding": {
        "easy": [
            drill("6", FULLY),
            drill("4.4 5.2", "Find the missing number"),
            drill("8.4", "Write as an improper fraction", 8),
            drill("8.3", "Write as a mixed number", 8),
            drill("13.4 14.1", "Work out", 8),
        ],
        "medium": [
            drill("7.1-2", FULLY, 8),
            drill("10.4", "Put these fractions in order, smallest first", 6),
            drill("14.2-4", "Work out", 8),
            problems("15.2-4 16.1-2", 5),
        ],
        "hard": [
            drill("11.4", "Put these fractions in order, smallest first", 4),
            problems("15.4 16.3-4", 4),
            problems("17.2 17.4", 3),
            stretch(problems("12.2 12.4", 4)),
        ],
    },
    "fractions.calculating": {
        "easy": [
            drill("18", SIMPLIFIED),
            drill("19", SIMPLIFIED),
            drill("26.2", SIMPLIFIED, 8),
        ],
        "medium": [
            drill("20 21.1-2", SIMPLIFIED),
            drill("23.1-3", "Work out. Give mixed numbers as answers", 8),
            drill("24.1-2", "Work out. Give mixed numbers as answers", 6),
            drill("26.4 28.1", SIMPLIFIED, 8),
            drill("30.2-3 31.1-2", SIMPLIFIED),
        ],
        "hard": [
            drill("22.1-2", SIMPLIFIED, 6),
            drill("24.3-4", "Work out. Give mixed numbers as answers", 6),
            drill("28.2 32.1-2", "Work out. Give mixed numbers as answers", 6),
            drill("28.4 32.4", SIMPLIFIED, 6),
            stretch(drill("34", SIMPLIFIED, 9)),
        ],
    },
    "fractions.problems": {
        "easy": [
            drill("37.1-3", SIMPLIFIED, 6),
            problems("35.1 35.3 36.1-2", 7),
        ],
        "medium": [
            problems("35.2 35.4 36.3-4", 7),
            problems("39.1-3", 6),
        ],
        "hard": [
            drill("41", SIMPLIFIED, 6),
            drill("43.1-3", "Work out without a calculator. Give your "
                  "answers as fractions", 6),
            problems("42.1-2", 3),
            stretch(drill("44.3 45.3", SIMPLIFIED, 4)),
            stretch(problems("40.3 42.4 45.2 45.4", 5)),
        ],
    },
    "straight_lines.equations": {
        "easy": [
            drill("1.1-3", "Find y and write the coordinate pair", 9),
            drill("22.1", "State the gradient and the y-intercept of each "
                  "line", 6),
            drill("29.1", "Write the equation of each line", 6),
            drill("11.1-2", "Find the gradient of each line", 4),
            drill("18.1-3", "Write the coordinates of the point where each "
                  "line crosses the y-axis", 4),
        ],
        "medium": [
            drill("22.1-2", "State the gradient and the y-intercept of each "
                  "line", 6),
            drill("24.1 24.3", AS_ONE_LINE, 6),
            drill("25.2-3", "Find the gradient of the line through each "
                  "pair of points", 9),
            drill("21.1 21.3", "Find the equation of each line", 4),
            drill("27", "Write in the form y = mx + c. State the gradient "
                  "and the y-intercept", 9),
        ],
        "hard": [
            drill("24.4", AS_ONE_LINE, 4),
            drill("26.1-3", AS_ONE_LINE, 8),
            drill("29.2-3", AS_ONE_LINE, 6),
            drill("21.2 30.1", "Find the equation of each line", 4),
            stretch(problems("29.4 30.2-4", 5)),
        ],
    },
    "straight_lines.perpendicular": {
        "easy": [
            drill("32.2", "Each part gives the gradients of two lines. "
                  "Write the gradient of a line perpendicular to each one", 6),
            drill("36.1", "Find the midpoint of each pair of points", 6),
            drill("33.1", AS_ONE_LINE, 4),
        ],
        "medium": [
            drill("33.2-3", AS_ONE_LINE, 6),
            drill("36.2", "Find the midpoint of each pair of points", 6),
            drill("39.1", "Find the point where each pair of lines meet", 6),
            problems("36.3 38.4 40.1-2", 4),
        ],
        "hard": [
            drill("33.4", AS_ONE_LINE, 4),
            drill("37.3", "Find the equation of the perpendicular bisector "
                  "of AB", 4),
            drill("39.2", "Find the point where each pair of lines meet", 4),
            problems("40.4 41.2-4 42.1-3", 6),
            stretch(problems("42.4 43.1-2 43.4 44.1-3", 6)),
        ],
    },
    "similarity.lengths": {
        "easy": [
            problems("4.3 5.3 6.4 7.3", 8),
            problems("8.2 9.2 10.3", 6),
        ],
        "medium": [
            problems("8.3-4 9.3 11.3-4", 6),
            problems("13.1-3", 4),
            problems("15.3-4 16.3", 4),
        ],
        "hard": [
            problems("13.4 16.4 17.3-4 18.2-3", 6),
            stretch(problems("19.1-4", 6)),
        ],
    },
    "similarity.volumes": {
        "easy": [
            drill("33.4 36.1-2", "Change the units", 8, whole=True,
                  pictures=False),
            problems("21.1-2 22.1-2", 4),
        ],
        "medium": [
            drill("35.4 36.3", "Change the units", 6, whole=True,
                  pictures=False),
            problems("22.3 23.2-3 24.2 25.3", 5),
            problems("28.3-4", 3),
        ],
        "hard": [
            problems("22.4 29.3-4 32.2-3", 5),
            problems("30.3 31.1-2 37.1-3", 5),
            stretch(problems("38.1-4 39.1 40.2-3", 8)),
        ],
    },
    "probability.trees": {
        "easy": [problems("2 3", 4), problems("4 7", 4), problems("8 10", 4)],
        "medium": [problems("11 12", 4), problems("13 14 15", 4), problems("16", 4)],
        "hard": [problems("17 18 19", 3), problems("20 21 22", 3),
                 problems("23 24 25", 3), stretch(problems("26 27 28", 3))],
    },
    "probability.foundations": {
        "easy": [
            drill("4.1-2", "One counter is picked at random from each bag. Find "
                  "each probability", 4),
            drill("7.2", "Write each probability as a decimal and as a "
                  "percentage", 6),
            drill("9.3", "Find the missing probability in each table", 4),
            problems("3.3 5.1-3", 6),
            problems("10.2-3", 4),
        ],
        "medium": [
            drill("11.3", "Find the value of x in each table", 4),
            problems("8.3 12.1-3", 6),
            problems("11.1-2 15.1-3", 5),
            problems("17.2 18.1-2 21.2", 5),
        ],
        "hard": [
            problems("13.2-3 14.2-4", 6),
            problems("18.3-4 21.3 23.1", 5),
            stretch(problems("23.2 26.1 26.3-4", 4)),
        ],
    },
    "simultaneous.linear": {
        "easy": [
            drill("9", "Eliminate one letter. Find the value of the other", 6),
            drill("10.1-3", "Use the value you are given to find the other", 6),
            drill("11", SOLVE_PAIR, 9),
            problems("4.3-4", 2),
        ],
        "medium": [
            drill("12 14.1-4 15", SOLVE_PAIR, 9),
            drill("20.3-4 21", SOLVE_PAIR + ". Multiply one equation first", 9),
            drill("24.3-4 25", SOLVE_PAIR + ". Multiply both equations first", 9),
            drill("28", "Put each pair into columns, then solve it", 6),
            problems("30", 4),
        ],
        "hard": [
            drill("32", "Expand the brackets, then solve each pair", 6),
            drill("33", "Remove the fractions or decimals, then solve each pair", 6),
            drill("34", EXACT_PAIR, 6),
            drill("38.1-3", SOLVE_PAIR + ". Choose your own method", 6),
            problems("39.2-4", 3),
            stretch(problems("36.4 40.2 40.4", 4)),
        ],
    },
    "circle.theorems": {
        "easy": [
            drill("5.2-3", FIND_ANGLE, 4),
            drill("8", FIND_ANGLE, 4),
            drill("9", FIND_ANGLE, 4),
        ],
        "medium": [
            drill("8.3-4 9.3-4", FIND_ANGLE, 2),
            drill("14", FIND_ANGLE, 2),
            drill("17", FIND_ANGLE, 4),
            drill("20", FIND_ANGLE, 4),
        ],
        "hard": [
            drill("12.3", FIND_ANGLE, 2),
            drill("22.4", FIND_ANGLE, 2),
            drill("24.2", None, 2),
            drill("27", FIND_ANGLE, 4),
            stretch(problems("28.1-3 24.3", 4)),
        ],
    },
    "circle.tangents": {
        "easy": [
            drill("3.1-2", FIND_ANGLE, 4),
            drill("3.3-4", FIND_ANGLE, 4),
            drill("8.1", None, 2),
            drill("8.2", None, 2),
        ],
        "medium": [
            drill("4.2-4", FIND_ANGLE, 2),
            drill("9.2-3", FIND_ANGLE, 2),
            drill("18", FIND_ANGLE, 4),
            drill("19", FIND_ANGLE, 4),
        ],
        "hard": [
            drill("20", FIND_ANGLE, 4),
            drill("21.1-3", FIND_ANGLE, 2),
            drill("23.4", FIND_ANGLE, 2),
            stretch(problems("10.3-4 24.1-2", 4)),
        ],
    },
    "circle.connected": {
        "easy": [
            drill("3.1-2", FIND_ANGLE, 4),
            drill("3.3-4", "AB is a diameter. " + FIND_ANGLE, 4),
            drill("13.1-2", "PA and PB are tangents. " + FIND_ANGLE, 4),
        ],
        "medium": [
            drill("4.4", FIND_ANGLE, 2),
            drill("8.1-3", FIND_ANGLE, 4),
            drill("9.1-2", "AB is parallel to DC. " + FIND_ANGLE, 2),
            drill("12.3", FIND_ANGLE, 2),
            drill("13.3-4", "PA and PB are tangents. " + FIND_ANGLE, 4),
        ],
        "hard": [
            drill("7.4", FIND_ANGLE, 2),
            drill("9.3-4", "AB and DC are not parallel. " + FIND_ANGLE, 2),
            drill("18", FIND_ANGLE, 2),
            problems("14.1-4", 2),
            stretch(problems("16.3-4 17.1-4 19.3 20.1-4", 6)),
        ],
    },
}