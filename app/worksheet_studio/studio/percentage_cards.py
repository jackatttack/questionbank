"""Percentage comparisons. One equal block always means the same amount
on both faces. The bracket marks the starting amount for that calculation.
"""
from .card_ink import GREEN, INK, PAPER, RED
from .card_kit import bracket


def label(c, y, words, colour=INK, size=24, x=300, room=510):
    c.text(x, y, words, size, colour, room, True)


def blocks(c, y, colours, width=90, left=75):
    for index, colour in enumerate(colours):
        c.box(left + index * width + 3, y, width - 6, 46, colour)


def one_factor(c, solved=True):
    ink = INK if solved else PAPER
    label(c, 175, "Increase by 20%", ink, 30)
    for y, text, count in [(275, "Original", 5), (455, "New price", 6)]:
        label(c, y - 38, text, ink)
        bars = [GREEN] * 5 + [RED] * (count - 5)
        blocks(c, y, bars if solved else [PAPER] * count, 76, 72)
        if solved:
            bracket(c, 75, 449, y + 64, GREEN, -10)
            label(c, y + 94, "100%", GREEN, 23, 262)
    if solved:
        label(c, 549, "20%", RED, 23, 490, 78)
        label(c, 610, "100% + 20% = 120%", size=27)
        label(c, 731, "120 ÷ 100 = 1 . 2", PAPER, 35)
    else:
        label(c, 578, "Each block is worth the same amount.", PAPER, 20)


def sale_pair(c, solved=True):
    ink = INK if solved else PAPER
    for y, shop, kept in [(247, "A", 4), (490, "B", 1)]:
        label(c, y - 51, "Shop %s     × 0 . %d" % (shop, kept * 2), ink, 30)
        blocks(c, y, [GREEN] * kept + [RED] * (5 - kept) if solved else [PAPER] * 5)
        if solved:
            for first, last, colour, name in [(0, kept, GREEN, "paid"),
                                               (kept, 5, RED, "off")]:
                left, right = 75 + 90 * first, 75 + 90 * last
                bracket(c, left + 3, right - 3, y + 62, colour, -10)
                label(c, y + 98, "%d%% %s" % (20 * (last - first), name),
                      colour, 21, (left + right) / 2, right - left + 16)
        else:
            label(c, y + 91, "Original price", PAPER, 19)
    if solved:
        label(c, 713, "A     100% − 80% = 20% off", PAPER, 26)
        label(c, 781, "B     100% − 20% = 80% off", PAPER, 26)


def price_return(c, solved=True):
    if not solved:
        for y, value in [(223, 48), (390, 60), (557, 48)]:
            label(c, y - 40, "£%d" % value, PAPER, 27)
            blocks(c, y, [PAPER] * (value // 12))
        return
    label(c, 149, "£60 − £48 = £12", RED, 28)
    for y, start, end in [(224, 48, 60), (463, 60, 48)]:
        label(c, y - 29, "£%d   to   £%d" % (start, end), size=21)
        for i in range(5):
            left = 78 + i * 90
            colour = GREEN if i < 4 else RED
            c.path([(left, y), (left + 84, y), (left + 84, y + 42),
                    (left, y + 42), (left, y)], colour, 3)
            label(c, y + 21, "£12", colour, 19, left + 42, 77)
        right = 75 + 90 * (start // 12)
        bracket(c, 78, right - 3, y + 57, INK, -10)
        label(c, y + 78, "Start  £%d" % start, INK, 18, (75 + right) / 2)
        line = y + 139
        c.fraction(158, line, 12, start, 20, INK, 50)
        label(c, line, "=", x=225)
        c.fraction(286, line, 1, start // 12, 20, INK, 44)
        label(c, line, "=  %d%%" % (1200 // start), x=396)
    label(c, 709, "Up 25%, then down 20%", PAPER, 30)
    label(c, 778, "The same £12 is one of four, then one of five.", PAPER, 19)


BACKS = {
    "one_factor": ("Keep the original", one_factor),
    "sale_pair": ("Paid and taken off", sale_pair),
    "price_return": ("Which price is 100%?", price_return),
}
