"""Area of any triangle: teaching plan (v1).

Role: plan · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_AREA.txt, stage for stage. Stage 10 has one question from
the teacher's Lesson Ideas, a triangle on the side of a regular polygon.
"""

TOPIC = "Trigonometry"
KEY = "trigonometry.area"
VERSION = 1
PREFIX = "geometry.trig_area."

ONE_PLACE = "All lengths are in centimetres. Give answers to 1 decimal place."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Which height?", "height height error height",
     "All lengths are in centimetres. AD is perpendicular to BC."),
    ("Recovering the height", "sine sine sine sine",
     "All lengths are in centimetres. AD is perpendicular to BC."),
    ("From height to area", "build build build build",
     "All lengths are in centimetres. AD is perpendicular to BC."),
    ("Opening beyond a right angle", "obtuse obtuse obtuse obtuse",
     "All lengths are in centimetres. Give exact answers."),
    ("Which angle belongs between the sides?",
     "included included included error",
     "The included angle is where the two sides meet."),
    ("Writing area expressions", "expression expression expression expression",
     "All lengths are in centimetres. Write an expression for the area. Do "
     "not work it out."),
    ("Checking the formula", "check check check check",
     "All lengths are in centimetres. These are the triangles from the last "
     "stage."),
    ("Exact areas", "exact exact exact exact",
     "All lengths are in centimetres. Do not use a calculator."),
    ("Calculator practice", "calculate calculate calculate calculate",
     "Find the area of each triangle. " + ONE_PLACE),
    ("Areas in problems", "applied applied applied applied",
     "Draw a sketch first if there is no diagram. Give answers to 1 decimal "
     "place."),
    ("Does opening the V always increase the area?",
     "opening opening opening opening",
     "All lengths are in centimetres. The two arms stay the same length. "
     "Give exact answers."),
    ("The largest area", "largest largest largest largest",
     "All lengths are in centimetres. Do not use a calculator."),
    ("Finding a missing length", "length length length length",
     "Put the numbers you know into area = ½ab sin(C) first."),
    ("Finding the sine", "find_sine find_sine find_sine find_sine",
     "All lengths are in centimetres. Find sin(x). Do not find x."),
    ("Finding an angle", "find_angle find_angle find_angle find_angle",
     "All lengths are in centimetres. These two arms are from the last "
     "stage."),
    ("Working backwards independently",
     "backwards backwards backwards backwards",
     ONE_PLACE + " There may be one answer, two answers or none."),
    ("A parallelogram", "parallelogram parallelogram parallelogram "
     "parallelogram",
     "ABCD is a parallelogram. " + ONE_PLACE),
    ("A quadrilateral", "quadrilateral quadrilateral quadrilateral "
     "quadrilateral",
     "AC is a diagonal of ABCD. " + ONE_PLACE),
    ("Independent review", "review review review review", ONE_PLACE),
    ("Challenge: same area, different triangles",
     "challenge challenge challenge challenge",
     "Challenge. You need the cosine rule for one question. All lengths are "
     "in centimetres."),
)


def form_id(code):
    return PREFIX + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Area of any triangle stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Area of any triangle position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
