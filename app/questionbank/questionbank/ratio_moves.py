"""The algebra in Ratio problems, said as moves.

Role: clean · Part of: questionbank/ratio · Pure

    steps(question)     the lines to print in the answers

The stored working says "Cross-multiply" and "Collect: −x = −9". It is part of
the question's ID, so it stays. The teacher moves each bottom over, then moves
the x terms to the side that keeps them positive, as the cards do. So that is
what is printed. Every other line comes back as it was.
"""
from fractions import Fraction
import re

EACH = "Move each bottom over. It multiplies the other side."
ONE = "Move the bottom over. It multiplies the other side."
TERM = re.compile(r"([−+]?) ?(\d*)([xy]?)(?= |$)")


# ---- Reading and writing a side ----------------------------------------

def side(text):
    """{"x": 3, "": 9} from "3x + 9". None for one with a bracket."""
    if re.search(r"[()/²]", text):
        return None
    found = {}
    for sign, number, letter in TERM.findall(text):
        if number or letter:
            size = int(number or 1) * (-1 if sign == "−" else 1)
            found[letter] = found.get(letter, 0) + size
    return found


def term(size, letter):
    number = str(abs(size)) if abs(size) != 1 or not letter else ""
    return ("−" if size < 0 else "") + number + letter


def written(*terms):
    """8x − 3x, from (8, "x") and (−3, "x")."""
    text = ""
    for size, letter in terms:
        if not size:
            continue
        if text:
            text += " − " if size < 0 else " + "
            size = abs(size)
        text += term(size, letter)
    return text or "0"


def decimal(value):
    return ("%g" % float(value)).replace("-", "−")


# ---- Moves -------------------------------------------------------------

def over(moved):
    names = [term(size, letter) for size, letter in moved if size]
    return "Move %s over" % " and ".join(names)


def apart(equation, letter, other):
    """Bring both terms in letter to the side where they stay positive, and
    the rest to the other side. (words, how many letters, what they equal)"""
    one, two = map(side, equation.split(" = "))
    a, c = one.get(letter, 0), two.get(letter, 0)
    b, d = one.get(other, 0), two.get(other, 0)
    if a > c:
        moved = (c, letter), (b, other)
        line = "%s = %s" % (written((a, letter), (-c, letter)),
                            written((d, other), (-b, other)))
        many, rest = a - c, d - b
    else:
        moved = (a, letter), (d, other)
        line = "%s = %s" % (written((b, other), (-d, other)),
                            written((c, letter), (-a, letter)))
        many, rest = c - a, b - d
    if any(size for size, _ in moved):
        return "%s: %s" % (over(moved), line), many, rest
    return line, many, rest


def find_x(equation):
    words, many, rest = apart(equation, "x", "")
    if many == 1:
        done = "x = %s" % decimal(rest)
        return [words + "." if words.endswith(done) else "%s, so %s." % (words, done)]
    return ["%s, so %s = %d." % (words, term(many, "x"), rest),
            "Move %d over as a division: x = %s." % (
                many, decimal(Fraction(rest, many)))]


def find_ratio(equation):
    words, many, rest = apart(equation, "x", "y")
    share = Fraction(rest, many)
    same = "%s = %s" % (term(many, "x"), term(rest, "y"))
    first = words if words.endswith(same) else "%s, so %s" % (words, same)
    down = "Move y%s down" % (" and %d" % many if many > 1 else "")
    return [first + ".", "%s: x/y = %s, so x : y = %d : %d." % (
        down, share if share.denominator > 1 else share.numerator,
        share.numerator, share.denominator)]


# ---- A question's answer -----------------------------------------------

def steps(question):
    stored = [step["value"] for step in question.get("teaching_steps", ())]
    if not question.get("form", "").startswith("ratio.algebraic."):
        return stored
    prompt = " ".join(map(str, question.get("prompt", ())))
    equation = prompt.split(". ")[0].rstrip(".")
    printed, before = [], equation
    for text in stored:
        cross = re.fullmatch(r"Cross-multiply(?: (.+))?: (.+)\.", text)
        if cross:
            start = cross[1] or before
            words = ONE if re.search(r"= (?:\d+|\d+/1)$", start) else EACH
            if cross[1] and not (printed and printed[-1].endswith(
                    cross[1].split(" = ")[-1] + ".")):
                printed.append("%s." % cross[1])
            equation = cross[2]
            printed += [words, equation + "."]
        elif text.startswith("Expand: "):
            equation = text[8:].rstrip(".")
            printed.append(text)
        elif text.startswith("Collect: "):
            printed += find_x(equation)
        elif text.startswith("Collect terms: "):
            printed += find_ratio(equation)
            break                        # the ratio is in the last of those
        elif re.fullmatch(r"Multiply both sides by [xy]\.", text):
            printed.append("Move %s up. It multiplies the other side." % text[-2])
        else:
            printed.append(text)
        before = text.split(": ")[-1].rstrip(".")
    return printed
