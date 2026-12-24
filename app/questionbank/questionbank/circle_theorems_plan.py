"""Circle Theorems: teaching plan (v1).

Role: plan · Part of: questionbank/circle_theorems · Pure

Built to docs/CIRCLE_THEOREMS.txt (28 stages, 112 questions). Teaching
starts with reading a circle, then finds the Star Trek theorem from equal
radii and reaches the other theorems from it.
"""

TOPIC = "Circle theorems"
KEY = "circle.theorems"
VERSION = 1
PLANNED_STAGES = 28

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Reading the circle
    ("Chords, diameters and radii",
     "circle_parts circle_reason circle_reason circle_reason",
     "O is the centre of the circle. Use the diagram for every question."),
    ("Two ways around the circle",
     "circle_arcs circle_arcs circle_draw circle_draw",
     "Two points split a circle into two arcs. The minor arc is the shorter "
     "one and the major arc is the longer one. A third letter shows which "
     "way round you mean."),
    ("Which chord does the angle stand on?",
     "circle_chord circle_chord circle_chord circle_error",
     "Start at the marked angle and follow each arm to the circle. The chord "
     "joining those two points is the one the angle stands on."),
    ("Which arc does the angle stand on?",
     "circle_stands circle_stands circle_draw circle_error",
     "An angle stands on the arc between the ends of its arms. This arc does "
     "not pass through the angle's own vertex. Use three letters to name an "
     "arc."),
    # B. Discovering Star Trek
    ("A triangle hiding in the circle",
     "circle_equal_radii circle_isosceles circle_isosceles circle_isosceles",
     "O is the centre of each circle. Give a reason for each step."),
    ("What happens when we extend a radius?",
     "circle_exterior circle_exterior circle_exterior circle_proof",
     "O is the centre of each circle and COD is a straight line. Give a "
     "reason for each step."),
    ("Putting the two halves together",
     "circle_discover circle_discover circle_discover circle_proof",
     "O is the centre of each circle and COD is a straight line. The small "
     "marks show equal lengths. Give a reason for each step."),
    # C. Using Star Trek
    ("From the circumference to the centre",
     "circle_centre circle_centre circle_centre circle_centre",
     "The Star Trek theorem: the angle at the centre is twice the angle at "
     "the circumference standing on the same arc. O is the centre of each "
     "circle."),
    ("From the centre to the circumference",
     "circle_centre circle_centre circle_centre circle_centre",
     "O is the centre of each circle. The angle at the centre is twice the "
     "angle at the circumference standing on the same arc."),
    ("Spot the relationship",
     "circle_centre circle_centre circle_claim circle_claim",
     "O is the centre of each circle. Look carefully at which angle you "
     "have been given."),
    # D. The other angle at the centre
    ("Can the centre angle be reflex?",
     "circle_reflex circle_reflex circle_reflex circle_reflex",
     "O is the centre of each circle. A reflex angle is bigger than 180°. "
     "The Star Trek theorem still works."),
    ("Which central angle do we need?",
     "circle_other_centre circle_other_centre circle_other_centre "
     "circle_claim",
     "O is the centre of each circle. Give a reason for each step."),
    # E. The angle in a semicircle
    ("What happens when the chord becomes a diameter?",
     "circle_diameter circle_semicircle circle_moving circle_moving",
     "O is the centre of each circle and AOB is a straight line."),
    ("Finding angles in a semicircle",
     "circle_semicircle circle_semicircle circle_semicircle "
     "circle_semicircle",
     "The angle in a semicircle is a right angle. AB is a diameter of each "
     "circle and O is the centre. Give a reason for each step."),
    ("Does it have to be a right angle?",
     "circle_condition circle_condition circle_centre circle_condition",
     "Use only what you are told. Do not rely on how the diagram looks."),
    # F. Angles in the same segment
    ("Looking at the same arc",
     "circle_centre circle_centre circle_same_reason circle_segment",
     "A, B, C and D are points on the circle. Where O is shown, it is the "
     "centre."),
    ("Recognising matching angles",
     "circle_segment circle_segment circle_segment circle_segment",
     "Angles in the same segment are equal, because they stand on the same "
     "arc. Give this reason with each answer."),
    ("Seeing what is equal",
     "circle_segment_name circle_segment_name circle_segment circle_claim",
     "Follow the arms of each angle to find the chord it stands on."),
    # G. Cyclic quadrilaterals
    ("What happens on the other side?",
     "circle_segment circle_condition circle_other_centre "
     "circle_opposite_why",
     "A, B, C and D are points on the circle. D starts on the same side of "
     "AB as C, then moves."),
    ("Opposite angles",
     "circle_opposite circle_opposite circle_opposite circle_opposite",
     "A cyclic quadrilateral has all four corners on a circle. Its opposite "
     "angles add up to 180°."),
    ("Which angles are opposite?",
     "circle_opposite_name circle_claim circle_opposite circle_condition",
     "Check that you have the right pair of angles, and that the theorem "
     "can be used."),
    ("An exterior angle",
     "circle_exterior_quad circle_opposite circle_exterior_why "
     "circle_exterior_quad",
     "ABCD is a cyclic quadrilateral and ABE is a straight line. Give a "
     "reason for each step."),
    # H. Returning to equal radii
    ("Cutting a chord in half",
     "circle_equal_radii circle_chord_why circle_chord_half "
     "circle_chord_half",
     "O is the centre of each circle. OM is at right angles to the chord "
     "AB. The diagrams are not drawn to actual size."),
    ("Using the perpendicular bisector",
     "circle_chord_length circle_chord_length circle_chord_length "
     "circle_chord_why",
     "O is the centre of each circle and M is on the chord AB. The diagrams "
     "are not drawn to actual size."),
    # I. Recognition and exploration
    ("Which relationship can you see?",
     "circle_recognise circle_recognise circle_recognise circle_recognise",
     "A, B, C and D are points on the circle. You do not need to calculate "
     "anything."),
    ("What can we find?",
     "circle_explore circle_explore circle_explore_all circle_routes",
     "AB is a diameter and O is the centre. Use the same diagram for every "
     "question."),
    # J. Independent reasoning
    ("Finding the missing angle",
     "circle_chain circle_chain circle_chain circle_chain",
     "Where O is shown, it is the centre. Give a reason for each step."),
    ("Explain your reasoning",
     "circle_algebra circle_algebra circle_chain circle_two_reasons",
     "Where O is shown, it is the centre. Give a reason for each step."),
)


def form_id(code):
    return "geometry.circles." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Circle Theorems stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Circle Theorems position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
