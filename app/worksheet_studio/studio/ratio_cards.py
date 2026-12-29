"""Ratio: the cards, and the facts pages behind them.

Role: present · Part of: worksheet_studio/teaching_cards

Every number comes from questionbank/ratio_cards.py, and every answer is worked
out from it here. The first part of a ratio is green and the second is orange,
all the way from counters, through piles of money, to tiles that each hold k.
A label sits straight above what it names. The drawings are in ratio_kit.py and
the moves are in card_kit.py.
"""
from fractions import Fraction
from math import gcd

from questionbank import ratio_cards as ratio

from .card_ink import BLUE, FOREST, GOLD, GREEN, RED
from .card_kit import RUST, Moves, arrow, bracket, moving, over, question_page, result
from .ratio_kit import LIGHT, fours, money, row_of, tiles

BOTH = (GREEN, RED)
WORDS = {4: "Four", 9: "nine", 13: "thirteenths"}


def say(c, y, words, colour=BLUE, size=23, x=300, room=515):
    c.text(x, y, words, size, colour, room, True)


def written(pair):
    return " : ".join(map(str, pair))


def simplest(pair):
    return tuple(part // gcd(*pair) for part in pair)


# ---- Counters ----------------------------------------------------------

def counters_whole_back(c):
    green, orange = ratio.BAG
    whole = green + orange
    first, step = 60, 40
    last = first + step * (whole - 1)
    change = first + step * green - step / 2
    for y in (190, 436):
        row_of(c, first, y, green, GREEN)
        row_of(c, first + step * green, y, orange, RED)
    bracket(c, first - 18, change - 4, 224, GREEN, -10)
    bracket(c, change + 4, last + 18, 224, RED, -10)
    say(c, 256, "%d green" % green, GREEN, 22, (first + change) / 2 - 8, 150)
    say(c, 256, "%d orange" % orange, RED, 22, (change + last) / 2 + 8, 300)
    say(c, 326, "Green : orange = %s" % written(ratio.BAG))
    bracket(c, first - 18, last + 18, 470, BLUE, -10)
    say(c, 509, "%d + %d = %d counters altogether" % (green, orange, whole))
    say(c, 583, "%d of the %d are green" % (green, whole), GREEN)
    result(c, "%s %s" % (WORDS[green], WORDS[whole]),
           "The other %s %s are orange." % (WORDS[orange], WORDS[whole]),
           "The bottom counts all %d counters." % whole)
    c.fraction(497, 737, str(green), str(whole), 20, GOLD, 42)


def same_groups_back(c):
    greens, oranges = 82, 270
    middles = [x + 41 * (many - 1) / 2
               for x, many in zip((greens, oranges), ratio.GROUP)]
    for x, many, name, colour in zip(middles, ratio.AMOUNTS,
                                     ("green", "orange"), BOTH):
        say(c, 151, "%d %s" % (many, name), colour, 23, x, 200)
    for i in range(ratio.GROUPS):
        y = 218 + i * 101
        c.box(45, y - 41, 510, 82, "eef3ed")
        row_of(c, greens, y, ratio.GROUP[0], GREEN, 41, 15)
        row_of(c, oranges, y, ratio.GROUP[1], RED, 41, 15)
        c.line(237, y - 32, 237, y + 32, BLUE, 2)
    say(c, 516, "%d groups. Read just one." % ratio.GROUPS)
    for x, many, one, colour in zip(middles, ratio.AMOUNTS, ratio.GROUP, BOTH):
        say(c, 585, "%d ÷ %d = %d" % (many, ratio.GROUPS, one), colour, 25, x, 220)
    result(c, written(ratio.GROUP),
           "Only 1 divides both %d and %d." % ratio.GROUP,
           "Divide both numbers by %d." % ratio.GROUPS)


def add_green_back(c):
    green, orange = ratio.AMOUNTS
    after = (green + ratio.MORE, orange)
    step, size = 62, ratio.GROUPS
    for name, top, counts in (("Before", 150, ratio.AMOUNTS), ("After", 377, after)):
        say(c, top, name, BLUE, 23, 103, 120)
        for i, (many, colour) in enumerate(zip(counts, BOTH)):
            y = top + 58 + 70 * i
            for box in range(many // size):
                x = 75 + step * box
                c.box(x - 27, y - 27, 54, 54, LIGHT[colour])
                row_of(c, x - 16, y, size, colour, 16, 6)
            say(c, y, str(many), colour, 25, 538, 60)
    first, last = green // size, after[0] // size - 1
    bracket(c, 75 + step * first - 27, 75 + step * last + 27, 398, GREEN)
    say(c, 373, "%d more" % ratio.MORE, GREEN, 20,
        75 + step * (first + last) / 2, 130)
    common = gcd(*after)
    say(c, 590, "%s     ÷ %d     →     %s" % (
        written(after), common, written(simplest(after))))
    result(c, written(simplest(after)),
           "%d + %d = %d counters altogether." % (*after, sum(after)),
           "All %d orange counters stay put." % orange)


# ---- Piles of money ----------------------------------------------------

def money_picture(c, known, y):
    """Both rows of piles, with the ones that make £120 lit and measured."""
    one, two = ratio.SHARES
    x, step, down = 156, 78, 106
    lit = {"total": (range(one), range(two)), "one": (range(one), ()),
           "extra": ((), range(one, two))}[known]
    for i, (name, many, colour) in enumerate(zip(("Ava", "Ben"),
                                                 ratio.SHARES, BOTH)):
        say(c, y + down * i, name, colour, 22, 69, 84)
        money(c, x, y + down * i, many, colour, lit[i], step)
    amount = "£%d" % ratio.MONEY
    if known == "total":
        c.path([point for point in ((507, y - 34), (521, y - 34), (521, y + 140),
                                    (507, y + 140)) for _ in range(2)], BLUE, 3)
        say(c, y + down / 2, amount, BLUE, 19, 558, 62)
    elif known == "one":
        bracket(c, x - 36, x + step * (one - 1) + 36, y - 50, BLUE)
        say(c, y - 78, amount, BLUE, 23, x + step * (one - 1) / 2, 150)
    else:
        bracket(c, x + step * one - 36, x + step * (two - 1) + 36,
                y + down - 50, BLUE)
        say(c, y + down - 78, amount, BLUE, 23, x + step * (one + two - 1) / 2, 140)
        for i in range(one):
            c.line(x + step * i, y + 36, x + step * i, y + down - 32, "82a6aa", 2)


def money_back(known, count, check):
    def draw(c):
        pile = ratio.ONE_PILE[known]
        ava, ben = (part * pile for part in ratio.SHARES)
        money_picture(c, known, 226)
        say(c, 446, count, BLUE, 24)
        say(c, 517, "One pile = £%d ÷ %d = £%d" % (
            ratio.MONEY, ratio.PILES[known], pile), BLUE, 25)
        for x, part, colour in zip((158, 442), ratio.SHARES, BOTH):
            say(c, 592, "%d × £%d = £%d" % (part, pile, part * pile),
                colour, 22, x, 254)
        result(c, "Ava £%d     Ben £%d" % (ava, ben),
               check % dict(ava=ava, ben=ben, pile=pile, last=ratio.SHARES[1],
                            all=ratio.MONEY),
               "Every pile is worth the same.")
    return draw


# ---- One pile is k -----------------------------------------------------

def pile_k_back(c):
    one, two = ratio.LETTERS
    x, step = 111, 67
    for i, (name, many, colour) in enumerate(zip("xy", ratio.LETTERS, BOTH)):
        say(c, 186 + 99 * i, name, colour, 27, 57, 60)
        tiles(c, x, 186 + 99 * i, many, colour, step=step, size=24)
    for i in range(one):
        c.line(x + step * i, 220, x + step * i, 251, BLUE, 1.4)
    left, right = x + step * one - 29, x + step * (two - 1) + 29
    bracket(c, left, right, 337, RED, -10)
    say(c, 372, str(ratio.GAP), RED, 25, (left + right) / 2, 90)
    many = two - one
    say(c, 372, "%dk − %dk = %dk" % (two, one, many), BLUE, 23, 183, 260)
    m = Moves(c)
    a = m.row(453, [moving(str(many)), "k", "=", str(ratio.GAP)], 25, eq=275)
    b = m.row(570, ["k", "=", over(str(ratio.GAP), moving(str(many))), "=",
                    str(ratio.K)], 24, eq=275)
    m.drop(a[0], b[2].bottom[0])
    low, high = one * ratio.K, two * ratio.K
    result(c, "x = %d     y = %d" % (low, high),
           "%d − %d = %d" % (high, low, ratio.GAP),
           "%d × %d and %d × %d" % (one, ratio.K, two, ratio.K))


def match_blues_back(c):
    (green, blue), (again, orange) = ratio.GREEN_BLUE, ratio.BLUE_ORANGE
    same = blue * again // gcd(blue, again)
    first, second = same // blue, same // again
    columns = 121, 300, 479
    for x, name, colour in zip(columns, ("Green", "Blue", "Orange"),
                               (GREEN, BLUE, RED)):
        say(c, 158, name, colour, 22, x, 150)

    def block(x, y, across, down, colour, step):
        for i in range(down):
            row_of(c, x - step * (across - 1) / 2, y + 45 * i, across, colour,
                   step, 14)
    block(columns[0], 212, green, first, GREEN, 44)
    block(columns[1], 212, blue, first, BLUE, 44)
    block(columns[1], 415, again, second, BLUE, 44)
    block(columns[2], 415, orange, second, RED, 34)
    under = 212 + 45 * first - 4, 415 + 45 * second - 4
    for x, y, many, colour in (
            (columns[0], under[0], green * first, GREEN),
            (columns[1], under[0], same, BLUE), (columns[1], under[1], same, BLUE),
            (columns[2], under[1], orange * second, RED)):
        say(c, y, str(many), colour, 24, x, 80)
    say(c, 257, "%d lots of %s" % (first, written(ratio.GREEN_BLUE)), GREEN, 20,
        columns[2], 165)
    say(c, 437, "%d lots of %s" % (second, written(ratio.BLUE_ORANGE)), RED, 20,
        columns[0], 165)
    say(c, 592, "Both rows show the same %d blues." % same, BLUE, 22)
    result(c, written((green * first, same, orange * second)),
           "%s = %s     and     %s = %s" % (
               written((green * first, same)), written(ratio.GREEN_BLUE),
               written((same, orange * second)), written(ratio.BLUE_ORANGE)),
           "Count the blues once.")


# ---- One start, three changes ------------------------------------------

FIRST, STEP, LAST = 65, 78, 535              # stacks fill in from both ends


def four_row(c, y, counts, name):
    say(c, y - 100, name, BLUE, 18, 300, 140)
    green, orange = (many // ratio.FOUR for many in counts)
    for many, stacks, word, colour, start, step in (
            (counts[0], green, "green", GREEN, FIRST, STEP),
            (counts[1], orange, "orange", RED, LAST, -STEP)):
        say(c, y - 50, "%d %s" % (many, word), colour, 22,
            start + step * (stacks - 1) / 2, 170)
        fours(c, start, y, stacks, colour, step)


def change_back(more, rule, picture):
    def draw(c):
        after = tuple(map(sum, zip(ratio.START, more)))
        four_row(c, 250, ratio.START, "Before")
        picture(c)
        four_row(c, 512, after, "After")
        say(c, 598, "%d green + %d orange = %d" % (*after, sum(after)))
        result(c, written(simplest(after)), rule,
               "%s     Divide both by %d." % (written(after), gcd(*after)))
    return draw


def green_arrives(c):
    x = FIRST + STEP * (ratio.START[0] // ratio.FOUR)
    arrow(c, x, 280, x, 432, GREEN)
    say(c, 350, "%d green go in" % ratio.FOUR, GREEN, 23, 350, 220)


def orange_leaves(c):
    x = LAST - STEP * (ratio.START[1] // ratio.FOUR - 1)
    arrow(c, x, 281, x, 372, RED)
    say(c, 330, "%d orange come out" % ratio.FOUR, RED, 23, 431, 240)
    fours(c, x, 512, 1, RED, gone=True)


def orange_turns(c):
    start = LAST - STEP * (ratio.START[1] // ratio.FOUR - 1)
    end = FIRST + STEP * (ratio.START[0] // ratio.FOUR)
    Moves(c).bend((start, 281), (start - 3, 370), (end + 5, 432), BLUE)
    say(c, 325, "%d fewer orange" % ratio.FOUR, RED, 20, 432, 214)
    say(c, 362, "%d more green" % ratio.FOUR, GREEN, 20, 128, 205)


# ---- Changing jars -----------------------------------------------------

def jars(c, y, down, step, high, size):
    for i, (name, many, colour) in enumerate(zip("AB", ratio.JARS, BOTH)):
        say(c, y + down * i, name, colour, 24, 54, 60)
        tiles(c, 86 + step / 2, y + down * i, many, colour, "k", step, high, size)


def level_jars_back(c):
    one, two = ratio.JARS
    many = two - one
    pile = ratio.FILL // many
    assert pile * many == ratio.FILL
    jars(c, 189, 96, 94, 70, 26)
    left = 86 + 94 * one + 6
    bracket(c, left, 86 + 94 * two - 6, 205, GREEN, -12)
    say(c, 171, "%d extra beads" % ratio.FILL, GREEN, 22, (left + 550) / 2, 255)
    m = Moves(c)
    a = m.row(386, [moving("%dk" % one), "+ %d" % ratio.FILL, "=", "%dk" % two],
              25, eq=303)
    b = m.row(487, [str(ratio.FILL), "=", "%dk" % two, moving("− %dk" % one)],
              25, eq=303)
    m.carry(a[0], b[3])
    say(c, 586, "%d = %dk     so     k = %d" % (ratio.FILL, many, pile), FOREST, 25)
    result(c, "A had %d. B had %d." % (one * pile, two * pile),
           "%d + %d = %d" % (one * pile, ratio.FILL, two * pile),
           "One pile holds %d beads." % pile)


def one_jar_back(c):
    (one, two), (top, bottom), more = ratio.JARS, ratio.AFTER, ratio.BEADS
    many = top * two - bottom * one
    pile = bottom * more // many
    assert pile * many == bottom * more
    jars(c, 163, 66, 47, 48, 19)
    say(c, 163, "+ %d" % more, GREEN, 22, 86 + 47 * one + 40, 80)
    say(c, 163, "%dk + %d" % (one, more), GREEN, 23, 468, 150)
    say(c, 229, "%dk" % two, RED, 23, 468, 150)
    m = Moves(c)
    m.row(316, [over("%dk + %d" % (one, more), "%dk" % two), "=",
                over(str(top), str(bottom))], 22, eq=298)
    m.row(408, ["%d(%dk + %d)" % (bottom, one, more), "=",
                "%d × %dk" % (top, two)], 23, eq=298)
    a = m.row(482, [moving("%dk" % (bottom * one)), "+ %d" % (bottom * more), "=",
                    "%dk" % (top * two)], 23, eq=298)
    b = m.row(589, [str(bottom * more), "=", "%dk" % (top * two),
                    moving("− %dk" % (bottom * one))], 23, eq=298)
    m.carry(a[0], b[3])
    after = one * pile + more, two * pile
    result(c, "A had %d. B had %d." % (one * pile, two * pile),
           "Add %d to A.     %s = %s" % (more, written(after), written(ratio.AFTER)),
           "%d = %dk     so     k = %d" % (bottom * more, many, pile))


def move_beads_back(c):
    one, two = ratio.MOVE
    whole, crossing = one + two, one - two
    pile = ratio.MOVED // crossing
    for y, first in ((212, one), (432, two)):
        name = "Before" if first == one else "After"
        say(c, y - 60, "%s     %s" % (name, written((first, whole - first))), BLUE,
            21, 135, 220)
        tiles(c, 76, y, first, GREEN)
        tiles(c, 76 + 64 * first, y, whole - first, RED)
    for i in range(two, one):
        arrow(c, 76 + 64 * i, 252, 76 + 64 * i, 392, BLUE)
    say(c, 318, "%d beads" % ratio.MOVED, BLUE, 22, 160, 139)
    say(c, 318, "A to B", BLUE, 22, 440, 147)
    say(c, 519, "%d piles = %d beads" % (crossing, ratio.MOVED))
    say(c, 589, "k = %d ÷ %d = %d" % (ratio.MOVED, crossing, pile), BLUE, 25)
    a, b = one * pile, two * pile
    assert (a - ratio.MOVED, b + ratio.MOVED) == (b, a)
    result(c, "A had %d. B had %d." % (a, b),
           "%d − %d = %d     and     %d + %d = %d" % (
               a, ratio.MOVED, b, b, ratio.MOVED, a),
           "%d piles before. %d piles after." % (whole, whole))


def mix_paint_back(c):
    tins = [[litres * part // sum(parts) for part in parts]
            for parts, litres in ratio.TINS]
    assert all(sum(tin) == litres for tin, (_, litres) in zip(tins, ratio.TINS))
    for i, (name, (parts, litres), (blue, white)) in enumerate(
            zip("AB", ratio.TINS, tins)):
        y = 226 + 140 * i
        x = 300 - 27 * (blue + white - 1)
        say(c, y - 57, "Tin %s     %d litres     %s" % (
            name, litres, written(parts)), BLUE, 22)
        for place in range(blue + white):
            c.circle(x + 54 * place, y, 21, BLUE, BLUE if place < blue else None, 2.5)
    say(c, 423, "Each circle is 1 litre", BLUE, 18)
    totals = tuple(sum(tin[i] for tin in tins) for i in (0, 1))
    for i, (x, name) in enumerate(((154, "Blue"), (446, "White"))):
        say(c, 480, name, BLUE, 22, x, 200)
        say(c, 533, "%d + %d = %d" % (tins[0][i], tins[1][i], totals[i]), BLUE, 25,
            x, 230)
    say(c, 599, "%d litres blue and %d litres white" % totals, BLUE, 22)
    result(c, written(simplest(totals)),
           "%d + %d = %d litres altogether." % (*totals, sum(totals)),
           "%s     Divide both by %d." % (written(totals), gcd(*totals)))


# ---- Algebra -----------------------------------------------------------

def keep_bracket_back(c):
    more, times, (top, bottom) = ratio.BRACKET
    x = bottom * more // (top * times - bottom)
    assert bottom * (x + more) == top * times * x
    m = Moves(c)
    m.row(190, [over("x + %d" % more, "%dx" % times), "=",
                over(str(top), str(bottom))], 28, eq=310)
    m.row(318, ["%d(x + %d)" % (bottom, more), "=", "%d × %dx" % (top, times)],
          28, eq=310)
    a = m.row(425, [moving("%dx" % bottom), "+ %d" % (bottom * more), "=",
                    "%dx" % (top * times)], 28, eq=310)
    b = m.row(568, [str(bottom * more), "=", "%dx" % (top * times),
                    moving("− %dx" % bottom)], 28, eq=310)
    m.carry(a[0], b[3])
    result(c, "x = %d" % x,
           "%s = %s" % (written((x + more, times * x)), written(ratio.BRACKET[2])),
           "The %d multiplies both terms in the bracket." % bottom)


def build_fraction_front(c):
    say(c, 330, "x : y = %s" % written(ratio.BUILD), GOLD, 44)
    say(c, 418, "x and y are positive.", GOLD, 30)
    c.fraction(300, 545, "2x + y", "x + 2y", 32, GOLD, 170)


def build_fraction_back(c):
    x, y = ratio.BUILD
    say(c, 153, "x = %dk" % x, GREEN, 25, 158, 200)
    say(c, 153, "y = %dk" % y, RED, 25, 439, 200)
    totals = []
    for row, words, groups in ((275, "2x + y", ((x, GREEN), (x, GREEN), (y, RED))),
                               (412, "x + 2y", ((x, GREEN), (y, RED), (y, RED)))):
        totals.append(sum(many for many, _ in groups))
        say(c, row - 52, words, BLUE, 22, 300, 160)
        at = 300 - (38 * totals[-1] + 14 * (len(groups) - 1)) / 2 + 19
        for many, colour in groups:
            tiles(c, at, row, many, colour, "k", 38, 46, 18)
            at += 38 * many + 14
    value = Fraction(*totals)
    Moves(c).row(552, [
        over("2x + y", "x + 2y"), "=", over(*("%dk" % part for part in totals)),
        "=", over(*map(str, totals)), "=",
        over(str(value.numerator), str(value.denominator))], 23)
    assert value == Fraction(3, 4)
    result(c, "Three quarters", "Try x = %d and y = %d. You get %d over %d." % (
        x, y, *totals), "The same k cancels top and bottom.")


def letters_apart_back(c):
    first, taken, other = ratio.APART
    many = other + taken
    m = Moves(c)
    a = m.row(150, ["%dx" % first, moving("− %dy" % taken), "=", "%dy" % other],
              25, eq=300)
    b = m.row(252, ["%dx" % first, "=", "%dy" % other, moving("+ %dy" % taken)],
              25, eq=300)
    m.carry(a[1], b[3])
    a = m.row(333, ["%dx" % first, "=", str(many), moving("y")], 25, eq=300)
    b = m.row(440, [over([moving(str(first)), "x"], moving("y")), "=", str(many)],
              23, eq=300)
    m.drop(a[3], b[0].bottom[0])
    end = m.row(581, [over("x", "y"), "=", over(str(many), moving(str(first)))],
                23, eq=300)
    four, under = b[0].top[0], end[2].bottom[0]
    # Out to the left of the fraction, round below it, and in from the right.
    c.path(curved([four.left, (four.x - 62, four.y + 26), (four.x - 58, 498),
                   (four.x + 40, 516), (under.x + 62, 517), (under.x + 84, 560)]),
           RUST, 3)
    m.bend((under.x + 84, 560), (under.x + 82, under.y + 4), under.right)
    result(c, "x : y = %s" % written((many, first)),
           "%d × %d − %d × %d = %d × %d" % (
               first, many, taken, first, other, first),
           "Move y underneath. Then move the %d." % first)


def curved(points, pieces=14):
    """A smooth line through every point."""
    points = [points[0]] + points + [points[-1]]
    found = []
    for a, b, c, d in zip(points, points[1:], points[2:], points[3:]):
        for i in range(pieces):
            t = i / pieces
            found.append(tuple(.5 * (
                2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t
                + (3 * q - p - 3 * r + s) * t ** 3)
                for p, q, r, s in zip(a, b, c, d)))
    return found + [points[-1]]


def area_to_length_back(c):
    unit, foot = 33, 440
    for x, side, colour in zip((146, 433), ratio.SIDES, BOTH):
        wide = unit * side
        say(c, 163, "%d squares" % side ** 2, colour, 22, x, 220)
        c.box(x - wide / 2, foot - wide, wide, wide, LIGHT[colour])
        for i in range(side + 1):
            c.line(x - wide / 2 + i * unit, foot - wide, x - wide / 2 + i * unit,
                   foot, colour, 1.6)
            c.line(x - wide / 2, foot - i * unit, x + wide / 2, foot - i * unit,
                   colour, 1.6)
        c.line(x - wide / 2, foot, x + wide / 2, foot, colour, 5)
        say(c, 487, "%d across" % side, colour, 22, x, 200)
        c.radical(x - 30, 571, str(side ** 2), 48, 27, colour)
        say(c, 571, "= %d" % side, colour, 27, x + 42, 70)
    one, two = ratio.SIDES
    result(c, "x : y = %s" % written(ratio.SIDES),
           "%d² : %d² = %s" % (one, two, written(ratio.SQUARES)),
           "Take the square root of each part.")


def all_pairs_back(c):
    one, two = ratio.PAIRS
    columns = (83, BLUE), (252, GREEN), (450, RED)
    for (x, colour), words in zip(columns, ("k", "x = %dk" % one, "y = %dk" % two)):
        say(c, 163, words, colour, 23, x, 160)
    c.line(39, 194, 561, 194, "b9d3c9", 2)
    pairs, k = [], 1
    while True:
        y = 165 + 85 * k
        stop = two * k >= ratio.LIMIT
        if stop:
            c.box(39, y - 36, 522, 72, LIGHT[RED])
        for (x, colour), number in zip(columns, (k, one * k, two * k)):
            say(c, y, str(number), colour, 26, x, 90)
        if stop:
            c.line(414, y + 21, 486, y - 21, RED, 3)
            break
        pairs.append((one * k, two * k))
        k += 1
    say(c, 595, "%d is not less than %d. Stop." % (two * k, ratio.LIMIT), RED, 22)
    result(c, "    ".join("(%d, %d)" % pair for pair in pairs),
           "%d and %d only share the factor 1, so k is whole." % (one, two),
           "%dk reaches the limit first." % two)


# ---- Facts pages -------------------------------------------------------

def which_piles(c):
    one, two = ratio.SHARES
    rows = (("Total", "total", range(one), range(two)),
            ("Ava’s share", "one", range(one), ()),
            ("Difference", "extra", (), range(one, two)))
    for i, (name, known, *lit) in enumerate(rows):
        y = 183 + 158 * i
        say(c, y + 23, name, BLUE, 21, 104, 170)
        for j, (many, colour) in enumerate(zip(ratio.SHARES, BOTH)):
            for place in range(many):
                c.circle(218 + 39 * place, y + 46 * j, 15, colour,
                         colour if place in lit[j] else None, 2)
        say(c, y + 23, "£%d ÷ %d" % (ratio.MONEY, ratio.PILES[known]), BLUE, 23,
            489, 160)
    result(c, "Find one pile first", "Then multiply to find each share.",
           "Ava and Ben share in the ratio %s." % written(ratio.SHARES))


def what_stays(c):
    green, orange = ratio.START
    four, step = ratio.FOUR, 11.5
    rows = (("Add %d green" % four, "still %d orange" % orange, RED, (four, 0)),
            ("Take out %d orange" % four, "still %d green" % green, GREEN, (0, -four)),
            ("Flip %d orange to green" % four, "still %d in total" % (green + orange),
             BLUE, (four, -four)))
    for i, (done, same, colour, more) in enumerate(rows):
        y = 219 + 155 * i
        say(c, y - 52, done, BLUE, 21, 150, 250)
        say(c, y - 52, same, colour, 21, 430, 230)
        after = tuple(map(sum, zip(ratio.START, more)))
        for x, counts in ((45, ratio.START), (327, after)):
            for down, many, ink in zip((-14, 14), counts, BOTH):
                row_of(c, x, y + down, many, ink, step, 4.8)
        arrow(c, 246, y, 298, y, BLUE)
    result(c, "Look for what stayed the same",
           "Start with %d green and %d orange each time." % ratio.START,
           "Each dot is one counter.")


# ---- Which goes where --------------------------------------------------

def no_bottoms_front(c):
    for x, (top, bottom) in zip((190, 410), ratio.BOTTOMS):
        c.fraction(x, 398, top, bottom, 46, GOLD, 80)
    say(c, 398, ":", GOLD, 50)


def no_bottoms_back(c):
    (a, b), (u, v) = ratio.BOTTOMS
    times = b * v // gcd(b, v)
    whole = a * times // b, u * times // v
    share = gcd(*whole)
    ends = (190, GREEN), (410, RED)
    for (x, colour), (top, bottom) in zip(ends, ratio.BOTTOMS):
        c.fraction(x, 188, top, bottom, 32, colour, 60)
    c.text(300, 262, "%d and %d both go into %d, so multiply both by %d." % (
        b, v, times, times), 18, BLUE, 540)
    for (x, colour), (top, bottom), side in zip(ends, ratio.BOTTOMS, (-80, 80)):
        arrow(c, x, 290, x, 346, colour)
        c.text(x + side, 318, "%d × %d/%d" % (times, top, bottom), 19, colour, 140)
    c.text(300, 456, "Now it's an ordinary ratio. Divide both by %d." % share, 18,
           BLUE, 540)
    for (x, colour), side in zip(ends, (-52, 52)):
        arrow(c, x, 482, x, 536, colour)
        c.text(x + side, 508, "÷ %d" % share, 19, colour)
    for y, size, pair in ((188, 34, None), (394, 42, whole),
                          (586, 46, [part // share for part in whole])):
        c.text(300, y, ":", size, BLUE, bold=True)
        for (x, colour), part in zip(ends, pair or ()):
            c.text(x, y, part, size, colour, bold=True)
    result(c, "%d : %d" % tuple(part // share for part in whole),
           "Multiply both parts by the same number. It's still the same ratio.",
           "Get rid of the bottoms first.")


def lines(*given):
    """The front of a card, from what a question gives."""
    return lambda c: [say(c, 398 + 92 * (i - (len(given) - 1) / 2), words, GOLD,
                          38, room=520) for i, words in enumerate(given)]


def names_front(names, pair, *more):
    """Two names, with their numbers straight underneath."""
    def draw(c):
        top = 398 - 46 * (1 + len(more))
        for y, words in ((top, names), (top + 78, pair)):
            for x, word in zip((203, 300, 397), (words[0], ":", words[1])):
                say(c, y, str(word), GOLD, 42, x, 170)
        for i, words in enumerate(more):
            say(c, top + 178 + 78 * i, words, GOLD, 36, room=520)
    return draw


def paint_front(c):
    for x, words in ((330, "Litres"), (478, "Blue : white")):
        say(c, 295, words, GOLD, 24, x, 170)
    for i, (name, (parts, litres)) in enumerate(zip("AB", ratio.TINS)):
        y = 380 + 100 * i
        for x, words in ((148, "Tin " + name), (330, str(litres)),
                         (478, written(parts))):
            say(c, y, words, GOLD, 40, x, 170)


def counters(pair, *more):
    return lines("%d green and %d orange" % pair, *more)


JARS = "A : B = " + written(ratio.JARS)
FRONTS = {
    "counters_whole": lines("%d green" % ratio.BAG[0], "%d orange" % ratio.BAG[1]),
    "no_bottoms": no_bottoms_front,
    "same_groups": lines("%d green counters" % ratio.AMOUNTS[0],
                         "%d orange counters" % ratio.AMOUNTS[1]),
    "share_total": names_front(("Ava", "Ben"), ratio.SHARES,
                               "They share £%d in total." % ratio.MONEY),
    "share_one": names_front(("Ava", "Ben"), ratio.SHARES,
                             "Ava gets £%d." % ratio.MONEY),
    "share_extra": names_front(("Ava", "Ben"), ratio.SHARES,
                               "Ben gets £%d more than Ava." % ratio.MONEY),
    "pile_k": lines("x : y = " + written(ratio.LETTERS), "y − x = %d" % ratio.GAP),
    "match_blues": lines("Green : blue = " + written(ratio.GREEN_BLUE),
                         "Blue : orange = " + written(ratio.BLUE_ORANGE)),
    "add_green": counters(ratio.AMOUNTS, "Add %d green counters." % ratio.MORE),
    "green_in": counters(ratio.START, "Add %d green counters." % ratio.FOUR),
    "orange_out": counters(ratio.START, "Take out %d orange counters." % ratio.FOUR),
    "orange_flip": counters(ratio.START,
                            "Flip %d orange counters to green." % ratio.FOUR),
    "level_jars": lines(JARS, "Add %d beads to A." % ratio.FILL,
                        "Now the jars hold equal numbers."),
    "one_jar": lines(JARS, "Add %d beads to A." % ratio.BEADS,
                     "Now A : B = %s." % written(ratio.AFTER)),
    "move_beads": lines("A : B = " + written(ratio.MOVE),
                        "Move %d beads from A to B." % ratio.MOVED,
                        "Now A : B = %s." % written(ratio.MOVE[::-1])),
    "mix_paint": paint_front,
    "keep_bracket": lines("(x + %d) : %dx = %s" % (
        *ratio.BRACKET[:2], written(ratio.BRACKET[2]))),
    "build_fraction": build_fraction_front,
    "letters_apart": lines("%dx − %dy = %dy" % ratio.APART, "x and y are positive."),
    "area_to_length": lines("x² : y² = " + written(ratio.SQUARES),
                            "x and y are positive."),
    "all_pairs": lines("x : y = " + written(ratio.PAIRS),
                       "Both are positive whole numbers.",
                       "Both are less than %d." % ratio.LIMIT),
}
BACKS = {
    "counters_whole": ("Which ones count as the whole?", counters_whole_back),
    "no_bottoms": ("Turn it into whole numbers", no_bottoms_back),
    "same_groups": ("Make identical groups", same_groups_back),
    "share_total": ("Count all the piles", money_back(
        "total", "%d + %d = %d piles" % (*ratio.SHARES, sum(ratio.SHARES)),
        "£%(ava)d + £%(ben)d = £%(all)d")),
    "share_one": ("Count Ava’s piles", money_back(
        "one", "Ava has %d piles" % ratio.SHARES[0],
        "£%(ben)d ÷ %(last)d = £%(pile)d per pile")),
    "share_extra": ("Count the extra piles", money_back(
        "extra", "%d − %d = %d piles" % (*ratio.SHARES[::-1], ratio.PILES["extra"]),
        "£%(ben)d − £%(ava)d = £%(all)d")),
    "pile_k": ("Call one pile k", pile_k_back),
    "match_blues": ("Make the blues match", match_blues_back),
    "add_green": ("Which colour stays the same?", add_green_back),
    "green_in": ("Only green changes", change_back(
        (ratio.FOUR, 0), "All %d orange counters stay put." % ratio.START[1],
        green_arrives)),
    "orange_out": ("Only orange changes", change_back(
        (0, -ratio.FOUR), "All %d green counters stay put." % ratio.START[0],
        orange_leaves)),
    "orange_flip": ("Four change colour", change_back(
        (ratio.FOUR, -ratio.FOUR), "There are still %d counters." % sum(ratio.START),
        orange_turns)),
    "level_jars": ("Fill the gap", level_jars_back),
    "one_jar": ("Only jar A changes", one_jar_back),
    "move_beads": ("The total stays the same", move_beads_back),
    "mix_paint": ("Count litres of each colour", mix_paint_back),
    "keep_bracket": ("Keep the bracket together", keep_bracket_back),
    "build_fraction": ("Build the top and bottom", build_fraction_back),
    "letters_apart": ("Get the x and y terms apart", letters_apart_back),
    "area_to_length": ("From area back to length", area_to_length_back),
    "all_pairs": ("When do we stop?", all_pairs_back),
}
SECOND = {}
PAGES = {"which_piles": which_piles, "what_stays": what_stays}


def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])
