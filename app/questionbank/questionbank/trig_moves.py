"""The working in the Trigonometry ladders, said as moves.

Role: clean · Part of: questionbank/geometry · Pure

    reworded(text)      the same sentence, with "both sides" gone

The stored working says "Multiply both sides by 12." It is part of the
question's ID, so it stays. The teaching cards move the 12 up instead, so that
is what is printed. trig_paper.py and trig_cosine_paper.py ask for it as they
print. Any other sentence comes back as it was.
"""

import re

VALUE = r"((?:sin|cos|tan)\(\d+°\)|\d+(?:\.\d+)?|x)"
UP = "Move %s up. It multiplies the other side."
DOWN = "Move %s down. It divides the other side."

# ---- What is stored, and what is printed ------------------------------

SENTENCES = (
    # Stage instructions
    (r"Multiply both sides by the number under x\.",
     "Move the number under x up."),
    (r"Multiply both sides by x first, then divide\.",
     "Move x up first. Then move down whatever is multiplying x."),
    (r"Multiply both sides by x first\. Then solve",
     "Move x up first. Then solve"),
    # Lengths, with a ratio or a decimal
    (r"Multiply both sides by %s\." % VALUE, UP % r"\1"),
    (r"Divide (?:both sides )?by %s\." % VALUE, DOWN % r"\1"),
    (r"Multiply by x, then divide by %s\." % VALUE,
     r"Move x up, then move \1 down."),
    (r"Multiply by x first, then divide \d+ by %s\." % VALUE,
     r"Move x up first, then move \1 down."),
    # Sine rule
    (r"Divide both sides by sin\((\w)\) and by sin\((\w)\)\.",
     r"Move sin(\1) and sin(\2) down, each under the other side."),
    (r"On the (?:left|right), sin\((\w)\) cancels\.",
     lambda m: "sin(%s) moves over and goes under side %s." % (
         m[1], m[1].lower())),
    (r"Then you only need to multiply both sides by (\d+)\.",
     r"Then you only need to move \1 up."),
    # Cosine rule
    (r"Add (2\w\w cos\(\w\)) to both sides\.",
     r"Move −\1 over. It becomes +\1."),
    (r"Then take (\w²) from both sides\.",
     r"Then move \1 over. It becomes −\1."),
    (r"Divide both sides by (2\w\w)\.", DOWN % r"\1"),
)


def reworded(text):
    for stored, printed in SENTENCES:
        text = re.sub(stored, printed, text)
    return text
