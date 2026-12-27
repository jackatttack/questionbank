"""Say the steps of an inequality or a formula as moves.

Role: clean · Part of: questionbank/algebra · Pure

    inequality(question)   the steps to print for an Inequalities question
    formula(text)          a sentence about a formula, said as moves

The teacher's method, 27 December 2026. The moves are the ones that solve an
equation (equation_moves.py). A negative x moves over to become positive, so
its sign never has to turn round. With two signs, the same move goes to both
ends at once. As there, a question's stored steps are never edited. The
wording changes here, as it is printed.
"""

from fractions import Fraction
import re

MINUS = "−"
TERM = r"(\d*x|\d+)"


def tidy(number):
    return str(number).replace("-", MINUS)


# ---- A negative x ------------------------------------------------------

NEGATIVE = re.compile(r"(?:(\d+) )?−\s?(\d*)x ([<>≤≥]) (−?\d+)")


def made_positive(expression, result):
    """Steps for 10 − 2x > 4 or −3x < 12, or None if it is not like that."""
    match = NEGATIVE.fullmatch(expression)
    if not match:
        return None
    number, many, sign, right = match.groups()
    first, right = int(number or 0), int(right.replace(MINUS, "-"))
    times = int(many or 1)
    term = many + "x"
    after = "%s + %s" % (tidy(right), term) if right else term
    rows = ["Move %s%s over: %d %s %s" % (MINUS, term, first, sign, after)]
    left = first - right
    if right:
        rows.append("Move %s over: %s %s %s" % (
            tidy(right), tidy(left), sign, term))
    if times > 1:
        rows.append("Move %d over as a division: %s %s x" % (
            times, tidy(Fraction(left, times)), sign))
    rows.append("Read it from x: " + result)
    return rows


REVERSED = re.compile(r"Divide by −(\d+) and reverse the sign: (.+)")


def swapped(before, text):
    """The same, part way through: −2x < −5 becomes 5 < 2x, then x > 5/2."""
    state, turn = NEGATIVE.fullmatch(before), REVERSED.fullmatch(text)
    if not state or not turn or state[1]:
        return [text]
    sign, right = state[3], state[4]
    other = -int(right.replace(MINUS, "-"))
    return ["Swap them over, so both change sign: %s %s %sx" % (
                tidy(other), sign, turn[1]),
            "Move %s over as a division: %s %s x" % (
                turn[1], tidy(Fraction(other, int(turn[1]))), sign),
            "Read it from x: " + turn[2]]


# ---- Any other step ----------------------------------------------------

ENDS = " from all three parts", " to all three parts"


def said(text):
    ends = next((words for words in ENDS if words in text), "")
    text = text.replace(ends, "") if ends else text
    over = "to both ends" if ends else "over"
    match = re.match(r"(Subtract|Add) %s: " % TERM, text)
    if match:
        term = match[2] if match[1] == "Subtract" else MINUS + match[2]
        return "Move %s %s: %s" % (term, over, text[match.end():])
    match = re.match(r"(Divide|Multiply) by (\d+(?:\.\d+)?): ", text)
    if match:
        how = "as a division" if match[1] == "Divide" else "to multiply"
        return "Move %s over %s: %s" % (match[2], how, text[match.end():])
    text = re.sub(r"^Divide all three parts by (\d+)",
                  r"Move \1 to both ends as a division", text)
    return re.sub(r"^Divide by −(\d+) and reverse both signs",
                  r"Move −\1 to both ends as a division, and turn both signs "
                  "round", text)


def inequality(question):
    stored = [step["value"] for step in question.get("teaching_steps", ())]
    if question["form"].startswith("inequality.solve.negative"):
        made = made_positive(question["expression"], question["result"])
        if made:
            tests = [text for text in stored if " gives " in text]
            return made + tests
    rows, before = [], ""
    for text in stored:
        rows += swapped(before, text) if REVERSED.fullmatch(text) else [said(text)]
        before = text.split(": ")[-1]
    return rows


# ---- Formulae ----------------------------------------------------------

THING = r"(\([^)]+\)|[A-Za-z]|\d+)"


def formula(text):
    """Only the authored explanations. Each stored step has its own maths."""
    text = re.sub(r"Multiply both sides by %s, then divide by %s\." % (THING, THING),
                  r"Move \1 up, then move \2 down.", text)
    text = re.sub(r"Divide both sides by %s first\." % THING,
                  r"Move \1 over as a division first.", text)
    text = re.sub(r"Square both sides, then multiply by %s\." % THING,
                  r"Square both sides, then move \1 over to multiply.", text)
    return text
