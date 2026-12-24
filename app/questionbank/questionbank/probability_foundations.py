"""Probability foundations v1: what a probability is and what adds up to 1.

Role: generate · Part of: questionbank/probability · Pure

Stages 1 to 11, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/PROBABILITY_FOUNDATIONS.txt. Stages 12 to 18 are in
probability_quantities.py and 19 to 26 in probability_evidence.py. The pools,
pictures and number text they share are in probability_work.py.
"""

from collections import Counter
from fractions import Fraction as F

from . import ladder_kit
from . import probability_evidence as evidence
from . import probability_plan as plan
from . import probability_quantities as quantities
from .probability_work import (
    COLLECTIONS, COLOURS, an, bag, chosen, dec, hundredths, name, need,
    over, part, percent, pick, picture, question, share_of, strip, table)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- A. What can happen? ---------------------------------------------

def hand_in_the_bag(rng):
    items = bag(rng, "BRBBGRRBGB", 10, 6)
    counts = Counter(items)
    most, _, least = (letter for letter, _ in counts.most_common())
    shown = picture("counters", shared=True, items=items)
    who = name(rng, "Ali")
    asked = pick(rng, "B", "RBG")
    return [
        question("possible",
                 "What colour could it be? Write down every possibility.",
                 "Red, blue or green", figure=shown),
        question("possible", "How many counters are there to pick from?",
                 len(items), figure=shown),
        question("possible",
                 "How many of the counters are %s?" % COLOURS[asked],
                 counts[asked], figure=shown),
        question("possible_error",
                 ["%s says, “There are three colours, so each colour is "
                  "equally likely.”" % who, "Is %s right? Explain." % who],
                 "No",
                 ["There are %d %s counters but only %d %s ones, so %s is more "
                  "likely." % (counts[most], COLOURS[most], counts[least],
                               COLOURS[least], COLOURS[most]),
                  "It is the counters that are equally likely, not the "
                  "colours."], figure=shown),
    ]


FACES = range(1, 7)


def listed(values):
    return ", ".join(str(v) for v in values)


def both(values):
    values = [str(v) for v in values]
    return values[0] if len(values) == 1 else (
        ", ".join(values[:-1]) + " and " + values[-1])


def what_do_we_want(rng):
    dice = picture("dice", shared=True)
    ask = "Write down the successful outcomes."
    kind = pick(rng, "even", ("even", "odd"))
    edge = pick(rng, 4, (2, 3, 4, 5))
    up = pick(rng, True, (True, True, False) if 3 <= edge <= 4 else (edge < 4,))
    if up:
        strict, loose = "greater than", "at least"
        first = [n for n in FACES if n > edge]
        second = [n for n in FACES if n >= edge]
    else:
        strict, loose = "less than", "at most"
        first = [n for n in FACES if n < edge]
        second = [n for n in FACES if n <= edge]
    sides, lose = pick(rng, (8, (1, 2)), [
        (n, pair) for n in (8, 10, 12)
        for pair in ((1, 2), (1, 3), (2, 3), (n - 1, n), (1, n), (2, n))])
    who = name(rng, "Sam")
    return [
        question("successful", ["We want an %s number." % kind, ask],
                 listed(n for n in FACES if n % 2 == (kind == "odd")),
                 figure=dice),
        question("successful",
                 ["We want a number %s %d." % (strict, edge), ask],
                 listed(first), figure=dice),
        question("successful",
                 ["We want a number that is %s %d." % (loose, edge), ask],
                 listed(second),
                 ["“%s %d” includes %d." % (loose.capitalize(), edge, edge)],
                 figure=dice),
        question("successful_meaning",
                 ["Another die is numbered 1 to %d. You lose if you roll %s or "
                  "%s. %s wants the probability of losing."
                  % (sides, an_number(lose[0]), an_number(lose[1]), who),
                  "What are the successful outcomes? Explain."],
                 "%d and %d" % lose,
                 ["Successful means the outcomes the question asks about, even "
                  "when they are bad news."], figure=dice),
    ]


def an_number(n):
    return ("an " if n in (8, 11) else "a ") + str(n)


# ---- B. Successful over possible -------------------------------------

def successful_over_possible(rng):
    first = bag(rng, "GBRBBGRBRB", 10, 6)
    wanted = pick(rng, "B", "RBG")
    second = bag(rng, "RGBRRGBG", 8, 4, False)   # so the bottom number changes
    other = pick(rng, "G", [c for c in "RBG" if c != wanted])
    drawer, case = two_collections(rng, 0, 1)
    a, b = chosen(rng, (4, 7), lambda r: distinct(r, 3, 9))
    c, d = chosen(rng, (3, 5), lambda r: distinct(r, 2, 8))
    need((a, b) != (c, d))
    who = name(rng, "Kai")
    return [
        question("fraction_boxes",
                 ["P(%s) means the probability of picking %s. The %s counters "
                  "are the successful ones." % ((COLOURS[wanted],) * 3),
                  "Fill in the boxes.", "P(%s) = □/□" % COLOURS[wanted]],
                 "P(%s) = %s" % (COLOURS[wanted],
                                 over(first.count(wanted), len(first))),
                 figure=picture("counters", items=first, wanted=wanted)),
        question("fraction_boxes",
                 ["Here is a different bag. Now the %s counters are the "
                  "successful ones." % COLOURS[other],
                  "Fill in the boxes.", "P(%s) = □/□" % COLOURS[other]],
                 "P(%s) = %s" % (COLOURS[other],
                                 over(second.count(other), len(second))),
                 figure=picture("counters", items=second),
                 worked=picture("counters", items=second, wanted=other)),
        question("fraction",
                 ["%s holds %d %s %s and %d %s %s. One is picked at random."
                  % (an(drawer[0]).capitalize(), a, drawer[3][0], drawer[1],
                     b, drawer[3][1], drawer[1]),
                  "Find P(%s)." % drawer[3][0]],
                 "P(%s) = %s" % (drawer[3][0], over(a, a + b)),
                 ["%d + %d = %d %s to pick from" % (a, b, a + b, drawer[1])]),
        question("fraction_error",
                 ["%s holds %d %s %s and %d %s %s. %s says P(%s) = %s."
                  % (an(case[0]).capitalize(), c, case[3][0], case[1], d,
                     case[3][1], case[1], who, case[3][0], over(c, d)),
                  "What has %s counted for the bottom number? Write the correct "
                  "probability." % who],
                 "P(%s) = %s" % (case[3][0], over(c, c + d)),
                 ["%s counted only the %s %s." % (who, case[3][1], case[1]),
                  "All %d + %d = %d %s could be picked."
                  % (c, d, c + d, case[1])]),
    ]


def distinct(rng, low, high):
    a, b = rng.randint(low, high), rng.randint(low, high)
    need(a != b)
    return a, b


def two_collections(rng, i, j):
    if rng is None:
        return COLLECTIONS[i], COLLECTIONS[j]
    return rng.sample(COLLECTIONS, 2)


def same_bag(rng):
    items = bag(rng, "RBGBRRBGBRGB", 12, 7)
    counts, size = Counter(items), len(items)
    shown = picture("counters", shared=True, items=items)
    one, two = pick(rng, "RG", ("RG", "RB", "BG"))
    left_out = pick(rng, "R", "RBG")
    rest = [c for c in "RBG" if c != left_out]
    missing = pick(rng, "yellow", ("yellow", "white", "black", "purple", "pink"))
    pair = "%s or %s" % (COLOURS[one], COLOURS[two])
    return [
        question("fraction", "Find P(%s)." % pair,
                 "P(%s) = %s" % (pair, over(counts[one] + counts[two], size)),
                 ["%d + %d = %d successful" % (counts[one], counts[two],
                                              counts[one] + counts[two])],
                 figure=shown),
        question("fraction", "Find P(not %s)." % COLOURS[left_out],
                 "P(not %s) = %s" % (COLOURS[left_out],
                                     over(size - counts[left_out], size)),
                 ["%d %s and %d %s" % (counts[rest[0]], COLOURS[rest[0]],
                                       counts[rest[1]], COLOURS[rest[1]])],
                 figure=shown),
        question("extreme",
                 ["Find P(%s)." % missing, "What does your answer tell you?"],
                 "P(%s) = 0/%d = 0" % (missing, size),
                 ["There are no %s counters, so it is impossible." % missing],
                 figure=shown),
        question("extreme",
                 ["Find P(red, blue or green).",
                  "What does your answer tell you?"],
                 "P(red, blue or green) = %d/%d = 1" % (size, size),
                 ["Every counter is red, blue or green, so it is certain."],
                 figure=shown),
    ]


WORDS = (("PROBABILITY", "B"), ("PROBABILITY", "I"), ("MISSISSIPPI", "S"),
         ("MISSISSIPPI", "P"), ("STATISTICS", "S"), ("STATISTICS", "T"),
         ("PARALLELOGRAM", "L"), ("PARALLELOGRAM", "A"), ("PARALLELOGRAM", "R"),
         ("CORNWALL", "L"), ("SUCCESSFUL", "S"), ("SUCCESSFUL", "C"),
         ("HEXAGON", "E"), ("DIFFERENCE", "E"), ("DIFFERENCE", "F"),
         ("ENGINEERING", "N"), ("ENGINEERING", "G"), ("RECTANGLE", "E"),
         ("ISOSCELES", "S"), ("BANANA", "A"))

DIE_EVENTS = {
    "multiple of 3": (3, 6), "square number": (1, 4), "prime number": (2, 3, 5),
    "factor of 6": (1, 2, 3, 6), "factor of 4": (1, 2, 4),
    "number less than 3": (1, 2), "number greater than 1": (2, 3, 4, 5, 6),
    "number less than 6": (1, 2, 3, 4, 5),
}


def count_for_yourself(rng):
    event = pick(rng, "multiple of 3", DIE_EVENTS)
    top, step = chosen(rng, (20, 6), lambda r: (
        r.choice((12, 15, 16, 20, 25, 30)), r.randint(3, 9)))
    multiples = list(range(step, top + 1, step))
    need(len(multiples) >= 2)
    word, letter = pick(rng, WORDS[0], WORDS)
    end = pick(rng, 9, (7, 8, 9, 10, 11, 13, 15, 16, 17))
    who = name(rng, "Ben")
    evens = list(range(2, end + 1, 2))
    fair = end % 2 == 0
    return [
        question("fraction", ["A fair die is rolled.", "Find P(%s)." % event],
                 "P(%s) = %s" % (event, over(len(DIE_EVENTS[event]), 6)),
                 ["Successful: %s" % both(DIE_EVENTS[event])]),
        question("fraction",
                 ["A whole number from 1 to %d is picked at random." % top,
                  "Find P(multiple of %d)." % step],
                 "P(multiple of %d) = %s" % (step, over(len(multiples), top)),
                 ["Successful: %s" % both(multiples)]),
        question("fraction",
                 ["The letters of %s are on %d cards. One card is picked at "
                  "random." % (word, len(word)), "Find P(%s)." % letter],
                 "P(%s) = %s" % (letter, over(word.count(letter), len(word))),
                 ["%d of the %d cards show %s %s." % (
                     word.count(letter), len(word),
                     "an" if letter in "AEFILMNORSX" else "a", letter)]),
        question("fraction_error",
                 ["A whole number from 1 to %d is picked at random. %s says "
                  "P(even) = 1/2, because every number is odd or even."
                  % (end, who), "Is %s right? Explain." % who],
                 ("Yes, " if fair else "No, ")
                 + "P(even) = %s" % over(len(evens), end),
                 ["Even: %s" % both(evens),
                  "There are %d even and %d odd numbers, so %s." % (
                      len(evens), end - len(evens),
                      "the two are equally likely" if fair
                      else "odd is more likely")]),
    ]


# ---- C. What does the number mean? -----------------------------------

CHANCES = (
    ("A fair coin is flipped.", "getting heads", "Even chance"),
    ("A fair die is rolled.", "getting an even number", "Even chance"),
    ("A fair die is rolled.", "getting a 7", "Impossible"),
    ("A fair die is rolled.", "getting a number less than 7", "Certain"),
    ("A fair die is rolled.", "getting a 6", "Unlikely"),
    ("A fair die is rolled.", "getting a number greater than 1", "Likely"),
    ("A bag holds 9 red counters and 1 blue counter. One is picked at random.",
     "picking blue", "Unlikely"),
    ("A bag holds 9 red counters and 1 blue counter. One is picked at random.",
     "picking red", "Likely"),
    ("A bag holds 6 red counters and nothing else. One is picked at random.",
     "picking red", "Certain"),
    ("A bag holds 5 green and 5 white counters. One is picked at random.",
     "picking white", "Even chance"),
    ("A whole number from 1 to 20 is picked at random.",
     "getting a number greater than 20", "Impossible"),
    ("A whole number from 1 to 20 is picked at random.",
     "getting a number less than 3", "Unlikely"),
    ("A whole number from 1 to 20 is picked at random.",
     "getting a number greater than 2", "Likely"),
)
TOO_BIG = ("1.2", "1.5", "2.4", "120%", "105%", "1.05", "3", "110%", "1.75")


def how_likely(rng):
    given, wanted, answer = pick(rng, CHANCES[0], CHANCES)
    box, things, _, kinds = pick(
        rng, ("box", "chocolates", "", ("milk", "dark")), COLLECTIONS)
    tenths = pick(rng, 8, (1, 2, 3, 4, 6, 7, 8, 9))
    impossible = pick(rng, True, (True, False))
    kind = "impossible" if impossible else "certain"
    who, claim = name(rng, "Priya"), pick(rng, "1.2", TOO_BIG)
    game = pick(rng, "winning a game",
                ("winning a game", "rain tomorrow", "a bus being late",
                 "picking a red counter", "scoring a penalty"))
    one = "100%" if "%" in claim else "1"
    return [
        question("scale_word",
                 [given, "Which word on the scale describes the chance of %s?"
                  % wanted], answer,
                 figure=picture("scale", above=True, words=True)),
        question("scale_mark",
                 ["%s holds %d %s %s and %d %s %s. One is picked at random."
                  % (an(box).capitalize(), tenths, kinds[0],
                     things if tenths > 1 else things[:-1],
                     10 - tenths, kinds[1],
                     things if tenths < 9 else things[:-1]),
                  "Draw a cross on the scale to show P(%s)." % kinds[0]],
                 "A cross at %s" % dec(F(tenths, 10)), figure=picture("scale"),
                 worked=picture("scale", mark=tenths)),
        question("extreme_event",
                 "Think of something that is %s. Write it down, then write its "
                 "probability." % kind,
                 "The probability is %d" % (not impossible),
                 ["For example, rolling a 7 on an ordinary die." if impossible
                  else "For example, rolling a number less than 7 on an "
                       "ordinary die."]),
        question("scale_error",
                 ["%s works out that the probability of %s is %s."
                  % (who, game, claim),
                  "How can you tell that %s has made a mistake?" % who],
                 "A probability cannot be more than %s" % one,
                 ["%s means certain, and nothing is more likely than certain."
                  % one]),
    ]


WEATHER = ("rain tomorrow", "snow tomorrow", "a train being late",
           "winning a prize", "a seed growing", "a goal from a penalty")


def three_ways(rng):
    shaded = pick(rng, 35, [n for n in range(11, 96) if n % 10])
    top, bottom = chosen(rng, (3, 10), lambda r: unit(r, (10, 5, 4, 20)))
    word = pick(rng, "red", ("red", "win", "late", "heads", "white"))
    decimal = pick(rng, F(4, 10), [F(n, 100) for n in range(4, 98)
                                   if n not in (50,)])
    event = pick(rng, WEATHER[0], WEATHER)
    n, tenth = pick(rng, (3, True), [(n, t) for n in range(2, 10)
                                     for t in (True, False)])
    who = name(rng, "Lena")
    claim = F(n, 10 if tenth else 100)
    tens = decimal.denominator in (2, 5, 10)
    return [
        question("convert_square",
                 ["This square is split into 100 equal parts.",
                  "Write the shaded part as a percentage and as a decimal."],
                 "%d%% and %s" % (shaded, dec(F(shaded, 100))),
                 figure=picture("square", shaded=shaded, colour="green")),
        question("convert",
                 ["P(%s) = %s" % (word, over(top, bottom)),
                  "Write this as a decimal and as a percentage."],
                 "%s and %s" % (dec(F(top, bottom)), percent(F(top, bottom))),
                 ["%s = %s" % (over(top, bottom),
                               over(top * 100 // bottom, 100))]),
        question("convert",
                 ["The probability of %s is %s." % (event, dec(decimal)),
                  "Write this as a percentage and as a fraction."],
                 "%s and %s" % (percent(decimal),
                                over(int(decimal * 10), 10) if tens
                                else over(int(decimal * 100), 100)),
                 ["%s is also correct." % over(int(decimal * 100), 100)]
                 if tens else []),
        question("convert_error",
                 ["%s says %s is the same as %d%%." % (who, dec(claim), n),
                  "Is %s right? Explain." % who],
                 "No, %s = %s" % (dec(claim), percent(claim)) if tenth
                 else "Yes",
                 ["%s = %s" % (dec(claim), over(int(claim * 100), 100)),
                  "%d%% is %s, which is %s." % (n, over(n, 100),
                                               dec(F(n, 100)))]
                 if tenth else
                 ["%s = %s, and that is %d%%." % (dec(claim), over(n, 100), n)]),
    ]


def unit(rng, bottoms):
    bottom = rng.choice(bottoms)
    top = rng.randint(1, bottom - 1)
    need(F(top, bottom) != F(1, 2))
    return top, bottom


SCHEDULE = {F(1, 5): "5th", F(1, 10): "10th", F(1, 4): "4th", F(1, 20): "20th"}


def what_it_means(rng):
    def make(r):
        p, size = hundredths(r, 15, 45), r.choice((40, 60, 80, 120, 140, 160))
        need(p * 100 % 10 == 5)
        need((p * size).denominator == 1 and p * size > 3)
        return p, size
    p, size = chosen(rng, (F(15, 100), 80), make)
    blue = int(p * size)

    def make_rest(r):
        q, n = hundredths(r, 10, 80), r.choice((20, 40, 60, 80, 120))
        need(q != p and (q * n).denominator == 1 and n != size)
        return q, n
    q, tub = chosen(rng, (F(35, 100), 60), make_rest)
    kept = int(q * tub)
    colour = pick(rng, "blue", ("blue", "red", "green"))
    box = pick(rng, COLLECTIONS[6], COLLECTIONS[2:])
    chance = pick(rng, F(1, 5), SCHEDULE)
    who = name(rng, "Mo")
    prize, wins = pick(rng, ("winning on a machine", "wins"), (
        ("winning on a machine", "wins"), ("winning a raffle game", "wins"),
        ("a spinner landing on red", "lands on red"),
        ("a scratch card winning", "wins")))
    per = int(chance * 100)
    return [
        question("meaning_square",
                 ["P(%s) = %s for a bag of counters. Imagine the bag holds 100 "
                  "counters." % (colour, dec(p)),
                  "How many would be %s? Shade them on the square." % colour],
                 int(p * 100),
                 ["%s = %s = %s" % (dec(p), over(int(p * 100), 100), percent(p))],
                 figure=picture("square", shaded=0, colour=colour),
                 worked=picture("square", shaded=int(p * 100), colour=colour)),
        question("meaning_part",
                 ["The bag really holds %d counters, and P(%s) = %s."
                  % (size, colour, dec(p)),
                  "How many of the counters are %s?" % colour], blue,
                 share_of(p, size, "%s counters" % colour)),
        question("meaning_rest",
                 ["%s holds %d %s. P(%s) = %s."
                  % (an(box[0]).capitalize(), tub, box[1], box[3][0], dec(q)),
                  "How many of the %s are not %s?" % (box[1], box[3][0])],
                 tub - kept,
                 ["%s of %d is %d, and %d - %d = %d." % (
                     percent(q), tub, kept, tub, kept, tub - kept),
                  "Or find %s of %d." % (percent(1 - q), tub)]),
        question("meaning_error",
                 ["The probability of %s is %s. %s says, “So every %s go %s.”"
                  % (prize, dec(chance), who, SCHEDULE[chance], wins),
                  "Explain what %s does mean." % dec(chance)],
                 "About %d in every 100 goes, on average" % per,
                 ["Each go is random, so the successes do not come in a "
                  "pattern."]),
    ]


# ---- D. Something has to happen --------------------------------------

def split(rng, count, low=5, step=5):
    """count probabilities that add up to 1, as multiples of step hundredths."""
    values = [rng.randrange(low, 65, step) for _ in range(count - 1)]
    values.append(100 - sum(values))
    need(values[-1] >= low)
    return [F(v, 100) for v in values]


def three_shares(rng):
    values = split(rng, 3, 15)
    need(len(set(values)) == 3)
    return values


JOURNEYS = (("A bus is early, on time or late.", ("Early", "On time", "Late")),
            ("A team wins, draws or loses.", ("Win", "Draw", "Lose")),
            ("A traffic light is red, amber or green.",
             ("Red", "Amber", "Green")),
            ("A parcel arrives today, tomorrow or later.",
             ("Today", "Tomorrow", "Later")))
SPINNER = (("Red", "Blue", "Green", "White"), ("A", "B", "C", "D"),
           ("1", "2", "3", "4"))


def chance_table(heading, names, values):
    return table([[heading] + list(names),
                  ["Probability"] + ["" if v is None else v for v in values]])


def event_name(text):
    return text if len(text) == 1 or text.isdigit() else text.lower()


def something_happens(rng):
    a = chosen(rng, [F(3, 10), F(5, 10), F(2, 10)], three_shares)
    b = chosen(rng, [F(40, 100), F(35, 100), F(25, 100)], three_shares)
    need(a != b)
    letters = pick(rng, "ABC", ("ABC", "PQR", "XYZ"))
    names = pick(rng, SPINNER[0], SPINNER)
    values = chosen(rng, [F(10, 100), F(45, 100), F(20, 100), F(25, 100)],
                    lambda r: split(r, 4))
    gap = pick(rng, 2, range(4))
    story, results = pick(rng, JOURNEYS[0], JOURNEYS)

    def broken(r):
        found = [r.randrange(15, 65, 5) for _ in range(3)]
        need(sum(found) in (110, 90, 105, 95, 120))
        return [F(v, 100) for v in found]
    bad = chosen(rng, [F(15, 100), F(60, 100), F(35, 100)], broken)
    shown = [None if i == gap else dec(v) for i, v in enumerate(values)]
    known = [v for i, v in enumerate(values) if i != gap]
    looks = ("red", "blue", "green")
    rest = 1 - b[2]
    return [
        question("total_one",
                 ["The strip shows the probability of picking each colour from "
                  "a bag. Add the three probabilities up.",
                  "Why is this the answer you should get?"], "1",
                 ["Every counter in the bag is one of these colours, so "
                  "something on the strip has to happen."],
                 figure=strip([part(v, dec(v), look, look)
                               for v, look in zip(a, looks)])),
        question("missing",
                 ["A spinner lands on %s, %s or %s." % tuple(letters),
                  "Find P(%s)." % letters[2]],
                 "P(%s) = %s" % (letters[2], dec(b[2])),
                 ["%s + %s = %s" % (dec(b[0]), dec(b[1]), dec(rest)),
                  "1 - %s = %s" % (dec(rest), dec(b[2]))],
                 figure=strip([part(b[0], dec(b[0]), letters[0], "green"),
                               part(b[1], dec(b[1]), letters[1], "orange"),
                               part(b[2], "?", letters[2], "hidden")],
                              total="1")),
        question("missing",
                 ["The table shows the probabilities for another spinner.",
                  "Find P(%s)." % event_name(names[gap])],
                 "P(%s) = %s" % (event_name(names[gap]), dec(values[gap])),
                 ["%s = %s" % (" + ".join(dec(v) for v in known),
                               dec(sum(known))),
                  "1 - %s = %s" % (dec(sum(known)), dec(values[gap]))],
                 figure=chance_table("Result", names, shown)),
        question("total_error",
                 [story, "Explain why the probabilities in this table cannot "
                  "be right."],
                 "They add up to %s, not 1" % dec(sum(bad)),
                 [" + ".join(dec(v) for v in bad) + " = " + dec(sum(bad))],
                 figure=chance_table("Result", results, [dec(v) for v in bad])),
    ]


COMPLEMENTS = (("it rains", "it does not rain"),
               ("a team wins", "a team does not win"),
               ("a player scores", "a player does not score"),
               ("a seed grows", "a seed does not grow"),
               ("a train is on time", "a train is not on time"))


UNLIKELY = (("a train is late", "a train is not late"),
            ("a light bulb is faulty", "a light bulb is not faulty"),
            ("an egg is cracked", "an egg is not cracked"),
            ("it snows", "it does not snow"))


def happens_or_not(rng):
    p = pick(rng, F(3, 10), [F(n, 100) for n in range(15, 90, 5) if n != 50])
    colour = pick(rng, "red", ("red", "blue", "green"))
    percent_p = pick(rng, 35, [n for n in range(4, 97) if n % 10 and n != 50])
    first = pick(rng, COMPLEMENTS[0], COMPLEMENTS)
    second = pick(rng, UNLIKELY[0], UNLIKELY)
    top, bottom = chosen(rng, (2, 9), lambda r: unit(r, (7, 8, 9, 11, 12, 13)))
    game = pick(rng, "winning a game",
                ("winning a game", "winning a raffle", "hitting a target",
                 "picking a red card"))
    word = {"winning a game": "winning", "winning a raffle": "winning",
            "hitting a target": "hitting", "picking a red card": "red"}[game]
    small = pick(rng, F(8, 100), [F(n, 100) for n in range(2, 10)])
    right = pick(rng, True, (True, False))
    who = name(rng, "Jay")
    truth = 1 - small
    claim = truth if right else 1 - small * 10
    return [
        question("complement",
                 ["P(%s) = %s" % (colour, dec(p)), "Find P(not %s)." % colour],
                 "P(not %s) = %s" % (colour, dec(1 - p)),
                 ["1 - %s = %s" % (dec(p), dec(1 - p))],
                 figure=strip([part(p, dec(p), colour, colour),
                               part(1 - p, "?", "not " + colour, "hidden")],
                              total="1")),
        question("complement",
                 ["The probability that %s is %d%%." % (first[0], percent_p),
                  "Find the probability that %s." % first[1]],
                 "%d%%" % (100 - percent_p),
                 ["100%% - %d%% = %d%%" % (percent_p, 100 - percent_p)]),
        question("complement",
                 ["The probability of %s is %s." % (game, over(top, bottom)),
                  "Find P(not %s)." % word],
                 "P(not %s) = %s" % (word, over(bottom - top, bottom)),
                 ["%s - %s = %s" % (over(bottom, bottom), over(top, bottom),
                                    over(bottom - top, bottom))]),
        question("complement_error",
                 ["The probability that %s is %s. %s says the probability that "
                  "%s is %s." % (second[0], dec(small), who, second[1],
                                 dec(claim)),
                  "Is %s right? Explain." % who],
                 "Yes" if right else "No, it is %s" % dec(truth),
                 ["1 - %s = %s" % (dec(small), dec(truth))]
                 + ([] if right else ["%s used %s instead of %s." % (
                     who, dec(small * 10), dec(small))])),
    ]


MATCHES = (("A team wins, draws or loses.", "winning", "win", "a draw", "draw",
            "losing", "lose"),
           ("A bus is early, on time or late.", "being on time", "on time",
            "late", "late", "early", "early"),
           ("A bag holds red, white and black counters.", "picking red", "red",
            "white", "white", "black", "black"))


def share_what_is_left(rng):
    names = pick(rng, SPINNER[2], SPINNER)

    def make_equal(r):
        a, b = hundredths(r, 10, 60), hundredths(r, 10, 60)
        left = 1 - a - b
        need(left >= F(1, 10) and a != b)
        need((left / 2 * 100).denominator == 1)
        return a, b
    a, b = chosen(rng, (F(3, 10), F(4, 10)), make_equal)
    left = 1 - a - b

    def make_twice(r):
        p = hundredths(r, 10, 85)
        third = (1 - p) / 3
        need((third * 100).denominator == 1 and p not in (third, 2 * third))
        return p
    p = chosen(rng, F(55, 100), make_twice)
    third = (1 - p) / 3
    story, given, _, more, asked, less, _ = pick(rng, MATCHES[0], MATCHES)

    def make_x(r):
        known, extra = hundredths(r, 10, 50), hundredths(r, 5, 30)
        x = (1 - known - extra) / 2
        need((x * 100).denominator == 1 and x >= F(5, 100))
        need(len({known, x, x + extra}) == 3)
        return known, extra
    known, extra = chosen(rng, (F(2, 10), F(1, 10)), make_x)
    x = (1 - known - extra) / 2
    top, step = pick(rng, (50, 10), (
        (50, 10), (40, 10), (60, 20), (30, 10), (80, 20), (100, 20), (100, 25),
        (60, 15), (45, 15), (70, 10), (36, 12), (44, 11), (75, 25)))
    few = list(range(step, top + 1, step))
    third_names = pick(rng, SPINNER[1][:3], (
        SPINNER[1][:3], ("Red", "Blue", "Green"), ("Win", "Draw", "Lose")))
    return [
        question("share_equal",
                 ["A spinner lands on %s, %s, %s or %s. P(%s) and P(%s) are "
                  "equal." % (tuple(event_name(n) for n in names)
                              + tuple(event_name(n) for n in names[2:])),
                  "Find P(%s)." % event_name(names[3])],
                 "P(%s) = %s" % (event_name(names[3]), dec(left / 2)),
                 ["1 - %s - %s = %s" % (dec(a), dec(b), dec(left)),
                  "%s ÷ 2 = %s" % (dec(left), dec(left / 2))],
                 figure=chance_table("Result", names,
                                     [dec(a), dec(b), None, None])),
        question("share_twice",
                 ["%s The probability of %s is %s. %s is twice as likely as "
                  "%s." % (story, given, dec(p), more.capitalize(), less),
                  "Find P(%s)." % asked],
                 "P(%s) = %s" % (asked, dec(2 * third)),
                 ["1 - %s = %s is left" % (dec(p), dec(1 - p)),
                  "That is 3 equal parts of %s: 2 for %s and 1 for %s."
                  % (dec(third), more, less)]),
        question("share_algebra",
                 ["The table shows the probability of each result.",
                  "Find the value of x."],
                 "x = %s" % dec(x),
                 ["%s + x + x + %s = 1" % (dec(known), dec(extra)),
                  "2x = 1 - %s = %s" % (dec(known + extra),
                                        dec(1 - known - extra)),
                  "x = %s" % dec(x)],
                 figure=chance_table("Result", third_names,
                                     [dec(known), "x", "x + " + dec(extra)])),
        question("easier_event",
                 ["A whole number from 1 to %d is picked at random. Find "
                  "P(not a multiple of %d)." % (top, step),
                  "Which numbers did you count, and why?"],
                 "P(not a multiple of %d) = %s" % (
                     step, over(top - len(few), top)),
                 ["There are only %d multiples of %d: %s." % (
                     len(few), step, both(few)),
                  "Count those, then %d - %d = %d." % (
                      top, len(few), top - len(few))]),
    ]


# ---- The ladder ------------------------------------------------------

BUILDERS = (hand_in_the_bag, what_do_we_want, successful_over_possible,
            same_bag, count_for_yourself, how_likely, three_ways,
            what_it_means, something_happens, happens_or_not,
            share_what_is_left) + quantities.BUILDERS + evidence.BUILDERS


def sections(seed):
    """All 26 stages. Seed 0 is Set A."""
    yield from ladder_kit.vary(KEY, BUILDERS, plan.STAGES, seed,
                               plan.expected_form)
