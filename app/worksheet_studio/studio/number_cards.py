"""The illustrated Number teaching cards. Each drawing uses editable ink.

Role: present · Part of: worksheet_studio/teaching_cards

Card pairs share a header and paper. Each answer has its own composition.
Keep the fronts independent of the solution, even when drawing the prompt.
"""
from questionbank import factors_model, teaching_cards
from . import fraction_cards, percentage_cards, power_cards, share_cards, standard_cards
from . import surd_cards
from .card_ink import BLUE, GOLD, GREEN, INK, MINT, PAPER, RED
from .card_kit import (
    PEACH, RULE, Moves, arrow, bracket, givens, mixed, pieces, question_page,
    result, sum_line)


PEACH = "f9e2cf"
GOLD_INK = "d88a2b"       # strikes out what cancels

PROMPTS = {
    "build": ((400, "35% of £60", 71),),
    "reverse": ((340, "30% off", 71), (468, "Now £84", 54)),
    "primes": ((400, "87     89", 82),),
    "hcf": ((400, "36     90", 82),),
    "pick_powers": ((330, "A = 2⁴ × 5", 46), (458, "B = 2² × 5²", 46)),
    "interest": ((308, "£160", 71), (422, "50% a year", 32), (494, "4 years", 32)),
    "change": ((302, "£100", 71), (412, "Up 50%", 34), (490, "Then down 50%", 34)),
}


# The two fractions on a front, and what to do with them.
PAIRS = {
    "add_fractions": (3, 5, "+", 1, 4),
    "multiply": (2, 3, "×", 3, 5),
    "divide": (3, 5, "÷", 2, 3),
}


# ---- The cards ---------------------------------------------------------

def front(canvas, card):
    if card.key in FRONTS:
        return question_page(canvas, card, FRONTS[card.key])
    canvas.text(300, 116, card.title, 42, PAPER, bold=True)
    card_given(canvas, card)
    canvas.line(38, 680, 562, 680, "8cb2bf")
    for i, words in enumerate(card.question.splitlines()):
        canvas.text(300, 737 + 41*i, words, 19, PAPER)


def card_given(c, card):
    """What the question gives, in the middle of the page."""
    if card.key in surd_cards.BACKS:
        return surd_cards.BACKS[card.key][1](c, solved=False)
    if card.key in percentage_cards.BACKS:
        return percentage_cards.BACKS[card.key][1](c, solved=False)
    if card.key in FRONTS:
        givens(c, FRONTS[card.key])
    elif card.key in PAIRS:
        a, b, sign, d, e = PAIRS[card.key]
        c.fraction(175, 408, a, b, 68, GOLD, 102)
        c.text(300, 408, sign, 55, PAPER)
        c.fraction(425, 408, d, e, 68, GOLD, 102)
    elif card.key == "add_mixed":
        mixed(c, 160, 408, 1, 2, 3, 60, GOLD)
        c.text(300, 408, "+", 55, PAPER)
        mixed(c, 440, 408, 2, 1, 2, 60, GOLD)
    elif card.key == "rationalise":
        c.text(300, 352, 26, 84, GOLD)
        c.line(210, 412, 390, 412, GOLD, 6)
        c.radical(318, 482, 13, 100, 76, GOLD)
    elif card.key == "surds":
        c.radical(337, 408, "117", 165, 93, GOLD)
    else:
        for y, words, size in PROMPTS[card.key]:
            c.text(300, y, words, size, GOLD, bold=True)


def primes(c):
    c.text(300, 128, "A prime has exactly two positive factors, 1 and itself.", 13)
    for value in range(1, 101):
        x = 66 + 52 * ((value - 1) % 10)
        y = 183 + 42 * ((value - 1) // 10)
        prime = factors_model.is_prime(value)
        if prime:
            c.circle(x, y, 18, GREEN, GREEN)
        if value in (87, 89):
            c.circle(x, y, 20, RED)
        c.text(x, y, value, 14, PAPER if prime else INK, 30 if prime else 42, prime)
    c.text(147, 607, "1 has only one factor.", 12, RED, 220)
    c.circle(395, 607, 7, GREEN, GREEN)
    c.text(439, 607, "Prime", 13, GREEN)
    c.text(300, 688, "How far do I need to check?", 22, GOLD, bold=True)
    c.text(300, 721, "Try dividing by each prime up to and including the square root.", 12, PAPER)
    c.text(300, 751, "Check 2, 3, 5 and 7. None divides 89 exactly. 11² is already 121.", 12, PAPER)
    c.text(150, 795, "87 = 3 × 29", 21, PAPER)
    c.text(450, 795, "89 is prime", 21, "a5ebd6")


def hcf(c):
    left, middle, right = factors_model.venn_regions(36, 90)
    for x, number, values, colour, spare in (
            (166, 36, left + middle, BLUE, 0),
            (434, 90, middle + right, RED, 3)):
        c.text(x, 142, number, 41, colour, bold=True)
        for branch in range(2):
            centre = x + (-62 if branch == 0 else 62)
            a, b = values[2*branch:2*branch + 2]
            c.line(x, 175, centre, 197, colour)
            c.text(centre, 215, a*b, 23, colour)
            for i, value in enumerate((a, b)):
                end = centre + (-29 if i == 0 else 29)
                c.line(centre, 236, end, 259, colour)
                extra = 2*branch + i == spare
                c.circle(end, 279, 19, colour if extra else GREEN, colour if extra else MINT)
                c.text(end, 279, value, 18, PAPER if extra else GREEN)
    c.text(300, 319, "Put each matched pair in the middle once.", 13, GREEN)
    c.line(300, 338, 300, 401, GREEN)
    for sign in (-1, 1):
        c.line(300, 401, 300 + sign*6, 391, GREEN)
    for x, number, value, colour in ((218, 36, left[0], BLUE), (382, 90, right[0], RED)):
        c.circle(x, 493, 132, colour, width=2.5)
        c.text(148 if x < 300 else 452, 353, number, 19, colour)
        cx = 161 if x < 300 else 439
        c.circle(cx, 493, 29, colour, colour)
        c.text(cx, 493, value, 27, PAPER)
    for y, value in zip((438, 493, 548), middle):
        c.circle(300, y, 23, GREEN, MINT)
        c.text(300, y, value, 23, GREEN)
    c.line(300, 669, 300, 819, "7ba6b8")
    for x, title, rule, product, result in (
            (150, "HCF", "Multiply the middle", "2 × 3 × 3", factors_model.hcf(36, 90)),
            (450, "LCM", "Multiply all the factors", "2 × (2 × 3 × 3) × 5", factors_model.lcm(36, 90))):
        for y, text, size, colour in ((682, title, 22, GOLD), (718, rule, 13, PAPER),
                                      (752, product, 18, PAPER), (799, result, 34, GOLD)):
            c.text(x, y, text, size, colour, 266, colour == GOLD)


def pick_powers(c):
    """The same two numbers on the front, with their primes in columns."""
    for x, words in ((255, "2s"), (445, "5s")):
        c.text(x, 148, words, 24, BLUE, bold=True)
    for y, name, powers, least in ((205, "A", ("2⁴", "5"), 1),
                                   (290, "B", ("2²", "5²"), 0)):
        c.text(105, y, name, 32, BLUE, bold=True)
        for i, (x, power) in enumerate(zip((255, 445), powers)):
            c.box(x - 72, y - 34, 144, 68, MINT if i == least else PEACH)
            c.text(x, y, power, 34, GREEN if i == least else RED, bold=True)
    c.text(300, 350, "Green is the smaller power. Orange is the bigger one.", 17,
           INK, 530)
    c.line(52, 378, 548, 378, RULE, 2)
    for y, name, sum_, answer, why, colour in (
            (440, "HCF", "2² × 5", "= 20", "Both numbers have to have it.",
             GREEN),
            (554, "LCM", "2⁴ × 5²", "= 400",
             "There has to be enough for each number.", RED)):
        c.text(100, y, name, 32, colour, bold=True)
        c.text(292, y, sum_, 34, colour, bold=True)
        c.text(470, y, answer, 32, colour, bold=True)
        c.text(300, y + 46, why, 18, INK, 440)
    result(c, "HCF 20     LCM 400", "A = 80 and B = 100",
           "Smaller powers for the HCF. Bigger powers for the LCM.")


def multiply(c):
    rows, columns, wide, high = 3, 5, 68, 77        # thirds down, fifths across
    left, top = 130, 337
    for x, a, b, colour in ((88, 2, 3, BLUE), (222, 3, 5, RED),
                            (378, 6, 15, GREEN), (512, 2, 5, GREEN)):
        c.fraction(x, 184, a, b, 30, colour, 60)
    for x, op in ((155, "×"), (300, "="), (445, "=")):
        c.text(x, 184, op, 29)
    c.text(300, 265, "Where do the six pieces come from?", 13, GREEN)
    for j in range(rows):
        for k in range(columns):
            x, y = left + wide*k, top + high*j
            if j < 2 and k < 3:
                c.box(x, y, wide, high, GREEN)
                c.text(x + wide/2, y + high/2, 1 + k + 3*j, 22, PAPER)
            elif j < 2 or k < 3:
                c.box(x, y, wide, high, "dcebf1" if j < 2 else "f9e2cf")
    right, bottom = left + wide*columns, top + high*rows
    for j in range(rows + 1):
        c.line(left, top + high*j, right, top + high*j, INK)
    for k in range(columns + 1):
        c.line(left + wide*k, top, left + wide*k, bottom, INK)
    c.line(left, 318, left + 3*wide, 318, RED)
    for x in (left, left + 3*wide):
        c.line(x, 318, x, 328, RED)
    c.text(left + 1.5*wide, 301, "3 of 5 columns", 14, RED)
    c.line(115, top, 115, top + 2*high, BLUE)
    for y in (top, top + 2*high):
        c.line(115, y, 123, y, BLUE)
    c.text(67, 400, "2 of 3", 14, BLUE, 76)
    c.text(67, 428, "rows", 14, BLUE, 76)
    c.text(300, 608, "The overlap covers 6 of the 15 equal pieces.", 15, GREEN, bold=True)
    c.text(300, 687, "What if the bottoms already match?", 19, GOLD)
    for x, op, result, denominator in ((150, "+", 3, 5), (450, "×", 2, 25)):
        c.fraction(x - 87, 762, 1, 5, 21, PAPER, 37)
        c.text(x - 43, 762, op, 20, PAPER)
        c.fraction(x, 762, 2, 5, 21, PAPER, 37)
        c.text(x + 42, 762, "=", 20, PAPER)
        c.fraction(x + 86, 762, result, denominator, 21, GOLD, 40)


def add_fractions(c):
    for x, a, b, times, top, colour in ((178, 3, 5, 4, 12, BLUE),
                                        (422, 1, 4, 5, 5, RED)):
        c.fraction(x, 186, a, b, 38, colour, 66)
        arrow(c, x, 250, x, 296, GREEN)
        c.text(x + (-78 if x < 300 else 78), 262, "× %d top" % times, 14,
               GREEN, 110)
        c.text(x + (-78 if x < 300 else 78), 284, "and bottom", 14, GREEN, 110)
        c.fraction(x, 356, top, 20, 38, colour, 74)
    for y in (186, 356):
        c.text(300, y, "+", 36)
    pieces(c, 60, 478, 24, 54, [BLUE] * 12 + [RED] * 5 + [PAPER] * 3)
    bracket(c, 62, 346, 466, BLUE)
    bracket(c, 350, 466, 466, RED)
    c.text(204, 449, "12", 19, BLUE)
    c.text(408, 449, "5", 19, RED)
    bracket(c, 62, 466, 546, GREEN, -8)
    c.text(264, 568, "17 of the 20 equal pieces", 17, GREEN, bold=True)
    c.text(300, 612, "Same bottoms mean same size pieces. Then add the tops.",
           14, INK)
    c.fraction(98, 738, 3, 5, 28, PAPER, 46)
    c.text(144, 738, "+", 27, PAPER)
    c.fraction(190, 738, 1, 4, 28, PAPER, 46)
    c.text(236, 738, "=", 27, PAPER)
    c.fraction(284, 738, 17, 20, 28, GOLD, 52)
    c.line(330, 682, 330, 806, "7ba6b8")
    c.text(406, 713, "It can't be", 16, PAPER, 130)
    c.fraction(497, 713, 4, 9, 19, "ffb08f", 34)
    c.text(406, 776, "That is less than", 16, PAPER, 140)
    c.fraction(511, 776, 3, 5, 19, PAPER, 34)


def add_mixed(c):
    mixed(c, 160, 172, 1, 2, 3, 38, BLUE)
    c.text(300, 172, "+", 36)
    mixed(c, 440, 172, 2, 1, 2, 38, RED)
    for x in (58, 160):
        pieces(c, x, 226, 30, 42, [BLUE] * 3 if x == 58 else [BLUE] * 2 + [PAPER])
    for i in range(3):
        pieces(c, 330 + i * 74, 226, 32, 42,
               [RED] * 2 if i < 2 else [RED, PAPER])
    c.text(154, 291, "5 thirds", 16, BLUE)
    c.text(434, 291, "5 halves", 16, RED)
    for x, bottom, times, top, colour in ((160, 3, 2, 10, BLUE),
                                          (440, 2, 3, 15, RED)):
        c.fraction(x, 354, 5, bottom, 30, colour, 52)
        arrow(c, x, 404, x, 440, GREEN)
        c.text(x + (-68 if x < 300 else 68), 421, "× %d" % times, 16, GREEN, 60)
        c.fraction(x, 490, top, 6, 30, colour, 60)
    for y in (354, 490):
        c.text(300, y, "+", 30)
    c.text(300, 421, "Write both over 6", 16, GREEN, 190)
    c.fraction(166, 590, 25, 6, 30, GREEN, 60)
    c.text(222, 590, "=", 30)
    c.text(266, 590, 4, 42, GREEN)
    c.fraction(304, 590, 1, 6, 25, GREEN, 36)
    c.text(446, 590, "6 goes into 25 four", 14, INK, 200)
    c.text(446, 612, "times, with 1 left over", 14, INK, 200)
    mixed(c, 120, 722, 1, 2, 3, 32, PAPER)
    c.text(190, 722, "+", 28, PAPER)
    mixed(c, 262, 722, 2, 1, 2, 32, PAPER)
    c.text(334, 722, "=", 28, PAPER)
    mixed(c, 410, 722, 4, 1, 6, 36, GOLD)
    c.text(300, 803, "Rough check: 1.7 + 2.5 is about 4.2", 17, PAPER)


def divide(c):
    top, low = 196, 432
    c.fraction(150, top, 3, 5, 48, BLUE, 78)
    c.text(290, top, "÷", 46)
    c.fraction(430, top, 2, 3, 48, RED, 78)
    c.fraction(150, low, 3, 5, 48, BLUE, 78)
    c.text(290, low, "×", 46, GREEN)
    c.fraction(430, low, 3, 2, 48, RED, 78)
    arrow(c, 150, 284, 150, 342, BLUE)
    arrow(c, 290, 236, 290, 390, GREEN)
    for x, words in ((74, "Stays"), (222, "÷ turns"), (222, "into ×")):
        c.text(x, 313 if x < 100 else 301 if "÷" in words else 325, words, 15,
               BLUE if x < 100 else GREEN, 100)
    # The top goes down one side as the bottom goes up the other.
    for side, start, stop in ((1, top - 41, low + 41), (-1, top + 41, low - 41)):
        path = []
        for i in range(61):
            t = i / 60
            bulge = (92 if side > 0 else 54) * 4 * t * (1 - t)
            path.append((430 + side * (34 + bulge), start + (stop - start) * t))
        c.path(path, RED, 2.6)
        x, y = path[-1]
        for dx, dy in (((13, -3), (4, -13)) if side > 0 else ((-12, -4), (-1, -13))):
            c.line(x, y, x + dx, y + dy, RED, 2.6)
    c.text(430, 313, "Flips", 17, RED, 60, True)
    c.text(136, 574, "Top × top", 15, INK, 130)
    c.text(136, 598, "Bottom × bottom", 15, INK, 130)
    c.fraction(282, 586, "3 × 3", "5 × 2", 27, GREEN, 104)
    c.text(376, 586, "=", 30)
    c.fraction(442, 586, 9, 10, 32, GREEN, 60)
    c.text(300, 690, "Only the second fraction flips.", 22, GOLD, bold=True)
    c.text(108, 763, "Check:", 18, PAPER, 90)
    for x, a, b in ((184, 9, 10), (276, 2, 3), (374, 18, 30), (468, 3, 5)):
        c.fraction(x, 763, a, b, 23, PAPER, 42)
    for x, sign in ((230, "×"), (324, "="), (422, "=")):
        c.text(x, 763, sign, 22, PAPER)


def build(c):
    c.text(300, 138, "Cut £60 into ten equal pieces. Each piece is 10%.", 16)
    pieces(c, 40, 200, 52, 64, [GREEN] * 3 + [MINT] * 7)
    c.box(197, 201, 25, 62, RED)
    bracket(c, 41, 222, 186, GREEN)
    c.text(131, 169, "35%", 18, GREEN, bold=True)
    for i in range(10):
        if i != 3:
            c.text(66 + 52 * i, 232, "£6", 17, PAPER if i < 3 else GREEN, 44)
    c.text(209.5, 232, "£3", 13, PAPER, 24)
    c.text(235, 232, "£3", 13, GREEN, 24)
    rows = [("10%", "£60 ÷ 10", "£6", GREEN), ("10%", "", "£6", GREEN),
            ("10%", "", "£6", GREEN), ("5%", "half of £6", "£3", RED)]
    for i, (share, how, amount, colour) in enumerate(rows):
        y = 318 + 56 * i
        c.box(96, y - 21, 92, 42, colour)
        c.text(142, y, share, 22, PAPER, 80)
        if how:
            c.text(286, y, how, 17, INK, 160)
        c.text(446, y, amount, 27, colour)
    c.line(96, 526, 500, 526, BLUE, 2.4)
    c.text(142, 568, "35%", 29, BLUE, bold=True)
    c.text(286, 568, "Add them up", 17, INK, 160)
    c.text(446, 568, "£21", 33, BLUE, bold=True)
    c.text(300, 700, "Divide by 10 for 10%. Halve that for 5%.", 19, PAPER)
    c.text(300, 768, "35% of £60 = £21", 33, GOLD, bold=True)


def reverse(c):
    c.text(300, 138, "30% has gone, so £84 is 70% of the old price.", 17)
    pieces(c, 40, 216, 52, 70, [GREEN] * 7 + [PEACH] * 3)
    for i in range(7):
        c.text(66 + 52 * i, 251, "£12", 16, PAPER, 46)
    bracket(c, 41, 403, 201, GREEN)
    c.text(222, 182, "70% is £84", 18, GREEN, bold=True)
    bracket(c, 406, 559, 201, RED)
    c.text(482, 182, "30% off", 17, RED)
    bracket(c, 41, 559, 302, BLUE, -8)
    c.text(300, 324, "100% is the old price", 17, BLUE)
    for x, share, amount, colour in ((110, "70%", "£84", GREEN),
                                     (300, "10%", "£12", GREEN),
                                     (490, "100%", "£120", BLUE)):
        c.box(x - 62, 420, 124, 132, colour if x > 400 else MINT)
        ink = PAPER if x > 400 else colour
        c.text(x, 455, share, 25, ink)
        c.text(x, 512, amount, 32, GOLD if x > 400 else ink, 112, True)
    for x, words in ((205, "÷ 7"), (395, "× 10")):
        arrow(c, x - 24, 486, x + 24, 486)
        c.text(x, 458, words, 19, RED, 62)
    c.text(300, 598, "Find 10% first. Then 100% is easy.", 16, GREEN)
    c.text(300, 706, "It was £120", 34, GOLD, bold=True)
    c.text(300, 775, "Check: 30% of £120 is £36, and £120 − £36 = £84.", 17, PAPER)


def reverse_by_a_move(c):
    moves = Moves(c)
    c.text(300, 138, "Call the old price x.", 17)
    c.text(300, 180, "100% − 30% = 70%, so you pay 0.7 of it.", 17)
    c.line(52, 224, 548, 224, RULE, 2)
    moves.divide(286, 146, "0.7", "84", wide=66)
    c.text(94, 392, "Move 0.7 over", 16, RED, 130)
    c.text(94, 416, "as a division", 16, RED, 130)
    c.text(186, 580, "x", 34, GREEN, bold=True)
    c.text(310, 580, "=", 30)
    c.text(390, 580, "120", 38, GREEN, bold=True)
    c.text(300, 690, "This way works for any percentage, even 12.5% off.", 17, PAPER)
    c.text(300, 742, "Same answer: £120", 32, GOLD, bold=True)
    c.text(300, 801, "Check: 0.7 × 120 = 84", 18, PAPER)


def rationalise(c):
    for x, top, colour in ((146, "26", BLUE), (330, "√13", RED)):
        sum_line(c, x, 162, [(top, colour)], 38)
        c.line(x - 54, 196, x + 54, 196, colour, 3)
        sum_line(c, x, 238, [("√13", colour)], 38)
    c.text(238, 196, "×", 34)
    c.text(482, 184, "The same on top", 14, RED, 150)
    c.text(482, 208, "and bottom is × 1", 14, RED, 150)
    c.box(66, 336, 112, 112, MINT)
    corners = [(66, 336), (178, 336), (178, 448), (66, 448), (66, 336)]
    for start, stop in zip(corners, corners[1:]):
        c.line(*start, *stop, GREEN, 2.4)
    c.text(122, 392, 13, 34, GREEN)
    sum_line(c, 122, 312, [("√13", GREEN)], 20)
    sum_line(c, 212, 392, [("√13", GREEN)], 20)
    sum_line(c, 404, 372, [("√13", GREEN), ("×", GREEN), ("√13", GREEN),
                           ("=", GREEN), ("13", GREEN)], 28)
    c.text(404, 422, "The root on the bottom has gone.", 15, GREEN, 300)
    sum_line(c, 150, 530, [("26", BLUE), ("√13", BLUE)], 36)
    c.line(76, 564, 224, 564, BLUE, 3)
    c.text(150, 597, 13, 36, BLUE)
    c.text(268, 564, "=", 32)
    sum_line(c, 366, 564, [("2", GREEN), ("√13", GREEN)], 44)
    c.text(512, 564, "26 ÷ 13 = 2", 16, RED, 120)
    c.text(300, 700, "Multiply top and bottom by the root.", 20, PAPER)
    sum_line(c, 300, 772, [("2", GOLD), ("√13", GOLD)], 38)


def rationalise_by_splitting(c):
    c.text(300, 138, "13 is hiding inside 26.", 17)
    sum_line(c, 60, 200, [("26", BLUE), ("=", BLUE), ("2", BLUE), ("×", BLUE),
                          ("13", BLUE)], 33, left=True)
    sum_line(c, 60, 278, [("26", BLUE), ("=", BLUE), ("2", BLUE), ("×", BLUE),
                          ("√13", RED), ("×", BLUE), ("√13", RED)], 33, left=True)
    c.text(446, 190, "Split the 13", 15, RED, 190)
    c.text(446, 214, "into two roots", 15, RED, 190)
    c.line(52, 336, 548, 336, RULE, 2)
    places = sum_line(c, 226, 412, [("2", BLUE), ("×", BLUE), ("√13", BLUE),
                                    ("×", BLUE), ("√13", RED)], 36)
    c.line(66, 454, 386, 454, BLUE, 3)
    under = sum_line(c, 226, 500, [("√13", RED)], 36)
    for x, y in ((places[-1], 412), (under[0], 500)):
        c.line(x - 40, y + 26, x + 46, y - 26, GOLD_INK, 4)
    c.text(486, 444, "One root on top", 15, RED, 150)
    c.text(486, 468, "cancels the bottom", 15, RED, 150)
    sum_line(c, 226, 590, [("=", INK), ("2", GREEN), ("√13", GREEN)], 42)
    c.text(300, 688, "Quick when the number under the root goes into the top.", 17, PAPER)
    c.text(206, 742, "Same answer:", 24, PAPER, 190)
    sum_line(c, 374, 742, [("2", GOLD), ("√13", GOLD)], 34)
    c.text(140, 801, "Check:", 18, PAPER)
    sum_line(c, 340, 801, [(word, PAPER) for word in
             ("2", "√13", "×", "√13", "=", "2", "×", "13", "=", "26")], 20)


def interest(c):
    c.text(300, 135, "£160 at 50% a year for 4 years", 16)
    for x, colour, title, caption in (
            (159, BLUE, "Simple", "Half the original £160 each year"),
            (441, RED, "Compound", "Half the latest balance each year")):
        c.text(x, 178, title, 18, colour, bold=True)
        c.text(x, 209, caption, 12, INK, 256)
    for year, pair in enumerate(teaching_cards.interest_blocks()):
        y = 242 + year*70
        c.text(66, y + 23, "Year %d" % year if year else "Start", 12, BLUE, 70)
        for row, amounts in enumerate(pair):
            colour = (BLUE, RED)[row]
            top, x = y + 25*row, 110
            for i, value in enumerate(amounts):
                width = float(value) * .48
                c.box(x, top, width - 1.5, 21, colour if i else "47575c")
                c.text(x + width/2, top + 10, ("+" if i else "") + str(value),
                       10, PAPER, width - 6)
                x += width
            c.text(x + 32, top + 10, "£" + str(sum(amounts)), 13, colour, 53, True)
    c.text(300, 605, "Each new block shows that year's interest.", 13, GREEN)
    for y, title, rule, example in (
            (674, "Simple", "Start + yearly interest × years", "£160 + £80 × 4 = £480"),
            (742, "Compound", "Start × multiplier^{years}", "£160 × 1.5⁴ = £810")):
        c.text(94, y, title, 15, GOLD, 137, True)
        c.text(365, y, rule, 15, PAPER, 379)
        c.text(365, y + 28, example, 13, PAPER, 379)
    c.text(300, 809, "£330 more with compound interest", 18, GOLD, bold=True)


def change(c):
    c.text(300, 144, "Half of which amount?", 18, BLUE)
    for j, (caption, value) in enumerate((("Start", 100), ("Up 50%", 150), ("Down 50%", 75))):
        y = 225 + j*130
        c.text(102, y - 20, caption, 15, BLUE, 140, True)
        c.box(41, y, min(value, 100)*2.8, 58, GREEN)
        if j == 1:
            c.box(321, y, 140, 58, "eba27a")
            c.text(391, y + 29, "+ £50", 17)
        if j == 2:
            c.box(251, y, 210, 58, "f9e2cf")
            for dy in (0, 58):
                for x in range(252, 460, 10):
                    c.line(x, y + dy, x + 5, y + dy, RED, 1.2)
            c.text(356, y + 29, "− £75", 17, RED)
        c.text(521, y + 29, "£%d" % value, 23, BLUE, 101, True)
        if j:
            c.text(377, y - 20, "Half of £100" if j == 1 else "Half of £150", 15, RED)
    c.text(300, 599, "The second half is bigger than the first!", 14, RED)
    c.text(300, 703, "£100 × 1.50 × 0.50 = £75", 25, PAPER)
    c.text(300, 755, "You added £50 and took away £75.", 16, PAPER)
    c.text(300, 801, "You're £25 down.", 23, GOLD, bold=True)


def surds(c):
    c.text(300, 143, "A square of area 117 splits into nine squares of area 13.", 14)
    for i in range(3):
        for j in range(3):
            x, y = 156 + i*96, 243 + j*96
            c.box(x, y, 96, 96, GREEN if j == 0 else MINT)
            c.text(x + 48, y + 48, 13, 26, PAPER if j == 0 else GREEN)
        c.radical(211 + i*96, 210, 13, 27, 20, BLUE)
    for i in range(4):
        c.line(156 + i*96, 243, 156 + i*96, 531, BLUE)
        c.line(156, 243 + i*96, 444, 243 + i*96, BLUE)
    c.line(156, 552, 444, 552, RED)
    for x in (156, 444):
        c.line(x, 543, x, 558, RED)
    c.text(268, 591, 3, 30, RED)
    c.radical(332, 591, 13, 40, 30, RED)
    c.text(517, 370, "Area = 13", 11, GREEN, 111)
    c.line(469, 385, 421, 393, GREEN)
    for y in (386, 397):
        c.line(421, 393, 432, y, GREEN)
    c.text(300, 691, "Three little side lengths make one big side.", 15, PAPER)
    c.radical(118, 766, 117, 60, 33, PAPER)
    c.text(188, 766, "=", 29, PAPER)
    c.radical(302, 766, "9 × 13", 114, 33, PAPER)
    c.text(390, 766, "=", 29, PAPER)
    c.text(440, 766, 3, 33, GOLD)
    c.radical(507, 766, 13, 46, 33, GOLD)


BACKS = {
    "primes": ("The 25 primes up to 100", primes),
    "hcf": ("What's in common?", hcf),
    "pick_powers": ("Which power do you need?", pick_powers),
    "add_fractions": ("Make the bottoms match.", add_fractions),
    "add_mixed": ("Make both top heavy.", add_mixed),
    "multiply": ("Top × top. Bottom × bottom.", multiply),
    "divide": ("Flip the second. Multiply.", divide),
    "build": ("Build it from 10% and 5%.", build),
    "reverse": ("Find 10%, then 100%.", reverse),
    "interest": ("Interest earns interest.", interest),
    "change": ("Back to £100?", change),
    "surds": ("Find the square inside.", surds),
    "rationalise": ("Multiply by the root.", rationalise),
}

# Another way to do the same question, on the page after its back.
SECOND = {
    "reverse": ("Or solve it with a move.", reverse_by_a_move),
    "rationalise": ("Or split the top and cancel.", rationalise_by_splitting),
}

# These are drawn in files of their own.
TOPICS = (power_cards, standard_cards, fraction_cards, share_cards)
FRONTS = {}
for topic in TOPICS:
    BACKS.update(topic.BACKS)
    FRONTS.update(topic.FRONTS)
    SECOND.update(topic.SECOND)

BACKS.update(percentage_cards.BACKS)
BACKS.update(surd_cards.BACKS)
