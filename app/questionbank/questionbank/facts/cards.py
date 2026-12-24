"""The shape of a facts card.

Role: contracts · Part of: questionbank/facts · Pure

A card is an opening, in the dark panel, and rows of facts under it. The
opening is chosen to suit the topic:

    idea(name, maths, say, ...)     one idea that the rest comes from
    rules(label, fact, ...)         a set of rules, each on its own tile
    method(label, step, ...)        one example worked through, line by line
    reading(label, picture, fact, ...)  a diagram, and what each part tells you
    compare(label, heads, row, ...) things that are easy to mix up, in a table

    card(key, opening, row of facts, row of facts, ...)

The rows underneath:

    group(title, fact, ...)         one to four facts side by side
    steps(title, step, ...)         another method, line by line
    table(title, heads, row, ...)   a table
    mistakes(title, mistake, ...)   what goes wrong, and what is right

What they hold:

    fact(name, maths, say, ...)     one thing to know
    step(maths, say)                one line of working, and what was done
    row(cell, cell, ...)            one row of a table
    mistake(name, wrong, right, say)

Anything in {braces} is what a student should be able to recall. It is
coloured on the facts page and becomes a gap on the recall page.

maths, wrong, right and panel are Typst mathematics, such as "a^m times
a^n". An exponent or part of a fraction with a gap needs its own brackets:
"a^({m + n})". say is plain words. Words, table cells and eg may hold
mathematics between dollars: "$x^2$ is positive". So may a label or title,
which is then printed as it is and not in capitals. Without a gap, eg is left
off the recall page.
check is how the mathematics is tested: "a*(b+c) ~ a*b+a*c" is tried with
several values of every letter, and "a !~ b" must differ. Join more than one
with a semicolon.
picture names a function in figures.py.
"""

from collections import namedtuple


Fact = namedtuple(
    "Fact", "name maths say eg picture cue higher check panel wrong cells")
Opening = namedtuple("Opening", "kind label say facts picture across tall heads")
Group = namedtuple("Group", "title facts kind heads")
Card = namedtuple("Card", "key opening groups")


# ---- What a row holds --------------------------------------------------

def fact(name, maths="", say="", eg="", picture="", cue="", higher=False,
         check="", panel="", wrong="", cells=()):
    """cue is a short line above the picture. higher marks Higher content."""
    return Fact(name, maths, say, eg, picture, cue, higher, check, panel,
                wrong, tuple(cells))


def step(maths, say, check=""):
    return fact(say, maths, say, check=check)


def row(*cells, higher=False, check=""):
    return fact(cells[0], cells=cells, higher=higher, check=check)


def mistake(name, wrong, right, say="", check="", higher=False):
    return fact(name, right, say, wrong=wrong, check=check, higher=higher)


# ---- Openings ----------------------------------------------------------

def opening(kind, label, facts, say="", picture="", across=0, tall=0,
            heads=()):
    return Opening(kind, label, say, tuple(facts), picture, across, tall,
                   tuple(heads))


def idea(name, maths="", say="", eg="", picture="", panel="", check="",
         label="The big idea"):
    """One idea, beside a picture or a panel of mathematics."""
    if not (picture or panel):
        raise ValueError("Give the idea a picture or a panel: " + name)
    return opening("idea", label, [fact(
        name, maths, say, eg, picture, check=check, panel=panel)])


def rules(label, *facts, across=3, say="", tall=0):
    """Tiles, across to a row. Two across puts each picture at the side.

    tall puts a picture on top instead, with that much height for it.
    """
    return opening("rules", label, facts, say, across=across, tall=tall)


def method(label, *facts, say="", picture=""):
    return opening("method", label, facts, say, picture)


def reading(label, picture, *facts, say=""):
    return opening("reading", label, facts, say, picture)


def compare(label, heads, *rows, say=""):
    return opening("compare", label, rows, say, heads=heads)


# ---- Rows under the opening --------------------------------------------

def group(title, *facts):
    if not 1 <= len(facts) <= 4:
        raise ValueError("A row holds one to four facts: " + title)
    return Group(title, facts, "facts", ())


def steps(title, *facts):
    return Group(title, facts, "steps", ())


def table(title, heads, *rows):
    if any(len(r.cells) != len(heads) for r in rows):
        raise ValueError("Every row needs %d cells: %s" % (len(heads), title))
    return Group(title, rows, "table", tuple(heads))


def mistakes(title, *facts):
    if not 1 <= len(facts) <= 3:
        raise ValueError("A row holds one to three mistakes: " + title)
    return Group(title, facts, "mistakes", ())


def card(key, start, *groups):
    return Card(key, start, groups)


def facts_of(item):
    """Every fact on a card, the opening first."""
    return item.opening.facts + tuple(f for g in item.groups for f in g.facts)
