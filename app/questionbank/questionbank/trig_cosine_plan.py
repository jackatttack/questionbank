"""Cosine rule: teaching plan (v1).

Role: plan · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_COSINE_RULE.txt. Its stages 1 to 3 are stage 1 here, and 6
and 7 are stage 4, because Area of any triangle has already taught the V. The
questions with x in the sides have a stage of their own, 26.
"""

TOPIC = "Trigonometry"
KEY = "trigonometry.cosine"
VERSION = 1
PREFIX = "geometry.trig_cosine."

CM = "All lengths are in centimetres."
ONE_PLACE = CM + " Give answers to 1 decimal place."
RULE = "a² = b² + c² − 2bc cos(A)"

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("The two arms and the side across", "arms across letters error",
     "Two arms make a V. The third side is across from the angle."),
    ("Is the V complete?", "complete complete complete complete",
     CM + " The V is complete when you know both arms and the angle between "
     "them."),
    ("What happens to the third side?", "opening opening opening error",
     CM + " AB and AC stay the same length."),
    ("Starting from Pythagoras", "pythagoras square square reason",
     CM + " The cosine rule: " + RULE),
    ("Predict before you calculate", "predict predict predict error",
     CM + " Compare with the side you get when the angle is 90°."),
    ("Which letters belong where?", "formula formula formula error",
     "Side a is opposite angle A, side b is opposite angle B, and so on."),
    ("Writing the equation", "equation equation equation equation",
     CM + " Do not work out the answer."),
    ("Checking an equation", "check check check check",
     CM + " These are the triangles from the last stage."),
    ("Finding the squared length", "square square square square",
     "Do not use a calculator. Stop before you take the square root."),
    ("Finding the length", "exact exact exact error",
     CM + " Do not use a calculator. Give exact answers."),
    ("Calculator practice", "side side side side", ONE_PLACE),
    ("Finding a side independently", "side side side applied",
     "Give answers to 1 decimal place."),
    ("Rearranging with numbers first", "rearrange rearrange rearrange "
     "rearrange", "Do not use a calculator."),
    ("Making the cosine the subject", "subject subject subject error",
     "Start from the cosine rule: " + RULE),
    ("Writing the cosine of an angle", "write_cosine write_cosine "
     "write_cosine write_cosine", CM + " Do not work out the answer."),
    ("From a cosine to an angle", "from_cosine from_cosine from_cosine error",
     "Each angle is in a triangle, so it is between 0° and 180°."),
    ("Finding an angle", "angle angle angle angle",
     "These are the triangles from stage 15. " + ONE_PLACE),
    ("The largest and smallest angles", "which_angle extreme extreme error",
     ONE_PLACE),
    ("Acute, right-angled or obtuse?", "classify classify classify reason",
     CM + " Do not find any angles."),
    ("Can this triangle exist?", "limits limits limits error", CM),
    ("Turning a journey into a V", "journey journey letters equation",
     "A ship sails from A to B, and then from B to C."),
    ("Finding the direct distance", "distance distance distance error",
     "Give answers to 1 decimal place."),
    ("Finding a bearing", "angle bearing bearing reason",
     "B is due east of A. Give angles to 1 decimal place, and bearings to "
     "the nearest degree."),
    ("Two triangles that share a side", "shared shared shared reason",
     CM + " AC is a diagonal of ABCD."),
    ("The diagonals of a parallelogram", "diagonal diagonal reason diagonal",
     CM + " ABCD is a parallelogram."),
    ("When the sides have x in them", "find_x find_x find_x find_x",
     CM + " Use the cosine rule to write an equation. Give exact answers."),
    ("Independent review", "review review review review", ONE_PLACE),
    ("Challenge: show and prove", "challenge challenge challenge challenge",
     "Challenge. Draw a diagram if there is not one."),
)


def form_id(code):
    return PREFIX + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Cosine rule stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Cosine rule position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
