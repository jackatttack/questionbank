"""Fractions, percentages and ratio together v1: multi-step problems.

Role: generate · Part of: questionbank/number · Pure

Every builder takes rng: None returns the authored Set A, a Random gives a
fresh set with the same purpose. People and things are always whole numbers,
and money is always exact pence.

A worked bar is public drawing data with kind "share_bars". Each row is one
amount cut into its shares, all on one scale:

    {"name", "start", "parts": [[size, text, tone], ...]}
"""

from fractions import Fraction as F
from math import ceil, floor, gcd, lcm
from random import Random

from . import ladder_kit
from . import mixed_plan as plan
from .percentages_work import gbp, pct
from .probability_work import chosen, need, pick


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

# ---- Settings (editable) ---------------------------------------------

NAMES = ("Asha", "Ben", "Cara", "Dev", "Ella", "Finn", "Grace", "Hugo",
         "Isla", "Jude", "Kit", "Lily", "Mo", "Nia", "Omar", "Priya")
MEN = ("Ben", "Dev", "Finn", "Hugo", "Jude", "Kit", "Mo", "Omar")
FRACTIONS = tuple(F(a, b) for b in (2, 3, 4, 5, 6, 8, 10) for a in range(1, b)
                  if gcd(a, b) == 1)
SIMPLE = tuple(f for f in FRACTIONS if f.denominator <= 5)
RATES = (10, 15, 20, 25, 30, 35, 40, 45, 55, 60, 65, 70, 75, 80, 85, 90)
RATIOS = tuple((a, b) for a in range(1, 9) for b in range(1, 9)
               if gcd(a, b) == 1 and a != b and a + b <= 12)


# ---- Writing questions ------------------------------------------------

def question(code, prompt, result, steps, bars=None):
    lines = [prompt] if isinstance(prompt, str) else list(prompt)
    item = {"form": plan.form_id(code), "expression": lines[0],
            "prompt": lines, "result": result, "steps": list(steps)}
    if bars is not None:
        item["explanation_figure"] = {"kind": "share_bars", "rows": bars}
    return item


def bar(name, *parts, start=0):
    """parts are (size, text) or (size, text, tone)."""
    return {"name": name, "start": float(start),
            "parts": [[float(p[0]), str(p[1]), p[2] if len(p) > 2 else "mint"]
                      for p in parts]}


def whole(value):
    value = F(value)
    need(value.denominator == 1)
    return int(value)


def of(share, amount):
    return whole(F(share) * amount)


def percent(share):
    """A share as a percentage with no more than one decimal place."""
    value = F(share) * 100
    need((value * 2).denominator == 1)
    return pct(value)


def ratio(*parts):
    shared = 0
    for part in parts:
        shared = gcd(shared, whole(part))
    return " : ".join(str(whole(part) // shared) for part in parts)


def people(rng, count, authored):
    return authored if rng is None else rng.sample(NAMES, count)


def his(name):
    return "his" if name in MEN else "her"


def he(name):
    return "He" if name in MEN else "She"


def pounds(value):
    need((F(value) * 100).denominator == 1)
    return gbp(value)


def hours(minutes):
    long, short = divmod(whole(minutes), 60)
    parts = ["%d hour%s" % (long, "" if long == 1 else "s")] if long else []
    if short:
        parts.append("%d minutes" % short)
    return " ".join(parts)


# ---- 1 to 4: what is each share a share of? --------------------------

def s01_same_share(rng):
    def close(r):
        f, (a, b), p = r.choice(FRACTIONS), r.choice(RATIOS), r.randint(12, 88)
        shares = [f, F(p, 100), F(a, a + b)]
        need(len(set(shares)) == 3 and max(shares) - min(shares) <= F(12, 100))
        for share in shares:
            percent(share)
        return f, p, a, b
    f, p, a, b = chosen(rng, (F(1, 4), 28, 3, 7), close)
    what = pick(rng, "walk to school", (
        "walk to school", "play an instrument", "have a pet", "wear glasses",
        "have school dinners", "speak two languages"))
    shares = {"A": f, "B": F(p, 100), "C": F(a, a + b)}
    top = max(shares, key=shares.get)

    g, q, c, d = chosen(rng, (F(3, 5), 58, 5, 3), lambda r: close(r))
    need(c > d or rng is None)
    three = {"A": g, "B": F(q, 100), "C": F(c, c + d)}
    order = sorted(three, key=three.get)
    total = pick(rng, 200, (200, 400, 600, 800, 1000))

    x, y = chosen(rng, (2, 3), lambda r: r.choice(
        [(m, n) for m, n in RATIOS if m < n and 100 % (m + n) == 0]))
    one, two = pick(rng, ("red", "blue"), (
        ("red", "blue"), ("green", "yellow"), ("black", "white")))
    who = people(rng, 1, ("Dev",))[0]

    def schools(r):
        m, n = r.choice([(m, n) for m, n in RATIOS + ((9, 11), (11, 9),
                                                     (7, 13), (13, 12))
                         if 100 % (m + n) == 0])
        rate = r.randint(30, 70)
        big, small = r.randrange(200, 1300, 100), r.randrange(200, 1300, 100)
        need(F(m, m + n) > F(rate, 100) and big < small)
        first, second = of(F(m, m + n), big), of(F(rate, 100), small)
        need(first < second and F(m, m + n) - F(rate, 100) < F(1, 8))
        return m, n, rate, big, small
    m, n, rate, big, small = chosen(rng, (9, 11, 44, 400, 500), schools)
    boys = of(F(m, m + n), big), of(F(rate, 100), small)
    return [
        question("compare",
                 ["In class A, %s of the pupils %s. In class B, %s do. In "
                  "class C, the ratio of pupils who do to pupils who do not "
                  "is %d : %d." % (f, what, pct(p), a, b),
                  "Which class has the highest percentage of pupils who %s?"
                  % what],
                 "Class %s, with %s" % (top, percent(shares[top])),
                 ["A: %s = %s" % (f, percent(f)), "B: %s" % pct(p),
                  "C: %d + %d = %d parts, and %d/%d = %s" % (
                      a, b, a + b, a, a + b, percent(F(a, a + b)))]),
        question("compare",
                 ["Here are three shares of £%d." % total,
                  "A: %s of it. B: %s of it. C: the first share when it is "
                  "split in the ratio %d : %d." % (g, pct(q), c, d),
                  "Write A, B and C in order. Start with the smallest."],
                 ", ".join(order),
                 ["A: %s, B: %s, C: %d/%d = %s" % (
                     percent(g), pct(q), c, c + d, percent(F(c, c + d))),
                  "You do not need to use the £%d." % total]),
        question("share_error",
                 ["The ratio of %s counters to %s counters in a bag is %d : "
                  "%d. %s says that %d/%d of the counters are %s." % (
                      one, two, x, y, who, x, y, one),
                  "Explain the mistake. What percentage of the counters are "
                  "%s?" % one],
                 "%s compared %s with %s, not with all the counters. %s of "
                 "the counters are %s." % (who, one, two,
                                           percent(F(x, x + y)), one),
                 ["%d + %d = %d parts altogether" % (x, y, x + y),
                  "%d/%d = %s" % (x, x + y, percent(F(x, x + y)))],
                 [bar("All", (x, "%d parts" % x if x > 1 else "1", "peach"),
                      (y, "%d parts" % y))]),
        question("compare",
                 ["School A has %d pupils. The ratio of boys to girls is %d : "
                  "%d. School B has %d pupils, and %s of them are boys." % (
                      big, m, n, small, pct(rate)),
                  "Which school has the larger share of boys? Which school "
                  "has more boys?"],
                 "School A has the larger share, %s. School B has more boys: "
                 "%d, and A has %d." % (percent(F(m, m + n)), boys[1],
                                        boys[0]),
                 ["A: %d/%d = %s, and %d boys" % (
                     m, m + n, percent(F(m, m + n)), boys[0]),
                  "B: %s, and %d boys" % (pct(rate), boys[1])]),
    ]


def two_shares(r, totals, least=5):
    """A total, a fraction and a percentage of it, and the rest."""
    total, f, p = r.choice(totals), r.choice(FRACTIONS), r.choice(RATES)
    first, second = of(f, total), of(F(p, 100), total)
    rest = total - first - second
    need(rest >= max(least, total / 12) and first != second)
    need(f != F(p, 100))
    return total, f, p


def split(total, *parts):
    return bar(str(total), *parts)


def s02_one_whole(rng):
    long, f, p = chosen(rng, (180, F(2, 5), 35), lambda r: two_shares(
        r, (120, 150, 180, 240, 300)))
    a, b = of(f, long), of(F(p, 100), long)
    who = people(rng, 1, ("Nia",))[0]
    one, two, three = pick(rng, ("table tennis", "music", "art"), (
        ("table tennis", "music", "art"), ("cooking", "chess", "drama"),
        ("climbing", "swimming", "lunch"), ("maths", "reading", "a film")))

    seats, g, q = chosen(rng, (400, F(3, 8), 45), lambda r: two_shares(
        r, range(160, 900, 40)))
    c, d = of(g, seats), of(F(q, 100), seats)
    place = pick(rng, "theatre", ("theatre", "cinema", "concert hall",
                                  "stadium stand"))

    def garden(r):
        h, k, s = r.choice(SIMPLE), r.choice(SIMPLE), r.choice(RATES)
        left = 1 - h - k - F(s, 100)
        need(h != k and left >= F(1, 20))
        for share in (h, k):
            whole(share * 100)
        return h, k, s
    h, k, s = chosen(rng, (F(1, 5), F(1, 4), 35), garden)
    left = 1 - h - k - F(s, 100)

    def beads(r):
        u, v = r.choice(SIMPLE), r.choice(RATES)
        share = 1 - u - F(v, 100)
        need(F(1, 10) <= share <= F(1, 2) and u != F(v, 100))
        total = r.randrange(40, 420, 20)
        of(u, total), of(F(v, 100), total)
        return u, v, of(share, total)
    u, v, green = chosen(rng, (F(2, 5), 35, 60), beads)
    share = 1 - u - F(v, 100)
    total = whole(green / share)
    return [
        question("one_whole",
                 ["%s spends %s at a holiday club. %s of the time is for %s. "
                  "%s of the time is for %s. The rest of the time is for %s."
                  % (who, hours(long), f, one, pct(p), two, three),
                  "How many minutes are for %s?" % three],
                 "%d minutes" % (long - a - b),
                 ["%s = %d minutes" % (hours(long), long),
                  "%s of %d = %d and %s of %d = %d" % (
                      f, long, a, pct(p), long, b),
                  "%d − %d − %d = %d" % (long, a, b, long - a - b)],
                 [split(long, (a, a), (b, b, "green"),
                        (long - a - b, "?", "peach"))]),
        question("one_whole",
                 ["A %s has %d seats. Adults are in %s of the seats. Children "
                  "are in %s of the seats." % (place, seats, g, pct(q)),
                  "How many seats are empty?"],
                 "%d seats" % (seats - c - d),
                 ["Adults: %s of %d = %d" % (g, seats, c),
                  "Children: %s of %d = %d" % (pct(q), seats, d),
                  "%d − %d − %d = %d" % (seats, c, d, seats - c - d)],
                 [split(seats, (c, c), (d, d, "green"),
                        (seats - c - d, "?", "peach"))]),
        question("one_whole",
                 ["In a garden, %s of the area is a pond, %s is vegetables "
                  "and %s is grass. The rest is a path." % (h, k, pct(s)),
                  "What percentage of the garden is the path?"],
                 percent(left),
                 ["Pond %s, vegetables %s, grass %s" % (
                     percent(h), percent(k), pct(s)),
                  "100%% − %s = %s" % (percent(1 - left), percent(left))],
                 [split("100%", (h * 100, percent(h)),
                        (k * 100, percent(k), "green"), (s, pct(s)),
                        (left * 100, "?", "peach"))]),
        question("find_whole",
                 ["A box holds red, blue and green beads. %s of the beads are "
                  "red and %s are blue. The other %d beads are green." % (
                      u, pct(v), green),
                  "How many beads are in the box?"],
                 "%d beads" % total,
                 ["Red %s and blue %s make %s." % (
                     percent(u), pct(v), percent(1 - share)),
                  "Green is %s, and that is %d beads." % (
                      percent(share), green),
                  "%d ÷ %s = %d" % (green, "%g" % float(share), total)],
                 [split("100%", (u * 100, percent(u)),
                        (v, pct(v), "green"),
                        (share * 100, green, "peach"))]),
    ]


def s03_share_of_a_share(rng):
    def books(r):
        total, f, p = (r.randrange(80, 1000, 20), r.choice(FRACTIONS),
                       r.choice(RATES))
        need(of(F(p, 100), of(f, total)) > 3)
        return total, f, p
    total, f, p = chosen(rng, (800, F(3, 5), 25), books)
    a = of(f, total)
    b = of(F(p, 100), a)

    def travel(r):
        n, q, g = (r.randrange(80, 700, 20), r.choice(RATES),
                   r.choice(FRACTIONS))
        need(of(g, n - of(F(q, 100), n)) > 3)
        return n, q, g
    n, q, g = chosen(rng, (240, 35, F(2, 3)), travel)
    walk = of(F(q, 100), n)
    rest = n - walk
    bus = of(g, rest)

    def games(r):
        h, w = r.choice(FRACTIONS), r.choice(RATES)
        whole(h * w)
        return h, w
    h, w = chosen(rng, (F(3, 4), 60), games)

    def pets(r):
        m, v = r.choice(SIMPLE), r.choice(RATES)
        whole(m * v)
        need(v <= 60)
        return m, v
    m, v = chosen(rng, (F(1, 2), 20), pets)
    who = people(rng, 1, ("Hugo",))[0]
    return [
        question("nested",
                 ["A library has %d books. %s of the books are novels. %s of "
                  "the novels are new." % (total, f, pct(p)),
                  "How many new novels does the library have?"],
                 "%d new novels" % b,
                 ["Novels: %s of %d = %d" % (f, total, a),
                  "New novels: %s of %d = %d" % (pct(p), a, b)],
                 [split(total, (a, a, "green"), (total - a, "")),
                  bar("Novels", (b, "?", "peach"), (a - b, ""))]),
        question("nested",
                 ["There are %d pupils in a school. %s of them walk to "
                  "school. %s of the rest come by bus." % (n, pct(q), g),
                  "How many pupils come by bus?"],
                 "%d pupils" % bus,
                 ["Walk: %s of %d = %d" % (pct(q), n, walk),
                  "The rest: %d − %d = %d" % (n, walk, rest),
                  "Bus: %s of %d = %d" % (g, rest, bus)],
                 [split(n, (walk, walk), (rest, rest, "green")),
                  bar("The rest", (bus, "?", "peach"), (rest - bus, ""),
                      start=walk)]),
        question("nested",
                 ["A team plays %s of its games at home. It wins %s of its "
                  "home games." % (h, pct(w)),
                  "What percentage of all its games are home wins?"],
                 percent(h * F(w, 100)),
                 ["Home games: %s" % percent(h),
                  "%s of %s = %s" % (pct(w), percent(h),
                                     percent(h * F(w, 100)))],
                 [split("100%", (h * 100, percent(h), "green"),
                        ((1 - h) * 100, "")),
                  bar("Home", (h * w, "?", "peach"), (h * (100 - w), ""))]),
        question("share_error",
                 ["%s of the pupils in a year group have a pet. %s of the "
                  "pupils with a pet have a cat. %s says that %s of the year "
                  "group have a cat." % (m, pct(v), who, pct(v)),
                  "Explain the mistake. What percentage of the year group "
                  "have a cat?"],
                 "%s is a share of the pupils with a pet, not of the whole "
                 "year group. %s of the year group have a cat." % (
                     pct(v), percent(m * F(v, 100))),
                 ["%s of the pupils have a pet." % percent(m),
                  "%s of %s = %s" % (pct(v), percent(m),
                                     percent(m * F(v, 100)))]),
    ]


def s04_start_from_ratio(rng):
    def pair(r):
        a, b = r.choice(RATIOS)
        return a, b, (a + b) * r.randint(4, 40)

    def animals(r):
        a, b, total = pair(r)
        p = r.choice(RATES)
        need(40 <= total <= 400 and of(F(p, 100), of(F(a, a + b), total)) > 2)
        return a, b, total, p
    a, b, total, p = chosen(rng, (4, 1, 150, 30), animals)
    first = of(F(a, a + b), total)
    big, small, colour = pick(rng, ("sheep", "goats", "brown"), (
        ("sheep", "goats", "brown"), ("hens", "ducks", "white"),
        ("cows", "horses", "black")))

    def raffle(r):
        c, d, amount = pair(r)
        q = r.choice(RATES)
        need(60 <= amount <= 600 and amount % 5 == 0)
        need(of(F(q, 100), of(F(d, c + d), amount)) > 4)
        return c, d, amount, q
    c, d, amount, q = chosen(rng, (7, 2, 360, 40), raffle)
    prizes = of(F(d, c + d), amount)

    def crowd(r):
        x, y = r.choice(RATIOS)
        s = r.choice(RATES)
        need((F(y, x + y) * F(s, 100)).denominator <= 12)
        return x, y, s
    x, y, s = chosen(rng, (3, 5, 40), crowd)
    girls = F(y, x + y) * F(s, 100)

    def club(r):
        m, n, size = pair(r)
        u, f = r.choice(RATES), r.choice(SIMPLE)
        men, women = of(F(m, m + n), size), of(F(n, m + n), size)
        need(60 <= size <= 400)
        need(of(F(u, 100), men) > 2 and of(f, women) > 2)
        return m, n, size, u, f
    m, n, size, u, f = chosen(rng, (7, 5, 120, 30, F(3, 5)), club)
    men, women = of(F(m, m + n), size), of(F(n, m + n), size)
    v, w = of(F(u, 100), men), of(f, women)
    return [
        question("from_ratio",
                 ["A farm has %d animals. The ratio of %s to %s is %d : %d. "
                  "%s of the %s are %s." % (total, big, small, a, b, pct(p),
                                           big, colour),
                  "How many %s %s are there?" % (colour, big)],
                 "%d %s %s" % (of(F(p, 100), first), colour, big),
                 ["%d ÷ %d = %d in one part" % (total, a + b,
                                                total // (a + b)),
                  "%s: %d × %d = %d" % (big.capitalize(), a,
                                        total // (a + b), first),
                  "%s of %d = %d" % (pct(p), first, of(F(p, 100), first))],
                 [split(total, (first, first, "green"), (total - first, "")),
                  bar(big.capitalize(), (of(F(p, 100), first), "?", "peach"),
                      (first - of(F(p, 100), first), ""))]),
        question("from_ratio",
                 ["A raffle makes £%d. The money is split between charity and "
                  "prizes in the ratio %d : %d. The first prize is %s of the "
                  "prize money." % (amount, c, d, pct(q)),
                  "How much is the first prize?"],
                 "£%d" % of(F(q, 100), prizes),
                 ["£%d ÷ %d = £%d in one part" % (amount, c + d,
                                                  amount // (c + d)),
                  "Prizes: %d × £%d = £%d" % (d, amount // (c + d), prizes),
                  "%s of £%d = £%d" % (pct(q), prizes,
                                       of(F(q, 100), prizes))]),
        question("from_ratio",
                 ["The ratio of adults to children at a party is %d : %d. %s "
                  "of the children are girls." % (x, y, pct(s)),
                  "What fraction of all the people are girls? Give your "
                  "answer in its simplest form."],
                 str(girls),
                 ["Children are %d/%d of the people." % (y, x + y),
                  "%s = %s" % (pct(s), F(s, 100)),
                  "%s × %d/%d = %s" % (F(s, 100), y, x + y, girls)]),
        question("from_ratio",
                 ["A club has %d members. The ratio of men to women is %d : "
                  "%d. %s of the men and %s of the women play tennis." % (
                      size, m, n, pct(u), f),
                  "How many members play tennis?"],
                 "%d members" % (v + w),
                 ["Men: %d, and %s of %d = %d" % (men, pct(u), men, v),
                  "Women: %d, and %s of %d = %d" % (women, f, women, w),
                  "%d + %d = %d" % (v, w, v + w)],
                 [split(size, (men, men, "green"), (women, women)),
                  bar("Tennis", (v, v, "peach"), (men - v, "", "none"),
                      (w, w, "peach"), (women - w, "", "none"))]),
    ]


# ---- 5 to 8: money, rounding and units -------------------------------

def s05_share_then_spend(rng):
    def tent(r):
        a, b = r.choice(RATIOS)
        unit, times = r.randint(8, 60), r.choice((4, 5, 6, 8, 10, 12))
        need(a > 1 and a * unit % times == 0 and a * unit // times > 4)
        need(60 <= (a + b) * unit <= 900)
        return a, b, unit, times
    a, b, unit, times = chosen(rng, (5, 3, 30, 6), tent)
    one, two = people(rng, 2, ("Omar", "Lily"))
    thing = pick(rng, "tent", ("tent", "sofa", "drum kit", "canoe",
                               "laptop", "bike"))

    def left(r):
        c, d = r.choice(RATIOS)
        u, f = r.randint(4, 30), r.choice(FRACTIONS)
        need(20 <= (c + d) * u <= 300 and of(f, d * u) >= 2)
        return c, d, u, f
    c, d, u, f = chosen(rng, (3, 4, 12, F(5, 8)), left)
    three, four = people(rng, 2, ("Finn", "Ella"))
    need(rng is None or not {one, two} & {three, four})

    def both(r):
        m, n = r.choice(RATIOS)
        v, g, p = r.randint(6, 40), r.choice(SIMPLE), r.choice(RATES)
        need(40 <= (m + n) * v <= 400 and p <= 70)
        need(of(g, m * v) > 1 and of(F(p, 100), n * v) > 1)
        return m, n, v, g, p
    m, n, v, g, p = chosen(rng, (2, 3, 30, F(1, 4), 30), both)
    five, six = people(rng, 2, ("Mo", "Isla"))
    x, y = m * v, n * v
    x_left, y_left = x - of(g, x), y - of(F(p, 100), y)

    def gift(r):
        parts = r.randint(1, 4), r.randint(2, 6), r.randint(3, 8)
        w, h = r.randint(5, 30), r.choice(SIMPLE)
        need(len(set(parts)) == 3 and gcd(*parts) == 1)
        need(60 <= sum(parts) * w <= 480)
        moved = of(h, parts[2] * w)
        after = [parts[0] * w + moved, parts[1] * w, parts[2] * w - moved]
        shared = gcd(*after)
        need(max(after) // shared <= 9 and len(set(after)) > 1)
        return parts, w, h
    parts, w, h = chosen(rng, ((1, 3, 4), 30, F(1, 4)), gift)
    k, l, j = people(rng, 3, ("Priya", "Jude", "Cara"))
    had = [part * w for part in parts]
    moved = of(h, had[2])
    after = [had[0] + moved, had[1], had[2] - moved]
    return [
        question("spend",
                 ["%s and %s buy a %s for £%d. They pay in the ratio %d : %d. "
                  "%s pays in %d equal payments." % (
                      one, two, thing, (a + b) * unit, a, b, one, times),
                  "How much is each payment?"],
                 "£%d" % (a * unit // times)
                 if a * unit % times == 0 else "",
                 ["£%d ÷ %d = £%d in one part" % ((a + b) * unit, a + b,
                                                  unit),
                  "%s pays %d × £%d = £%d." % (one, a, unit, a * unit),
                  "£%d ÷ %d = £%d" % (a * unit, times, a * unit // times)]),
        question("spend",
                 ["%s and %s share £%d in the ratio %d : %d. %s spends %s of "
                  "%s share." % (three, four, (c + d) * u, c, d, four, f,
                                 his(four)),
                  "How much does %s have left?" % four],
                 "£%d" % (d * u - of(f, d * u)),
                 ["%s gets %d × £%d = £%d." % (four, d, u, d * u),
                  "%s of £%d = £%d" % (f, d * u, of(f, d * u)),
                  "£%d − £%d = £%d" % (d * u, of(f, d * u),
                                       d * u - of(f, d * u))]),
        question("spend",
                 ["%s and %s share £%d in the ratio %d : %d. %s spends %s of "
                  "%s share. %s spends %s of %s share." % (
                      five, six, x + y, m, n, five, g, his(five), six,
                      pct(p), his(six)),
                  "How much money do they have left altogether?"],
                 "£%d" % (x_left + y_left),
                 ["%s gets £%d and has £%d left." % (five, x, x_left),
                  "%s gets £%d and has £%d left." % (six, y, y_left),
                  "£%d + £%d = £%d" % (x_left, y_left, x_left + y_left)]),
        question("spend",
                 ["%s, %s and %s share £%d in the ratio %d : %d : %d. Then %s "
                  "gives %s of %s share to %s." % (
                      k, l, j, sum(had), *parts, j, h, his(j), k),
                  "Find the new ratio of %s’s money to %s’s money to %s’s "
                  "money. Give it in its simplest form." % (k, l, j)],
                 ratio(*after),
                 ["At first: £%d, £%d and £%d" % tuple(had),
                  "%s gives %s of £%d = £%d." % (j, h, had[2], moved),
                  "Now: £%d, £%d and £%d" % tuple(after)]),
    ]


def s06_round(rng):
    def food(r):
        f, bag, weeks = r.choice(SIMPLE), r.randint(2, 6), r.randint(2, 9)
        amount = f * 7 * weeks
        need((amount / bag).denominator > 1 and amount / bag > 2)
        need((amount * 10).denominator == 1)
        return f, bag, weeks
    f, bag, weeks = chosen(rng, (F(2, 5), 3, 4), food)
    amount = f * 7 * weeks
    pet = pick(rng, "dog", ("dog", "cat", "goat", "pony"))

    def trip(r):
        each, children, seats = (r.choice((6, 8, 10, 12)),
                                 r.randint(50, 220), r.choice((16, 30, 49,
                                                               52, 60)))
        need(children % each and (children + ceil(F(children, each))) % seats)
        need(children > 1.5 * seats)
        return each, children, seats
    each, children, seats = chosen(rng, (8, 94, 52), trip)
    adults = ceil(F(children, each))
    going = children + adults

    def paint(r):
        area, extra, tin = (r.randrange(30, 130, 2), r.choice((10, 15, 20)),
                            r.randint(8, 18))
        need_area = F(area * (100 + extra), 100)
        need((need_area * 10).denominator == 1)
        need((need_area / tin).denominator > 1)
        # The extra must change the answer.
        need(ceil(need_area / tin) > ceil(F(area, tin)))
        return area, extra, tin
    area, extra, tin = chosen(rng, (54, 10, 14), paint)
    wanted = F(area * (100 + extra), 100)

    def tickets(r):
        price, off, card = (r.randint(5, 16), r.choice((10, 15, 20, 25, 30)),
                            r.choice((40, 50, 60, 80, 100)))
        now = F(price * (100 - off), 100)
        need(floor(card / now) > card // price and card % now)
        return price, off, card
    price, off, card = chosen(rng, (8, 15, 50), tickets)
    now = F(price * (100 - off), 100)
    many = floor(card / now)
    text = lambda value: "%g" % float(value)
    return [
        question("rounding",
                 ["A %s eats %s kg of food every day. The food is sold in %d "
                  "kg bags." % (pet, f, bag),
                  "How many bags are needed for %d weeks?" % weeks],
                 "%d bags" % ceil(amount / bag),
                 ["%d weeks = %d days" % (weeks, 7 * weeks),
                  "%s × %d = %s kg" % (f, 7 * weeks, text(amount)),
                  "%s ÷ %d is more than %d, so round up." % (
                      text(amount), bag, floor(amount / bag))]),
        question("rounding",
                 ["%d children go on a trip. There must be at least 1 adult "
                  "for every %d children. Each coach has %d seats for "
                  "passengers." % (children, each, seats),
                  "What is the smallest number of coaches they need?"],
                 "%d coaches" % ceil(F(going, seats)),
                 ["%d ÷ %d is more than %d, so they need %d adults." % (
                     children, each, children // each, adults),
                  "%d + %d = %d people" % (children, adults, going),
                  "%d ÷ %d is more than %d, so round up." % (
                      going, seats, going // seats)]),
        question("rounding",
                 ["The walls of a hall have an area of %d m². One tin of "
                  "paint covers %d m². The painter wants enough paint for %s "
                  "more than the area." % (area, tin, pct(extra)),
                  "How many tins should the painter buy?"],
                 "%d tins" % ceil(wanted / tin),
                 ["%s of %d = %s" % (pct(extra), area,
                                     text(F(area * extra, 100))),
                  "%d + %s = %s m²" % (area, text(F(area * extra, 100)),
                                       text(wanted)),
                  "%s ÷ %d is more than %d, so round up." % (
                      text(wanted), tin, floor(wanted / tin))]),
        question("rounding",
                 ["A ticket usually costs £%d. Today tickets are %s off. %s "
                  "has a gift card worth £%d." % (
                      price, pct(off), people(rng, 1, ("Grace",))[0], card),
                  "How many tickets can the gift card buy today? How much is "
                  "left on it?"],
                 "%d tickets, with %s left" % (many,
                                               pounds(card - many * now)),
                 ["One ticket today: £%d − %s = %s" % (
                     price, pounds(price - now), pounds(now)),
                  "£%d ÷ %s is less than %d, so round down." % (
                      card, pounds(now), many + 1),
                  "£%d − %d × %s = %s" % (card, many, pounds(now),
                                          pounds(card - many * now))]),
    ]


def s07_ratio_cost(rng):
    def mix(r):
        a, b = r.choice(RATIOS)
        total = r.randint(2, 20)
        p, q = r.randint(3, 14), r.randint(2, 11)
        x, y = F(a * total, a + b), F(b * total, a + b)
        need(p > q and (x * 2).denominator == (y * 2).denominator == 1)
        return a, b, total, p, q
    a, b, total, p, q = chosen(rng, (3, 2, 5, 8, 3), mix)
    x, y = F(a * total, a + b), F(b * total, a + b)
    one, two, name = pick(rng, ("nuts", "raisins", "snack mix"), (
        ("nuts", "raisins", "snack mix"), ("oats", "seeds", "cereal"),
        ("cashews", "almonds", "nut mix")))

    def concrete(r):
        parts = r.choice(((1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 3, 4),
                          (2, 3, 5), (1, 2, 2)))
        unit = r.choice((50, 100, 150, 200, 250))
        costs = r.randint(5, 9), r.choice((3, F("3.5"), 4, F("4.5"))), \
            r.choice((2, F("2.5"), 3))
        need(sum(parts) * unit <= 2400 and parts[0] * unit % 25 == 0)
        need(parts[1] * unit % 50 == 0 and parts[2] * unit % 50 == 0)
        return parts, unit, costs
    parts, unit, costs = chosen(rng, ((1, 2, 3), 200, (6, F("3.5"), 3)),
                                concrete)
    kilos = [part * unit for part in parts]
    bags = [kilos[0] // 25, kilos[1] // 50, kilos[2] // 50]
    bill = [n * cost for n, cost in zip(bags, costs)]

    def coins(r):
        c, d = r.choice(RATIOS)
        small, large = r.choice(((5, 10), (10, 20), (20, 50), (10, 50),
                                 (5, 20), (50, 100)))
        return c, d, (c + d) * r.randint(3, 12), small, large
    c, d, count, small, large = chosen(rng, (3, 2, 45, 10, 20), coins)
    need(rng is None or 20 <= count <= 90)
    m, n = c * count // (c + d), d * count // (c + d)
    value = F(m * small + n * large, 100)
    coin = lambda size: "£1" if size == 100 else "%dp" % size

    def value_first(r):
        u, v = r.choice(RATIOS)
        low, high = r.choice(((5, 10), (10, 20), (20, 50), (10, 50),
                              (5, 20), (50, 100)))
        return u, v, low, high, r.randint(4, 15)
    u, v, low, high, sets = chosen(rng, (3, 1, 10, 50, 8), value_first)
    group = u * low + v * high
    worth = F(group * sets, 100)
    text = lambda amount: "%g" % float(amount)
    return [
        question("ratio_cost",
                 ["A %s is made from %s and %s in the ratio %d : %d by mass. "
                  "%s cost £%d for 1 kg. %s cost £%d for 1 kg." % (
                      name, one, two, a, b, one.capitalize(), p,
                      two.capitalize(), q),
                  "Find the cost of the %s and %s in %d kg of the %s." % (
                      one, two, total, name)],
                 pounds(x * p + y * q),
                 ["%s kg of %s and %s kg of %s" % (text(x), one, text(y),
                                                   two),
                  "%s × £%d + %s × £%d = %s" % (
                      text(x), p, text(y), q, pounds(x * p + y * q))]),
        question("ratio_cost",
                 ["A builder makes %d kg of concrete mix. She uses cement, "
                  "sand and gravel in the ratio %d : %d : %d by mass." % (
                      (sum(kilos),) + parts),
                  "Cement costs %s for a 25 kg bag. Sand costs %s for a 50 kg "
                  "bag. Gravel costs %s for a 50 kg bag." % tuple(
                      pounds(cost) for cost in costs),
                  "How much does she pay altogether?"],
                 pounds(sum(bill)),
                 ["%d kg of cement, %d kg of sand and %d kg of gravel" %
                  tuple(kilos),
                  "%d bags, %d bags and %d bags" % tuple(bags),
                  "%s + %s + %s = %s" % (*(pounds(part) for part in bill),
                                         pounds(sum(bill)))]),
        question("ratio_cost",
                 ["A money box holds only %s coins and %s coins, in the ratio "
                  "%d : %d. There are %d coins." % (
                      coin(small), coin(large), c, d, count),
                  "How much money is in the box?"],
                 pounds(value),
                 ["%d of the %s coins make %s." % (
                     m, coin(small), pounds(F(m * small, 100))),
                  "%d of the %s coins make %s." % (
                      n, coin(large), pounds(F(n * large, 100))),
                  "%s altogether" % pounds(value)]),
        question("ratio_cost",
                 ["A till holds only %s coins and %s coins, in the ratio %d : "
                  "%d. The coins are worth %s altogether." % (
                      coin(low), coin(high), u, v, pounds(worth)),
                  "How many coins are in the till?"],
                 "%d coins" % ((u + v) * sets),
                 ["One set is %d of the %s coins and %d of the %s coins, "
                  "worth %s." % (u, coin(low), v, coin(high),
                                 pounds(F(group, 100))),
                  "%s ÷ %s = %d sets" % (pounds(worth),
                                         pounds(F(group, 100)), sets),
                  "%d × %d = %d coins" % (sets, u + v, sets * (u + v))]),
    ]


def s08_units(rng):
    def race(r):
        secs, off = r.randrange(100, 500, 10), r.choice((5, 10, 15, 20, 25))
        new = of(F(100 - off, 100), secs)
        need(secs % 60 and new % 60 and new > 65)
        return secs, off
    secs, off = chosen(rng, (200, 15), race)
    new = of(F(100 - off, 100), secs)
    slow, fast = people(rng, 2, ("Ben", "Asha"))
    clock = lambda s: "%d minute%s %d seconds" % (
        s // 60, "" if s < 120 else "s", s % 60)

    def cups(r):
        size, f, cup = (r.choice((F("1.5"), 2, F("2.5"), 3, F("4.5"))),
                        r.choice(SIMPLE), r.choice((120, 150, 180, 200, 250)))
        rest = (1 - f) * size * 1000
        need(rest.denominator == 1 and rest % cup == 0 and rest / cup > 2)
        return size, f, cup
    size, f, cup = chosen(rng, (F("1.5"), F(2, 5), 150), cups)
    rest = whole((1 - f) * size * 1000)

    def candles(r):
        wax, grams, sold, price = (F(r.randrange(12, 90, 3), 10),
                                   r.choice((80, 100, 120, 150, 180, 200)),
                                   r.choice(RATES), F(r.randint(5, 18), 2))
        need(wax.denominator > 1 and wax * 1000 % grams == 0)
        need(8 <= of(F(sold, 100), wax * 1000 / grams) <= 60)
        return wax, grams, sold, price
    wax, grams, sold, price = chosen(rng, (F("3.6"), 120, 80, F("4.5")),
                                     candles)
    made = whole(wax * 1000 / grams)
    gone = of(F(sold, 100), made)

    def film(r):
        a, b = 1, r.randint(5, 11)
        part = r.choice((10, 12, 14, 15, 16, 18, 20))
        start = r.randrange(13 * 60, 20 * 60, 5)
        need(100 <= (a + b) * part <= 200)
        return b, part, start
    b, part, start = chosen(rng, (8, 15, 18 * 60 + 40), film)
    show = lambda t: "%d:%02d" % divmod(t, 60)
    return [
        question("units",
                 ["%s runs a race in %s. %s’s time is %s less." % (
                     slow, clock(secs), fast, pct(off)),
                  "Find %s’s time in minutes and seconds." % fast],
                 clock(new),
                 ["%s = %d seconds" % (clock(secs), secs),
                  "%s of %d = %d" % (pct(off), secs, secs - new),
                  "%d − %d = %d seconds" % (secs, secs - new, new)]),
        question("units",
                 ["A bottle holds %g litres of juice. Some friends drink %s "
                  "of it. The rest is poured into cups that hold %d ml each."
                  % (float(size), f, cup),
                  "How many cups does it fill?"],
                 "%d cups" % (rest // cup),
                 ["%g litres = %d ml" % (float(size), size * 1000),
                  "The rest: %s of %d = %d ml" % (1 - f, size * 1000, rest),
                  "%d ÷ %d = %d" % (rest, cup, rest // cup)]),
        question("units",
                 ["%s has %g kg of wax. Each candle uses %d g. %s makes as "
                  "many candles as possible and sells %s of them at %s "
                  "each." % (
                      slow, float(wax), grams, he(slow), pct(sold),
                      pounds(price)),
                  "Find %s takings." % his(slow)],
                 pounds(gone * price),
                 ["%g kg = %d g, and %d ÷ %d = %d candles" % (
                     float(wax), wax * 1000, wax * 1000, grams, made),
                  "%s of %d = %d candles sold" % (pct(sold), made, gone),
                  "%d × %s = %s" % (gone, pounds(price),
                                    pounds(gone * price))]),
        question("units",
                 ["A cinema shows adverts and then a film. The ratio of the "
                  "time for adverts to the time for the film is 1 : %d. "
                  "Together they last %s. The adverts start at %s." % (
                      b, hours((1 + b) * part), show(start)),
                  "At what time does the film start?"],
                 show(start + part),
                 ["%s = %d minutes" % (hours((1 + b) * part),
                                       (1 + b) * part),
                  "%d ÷ %d = %d minutes of adverts" % (
                      (1 + b) * part, 1 + b, part),
                  "%d minutes after %s is %s." % (part, show(start),
                                                  show(start + part))]),
    ]


# ---- 9 to 11: changes, pay and profit --------------------------------

def s09_two_changes(rng):
    small = (F(1, 2), F(1, 3), F(1, 4), F(1, 5), F(1, 10), F(1, 8))

    def sale(r):
        price, f, p = (r.randrange(20, 700, 10), r.choice(small),
                       r.choice((5, 10, 15, 20, 25, 30, 40)))
        mid = price - of(f, price)
        pounds(F(mid * (100 - p), 100))
        return price, f, p
    price, f, p = chosen(rng, (80, F(1, 4), 10), sale)
    mid = price - of(f, price)
    end = F(mid * (100 - p), 100)
    thing = pick(rng, "coat", ("coat", "lamp", "desk", "watch", "rug"))

    def bike(r):
        full, q, g, have = (r.randrange(100, 900, 10),
                            r.choice((10, 15, 20, 25, 30)), r.choice(small),
                            0)
        half = of(F(100 - q, 100), full)
        last = half - of(g, half)
        need(g != F(q, 100))
        gap = r.choice((-15, -10, -5, 5, 10, 15))
        need((last + gap) % 5 == 0 and last > 60)
        return full, q, g, last + gap
    full, q, g, have = chosen(rng, (450, 20, F(1, 4), 280), bike)
    half = of(F(100 - q, 100), full)
    last = half - of(g, half)
    who, other = people(rng, 2, ("Dev", "Kit"))

    def town(r):
        h, s = r.choice(small), r.choice((5, 10, 15, 20, 25, 30, 40))
        up = r.random() < .5
        total = ((1 + h) * F(100 - s, 100) if up
                 else (1 - h) * F(100 + s, 100))
        need(total != 1)
        percent(total)
        return h, s, up
    h, s, up = chosen(rng, (F(1, 5), 10, True), town)
    total = (1 + h) * F(100 - s, 100) if up else (1 - h) * F(100 + s, 100)
    change = "%s %s" % (percent(abs(total - 1)),
                        "increase" if total > 1 else "decrease")

    def claim(r):
        m, v = r.choice((F(1, 2), F(1, 4), F(1, 5), F(1, 10))), r.choice(
            (10, 20, 25, 30, 40, 50))
        percent((1 - m) * F(100 - v, 100))
        return m, v
    m, v = chosen(rng, (F(1, 2), 30), claim)
    keep = (1 - m) * F(100 - v, 100)
    # A total that falls by a third has no neat percentage, so use fractions.
    verb = ("rises by %s and then falls by %s" if up
            else "falls by %s and then rises by %s")
    return [
        question("two_changes",
                 ["A %s costs £%d. In a sale, the price is reduced by %s. The "
                  "next day, the sale price is reduced by %s." % (
                      thing, price, f, pct(p)),
                  "What is the final price?"],
                 pounds(end),
                 ["£%d − %s of £%d = £%d" % (price, f, price, mid),
                  "%s of £%d = %s" % (pct(p), mid, pounds(mid - end)),
                  "£%d − %s = %s" % (mid, pounds(mid - end), pounds(end))],
                 [bar("Price", (mid, "£%d" % mid),
                      (price - mid, "", "none")),
                  bar("Final", (end, pounds(end), "peach"),
                      (mid - end, "", "none"))]),
        question("two_changes",
                 ["A bike costs £%d. The shop takes %s off the price. A week "
                  "later, it takes %s off the new price. %s has £%d." % (
                      full, pct(q), g, who, have),
                  "Can %s buy the bike now? Show how you know." % who],
                 "%s. The bike costs £%d now." % (
                     "Yes" if have >= last else "No", last),
                 ["£%d − £%d = £%d" % (full, full - half, half),
                  "%s of £%d = £%d" % (g, half, half - last),
                  "£%d − £%d = £%d" % (half, half - last, last)]),
        question("two_changes",
                 ["The number of birds on an island %s." % (
                     verb % ((h, pct(s)))),
                  "Find the overall percentage change. Say if it is an "
                  "increase or a decrease."], change,
                 ["Start with 100%.",
                  "After the first change: %s" % (
                      "100 × %s = %s" % ((1 + h if up else 1 - h),
                                         (1 + h if up else 1 - h) * 100)),
                  "Overall multiplier: %g" % float(total)]
                 if whole_or_half((1 + h if up else 1 - h) * 100) else
                 ["Multiply the two changes: %s × %s = %s" % (
                     1 + h if up else 1 - h,
                     F(100 - s, 100) if up else F(100 + s, 100), total),
                  "%s = %s" % (total, percent(total))]),
        question("share_error",
                 ["A shop has %s off everything. Then it takes a further %s "
                  "off the sale prices. %s says that this is %s off "
                  "altogether." % (m, pct(v), other, pct(m * 100 + v)),
                  "Explain the mistake. What percentage is really taken off "
                  "the first price?"],
                 "The %s is taken off the sale price, not the first price. "
                 "Really %s is taken off." % (pct(v), percent(1 - keep)),
                 ["After the first change, %s is left." % percent(1 - m),
                  "%s of %s = %s is left at the end." % (
                      pct(100 - v), percent(1 - m), percent(keep)),
                  "100%% − %s = %s" % (percent(keep), percent(1 - keep))]),
    ]


def whole_or_half(value):
    return (F(value) * 2).denominator == 1


def mixed(value):
    """5/4 as 1 1/4."""
    value = F(value)
    return "%d %s" % (value // 1, value % 1) if value % 1 else str(value)


def s10_pay(rng):
    rates = (F(5, 4), F(4, 3), F(3, 2), F(7, 4))

    def over(r):
        rate, usual, extra, times = (r.randint(10, 24), r.choice(
            (30, 32, 35, 36, 38, 40)), r.randint(3, 9), r.choice(rates))
        whole(rate * times)
        return rate, usual, extra, times
    rate, usual, extra, times = chosen(rng, (12, 35, 6, F(3, 2)), over)
    more = whole(rate * times)

    base, week, late, boost = chosen(rng, (15, 36, 5, F(4, 3)), over)
    top = whole(base * boost)
    need((rate, times) != (base, boost))

    def sales(r):
        fixed, share, sold = (r.randrange(200, 520, 10), r.randint(2, 9),
                              r.randrange(1500, 9500, 500))
        return fixed, share, sold
    fixed, share, sold = chosen(rng, (320, 4, 6500), sales)

    def rises(r):
        a, f, b, p = (F(r.randrange(20, 40), 2), r.choice(
            (F(1, 4), F(1, 5), F(1, 8), F(1, 10), F(1, 6))),
            F(r.randrange(20, 40), 2), r.choice((4, 6, 8, 10, 12, 15, 20)))
        x, y = a * (1 + f), b * F(100 + p, 100)
        need(0 < abs(x - y) <= 1 and a != b and f != F(p, 100))
        pounds(x), pounds(y)
        return a, f, b, p
    a, f, b, p = chosen(rng, (12, F(1, 8), F("12.5"), 6), rises)
    x, y = a * (1 + f), b * F(100 + p, 100)
    one, two, three, four = people(rng, 4, ("Ella", "Mo", "Kit", "Asha"))
    names = {True: three, False: four}
    return [
        question("pay",
                 ["%s is paid £%d an hour for the first %d hours in a week. "
                  "Every hour after that is paid at %s times this rate." % (
                      one, rate, usual, mixed(times)),
                  "How much is %s paid for a week of %d hours?" % (
                      one, usual + extra)],
                 "£%d" % (rate * usual + more * extra),
                 ["%d × £%d = £%d" % (usual, rate, usual * rate),
                  "%s × £%d = £%d for each extra hour" % (mixed(times), rate,
                                                         more),
                  "%d × £%d = £%d" % (extra, more, extra * more),
                  "£%d + £%d = £%d" % (usual * rate, extra * more,
                                       rate * usual + more * extra)]),
        question("pay",
                 ["%s is paid £%d an hour for the first %d hours in a week. "
                  "Every hour after that is paid at %s times this rate. One "
                  "week, %s is paid £%d." % (
                      two, base, week, mixed(boost), two,
                      base * week + top * late),
                  "How many hours does %s work that week?" % two],
                 "%d hours" % (week + late),
                 ["%d × £%d = £%d" % (week, base, week * base),
                  "£%d − £%d = £%d of extra pay" % (
                      base * week + top * late, week * base, top * late),
                  "Each extra hour is £%d, and %d ÷ %d = %d hours." % (
                      top, top * late, top, late),
                  "%d + %d = %d" % (week, late, week + late)]),
        question("pay",
                 ["%s sells cars. %s is paid £%d a week, and also gets %s of "
                  "the value of the sales." % (three, he(three), fixed,
                                               pct(share)),
                  "One week the sales are £%d. How much is %s paid?" % (
                      sold, three)],
                 "£%d" % (fixed + sold * share // 100),
                 ["%s of £%d = £%d" % (pct(share), sold,
                                       sold * share // 100),
                  "£%d + £%d = £%d" % (fixed, sold * share // 100,
                                       fixed + sold * share // 100)]),
        question("pay",
                 ["%s is paid %s an hour. This goes up by %s. %s is paid %s "
                  "an hour. This goes up by %s." % (
                      three, pounds(a), f, four, pounds(b), pct(p)),
                  "Who is paid more an hour now? How much more?"],
                 "%s, by %s" % (names[x > y], pence(abs(x - y))),
                 ["%s: %s + %s = %s" % (three, pounds(a), pounds(a * f),
                                        pounds(x)),
                  "%s: %s + %s = %s" % (four, pounds(b),
                                        pounds(b * F(p, 100)), pounds(y))]),
    ]


def pence(value):
    return ("%dp" % whole(value * 100) if value < 1 else pounds(value))


def s11_profit(rng):
    good = (10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 75, 80)

    def pens(r):
        count, cost, rate = (r.randrange(20, 210, 10), r.randint(4, 60),
                             r.choice(good))
        each = F(cost * (100 + rate), 100 * count)
        need(each < 1 and (each * 100).denominator == 1)
        return count, cost, each
    count, cost, each = chosen(rng, (50, 10, F(1, 4)), pens)
    got = count * each
    thing = pick(rng, "pens", ("pens", "stickers", "badges", "key rings",
                               "bread rolls"))

    def cakes(r):
        made, spent, f, high = (r.randrange(20, 125, 4), r.randrange(8, 80, 2),
                                r.choice((F(3, 4), F(1, 2), F(2, 3), F(3, 5),
                                          F(4, 5))), F(r.randint(8, 30), 10))
        low = high / 2
        first = of(f, made)
        take = first * high + (made - first) * low
        need((low * 100) % 5 == 0 and take > spent)
        rate = (take - spent) * 100 / spent
        need(rate.denominator == 1 and rate <= 150)
        return made, spent, f, high
    made, spent, f, high = chosen(rng, (60, 36, F(3, 4), F("1.2")), cakes)
    low, first = high / 2, of(f, made)
    take = first * high + (made - first) * low
    gain = (take - spent) * 100 / spent

    def cloth(r):
        g, bags, price, paid = (r.choice((F(3, 4), F(2, 3), F(3, 5), F(1, 2),
                                          F(2, 5))), r.randrange(8, 44, 2),
                                F(r.randint(8, 30), 2), r.randint(20, 160))
        length = g * bags
        need(length.denominator == 1)
        rate = (bags * price - paid) * 100 / paid
        need(rate.denominator == 1 and 10 <= rate <= 150)
        return g, bags, price, paid
    g, bags, price, paid = chosen(rng, (F(3, 4), 16, F(5), 50), cloth)
    length = g * bags
    rate = (bags * price - paid) * 100 / paid

    def mugs(r):
        n, bill, want = (r.randrange(20, 125, 5), r.randrange(40, 400, 10),
                         r.choice((10, 15, 20, 25, 30, 35, 40, 50)))
        one = F(bill * (100 + want), 100 * n)
        need((one * 20).denominator == 1 and 1 <= one <= 12)
        return n, bill, want
    n, bill, want = chosen(rng, (90, 150, 20), mugs)
    target = F(bill * (100 + want), 100)
    who = people(rng, 1, ("Lily",))[0]
    return [
        question("profit",
                 ["%s buys %d %s for £%d and sells them all for %dp each." % (
                     who, count, thing, cost, each * 100),
                  "Find the percentage profit."],
                 pct((got - cost) * 100 / cost),
                 ["%d × %dp = %s" % (count, each * 100, pounds(got)),
                  "Profit: %s − £%d = %s" % (pounds(got), cost,
                                             pounds(got - cost)),
                  "%s ÷ £%d × 100 = %s" % (pounds(got - cost), cost,
                                          pct((got - cost) * 100 / cost))]),
        question("profit",
                 ["A baker spends £%d to make %d cakes. He sells %s of them "
                  "for %s each. He sells the rest for half of this price." % (
                      spent, made, f, pounds(high)),
                  "Find his percentage profit."],
                 pct(gain),
                 ["%d × %s = %s" % (first, pounds(high),
                                    pounds(first * high)),
                  "%d × %s = %s" % (made - first, pounds(low),
                                    pounds((made - first) * low)),
                  "Profit: %s − £%d = %s" % (pounds(take), spent,
                                             pounds(take - spent)),
                  "%s ÷ £%d × 100 = %s" % (pounds(take - spent), spent,
                                          pct(gain))]),
        question("profit",
                 ["A roll of cloth is %d m long and costs £%d. Each bag needs "
                  "%s m of cloth. All of the cloth is used, and every bag is "
                  "sold for %s." % (length, paid, g, pounds(price)),
                  "Find the percentage profit."],
                 pct(rate),
                 ["%d ÷ %s = %d bags" % (length, g, bags),
                  "%d × %s = %s" % (bags, pounds(price),
                                    pounds(bags * price)),
                  "Profit: %s" % pounds(bags * price - paid),
                  "%s ÷ £%d × 100 = %s" % (
                      pounds(bags * price - paid), paid, pct(rate))]),
        question("profit",
                 ["A potter spends £%d to make %d mugs. She wants to make %s "
                  "profit by selling them all at the same price." % (
                      bill, n, pct(want)),
                  "How much should she charge for each mug?"],
                 pounds(target / n),
                 ["%s of £%d = %s" % (pct(want), bill,
                                      pounds(target - bill)),
                  "£%d + %s = %s" % (bill, pounds(target - bill),
                                     pounds(target)),
                  "%s ÷ %d = %s" % (pounds(target), n,
                                    pounds(target / n))]),
    ]


# ---- 12 to 15: several shares, groups and whole numbers --------------

def s12_three_shares(rng):
    def drinks(r):
        total, p, f = (r.randrange(200, 1300, 20), r.choice(RATES),
                       r.choice(FRACTIONS))
        a, b = r.choice(RATIOS)
        rest = total - of(F(p, 100), total) - of(f, total)
        need(rest > 0 and rest % (a + b) == 0 and rest // (a + b) >= 4)
        return total, p, f, a, b
    total, p, f, a, b = chosen(rng, (600, 30, F(2, 5), 4, 5), drinks)
    tea, coffee = of(F(p, 100), total), of(f, total)
    rest = total - tea - coffee

    def cards(r):
        n, q, g = (r.randrange(120, 900, 20), r.choice(RATES),
                   r.choice(FRACTIONS))
        c, d = r.choice(RATIOS)
        after = n - of(F(q, 100), n)
        end = after - of(g, after)
        need(end % (c + d) == 0 and end // (c + d) >= 3)
        return n, q, g, c, d
    n, q, g, c, d = chosen(rng, (480, 25, F(2, 3), 3, 5), cards)
    after = n - of(F(q, 100), n)
    end = after - of(g, after)
    who, one, two = people(rng, 3, ("Finn", "Grace", "Omar"))

    def glasses(r):
        h, s = r.choice(SIMPLE), r.choice(RATES)
        x, y = r.choice(RATIOS)
        value = h * F(y, x + y) * s
        need(value.denominator == 1 and value >= 3)
        return h, x, y, s
    h, x, y, s = chosen(rng, (F(1, 2), 3, 2, 40), glasses)
    women = h * F(y, x + y)

    def budget(r):
        m, u, v = (r.randrange(300, 2500, 60), r.choice(SIMPLE),
                   r.choice(RATES))
        i, j = r.choice(RATIOS)
        spare = m - of(u, m) - of(F(v, 100), m)
        need(spare > 0 and spare % (i + j) == 0 and spare // (i + j) >= 5)
        return m, u, v, i, j
    m, u, v, i, j = chosen(rng, (900, F(1, 3), 45, 7, 6), budget)
    hall, food = of(u, m), of(F(v, 100), m)
    spare = m - hall - food
    return [
        question("three_shares",
                 ["%d people buy a drink at a café. %s of them buy tea. %s of "
                  "all the people buy coffee. The rest buy juice or water, in "
                  "the ratio %d : %d." % (total, pct(p), f, a, b),
                  "How many people buy water?"],
                 "%d people" % (rest * b // (a + b)),
                 ["Tea: %d and coffee: %d" % (tea, coffee),
                  "The rest: %d − %d − %d = %d" % (total, tea, coffee, rest),
                  "%d ÷ %d = %d in one part" % (rest, a + b,
                                                rest // (a + b)),
                  "Water: %d × %d = %d" % (b, rest // (a + b),
                                           rest * b // (a + b))],
                 [split(total, (tea, tea), (coffee, coffee, "green"),
                        (rest, rest)),
                  bar("The rest", (rest * a // (a + b), ""),
                      (rest * b // (a + b), "?", "peach"),
                      start=tea + coffee)]),
        question("three_shares",
                 ["%s has %d football cards. %s sells %s of them. Then "
                  "%s gives %s of the cards that are left to a friend. %s and "
                  "%s share the last cards in the ratio %d : %d." % (
                      who, n, he(who), pct(q), he(who).lower(), g, one, two,
                      c, d),
                  "How many cards does %s get?" % two],
                 "%d cards" % (end * d // (c + d)),
                 ["After selling: %d − %d = %d" % (n, n - after, after),
                  "After giving some away: %d − %d = %d" % (
                      after, after - end, end),
                  "%d ÷ %d × %d = %d" % (end, c + d, d,
                                         end * d // (c + d))],
                 [split(n, (n - after, n - after), (after, after, "green")),
                  bar("Left", (after - end, after - end),
                      (end, end, "peach"), start=n - after)]),
        question("three_shares",
                 ["%s of the people on a train are adults. The ratio of men "
                  "to women is %d : %d. %s of the women are asleep." % (
                      h, x, y, pct(s)),
                  "What percentage of all the people on the train are women "
                  "who are asleep?"],
                 pct(women * s),
                 ["Women: %d/%d of %s = %s of all the people" % (
                     y, x + y, h, women),
                  "%s of %s = %s" % (pct(s), women, pct(women * s))]),
        question("three_shares",
                 ["A school has £%d for a party. %s of the money is for the "
                  "hall and %s is for food. The rest is for music and prizes, "
                  "in the ratio %d : %d." % (m, u, pct(v), i, j),
                  "How much money is for music?"],
                 "£%d" % (spare * i // (i + j)),
                 ["Hall: £%d and food: £%d" % (hall, food),
                  "The rest: £%d − £%d − £%d = £%d" % (m, hall, food, spare),
                  "£%d ÷ %d × %d = £%d" % (spare, i + j, i,
                                          spare * i // (i + j))],
                 [split("£%d" % m, (hall, "£%d" % hall),
                        (food, "£%d" % food, "green"),
                        (spare, "£%d" % spare)),
                  bar("The rest", (spare * i // (i + j), "?", "peach"),
                      (spare * j // (i + j), ""), start=hall + food)]),
    ]


def s13_groups(rng):
    def club(r):
        a, b = r.choice(RATIOS)
        size = r.randrange(60, 520, 20)
        f, p = r.choice(FRACTIONS), r.choice(RATES)
        need(size % (a + b) == 0)
        men, women = size * a // (a + b), size * b // (a + b)
        need(of(f, men) > 2 and of(F(p, 100), women) > 2)
        percent(F(of(f, men) + of(F(p, 100), women), size))
        return size, a, b, f, p
    size, a, b, f, p = chosen(rng, (200, 3, 2, F(1, 4), 35), club)
    men, women = size * a // (a + b), size * b // (a + b)
    swim = of(f, men) + of(F(p, 100), women)
    given = ("A sports club has %d members. The ratio of men to women is %d : "
             "%d. %s of the men and %s of the women swim." % (
                 size, a, b, f, pct(p)))
    grid = ["Men: %d, and %d swim" % (men, of(f, men)),
            "Women: %d, and %d swim" % (women, of(F(p, 100), women))]

    def castle(r):
        total = r.randrange(100, 700, 20)
        c, d = r.choice(RATIOS)
        adult, child = r.choice((9, 12, 15, 18)), r.randint(4, 8)
        q, g = r.choice((10, 20, 25, 30, 40)), r.choice((F(1, 3), F(1, 2)))
        need(total % (c + d) == 0 and c > d)
        need(of(F(q, 100), total * c // (c + d)) > 2)
        whole(adult * g)
        need(whole(adult * (1 - g)) != child)
        return total, c, d, adult, child, q, g
    total, c, d, adult, child, q, g = chosen(
        rng, (300, 3, 2, 12, 7, 25, F(1, 3)), castle)
    adults, children = total * c // (c + d), total * d // (c + d)
    cards = of(F(q, 100), adults)
    less = whole(adult * (1 - g))
    money = cards * less, (adults - cards) * adult, children * child

    def visits(r):
        n, h, s, t = (r.randrange(100, 700, 20), r.choice(FRACTIONS),
                      r.choice(RATES), r.choice((5, 10, 15, 20, 25, 30)))
        x, y, both = of(h, n), of(F(s, 100), n), of(F(t, 100), n)
        need(both < min(x, y) and n - x - y + both > 3)
        need(x + y > n * .8)
        return n, h, s, t
    n, h, s, t = chosen(rng, (150, F(3, 5), 50, 20), visits)
    x, y, both = of(h, n), of(F(s, 100), n), of(F(t, 100), n)
    return [
        question("groups", [given, "How many members swim?"],
                 "%d members" % swim, grid + ["%d + %d = %d" % (
                     of(f, men), of(F(p, 100), women), swim)],
                 [split(size, (men, men, "green"), (women, women)),
                  bar("Swim", (of(f, men), of(f, men), "peach"),
                      (men - of(f, men), "", "none"),
                      (of(F(p, 100), women), of(F(p, 100), women),
                       "peach"),
                      (women - of(F(p, 100), women), "", "none"))]),
        question("groups", [given, "What percentage of all the members do "
                            "not swim?"], percent(F(size - swim, size)),
                 grid + ["%d − %d = %d do not swim" % (size, swim,
                                                       size - swim),
                         "%d ÷ %d = %s" % (size - swim, size,
                                           percent(F(size - swim, size)))]),
        question("groups",
                 ["%d people visit a castle. The ratio of adults to children "
                  "is %d : %d. An adult ticket costs £%d and a child ticket "
                  "costs £%d." % (total, c, d, adult, child),
                  "%s of the adults have a card that takes %s off the price "
                  "of their ticket." % (pct(q), g),
                  "How much do the tickets cost altogether?"],
                 "£%d" % sum(money),
                 ["%d adults, and %d of them have a card" % (adults, cards),
                  "With a card: %d × £%d = £%d" % (cards, less, money[0]),
                  "Other adults: %d × £%d = £%d" % (adults - cards, adult,
                                                    money[1]),
                  "Children: %d × £%d = £%d" % (children, child, money[2]),
                  "Total: £%d" % sum(money)]),
        question("groups",
                 ["%d people visit a country house. %s of them see the "
                  "museum. %s of them see the garden. %s of them see both." % (
                      n, h, pct(s), pct(t)),
                  "How many people see neither the museum nor the garden?"],
                 "%d people" % (n - x - y + both),
                 ["Museum: %d, garden: %d and both: %d" % (x, y, both),
                  "Museum or garden: %d + %d − %d = %d" % (
                      x, y, both, x + y - both),
                  "%d − %d = %d" % (n, x + y - both, n - x - y + both)]),
    ]


def s14_whole_numbers(rng):
    def only(step, low, high):
        found = [n for n in range(low, high + 1) if n % step == 0]
        need(len(found) == 1 and low < found[0] < high)
        return found[0]

    def box(r):
        f, p = r.choice(FRACTIONS), r.choice(RATES)
        step = lcm(f.denominator, F(p, 100).denominator)
        need(f + F(p, 100) < 1 and 15 <= step <= 60)
        need(step > max(f.denominator, F(p, 100).denominator))
        low = r.randrange(20, 160, 10)
        high = low + r.choice((20, 30, 40, 50))
        only(step, low, high)
        return f, p, low, high
    f, p, low, high = chosen(rng, (F(3, 8), 40, 50, 100), box)
    step = lcm(f.denominator, F(p, 100).denominator)

    def choir(r):
        a, b = r.choice(RATIOS)
        q = r.choice((25, 20, 75, 40, 30, 60))
        unit = F(q, 100).denominator
        size = (a + b) * (lcm(b, unit) // b)
        need(size > a + b and 16 <= size <= 80)
        base = r.randrange(20, 160, 10)
        top = base + r.choice((20, 30, 40))
        only(size, base, top)
        return a, b, q, base, top
    a, b, q, base, top = chosen(rng, (4, 5, 25, 60, 100), choir)
    size = (a + b) * (lcm(b, F(q, 100).denominator) // b)

    def least(r):
        g, h, s = r.choice(FRACTIONS), r.choice(FRACTIONS), r.choice(RATES)
        n = lcm(g.denominator, h.denominator, F(s, 100).denominator)
        need(g != h and g + h + F(s, 100) < 1 and 30 <= n <= 240)
        return g, h, s
    g, h, s = chosen(rng, (F(1, 6), F(3, 8), 30), least)
    small = lcm(g.denominator, h.denominator, F(s, 100).denominator)

    def cannot(r):
        n, v, m = (r.randrange(20, 100, 5), r.choice(RATES),
                   r.choice(FRACTIONS))
        men = of(F(v, 100), n)
        need((m * (n - men)).denominator > 1 and n - men > 5)
        return n, v, m
    n, v, m = chosen(rng, (45, 40, F(1, 4)), cannot)
    men = of(F(v, 100), n)
    who = people(rng, 1, ("Jude",))[0]
    k = size // (a + b)
    return [
        question("whole_numbers",
                 ["A box holds between %d and %d counters. %s of the counters "
                  "are red and %s are blue." % (low, high, f, pct(p)),
                  "How many counters are in the box?"],
                 "%d counters" % only(step, low, high),
                 ["%s are red, so the number of counters is a multiple of "
                  "%d." % (f, f.denominator),
                  "%s = %s, so it is also a multiple of %d." % (
                      pct(p), F(p, 100), F(p, 100).denominator),
                  "So it is a multiple of %d." % step]),
        question("whole_numbers",
                 ["A choir has between %d and %d singers. The ratio of adults "
                  "to children is %d : %d. %s of the children play the "
                  "piano." % (base, top, a, b, pct(q)),
                  "How many singers are in the choir?"],
                 "%d singers" % only(size, base, top),
                 ["The number of singers is a multiple of %d." % (a + b),
                  "The number of children is a multiple of %d and of %d, so "
                  "it is a multiple of %d." % (
                      b, F(q, 100).denominator, b * k),
                  "So the number of singers is a multiple of %d." % size]),
        question("whole_numbers",
                 ["%s of the fish in a pond are gold, %s are silver and %s "
                  "are black. The others are white." % (g, h, pct(s)),
                  "What is the smallest possible number of fish?"],
                 "%d fish" % small,
                 ["%s = %s" % (pct(s), F(s, 100)),
                  "The lowest common multiple of %d, %d and %d is %d." % (
                      g.denominator, h.denominator, F(s, 100).denominator,
                      small)]),
        question("whole_numbers",
                 ["%s says: “There are %d people in the room. %s of them are "
                  "men and the rest are women. %s of the women wear "
                  "glasses.”" % (who, n, pct(v), m),
                  "Explain why %s must be wrong." % who],
                 "There would be %d women, and %s of %d is not a whole "
                 "number." % (n - men, m, n - men),
                 ["%s of %d = %d men" % (pct(v), n, men),
                  "%d − %d = %d women" % (n, men, n - men),
                  "%d does not give a whole number when you find %s." % (
                      n - men, m)]),
    ]


PRACTICE = ((s03_share_of_a_share, 2), (s07_ratio_cost, 2),
            (s09_two_changes, 1), (s11_profit, 3))


def s15_practice(rng):
    """One fresh question from each of four stages."""
    rng = rng or Random(KEY + ".practice.A")
    rows = []
    for build, place in PRACTICE:
        for _ in range(80):
            try:
                rows.append(build(rng)[place - 1])
                break
            except ValueError:
                continue
        else:
            raise ValueError("redraw")
    return rows


# ---- 16 to 18: Higher ------------------------------------------------

def s16_work_back(rng):
    def crowd(r):
        f, p = r.choice(FRACTIONS), r.choice(RATES)
        total = r.randrange(60, 700, 20)
        share = (1 - f) * F(p, 100)
        need(p <= 60 and of(1 - f, total) and of(share, total) >= 4)
        return f, p, of(share, total)
    f, p, small = chosen(rng, (F(3, 5), 35, 42), crowd)
    share = (1 - f) * F(p, 100)
    total = whole(small / share)

    def class_(r):
        a, b = r.choice(RATIOS)
        q, unit = r.choice(RATES), r.randint(4, 40)
        need(of(F(q, 100), b * unit) >= 4 and q <= 60)
        return a, b, q, of(F(q, 100), b * unit)
    a, b, q, left = chosen(rng, (4, 5, 30, 24), class_)
    girls = whole(F(left * 100, q))
    unit = whole(F(girls, b))

    def coat(r):
        g, s = r.choice((F(1, 2), F(1, 3), F(1, 4), F(1, 5), F(1, 8))), \
            r.choice((5, 10, 15, 20, 25, 30, 40))
        price = r.randrange(20, 480, 10)
        last = price * (1 - g) * F(100 - s, 100)
        need(g != F(s, 100) and whole(price * (1 - g)))
        pounds(last)
        return g, s, last
    g, s, last = chosen(rng, (F(1, 5), 10, F("64.8")), coat)
    middle = last / F(100 - s, 100)
    price = whole(middle / (1 - g))

    def savings(r):
        h, t = r.choice(SIMPLE), r.choice(RATES)
        c, d = r.choice(RATIOS)
        part = r.randint(4, 40)
        rest = F((c + d) * part)
        before = rest / F(100 - t, 100)
        need(whole(before) and whole(before / (1 - h)) <= 900 and t <= 75)
        return h, t, c, d, d * part
    h, t, c, d, gets = chosen(rng, (F(1, 3), 25, 3, 2, 18), savings)
    rest = whole(F(gets, d) * (c + d))
    before = whole(rest / F(100 - t, 100))
    start = whole(before / (1 - h))
    who, one, two = people(rng, 3, ("Isla", "Ben", "Cara"))
    return [
        question("work_back",
                 ["%s of the people in a park are adults. The rest are "
                  "children. %s of the children are under 5. There are %d "
                  "children under 5." % (f, pct(p), small),
                  "How many people are in the park?"],
                 "%d people" % total,
                 ["%d ÷ %s = %d children" % (small, "%g" % (p / 100),
                                             of(1 - f, total)),
                  "Children are %s of the people." % (1 - f),
                  "%d ÷ %s = %d" % (of(1 - f, total), 1 - f, total)],
                 [split("All", (of(f, total), ""),
                        (of(1 - f, total), of(1 - f, total), "green")),
                  bar("Children", (small, small, "peach"),
                      (of(1 - f, total) - small, ""),
                      start=of(f, total))]),
        question("work_back",
                 ["The ratio of boys to girls in a year group is %d : %d. %s "
                  "of the girls are left-handed. There are %d left-handed "
                  "girls." % (a, b, pct(q), left),
                  "How many pupils are in the year group?"],
                 "%d pupils" % (unit * (a + b)),
                 ["%d ÷ %s = %d girls" % (left, "%g" % (q / 100), girls),
                  "%d ÷ %d = %d in one part" % (girls, b, unit),
                  "%d × %d = %d pupils" % (a + b, unit, unit * (a + b))]),
        question("work_back",
                 ["The price of a coat is reduced by %s. Then the new price "
                  "is reduced by %s. The coat now costs %s." % (
                      g, pct(s), pounds(last)),
                  "Find the first price of the coat."],
                 "£%d" % price,
                 ["Before the second change: %s ÷ %s = £%d" % (
                     pounds(last), "%g" % ((100 - s) / 100), middle),
                  "£%d is %s of the first price." % (middle, 1 - g),
                  "£%d ÷ %s = £%d" % (middle, 1 - g, price)]),
        question("work_back",
                 ["%s spends %s of %s money, and then saves %s of what is "
                  "left. %s gives the rest to %s and %s, in the ratio %d : "
                  "%d. %s gets £%d." % (who, h, his(who), pct(t), he(who), one,
                                        two, c, d, two, gets),
                  "How much money did %s have at the start?" % who],
                 "£%d" % start,
                 ["£%d ÷ %d × %d = £%d given away" % (gets, d, c + d, rest),
                  "£%d ÷ %s = £%d after spending" % (
                      rest, "%g" % ((100 - t) / 100), before),
                  "£%d ÷ %s = £%d" % (before, 1 - h, start)]),
    ]


def s17_no_total(rng):
    def glasses(r):
        a, b = r.choice(RATIOS)
        p, q = r.choice(RATES), r.choice(RATES)
        value = F(a * p + b * q, a + b)
        need(p != q and value.denominator == 1)
        return a, b, p, q
    a, b, p, q = chosen(rng, (3, 2, 30, 45), glasses)
    value = F(a * p + b * q, a + b)

    def juniors(r):
        f, s, t = r.choice(SIMPLE), r.choice(RATES), r.choice(RATES)
        x, y = f * F(s, 100), (1 - f) * F(t, 100)
        need(s != t and (x / (x + y)).denominator <= 12)
        return f, s, t
    f, s, t = chosen(rng, (F(2, 5), 75, 40), juniors)
    x, y = f * F(s, 100), (1 - f) * F(t, 100)

    def counters(r):
        c, d = r.choice(RATIOS)
        u, g = r.choice((10, 20, 25, 30, 40, 50, 60, 75)), r.choice(SIMPLE)
        m, n = c * F(100 - u, 100), d * (1 - g)
        k = lcm(m.denominator, n.denominator)
        need(m != n and max(m * k, n * k) / gcd(int(m * k), int(n * k)) <= 12)
        return c, d, u, g
    c, d, u, g = chosen(rng, (5, 4, 20, F(1, 2)), counters)
    m, n = c * F(100 - u, 100), d * (1 - g)
    k = lcm(m.denominator, n.denominator)

    def hats(r):
        v, h = r.choice(RATES), r.choice(SIMPLE)
        top, base = h * 100, F(v)
        need(top != base and max((top / base).numerator,
                                 (top / base).denominator) <= 10)
        return v, h
    v, h = chosen(rng, (30, F(1, 2)), hats)
    men = h / F(v, 100)
    text = lambda number: "%g" % float(number)
    return [
        question("no_total",
                 ["The ratio of men to women in an office is %d : %d. %s of "
                  "the men and %s of the women cycle to work." % (
                      a, b, pct(p), pct(q)),
                  "What percentage of all the people cycle to work?"],
                 pct(value),
                 ["Choose %d men and %d women." % (a * 100, b * 100),
                  "%d + %d = %d people cycle." % (a * p, b * q,
                                                  a * p + b * q),
                  "%d ÷ %d = %s" % (a * p + b * q, (a + b) * 100,
                                    pct(value))]),
        question("no_total",
                 ["%s of the members of a club are juniors. The rest are "
                  "seniors. %s of the juniors and %s of the seniors play "
                  "chess." % (f, pct(s), pct(t)),
                  "What fraction of the chess players are juniors? Give your "
                  "answer in its simplest form."],
                 str(x / (x + y)),
                 ["Junior chess players: %s of %s = %s of the club" % (
                     pct(s), f, percent_text(x)),
                  "Senior chess players: %s of %s = %s of the club" % (
                      pct(t), 1 - f, percent_text(y)),
                  "%s ÷ (%s + %s) = %s" % (x, x, y, x / (x + y))]),
        question("no_total",
                 ["The ratio of red counters to blue counters in a bag is %d "
                  ": %d. %s of the red counters and %s of the blue counters "
                  "are taken out." % (c, d, pct(u), g),
                  "Find the new ratio of red counters to blue counters. Give "
                  "it in its simplest form."],
                 ratio(m * k, n * k),
                 ["Red: %s of %d parts = %s" % (pct(100 - u), c, text(m)
                                               if whole_text(m) else m),
                  "Blue: %s of %d parts = %s" % (1 - g, d, text(n)
                                                if whole_text(n) else n),
                  "Then simplify."]),
        question("no_total",
                 ["At a wedding, %s of the men wear a hat and %s of the women "
                  "wear a hat. The number of men with a hat is the same as "
                  "the number of women with a hat." % (pct(v), h),
                  "Find the ratio of men to women. Give it in its simplest "
                  "form."],
                 "%d : %d" % (men.numerator, men.denominator),
                 ["%s of the men = %s of the women" % (F(v, 100), h),
                  "men ÷ women = %s ÷ %s = %s" % (h, F(v, 100), men)]),
    ]


def whole_text(value):
    return (F(value) * 100).denominator == 1


def percent_text(share):
    return pct(share * 100) if whole_or_half(share * 100) else str(share)


def s18_letters(rng):
    def cycle(r):
        x, p, q = r.choice(range(10, 95, 5)), r.choice(RATES), r.choice(RATES)
        need(abs(p - q) >= 10)
        return x, p, q, whole(F(x * p + (100 - x) * q, 100))
    x, p, q, overall = chosen(rng, (40, 40, 25, 31), cycle)

    f = pick(rng, F(1, 5), (F(1, 5), F(1, 3), F(1, 4), F(1, 2), F(1, 6),
                            F(1, 9), F(3, 8), F(2, 5), F(3, 7), F(3, 5),
                            F(2, 7), F(1, 11), F(4, 9), F(3, 8)))
    back = 1 / (1 - f) - 1
    who, other = people(rng, 2, ("Priya", "Hugo"))

    def gift(r):
        a, b = r.choice(RATIOS)
        value = F(a - b, 2 * a) * 100
        need(a > b and (value * 2).denominator == 1)
        return a, b
    a, b = chosen(rng, (5, 3), gift)
    y = F(a - b, 2 * a) * 100
    given = "%s and %s share some money in the ratio %d : %d." % (
        who, other, a, b)
    # Set A proves it for 1/n. A fresh set may ask about n% instead.
    letter = pick(rng, "n", ("n", "k", "m", "t"))
    kind = pick(rng, 0, (0, 1))
    way = pick(rng, 0, (0, 1))
    order = ("falls", "rises") if way == 0 else ("rises", "falls")
    if kind == 0:
        change = "1/" + letter
        note = "%s > 1" % letter
        answer = ("The price is multiplied by (1 − 1/%s)(1 + 1/%s) = 1 − "
                  "1/%s². This is less than 1." % ((letter,) * 3))
    else:
        change = letter + "%"
        note = "%s is between 0 and 100" % letter
        answer = ("The price is multiplied by (1 − %s/100)(1 + %s/100) = 1 − "
                  "%s²/10000. This is less than 1." % ((letter,) * 3))
    return [
        question("letters",
                 ["x% of the pupils in a school are boys. " +
                  "%s of the boys and %s of the girls cycle to school. " % (
                      pct(p), pct(q)) +
                  "Altogether, %s of the pupils cycle to school." % pct(
                      overall), "Find x."], "x = %d" % x,
                 ["Take 100 pupils: x boys and 100 − x girls.",
                  "%gx + %g(100 − x) = %d" % (p / 100, q / 100, overall),
                  "%s = %s" % (
                      "%gx" % ((p - q) / 100) if p > q
                      else "%gx" % ((q - p) / 100),
                      "%g" % (overall - q if p > q else q - overall))]),
        question("letters",
                 ["A price is reduced by %s. Then the new price is increased "
                  "by p%%. This gives the first price again." % f,
                  "Find p."],
                 "p = %s" % (whole(back * 100) if (back * 100).denominator
                             == 1 else mixed(back * 100)),
                 ["The new price is %s of the first price." % (1 - f),
                  "It must be multiplied by 1 ÷ %s = %s." % (
                      1 - f, 1 / (1 - f)),
                  "That is an increase of %s of the new price." % back]),
        question("letters",
                 ["%s %s gives y%% of %s share to %s. Now they have the "
                  "same amount." % (given, who, his(who), other),
                  "Find y."],
                 "y = %g" % float(y),
                 ["Together they have %d parts, so each needs %g." % (
                     a + b, (a + b) / 2),
                  "%s gives away %g of %d parts." % (who, (a - b) / 2, a),
                  "%g ÷ %d = %s" % ((a - b) / 2, a, pct(y))]),
        question("letters",
                 ["A price %s by %s of its value. It then %s by %s of the "
                  "%s price, where %s." % (
                      order[0], change, order[1], change,
                      "reduced" if way == 0 else "increased", note),
                  "Prove that it finishes below its starting price."],
                 answer,
                 ["Write each change as a multiplier.",
                  "Multiply the brackets. The middle terms cancel."]),
    ]


# ---- Assembly ---------------------------------------------------------

BUILDERS = (
    s01_same_share, s02_one_whole, s03_share_of_a_share,
    s04_start_from_ratio, s05_share_then_spend, s06_round, s07_ratio_cost,
    s08_units, s09_two_changes, s10_pay, s11_profit, s12_three_shares,
    s13_groups, s14_whole_numbers, s15_practice, s16_work_back,
    s17_no_total, s18_letters)


def sections(seed):
    yield from ladder_kit.vary(KEY, BUILDERS, plan.STAGES, seed,
                               plan.expected_form, attempts=300)
