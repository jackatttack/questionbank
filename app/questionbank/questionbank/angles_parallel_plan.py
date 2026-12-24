"""Parallel Lines: teaching plan (v1).

Role: plan · Part of: questionbank/angles · Pure

Built to docs/ANGLES_PARALLEL.txt (20 stages authored 18 Dec; visual
reference in worksheet_studio/angles_gallery_lab.py). One given angle
determines four angles at the first crossing and eight across parallel
lines. Structure and acute/obtuse families come before F, Z and C names.
"""

TOPIC = "Angles"
KEY = "angles.parallel"
VERSION = 1

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Recognising the structure",
     "angles.parallel_structure angles.parallel_structure "
     "angles.parallel_structure angles.parallel_structure",
     "Use the diagram of two parallel lines crossed by a transversal."),
    ("Four angles from one",
     "angles.crossing_build angles.crossing_build angles.crossing_build "
     "angles.crossing_pattern",
     "Start with the upper crossing only. Use angles on a straight line."),
    ("Copying the crossing",
     "angles.parallel_copy angles.parallel_copy angles.parallel_copy "
     "angles.parallel_copy",
     "The second parallel line is restored. The transversal crosses it in "
     "the exact same way."),
    ("One piece of information, eight angles",
     "angles.parallel_copy angles.parallel_copy angles.parallel_families "
     "angles.parallel_limit",
     "Use one given angle to determine every angle in the diagram."),
    ("Two angle families",
     "angles.parallel_families angles.parallel_families "
     "angles.parallel_families angles.parallel_families",
     "For one oblique transversal across parallel lines, all acute angles "
     "match and all obtuse angles match."),
    ("No colour support",
     "angles.parallel_find angles.parallel_find angles.parallel_find "
     "angles.parallel_find",
     "Find each missing angle without colour shading."),
    ("Corresponding angles",
     "angles.corresponding angles.corresponding angles.corresponding "
     "angles.parallel_reason",
     "Corresponding angles sit in the same relative position at each "
     "crossing (an F shape helps you spot them)."),
    ("Alternate angles",
     "angles.alternate angles.alternate angles.alternate "
     "angles.parallel_reason",
     "Alternate angles sit on opposite sides of the transversal between the "
     "parallel lines (a Z shape helps you spot them)."),
    ("Co-interior angles",
     "angles.co_interior angles.co_interior angles.co_interior "
     "angles.parallel_reason",
     "Co-interior angles sit on the same side of the transversal between the "
     "parallel lines (a C shape helps you spot them)."),
    ("Naming the reason",
     "angles.parallel_name angles.parallel_name angles.parallel_name "
     "angles.parallel_name",
     "Name the relationship between the two marked angles."),
    ("Finding angles and giving reasons",
     "angles.parallel_reason angles.parallel_reason angles.parallel_reason "
     "angles.parallel_reason",
     "Find each unknown angle and state a mathematical reason (not just F, "
     "Z or C)."),
    ("Does the rule apply?",
     "angles.parallel_limit angles.parallel_limit angles.parallel_limit "
     "angles.parallel_limit",
     "Check whether the parallel-line rules apply before calculating."),
    ("More than one transversal",
     "angles.multi_transversal angles.multi_transversal "
     "angles.multi_transversal angles.multi_transversal",
     "Two different transversals cross the same pair of parallel lines. Use "
     "the diagram for every question."),
    ("Working backwards to prove parallelism",
     "angles.prove_parallel angles.prove_parallel angles.prove_parallel "
     "angles.prove_parallel",
     "Decide whether the two lines are parallel. Give a clear reason."),
    ("Writing the equation",
     "angles.parallel_equation angles.parallel_equation "
     "angles.parallel_equation angles.parallel_equation",
     "Write an equation for x from each diagram. Do not solve it."),
    ("Solving equal angles",
     "angles.parallel_solve angles.parallel_solve angles.parallel_solve "
     "angles.parallel_solve",
     "Form an equation, solve for x, and find the size of the marked angle."),
    ("Solving supplementary angles",
     "angles.parallel_solve angles.parallel_solve angles.parallel_solve "
     "angles.parallel_solve",
     "Form an equation from each co-interior pair, solve for x, and find "
     "both angles."),
    ("Parallel lines inside shapes",
     "angles.parallel_shape angles.parallel_shape angles.parallel_shape "
     "angles.parallel_reason",
     "Use parallel sides to find the missing angles in each quadrilateral."),
    ("What can we find?",
     "angles.parallel_explore angles.parallel_explore "
     "angles.parallel_explore angles.parallel_explore",
     "Find every angle you can establish from each diagram, and note "
     "anything that cannot be determined."),
    ("Independent review",
     "angles.parallel_review angles.parallel_review angles.parallel_review "
     "angles.parallel_limit",
     "Find each unknown angle and give your reason, or state if there is "
     "not enough information."),
)


def form_id(code):
    return "geometry." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Parallel Lines stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Parallel Lines position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]