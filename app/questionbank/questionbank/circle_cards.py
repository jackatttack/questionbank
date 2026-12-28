"""Circle teaching cards: 13 for theorems, tangents and connected circles.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top, and studio/circle_cards.py and tangent_cards.py
draw every point from them. The angle at the centre has a card already, in
teaching_cards.py. same_chord and across_chord share one drawing, and only D
moves between them. Marks read circle_givens.py.
"""

from .teaching_card import Card, Mark

# ---- Numbers, in degrees and cm ----------------------------------------

SEMICIRCLE = 22                  # 34 is in 159 sets
SEGMENT = 45                     # for both cards. 47 is in 81
CHORD = 20, 21, 29               # from the centre, half of it, and the radius
CONTACT = 44                     # 38 is in Set A
TANGENT = 23                     # cm. 19 is in 126
APEX = 54                        # 66 is in 109
INSIDE = 47
ALTERNATE = 71                   # 53 is in Set A
OTHER_RAY = 66
RADII = 67                       # 58 is in 54
PARALLEL = 47
DIAMETER = 40, 9, 41             # AC, BC and AB


def gives(kind, *numbers):
    return (Mark(((kind,) + numbers,)),)


THEOREMS = (
    Card("diameter_turn", "circle.theorems", "A triangle in a circle",
         "O is the centre. Find x.",
         ("diameter … angle CAB is %d°" % SEMICIRCLE,),
         marks=gives("in a semicircle", SEMICIRCLE)),
    Card("same_chord", "circle.theorems", "Four points",
         "Find x. Give a reason.",
         ("same segment … angle ACB is %d°" % SEGMENT,),
         marks=gives("same segment", SEGMENT)),
    Card("across_chord", "circle.theorems", "Four points",
         "Find x. Give a reason.",
         ("opposite sides … angle ACB is %d°" % SEGMENT,),
         marks=gives("opposite", SEGMENT),
         near=(("opposite", 180 - SEGMENT),)),
    Card("split_chord", "circle.theorems", "A chord",
         "O is the centre. Lengths are in cm.\nFind the length of AB.",
         ("radius is %d cm … %d cm from the centre" % (CHORD[2], CHORD[0]),),
         marks=gives("chord", *CHORD)),
)

TANGENTS = (
    Card("touch", "circle.tangents", "A tangent",
         "UT touches the circle at A.\nO is the centre. Find x.",
         ("angle OAB is %d°" % CONTACT,),
         marks=gives("tangent and chord", CONTACT)),
    Card("two_tangents", "circle.tangents", "Two tangents",
         "PA and PB touch the circle at A and B.\nFind the length of PB.",
         ("PA = %d cm. Find the length of PB" % TANGENT,),
         marks=gives("tangent length", TANGENT)),
    Card("tangent_base", "circle.tangents", "Two tangents",
         "PA and PB are tangents. Find x.",
         ("angle APB is %d°" % APEX,), marks=gives("two tangents", APEX)),
    Card("choose_vertex", "circle.tangents", "Two triangles",
         "UT is a tangent at A. Which angle must be\n%d°, ACB or AXB? Why?"
         % INSIDE,
         ("Which angle must be %d°, ACB or AXB" % INSIDE,),
         marks=gives("inside point", INSIDE)),
    Card("follow_ab", "circle.tangents", "A tangent and a triangle",
         "UT is a tangent at A. Find x.\nGive a reason.",
         ("angle TAB is %d°. Find angle ACB" % ALTERNATE,),
         marks=gives("alternate", ALTERNATE)),
    Card("other_ray", "circle.tangents", "Another triangle",
         "UT is a tangent at A. Find x.",
         ("angle TAB = %d°. Find angle AEB" % OTHER_RAY,),
         marks=gives("other ray", OTHER_RAY),
         near=(("alternate", 180 - OTHER_RAY),)),
)

CONNECTED_CIRCLES = (
    Card("radii_chain", "circle.connected", "A circle problem",
         "O is the centre. Find x.\nGive a reason for each step.",
         ("angle ACB is %d°. Find angle OAB" % RADII,),
         marks=gives("double, then radii", RADII)),
    Card("two_alternates", "circle.connected", "A circle problem",
         "UT is a tangent at A, and it is parallel to CB.\n"
         "Find x. Give a reason for each step.",
         ("parallel … angle TAB is %d°" % PARALLEL,),
         marks=gives("parallel tangent", PARALLEL)),
    Card("hidden_diameter", "circle.connected", "A missing length",
         "AB is a diameter, but it has not been drawn.\n"
         "O is the centre. Find the radius.",
         ("AC = %d cm and BC = %d cm" % DIAMETER[:2],
          "AC = %d cm and BC = %d cm" % DIAMETER[1::-1]),
         marks=gives("on a diameter", *sorted(DIAMETER))),
)

CIRCLES = THEOREMS + TANGENTS + CONNECTED_CIRCLES
