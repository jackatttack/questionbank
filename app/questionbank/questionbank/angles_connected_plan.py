"""Connected Angles: teaching plan (v1).

Role: plan · Part of: questionbank/angles · Pure

Built to docs/ANGLES_CONNECTED.txt (17 stages, 68 questions). Students
choose, combine and finally construct angle relationships for themselves.
Stage titles and instructions never name the intended method.
"""

TOPIC = "Angles"
KEY = "angles.connected"
VERSION = 1

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("What can we find?",
     "connect_explore connect_explore connect_explore connect_explore",
     "Each diagram gives you a starting point. Find every angle you can and "
     "give a reason each time."),
    ("Is it enough?",
     "connect_enough connect_enough connect_enough connect_enough",
     "Decide whether there is enough information. If there is not, say what "
     "you can still work out."),
    ("Which fact would help?",
     "connect_fact connect_fact connect_fact connect_fact",
     "Something is missing from each diagram. Name one extra fact that would "
     "be enough."),
    ("A line through a triangle",
     "connect_nested connect_nested connect_nested connect_nested",
     "D lies on AB and E lies on AC. DE is parallel to BC. Use the diagram "
     "for every question and give a reason for each answer."),
    ("At the top of the triangle",
     "connect_apex connect_apex connect_apex connect_apex",
     "In each diagram the straight line PAQ is parallel to BC. Give a reason "
     "for each step."),
    ("Between two lines",
     "connect_between connect_between connect_between parallel_solve",
     "In each diagram PAQ and RBCT are parallel straight lines. Give a "
     "reason for each step."),
    ("Where the lines cross",
     "connect_cross connect_cross connect_cross connect_enough",
     "In each diagram AB is parallel to CD. The straight lines AD and BC "
     "cross at O. Give a reason for each step."),
    ("Equal lengths",
     "connect_equal connect_equal connect_equal connect_equal",
     "Matching arrows show parallel lines and matching ticks show equal "
     "lengths. Give a reason for each step."),
    ("Finding a route",
     "connect_route connect_route connect_route connect_route",
     "In each diagram the lines through A and B are parallel, and O lies "
     "between them. Give a reason for each step."),
    ("A shared straight line",
     "connect_shared connect_shared connect_shared connect_shared",
     "ABC is a straight line and AB = BD. Use the diagram for every "
     "question."),
    ("A triangle inside a regular polygon",
     "connect_polygon connect_polygon connect_polygon connect_polygon",
     "The polygon is regular and AC is one of its diagonals. Use the diagram "
     "for every question."),
    ("Diagonals and symmetry",
     "connect_diagonal connect_diagonal connect_diagonal connect_diagonal",
     "ABCD is a rectangle. Its diagonals cross at O. Use the diagram for "
     "every question."),
    ("Working backwards",
     "connect_reverse connect_reverse connect_reverse connect_reverse",
     "Start from what you are told and work back to what must be true."),
    ("Which equation?",
     "parallel_equation parallel_equation equation equation",
     "Write an equation that x must satisfy. Do not solve it yet."),
    ("Solving the relationships",
     "parallel_solve parallel_solve tri_algebra tri_algebra",
     "Solve an equation to find x. Then work out the angles in the diagram."),
    ("Explaining without numbers",
     "connect_proof connect_proof connect_proof connect_proof",
     "Write a proof that works for every diagram of this kind. Give a reason "
     "for each step."),
    ("Independent challenge",
     "connect_challenge connect_challenge connect_challenge "
     "connect_challenge",
     "Choose your own method and explain your reasoning."),
)


def form_id(code):
    return "geometry.angles." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Connected Angles stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Connected Angles position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
