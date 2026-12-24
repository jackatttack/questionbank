"""Curriculum classifications for the circle ladders.

Role: settings · Part of: questionbank/circle_theorems · Pure

G9 covers the parts of a circle. G10 covers the circle theorems and the
reading of chords and arcs that they depend on.
"""

from .catalogue import (
    TECHNIQUE, REASONING, APPLIED, NON_CALC, BOTH, HIGHER, names,
)


# (key, title, specification, grades, marks, objective)
FORMS = (
    ("circle_parts", "Identify radii, chords and diameters on a diagram",
     "G9", (2, 4), 1, TECHNIQUE),
    ("circle_reason", "Explain how chords, diameters and radii are related",
     "G9", (3, 4), 2, REASONING),
    ("circle_arcs", "Name a minor or major arc using three letters",
     "G9", (3, 4), 1, TECHNIQUE),
    ("circle_draw", "Mark a described arc on a circle",
     "G9", (3, 4), 1, TECHNIQUE),
    ("circle_chord", "Identify the chord that an angle stands on",
     "G10", (4, 6), 1, TECHNIQUE),
    ("circle_stands", "Identify the arc that an angle stands on",
     "G10", (4, 6), 1, TECHNIQUE),
    ("circle_error", "Correct a mistake about the chord or arc an angle "
     "stands on", "G10", (5, 6), 2, REASONING),
    ("circle_equal_radii", "Explain why two radii make an isosceles triangle",
     "G10", (4, 5), 1, REASONING),
    ("circle_isosceles", "Find angles in a triangle made by two radii",
     "G10", (4, 5), 2, TECHNIQUE),
    ("circle_exterior", "Use equal radii to find the angle made by extending "
     "a radius", "G10", (4, 6), 2, TECHNIQUE),
    ("circle_discover", "Combine two isosceles triangles at the centre",
     "G10", (5, 6), 2, TECHNIQUE),
    ("circle_proof", "Explain why the angle at the centre is twice the angle "
     "at the circumference", "G10", (6, 8), 3, REASONING),
    ("circle_centre", "Use the angle at the centre theorem",
     "G10", (5, 6), 2, TECHNIQUE),
    ("circle_claim", "Decide whether an angle at the centre argument is "
     "correct", "G10", (5, 7), 2, REASONING),
    ("circle_reflex", "Use the angle at the centre theorem with a reflex "
     "angle", "G10", (5, 7), 2, TECHNIQUE),
    ("circle_other_centre", "Choose between the two angles at the centre",
     "G10", (6, 7), 3, REASONING),
    ("circle_diameter", "Recognise the straight angle at the centre of a "
     "diameter", "G10", (4, 5), 1, REASONING),
    ("circle_semicircle", "Use the angle in a semicircle theorem",
     "G10", (4, 6), 2, TECHNIQUE),
    ("circle_moving", "Explain why the angle in a semicircle never changes",
     "G10", (5, 7), 2, REASONING),
    ("circle_condition", "Decide whether a circle theorem can be used",
     "G10", (5, 7), 2, REASONING),
    ("circle_same_reason", "Explain why angles on the same arc are equal",
     "G10", (6, 8), 2, REASONING),
    ("circle_segment", "Use the angles in the same segment theorem",
     "G10", (5, 6), 2, TECHNIQUE),
    ("circle_segment_name", "Identify equal angles standing on the same "
     "chord", "G10", (5, 6), 1, TECHNIQUE),
    ("circle_opposite_why", "Explain why angles in opposite segments total "
     "180°", "G10", (6, 8), 3, REASONING),
    ("circle_opposite", "Use opposite angles in a cyclic quadrilateral",
     "G10", (5, 6), 2, TECHNIQUE),
    ("circle_opposite_name", "Identify opposite angles in a cyclic "
     "quadrilateral", "G10", (4, 5), 1, TECHNIQUE),
    ("circle_exterior_quad", "Use the exterior angle of a cyclic "
     "quadrilateral", "G10", (5, 7), 2, TECHNIQUE),
    ("circle_exterior_why", "Explain why an exterior angle equals the "
     "opposite interior angle", "G10", (6, 8), 2, REASONING),
    ("circle_chord_why", "Explain the perpendicular bisector of a chord",
     "G10", (6, 8), 3, REASONING),
    ("circle_chord_half", "Use the perpendicular from the centre to a chord",
     "G10", (5, 6), 1, TECHNIQUE),
    ("circle_chord_length", "Combine the perpendicular to a chord with "
     "Pythagoras", ("G10", "G20"), (6, 7), 3, APPLIED),
    ("circle_recognise", "Recognise which circle theorem applies",
     "G10", (5, 7), 2, REASONING),
    ("circle_explore", "Identify right angles and isosceles triangles in a "
     "circle", "G10", (5, 7), 2, REASONING),
    ("circle_explore_all", "Find several angles in a circle with reasons",
     "G10", (6, 7), 3, APPLIED),
    ("circle_routes", "Compare two routes to an angle in a circle",
     "G10", (6, 8), 3, REASONING),
    ("circle_chain", "Combine a circle theorem with another angle fact",
     "G10", (6, 7), 3, APPLIED),
    ("circle_algebra", "Form and solve an equation from a circle theorem",
     ("G10", "A17"), (6, 7), 3, APPLIED),
    ("circle_two_reasons", "Correct an argument and justify it in two ways",
     "G10", (7, 8), 4, REASONING),
)

# Tangent Theorems.
TANGENT_FORMS = (
    ("tangent_contact", "Recognise a tangent, its contact point and a chord",
     "G9", (3, 4), 1, TECHNIQUE),
    ("tangent_decide", "Decide whether a line is a tangent",
     "G9", (3, 5), 2, REASONING),
    ("tangent_right", "Use the right angle between a tangent and a radius",
     "G10", (4, 6), 1, TECHNIQUE),
    ("tangent_draw", "Add a useful radius or line of symmetry to a tangent "
     "diagram", "G10", (4, 6), 1, REASONING),
    ("tangent_chain", "Combine a tangent with an isosceles triangle of radii",
     "G10", (5, 7), 3, APPLIED),
    ("tangent_missing", "Explain how adding a radius makes a problem "
     "solvable", "G10", (6, 7), 3, REASONING),
    ("tangent_halves", "Identify matching sides in two tangent triangles",
     "G10", (5, 6), 2, REASONING),
    ("tangent_why", "Explain why two tangents from a point are equal",
     "G10", (6, 8), 3, REASONING),
    ("tangent_length", "Use equal tangents from a point",
     "G10", (4, 6), 1, TECHNIQUE),
    ("tangent_isosceles", "Find angles between two tangents and a chord",
     "G10", (5, 6), 2, TECHNIQUE),
    ("tangent_pairs", "Tell equal radii from equal tangents",
     "G10", (5, 6), 2, REASONING),
    ("tangent_perimeter", "Find a perimeter using equal radii and tangents",
     "G10", (5, 6), 2, APPLIED),
    ("tangent_algebra", "Form and solve an equation from equal tangents",
     ("G10", "A17"), (6, 7), 3, APPLIED),
    ("tangent_discover", "Find angles using a tangent and a diameter",
     "G10", (6, 7), 2, TECHNIQUE),
    ("tangent_compare", "Explain why a tangent angle equals an angle in the "
     "circle", "G10", (7, 8), 3, REASONING),
    ("tangent_alternate", "Use the alternate segment theorem",
     "G10", (6, 7), 2, TECHNIQUE),
    ("tangent_symbol", "Express tangent and circle angles in terms of t",
     "G10", (7, 8), 2, REASONING),
    ("tangent_follow", "Find the contact point and chord of a tangent angle",
     "G10", (6, 7), 1, TECHNIQUE),
    ("tangent_match", "Name the angle matched by the alternate segment "
     "theorem", "G10", (6, 7), 1, TECHNIQUE),
    ("tangent_applies", "Decide whether the alternate segment theorem "
     "applies", "G10", (6, 8), 2, REASONING),
    ("tangent_condition", "Correct a misuse of the alternate segment "
     "theorem", "G10", (7, 8), 2, REASONING),
    ("tangent_two_angles", "Find angles in both segments from a tangent "
     "angle", "G10", (7, 8), 3, APPLIED),
    ("tangent_other", "Use the alternate segment theorem with the obtuse "
     "tangent angle", "G10", (7, 8), 2, APPLIED),
    ("tangent_triangle", "Combine the alternate segment theorem with a "
     "triangle", "G10", (6, 8), 3, APPLIED),
    ("tangent_explore", "Find angles in a diagram with two tangents",
     "G10", (6, 7), 2, APPLIED),
    ("tangent_routes", "Find one angle in two different ways",
     "G10", (7, 9), 4, REASONING),
)


# Connected Circle Theorems.
CONNECTED_FORMS = (
    ("connected_explore", "Find what you can in a circle diagram",
     "G10", (5, 7), 2, REASONING),
    ("connected_routes", "Find one circle angle in two different ways",
     "G10", (7, 8), 4, REASONING),
    ("connected_first", "Choose a useful first step in a circle problem",
     "G10", (6, 7), 2, REASONING),
    ("connected_compare", "Compare two approaches to a circle problem",
     "G10", (7, 8), 3, REASONING),
    ("connected_radii", "Use equal radii in a connected circle diagram",
     "G10", (5, 7), 2, APPLIED),
    ("connected_draw", "Draw a useful extra line in a circle diagram",
     "G10", (6, 8), 2, REASONING),
    ("connected_hidden", "Use a hidden radius to find an angle",
     "G10", (7, 8), 3, APPLIED),
    ("connected_inside", "Add angles on each side of a radius",
     "G10", (6, 7), 3, APPLIED),
    ("connected_outside", "Subtract overlapping angles at the circumference",
     "G10", (7, 9), 3, APPLIED),
    ("connected_why", "Explain why two angles overlap",
     "G10", (7, 9), 3, REASONING),
    ("connected_parallel", "Combine parallel lines with a circle theorem",
     "G10", (6, 8), 2, APPLIED),
    ("connected_crossing", "Find angles where two chords cross",
     "G10", (6, 8), 3, APPLIED),
    ("connected_shape", "Use a familiar shape hidden in a circle",
     "G10", (7, 9), 3, APPLIED),
    ("connected_hexagon", "Reason about a regular hexagon in a circle",
     "G10", (6, 8), 2, REASONING),
    ("connected_exact", "Find an exact length in a regular hexagon",
     ("G10", "G20"), (7, 9), 3, APPLIED),
    ("connected_alternate", "Combine a tangent with parallel lines",
     "G10", (6, 8), 2, APPLIED),
    ("connected_sides", "Explain why two chords are equal",
     "G10", (7, 8), 2, REASONING),
    ("connected_tangents", "Connect two tangents with angles in the circle",
     "G10", (6, 8), 3, APPLIED),
    ("connected_pythagoras", "Find a right angle in a circle and use "
     "Pythagoras", ("G10", "G20"), (6, 8), 3, APPLIED),
    ("connected_area", "Find the area and sides of a right-angled triangle",
     ("G16", "G20"), (4, 5), 2, TECHNIQUE),
    ("connected_height", "Find a height by using the same area twice",
     ("G10", "G16", "G20"), (7, 9), 4, APPLIED),
    ("connected_equation", "Form and solve an equation from circle angles",
     ("G10", "A17"), (7, 9), 4, APPLIED),
    ("connected_challenge", "Solve a multi-step circle problem",
     ("G10", "G20"), (8, 9), 5, APPLIED),
)

# Question types in the live curriculum. A new ladder's forms join when it
# goes into the Library.
RELEASED = FORMS + TANGENT_FORMS + CONNECTED_FORMS


def build(bank):
    skill = bank.skill(
        "geometry.circles",
        "Circle theorems",
        "Geometry",
        "Circle theorems",
        (),
    )
    for key, title, spec, grade, marks, objective in RELEASED:
        # Circle theorems (G10) are Higher content. Naming the parts of a
        # circle (G9) and areas (G16) are shared.
        tier = HIGHER if "G10" in names(spec) else BOTH
        bank.form(skill, key, title, spec, grade, marks, tier=tier,
                  calc=NON_CALC, ao=objective, model="angle_rays",
                  state="implemented")
    return bank
