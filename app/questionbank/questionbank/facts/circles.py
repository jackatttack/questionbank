"""Facts cards for the circle ladders.

Role: content · Part of: questionbank/facts · Pure

The sentence under each theorem is the wording to give as a reason.
"""

from .cards import big, card, fact, group


STAR_TREK = big(
    "The Star Trek theorem", "angle A O B = {2 times angle A C B}",
    "The angle at the centre is {twice} the angle at the circumference.",
    picture="star_trek")
SEMICIRCLE = fact(
    "Angle in a semicircle", "angle A C B = {90 degree}",
    "The angle in a semicircle is {a right angle}.",
    picture="in_a_semicircle", cue="Make angle AOB {180°}")
SEGMENT = fact(
    "Same segment", "angle A C B = {angle A D B}",
    "Angles in the same segment are {equal}.",
    picture="same_segment", cue="Move C along {the same arc}")
CYCLIC = fact(
    "Cyclic quadrilateral", "a + c = {180 degree}",
    "Opposite angles of a cyclic quadrilateral {add up to 180°}.",
    picture="cyclic", cue="Put D on {the other arc}")
RADII = fact(
    "Two radii", "O A = {O B}", "Two radii make {an isosceles} triangle.",
    picture="two_radii")
ALTERNATE = fact(
    "Alternate segment", "angle T A B = {angle A C B}",
    "The angle between a tangent and a chord equals the angle in the "
    "{alternate segment}.", picture="alternate_segment")
CONTACT = fact(
    "Tangent and radius", "angle O A T = {90 degree}",
    "A tangent is at {right angles} to the radius at the point of contact.",
    picture="tangent_radius")


THEOREMS = card(
    "circle.theorems", STAR_TREK,
    group("Three theorems come from it", SEMICIRCLE, SEGMENT, CYCLIC),
    group("Also worth knowing", RADII,
          fact("Halving a chord", "A M = {M B}",
               "The perpendicular from the centre {bisects} the chord.",
               picture="half_chord"),
          fact("Exterior angle", "angle C B E = {angle A D C}",
               "The exterior angle of a cyclic quadrilateral equals the "
               "{opposite interior angle}.", picture="cyclic_exterior")))


TANGENTS = card(
    "circle.tangents", CONTACT,
    group("Two tangents from one point",
          fact("Equal lengths", "P A = {P B}",
               "Tangents from the same point are {equal} in length.",
               picture="equal_tangents"),
          fact("Cut in half", "angle A P O = {angle B P O}",
               "OP {bisects} the angle between the tangents.",
               picture="tangent_halves", cue="Draw {OP}"),
          fact("At the centre", "angle A P B + angle A O B = {180 degree}",
               "PAOB has {two right angles}.", picture="tangent_kite",
               cue="Draw {both radii}", check="360-2*90 ~ 180")),
    group("A tangent and a chord", ALTERNATE,
          fact("The other side", "angle U A C = {angle A B C}",
               "Follow the {chord AC} to the angle across the circle.",
               picture="alternate_other")))


CONNECTED = card(
    "circle.connected",
    big("Start with the radii", "angle A O B = {180 degree - 2 x}",
        "Draw any {missing radius}. Two radii make {an isosceles} triangle, "
        "and that gives the next angle.", picture="radii_first",
        check="180-x-x ~ 180-2*x"),
    group("What does the diagram have?",
          fact("The centre", "angle A O B = {2 times angle A C B}",
               STAR_TREK.say, picture="star_trek"),
          fact("A diameter", SEMICIRCLE.maths, SEMICIRCLE.say,
               picture="in_a_semicircle"),
          fact("Two angles on one chord", SEGMENT.maths, SEGMENT.say,
               picture="same_segment")),
    group("What else?",
          fact("Four points", CYCLIC.maths, CYCLIC.say, picture="cyclic"),
          CONTACT, ALTERNATE))


CARDS = (THEOREMS, TANGENTS, CONNECTED)