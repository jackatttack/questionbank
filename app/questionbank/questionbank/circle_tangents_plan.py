"""Tangent Theorems: teaching plan (v1).

Role: plan · Part of: questionbank/circle_theorems · Pure

Built to docs/CIRCLE_TANGENTS.txt (24 stages, 96 questions). Each new fact
comes from ones students already know: equal radii, symmetry, and the angle
in a semicircle.
"""

TOPIC = "Circle theorems"
KEY = "circle.tangents"
VERSION = 1
PLANNED_STAGES = 24

UT = "UT is a tangent to the circle at A, and O is the centre."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Recognising the tangent
    ("Where does the line touch?",
     "tangent_contact tangent_contact tangent_contact tangent_decide",
     "A tangent is a straight line that touches a circle at exactly one "
     "point."),
    ("Which radius matters?",
     "tangent_right tangent_right tangent_contact tangent_draw",
     UT + " A tangent is at right angles to the radius at the point where "
     "it touches."),
    ("Completing the right angle",
     "tangent_right tangent_right tangent_right tangent_right",
     UT + " Give a reason for each step."),
    # B. Hidden radii and triangles
    ("There is another radius",
     "circle_equal_radii circle_isosceles tangent_chain tangent_chain",
     UT + " Give a reason for each step."),
    ("Working backwards",
     "tangent_chain tangent_chain tangent_chain tangent_chain",
     UT + " Give a reason for each step."),
    ("What could you draw?",
     "tangent_draw tangent_chain tangent_chain tangent_missing",
     UT + " Something useful is missing from each diagram."),
    # C. Two tangents
    ("Cut down the middle",
     "tangent_draw tangent_draw tangent_halves tangent_why",
     "PA and PB are tangents that touch the circle at A and B. O is the "
     "centre."),
    ("Equal tangent lengths",
     "tangent_length tangent_length tangent_length tangent_length",
     "PA and PB are tangents. Tangents drawn from the same point to a circle "
     "are equal in length. The diagrams are not drawn to actual size."),
    ("A familiar triangle appears",
     "tangent_why tangent_isosceles tangent_isosceles tangent_isosceles",
     "PA and PB are tangents that touch the circle at A and B. Give a "
     "reason for each step."),
    ("Which equal lengths can we use?",
     "tangent_pairs tangent_length tangent_perimeter tangent_algebra",
     "PA and PB are tangents, and O is the centre. The diagrams are not "
     "drawn to actual size."),
    # D. Discovering the alternate segment theorem
    ("What can we already find?",
     "tangent_right tangent_discover tangent_discover tangent_compare",
     UT + " Give a reason for each step."),
    ("Moving the third vertex",
     "tangent_discover tangent_discover tangent_compare tangent_alternate",
     "UT is a tangent to the circle at A. Where O is shown, AD is a "
     "diameter."),
    ("Can we recover the rule?",
     "tangent_symbol tangent_compare tangent_symbol tangent_compare",
     UT + " AD is a diameter. Work with t, not with a number."),
    # E. Recognising the correct triangle
    ("Follow the chord",
     "tangent_follow tangent_follow tangent_follow tangent_match",
     "UT is a tangent to the circle at A. One angle between the tangent and "
     "a chord is marked."),
    ("Is the triangle inscribed?",
     "tangent_applies tangent_applies tangent_applies tangent_condition",
     "UT is a tangent to the circle at A. Look carefully at where the third "
     "corner of each triangle is."),
    ("Which side of the chord?",
     "tangent_alternate tangent_condition tangent_two_angles tangent_match",
     "UT is a tangent to the circle at A. A, B, C and E are points on the "
     "circle."),
    ("Find the matching angle",
     "tangent_match tangent_match tangent_match tangent_match",
     "UT is a tangent to the circle at A. No calculation is needed."),
    # F. Using the alternate segment theorem
    ("From the tangent to the triangle",
     "tangent_alternate tangent_alternate tangent_alternate "
     "tangent_alternate",
     "UT is a tangent to the circle at A. Give a reason for each answer."),
    ("From the triangle to the tangent",
     "tangent_alternate tangent_alternate tangent_alternate "
     "tangent_alternate",
     "UT is a tangent to the circle at A. Give a reason for each answer."),
    ("The other tangent angle",
     "tangent_other tangent_other tangent_other tangent_other",
     "UT is a tangent to the circle at A. Give a reason for each step."),
    ("Complete the triangle",
     "tangent_triangle tangent_triangle tangent_triangle tangent_triangle",
     "UT is a tangent to the circle at A. Give a reason for each step."),
    # G. Independent review
    ("What can we find?",
     "tangent_pairs tangent_explore tangent_explore tangent_routes",
     "PA and PB are tangents that touch the circle at A and B. O is the "
     "centre."),
    ("Which fact do you need?",
     "tangent_chain tangent_isosceles tangent_alternate tangent_other",
     "UT is a tangent at A. PA and PB are tangents at A and B. Where O is "
     "shown, it is the centre."),
    ("Explain your reasoning",
     "tangent_algebra tangent_algebra tangent_routes tangent_two_angles",
     "UT is a tangent at A. PA and PB are tangents at A and B. Where O is "
     "shown, it is the centre."),
)


def form_id(code):
    return "geometry.circles." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Tangent Theorems stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Tangent Theorems position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
