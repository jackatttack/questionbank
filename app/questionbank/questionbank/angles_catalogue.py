"""Curriculum classifications for the Angles family.

Role: settings · Part of: questionbank/angles · Pure

G1 covers angle notation, turns and measurement; G3 covers angle facts at a
point, on a straight line and vertically opposite angles; A17 covers forming
and solving linear equations from angle relationships.
"""

from .catalogue import TECHNIQUE, REASONING, APPLIED, NON_CALC


# (key, title, specification, grades, marks, objective)
FORMS = (
    ("turn", "Describe a turn as a fraction of a full revolution",
     "G1", (1, 2), 1, TECHNIQUE),
    ("turn_degrees", "Convert fractions of a full turn into degrees",
     "G1", (1, 2), 1, TECHNIQUE),
    ("direction", "Compare clockwise and anticlockwise turns between two "
     "directions", "G1", (1, 2), 1, TECHNIQUE),
    ("direction_reason", "Explain why two rays define two different angles",
     "G1", (2, 3), 2, REASONING),
    ("classify", "Classify angles as acute, right, obtuse, straight or reflex",
     "G1", (1, 2), 1, TECHNIQUE),
    ("estimate", "Estimate the size of an angle without a protractor",
     "G1", (1, 2), 1, TECHNIQUE),
    ("measure", "Measure an angle accurately with a protractor",
     "G1", (2, 3), 1, TECHNIQUE),
    ("arm_length", "Compare angles with different arm lengths",
     "G1", (2, 3), 1, REASONING),
    ("arm_length_reason", "Explain why arm length does not change angle size",
     "G1", (2, 3), 2, REASONING),
    ("right_split", "Find a missing angle inside a marked right angle",
     "G3", (2, 3), 1, TECHNIQUE),
    ("line_pair", "Find a missing angle from two angles on a straight line",
     "G3", (2, 3), 1, TECHNIQUE),
    ("line_multi", "Find a missing angle from several angles on a straight "
     "line", "G3", (2, 3), 1, TECHNIQUE),
    ("point_sum", "Find a missing angle around a point",
     "G3", (2, 3), 1, TECHNIQUE),
    ("choose_total", "Choose between 90°, 180° and 360° before calculating",
     "G3", (2, 3), 2, REASONING),
    ("crossing_build", "Step around two intersecting lines using straight-line "
     "totals", "G3", (2, 3), 1, TECHNIQUE),
    ("crossing_pattern", "Identify the vertically opposite pattern at a "
     "crossing", "G3", (2, 3), 2, REASONING),
    ("opposite_proof", "Explain or prove why vertically opposite angles are "
     "equal", "G3", (3, 4), 2, REASONING),
    ("crossing_find", "Find missing angles at two intersecting straight lines",
     "G3", (2, 3), 1, TECHNIQUE),
    ("error", "Diagnose and correct an angle-fact mistake",
     "G3", (3, 4), 2, REASONING),
    ("equation", "Write a linear equation from an angle diagram",
     ("G3", "A17"), (3, 4), 1, TECHNIQUE),
    ("solve", "Solve a linear equation from an angle diagram and find every "
     "angle", ("G3", "A17"), (4, 5), 3, TECHNIQUE),
    ("explore", "Deduce all possible angles or relationships from a figure",
     ("G3", "A17"), (4, 5), 3, APPLIED),
    ("parallel_structure", "Identify parallel lines, a transversal and its "
     "identical crossings", "G3", (2, 3), 1, REASONING),
    ("parallel_copy", "Transfer angles between identical crossings on "
     "parallel lines", "G3", (2, 3), 1, TECHNIQUE),
    ("parallel_families", "Use the acute and obtuse angle families on a "
     "single transversal", "G3", (2, 3), 1, REASONING),
    ("parallel_find", "Find missing angles on parallel lines without colour "
     "support", "G3", (3, 4), 1, TECHNIQUE),
    ("corresponding", "Find corresponding angles on parallel lines",
     "G3", (3, 4), 1, TECHNIQUE),
    ("alternate", "Find alternate angles on parallel lines",
     "G3", (3, 4), 1, TECHNIQUE),
    ("co_interior", "Find co-interior angles on parallel lines",
     "G3", (3, 4), 1, TECHNIQUE),
    ("parallel_name", "Name corresponding, alternate, co-interior and "
     "vertically opposite angle pairs", "G3", (3, 4), 1, REASONING),
    ("parallel_reason", "Find angles on parallel lines and give conventional "
     "mathematical reasons", "G3", (3, 4), 2, REASONING),
    ("parallel_limit", "Identify when parallel-line rules do or do not apply",
     "G3", (3, 4), 2, REASONING),
    ("multi_transversal", "Separate angle families across two distinct "
     "transversals", "G3", (3, 4), 2, REASONING),
    ("prove_parallel", "Use angle relationships to decide whether two lines "
     "are parallel", "G3", (3, 5), 2, REASONING),
    ("parallel_equation", "Write a linear equation from angles on parallel "
     "lines", ("G3", "A17"), (3, 5), 1, TECHNIQUE),
    ("parallel_solve", "Form and solve a linear equation from angles on "
     "parallel lines", ("G3", "A17"), (4, 5), 3, TECHNIQUE),
    ("parallel_shape", "Use parallel-line angle facts inside parallelograms "
     "and trapezia", "G3", (3, 5), 2, APPLIED),
    ("parallel_explore", "Deduce all possible angles across multi-line "
     "parallel figures", "G3", (4, 5), 3, APPLIED),
    ("parallel_review", "Solve mixed parallel-line angle problems with "
     "reasons", ("G3", "A17"), (4, 5), 3, APPLIED),
    ("tri_sum", "Explore the 180° angle sum of a triangle",
     "G3", (2, 3), 1, TECHNIQUE),
    ("tri_reason", "Explain triangle angle properties and impossible cases",
     "G3", (2, 4), 2, REASONING),
    ("tri_proof", "Prove the triangle angle sum using a parallel line through "
     "the apex", "G3", (3, 4), 2, REASONING),
    ("tri_find", "Find the third interior angle of a triangle",
     "G3", (2, 3), 1, TECHNIQUE),
    ("tri_right", "Find the missing acute angle in a right-angled triangle",
     "G3", (2, 3), 1, TECHNIQUE),
    ("tri_reflect", "Build an isosceles triangle by reflecting a right "
     "triangle", "G4", (2, 3), 1, REASONING),
    ("tri_symmetry", "Recover equal base angles from an isosceles triangle's "
     "line of symmetry", "G4", (3, 4), 2, REASONING),
    ("iso_base", "Find the apex angle of an isosceles triangle from a base "
     "angle", "G3", (3, 4), 1, TECHNIQUE),
    ("iso_apex", "Find the base angles of an isosceles triangle from the "
     "apex angle", "G3", (3, 4), 1, TECHNIQUE),
    ("iso_mixed", "Identify equal angles and sides in rotated isosceles "
     "triangles", "G3", (3, 4), 2, REASONING),
    ("tri_special", "Find angles in equilateral and isosceles right triangles",
     "G3", (3, 4), 1, TECHNIQUE),
    ("ext_pair", "Find an exterior angle from its adjacent interior angle",
     "G3", (2, 3), 1, TECHNIQUE),
    ("ext_discover", "Relate an exterior angle to the two remote interior "
     "angles", "G3", (3, 4), 1, TECHNIQUE),
    ("ext_proof", "Prove that an exterior angle equals the sum of the two "
     "remote interior angles", "G3", (4, 5), 2, REASONING),
    ("ext_apply", "Apply the exterior-angle property of a triangle",
     "G3", (3, 4), 2, TECHNIQUE),
    ("quad_sum", "Derive and use the 360° angle sum of a quadrilateral",
     "G3", (3, 4), 1, TECHNIQUE),
    ("quad_special", "Find angles in parallelograms, trapezia, kites and "
     "rhombuses", "G4", (3, 5), 2, APPLIED),
    ("tri_algebra", "Form and solve a linear equation from triangle angles",
     ("G3", "A17"), (4, 5), 3, TECHNIQUE),
    ("quad_algebra", "Form and solve a linear equation from quadrilateral "
     "angles", ("G3", "A17"), (4, 5), 3, TECHNIQUE),
    ("tri_explore", "Deduce all possible angles in triangles and rectangles",
     "G3", (4, 5), 3, APPLIED),
    ("tri_review", "Solve mixed triangle and exterior-angle problems "
     "including ambiguous cases", ("G3", "A17"), (4, 5), 3, APPLIED),
    ("poly_slice", "Count triangles formed by diagonals from one vertex of a "
     "polygon", "G3", (2, 3), 1, TECHNIQUE),
    ("poly_sum", "Calculate the interior angle sum of a polygon from its "
     "triangulation", "G3", (3, 4), 1, TECHNIQUE),
    ("poly_formula", "Generalise the interior angle sum formula 180(n - 2)",
     "G3", (3, 4), 2, REASONING),
    ("poly_reason", "Explain polygon angle totals, regularity and limits",
     "G3", (3, 5), 2, REASONING),
    ("poly_irregular", "Find a missing interior angle in an irregular polygon",
     "G3", (3, 4), 2, TECHNIQUE),
    ("poly_ext_pair", "Convert between an interior angle and its adjacent "
     "exterior angle", "G3", (2, 3), 1, TECHNIQUE),
    ("poly_walk", "Establish that exterior turns around a convex polygon sum "
     "to 360°", "G3", (3, 4), 1, REASONING),
    ("poly_ext_sum", "Find a missing exterior angle in an irregular convex "
     "polygon", "G3", (3, 4), 2, TECHNIQUE),
    ("poly_reg_ext", "Find the exterior angle of a regular polygon using "
     "360° ÷ n", "G3", (3, 4), 1, TECHNIQUE),
    ("poly_reg_int", "Find the interior angle of a regular polygon via its "
     "exterior angle", "G3", (3, 4), 2, TECHNIQUE),
    ("poly_sides_ext", "Find the number of sides of a regular polygon from "
     "its exterior angle", "G3", (3, 4), 1, TECHNIQUE),
    ("poly_sides_int", "Find the number of sides of a regular polygon from "
     "its interior angle", "G3", (4, 5), 2, TECHNIQUE),
    ("poly_reg_mixed", "Solve mixed regular-polygon angle and side-count "
     "problems", "G3", (4, 5), 2, TECHNIQUE),
    ("poly_exist", "Test whether a regular polygon with a given angle can "
     "exist", "G3", (4, 5), 2, REASONING),
    ("poly_sides_sum", "Find the number of sides of a polygon from its "
     "interior angle sum", "G3", (4, 5), 2, TECHNIQUE),
    ("poly_algebra", "Form and solve an equation linking interior and "
     "exterior angles", ("G3", "A17"), (4, 5), 3, TECHNIQUE),
    ("poly_fit", "Calculate angles where regular polygons meet at a vertex",
     "G3", (4, 5), 3, APPLIED),
    ("poly_explore", "Deduce what is fixed and what is undetermined in "
     "regular and irregular polygons", "G3", (4, 5), 3, APPLIED),
    ("poly_challenge", "Generalise scaling, tessellations and prove 180(n-2) "
     "from exterior angles", ("G3", "A6"), (5, 6), 3, APPLIED),
    ("poly_gap", "Find an angle in the gap between two regular polygons",
     "G3", (5, 6), 4, APPLIED),
    ("poly_between", "Use parallel sides inside a polygon", "G3", (5, 6), 3,
     APPLIED),
    ("poly_hidden", "Find a hidden regular polygon from one small angle",
     "G3", (6, 7), 5, APPLIED),
    ("poly_extended", "Find a regular polygon from its extended sides", "G3",
     (6, 7), 4, APPLIED),
    ("connect_explore", "Find every angle a connected diagram allows",
     "G3", (3, 4), 3, APPLIED),
    ("connect_enough", "Decide whether the information given fixes an angle",
     "G3", (4, 5), 2, REASONING),
    ("connect_fact", "Name the extra fact that would fix an angle",
     "G3", (4, 5), 2, REASONING),
    ("connect_nested", "Use a line parallel to one side of a triangle",
     "G3", (3, 4), 2, TECHNIQUE),
    ("connect_apex", "Combine a triangle with a parallel line through a "
     "vertex", "G3", (3, 4), 2, TECHNIQUE),
    ("connect_between", "Find angles in a triangle between parallel lines",
     "G3", (4, 5), 3, APPLIED),
    ("connect_cross", "Link two triangles formed by crossing lines between "
     "parallels", "G3", (4, 5), 3, APPLIED),
    ("connect_equal", "Combine parallel lines with isosceles triangles",
     "G3", (4, 5), 3, APPLIED),
    ("connect_route", "Add a parallel line to find an angle",
     "G3", (4, 5), 3, APPLIED),
    ("connect_shared", "Link two triangles that share a straight line",
     "G3", (4, 5), 2, APPLIED),
    ("connect_polygon", "Find angles made by a diagonal of a regular polygon",
     "G3", (4, 5), 2, APPLIED),
    ("connect_diagonal", "Find angles made by the diagonals of a rectangle",
     "G4", (4, 5), 2, APPLIED),
    ("connect_reverse", "Work back from an exterior angle or a polygon angle",
     "G3", (4, 5), 3, APPLIED),
    ("connect_proof", "Prove a general angle fact",
     "G3", (4, 5), 3, REASONING),
    ("connect_challenge", "Solve unfamiliar regular polygon angle problems",
     "G3", (5, 6), 3, REASONING),
)


def build(bank):
    skill = bank.skill(
        "geometry.angles",
        "Angle facts and reasoning",
        "Geometry",
        "Angles",
        (),
    )
    for key, title, spec, grade, marks, objective in FORMS:
        bank.form(skill, key, title, spec, grade, marks,
                  calc=NON_CALC, ao=objective, model="angle_rays",
                  state="implemented")
    return bank