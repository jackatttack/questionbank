"""Say the steps of an equation as moves. One way to solve, everywhere.

Role: clean · Part of: questionbank/algebra · Pure

    step(before, action, after)  -> [(words, line or "", tidy line), ...]
    reworded(text)               -> the same sentence, said as moves

The teacher's method, 27 December 2026. Get x on its own by making moves:

    a term moves over the equals sign and changes sign
    combine what is left
    the number in front of x moves over as a division
    a bottom moves over as a multiplication
    with two bottoms, multiply through by one, then by the other

A question's stored working says "Subtract 7 from both sides." It is part of
the question's ID, so it can never be edited. The wording changes here, as it
is printed. line shows the move being made, 4x = 47 - 7. The tidy line is the
question's own next line, 4x = 40.
"""

import re


# ---- Reading a side ----------------------------------------------------

def terms(side):
    """'-3x + 4' as [('-', '3x'), ('+', '4')], or None for a side with
    brackets or fractions in it."""
    if re.search(r"[()/]", side):
        return None
    pieces = re.split(r" ([+-]) ", side)
    first = pieces[0]
    sign = "-" if first.startswith("-") else "+"
    return [(sign, first.lstrip("-"))] + list(zip(pieces[1::2], pieces[2::2]))


def joined(parts):
    parts = [part for part in parts if part[1] != "0"] or [("+", "0")]
    sign, first = parts[0]
    return ("-" if sign == "-" else "") + first + "".join(
        " %s %s" % part for part in parts[1:])


def signed(sign, body):
    return ("−" if sign == "-" else "+") + body


# ---- One move ----------------------------------------------------------

def said(sign, body):
    """Words for a term that crosses the equals sign."""
    other = "+" if sign == "-" else "-"
    name = signed(sign, body) if sign == "-" else body
    return "Move %s over. It becomes %s." % (name, signed(other, body))


def crossed(before, sign, body):
    """The equation with that term moved over, not yet combined."""
    if before.count(" = ") != 1:
        return ""
    left, right = map(terms, before.split(" = "))
    if left is None or right is None:
        return ""
    other = "+" if sign == "-" else "-"
    home, away = (right, left) if body.endswith("x") else (left, right)
    if (sign, body) not in home:
        return ""
    home.remove((sign, body))
    if body.endswith("x"):               # it joins the other x's
        last = max([i for i, part in enumerate(away)
                    if part[1].endswith("x")], default=-1)
        away.insert(last + 1, (other, body))
    else:
        away.append((other, body))
    return joined(left) + " = " + joined(right)


def divided(before, number):
    """x = 24/4, from 4x = 24."""
    right = before.split(" = ")[-1]
    if "/" in right or "." in right:
        return ""
    top = "(%s)" % right if right.startswith("-") else right
    bottom = "(%s)" % number if number.startswith("-") else number
    if top.isdigit() and bottom.startswith("("):
        top = "(%s)" % top
    return "x = %s/%s" % (top, bottom)


# ---- Fractions ---------------------------------------------------------

FRACTION = re.compile(r"(\(x [+-] \d+\)|x)/(\d+)|\d+")


def multiplied(side, number):
    """Every term of a sum of simple fractions, multiplied through."""
    pieces = re.split(r" ([+-]) (?!\d+\))", side)
    out = []
    for piece in pieces:
        if piece in ("+", "-"):
            out.append(piece)
            continue
        match = FRACTION.fullmatch(piece)
        if not match:
            return ""
        if not match[1]:
            out.append(str(number * int(piece)))
            continue
        times, left_over = divmod(number, int(match[2]))
        if left_over:
            out.append("%d%s" % (number, piece))
        else:
            out.append(("" if times == 1 else str(times)) + match[1])
    if len(out) == 1 and re.fullmatch(r"\([^()]+\)", out[0]):
        return out[0][1:-1]
    return " ".join(out)


def through(before, number):
    """The whole equation multiplied by number, or "" if it is not simple."""
    sides = [multiplied(side, number) for side in before.split(" = ")]
    return " = ".join(sides) if all(sides) else ""


def cleared(before, number, after):
    """Steps that clear the bottoms, one bottom at a time."""
    if re.fullmatch(r"(\([^()]+\)|x)/\d+ = -?\d+|-?\d+ = (\([^()]+\)|x)/\d+",
                    before):             # nothing else in the way
        return [("Move %d over as a multiplication." % number, "", after)]
    words = "Multiply through by %d."
    bottoms = sorted({int(n) for n in re.findall(r"/(\d+)", before)})
    if len(bottoms) == 2 and number % bottoms[1] == 0:
        big, rest = bottoms[1], number // bottoms[1]
        once, twice = through(before, big), through(before, number)
        if rest > 1 and once and twice:
            return [(words % big, "", once), (words % rest, twice, after)]
    return [(words % number, through(before, number), after)]


def product(one, two):
    """5 and (x + 8) as 5(x + 8). "" when it would need a new notation."""
    if one.isdigit() and two.isdigit():
        return str(int(one) * int(two))
    if two.isdigit():
        one, two = two, one
    return one + two if one.isdigit() else ""


def bottoms_moved(before):
    """(words, line) for n/d = m or n/d = m/e: each bottom multiplies the
    other side."""
    part = r"(\([^()]+\)|\d+|x)(?:/(\([^()]+\)|\d+|x))?"
    match = re.fullmatch(part + " = " + part, before)
    words = "Move the bottom over. It multiplies the other side."
    if not match:
        return words, ""
    top, bottom, right, other = match.groups()
    if other:
        words = "Move each bottom over. It multiplies the other side."
    left = product(other, top) if other else top.strip("()")
    right = product(right, bottom) if bottom else right.strip("()")
    return words, "%s = %s" % (left, right) if left and right else ""


# ---- Any step ----------------------------------------------------------

def step(before, action, after):
    """What to print for one stored step. Usually one row, sometimes two."""
    match = re.fullmatch(r"(Subtract|Add) (\d*x|\d+) (?:from|to) both sides\.",
                         action)
    if match:
        sign = "+" if match[1] == "Subtract" else "-"
        rows = [(said(sign, match[2]), crossed(before, sign, match[2]), after)]
    elif re.fullmatch(r"Divide both sides by -?\d+\.", action):
        number = action.split()[-1][:-1]
        rows = [("Move %s over as a division." % number.replace("-", "−"),
                 divided(before, number), after)]
    elif "clear denominators by multiplying by" in action:
        rows = cleared(before, int(action.split()[-1][:-1]), after)
    elif action == "Multiply both sides by the denominators.":
        rows = [bottoms_moved(before) + (after,)]
    elif action == "Undo the outside operation.":
        left, right = before.split(" = ")
        match = re.fullmatch(r"(.+) ([+-]) (\d+)", left)
        other = "+" if match[2] == "-" else "-"
        rows = [(said(match[2], match[3]),
                 "%s = %s %s %s" % (match[1], right, other, match[3]), after)]
    elif action == "Write the unknown on the left.":
        rows = [("Swap the sides.", "", after)]
    elif action == "Expand and collect where needed.":
        rows = [(collecting(before, after), "", after)]
    else:
        rows = [(action, "", after)]
    return [(words, "" if line == tidy else line, tidy)
            for words, line, tidy in rows]


def collecting(before, after):
    if "(" in before:
        return "Expand, then combine."
    then = [sorted(terms(side) or ()) for side in before.split(" = ")]
    now = [sorted(terms(side) or ()) for side in after.split(" = ")]
    return "Write the x term first." if then == now else "Combine."


# ---- Sentences ---------------------------------------------------------

def reworded(text):
    """An authored explanation, with its steps said as moves."""
    text = re.sub(
        r"The student subtracted (\d*x) from the left only\. Subtract it "
        r"from both sides to obtain ([^.]+)\.",
        r"The student moved \1 to the left but also kept it on the right. "
        r"Moving it over gives \2.", text)
    text = re.sub(r"Add (\d+) to both sides, then divide by (-?\d+)\.",
                  r"Move −\1 over to get +\1, then move \2 over as a division.",
                  text)
    text = re.sub(r"Divide both sides by (\d+), then expand",
                  r"Move \1 over as a division, then expand", text)
    # After a colon comes the new equation: "It becomes −2x: 3y = -2x + 12."
    text = re.sub(r"Subtract (\d*[nx]|\d+) from both sides([.:])",
                  lambda m: said("+", m[1])[:-1] + m[2], text)
    return re.sub(r"Add (\d*x|\d+) to both sides\.",
                  lambda m: said("-", m[1]), text)
