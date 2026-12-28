"""Five Ratio stages written for the three newer Ratio ladders.

Role: generate · Part of: questionbank/ratio · Pure

    offers         Special offers
    layers         Rates on top of rates
    two_units      When both units change
    back_to_x      Working back to x
    clues          The ratio is a clue

ratio_family.py places them. Each question draws its numbers from a pool of
cases that work out exactly. The first case in every pool is Set A.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd

from .ratio_proportion import equation
from .ratio_questions import notation, question, working
from .ratio_scaling import big, fmt, pence, variant
from .ratio_simplifying import decimal_text


# ---- Settings (editable) ---------------------------------------------

BUYERS = ("Dan", "Priya", "Leah", "Omar")
SOLD = (("bottle", "bottles", "of shampoo"), ("box", "boxes", "of cereal"),
        ("bag", "bags", "of rice"), ("tube", "tubes", "of toothpaste"))
FOODS = ("pasta", "rice", "flour", "oats")
STOCK = (("soup", "beans"), ("peas", "corn"), ("plums", "pears"))
WORKERS = (("Beth", "Mia"), ("Ravi", "Tom"), ("Ella", "Jack"))
MOST_IN_RATIO = 15        # the largest number in a ratio that is an answer


# ---- Small tools -----------------------------------------------------

def simplest(values):
    """Whole numbers in the same ratio, as small as possible."""
    whole = list(values)
    if any(type(value) is not int for value in whole):
        whole = [F(value) for value in whole]
        scale = 1
        for value in whole:
            scale = scale * value.denominator // gcd(scale, value.denominator)
        whole = [int(value * scale) for value in whole]
    shared = 0
    for value in whole:
        shared = gcd(shared, value)
    return tuple(value // shared for value in whole)


def pool(first, cases):
    """The authored case first, then every other case once."""
    return tuple(dict.fromkeys((first,) + tuple(cases)))


def plural(count, word):
    return "%d %s%s" % (count, word, "" if count == 1 else "s")


def clock(hours):
    """4/3 as '1 hour 20 minutes'."""
    whole, minutes = divmod(int(F(hours) * 60), 60)
    parts = [plural(whole, "hour")] if whole else []
    if minutes:
        parts.append(plural(minutes, "minute"))
    return " ".join(parts)


def exact_minutes(hours):
    return (F(hours) * 60).denominator == 1


# ---- Special offers --------------------------------------------------

DEALS = pool((360, 3, 2), (
    (price, take, pay) for take, pay in ((3, 2), (4, 3), (5, 4), (2, 1))
    for price in range(120, 620, 20) if price * pay % take == 0))

PACKS = pool((4, 500, 6, 900, 20), (
    (few, few * each, many, many * other, off)
    for few, many in ((4, 6), (3, 5), (4, 10), (5, 8), (6, 10))
    for each in range(80, 200, 5) for other in range(90, 220, 10)
    for off in (10, 20, 25)
    if (other * (100 - off)) % 100 == 0
    and 0 < abs(each - other * (100 - off) // 100) <= 12
    and other > each))

EXTRA = pool((500, 100, 114, 20), (
    (grams, plain, dear, more)
    for grams in (400, 500, 1000) for more in (20, 25, 50)
    for plain in range(80, 320, 4) for dear in range(plain + 4, plain + 90, 2)
    if plain * 100 % grams == 0
    and dear * 10000 % (grams * (100 + more)) == 0
    and 0 < abs(F(plain, grams) - F(dear * 100, grams * (100 + more)))
    * 100 <= 3))

TICKETS = pool((8, 5, 25), (
    (price, people, off) for price in (6, 8, 10, 12, 14, 16)
    for people in (4, 5, 7, 8) for off in (20, 25, 30)
    if (price * people * (100 - off)) % 100 == 0
    and price * (people - people // 3) * 100
    != price * people * (100 - off)))


def offers(rng):
    price, take, pay = variant(rng, DEALS)
    one, many, kind = variant(rng, SOLD)
    buyer = variant(rng, BUYERS)
    deal = ("Buy one, get one free" if (take, pay) == (2, 1)
            else "%d for the price of %d" % (take, pay))
    paid = F(price * pay, 100)

    few, few_cost, more, more_cost, off = variant(rng, PACKS)
    after = F(more_cost * (100 - off), 10000)
    each = F(few_cost, 100 * few), after / more
    better = "A" if each[0] < each[1] else "B"

    grams, plain, dear, extra = variant(rng, EXTRA)
    food = variant(rng, FOODS)
    larger = grams * (100 + extra) // 100
    hundred = F(plain, grams), F(dear, larger)
    brand = "A" if hundred[0] < hundred[1] else "B"

    ticket, people, cut = variant(rng, TICKETS)
    free = people // 3
    first = ticket * (people - free)
    second = F(ticket * people * (100 - cut), 100)
    cheaper = "A" if first < second else "B"

    return [
        question(
            "scaling.offer",
            "One %s %s costs %s. The offer is: %s. %s takes %d %s. What does "
            "each %s cost %s?" % (one, kind, fmt(F(price, 100), "£"),
                                  deal.lower(), buyer, take, many, one, buyer),
            pence(paid / take),
            {"task": "deal", "price": price, "take": take, "pay": pay},
            working("%s pays for %d: %d × %s = %s." % (
                        buyer, pay, pay, fmt(F(price, 100), "£"),
                        fmt(paid, "£")),
                    "%s takes %d: %s ÷ %d = %s each." % (
                        buyer, take, fmt(paid, "£"), take,
                        pence(paid / take)))),
        question(
            "scaling.offer",
            "Pack A has %d notebooks for %s. Pack B has %d notebooks. It "
            "usually costs %s, and today it is %d%% off. Which pack is better "
            "value today? Show your working." % (
                few, fmt(F(few_cost, 100), "£"), more,
                fmt(F(more_cost, 100), "£"), off),
            "Pack %s. One notebook costs %s in A and %s in B." % (
                better, pence(each[0]), pence(each[1])),
            {"task": "packs", "a": [few, few_cost],
             "b": [more, more_cost, off], "answer": better},
            working("Pack B today: %s × %s = %s." % (
                        fmt(F(more_cost, 100), "£"),
                        decimal_text(F(100 - off, 100)), fmt(after, "£")),
                    "A: %s ÷ %d = %s for one." % (
                        fmt(F(few_cost, 100), "£"), few, pence(each[0])),
                    "B: %s ÷ %d = %s for one." % (
                        fmt(after, "£"), more, pence(each[1])))),
        question(
            "scaling.offer",
            "Brand A sells %d g of %s for %s. Brand B sells the same size for "
            "%s, but its bags now hold %d%% extra for no extra money. Which "
            "brand is better value? Show your working." % (
                grams, food, pence(F(plain, 100)), pence(F(dear, 100)), extra),
            "Brand %s. 100 g costs %s from A and %s from B." % (
                brand, pence(hundred[0]), pence(hundred[1])),
            {"task": "extra", "grams": grams, "prices": [plain, dear],
             "extra": extra, "answer": brand},
            working("Brand B now holds %d × %s = %d g." % (
                        grams, decimal_text(F(100 + extra, 100)), larger),
                    "A: %s for 100 g." % pence(hundred[0]),
                    "B: %s for 100 g." % pence(hundred[1]))),
        question(
            "scaling.offer",
            "Cinema tickets cost £%d each. Offer A is: buy 2, get 1 free. "
            "Offer B is: %d%% off every ticket. A group needs %d tickets and "
            "can use one offer. Which offer costs less, and by how much?" % (
                ticket, cut, people),
            "Offer %s, by %s." % (cheaper, fmt(abs(first - second), "£")),
            {"task": "tickets", "price": ticket, "people": people,
             "off": cut},
            working("Offer A gives %s free, so pay for %d: £%d." % (
                        plural(free, "ticket"), people - free, first),
                    "Offer B: %d × £%d = £%d, then %d%% off is %s." % (
                        people, ticket, ticket * people, cut,
                        fmt(second, "£")),
                    "The difference is %s." % fmt(abs(first - second), "£"))),
    ]


# ---- Rates on top of rates -------------------------------------------

MACHINES = pool((40, 6, 2), (
    (rate, count, hours) for rate in range(20, 95, 5)
    for count in (3, 4, 5, 6, 8) for hours in (2, 3, 4)))

PRINTERS = pool((3, 360, 8, 5, 750), (
    (first, first * each * time, time, then, then * each * later)
    for first in (2, 3, 4) for then in (5, 6, 7) for each in (10, 12, 15, 20)
    for time in (4, 5, 6, 8) for later in (3, 6, 7, 9, 10)))

TAPS = pool((6, 3), (
    (slow, fast) for slow in range(3, 31) for fast in range(2, slow)
    if exact_minutes(1 / (F(1, slow) + F(1, fast)))
    and int(60 / (F(1, slow) + F(1, fast))) % 5 == 0))

JOINING = pool((6, 3, 2), (
    (first, second, alone) for first in range(4, 13)
    for second in range(2, 13) for alone in range(1, first - 1)
    if second != first
    and exact_minutes((1 - F(alone, first)) / (F(1, first) + F(1, second)))
    and int((1 - F(alone, first)) / (F(1, first) + F(1, second)) * 60)
    % 5 == 0))


def layers(rng):
    rate, count, hours = variant(rng, MACHINES)
    minutes = hours * 60
    total = rate * count * minutes

    crew, pages, time, more, wanted = variant(rng, PRINTERS)
    each = F(pages, crew * time)
    later = F(wanted, more * each)

    slow, fast = variant(rng, TAPS)
    together = 1 / (F(1, slow) + F(1, fast))

    one, two, alone = variant(rng, JOINING)
    first, second = variant(rng, WORKERS)
    left = 1 - F(alone, one)
    both = F(1, one) + F(1, two)
    rest = left / both

    return [
        question(
            "rates.layered",
            "One machine wraps %d sweets every minute. How many sweets do %d "
            "of these machines wrap in %d hours?" % (rate, count, hours),
            "%s sweets" % big(total),
            {"task": "machines", "rate": rate, "count": count,
             "hours": hours},
            working("%d machines: %d × %d = %d sweets a minute." % (
                        count, count, rate, count * rate),
                    "%d hours = %d minutes." % (hours, minutes),
                    "%d × %d = %s sweets." % (count * rate, minutes,
                                              big(total)))),
        question(
            "rates.layered",
            "%d printers print %d pages in %d minutes. All the printers work "
            "at the same rate. How long do %d of them take to print %d "
            "pages?" % (crew, pages, time, more, wanted),
            "%d minutes" % later,
            {"task": "printers", "case": [crew, pages, time, more, wanted]},
            working("One printer, one minute: %d ÷ %d ÷ %d = %s pages." % (
                        pages, crew, time, decimal_text(each)),
                    "%d printers: %d × %s = %s pages a minute." % (
                        more, more, decimal_text(each),
                        decimal_text(more * each)),
                    "%d ÷ %s = %d minutes." % (
                        wanted, decimal_text(more * each), later))),
        question(
            "rates.together",
            "Tap A fills a tank in %d hours. Tap B fills the same tank in %d "
            "hours. What fraction of the tank does each tap fill in one hour? "
            "How long do both taps take together?" % (slow, fast),
            "1/%d and 1/%d. Together they take %s." % (
                slow, fast, clock(together)),
            {"task": "taps", "times": [slow, fast]},
            working("In one hour, A fills 1/%d of the tank and B fills 1/%d."
                    % (slow, fast),
                    "Together: 1/%d + 1/%d = %s of the tank in one hour." % (
                        slow, fast, F(1, slow) + F(1, fast)),
                    "Time = 1 ÷ %s = %s." % (F(1, slow) + F(1, fast),
                                             clock(together)))),
        question(
            "rates.together",
            "%s can paint a fence alone in %d hours. %s can paint the same "
            "fence alone in %d hours. %s paints alone for %s. Then %s helps "
            "until the fence is finished. How long do they paint together?"
            % (first, one, second, two, first, plural(alone, "hour"),
               second),
            clock(rest),
            {"task": "joining", "times": [one, two], "alone": alone},
            working("%s alone paints %s of the fence, so %s is left." % (
                        first, F(alone, one), left),
                    "Together they paint 1/%d + 1/%d = %s in one hour." % (
                        one, two, both),
                    "%s ÷ %s = %s." % (left, both, (
                        "%s hours" % rest if rest.denominator > 1
                        else plural(int(rest), "hour"))),
                    *(["That is %s." % clock(rest)]
                      if rest.denominator > 1 else []))),
    ]


# ---- When both units change ------------------------------------------

RUNNERS = pool((12, "horse"), (
    (speed, animal) for speed in range(4, 32, 4)
    for animal in ("horse", "deer", "greyhound")))
DENSITIES = pool(("2.7", "aluminium"), (
    ("2.7", "aluminium"), ("7.9", "steel"), ("8.9", "copper"),
    ("11.3", "lead"), ("0.9", "ice"), ("2.5", "glass"), ("10.5", "silver"),
    ("19.3", "gold"), ("0.7", "oak wood"), ("2.4", "concrete"),
    ("7.3", "tin"), ("4.5", "titanium"), ("1.7", "magnesium"),
    ("8.5", "brass"), ("0.5", "pine wood"), ("7.1", "zinc")))
PRESSURES = pool("3", [decimal_text(F(n, 10)) for n in range(5, 100, 5)])
FLOWS = pool("0.5", [decimal_text(F(n, 20)) for n in range(2, 80)])


def two_units(rng):
    metres, animal = variant(rng, RUNNERS)
    per_hour = F(metres) * 3600 / 1000
    miles = per_hour * 5 / 8
    dense, material = variant(rng, DENSITIES)
    push = variant(rng, PRESSURES)
    flow = variant(rng, FLOWS)
    litres = F(flow) * 3600

    return [
        question(
            "rates.two_units",
            "A %s runs at %d metres per second. Use 8 km = 5 miles to write "
            "this speed in miles per hour." % (animal, metres),
            "%s miles per hour" % decimal_text(miles),
            {"task": "mph", "value": str(metres)},
            working("In one hour: %d × 3600 = %s m = %s km." % (
                        metres, big(metres * 3600), decimal_text(per_hour)),
                    "%s ÷ 8 × 5 = %s miles." % (decimal_text(per_hour),
                                                decimal_text(miles)))),
        question(
            "rates.two_units",
            "The density of %s is %s g/cm³. Write this in kg/m³." % (
                material, dense),
            "%s kg/m³" % big(F(dense) * 1000),
            {"task": "density_units", "value": dense},
            working("1 m³ = 100 × 100 × 100 = 1 000 000 cm³.",
                    "1 m³ has a mass of %s g." % big(F(dense) * 1000000),
                    "Divide by 1000: %s kg." % big(F(dense) * 1000))),
        question(
            "rates.two_units",
            "A pressure is %s N/cm². Write this in N/m²." % push,
            "%s N/m²" % big(F(push) * 10000),
            {"task": "pressure_units", "value": push},
            working("1 m² = 100 × 100 = 10 000 cm².",
                    "Every cm² has a force of %s N." % push,
                    "%s × 10 000 = %s N on 1 m²." % (
                        push, big(F(push) * 10000)))),
        question(
            "rates.two_units",
            "Water flows through a pipe at %s litres per second. Use "
            "1 m³ = 1000 litres to write this in m³ per hour." % flow,
            "%s m³ per hour" % decimal_text(litres / 1000),
            {"task": "flow_units", "value": flow},
            working("In one hour: %s × 3600 = %s litres." % (flow,
                                                             big(litres)),
                    "%s ÷ 1000 = %s m³." % (big(litres),
                                            decimal_text(litres / 1000)))),
    ]


# ---- Working back to x -----------------------------------------------

def pairs(values, n, constants):
    """(x, y, another y) from y = k x^n, all of them whole numbers."""
    found = []
    for k in constants:
        for x in values:
            for other in values:
                y, z = (k * F(v) ** n if n in (2, -2) else
                        k * F(int(v ** 0.5 + .5)) ** int(2 * n)
                        for v in (x, other))
                if x != other and y.denominator == z.denominator == 1:
                    found.append((x, int(y), int(z)))
    return found


SQUARES = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
BACK = (
    (2, pool((2, 12, 75), pairs(range(1, 9), 2, range(2, 7)))),
    (F(1, 2), pool((9, 12, 20), pairs(SQUARES, F(1, 2), range(2, 8)))),
    (-2, pool((2, 9, 4), pairs(range(1, 9), -2, (36, 72, 100, 144, 225,
                                                400, 576, 900)))),
    (F(-1, 2), pool((4, 6, 3), pairs(SQUARES, F(-1, 2),
                                     (12, 20, 24, 30, 36, 60, 72)))),
)
SAID = {2: "directly proportional to x²",
        F(1, 2): "directly proportional to √x",
        -2: "inversely proportional to x²",
        F(-1, 2): "inversely proportional to √x"}


def back_to_x(rng):
    rows = []
    for n, cases in BACK:
        x, y, wanted = variant(rng, cases)
        rows.append(equation(
            "proportion.back_to_x",
            "y is %s, and x is positive. When x = %d, y = %d. Find x when "
            "y = %d." % (SAID[n], x, y, wanted),
            n, (x, y), ask_y=wanted))
    return rows


# ---- The ratio is a clue ---------------------------------------------

BAGS = pool((2, 100, 60), (
    (times, middle, last) for times in (2, 3, 4)
    for middle in range(20, 125, 5) for last in range(20, 125, 5)
    if last not in (middle, times * middle)
    and max(simplest((times * middle, middle, last))) <= MOST_IN_RATIO
    and min(simplest((times * middle, middle, last))) > 1))

BOXES = pool((2, 3, 4, 12, 60), (
    (p, q, small, large, unit)
    for p, q in ((2, 3), (3, 4), (3, 5), (1, 2), (4, 5), (1, 3), (5, 3))
    for small in (4, 6, 8, 10) for large in (12, 15, 20, 24)
    for unit in (20, 24, 30, 40, 48, 60, 72, 80)
    if p * unit % small == 0 and q * unit % large == 0
    and F(p, p + q) != F(p * unit // small,
                         p * unit // small + q * unit // large)
    and p * unit // small <= 60 and q * unit // large >= 4))


@lru_cache(None)
def crowds():
    """(adults : children, how many, arrivals, new ratio) with one answer.

    The people at first are the only whole number of sets between two limits
    ten apart, and so are the people afterwards.
    """
    found = []
    small = [(a, b) for a in range(1, 6) for b in range(1, 9)
             if gcd(a, b) == 1 and a != b]
    for a, b in small:
        for sets in range(3, 12):
            total = (a + b) * sets
            low = total // 10 * 10
            if not 30 <= total <= 90 or total == low:
                continue
            if [n for n in range(low, low + 11) if n % (a + b) == 0] != [
                    total]:
                continue
            for extra in range(4, 10):
                for adults in range(1, extra):
                    new = simplest((a * sets + adults,
                                    b * sets + extra - adults))
                    if new != (a, b) and max(new) <= 8:
                        found.append((a, b, low, total, extra, adults, new))
    return pool((2, 5, 40, 49, 6, 1, (3, 8)), found)


@lru_cache(None)
def chains():
    """p a : q b = m : n and r b : s c = u : v, with a small a : b : c."""
    found = []
    pairs_ = [(m, n) for m in range(2, 10) for n in range(2, 10)
              if gcd(m, n) == 1]
    for p, q in ((3, 2), (2, 3), (4, 3), (2, 5), (5, 2), (3, 4)):
        for r, s in ((2, 5), (3, 2), (4, 3), (2, 3), (5, 2), (3, 4)):
            for m, n in pairs_:
                for u, v in pairs_:
                    # a : b is mq : np and b : c is us : vr
                    abc = simplest((m * q * u * s, n * p * u * s,
                                    n * p * v * r))
                    if (max(abc) <= 9 and len(set(abc)) == 3
                            and (p, q) != (r, s)):
                        found.append((p, q, m, n, r, s, u, v))
    return pool((3, 2, 9, 8, 2, 5, 4, 5), found)


def clues(rng):
    times, middle, last = variant(rng, BAGS)
    bags = times * middle, middle, last
    twice = {2: "twice", 3: "three times", 4: "four times"}[times]

    p, q, small, large, unit = variant(rng, BOXES)
    first, second = variant(rng, STOCK)
    counts = p * unit // small, q * unit // large
    share = F(counts[0], sum(counts))

    a, b, low, total, extra, adults, new = variant(rng, crowds())
    sets = total // (a + b)
    after = total + extra
    children = extra - adults

    pa, qb, m, n, rb, sc, u, v = variant(rng, chains())
    ab = simplest((F(m, n) * F(qb, pa), 1))
    bc = simplest((1, F(v, u) * F(rb, sc)))
    abc = simplest((F(*ab), 1, F(bc[1], bc[0])))
    times_ = lambda k, letter: "%d%s" % (k, letter) if k > 1 else letter

    return [
        question(
            "change.from_totals",
            "Bags A, B and C hold %d sweets altogether. Bag C holds %d. Bag A "
            "holds %s as many as bag B. Find the ratio of sweets in A to B to "
            "C, in its simplest form." % (sum(bags), last, twice),
            notation(simplest(bags)),
            {"task": "bags", "times": times, "last": last,
             "total": sum(bags)},
            working("A and B hold %d − %d = %d sweets." % (
                        sum(bags), last, sum(bags) - last),
                    "That is %d equal parts: %d ÷ %d = %d." % (
                        times + 1, sum(bags) - last, times + 1, middle),
                    "A : B : C = %s = %s." % (notation(bags),
                                              notation(simplest(bags))))),
        question(
            "change.hidden_groups",
            "A shop has tins of %s and tins of %s in the ratio %d : %d. There "
            "are %d tins altogether. One box of %s holds %d tins, and one "
            "box of %s holds %d tins. Jo says %s of the boxes hold "
            "%s. Is Jo right? Show your working." % (
                first, second, p, q, (p + q) * unit, first, small, second,
                large, F(p, p + q), first),
            "No. %d of the %d boxes hold %s, which is %s." % (
                counts[0], sum(counts), first, share),
            {"task": "boxes", "ratio": [p, q], "sizes": [small, large],
             "tins": (p + q) * unit},
            working("Tins: %d of %s and %d of %s." % (
                        p * unit, first, q * unit, second),
                    "Boxes: %d ÷ %d = %d of %s, and %d ÷ %d = %d of %s." % (
                        p * unit, small, counts[0], first, q * unit, large,
                        counts[1], second),
                    "The ratio %d : %d counts tins, not boxes." % (p, q))),
        question(
            "change.whole_people",
            "There are between %d and %d people at a party. The ratio of "
            "adults to children is %d : %d. Then %d more people arrive, and "
            "the ratio of adults to children becomes %s. How many of the "
            "people who arrive are children?" % (
                low, low + 10, a, b, extra, notation(new)),
            "%d" % children,
            {"task": "people", "before": [a, b], "between": [low, low + 10],
             "extra": extra, "after": list(new)},
            working("%d + %d = %d, so the number of people is a multiple of "
                    "%d. It must be %d." % (a, b, a + b, a + b, total),
                    "Children at first: %d ÷ %d × %d = %d." % (
                        total, a + b, b, b * sets),
                    "Then there are %d people. Children: %d ÷ %d × %d = %d."
                    % (after, after, sum(new), new[1], b * sets + children),
                    "%d − %d = %d." % (b * sets + children, b * sets,
                                       children))),
        question(
            "change.scaled_letters",
            "%s : %s = %d : %d and %s : %s = %d : %d. Find a : b : c in its "
            "simplest form." % (times_(pa, "a"), times_(qb, "b"), m, n,
                                times_(rb, "b"), times_(sc, "c"), u, v),
            notation(abc),
            {"task": "letters", "case": [pa, qb, m, n, rb, sc, u, v]},
            working("%d × %da = %d × %db, so a : b = %s." % (
                        n, pa, m, qb, notation(ab)),
                    "%d × %db = %d × %dc, so b : c = %s." % (
                        v, rb, u, sc, notation(bc)),
                    "Make b the same in both: a : b : c = %s." % (
                        notation(abc)))),
    ]
