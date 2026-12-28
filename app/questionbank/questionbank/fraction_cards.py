"""Fractions and mixed number skills: 12 teaching cards for three ladders.

Role: content · Part of: questionbank/teaching_cards · Pure

The numbers are at the top. studio/fraction_cards.py and share_cards.py draw
every bar from them, to scale. The two book cards share one book: the first
finds what fraction is left, and the second starts from the pages left.
"""

from fractions import Fraction

from .teaching_card import Card, Mark

# ---- Numbers -----------------------------------------------------------

STRIP = (1, 2, 3, 4), (0, 1)         # sections, and which are shaded
OVER = 12, 5                         # 13/5 is in 37 sets
BETWEEN = 4, 5, 9                    # 4/9 and 5/9
TANK = 5, 8, 27                      # 5/8 full, and 27 litres to fill it
BOOK = Fraction(2, 5), Fraction(1, 4)
UNREAD = 81                          # pages left of the same book
CLOSE = (9, 10), (10, 11)            # 11/12 and 12/13 are in 36
TEAM = 360, Fraction(2, 3), 25       # pupils, who play, and % for the school
BADGES = 43, 8                       # needed, and in each pack
RUN = 3, 45, 20                      # minutes, seconds, and % less
PAY = 14, 8, 12                      # £ an hour, normal hours, hours worked
CLUB = (4, 3), (25, 60)              # juniors to adults, and % of each

UNDERSTANDING = (
    Card("equal_units", "fractions.understanding", "A shaded strip",
         "What fraction is shaded?\nThe small marks are equally spaced.",
         ("strip … 1, 2, 3 and 4 units",),
         marks=(Mark((("uneven strip",) + STRIP,)),)),
    Card("whole_groups", "fractions.understanding", "Fifths",
         "Write this as a mixed number.", ("12/5", "2 2/5"),
         marks=(Mark((("over one",) + OVER,)),)),
    Card("more_marks", "fractions.understanding", "In the gap",
         "Find a fraction between them.",
         ("between 4/9 and 5/9", "between 5/9 and 4/9")),
    Card("gap", "fractions.understanding", "A water tank",
         "How much water does the full tank hold?",
         ("tank is 5/8 full. It needs another 27 litres",),
         marks=(Mark((("part and amount", Fraction(3, 8), 27),)),)),
)

PROBLEMS = (
    Card("pages", "fractions.problems", "A reading challenge",
         "What fraction of the book is still to read?",
         ("2/5 … 1/4 of the remaining pages",),
         marks=(Mark((("one after another",) + BOOK,)),)),
    Card("close", "fractions.problems", "Close fractions",
         "Which is larger? Give a reason,\nwithout a calculator.",
         ("9/10 □ 10/11", "10/11 □ 9/10")),
    Card("book_back", "fractions.problems", "How long is the book?",
         "How many pages are in the book?",
         ("2/5 … 1/4 … 81",)),
)

MIXED = (
    Card("nested", "number.mixed", "The school team",
         "How many play for the school?",
         ("360 pupils … 2/3 of … 25% of",)),
    Card("whole_only", "number.mixed", "Packing badges",
         "How many packs must it buy?\nHow many packs could 43 badges fill?",
         ("43 … packs of 8", "packs of 8 … 43")),
    Card("seconds", "number.mixed", "Race day",
         "How long does the next run take?",
         ("3 minutes 45 seconds … 20% less", "20% less … 3 minutes 45 seconds")),
    Card("split_pay", "number.mixed", "Pay day", "How much do I earn?",
         ("£14 an hour for the first 8 hours … 1 1/2 times … 12 hours",)),
    Card("no_total", "number.mixed", "A sports club",
         "What percentage of all the members\ntrain on Fridays?",
         ("4 : 3 … 25% of the … 60% of the", "3 : 4 … 60% of the … 25% of the")),
)

FRACTIONS = UNDERSTANDING + PROBLEMS + MIXED
