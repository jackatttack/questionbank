"""What a probability question gives: a bag, some trials, or chances in a row.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("bag", "blue", 5, 8)        5 of the 8 to pick from. The name is what the
                                 question calls them, in the singular
    ("pick", 5, 8)               the event it asks for: P(blue), P(not red) or
                                 P(red or green), whatever they are called
    ("trials", 20)               spins, flips, rolls or drops in one test
    ("sections", 4)              equal ones, on a spinner
    ("one trial", 1/4)           the chance each time, as a Fraction
    ("sample", 6, 8)             6 heads seen in 8 flips
    ("relative frequency", 3/4)  so 60 in 80 gives this too
    ("independent", 1/5, 3/5)    two chances, the smaller one first
    ("red and blue", 4, 5)       a bag that is drawn from more than once

diagram_givens.givens calls these. Fractions are compared by value, so 6/10
and 3/5 are the same. A question gives its numbers in words, on a drawing of
counters, or on a tree, and all three are read.
"""

from collections import Counter
from fractions import Fraction
import re

COLOURS = {"R": "red", "B": "blue", "G": "green"}
CHANCE = r"(\d+/\d+|0?\.\d+|\d+%)"
# Everything words() and asked() can give. diagram_givens skips them for a card
# that wants none of these.
KINDS = {"bag", "red and blue", "pick", "trials", "sections", "one trial",
         "sample", "relative frequency", "independent"}
TESTS = (r"(?:spins?|flips?|tosses|rolls?|drops?|times|picks|goes|kicks|"
         r"trials)")


def value(text):
    """A Fraction from 3/10, 0.3 or 30%."""
    if text.endswith("%"):
        return Fraction(int(text[:-1]), 100)
    return Fraction(text)


def asked(plain, facts):
    """The event in P(...), counted in the bag that the question gives."""
    held = {name: count for kind, name, count, _ in
            (fact for fact in facts if fact[0] == "bag")}
    wholes = {fact[3] for fact in facts if fact[0] == "bag"}
    if len(wholes) != 1:
        return set()
    whole, found = wholes.pop(), set()
    for event in re.findall(r"\bP\(([^)]*)\)", plain):
        names = set(re.findall(r"[a-z]+", event)) - {"or", "not"}
        if names and names <= set(held):
            part = sum(held[name] for name in names)
            found.add(("pick", whole - part if event.startswith("not ")
                       else part, whole))
    return found


# ---- Words -------------------------------------------------------------

def bag(plain):
    """A drawer holds 4 black socks and 7 white socks."""
    facts = set()
    held = re.search(r"\b(?:holds?|has|contains|There are) ((?:\d+ [a-z ]+?"
                     r"(?:, | and |[.]))+)", plain)
    if not held:
        return facts
    found = re.findall(r"(\d+) ([a-z]+)", held[1])
    if len(found) < 2:
        return facts
    whole = sum(int(count) for count, _ in found)
    for count, name in found:
        facts.add(("bag", name, int(count), whole))
    if [name for _, name in found] == ["red", "blue"]:
        facts.add(("red and blue",) + tuple(int(count) for count, _ in found))
    return facts


def trials(plain):
    facts = {("trials", int(count.replace(",", ""))) for count in re.findall(
        r"(?<![\d,.])(\d[\d,]*) (?:more )?" + TESTS + r"\b(?! (?:as|the)\b)",
        plain)}
    facts |= {("sections", int(count)) for count in
              re.findall(r"\b(\d+) equal sections", plain)}
    if re.search(r"\bfair coin\b", plain, re.I):
        facts.add(("one trial", Fraction(1, 2)))
    for chance in re.findall(
            r"(?:P\([^)]*\) = |[Pp]robability (?:of [a-z ]+ is |))"
            + CHANCE + r"(?![\d/])", plain):
        facts.add(("one trial", value(chance)))
    return facts


def samples(plain):
    """7 heads from 10 flips, 78 times in 120 drops, 70 from 100."""
    facts = set()
    for part, whole in re.findall(
            r"(?<![\d,./])(\d[\d,]*)(?: [a-z]+)? (?:from|in|out of) "
            r"(\d[\d,]*)(?![\d/%])", plain):
        part, whole = (int(text.replace(",", "")) for text in (part, whole))
        if 0 < part < whole:
            facts |= {("sample", part, whole),
                      ("relative frequency", Fraction(part, whole))}
    return facts


def independent(plain):
    if not re.search(r"\b[Ii]ndependent", plain):
        return set()
    pair = re.search(CHANCE + r" (?:then|and) " + CHANCE, plain)
    return {("independent",) + tuple(sorted(map(value, pair.groups())))
            } if pair else set()


def words(plain):
    return bag(plain) | trials(plain) | samples(plain) | independent(plain)


# ---- Drawings ----------------------------------------------------------

def drawing(figure):
    """Counters to pick from, coins to compare, or a spinner."""
    study = figure.get("study")
    if study == "counters":
        items = figure["items"]
        return {("bag", COLOURS.get(letter, letter), count, len(items))
                for letter, count in Counter(items).items()}
    if study == "samples":
        part = figure["tenths"]
        return {("sample", part, 10), ("sample", part * 10, 100),
                ("relative frequency", Fraction(part, 10))}
    return {("sections", figure["sections"])} if study == "spinner" else set()


def table(figure):
    """Results that were counted: each frequency, out of all of them. A table
    of probabilities has nothing that a card works out from."""
    facts = set()
    for name, *cells in figure.get("rows", ()):
        if name == "Frequency" and all(cell.isdigit() for cell in cells):
            counts = [int(cell) for cell in cells]
            whole = sum(counts)
            facts.add(("trials", whole))
            for count in filter(None, counts):
                facts |= {("sample", count, whole),
                          ("relative frequency", Fraction(count, whole))}
    return facts


def tree(figure):
    """Two chances, where the second is the same after either first result."""
    facts, branches = set(), figure.get("branches") or {}
    if figure.get("counters"):
        facts.add(("red and blue",) + tuple(figure["counters"]))
    first = [name for name in branches if len(name) == 1]
    if len(first) == 2 and "?" not in branches.values():
        good, other = first
        later = {branches.get(name + good) for name in first}
        if len(later) == 1 and None not in later:
            facts.add(("independent",) + tuple(sorted(
                (value(branches[good]), value(later.pop())))))
    return facts
