"""Exact pairs of linear equations in two unknowns.

Role: clean · Part of: questionbank/simultaneous · Pure

An Equation (a, b, c) means ax + by = c, with exact numbers. The functions
here say what is true about a pair: which terms match, how to make a match,
what is left after adding or subtracting, and how many solutions there are.

    first, second = Equation(5, 2, 26), Equation(3, 2, 18)
    matching(first, second)                 {"y": "same"}
    combine(first, second, "-")             Equation(2, 0, 8)
    solve(first, second)                    (4, 3)

    way = eliminate(first, second, "y")     the teacher's whole method
    way.lines                               for the worked drawing
    way.steps                               the same working as plain records

The teacher's method subtracts in the order the equations are written, even
when that leaves a negative coefficient. Nothing here decides wording for a
question or how a page looks.
"""

from collections import namedtuple
from fractions import Fraction

from .expanding_questions import maths, words


ORDINAL = "first", "second"
SIGNS = {"-": "−", "+": "+"}


# ---- Writing numbers and terms ---------------------------------------

def number(value):
    """7, -7 or -7/2."""
    if type(value) is int:
        return str(value)
    value = Fraction(value)
    return (str(value.numerator) if value.denominator == 1
            else "%d/%d" % (value.numerator, value.denominator))


def term(coefficient, letter):
    """x, -x, 3x. A fraction is written in front: 5/2x is never used."""
    if coefficient == 1:
        return letter
    if coefficient == -1:
        return "-" + letter
    return number(coefficient) + letter


def expression(*terms):
    """Join (coefficient, letter) pairs, leaving out zeros: 3x - 2y + 5."""
    text = ""
    for coefficient, letter in terms:
        if not coefficient:
            continue
        size = abs(coefficient)
        piece = term(size, letter) if letter else number(size)
        if not text:
            text = ("-" if coefficient < 0 else "") + piece
        else:
            text += (" - " if coefficient < 0 else " + ") + piece
    return text or "0"


def at(x, y):
    return "(%s, %s)" % (number(x), number(y))


def plain(value):
    """A number a figure can store: 7, or "7/2" when it is not whole."""
    value = Fraction(value)
    return int(value) if value.denominator == 1 else number(value)


def bracketed(value):
    return "(%s)" % number(value)


# ---- One equation ----------------------------------------------------

class Equation(namedtuple("Equation", "a b c")):
    """ax + by = c"""

    __slots__ = ()

    @classmethod
    def through(cls, a, b, x, y):
        """The equation with these coefficients that (x, y) satisfies."""
        return cls(a, b, a * x + b * y)

    def stored(self):
        return [plain(value) for value in self]

    def left(self, x, y):
        return self.a * x + self.b * y

    def holds(self, x, y):
        return self.left(x, y) == self.c

    def scaled(self, k):
        return Equation(self.a * k, self.b * k, self.c * k)

    def coefficient(self, unknown):
        return self.a if unknown == "x" else self.b

    def text(self, names=("x", "y")):
        return "%s = %s" % (expression((self.a, names[0]), (self.b, names[1])),
                            number(self.c))

    def tested(self, x, y, full=False):
        """5(4) + 2(3) = 26, or with the products shown when full."""
        parts, products = "", ""
        for coefficient, value in ((self.a, x), (self.b, y)):
            if not coefficient:
                continue
            size, sign = abs(coefficient), "-" if coefficient < 0 else "+"
            alone = size == 1 and (value >= 0 or not parts and sign == "+")
            piece = (number(value) if alone else bracketed(value) if size == 1
                     else number(size) + bracketed(value))
            joined = (" %s " % sign) if parts else ("-" if sign == "-" else "")
            parts += joined + piece
            products = expression(*[(coefficient * value, "")]) if not products else (
                products + (" - " if coefficient * value < 0 else " + ")
                + number(abs(coefficient * value)))
        middle = " = " + products if full and products != number(self.left(x, y)) else ""
        return "%s%s = %s" % (parts, middle, number(self.left(x, y)))


# ---- A pair of equations ---------------------------------------------

def other(unknown):
    return "y" if unknown == "x" else "x"


def matching(first, second):
    """{"x": "same"} or {"y": "opposite"}: coefficients of equal size."""
    found = {}
    for unknown in "xy":
        p, q = first.coefficient(unknown), second.coefficient(unknown)
        if p and abs(p) == abs(q):
            found[unknown] = "same" if p == q else "opposite"
    return found


def single_multipliers(first, second):
    """Every (unknown, row, k): multiplying just that row by k makes a match."""
    found = []
    for unknown in "xy":
        p, q = abs(first.coefficient(unknown)), abs(second.coefficient(unknown))
        if p and q and p != q:
            if q % p == 0:
                found.append((unknown, 0, q // p))
            if p % q == 0:
                found.append((unknown, 1, p // q))
    return found


def determinant(first, second):
    return first.a * second.b - second.a * first.b


def solve(first, second):
    """The one solution, or None when there is not exactly one."""
    d = determinant(first, second)
    if not d:
        return None
    return (Fraction(first.c * second.b - second.c * first.b, 1) / d,
            Fraction(first.a * second.c - second.a * first.c, 1) / d)


def solutions(first, second):
    """"one", "none" or "infinite"."""
    if determinant(first, second):
        return "one"
    same = (first.a * second.c == second.a * first.c
            and first.b * second.c == second.b * first.c)
    return "infinite" if same else "none"


def combine(first, second, sign):
    k = 1 if sign == "+" else -1
    return Equation(*(p + k * q for p, q in zip(first, second)))


# ---- The teacher's method, written out -------------------------------

Way = namedtuple("Way", "lines steps solution sign rows left first_value")


def one_unknown(coefficient, letter, constant):
    return "%s = %s" % (term(coefficient, letter), number(constant))


def substitution(equation, known, value, names=("x", "y")):
    """Put a value into an equation and solve: the lines, and the answer."""
    letters = dict(zip("xy", names))
    wanted = other(known)
    p, q = equation.coefficient(known), equation.coefficient(wanted)
    size, product = abs(p), p * value
    piece = (number(value) if size == 1 and value >= 0 else
             bracketed(value) if size == 1 else number(size) + bracketed(value))
    if p == 1 and value < 0:
        piece = number(value)            # nothing before it, so no bracket

    def written(first):
        """The known part and the wanted term, in the equation's own order."""
        unknown = term(abs(q), letters[wanted])
        if known == "x":
            front = ("-" if p < 0 and first is piece else "") + first
            return front + (" - " if q < 0 else " + ") + unknown
        front = ("-" if q < 0 else "") + unknown
        if first is piece:
            inside = bracketed(value) if size == 1 and value < 0 else piece
            return front + (" - " if p < 0 else " + ") + inside
        return front + (" - " if product < 0 else " + ") + number(abs(product))

    end = " = " + number(equation.c)
    lines = [written(piece) + end]
    if product and (known == "y" or number(product) != piece or p < 0):
        lines.append(written(number(product)) + end)
    rest = equation.c - product
    if abs(q) != 1 or q < 0:
        lines.append(one_unknown(q, letters[wanted], rest))
    answer = Fraction(rest) / q
    lines.append("%s = %s" % (letters[wanted], number(answer)))
    tidy = [line for i, line in enumerate(lines) if line not in lines[:i]]
    return tidy, answer


def eliminate(first, second, unknown, scale=(1, 1), into=0, names=("x", "y"),
              marks="match", checks=False, swap=False, stop=False):
    """The complete working for one pair.

    unknown  the letter that disappears, "x" or "y"
    scale    what to multiply the first and second equations by
    into     which original equation to substitute into, 0 or 1
    marks    "match" shades the matching pair, "strike" crosses it out
    checks   print the check of both equations under the working
    swap     subtract the first from the second. Only where the plan does so
    stop     end at the first value
    """
    letters = dict(zip("xy", names))
    originals = [first, second]
    made = [first.scaled(scale[0]), second.scaled(scale[1])]
    order = [1, 0] if swap else [0, 1]
    top, bottom = made[order[0]], made[order[1]]
    p, q = top.coefficient(unknown), bottom.coefficient(unknown)
    if not p or abs(p) != abs(q):
        raise ValueError("Nothing cancels: %s, %s" % (top, bottom))
    sign = "-" if p == q else "+"
    left = combine(top, bottom, sign)
    kept = other(unknown)
    coefficient = left.coefficient(kept)
    if left.coefficient(unknown) or not coefficient:
        raise ValueError("One unknown should be left")
    value = Fraction(left.c) / coefficient

    lines, steps = [], []
    scaled = [k != 1 for k in scale]
    if any(scaled):
        for i, equation in enumerate(originals):
            line = {"row": equation.stored()}
            if scaled[i]:
                line["frame"] = "×%d" % scale[i]
                steps += [words("Multiply every term of the %s equation by %d:"
                                % (ORDINAL[i], scale[i])),
                          maths(made[i].text(names))]
            lines.append(line)
        lines.append({"gap": 8})
    lines += [{"row": top.stored(), marks: unknown},
              {"row": bottom.stored(), marks: unknown, "sign": SIGNS[sign]},
              {"rule": True}]
    steps.append(words(
        "The %s terms have %s signs, so %s:"
        % (letters[unknown], "the same" if sign == "-" else "opposite",
           "subtract" if sign == "-" else "add")))
    reduced = one_unknown(coefficient, letters[kept], left.c)
    if sign == "-" and bottom.c < 0:
        careful = "%s = %s - %s" % (term(coefficient, letters[kept]),
                                    number(top.c), bracketed(bottom.c))
        lines.append({"line": careful})
        steps.append(maths(careful))
    lines.append({"line": reduced})
    steps.append(maths(reduced))
    if coefficient != 1:
        answer = "%s = %s" % (letters[kept], number(value))
        lines.append({"line": answer})
        steps.append(maths(answer))

    found = {kept: value}
    if not stop:
        worked, second_value = substitution(originals[into], kept, value, names)
        found[unknown] = second_value
        lines += [{"divide": True}] + [{"line": text} for text in worked]
        steps.append(words("Substitute into the %s equation:" % ORDINAL[into]))
        steps += [maths(text) for text in worked]
        pair = found["x"], found["y"]
        tests = [equation.tested(*pair) for equation in originals]
        steps += [words("Check both equations:")] + [maths(t) for t in tests]
        if checks:
            lines += [{"check": text} for text in tests]
    solution = (found["x"], found["y"]) if not stop else None
    return Way(lines, steps, solution, sign, made, left, value)