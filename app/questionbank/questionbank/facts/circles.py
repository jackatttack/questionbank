"""Facts cards for the Circle theorems family.

Role: content · Part of: questionbank/facts · Pure

What each part of a card means: cards.py. How to write one:
docs/FACTS_CARDS.txt. For a theorem, the sentence is the reason to write in
an exam.
"""

from .cards import card, fact, group, row, rules, table


CENTRE = fact(
    "The Star Trek theorem", "angle A O B = {2 times angle A C B}",
    "The angle at the centre is {twice} the angle at the circumference.",
    picture="star_trek")
SEMICIRCLE = fact(
    "Angle in a semicircle", "angle A C B = {90 degree}",
    "The angle in a semicircle is {a right angle}.",
    picture="in_a_semicircle")
SEGMENT = fact(
    "Same segment", "angle A C B = {angle A D B}",
    "Angles in the same segment are {equal}.", picture="same_segment")
CYCLIC = fact(
    "Cyclic quadrilateral", "a + c = {180 degree}",
    "Opposite angles of a cyclic quadrilateral {add up to 180°}.",
    picture="cyclic")
RADII = fact(
    "Two radii", "O A = {O B}", "Two radii make {an isosceles} triangle.",
    picture="two_radii")
HALF_CHORD = fact(
    "Halving a chord", "A M = {M B}",
    "The perpendicular from the centre {bisects} the chord.",
    picture="half_chord")
CONTACT = fact(
    "Tangent and radius", "angle O A T = {90 degree}",
    "A tangent is at {right angles} to the radius at the point of contact.",
    picture="tangent_radius")
EQUAL_TANGENTS = fact(
    "Two tangents", "P A = {P B}",
    "Tangents from the same point are {equal} in length.",
    picture="equal_tangents")
ALTERNATE = fact(
    "Alternate segment", "angle T A B = {angle A C B}",
    "The angle between a tangent and a chord equals the angle in the "
    "{alternate segment}.", picture="alternate_segment")


THEOREMS = card(
    "circle.theorems",
    rules("The four angle theorems", CENTRE, SEMICIRCLE, SEGMENT, CYCLIC,
          across=2),
    group("Three more facts", RADII, HALF_CHORD,
          fact("Exterior angle", "angle C B E = {angle A D C}",
               "The exterior angle of a cyclic quadrilateral equals the "
               "{opposite interior angle}.", picture="cyclic_exterior")),
    table("Which theorem? Follow the arms of the angle to the chord",
          ("What you can see", "Think of"),
          row("An angle at O and an angle on the circle", "{centre} is twice "
              "circumference"),
          row("A diameter", "a {right angle} on the circle"),
          row("Two angles on the same side of one chord",
              "{same segment}: equal"),
          row("Four points on the circle, joined in order",
              "{cyclic quadrilateral}: opposite angles, 180°")))


TANGENTS = card(
    "circle.tangents",
    rules("The three theorems", CONTACT, EQUAL_TANGENTS, ALTERNATE),
    group("Two tangents from P",
          fact("Cut in half", "angle A P O = {angle B P O}",
               "OP {bisects} the angle between the tangents.",
               picture="tangent_halves", cue="Draw {OP}"),
          fact("At the centre", "angle A P B + angle A O B = {180 degree}",
               "PAOB already has {two right angles}.", picture="tangent_kite",
               cue="Draw {both radii}", check="360-2*90 ~ 180")),
    group("Finding the alternate segment",
          fact("Follow the chord", "angle U A C = {angle A B C}",
               "The angle y is between the tangent and {the chord AC}. Its "
               "partner is {across} that chord, at B. It works on both sides "
               "of the tangent.",
               picture="alternate_other")),
    table("If you are stuck",
          ("What you can see", "What to do"),
          row("A tangent and the centre O",
              "draw the {radius} to the point of contact"),
          row("Two tangents from one point",
              "look for an {isosceles} triangle PAB"),
          row("A tangent and a triangle in the circle",
              "try the {alternate segment} theorem")))


def seen(name, theorem):
    """A theorem under the sign that tells you to use it."""
    return theorem._replace(name=name)


CONNECTED = card(
    "circle.connected",
    rules("When you see this, use that",
          seen("The centre", CENTRE), seen("A diameter", SEMICIRCLE),
          seen("Two angles on one chord", SEGMENT),
          seen("Four points joined", CYCLIC), seen("A tangent", CONTACT),
          seen("A tangent and a chord", ALTERNATE)),
    group("Draw what is missing",
          fact("A radius", "y = {180 degree - 2 x}",
               "Join O to a point. Two radii make {an isosceles} triangle.",
               picture="radii_first", check="180-x-x ~ 180-2*x"),
          fact("Both radii to two tangents",
               "angle A P B + angle A O B = {180 degree}",
               "Each radius meets its tangent at {90°}.",
               picture="tangent_kite", check="360-2*90 ~ 180")),
    table("Before you finish",
          ("", ""),
          row("Reasons", "write {a reason} beside every angle"),
          row("Algebra", "use one theorem to make {an equation}, then solve "
              "it"),
          row("The picture", "it is {not to scale}: never use how an angle "
              "looks")))


CARDS = (THEOREMS, TANGENTS, CONNECTED)
