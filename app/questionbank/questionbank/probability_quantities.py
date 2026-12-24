"""Probability foundations, stages 12 to 18: finding and expecting numbers.

Role: generate · Part of: questionbank/probability · Pure

Blocks E and F of docs/PROBABILITY_FOUNDATIONS.txt. A probability is used as
a share: find the part, the whole, or what to expect. The ladder itself is
probability_foundations.py.
"""

from fractions import Fraction as F

from .probability_work import (
    COLLECTIONS, an, big, build_up, chosen, dec, hundredths, name, need, over,
    part, percent, pick, picture, question, share_of, strip)


# ---- E. Work backwards -----------------------------------------------

THREES = (("a box", "sweets", ("lime", "cherry", "orange")),
          ("a bag", "counters", ("red", "blue", "green")),
          ("a jar", "buttons", ("black", "white", "brown")),
          ("a tub", "beads", ("silver", "gold", "clear")))


def whole_share(rng, low, high, sizes, least=2):
    """A probability in hundredths and a total that it divides exactly."""
    p, size = hundredths(rng, low, high), rng.choice(sizes)
    need((p * size).denominator == 1 and p * size >= least)
    return p, size


def several(rng, count):
    """Different collections, so neighbouring questions change example."""
    if rng is None:
        return [COLLECTIONS[i] for i in (2, 4, 3, 6)[:count]]
    return rng.sample(COLLECTIONS, count)


def how_many(rng):
    first, second, _, last = several(rng, 4)
    bottom, each = chosen(rng, (5, 8), lambda r: (
        r.choice((3, 4, 5, 6, 8)), r.randint(3, 12)))
    p, size = chosen(rng, (F(35, 100), 60), lambda r: whole_share(
        r, 15, 85, (40, 60, 80, 120, 140, 160, 200)))
    need(p != F(1, 2))
    place, things, kinds = pick(rng, THREES[0], THREES)

    def make_rest(r):
        a, b, n = hundredths(r, 15, 55), hundredths(r, 15, 55), r.choice(
            (20, 40, 60, 80, 120, 200))
        rest = 1 - a - b
        need(rest >= F(1, 10) and a != b)
        need(all((v * n).denominator == 1 for v in (a, b, rest)))
        return a, b, n
    a, b, n = chosen(rng, (F(30, 100), F(45, 100), 80), make_rest)
    rest = 1 - a - b

    def make_check(r):
        q, m = hundredths(r, 15, 85), r.choice((10, 12, 14, 18, 20, 24, 25, 28,
                                               30, 36, 40, 44, 50))
        return q, m
    q, m = chosen(rng, (F(25, 100), 30), make_check)
    fits = (q * m).denominator == 1
    return [
        question("find_part",
                 ["%s holds %d %s. P(%s) = 1/%d." % (
                     an(first[0]).capitalize(), bottom * each, first[1],
                     first[3][0], bottom),
                  "How many of the %s are %s?" % (first[1], first[3][0])], each,
                 ["%d ÷ %d = %d" % (bottom * each, bottom, each)],
                 figure=strip([part(F(1, bottom), "?" if i == 0 else "",
                                    first[3][0] if i == 0 else "",
                                    "green" if i == 0 else "pale")
                               for i in range(bottom)],
                              total="%d %s" % (bottom * each, first[1]))),
        question("find_part",
                 ["%s holds %d %s. P(%s) = %s." % (
                     an(second[0]).capitalize(), size, second[1], second[3][0],
                     dec(p)),
                  "How many of the %s are %s?" % (second[1], second[3][0])],
                 dec(p * size),
                 share_of(p, size, "%s %s" % (second[3][0], second[1]))),
        question("find_rest",
                 ["There are %d %s in %s. P(%s) = %s and P(%s) = %s. The rest "
                  "are %s." % (n, things, place, kinds[0], dec(a), kinds[1],
                               dec(b), kinds[2]),
                  "How many are %s?" % kinds[2]], dec(rest * n),
                 ["1 - %s - %s = %s" % (dec(a), dec(b), dec(rest)),
                  "%s × %d = %s" % (dec(rest), n, dec(rest * n))]),
        question("whole_number",
                 ["%s holds %d %s. Could P(%s) be %s? Explain." % (
                     an(last[0]).capitalize(), m, last[1], last[3][0], dec(q))],
                 "Yes" if fits else "No",
                 ["%s × %d = %s" % (dec(q), m, dec(q * m)),
                  "There could be %s %s %s." % (dec(q * m), last[3][0], last[1])
                  if fits else
                  "The number of %s has to be a whole number." % last[1]]),
    ]


def how_many_altogether(rng):
    first, second, third, last = several(rng, 4)
    bottom, each = chosen(rng, (4, 6), lambda r: (
        r.choice((3, 4, 5, 6)), r.randint(3, 12)))

    def make_percent(r):
        p = F(r.choice((15, 35, 45, 12, 30, 40, 60, 5, 20)), 100)
        size = r.choice((20, 40, 50, 60, 80, 100, 120, 200))
        need((p * size).denominator == 1 and p * size >= 4)
        return p, size
    p, size = chosen(rng, (F(15, 100), 80), make_percent)

    def make_fraction(r):
        q = F(*r.choice(((3, 8), (5, 8), (2, 7), (3, 7), (4, 7), (5, 6),
                         (2, 3), (7, 8))))
        return q, q.denominator * r.randint(3, 11)
    q, n = chosen(rng, (F(3, 8), 56), make_fraction)

    def make_claim(r):
        s, m = F(r.choice((20, 30, 40, 60, 70)), 100), r.choice(
            (30, 40, 50, 60, 70, 80, 90))
        need((s * m).denominator == 1 and m != size)
        return s, m
    s, m = chosen(rng, (F(30, 100), 60), make_claim)
    count, who = int(s * m), name(rng, "Eve")
    return [
        question("find_total",
                 ["%d of the %s in %s are %s. P(%s) = 1/%d." % (
                     each, first[1], an(first[0]), first[3][0], first[3][0],
                     bottom),
                  "How many %s are there altogether?" % first[1]],
                 bottom * each,
                 ["%d equal parts of %d: %d × %d = %d" % (
                     bottom, each, bottom, each, bottom * each)],
                 figure=strip([part(F(1, bottom), str(each) if i == 0 else "",
                                    first[3][0] if i == 0 else "",
                                    "green" if i == 0 else "pale")
                               for i in range(bottom)], total="?")),
        question("find_total",
                 ["%s holds %s %s %s. P(%s) = %s." % (
                     an(second[0]).capitalize(), dec(p * size), second[3][0],
                     second[1], second[3][0], dec(p)),
                  "How many %s are there altogether?" % second[1]], size,
                 build_up(p, int(p * size), second[0]),
                 figure=strip([part(p, percent(p), dec(p * size), "green"),
                               part(1 - p, percent(1 - p), "", "pale")],
                              total="?")),
        question("find_total",
                 ["%s holds %s %s %s. P(%s) = %s." % (
                     an(third[0]).capitalize(), dec(q * n), third[3][0],
                     third[1], third[3][0], q),
                  "How many %s are there altogether?" % third[1]], n,
                 build_up(q, int(q * n), third[1])),
        question("total_too_small",
                 ["%s holds %d %s %s, and P(%s) = %s. %s says it holds "
                  "%d × %s = %s %s altogether." % (
                      an(last[0]).capitalize(), count, last[3][0], last[1],
                      last[3][0], dec(s), who, count, dec(s), dec(s * count),
                      last[1]),
                  "How can you tell this is wrong before you work anything out? "
                  "Find the correct number."], m,
                 ["The %s already holds %d %s %s, so there must be more than "
                  "that." % (last[0], count, last[3][0], last[1])]
                 + build_up(s, count, last[0])),
    ]


def use_what_is_left(rng):
    first, second, _, last = several(rng, 4)
    place, things, kinds = pick(rng, THREES[1], THREES)

    def make(r):
        p, n = F(r.choice((10, 15, 20, 25, 30, 35, 40, 45, 55, 60, 70, 75)), 100
                 ), r.choice((20, 30, 40, 50, 60, 80, 100, 120))
        need((p * n).denominator == 1 and p * n >= 3)
        return p, n
    p, n = chosen(rng, (F(15, 100), 40), make)
    q, m = chosen(rng, (F(40, 100), 30), make)
    r1, t = chosen(rng, (F(70, 100), 60), make)
    need(len({(p, n), (q, m), (r1, t)}) == 3 and p <= F(60, 100))

    def make_three(r):
        a, b = hundredths(r, 10, 60), hundredths(r, 10, 60)
        rest, total = 1 - a - b, r.choice((20, 40, 60, 80, 100, 120))
        need(rest >= F(1, 10) and a != b)
        need(all((v * total).denominator == 1 for v in (a, b, rest)))
        return a, b, total
    a, b, total = chosen(rng, (F(20, 100), F(50, 100), 40), make_three)
    rest = 1 - a - b
    left = 1 - p
    return [
        question("left_total",
                 ["For the %s in %s, P(%s) = %s. There are %s %s that are not "
                  "%s." % (first[1], an(first[0]), first[3][0], dec(p),
                           dec(left * n), first[1], first[3][0]),
                  "How many %s are there altogether?" % first[1]], n,
                 build_up(left, int(left * n), first[0]),
                 figure=strip([part(p, percent(p), first[3][0], "green"),
                               part(left, percent(left), dec(left * n), "pale")],
                              total="?")),
        question("left_total",
                 ["For the %s in %s, P(%s) = %s. There are %s %s that are not "
                  "%s." % (second[1], an(second[0]), second[3][0], dec(q),
                           dec((1 - q) * m), second[1], second[3][0]),
                  "How many %s are there altogether?" % second[1]], m,
                 ["1 - %s = %s, which is %s." % (dec(q), dec(1 - q),
                                               percent(1 - q))]
                 + build_up(1 - q, int((1 - q) * m), second[0])),
        question("left_total",
                 ["For the %s in %s, P(%s) = %s and P(%s) = %s. The other "
                  "%s %s are %s." % (things, place, kinds[0], dec(a), kinds[1],
                                     dec(b), dec(rest * total), things,
                                     kinds[2]),
                  "How many %s are there altogether?" % things], total,
                 ["1 - %s - %s = %s, which is %s." % (dec(a), dec(b), dec(rest),
                                                    percent(rest))]
                 + build_up(rest, int(rest * total), "total")),
        question("left_total",
                 ["%s holds %s %s %s. P(not %s) = %s." % (
                     an(last[0]).capitalize(), dec((1 - r1) * t), last[3][0],
                     last[1], last[3][0], dec(r1)),
                  "How many %s are there altogether?" % last[1]], t,
                 ["P(%s) = 1 - %s = %s, which is %s." % (
                     last[3][0], dec(r1), dec(1 - r1), percent(1 - r1))]
                 + build_up(1 - r1, int((1 - r1) * t), last[0])),
    ]


def change_the_bag(rng):
    first, second, third, last = several(rng, 4)
    a, b, more = chosen(rng, (3, 5, 2), lambda r: (
        r.randint(2, 7), r.randint(2, 8), r.randint(2, 5)))
    need(a != b)
    c, d = chosen(rng, (4, 6), lambda r: ordered(r, 2, 14))

    def make(r):
        p, n, m = F(r.randint(2, 7), 10), 10 * r.randint(1, 4), r.choice(
            (5, 10, 15, 20))
        return p, n, m
    p, n, m = chosen(rng, (F(4, 10), 10, 10), make)

    def make_bags(r):
        low, high = r.randint(2, 5), r.randint(3, 9)
        small, large = r.randint(low + 1, 8), r.randint(high + 1, 20)
        need(high > low and F(low, small) > F(high, large))
        need(all(100 % v == 0 for v in (small, large)))
        return low, small, high, large
    low, small, high, large = chosen(rng, (3, 5, 5, 10), make_bags)
    who = name(rng, "Ola")
    kept = int(p * n)
    return [
        question("change_count",
                 ["%s holds %d %s %s and %d %s %s. Then %d more %s %s are put "
                  "in."
                  % (an(first[0]).capitalize(), a, first[3][0], first[1], b,
                     first[3][1], first[1], more, first[3][0], first[1]),
                  "One is picked at random. Find P(%s)." % first[3][0]],
                 "P(%s) = %s" % (first[3][0], over(a + more, a + b + more)),
                 ["%d + %d = %d %s, out of %d" % (a, more, a + more, first[3][0],
                                                a + b + more),
                  "Both numbers go up."]),
        question("change_add",
                 ["%s holds %d %s %s and %d %s %s." % (
                     an(second[0]).capitalize(), c, second[3][0], second[1], d,
                     second[3][1], second[1]),
                  "How many %s %s must be put in to make P(%s) = 1/2?" % (
                      second[3][0], second[1], second[3][0])], d - c,
                 ["There must be as many %s as %s: %d of each." % (
                     second[3][0], second[3][1], d)]),
        question("change_share",
                 ["%s holds %d %s, and P(%s) = %s. Then %d more %s %s are put "
                  "in."
                  % (an(third[0]).capitalize(), n, third[1], third[3][0], dec(p),
                     m, third[3][0], third[1]),
                  "Find P(%s) now." % third[3][0]],
                 "P(%s) = %s" % (third[3][0], over(kept + m, n + m)),
                 ["Before: %s of %d is %d %s." % (percent(p), n, kept,
                                                third[3][0]),
                  "Now: %d + %d = %d %s, out of %d + %d = %d." % (
                      kept, m, kept + m, third[3][0], n, m, n + m)]),
        question("compare_bags",
                 ["You win if you pick %s. Box A has %d %s out of %d %s. Box B "
                  "has %d %s out of %d. %s chooses box B because it has more "
                  "%s." % (last[3][0], low, last[3][0], small, last[1], high,
                           last[3][0], large, who, last[3][0]),
                  "Which box would you choose? Explain."], "Box A",
                 ["Box A: %s = %s" % (over(low, small), percent(F(low, small))),
                  "Box B: %s = %s" % (over(high, large),
                                      percent(F(high, large)))]),
    ]


def ordered(rng, low, high):
    a, b = rng.randint(low, high), rng.randint(low, high)
    need(a < b)
    return a, b


# ---- F. What do you expect? ------------------------------------------

def coins(rng):
    flips = pick(rng, 100, (20, 30, 40, 50, 60, 70, 80, 90, 120, 140, 160, 300,
                           400, 500))
    times = pick(rng, 2, (2, 3, 4))
    bias = pick(rng, F(7, 10), [F(n, 100) for n in (55, 60, 65, 70, 75, 80, 40,
                                                  45, 35, 30)])
    many = pick(rng, 200, (100, 200, 300, 400, 500, 1000))
    face = pick(rng, "heads", ("heads", "tails"))
    half, more = flips // 2, flips * times
    boxes = ["", ""]
    return [
        question("expect",
                 ["A fair coin is flipped %d times." % flips,
                  "How many heads would you expect?"], half,
                 figure=picture("coins", boxes=boxes),
                 worked=picture("coins", boxes=[str(half)] * 2)),
        question("expect_why",
                 "Why do you expect that many heads? Write down the calculation "
                 "you did in your head.",
                 "1/2 × %d = %d" % (flips, half),
                 ["About half of the flips should be heads."]),
        question("expect",
                 ["The fair coin is flipped %s times." % big(more),
                  "How many heads would you expect now?"], more // 2,
                 ["1/2 × %d = %d" % (more, more // 2)]),
        question("expect",
                 ["Another coin is biased. P(%s) = %s. It is flipped %s times."
                  % (face, dec(bias), big(many)),
                  "How many %s would you expect?" % face], dec(bias * many),
                 ["%s × %d = %s" % (dec(bias), many, dec(bias * many))]),
    ]


WANTED = {"multiples of 3": (3, 6), "numbers less than 3": (1, 2),
          "square numbers": (1, 4), "numbers greater than 2": (3, 4, 5, 6),
          "numbers less than 5": (1, 2, 3, 4), "factors of 6": (1, 2, 3, 6),
          "numbers greater than 1": (2, 3, 4, 5, 6)}


def same_idea_die(rng):
    rolls = pick(rng, 120, (60, 90, 120, 150, 180, 240, 300, 600))
    each = rolls // 6
    event = pick(rng, "multiples of 3", WANTED)
    faces = WANTED[event]

    def make(r):
        sections, spins = r.choice((4, 5, 8, 10)), r.choice(
            (40, 80, 120, 160, 200, 400))
        edge = r.randint(2, sections - 2)
        need(spins % sections == 0)
        return sections, spins, edge
    sections, spins, edge = chosen(rng, (8, 200, 6), make)
    good = sections - edge
    few = pick(rng, 45, (15, 21, 27, 33, 39, 45, 51, 57, 63, 75, 81, 87, 93))
    number, who = pick(rng, 6, range(1, 7)), name(rng, "Rae")
    answer = dec(F(few, 6))
    plural = "%ds" % number if number != 6 else "6s"
    return [
        question("expect_each",
                 ["A fair die is rolled %d times. Fill in how many times you "
                  "would expect each number." % rolls], "%d of each" % each,
                 ["1/6 × %d = %d" % (rolls, each)],
                 figure=picture("dice", boxes=[""] * 6),
                 worked=picture("dice", boxes=[str(each)] * 6)),
        question("expect",
                 ["A fair die is rolled %d times." % rolls,
                  "How many %s would you expect?" % event], len(faces) * each,
                 ["%s × %d = %d" % (over(len(faces), 6), rolls,
                                    len(faces) * each)],
                 worked=picture("dice", wanted=list(faces),
                                boxes=[str(each)] * 6)),
        question("expect",
                 ["This spinner has %d equal sections. It is spun %d times."
                  % (sections, spins),
                  "How many numbers greater than %d would you expect?" % edge],
                 F(good, sections) * spins,
                 ["%s × %d = %d" % (over(good, sections), spins,
                                    F(good, sections) * spins)],
                 figure=picture("spinner", sections=sections)),
        question("expect_error",
                 ["A fair die is rolled %d times. %s works out 1/6 × %d = %s, "
                  "then says, “This must be wrong, because you cannot roll half "
                  "a %d.”" % (few, who, few, answer, number),
                  "Is %s right? Explain." % who], "No",
                 ["%s is what you would expect on average." % answer,
                  "The real number of %s will be a whole number, probably near "
                  "it." % plural]),
    ]


TRIES = (("A spinner lands on red with probability %s.", "red",
          "%d spins", "How many reds would you expect in %s?"),
         ("The probability a seed grows is %s.", "grow", "%d seeds",
          "How many of %s would you expect to grow?"),
         ("The probability of scoring a penalty is %s.", "goals",
          "%d penalties", "How many goals would you expect from %s?"))
RARE = (("The probability that a bus is late is %s. %s takes one bus on each of "
         "%d school days.", "How many late buses would you expect?"),
        ("The probability that a light bulb is faulty is %s. %s checks one box "
         "of %d bulbs.", "How many faulty bulbs would you expect?"),
        ("The probability that a train is late is %s. %s catches %d trains.",
         "How many late trains would you expect?"))


def use_it(rng):
    opening, _, amount, ask = pick(rng, TRIES[0], TRIES)
    p, n = chosen(rng, (F(35, 100), 60), lambda r: whole_share(
        r, 15, 95, (20, 40, 60, 80, 120, 200)))
    given, wanted = pick(rng, RARE[0], RARE)
    q, m = chosen(rng, (F(15, 100), 40), lambda r: whole_share(
        r, 5, 25, (20, 40, 60, 80, 100, 120, 200)))
    s, games = chosen(rng, (F(4, 10), 60), lambda r: whole_share(
        r, 10, 80, (20, 30, 40, 50, 60, 80, 90, 120), 6))
    rider, player = name(rng, "Finn"), name(rng, "Amy")

    def make(r):
        people, win = r.choice((50, 80, 100, 120, 150, 200)), F(
            r.choice((5, 10, 15, 20)), 100)
        entry, prize = r.choice((50, 100)), r.choice((2, 3, 4, 5))
        winners = win * people
        need(winners.denominator == 1 and entry * people % 100 == 0)
        need(people * entry // 100 > winners * prize)
        return people, entry, win, prize
    people, entry, win, prize = chosen(rng, (100, 50, F(1, 10), 3), make)
    winners, taken = int(win * people), people * entry // 100
    return [
        question("expect", [opening % dec(p), ask % (amount % n)], dec(p * n),
                 ["%s × %d = %s" % (dec(p), n, dec(p * n))]),
        question("expect", [given % (dec(q), rider, m), wanted], dec(q * m),
                 ["%s × %d = %s" % (dec(q), m, dec(q * m))]),
        question("expect_trials",
                 ["%s wins a game with probability %s, and expects to win %s "
                  "games." % (player, dec(s), dec(s * games)),
                  "How many games does %s plan to play?" % player], games,
                 build_up(s, int(s * games), "number of games")),
        question("expect_profit",
                 ["%d people each pay %s to play a game at a stall. The "
                  "probability of winning is %s. Each winner gets £%d."
                  % (people, "£1" if entry == 100 else "%dp" % entry, dec(win),
                     prize),
                  "How much profit would you expect the stall to make?"],
                 "£%d" % (taken - winners * prize),
                 ["Money taken: £%d" % taken,
                  "Winners: %s × %d = %d, costing %d × £%d = £%d" % (
                      dec(win), people, winners, winners, prize,
                      winners * prize),
                  "£%d - £%d = £%d" % (taken, winners * prize,
                                       taken - winners * prize)]),
    ]


BUILDERS = (how_many, how_many_altogether, use_what_is_left, change_the_bag,
            coins, same_idea_die, use_it)
