"""Triangles and Quadrilaterals: teaching plan (v1).

Role: plan · Part of: questionbank/angles · Pure

Built to docs/ANGLES_TRIANGLES.txt (18 stages authored 18 Dec; visual
reference in worksheet_studio/angles_gallery_lab.py). Establishes triangle
structure through turns, parallel lines and reflection, then extends to
exterior angles, quadrilaterals and algebraic equations.
"""

TOPIC = "Angles"
KEY = "angles.triangles"
VERSION = 1

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Bringing the corners together",
     "angles.tri_sum angles.tri_sum angles.tri_sum angles.tri_reason",
     "Explore the sum of the three interior angles of a triangle."),
    ("Why 180°?",
     "angles.tri_proof angles.tri_proof angles.tri_proof angles.tri_proof",
     "A line is drawn through the apex parallel to the base. Use the diagram "
     "for every question."),
    ("Finding the third angle",
     "angles.tri_find angles.tri_find angles.tri_find angles.tri_find",
     "The angles in a triangle sum to 180°. Find x in each triangle."),
    ("Right triangles",
     "angles.tri_right angles.tri_right angles.tri_right angles.tri_reason",
     "Each triangle contains a right angle of 90°."),
    ("Two copies of the same triangle",
     "angles.tri_reflect angles.tri_reflect angles.tri_reflect "
     "angles.tri_reflect",
     "Right-angled triangle ABD is reflected across AD to form ACD. Use the "
     "diagram for every question."),
    ("Recovering the two halves",
     "angles.tri_symmetry angles.tri_symmetry angles.tri_symmetry "
     "angles.tri_symmetry",
     "Triangle ABC is isosceles with AB = AC. Use its line of symmetry."),
    ("The base angle is known",
     "angles.iso_base angles.iso_base angles.iso_base angles.error",
     "In each isosceles triangle, one base angle is given. Find the other "
     "angles."),
    ("The apex is known",
     "angles.iso_apex angles.iso_apex angles.iso_apex angles.tri_reason",
     "In each isosceles triangle, the apex angle is given. Find each base "
     "angle."),
    ("Which angles are equal?",
     "angles.iso_mixed angles.iso_mixed angles.iso_mixed angles.iso_mixed",
     "Use the equal-side ticks — not the orientation — to see which angles "
     "match."),
    ("Equilateral and boundary cases",
     "angles.tri_special angles.tri_special angles.tri_special "
     "angles.tri_reason",
     "Apply triangle symmetry to equilateral, isosceles right and impossible "
     "cases."),
    ("Extending a side",
     "angles.ext_pair angles.ext_pair angles.ext_pair angles.tri_reason",
     "An exterior angle is formed by extending one side of a triangle."),
    ("Recovering the exterior-angle relationship",
     "angles.ext_discover angles.ext_discover angles.ext_discover "
     "angles.ext_proof",
     "Side BC of triangle ABC is extended beyond C. Use the diagram for "
     "every question."),
    ("Applying exterior angles",
     "angles.ext_apply angles.ext_apply angles.ext_apply angles.error",
     "Use the exterior angle of a triangle to find each missing angle."),
    ("Two triangles",
     "angles.quad_sum angles.quad_sum angles.quad_sum angles.quad_sum",
     "Split a convex quadrilateral into triangles to find its angle sum."),
    ("Special quadrilaterals",
     "angles.quad_special angles.quad_special angles.quad_special "
     "angles.quad_special",
     "Use symmetry and parallel sides to find the missing angles in each "
     "quadrilateral."),
    ("Forming equations",
     "angles.tri_algebra angles.tri_algebra angles.tri_algebra "
     "angles.quad_algebra",
     "Form an equation for x, solve it, and find every angle in the shape."),
    ("What can we find?",
     "angles.tri_explore angles.tri_explore angles.tri_explore "
     "angles.tri_explore",
     "Find every angle you can establish, or explain what cannot be "
     "determined."),
    ("Independent review",
     "angles.tri_review angles.tri_review angles.tri_review angles.tri_review",
     "Use triangle, exterior and quadrilateral angle facts to solve each "
     "problem."),
)


def form_id(code):
    return "geometry." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Triangles stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Triangles position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]