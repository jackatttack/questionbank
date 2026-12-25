"""Polygon Angles: teaching plan (v2).

Role: plan · Part of: questionbank/angles · Pure

Built to docs/ANGLES_POLYGONS.txt (18 stages authored 18 Dec; visual
reference in worksheet_studio/angles_gallery_lab.py). Slices convex polygons
to establish 180(n - 2), then prioritises the exterior angle 360/n as the
computational tool for regular polygons, existence checks, algebra and
fitting polygons together.
"""

TOPIC = "Angles"
KEY = "angles.polygons"
VERSION = 2

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Counting triangles",
     "angles.poly_slice angles.poly_slice angles.poly_slice angles.poly_slice",
     "Draw diagonals from one vertex to split each polygon into triangles."),
    ("Finding the interior sum",
     "angles.poly_sum angles.poly_sum angles.poly_sum angles.poly_sum",
     "Multiply the number of triangles by 180° to find the interior angle "
     "sum."),
    ("Generalising",
     "angles.poly_formula angles.poly_formula angles.poly_reason "
     "angles.poly_formula",
     "Connect the number of sides n to the number of triangles and total "
     "interior angle sum."),
    ("Irregular polygons",
     "angles.poly_irregular angles.poly_irregular angles.poly_irregular "
     "angles.poly_reason",
     "Use the interior angle sum to find each missing angle in an irregular "
     "polygon."),
    ("What is an exterior angle?",
     "angles.poly_ext_pair angles.poly_ext_pair angles.poly_ext_pair "
     "angles.poly_ext_pair",
     "An exterior angle is the turn made when you continue one side straight "
     "on onto the next."),
    ("Walking around the boundary",
     "angles.poly_walk angles.poly_walk angles.poly_walk angles.poly_reason",
     "Walk once around each convex polygon in order, turning at every "
     "vertex."),
    ("Exterior angles of irregular polygons",
     "angles.poly_ext_sum angles.poly_ext_sum angles.poly_ext_sum "
     "angles.poly_reason",
     "The exterior angles of any convex polygon total 360°."),
    ("Sharing the full turn",
     "angles.poly_reg_ext angles.poly_reg_ext angles.poly_reg_ext "
     "angles.poly_reg_ext",
     "In a regular polygon all exterior angles are equal: e = 360° ÷ n."),
    ("Finding an interior angle",
     "angles.poly_reg_int angles.poly_reg_int angles.poly_reg_int "
     "angles.poly_reg_int",
     "Find the exterior angle first, then subtract from 180° to get the "
     "interior angle."),
    ("Finding the number of sides",
     "angles.poly_sides_ext angles.poly_sides_ext angles.poly_sides_ext "
     "angles.poly_sides_ext",
     "Each regular polygon has equal exterior angles totalling 360°: "
     "n = 360° ÷ e."),
    ("Reversing the journey",
     "angles.poly_sides_int angles.poly_sides_int angles.poly_sides_int "
     "angles.poly_sides_int",
     "Find the exterior angle from the interior angle first, then divide "
     "360° by it."),
    ("Independent calculations",
     "angles.poly_reg_mixed angles.poly_reg_mixed angles.poly_reg_mixed "
     "angles.poly_reg_mixed",
     "Choose whether to find the exterior angle, interior angle, or number "
     "of sides."),
    ("Can this polygon exist?",
     "angles.poly_exist angles.poly_exist angles.poly_exist angles.poly_exist",
     "A regular polygon must have a whole number of sides (at least 3). "
     "Decide whether each polygon can exist."),
    ("Returning to the interior sum",
     "angles.poly_sides_sum angles.poly_sides_sum angles.poly_sides_sum "
     "angles.poly_reason",
     "Use the total interior angle sum 180(n − 2) to find the number of "
     "sides."),
    ("Algebraic relationships",
     "angles.poly_algebra angles.poly_algebra angles.poly_algebra "
     "angles.poly_algebra",
     "Write an equation connecting interior and exterior angles, solve for "
     "the exterior angle, and find n."),
    ("Fitting polygons together",
     "angles.poly_fit angles.poly_fit angles.poly_fit angles.poly_fit",
     "Regular polygons meet edge-to-edge around a point without overlapping."),
    ("What can we find?",
     "angles.poly_explore angles.poly_explore angles.poly_explore "
     "angles.poly_reason",
     "Establish everything you can from the information given, and note what "
     "does not follow."),
    ("Challenge and generalisation",
     "angles.poly_challenge angles.poly_challenge angles.poly_challenge "
     "angles.poly_challenge",
     "Test general claims, justify regular tessellations, and prove the "
     "interior-sum formula."),
    ("Polygons in harder diagrams",
     "angles.poly_gap angles.poly_between angles.poly_hidden "
     "angles.poly_extended",
     "Mark every angle you know on the diagram first."),
)


def form_id(code):
    return "geometry." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Polygons stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Polygons position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]