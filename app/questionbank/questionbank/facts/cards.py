"""The shape of a facts card.

Role: contracts · Part of: questionbank/facts · Pure

    card(key, big, group, group...)  one ladder's card
    big(name, maths, say, ...)      the main idea, in the dark panel
    fact(name, maths, say, ...)     one thing to know
    group(title, fact, fact, ...)   a row of facts under a small heading

Anything in {braces} is what a student should be able to recall. It is
coloured on the facts page and becomes a gap on the recall page.

maths and panel are Typst mathematics, such as "a^m times a^n". An exponent
or part of a fraction with a gap needs its own brackets: "a^({m + n})".
say is plain words. eg is a worked line: "$...$" is mathematics and the
rest is words. Without a gap, eg is left off the recall page.
check is how the mathematics is tested: "a*(b+c) ~ a*b+a*c" is tried with
several values of every letter. Join more than one with a semicolon.
picture names a function in figures.py.
"""

from collections import namedtuple


Fact = namedtuple("Fact", "name maths say eg picture cue higher check panel")
Group = namedtuple("Group", "title facts")
Card = namedtuple("Card", "key big groups")


def fact(name, maths="", say="", eg="", picture="", cue="", higher=False,
         check="", panel=""):
    """cue is a short line above the picture. higher marks Higher content."""
    return Fact(name, maths, say, eg, picture, cue, higher, check, panel)


# A big idea is a fact with a picture, or a panel of mathematics, that fills
# the light box. A {gap} works in a panel too.
big = fact


def group(title, *facts):
    if not 1 <= len(facts) <= 4:
        raise ValueError("A row holds one to four facts: " + title)
    return Group(title, facts)


def card(key, big, *groups):
    return Card(key, big, groups)


def facts_of(item):
    """Every fact on a card, the main idea first."""
    return (item.big,) + tuple(f for g in item.groups for f in g.facts)