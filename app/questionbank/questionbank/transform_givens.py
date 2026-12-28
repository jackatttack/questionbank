"""What a transformations question gives: the shape, and what is done to it.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("done", object, move, ...)   a shape, or a point named in the words, and
                                  each move in the order that it is given
    ("moves", move, move)         two moves for any shape at all
    ("onto", object, object)      a shape and its image, both drawn
    ("pair", p, q)                a point and its image, either way round
    ("pin and shape", o, object)  a turn that is described in the heading

    An object is its corners in order of size, so the names do not matter.
    A move is one of these:
        ("slide", 7, 5)
        ("mirror", "x", 1)  or  ("mirror", "y = x")
        ("turn", centre, 1)             anticlockwise quarter turns, 1 to 3
        ("grow", centre, -2)

diagram_givens.givens calls facts. A question that gives an image and asks for
the shape before it says ("undone", object, move, ...).
"""

from fractions import Fraction
import re

KINDS = {"done", "undone", "moves", "onto", "pair", "pin and shape"}
N = r"-?\d+(?:/\d+|\.\d+)?"
AT = r"(\(%s, %s\)|the same (?:point|centre)|[A-Z]\b)" % (N, N)
MOVES = re.compile("|".join((
    r"(?P<slide>\b[Tt]ranslat\w* [^.;]*?\[(%s), (%s)\])" % (N, N),
    r"(?P<mirror>\b[Rr]eflect\w* [^.;]*?(?:line,? (y = -?x|[xy] = %s)|([xy])-axis))" % N,
    r"(?P<turn>(?:\b[Rr]otat\w*|\bturns?) [^.;]*?(\d+)°( anticlockwise| clockwise)?"
    r" about %s)" % AT,
    r"(?P<grow>\b[Ee]nlarge\w* [^.;]*?centre %s and scale factor (%s))" % (AT, N),
    # A second mirror or slide that leaves its verb out: "then in the line x = 2"
    r"(?P<next>\bthen (?:in|by) (?:the line (y = -?x|[xy] = %s)|the ([xy])-axis"
    r"|\[(%s), (%s)\]))" % (N, N, N))))


def number(value):
    value = Fraction(value)
    return int(value) if value.denominator == 1 else value


def spot(pair):
    return tuple(map(number, pair))


def line(equation, axis):
    if axis:                            # the y-axis is x = 0
        return "mirror", "x" if axis == "y" else "y", 0
    if equation in ("y = x", "y = -x"):
        return "mirror", equation
    return "mirror", equation[0], number(equation[4:])


def moves(plain, named):
    """Every move in the words, in order. named says where O and A are."""
    found, last = [], None
    for match in MOVES.finditer(plain):
        parts = [part for part in match.groups() if part is not None]
        kind, rest = match.lastgroup, parts[1:]
        whole = match[match.lastgroup] if kind else match[0]
        if match["slide"]:
            found.append(("slide",) + tuple(map(number, rest[:2])))
        elif match["mirror"]:
            axis = re.search(r"([xy])-axis$", whole)
            found.append(line(rest[0], axis and axis[1]))
        elif match["next"]:
            axis = re.search(r"([xy])-axis$", whole)
            if "[" in whole:
                found.append(("slide",) + tuple(map(number, rest[:2])))
            else:
                found.append(line(rest[0], axis and axis[1]))
        else:
            name = re.search(AT + (r"$" if match["turn"] else r" and scale"), whole)[1]
            at = (last if name.startswith("the same") else
                  spot(name.strip("()").split(", ")) if name[0] == "("
                  else named.get(name))
            last = at
            if at is None:
                continue
            if match["turn"]:
                turns = int(rest[0]) // 90
                found.append(("turn", at, (
                    -turns if " clockwise" in whole else turns) % 4))
            else:
                found.append(("grow", at, number(rest[-1])))
    return tuple(found)


def facts(question):
    figure = question.get("figure") or question.get("stage_figure") or {}
    if figure.get("kind") not in (None, "transform"):
        return set()
    plain = " ".join(map(str, question.get("prompt", ()))).replace("−", "-")
    dots = [(name.strip(), spot(dot["at"])) for dot in figure.get("dots", ())
            for name in dot["name"].split(",")]
    pins = {pin["name"]: spot(pin["at"]) for pin in figure.get("pins", ())}
    named = {**dict(dots), **pins}
    sources, images = [], []
    for shape in figure.get("shapes", ()):
        corners = [spot(p) for p in shape["points"]]
        named.update(zip(shape.get("names", ()), corners))
        (images if shape.get("tone") == "image" else sources).append(
            tuple(sorted(corners)))
    found = set()
    for name, at in list(named.items()):
        if name + "′" in named:
            found.add(("pair",) + tuple(sorted((at, named[name + "′"]))))
    if len(sources) == len(images) == 1:
        found.add(("onto", sources[0], images[0]))
    done = moves(plain, named)
    if done:
        about = re.sub(r"^A (?:student|shape|turn|half)\b|"
                       r"\b(?:about|centre) [A-Z]\b", "", plain)
        subject = re.search(r"\b([Tt]riangle ABC|[A-Z])\b(?!′)", about)
        one = subject and named.get(subject[1])
        if sources and (not subject or "riangle" in subject[1]):
            found.add(("done", sources[0]) + done)
        elif one:
            found.add(("done", one) + done)
        elif images:
            found.add(("undone", images[0]) + done)
        if len(done) > 1:
            found.add(("moves",) + done)
    elif "O" in pins and sources and figure.get("arrows"):
        found.add(("pin and shape", pins["O"], sources[0]))
    return found
