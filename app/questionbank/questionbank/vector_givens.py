"""What a vectors question gives: two columns, a ratio, or points on a triangle.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("columns", (2, 3), (5, 1))    two vectors in numbers, in either order
    ("between", "3a", "2b")        the names on two arrows from one point. Going
                                   from the end of one to the end of the other
                                   uses only these
    ("divided", 5, 2)              AP : PB, with AB written in letters
    ("beyond", 5, 2)               AB : BC, with C past the end
    ("same fraction", 3/5)         M and N are this far along OA and OB
    ("on the line", 3/5, 2/5)      OP in letters. In either order
    ("crossing", 1/2, 1/4)         M is this far along AB, and N along OB

p and q, or u and v, are the same question as a and b, so the letters are left
out everywhere but in ("between", ...).
"""

from fractions import Fraction
import re
import unicodedata

KINDS = {"columns", "between", "divided", "beyond", "same fraction",
         "on the line", "crossing"}
N = r"-?\d+(?:\.\d+)?"
PART = r"(\d+/\d+|\d*)([a-z])"


def simple(text):
    """Bold letters as plain ones, and no arrows over the capitals."""
    text = unicodedata.normalize("NFKC", str(text)).replace("\u20d7", "")
    return text.replace("−", "-")


def many(text):
    return Fraction(text or 1)


def along(at, start, end, name):
    """How far name is from start to end, or None when it is off the line."""
    (x, y), (u, v), (p, q) = (tuple(map(Fraction, at[key]))
                              for key in (start, end, name))
    across, up = u - x, v - y
    if (p - x) * up != (q - y) * across:
        return None
    return (p - x) / across if across else (q - y) / up


def words(plain, lettered):
    facts = set()
    columns = re.findall(r"\b[a-z] = \[(%s), (%s)\]" % (N, N), plain)
    if len(columns) == 2:
        facts.add(("columns",) + tuple(sorted(
            tuple(map(Fraction, pair)) for pair in columns)))
    for kind, names in (("divided", "AP : PB"), ("beyond", "AB : BC")):
        found = re.search(names + r" = (\d+) : (\d+)", plain)
        if found and lettered:
            facts.add((kind,) + tuple(map(int, found.groups())))
    found = re.search(r"\bO[P-S] = %s \+ %s(?![a-z])" % (PART, PART), plain)
    if found and many(found[1]) + many(found[3]) == 1:
        facts.add(("on the line",) + tuple(sorted(
            (many(found[1]), many(found[3])), reverse=True)))
    one = re.search(r"\bOM = %s and ON = %s\." % (PART, PART), plain)
    if one and one[1] == one[3]:
        facts.add(("same fraction", many(one[1])))
    return facts


def drawing(figure):
    at, facts = figure.get("points") or {}, set()
    arrows = figure.get("arrows", ())
    names = [simple(arrow.get("name", "")) for arrow in arrows
             if arrow["from"] == "O"]
    if len(names) == 2:
        facts.add(("between",) + tuple(names))
    if {"O", "A", "B", "M", "N"} <= set(at):
        m, n = along(at, "O", "A", "M"), along(at, "O", "B", "N")
        across = along(at, "A", "B", "M")
        if m and m == n:
            facts.add(("same fraction", m))
        if across and n and 0 < across < 1:
            facts.add(("crossing", across, n))
    return facts


def facts(question):
    figure = question.get("figure") or question.get("stage_figure") or {}
    mine = figure.get("kind") == "vectors"
    plain = simple(" ".join(map(str, question.get("prompt", ()))))
    if not mine and "[" not in plain:
        return set()
    found = words(plain, bool(mine and figure.get("arrows")))
    return found | (drawing(figure) if mine else set())
