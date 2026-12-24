"""Shared pieces for the Probability ladder: numbers, pools and pictures.

Role: contracts, generate · Part of: questionbank/probability · Pure

Every builder takes rng. None gives the authored Set A; a Random gives a fresh
set. pick() and chosen() hold that choice, so each question states its Set A
values beside the rule for fresh ones.

Figures are public drawing data with kind "probability" and a study name:

    counters  letters R, B, G in order. "wanted" fades the others (B2)
    dice      the six faces. "boxes" adds a box under each (H2), holding
              values or empty; "wanted" fades the other faces
    coins     heads and tails with a box under each (H1)
    spinner   equal sections numbered 1 to "sections"
    scale     0 to 1, with "words" (or only the "ends") or a cross at "mark" tenths (D1, D2)
    square    a hundred square with "shaded" parts in "colour" (F2)
    strip     one whole split into "parts" (E1-E3, G1-G3, K2, K3). Each part
              has share, inside, under, look; "total" is printed on top
    bars      results out of the same number of trials (I2)
    samples   heads as filled dots, in two sample sizes (J2)
    dots      "count" dots with some "shaded" (K1)
Tables are "averages_table" figures. Empty cells are for the student.
"""

from fractions import Fraction as F
from math import gcd

from . import probability_plan as plan
from .expanding_questions import words


VERSION = plan.VERSION

COLOURS = {"R": "red", "B": "blue", "G": "green"}
NAMES = ("Ali", "Mia", "Sam", "Kai", "Ben", "Priya", "Lena", "Mo", "Jay", "Ola",
         "Zoe", "Dan", "Rae", "Tom", "Isla", "Noah", "Eve", "Leo", "Amy", "Finn")
# (container, things, one of them, two kinds)
COLLECTIONS = (
    ("drawer", "socks", "sock", ("black", "white")),
    ("box", "biscuits", "biscuit", ("plain", "chocolate")),
    ("jar", "marbles", "marble", ("red", "clear")),
    ("tin", "sweets", "sweet", ("lemon", "cherry")),
    ("case", "pens", "pen", ("black", "blue")),
    ("bowl", "apples", "apple", ("red", "green")),
    ("tub", "beads", "bead", ("silver", "gold")),
)


# ---- Choosing --------------------------------------------------------

def need(condition):
    """An unlucky draw: try again."""
    if not condition:
        raise ValueError("redraw")


def pick(rng, authored, options):
    return authored if rng is None else rng.choice(list(options))


def chosen(rng, authored, make, tries=300):
    """Set A's values, or the first fresh ones that make(rng) accepts."""
    if rng is None:
        return authored
    for _ in range(tries):
        try:
            return make(rng)
        except ValueError:
            continue
    raise ValueError("redraw")


def name(rng, authored):
    return pick(rng, authored, NAMES)


# ---- Numbers as text -------------------------------------------------

def dec(value):
    """An exact decimal: 0.35, 7.5, 12."""
    value = F(value)
    for places in range(7):
        scaled = value * 10 ** places
        if scaled.denominator == 1:
            return "%.*f" % (places, value.numerator / value.denominator)
    raise ValueError("Not a terminating decimal: %s" % value)


def percent(value):
    return dec(F(value) * 100) + "%"


def over(top, bottom):
    """An unsimplified fraction."""
    return "%d/%d" % (top, bottom)


def big(number):
    return "{:,}".format(number)


def an(word):
    return ("an " if word[0] in "aeiou8" else "a ") + word


def whole(value):
    need(F(value).denominator == 1)
    return int(value)


def hundredths(rng, low, high, step=5):
    return F(rng.randrange(low, high + 1, step), 100)


# ---- Pictures --------------------------------------------------------

def picture(study, shared=False, above=False, **data):
    figure = {"kind": "probability", "study": study}
    figure.update(data)
    if shared:
        figure["shared"] = True
    if above:
        figure["above"] = True
    return figure


def part(share, inside="", under="", look="green"):
    """One part of a strip. look "hidden" has a dashed edge."""
    return {"share": float(share), "inside": inside, "under": under, "look": look}


def strip(parts, total="", **more):
    return picture("strip", parts=parts, total=total, **more)


def table(rows, shared=False, above=False, header_width=None):
    figure = {"kind": "averages_table", "rows": rows, "header_row": True,
              "header_column": True}
    if header_width:
        figure["header_width"] = header_width
    if shared:
        figure["shared"] = True
    if above:
        figure["above"] = True
    return figure


def bag(rng, authored, size, largest, different=True):
    """The counters of a bag, mixed up. Colours have different counts."""
    def make(rng):
        counts = [rng.randint(2, largest) for _ in range(2)]
        counts.append(size - sum(counts))
        need(2 <= counts[2] <= largest)
        need(not different or len(set(counts)) == 3)
        items = [letter for letter, n in zip("RBG", counts) for _ in range(n)]
        rng.shuffle(items)
        return "".join(items)
    return chosen(rng, authored, make)


# ---- Questions -------------------------------------------------------

def question(code, prompt, result, steps=(), figure=None, worked=None):
    lines = [prompt] if isinstance(prompt, str) else list(prompt)
    item = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": lines[-1],
        "prompt": lines,
        "result": str(result),
        "teaching_steps": [words(step) for step in steps],
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def share_of(probability, number, noun):
    """Working for a percentage of a number: 15% of 80 from 10% and 5%."""
    p = F(probability) * 100
    answer = F(probability) * number
    if p.denominator == 1 and p > 10 and p % 10 == 5 and (
            F(number, 20).denominator == 1):
        tens = p - 5
        return ["%s = %d%%" % (dec(probability), p),
                "%d%% of %d is %s, and 5%% of %d is %s." % (
                    tens, number, dec(tens * number / 100), number,
                    dec(F(5 * number, 100))),
                "So %s %s" % (dec(answer), noun)]
    return ["%s × %d = %s" % (dec(probability), number, dec(answer))]


def build_up(probability, number, whole_name):
    """From one share to the whole: 15% is 12, 5% is 4, 100% is 80."""
    p = F(probability)
    if p.numerator != 1 and (100 % p.denominator or p.denominator > 20
                             or p.denominator in (8, 3, 7, 6)):
        unit = F(number, p.numerator)
        return ["%s of the %s is %d, so %s is %s." % (
                    p, whole_name, number, F(1, p.denominator), dec(unit)),
                "%d/%d is %d × %s = %s" % (p.denominator, p.denominator,
                                          p.denominator, dec(unit),
                                          dec(unit * p.denominator))]
    share = p * 100
    if share.denominator != 1:
        raise ValueError("redraw")
    step = gcd(int(share), 100)
    lines = ["%d%% of the %s is %d." % (share, whole_name, number)]
    if step != share:
        lines.append("%d%% is %d ÷ %d = %s" % (
            step, number, share / step, dec(F(number * step) / share)))
    lines.append("100%% is %s × %d = %s" % (
        dec(F(number * step) / share), 100 // step, dec(F(number) / p)))
    return lines
