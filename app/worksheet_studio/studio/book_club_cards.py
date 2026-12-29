"""Book Club: cards and facts pages for averages, tables and sampling.

Role: present · Part of: worksheet_studio/teaching_cards

Twelve pupils say how many books they read, in a club of 48, in a school of
240. The numbers come from statistics_stories.py, and every sum on a page is
worked out from them. The drawing pieces are in chart_kit.py. Rust picks out
the values that a step uses or changes.
"""
from fractions import Fraction
from statistics import mean, median, mode

from questionbank import statistics_stories as story

from .card_ink import BLUE, GOLD, GREEN, INK, PAPER, RED
from .card_kit import MINT, PEACH, question_page, result
from .chart_kit import FAINT, cells, dots, number, number_row, pointer, stacks

BOOKS = sorted(story.BOOKS)
PUPILS, TOTAL = len(BOOKS), sum(BOOKS)
MEAN = Fraction(TOTAL, PUPILS)
MIDDLE = (PUPILS // 2 - 1, PUPILS // 2)          # places, from 0
CLUB = sum(size for _, size in story.CLUB)
ESTIMATE = story.midpoint_total(story.BOOK_CLASSES)


# ---- Averages ----------------------------------------------------------

def two_middle_back(c):
    values = sorted(story.SMALL_GROUP)
    last = len(values) - 1
    for i in range(3):
        struck = [j for pair in range(i) for j in (pair, last - pair)]
        spots = number_row(c, 186 + i * 118, values, (2, 3) if i == 2 else (),
                           struck)
    pointer(c, spots[2], 456, 286, 507, RED)
    pointer(c, spots[3], 456, 314, 507, RED)
    one, two = values[2:4]
    c.text(300, 550, "(%d + %d) ÷ 2 = %s" % (one, two, number(median(values))),
           26, RED, bold=True)
    result(c, "Median = %s books" % number(median(values)),
           "Nobody has to have read exactly %s books." % number(median(values)),
           "Put them in order. Pair off the ends.")


def share_out_back(c):
    level = int(MEAN)
    stacks(c, 330, BOOKS, 23, level)
    c.line(34, 330 - 23 * level - 1, 566, 330 - 23 * level - 1, BLUE, 2)
    c.text(300, 402, "%d books spread equally over %d pupils" % (TOTAL, PUPILS),
           19, BLUE)
    stacks(c, 560, [level] * PUPILS, 38)
    result(c, "%d ÷ %d = %d books" % (TOTAL, PUPILS, level),
           "Still %d books. Still %d pupils." % (TOTAL, PUPILS),
           "Mean = total ÷ number of pupils")


def rebuild_total_back(c):
    pupils, average = story.READERS[1]
    c.text(300, 158, "Imagine everyone read the mean.", 20, BLUE)
    stacks(c, 440, [average] * pupils, 60, step=54, wide=46)
    c.text(300, 560, "Eight stacks of four", 24, GREEN)
    result(c, "%d × %d = %d books" % (pupils, average, pupils * average),
           "%d ÷ %d takes you back to %d." % (pupils * average, pupils, average),
           "Total = number of pupils × mean")


def one_missing_front(c):
    number_row(c, 392, story.MISSING[0] + ("?",), (len(story.MISSING[0]),),
               most=90, high=62, size=24)


def one_missing_back(c):
    known, pupils, average = story.MISSING
    total = pupils * average
    last = total - sum(known)
    c.text(300, 170, "%d × %d = %d books" % (pupils, average, total), 25, GREEN)
    x, unit = 48, 504 / total
    for value, words in zip(known + (last,), known + ("?",)):
        hot = words == "?"
        c.box(x, 248, unit * value - 2, 94, PEACH if hot else MINT)
        c.text(x + unit * value / 2, 295, str(words), 22, RED if hot else GREEN,
               bold=True)
        x += unit * value
    c.text(300, 436, "%s = %d" % (" + ".join(map(str, known)), sum(known)), 23,
           GREEN)
    c.text(300, 553, "%d − %d = %d" % (total, sum(known), last), 29, RED)
    result(c, "%d books" % last,
           "Check   (%d + %d) ÷ %d = %d." % (sum(known), last, pupils, average),
           "Subtract the answers you already know.")


def two_groups_front(c):
    cells(c, 65, 280, [("Group", "Pupils", "Mean")] + [
        (name,) + group for name, group in zip("AB", story.READERS)],
          (157, 157, 157), 60, 5, size=21)


def two_groups_back(c):
    totals = [pupils * average for pupils, average in story.READERS]
    for (pupils, average), colour, foot in zip(story.READERS, (GREEN, RED),
                                               (222, 398)):
        for i in range(pupils):
            for j in range(average):
                c.box(57 + i * 38, foot - (j + 1) * 27, 34, 24, colour)
        c.text(466, foot - average * 13.5, "%d × %d = %d" % (
            pupils, average, pupils * average), 22, colour, bold=True)
    pupils = [group[0] for group in story.READERS]
    c.text(300, 487, "%d + %d = %d books" % (*totals, sum(totals)), 23)
    c.text(300, 566, "%d + %d = %d pupils" % (*pupils, sum(pupils)), 23)
    result(c, "%d ÷ %d = %d books" % (
        sum(totals), sum(pupils), sum(totals) // sum(pupils)),
           "The larger group has twice as many pupils.",
           "Why isn’t the mean halfway between %d and %d?" % (
               story.READERS[0][1], story.READERS[1][1]))


# ---- Tables ------------------------------------------------------------

def books_table(c, y, lit=()):
    rows = story.table(BOOKS)
    cells(c, 42, y, [("Books",) + tuple(value for value, _ in rows),
                     ("Pupils",) + tuple(held for _, held in rows)],
          (86,) + (72,) * len(rows), 54, 6, lit, 19)


def table_mean_front(c):
    cells(c, 142, 236, [("Books", "Pupils")] + list(story.HOLIDAY), (160, 160), 62,
          5, size=25)


def table_mean_back(c):
    pupils = sum(held for _, held in story.HOLIDAY)
    books = sum(value * held for value, held in story.HOLIDAY)
    rows = [(value, held, "%d × %d = %d" % (value, held, value * held))
            for value, held in story.HOLIDAY]
    cells(c, 40, 128, [("Books", "Pupils", "Books altogether")] + rows,
          (124, 134, 262), 56, 5, [(i, 2) for i in range(1, len(rows) + 1)], 22)
    for x, words, size, colour in ((100, "Total", 20, INK),
                                   (229, pupils, 29, GREEN),
                                   (427, books, 29, RED)):
        c.text(x, 460, words, size, colour, bold=colour != INK)
    last, held = story.HOLIDAY[-1]
    c.text(300, 508, "%d pupils read %d books each. That's %d threes, not just 1."
           % (held, last, held), 18, INK, 540)
    c.fraction(214, 576, "books altogether", "pupils", 20, BLUE, 180)
    c.text(332, 576, "=", 24, INK)
    c.fraction(384, 576, books, pupils, 24, BLUE, 48)
    c.text(478, 576, "= %s" % number(Fraction(books, pupils)), 26, BLUE, bold=True)
    result(c, "Mean = %s books" % number(Fraction(books, pupils)),
           "Don't divide by %d. That's only the number of rows." % len(rows),
           "All the books ÷ all the pupils")


def pupils_or_books_back(c):
    books_table(c, 140)
    stacks(c, 474, BOOKS, 25)
    products = [value * held for value, held in story.table(BOOKS)]
    c.text(300, 572, "%s = %d books" % (" + ".join(map(str, products)),
                                        sum(products)), 21, BLUE)
    result(c, "%d pupils. %d books." % (PUPILS, TOTAL),
           "The pupil who read zero still counts.",
           "Multiply each value by its frequency, then add.")


def middle_places_back(c):
    books_table(c, 140)
    one, two = (place + 1 for place in MIDDLE)
    c.text(300, 325, "%d pupils. Find the %dth and %dth." % (PUPILS, one, two), 20,
           BLUE)
    spots = number_row(c, 455, BOOKS, MIDDLE)
    for i, x in enumerate(spots):
        c.text(x, 402, str(i + 1), 14, RED if i in MIDDLE else INK)
    low, high = (BOOKS[place] for place in MIDDLE)
    c.text(300, 566, "The %dth read %d. The %dth read %d." % (one, low, two, high),
           21, RED)
    result(c, "Median = (%d + %d) ÷ 2 = %s" % (low, high, number(median(BOOKS))),
           "There is no 3 in the table. That’s fine.",
           "Positions tell you which values to use.")


def years_table(c, y, high=54, lit=()):
    rows = [(name, chose, other, chose + other)
            for name, chose, other in story.YEARS]
    totals = tuple(sum(row[i] for row in rows) for i in (1, 2, 3))
    cells(c, 42, y, [("Year", "Fiction", "Other", "Total"), *rows,
                     ("Total",) + totals], (129,) * 4, high, 6, lit, 19)


def which_whole_back(c):
    _, chose, other = story.YEARS[1]
    whole = chose + other
    years_table(c, 142, lit=[(2, i) for i in range(4)])
    c.text(300, 442, "Only the %d pupils in Year 8." % whole, 21, RED)
    dots(c, 69, 540, [RED] * chose + [None] * other, whole, 42, 15)
    result(c, "%d/%d = %s" % (chose, whole, Fraction(chose, whole)),
           "Using %d would include Year 7 as well." % sum(
               row[1] + row[2] for row in story.YEARS),
           "%d chose fiction out of %d in Year 8." % (chose, whole))


def class_name(row):
    return "%d ≤ b < %d" % row[:2]


def use_middles_front(c):
    cells(c, 65, 240, [("Books", "Pupils")] + [
        (class_name(row), row[2]) for row in story.BOOK_CLASSES], (236, 236), 62,
          6, size=21)


def use_middles_back(c):
    rows = [(class_name(row), number(Fraction(row[0] + row[1], 2)), row[2],
             number(story.midpoint_total([row]))) for row in story.BOOK_CLASSES]
    cells(c, 42, 143, [("Books", "Middle", "Pupils", "Product"), *rows],
          (147, 123, 123, 123), 56, 6, [(i + 1, 1) for i in range(len(rows))], 19)
    c.text(300, 512, "Estimated total   %s = %s" % (
        " + ".join(row[3] for row in rows), ESTIMATE), 21, BLUE)
    c.text(300, 587, "%s ÷ %d = %.2f to 2 d.p." % (
        ESTIMATE, PUPILS, ESTIMATE / PUPILS), 22, GREEN)
    result(c, "About %.2f books" % (ESTIMATE / PUPILS),
           "We no longer know each pupil’s answer.",
           "Midpoint × frequency gives an estimated total.")


# ---- Sampling ----------------------------------------------------------

def roster(c, y, chosen, across=8, step=63, down=54):
    for i in range(CLUB):
        x, v, on = 80 + i % across * step, y + i // across * down, i + 1 in chosen
        fill = GREEN if on else "dbe8ef"
        c.circle(x, v, 21, fill, fill)
        c.text(x, v, str(i + 1), 15, PAPER if on else BLUE, 34)


SYSTEMATIC = story.systematic(CLUB, story.PLACES, story.START)


def same_gap_back(c):
    step = CLUB // story.PLACES
    c.text(300, 155, "%d ÷ %d = %d. Start at random from 1 to %d." % (
        CLUB, story.PLACES, step, step), 19, BLUE)
    roster(c, 218, SYSTEMATIC)
    c.text(300, 574, "%s, ... , %d" % (", ".join(map(str, SYSTEMATIC[:4])),
                                       SYSTEMATIC[-1]), 24, GREEN)
    result(c, "Take every fourth name",
           "Check for a repeating pattern in the list.",
           "Step = population size ÷ sample size")


def same_fraction_front(c):
    cells(c, 65, 262, [("Year", "Members")] + list(story.CLUB), (236, 236), 64, 6,
          size=22)


def same_fraction_back(c):
    share = Fraction(story.PLACES, CLUB)
    c.text(300, 155, "%d/%d = %s" % (story.PLACES, CLUB, share), 24, GREEN)
    chosen = []
    for i, ((year, size), colour) in enumerate(zip(story.CLUB,
                                                   (GREEN, RED, BLUE))):
        y, places = 233 + i * 134, int(size * share)
        rows = (size + 11) // 12
        dots(c, 56, y + 13 * (2 - rows), [colour] * size, 12, 22, 8, 26)
        pointer(c, 327, y + 13, 380, y + 13, colour)
        dots(c, 409, y + 13, [colour] * places, 6, 29, 11)
        c.text(300, y + 70, "Year %s      %d ÷ %d = %d" % (
            year, size, share.denominator, places), 19, colour)
        chosen.append(places)
    result(c, "%s = %d pupils" % (" + ".join(map(str, chosen)), sum(chosen)),
           "Choose at random within each year.",
           "The largest year still makes up half the sample.")


def never_asked_back(c):
    c.text(300, 155, "%d pupils in the school" % story.SCHOOL, 21, BLUE)
    across = 20
    inside = CLUB * across // story.SCHOOL
    dots(c, 72, 212, [GREEN if i % across < inside else FAINT
                      for i in range(story.SCHOOL)], across, 24, 9, 27)
    outside = story.SCHOOL - CLUB
    c.text(110, 573, "%d in club" % CLUB, 19, GREEN, bold=True)
    c.text(362, 573, "%d outside the club" % outside, 19, BLUE, bold=True)
    result(c, "Ask across the whole school",
           "Club members may be keener readers.",
           "Even a census of the club leaves %d pupils out." % outside)


# ---- Facts pages -------------------------------------------------------

def four_ways(c):
    number_row(c, 175, BOOKS, MIDDLE)
    low, high = (BOOKS[place] for place in MIDDLE)
    often = mode(BOOKS)
    for i, (name, words) in enumerate((
            ("Mean", "%d ÷ %d = %s" % (TOTAL, PUPILS, MEAN)),
            ("Median", "(%d + %d) ÷ 2 = %s" % (low, high, number(median(BOOKS)))),
            ("Mode", "%d occurs four times" % often),
            ("Range", "%d − %d = %d" % (BOOKS[-1], BOOKS[0],
                                        BOOKS[-1] - BOOKS[0])))):
        c.text(130, 290 + 94 * i, name, 23, BLUE, bold=True)
        c.text(390, 290 + 94 * i, words, 23, GREEN, 330)
    result(c, "Range measures spread",
           "Only the median needs the middle positions.",
           "Mean, median and mode describe a typical value.")


def which_average(c):
    means = [mean(values) for values in story.KEEN]
    for i, values in enumerate(story.KEEN):
        y = 184 + i * 242
        number_row(c, y, values, (len(values) - 1,), size=21, high=56)
        for j in range(means[i]):
            c.box(300 + (j - means[i] / 2) * 48, y + 55, 43, 30, GREEN)
        c.text(300, y + 127, "Mean = %d       Median = %d" % (
            means[i], median(values)), 21, BLUE)
    result(c, "The median stays at %d" % median(story.KEEN[1]),
           "Which better describes a typical reader here?",
           "One keen reader pulls the mean up from %d to %d." % tuple(means))


def back_to_total(c):
    readers, average, more = story.JOINS
    before = readers * average
    c.text(300, 158, "Six readers average five books each.", 20, BLUE)
    stacks(c, 393, [average] * readers, 38, step=58, wide=50)
    c.text(300, 490, "%d × %d = %d books" % (readers, average, before), 25, GREEN)
    c.text(300, 577, "A seventh reader adds %d books." % more, 21, RED)
    result(c, "%d ÷ %d = %d books" % (before + more, readers + 1,
                                      (before + more) // (readers + 1)),
           "The total and the number of readers both changed.",
           "New total = %d + %d = %d" % (before, more, before + more))


def down_the_columns(c):
    rows, so_far = [], 0
    for value, held in story.table(BOOKS):
        so_far += held
        rows.append((value, held, value * held, so_far))
    lit = [(next(i for i, row in enumerate(rows, 1) if row[3] > place), 3)
           for place in MIDDLE]
    cells(c, 42, 136, [("Books", "Pupils", "Books read", "So far"), *rows],
          (129,) * 4, 53, 6, lit, 19)
    c.text(300, 595, "The %dth value is %d. The %dth is %d." % (
        MIDDLE[0] + 1, BOOKS[MIDDLE[0]], MIDDLE[1] + 1, BOOKS[MIDDLE[1]]), 20, RED)
    result(c, "Mean = %d ÷ %d = %s" % (TOTAL, PUPILS, MEAN),
           "Use the last column to locate the median.",
           "Add the products. Divide by the number of pupils.")


def extra_eight(c):
    middles = [next((a + b) // 2 for a, b, _ in story.BOOK_CLASSES if a <= value < b)
               for value in BOOKS]
    moved = [i for i, value in enumerate(BOOKS) if middles[i] != value]
    c.text(300, 155, "Replace each answer by its class midpoint.", 19, BLUE)
    for i, x in enumerate(number_row(c, 226, BOOKS)):
        pointer(c, x, 268, x, 338, RED if i in moved else GREEN)
    number_row(c, 384, middles, moved)
    c.text(300, 494, "Eight answers went up by one book.", 21, RED)
    c.text(300, 573, "%d actual books → %d estimated" % (TOTAL, sum(middles)), 22,
           GREEN)
    result(c, "Exact %s. Estimated %.2f." % (MEAN, sum(middles) / PUPILS),
           "The original answers give the exact mean.",
           "Here the midpoint stands for every pupil in a class.")


def random_or_systematic(c):
    c.text(300, 172, "Random     use %d distinct random numbers." % story.PLACES,
           20, BLUE)
    number_row(c, 243, story.RANDOM_PICK)
    c.text(300, 374, "Systematic     start at random, then add %d." % (
        CLUB // story.PLACES), 20, GREEN)
    number_row(c, 445, SYSTEMATIC)
    c.text(300, 571, "Both samples take %d of the %d names." % (
        story.PLACES, CLUB), 20)
    result(c, "Who could get picked?",
           "A missing name has no chance in either sample.",
           "First check the list covers the whole group.")


def sample_to_school(c):
    yes, asked = story.SAID_YES
    groups = story.SCHOOL // asked
    c.text(300, 155, "A random sample of %d pupils" % asked, 21, BLUE)
    dots(c, 102, 217, [GREEN] * yes + [FAINT] * (asked - yes), 12, 36, 14, 42)
    c.text(300, 326, "%d read for fun." % yes, 21, GREEN)
    c.text(300, 414, "The school has %d pupils." % story.SCHOOL, 21, BLUE)
    for i in range(groups):
        c.box(52 + i * 50, 460, 45, 54, MINT)
        c.text(74 + i * 50, 487, str(yes), 17, GREEN, bold=True)
    c.text(300, 585, "If the same share holds across the school", 19, GREEN)
    result(c, "%d/%d × %d = %d" % (yes, asked, story.SCHOOL, yes * groups),
           "Another sample could give a different estimate.",
           "Sample proportion × population size")


# ---- Which goes where --------------------------------------------------

FRONTS = {
    "two_middle": lambda c: number_row(c, 392, story.SMALL_GROUP, most=82,
                                       high=60, size=23),
    "share_out": lambda c: stacks(c, 560, story.BOOKS, 48, dark=True),
    "rebuild_total": ("%d pupils" % story.READERS[1][0],
                      "Mean of %d books" % story.READERS[1][1]),
    "one_missing": one_missing_front, "two_groups": two_groups_front,
    "table_mean": table_mean_front,
    "pupils_or_books": lambda c: books_table(c, 330),
    "middle_places": lambda c: books_table(c, 330),
    "which_whole": lambda c: years_table(c, 252, 62),
    "use_middles": use_middles_front,
    "same_gap": ("%d names" % CLUB, "%d places" % story.PLACES),
    "same_fraction": same_fraction_front,
    "never_asked": ("“Do you read", "for fun?”"),
}
BACKS = {
    "two_middle": ("Meet in the middle", two_middle_back),
    "share_out": ("Share out the books", share_out_back),
    "rebuild_total": ("Rebuild the total", rebuild_total_back),
    "one_missing": ("Find the total first", one_missing_back),
    "two_groups": ("Put the totals together", two_groups_back),
    "table_mean": ("How many books were there?", table_mean_back),
    "pupils_or_books": ("Pupils or books?", pupils_or_books_back),
    "middle_places": ("Find the two middle places", middle_places_back),
    "which_whole": ("Who is the question about?", which_whole_back),
    "use_middles": ("Use the middle of each group", use_middles_back),
    "same_gap": ("Keep the same gap", same_gap_back),
    "same_fraction": ("Take a quarter of each year", same_fraction_back),
    "never_asked": ("Who never got asked?", never_asked_back),
}
SECOND = {}
PAGES = {
    "four_ways": four_ways, "which_average": which_average,
    "back_to_total": back_to_total, "down_the_columns": down_the_columns,
    "extra_eight": extra_eight, "random_or_systematic": random_or_systematic,
    "sample_to_school": sample_to_school,
}


def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])
