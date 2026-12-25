"""Connected right triangles: teaching plan (v1).

Role: plan · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_RIGHT_CONNECTED.txt, which numbers these stages 35 to 48.
They are a ladder of their own, as Connected angles is, so Right-angled
trigonometry keeps its length. Stages 14 and 15 are from the teacher's Lesson
Ideas: finding the useful triangle, and a first angle in three dimensions.
"""

TOPIC = "Trigonometry"
KEY = "trigonometry.connected"
VERSION = 1
PREFIX = "geometry.trig_connected."

ONE_PLACE = "All lengths are in centimetres. Give answers to 1 decimal place."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Finding the connection", "shared shared shared error",
     "Each large triangle is split into two right-angled triangles. Do not "
     "calculate."),
    ("The same length in two triangles", "roles roles roles roles",
     "Write opposite, adjacent or hypotenuse. The name of a side depends on "
     "the angle."),
    ("Which triangle comes first?", "first first first error",
     "All lengths are in centimetres. Do not calculate."),
    ("The first equation",
     "first_equation first_equation first_equation first_equation",
     "Write an equation that would find h. Do not solve it."),
    ("Passing the answer across", "pass_on pass_on pass_on pass_on",
     "Find h. Then write an equation for x that uses h. Do not solve for x."),
    ("Two connected calculations", "two_steps two_steps two_steps two_steps",
     ONE_PLACE),
    ("Finding an angle instead", "angle angle angle error", ONE_PLACE),
    ("Pythagoras or trigonometry?", "choose choose choose choose",
     "Write only the first equation you would use. Do not solve it."),
    ("Combining methods", "combine combine combine combine", ONE_PLACE),
    ("Splitting an isosceles triangle",
     "isosceles isosceles isosceles error", ONE_PLACE),
    ("Making a height", "height height height error", ONE_PLACE),
    ("Rectangles and diagonals", "rectangle rectangle rectangle rectangle",
     "ABCD is a rectangle. " + ONE_PLACE),
    ("Working independently",
     "independent independent independent independent", ONE_PLACE),
    ("Finding the useful triangle", "useful useful useful useful",
     "Look for a right-angled triangle, or make one. " + ONE_PLACE),
    ("An angle in three dimensions", "solid solid solid solid",
     "Draw the right-angled triangle on its own first. " + ONE_PLACE),
    ("Challenge: two equations", "challenge challenge challenge challenge",
     "Challenge. Give answers to 1 decimal place."),
)


def form_id(code):
    return PREFIX + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Connected right triangles stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Connected right triangles position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
