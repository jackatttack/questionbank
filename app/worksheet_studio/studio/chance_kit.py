"""Probability pieces: bags, spinners, trials and trees, for any card or page.

Role: present · Part of: worksheet_studio/teaching_cards

Each one draws on a Canvas (card_ink.py), so it is real ink in GoodNotes and a
sharp picture in a PDF. See them all, with their names:

    RUN projects/questionbank/tools/card_kit.py

    tray           counters in a tray, lettered. Any may be faded or gone
    counter_row    counters in rows, by their letters, with no tray
    dial           a spinner with equal, lettered sections
    blocks         one block for each trial, or for each part of a whole
    trial_dots     one dot for each trial, filled when it happened
    history        one row of results, such as H T H
    tree           a two-stage tree from a probability_tree figure, with what
                   each route multiplies to
    word_tree      the same, with a word such as Win in each box, and room for
                   the chances beside the branches
    tries          up to so many tries, stopping at the first success

The counters come from probability_scene.py and the trees take the figures that
probability_trees.py makes, so these match the printed ladders.
"""
from fractions import Fraction
from math import cos, hypot, radians, sin

from . import probability_scene, scene_ink
from .card_ink import BLUE, GREEN, INK, MINT, PAPER, RED
from .card_kit import arrow

PALE = "879599"              # a route that is not wanted
BESIDE = 38                  # from a branch to the middle of its chance
EMPTY = "e2e8e5"             # a trial where it did not happen
SOLID = {"R": RED, "B": BLUE, "G": GREEN}


# ---- Bags --------------------------------------------------------------

def tray(c, x, y, items, size=1, wanted=None, gone=(), letter=19):
    """items is "RRB". wanted keeps those colours and fades the rest. gone has
    the places of counters that were taken out: their gap stays."""
    fig = probability_scene.counters(dict(items=items, wanted=wanted))
    at = scene_ink.draw(c, fig, x, y, size,
                        leave=["counter_%d" % i for i in gone])
    per_row = {8: 4, 12: 6}.get(len(items), probability_scene.PER_ROW)
    pad = 2 + probability_scene.EDGE + probability_scene.RADIUS
    for i, colour in enumerate(items):
        if i in gone:
            continue
        row, column = divmod(i, per_row)
        lit = wanted is None or colour in wanted
        c.text(*at((pad + column * probability_scene.STEP,
                    pad - 1 + row * probability_scene.STEP)), colour, letter,
               PAPER if lit and colour != "G" else INK, bold=True)


def counter_row(c, x, y, items, across, step=50, down=49, radius=19):
    """x, y is the middle of the first one."""
    for i, letter in enumerate(items):
        u, v = x + i % across * step, y + i // across * down
        c.circle(u, v, radius, SOLID[letter], SOLID[letter])
        c.text(u, v, letter, radius * .64, PAPER)


# ---- Spinners ----------------------------------------------------------

def dial(c, x, y, radius, sections, lit="", colour=RED):
    """sections is "ABCR", one letter for each equal part, going clockwise
    from the right. lit has the letters to shade."""
    share = 360 / len(sections)

    def rim(degrees, far=1):
        return (x + radius * far * cos(radians(degrees)),
                y + radius * far * sin(radians(degrees)))
    for i, letter in enumerate(sections):
        edge = [rim(share * (i + part / 90)) for part in range(91)]
        if letter in lit:
            spokes = [point for pair in zip(edge, [(x, y)] * 91) for point in pair]
            # GoodInk needs a repeated point at each turn, or smoothing
            # shortens the spokes at both the centre and the rim.
            corners = [point for point in spokes for _ in range(2)]
            c.path(corners, colour, max(2, radius * share * .00024))
        c.path(edge, INK, 2)
    for i, letter in enumerate(sections):
        c.line(x, y, *rim(share * i), INK, 2)
        c.text(*rim(share * (i + .5), .65), letter, radius * .23,
               PAPER if letter in lit else BLUE, bold=True)
    c.circle(x, y, 5, INK, INK)


# ---- Trials ------------------------------------------------------------

def blocks(c, x, y, colours, wide=21, high=42, step=25, letters="", size=16):
    """One block for each colour given. letters puts one on each."""
    for i, colour in enumerate(colours):
        c.box(x + i * step, y, wide, high, colour)
        if letters:
            c.text(x + i * step + wide / 2, y + high / 2, letters[i], size,
                   INK if colour == EMPTY else PAPER)


def out_of(part, whole, colour=RED):
    """Colours for blocks: so many that happened, then the rest."""
    return [colour] * part + [EMPTY] * (whole - part)


def trial_dots(c, x, y, part, whole, across=8, step=32, down=29, radius=11,
               colour=GREEN):
    """The filled ones are spread about, as chance would. They are not in
    order, and there are exactly part of them."""
    stride = next(n for n in (37, 41, 43, 47) if whole % n)
    for i in range(whole):
        happened = i * stride % whole < part
        c.circle(x + i % across * step, y + i // across * down, radius,
                 colour if happened else "b6c4c0",
                 colour if happened else PAPER)


def history(c, x, y, results, step=75, radius=28, size=23, wanted=False):
    """x, y is the middle of the first result. wanted puts mint behind it."""
    if wanted:
        c.box(x - radius - 15, y - radius - 14,
              step * (len(results) - 1) + 2 * radius + 30, 2 * radius + 28, MINT)
    for i, result in enumerate(results):
        colour = GREEN if result == "H" else RED
        c.circle(x + i * step, y, radius, colour, PAPER, 2)
        c.text(x + i * step, y, result, size, colour, bold=True)


# ---- Trees -------------------------------------------------------------

def product(figure, route):
    """The chances along a route, and what they multiply to, in the size of
    the whole that they make: 12/25, not simplified."""
    along = [Fraction(figure["branches"][route[:i + 1]])
             for i in range(len(route))]
    total = Fraction(1)
    for chance in along:
        total *= chance
    return along, total


def tree(c, figure, x, y, wide=309, high=366, products=True, tones=None):
    """Two stages. x, y is where it starts, and wide reaches the last results.
    The routes in the figure are lit, and the others are pale. tones gives
    each lit route a colour of its own, such as {"WM": GREEN, "MW": RED}, and
    then the chances sit beside the branches."""
    names = [name for name in figure["branches"] if len(name) == 2]
    lit = set(figure["routes"])
    gap = high / (len(names) - 1)
    place = {"": (x, y)}
    for i, route in enumerate(names):
        place[route] = x + wide, y - high / 2 + gap * i
    for first in dict.fromkeys(route[0] for route in names):
        ends = [place[route][1] for route in names if route[0] == first]
        place[first] = x + wide * .5, sum(ends) / len(ends)

    def tone(name):
        if tones:
            return next((tones[route] for route in tones
                         if route.startswith(name)), PALE)
        return GREEN if any(route.startswith(name) for route in lit) else PALE
    if products:
        for route in names:
            u, v = place[route]
            wanted = route in lit
            colour = GREEN if wanted else PALE
            if wanted:
                c.box(u + 29, v - 49, 195, 98, MINT)
            c.text(u + 126, v - 23, route, 18, colour, bold=wanted)
            along, total = product(figure, route)
            for far, chance in zip((55, 115, 194), (*along, total)):
                c.fraction(u + far, v + 17, chance.numerator,
                           chance.denominator, 13, colour, 30)
            for far, sign in ((85, "×"), (150, "=")):
                c.text(u + far, v + 17, sign, 15, colour)
    ends = [name for name in place if name]
    for name in ends:
        (u, v), (p, q) = place[name[:-1]], place[name]
        colour = tone(name)
        c.loose([(u, v), (p, q)], colour, 1.7 if colour == PALE else 3)
        middle, height = (u + p) / 2, (v + q) / 2
        if tones:
            height += BESIDE if q > v else -BESIDE
        else:
            c.box(middle - 20, height - 27, 40, 54, PAPER)
        c.fraction(middle, height, *figure["branches"][name].split("/"), 14,
                   colour, 28)
    for name in ends:
        c.circle(*place[name], 20, BLUE, PAPER)
        c.text(*place[name], name[-1], 16, BLUE, bold=True)
    return place


def word_tree(c, figure, words, stages, top=218, high=342):
    """Two stages with whole words, for a card. words is {"W": "Win"} and
    stages heads the two columns. A wanted route is green all the way to what
    it multiplies to. The others stay dark enough to read."""
    names = [name for name in figure["branches"] if len(name) == 2]
    lit = set(figure["routes"])
    wide, across = 70, (28, 152, 310)          # start, first results, second
    place = {route: (across[2], top + high * i / (len(names) - 1))
             for i, route in enumerate(names)}
    for first in dict.fromkeys(route[0] for route in names):
        ends = [place[route][1] for route in names if route[0] == first]
        place[first] = across[1], sum(ends) / len(ends)
    place[""] = across[0], top + high / 2

    def wanted(name):
        return any(route.startswith(name) for route in lit)
    for x, stage in zip(across[1:], stages):
        c.text(x, top - 54, stage, 19, BLUE)
    ends = [name for name in place if name]
    for name in ends:
        (u, v), (p, q) = place[name[:-1]], place[name]
        a, b = u + (wide / 2 if len(name) > 1 else 0), p - wide / 2
        colour = GREEN if wanted(name) else INK
        c.loose([(a, v), (b, q)], colour, 4.5 if wanted(name) else 1.8)
        # The chance goes off to the side, square to the branch.
        off = (BESIDE - 3) / hypot(b - a, q - v) * (1 if q > v else -1)
        c.fraction((a + b) / 2 - off * (q - v), (v + q) / 2 + off * (b - a),
                   *figure["branches"][name].split("/"), 16, colour, 26)
    for name in ends:
        p, q = place[name]
        c.box(p - wide / 2, q - 19, wide, 38, MINT if wanted(name) else PAPER)
        c.text(p, q, words[name[-1]], 20, GREEN if wanted(name) else INK,
               bold=wanted(name))
    for route in names:
        y, colour = place[route][1], GREEN if route in lit else INK
        if route in lit:
            c.box(356, y - 34, 236, 68, MINT)
        along, total = product(figure, route)
        for x, chance, bar in zip((386, 456, 540), (*along, total), (34, 34, 44)):
            c.fraction(x, y, chance.numerator, chance.denominator, 17, colour, bar)
        for x, sign in ((421, "×"), (497, "=")):
            c.text(x, y, sign, 17, colour)


def tries(c, x, y, count, success, step=140, high=138, letter="S",
          words=("Try", "Fail", "End")):
    """A line of tries. Each success leaves it, and only failing goes on.
    success is the chance each time. x, y is the first try."""
    good, bad = "%s" % success, "%s" % (1 - success)
    for i in range(count):
        u = x + i * step
        c.text(u, y - high - 62, "%s %d" % (words[0], i + 1), 17, BLUE)
        c.circle(u, y, 6, BLUE, BLUE)
        arrow(c, u, y - 12, u, y - high + 25, GREEN)
        c.circle(u, y - high, 23, GREEN, GREEN)
        c.text(u, y - high, letter, 17, PAPER, bold=True)
        c.text(u + 41, y - 65, good, 15, GREEN)
        arrow(c, u + 10, y, u + step - 13, y, RED)
        c.text(u + step / 2, y - 37, words[1], 15, RED)
        c.text(u + step / 2, y + 35, bad, 15, RED)
    c.text(x + count * step + 28, y, words[2], 17, RED)
