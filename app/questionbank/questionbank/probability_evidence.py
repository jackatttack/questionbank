"""Probability foundations, stages 19 to 26: results, evidence and review.

Role: generate · Part of: questionbank/probability · Pure

Blocks G, H and I of docs/PROBABILITY_FOUNDATIONS.txt. Nobody gives the
probability here, so it is estimated and the student asks how far to trust
it. The ladder itself is probability_foundations.py.
"""

from fractions import Fraction as F
from math import lcm

from .probability_work import (
    COLLECTIONS, an, big, chosen, dec, hundredths, name, need, over, part,
    percent, pick, picture, question, share_of, strip, table)


# ---- G. What actually happened? --------------------------------------

DIE_GROUPS = {"an even number": (2, 4, 6), "an odd number": (1, 3, 5),
              "a number greater than 4": (5, 6), "a multiple of 3": (3, 6),
              "a number less than 3": (1, 2), "a square number": (1, 4)}


def six_counts(rng, rolls, wobble):
    """Results that add up to rolls, each near rolls/6."""
    each = rolls // 6
    found = [each + rng.randint(-wobble, wobble) for _ in range(5)]
    found.append(rolls - sum(found))
    need(abs(found[-1] - each) <= wobble and len(set(found)) > 3)
    return found


def die_table(counts, **where):
    return table([["Number"] + [str(n) for n in range(1, 7)],
                  ["Frequency"] + [str(n) for n in counts]], **where)


def actually_happened(rng):
    rolls = pick(rng, 60, (60, 90, 120))
    counts = chosen(rng, [8, 12, 9, 11, 7, 13],
                    lambda r: six_counts(r, rolls, 4))
    need(sum(counts) == rolls)
    one = pick(rng, 6, range(1, 7))
    group = pick(rng, "an even number", DIE_GROUPS)
    total = sum(counts[n - 1] for n in DIE_GROUPS[group])
    shown = die_table(counts, above=True)

    def make(r):
        sections, spins = r.choice((4, 5)), r.choice((60, 80, 100))
        got = spins // sections + r.choice((-4, -3, -2, 2, 3, 4))
        need(spins % sections == 0)
        return sections, spins, got
    sections, spins, got = chosen(rng, (4, 80, 23), make)
    letter, who = pick(rng, "B", "ABCD"), name(rng, "Noah")
    fair = spins // sections
    return [
        question("observed_expect",
                 ["The die was rolled %d times. If it is fair, how many times "
                  "would you expect each number?" % rolls], rolls // 6,
                 ["1/6 × %d = %d" % (rolls, rolls // 6)], figure=shown),
        question("relative",
                 ["Look at the table. Write the relative frequency of a %d."
                  % one],
                 over(counts[one - 1], rolls), figure=shown),
        question("relative",
                 ["Look at the table. Write the relative frequency of %s."
                  % group], over(total, rolls),
                 ["%s = %d" % (" + ".join(str(counts[n - 1])
                                          for n in DIE_GROUPS[group]), total)],
                 figure=shown),
        question("relative_error",
                 ["A spinner has %d equal sections. In %d spins it lands on %s "
                  "%d times. %s says, “It should be exactly %d, so the spinner "
                  "is not fair.”" % (sections, spins, letter, got, who, fair),
                  "Is %s right? Explain." % who], "No",
                 ["%d is what you expect, not a promise." % fair,
                  "Results vary by chance, and %d is close to %d." % (got, fair)
                  ]),
    ]


def heads_bars(heads, expected=False):
    rows = [{"label": "Jenny’s coin", "value": heads, "text": "%d heads" % heads,
             "look": "orange"}]
    if expected:
        rows.insert(0, {"label": "A fair coin", "value": 500,
                        "text": "500 heads", "look": "green"})
    return picture("bars", rows=rows, trials=1000)


def jennys_coin(rng):
    heads = pick(rng, 723, [n for n in range(640, 800) if n % 10])
    more = pick(rng, 10000, (2000, 3000, 4000, 5000, 10000, 20000))
    guess = F(heads, 1000) * more
    return [
        question("observed_expect",
                 "How many heads would you expect from a fair coin?", "500",
                 ["1/2 × 1,000 = 500"]),
        question("relative",
                 ["Jenny gets %d heads." % heads,
                  "Write the relative frequency of heads as a fraction and as a "
                  "decimal."],
                 "%s = %s" % (over(heads, 1000), dec(F(heads, 1000))),
                 figure=heads_bars(heads)),
        question("judge_coin",
                 ["Jenny got %d heads in 1,000 flips. Do you think the coin is "
                  "fair?" % heads,
                  "Use the number you would expect in your answer."],
                 "Probably not",
                 ["%d is a long way from 500 in this many flips." % heads],
                 worked=heads_bars(heads, True)),
        question("predict",
                 ["Jenny flips the same coin %s more times." % big(more),
                  "Use her %d heads in 1,000 flips to predict the number of "
                  "heads." % heads], "About %s" % big(int(guess)),
                 ["%s × %s = %s" % (dec(F(heads, 1000)), big(more),
                                    big(int(guess)))]),
    ]


PINS = (("A drawing pin lands point up", "drops", "land point up"),
        ("A bottle top lands face down", "drops", "land face down"),
        ("A piece of toast lands butter side down", "drops",
         "land butter side down"),
        ("A paper cup lands on its side", "throws", "land on its side"))
FAULTS = (("light bulbs", "faulty"), ("eggs", "cracked"), ("apples", "bruised"),
          ("batteries", "flat"), ("tiles", "chipped"))


def estimate(rng, trials, futures, low, high):
    """(results, trials, future) with a whole-number prediction."""
    n, more = rng.choice(trials), rng.choice(futures)
    got = rng.randint(int(low * n), int(high * n))
    p = F(got, n)
    need((p * more).denominator == 1 and more > n and p != F(1, 2))
    need((p * 1000).denominator == 1)
    return got, n, more


def which_prediction(rng):
    def make(r):
        sections, spins = r.choice((4, 5)), r.choice((400, 500, 600, 800, 1000))
        expected = F(spins, sections)
        got = int(expected * F(r.randint(15, 19), 10))
        need(expected.denominator == 1 and F(got * 2).denominator == 1)
        return sections, spins, got, spins * r.choice((2, 3, 4))
    sections, spins, got, more = chosen(rng, (4, 500, 210, 1000), make)
    colour = pick(rng, "red", ("red", "blue", "green", "yellow"))
    fair, seen = F(more, sections), F(got, spins) * more
    need(fair.denominator == seen.denominator == 1)
    one, two = ("Tom", "Isla") if rng is None else rng.sample(
        ("Tom", "Isla", "Ben", "Zoe", "Mia", "Leo", "Eve", "Sam"), 2)
    thing, tries, does = pick(rng, PINS[0], PINS)
    a, n, m = chosen(rng, (78, 120, 500), lambda r: estimate(
        r, (40, 50, 80, 120, 150, 200), (300, 400, 500, 600, 1000), .3, .85))
    objects, bad = pick(rng, FAULTS[0], FAULTS)
    b, k, batch = chosen(rng, (6, 150, 2000), lambda r: estimate(
        r, (50, 100, 150, 200, 250), (1000, 2000, 3000, 5000), .02, .12))
    who = name(rng, "Zoe")
    guess = pick(rng, 325, range(120, 460, 5))
    off = pick(rng, -7, (-9, -8, -7, -6, -4, 3, 4, 6, 7, 8, 9))
    return [
        question("compare_predictions",
                 ["A spinner has %d equal sections, and one is %s. In %d spins "
                  "it lands on %s %d times. For the next %s spins, %s predicts "
                  "%d and %s predicts %d."
                  % (sections, colour, spins, colour, got, big(more), one, fair,
                     two, seen),
                  "What is each of them assuming? Whose prediction would you "
                  "trust?"], "%s’s" % two,
                 ["%s assumes the spinner is fair: 1/%d × %s = %d" % (
                     one, sections, big(more), fair),
                  "%s uses the results: %s × %s = %d" % (
                      two, over(got, spins), big(more), seen),
                  "A fair spinner would give about %d in %d spins. %d is far "
                  "from that." % (F(spins, sections), spins, got)]),
        question("predict",
                 ["%s %d times in %d %s." % (thing, a, n, tries),
                  "Predict how many times it would %s in %s %s." % (
                      does, big(m), tries)], "About %s" % dec(F(a, n) * m),
                 ["Estimate: %s = %s" % (over(a, n), dec(F(a, n))),
                  "%s × %s = %s" % (dec(F(a, n)), big(m), dec(F(a, n) * m))]),
        question("predict",
                 ["In a sample of %d %s, %d are %s." % (k, objects, b, bad),
                  "Estimate how many are %s in a batch of %s." % (
                      bad, big(batch))], "About %s" % dec(F(b, k) * batch),
                 ["Estimate: %s = %s" % (over(b, k), dec(F(b, k))),
                  "%s × %s = %s" % (dec(F(b, k)), big(batch),
                                    dec(F(b, k) * batch))]),
        question("predict_error",
                 ["%s uses a relative frequency to predict %d heads from a "
                  "biased coin. The coin then gives %d heads." % (
                      who, guess, guess + off),
                  "Does this show that the prediction was a bad one? Explain."],
                 "No",
                 ["It was an estimate, and %d is very close to %d." % (
                     guess + off, guess)]),
    ]


# ---- H. How much evidence? -------------------------------------------

OTHER = (("A spinner lands on red", "red"), ("A spinner lands on blue", "blue"),
         ("A drawing pin lands point up", "point up"))


def more_evidence(rng):
    tenths = pick(rng, 7, (7, 8, 9))
    large = 100
    heads = tenths * large // 10
    flips = pick(rng, 10, (10, 12, 20))

    def make(r):
        base = r.randint(22, 78)
        need(base % 10)
        return (r.randint(max(2, base // 10 - 1), base // 10 + 2),
                base + r.randint(-5, 5), base * 10 + r.randint(-14, 14))
    small, middle, most = chosen(rng, (4, 27, 243), make)
    need(most % 10 and F(small, 10) != F(most, 1000))
    colour = pick(rng, "red", ("red", "blue", "green"))
    people = ("Ann", "Ben", "Cal")
    shown = picture("samples", tenths=tenths)
    return [
        question("relative",
                 ["Coin A gives %d heads from 10 flips. Coin B gives %d heads "
                  "from %d flips." % (tenths, heads, large),
                  "Write the relative frequency of heads for each coin as a "
                  "decimal."],
                 "%s and %s" % ((dec(F(tenths, 10)),) * 2), figure=shown),
        question("compare_evidence",
                 ["Coin A gave %d heads from 10 flips. Coin B gave %d from %d."
                  % (tenths, heads, large),
                  "Which result is stronger evidence that a coin is biased? "
                  "Explain."], "Coin B",
                 ["A fair coin can easily give %d heads in 10 flips by chance."
                  % tenths if tenths < 9 else
                  "A few lucky flips can change a result from 10 flips.",
                  "It is very unlikely to give %d heads in %d flips." % (
                      heads, large)]),
        question("try_it",
                 ["Flip a coin %d times. Write down how many heads you get."
                  % flips,
                  "Can you be sure whether your coin is fair? Explain."],
                 "Your own result",
                 ["No. %d flips are too few to be sure of anything." % flips]),
        question("best_estimate",
                 ["Three people test the same spinner. Ann gets %d %ss in 10 "
                  "spins, Ben gets %d in 100 and Cal gets %d in 1,000."
                  % (small, colour, middle, most),
                  "Choose one person’s results to estimate P(%s). Whose would "
                  "you trust most, and why? Write down the estimate." % colour],
                 "%s’s, %s" % (people[2], dec(F(most, 1000))),
                 ["Cal has the most spins of the same spinner.",
                  "%s = %s" % (over(most, 1000), dec(F(most, 1000)))]),
    ]


def put_together(rng):
    def make(r):
        n, m = r.choice((10, 20, 30)), r.choice((40, 50, 60, 70, 80, 90))
        a, b = r.randint(n // 5, 4 * n // 5), r.randint(m // 5, 4 * m // 5)
        need(n + m in (50, 100, 60, 80) and F(a, n) != F(b, m))
        return a, n, b, m
    a, n, b, m = chosen(rng, (4, 10, 12, 40), make)

    def make_mean(r):
        first, second = r.choice(((10, 90), (20, 80), (10, 40), (20, 180)))
        p, q = F(r.randint(2, 8), 10), F(r.randint(2, 8), 10)
        need(abs(p - q) >= F(2, 10))
        return int(p * first), first, int(q * second), second
    c, k, d, j = chosen(rng, (6, 10, 36, 90), make_mean)
    average = (F(c, k) + F(d, j)) / 2
    colour, who = pick(rng, "red", ("red", "blue", "green")), name(rng, "Leo")

    def make_run(r):
        base = r.randint(22, 48)
        need(base % 5)
        found = [F(base // 10 + r.choice((-1, 0, 1, 2)), 10),
                 F(base // 2 + r.randint(-3, 3), 50),
                 F(base + r.randint(-3, 3), 100),
                 F(base * 5 + r.randint(-6, 6), 500)]
        need(len(set(found)) == 4 and found[0] > 0)
        return found
    run = chosen(rng, [F(4, 10), F(34, 100), F(29, 100), F(302, 1000)],
                 make_run)
    face, other = pick(rng, ("heads", "tails"),
                       (("heads", "tails"), ("tails", "heads")))
    streak = pick(rng, "five", ("four", "five", "six", "seven"))
    guesser = name(rng, "Dan")
    return [
        question("pool",
                 ["Ann gets %d %ss in %d spins. Ben gets %d %ss in %d spins of "
                  "the same spinner." % (a, colour, n, b, colour, m),
                  "Put their results together to estimate P(%s)." % colour],
                 over(a + b, n + m),
                 ["%d + %d = %d %ss" % (a, b, a + b, colour),
                  "%d + %d = %d spins" % (n, m, n + m)]),
        question("pool_error",
                 ["A drawing pin lands point up in %d of %d drops, then in %d of "
                  "the next %d drops. %s averages %s and %s to get %s." % (
                      c, k, d, j, who, dec(F(c, k)), dec(F(d, j)),
                      dec(average)),
                  "Why is this not the best estimate? Work out a better one."],
                 "%s = %s" % (over(c + d, k + j), dec(F(c + d, k + j))),
                 ["The average counts %d drops as much as %d drops." % (k, j),
                  "All together: %d + %d = %d out of %d" % (c, d, c + d, k + j)
                  ]),
        question("settle",
                 ["The table shows the relative frequency of a 6 as a biased die "
                  "is rolled more and more times.",
                  "Which number would you use to estimate P(6)? Explain."],
                 dec(run[3]), ["It uses all 500 rolls. The earlier rolls are already included."],
                 figure=table([["Rolls", "10", "50", "100", "500"],
                               ["Relative frequency"] + [dec(v) for v in run]],
                              header_width=98)),
        question("memory",
                 ["A fair coin lands on %s %s times in a row. %s says, “The next "
                  "flip is more likely to be %s.”" % (face, streak, guesser,
                                                      other),
                  "Is %s right? Explain." % guesser],
                 "No, P(%s) is still 1/2" % other,
                 ["The coin does not remember what happened before."]),
    ]


ELSEWHERE = (
    ("drops a drawing pin onto carpet 1,000 times",
     "a drawing pin will land on a wooden floor",
     "The floor may change how it lands."),
    ("tests 1,000 seeds in a warm greenhouse",
     "many seeds will grow in a cold garden",
     "The cold may change how many grow."),
    ("asks 1,000 adults how they travel to work",
     "many children walk to school",
     "Children may travel in different ways from adults."),
    ("records 1,000 penalties by professional footballers",
     "many penalties a school team will score",
     "Professionals may score more often."),
    ("counts late buses on 1,000 Sundays",
     "many buses will be late on a Monday",
     "Monday traffic may be different."),
)


def fair_or_biased(rng):
    def make(r):
        each = r.choice((50, 100, 200))
        high = r.randrange(6)
        found = [each - r.randint(6, each // 4) for _ in range(6)]
        found[high] = 0
        found[high] = each * 6 - sum(found)
        need(F(14, 10) * each < found[high])
        return found
    counts = chosen(rng, [88, 91, 85, 79, 77, 180], make)
    rolls, high = sum(counts), counts.index(max(counts)) + 1

    def make_few(r):
        many = r.random() < 0.5
        each = 100 if many else 2
        got = each + (r.randint(75, 110) if many else r.choice((1, 2)))
        return each * 6, got, r.randint(1, 6)
    n, got, face = chosen(rng, (12, 4, 6), make_few)
    enough = n > 100
    who, tester = name(rng, "Kit"), name(rng, "Ben")
    did, wanted, why = pick(rng, ELSEWHERE[0], ELSEWHERE)
    sections = pick(rng, 5, (4, 5, 8, 10))
    trials = sections * 100
    return [
        question("biased",
                 ["A die is rolled %s times." % big(rolls),
                  "Does the table suggest that the die is biased? Use the number "
                  "you would expect in your answer."], "Yes",
                 ["A fair die gives about %d of each number." % (rolls // 6),
                  "%d for the number %d is far more than that." % (
                      max(counts), high)],
                 figure=die_table(counts)),
        question("too_few",
                 ["Another die is rolled %d times. It lands on %d in %d of the "
                  "rolls. %s says it must be biased." % (n, face, got, who),
                  "Do you agree? Explain."],
                 "It probably is" if enough else "Not yet",
                 ["You would expect about %d." % (n // 6),
                  "%d is far more, and %d rolls are a lot of evidence." % (
                      got, n) if enough else
                  "%d rolls are too few to tell. It could be chance." % n]),
        question("conditions",
                 ["%s %s." % (tester, did),
                  "Should %s use the results to predict how %s? Explain." % (
                      tester, wanted)], "No",
                 [why, "A large number of trials does not fix that."]),
        question("design_test",
                 ["A spinner has %d equal sections. Describe how you would test "
                  "whether it is fair." % sections],
                 "Spin it many times and compare",
                 ["For example, spin it %d times and record every result." %
                  trials,
                  "Compare each frequency with the %d you would expect." % (
                      trials // sections)]),
    ]


# ---- I. Put it together ----------------------------------------------

def three_meanings(rng):
    def make(r):
        p, n = hundredths(r, 10, 45), r.choice((200, 300))
        need((p * n).denominator == 1)
        return p, n
    p, n = chosen(rng, (F(15, 100), 200), make)
    colour = pick(rng, "blue", ("blue", "green", "red"))
    answer, sample = int(p * n), int(p * 100)
    sum_line = "%s × %d = %d" % (dec(p), n, answer)

    def bar(text, look):
        return strip([part(p, percent(p), text, look),
                      part(1 - p, "", "", "pale")], total="%d picks" % n)
    return [
        question("known",
                 ["Exactly %s of the %d counters in a box are %s." % (
                     percent(p), n, colour),
                  "How many are %s?" % colour], "Exactly %d" % answer,
                 share_of(p, n, "%s counters" % colour),
                 figure=picture("dots", count=n, shaded=0, colour=colour),
                 worked=picture("dots", count=n, shaded=answer, colour=colour)),
        question("expect",
                 ["P(%s) = %s. A counter is picked and put back %d times."
                  % (colour, dec(p), n),
                  "How many times would you expect %s?" % colour], answer,
                 [sum_line], figure=bar("?", "hidden"),
                 worked=bar(str(answer), "hidden")),
        question("predict",
                 ["Another box holds an unknown mixture. In 100 picks, %d were "
                  "%s." % (sample, colour),
                  "Estimate the number of %ss in the next %d picks." % (
                      colour, n)], "About %d" % answer, [sum_line]),
        question("meanings",
                 ["All three answers are %d." % answer,
                  "Which one is certain? Explain why the other two are not."],
                 "The first",
                 ["The first is certain: those counters are already in the box.",
                  "The second can change by chance.",
                  "The third can change by chance, and its probability is only "
                  "an estimate."]),
    ]


def on_your_own(rng):
    def make(r):
        a, b, n = hundredths(r, 10, 50), hundredths(r, 10, 50), r.choice(
            (20, 40, 60, 80, 100, 120))
        third = (1 - a - b) / 3
        need(third > 0 and a != b)
        need(all((v * n).denominator == 1 for v in (a, b, third)))
        return a, b, n
    a, b, n = chosen(rng, (F(20, 100), F(35, 100), 40), make)
    third = (1 - a - b) / 3
    got, spins, more = chosen(rng, (28, 80, 300), lambda r: estimate(
        r, (40, 50, 80, 120, 200), (300, 400, 500, 700, 900), .2, .8))
    letter = pick(rng, "A", "ABCD")

    def make_gap(r):
        bottom = r.choice((5, 7, 8, 9, 10, 11))
        top = r.randint(1, (bottom - 1) // 2)
        need(F(top, bottom).denominator == bottom)
        return top, bottom, r.randint(2, 6)
    top, bottom, each = chosen(rng, (3, 7, 5), make_gap)
    gap = bottom - 2 * top
    box = pick(rng, COLLECTIONS[5], COLLECTIONS)

    def make_design(r):
        p, q = F(1, r.randint(2, 5)), F(1, r.randint(3, 8))
        need(p != q and 1 - p - q > 0)
        size = lcm(p.denominator, q.denominator)
        need(size <= 24)
        return p, q
    p, q = chosen(rng, (F(1, 2), F(1, 3)), make_design)
    size = lcm(p.denominator, q.denominator)
    first, second = int(p * size), int(q * size)
    return [
        question("review_table",
                 ["A bag holds %d red, blue, green and white counters. "
                  "P(red) = %s and P(blue) = %s. Green is twice as likely as "
                  "white." % (n, dec(a), dec(b)),
                  "How many counters are white?"], dec(third * n),
                 ["1 - %s - %s = %s is left" % (dec(a), dec(b), dec(3 * third)),
                  "%s ÷ 3 = %s for white" % (dec(3 * third), dec(third)),
                  "%s × %d = %s" % (dec(third), n, dec(third * n))]),
        question("review_predict",
                 ["A spinner lands on %s %d times in %d spins." % (
                     letter, got, spins),
                  "Estimate how many times it would land on %s in %d spins." % (
                      letter, more)], "About %s" % dec(F(got, spins) * more),
                 ["Estimate: %s = %s" % (over(got, spins), dec(F(got, spins))),
                  "%s × %d = %s" % (dec(F(got, spins)), more,
                                    dec(F(got, spins) * more))]),
        question("review_difference",
                 ["%s holds only %s and %s %s. P(%s) = %s. There are %d more %s "
                  "%s than %s %s." % (
                      an(box[0]).capitalize(), box[3][0], box[3][1], box[1],
                      box[3][0], over(top, bottom), gap * each, box[3][1],
                      box[1], box[3][0], box[1]),
                  "How many %s %s are there?" % (box[3][0], box[1])], top * each,
                 ["%s are %s and %s are %s." % (
                     over(top, bottom), box[3][0], over(bottom - top, bottom),
                     box[3][1]),
                  "The difference is %s, which is %d, so %s is %d." % (
                      over(gap, bottom), gap * each, over(1, bottom), each),
                  "%d × %d = %d" % (top, each, top * each)]),
        question("design_bag",
                 ["Design a bag of red, blue and green counters with "
                  "P(red) = %s and P(green) = %s." % (p, q),
                  "Use as few counters as you can. Write how many there are of "
                  "each colour."],
                 "%d red, %d blue and %d green" % (
                     first, size - first - second, second),
                 ["%d is the smallest number that %d and %d both divide into."
                  % (size, p.denominator, q.denominator)]),
    ]


BUILDERS = (actually_happened, jennys_coin, which_prediction, more_evidence,
            put_together, fair_or_biased, three_meanings, on_your_own)
