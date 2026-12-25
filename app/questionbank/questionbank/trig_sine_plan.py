"""Sine rule: teaching plan (v2).

Role: plan · Part of: questionbank/trigonometry · Pure

Built to docs/TRIG_SINE_RULE.txt, whose STATUS says how its stages map to
these. Stage 17, two triangles that cross, is new.
"""

TOPIC = "Trigonometry"
KEY = "trigonometry.sine"
VERSION = 2
PREFIX = "geometry.trig_sine."

CM = "All lengths are in centimetres."
ONE_PLACE = CM + " Give answers to 1 decimal place."

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Opposite pairs", "opposite opposite letters error",
     "A side and an angle are opposite when the side does not touch the "
     "angle."),
    ("Looking for a complete pair", "complete complete complete complete",
     CM + " A pair is complete when you know the side and the angle opposite "
     "it."),
    ("Why the sine rule works", "why why why why",
     "CD is a height of the triangle. It is perpendicular to AB."),
    ("Which letters belong where?", "formula formula formula error",
     "The sine rule: a/sin(A) = b/sin(B) = c/sin(C). You can also turn every "
     "fraction upside down."),
    ("Putting the unknown on top", "equation equation equation reason",
     CM + " Do not work out x."),
    ("Making x the subject", "subject subject subject subject",
     "Do not use a calculator. Leave each sine as it is."),
    ("Finding a side", "side side side side", ONE_PLACE),
    ("Predict before you calculate", "predict predict predict error",
     CM + " The largest angle is opposite the longest side."),
    ("Finding an angle first", "third third third error", ONE_PLACE),
    ("Finding an angle", "angle angle angle error", ONE_PLACE),
    ("Completing a triangle", "angle angle side reason", ONE_PLACE),
    ("Two angles with the same sine", "same_sine same_sine same_sine error",
     "Each angle is between 0° and 180°."),
    ("Where could B be?", "how_many how_many how_many how_many",
     "Can you make triangle ABC? Start at A and follow the ray shown. The "
     "circle marks every point at distance BC from C. Lengths are in cm."),
    ("Finding both triangles", "both both both both", ONE_PLACE),
    ("Which answers work?", "reject reject possible possible", ONE_PLACE),
    ("Two triangles that share a side", "shared shared around around",
     ONE_PLACE + " AC is a diagonal of ABCD."),
    ("Two triangles that cross", "crossing crossing crossing crossing",
     ONE_PLACE + " ACD and BCE are straight lines."),
    ("Finding a distance from bearings",
     "bearings bearings distance distance",
     "North lines are always parallel. Give distances to 1 decimal place."),
    ("Bearings without a diagram", "distance distance distance error",
     "Draw a diagram first. Give answers to 1 decimal place."),
    ("Independent review", "review review review review", ONE_PLACE),
    ("Challenge: exact values and proof", "challenge challenge challenge "
     "challenge", "Challenge. Do not use a calculator. Draw a diagram "
     "first."),
)


# Version 1 had 27 stages. These are the ones that stayed, and their numbers
# now. The others were joined together or reworded.
KEPT = {1: 1, 2: 2, 4: 3, 5: 4, 6: 5, 8: 6, 9: 7, 10: 8, 11: 9, 13: 10,
        14: 11, 15: 12, 17: 14, 22: 17, 25: 19, 26: 20, 27: 21}


def form_id(code):
    return PREFIX + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Sine rule stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Sine rule position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
