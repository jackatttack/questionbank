"""Standard form stages 57 to 76: calculators, contexts and Higher work.

Role: generate · Part of: questionbank/standard_form · Pure

Contexts are models with stated measurements, except the speed of light, which
never changes. Lengths, counts and rates are built backwards from the answer,
so a number of cells or people is always whole.
"""

from fractions import Fraction as F

from .probability_work import chosen, name, need, pick
from .standard_form_equivalent import show, size
from .standard_form_indices import (
    factor_pair, minus, over, plus, quotient_pair, times)
from .standard_form_model import (
    full, half_unit, power, rounded, signed, split, standard, ten, times_ten,
    to_figures)
from .standard_form_work import (
    adjust, coefficient, convert_steps, digits, picture, plural, question,
    table)


SPEED = 3 * ten(5)           # light in a vacuum, in km/s, as the stage states
MODEL_SCALE = 5 * ten(6)     # kilometres for each centimetre of the model


# ---- L. Calculators and rounding -------------------------------------

def on_display(first, n):
    return "%sE%s" % (full(first), signed(n))


def reading_displays(rng):
    a, n = chosen(rng, (F("4.2"), 6), lambda r: (coefficient(r),
                                                 r.randint(5, 11)))
    b, m = chosen(rng, (F("7.03"), 4), lambda r: (
        r.randint(1, 9) + F(r.randint(1, 9), 100), r.randint(3, 6)))
    rows = [question("display", "Write %s in standard form." % on_display(a, k),
                     times_ten(a, k),
                     ["%s means %s." % (on_display(a, k), times_ten(a, k))])
            for k in (n, -n)]
    return rows + [
        question("display",
                 "Write %s as an ordinary number." % on_display(b, k),
                 full(b * ten(k)),
                 ["%s = %s" % (on_display(b, k), times_ten(b, k))])
        for k in (m, -m)]


def round_it(first, n, figures):
    value = first * ten(n)
    answer = to_figures(value, figures)
    near = rounded(first, figures)
    steps = ["%s rounds to %s." % (full(first), to_figures(first, figures)
                                   .split(" ")[0] if near < 10 else "10")]
    if near >= 10:
        steps.append("10 × %s = %s" % (power(n), answer))
    elif answer.split(" ")[0].endswith("0"):
        steps.append("Keep the zero%s to show %s significant figures." % (
            "s" if answer.split(" ")[0].endswith("00") else "",
            {2: "two", 3: "three"}[figures]))
    return question("round", times_ten(first, n), answer, steps)


def rounding(rng):
    a, b, c, n = chosen(rng, (3, 7, 4, 7), lambda r: (
        *digits(r, 2), r.randint(1, 8), r.randint(4, 9)))
    down, tail = pick(rng, 2, range(1, 5)), pick(rng, 1, range(1, 10))
    up, tail2 = pick(rng, 8, range(6, 10)), pick(rng, 1, range(1, 10))
    d, m = chosen(rng, (6, 8), lambda r: (r.randint(1, 9), r.randint(4, 9)))
    e = pick(rng, 4, range(1, 5))
    f, g = chosen(rng, (0, 8), lambda r: (r.randint(0, 8), r.randint(6, 9)))
    base = a + F(b, 10) + F(c, 100)
    return [round_it(base + F(down * 10 + tail, 10000), n, 3),
            round_it(base + F(up * 10 + tail2, 10000), n, 3),
            round_it(d + F(e, 1000), -m, 3),
            round_it(d + F(f, 10) + F(90 + g, 1000), -m, 3)]


def crossing_a_power(rng):
    low = F("9.9") + F(pick(rng, 4, range(1, 5)), 100)
    high = F("9.9") + F(pick(rng, 6, range(6, 10)), 100)
    n = pick(rng, 5, range(4, 9))
    m = pick(rng, 1, range(1, 7))
    first = pick(rng, F("9.999"), (F("9.999"), F("9.998"), F("9.997"),
                                   F("9.996"), F("9.972"), F("9.984")))
    who = name(rng, "Sam")
    return [round_it(low, n, 2), round_it(high, n, 2), round_it(high, -n, 2),
            question("round_finished",
                     ["A display reads %s. %s rounds this to two significant "
                      "figures and writes %s." % (
                          on_display(first, -m), who, times_ten(10, -m)),
                      "Is this finished? Explain."],
                     "No. It should be " + to_figures(first * ten(-m), 2),
                     ["The value is right, but the coefficient must be less "
                      "than 10."])]


def exactly(value, figures=3):
    """Rounded, with nothing that hangs on a half."""
    need(rounded(value, figures) != value)
    return to_figures(value, figures)


def by_calculator(prompt, value):
    first, n = split(value)
    shown = F(int(first * 10 ** 7), 10 ** 7)
    return question("calculator", prompt, exactly(value),
                    ["%s… × %s ≈ %s" % (full(shown), power(n),
                                        to_figures(value, 3))])


def calculator_work(rng):
    def pair(lo, hi):
        return lambda r: (coefficient(r, 2), coefficient(r, 2),
                          r.randint(lo, hi), r.randint(2, 6))
    a, b, m, n = chosen(rng, (F("3.72"), F("6.41"), 8, 3), pair(5, 10))
    c, d, p, q = chosen(rng, (F("7.31"), F("2.8"), 5, 4), lambda r: (
        coefficient(r, 2), coefficient(r), r.randint(3, 8), r.randint(3, 8)))
    e, f, s = chosen(rng, (48000, F("3.7"), 6), lambda r: (
        r.randint(12, 98) * 1000, coefficient(r), r.randint(4, 9)))
    g, t = chosen(rng, (1, 8), lambda r: (r.choice((1, 4, 5, 7, 8)),
                                          r.randint(5, 10)))
    who = name(rng, "Lee")
    early = to_figures(g * ten(t) / 3, 3)
    half = rounded(g * ten(t) / 3, 3)
    return [
        by_calculator("(%s) × (%s)" % (times_ten(a, m), times_ten(b, -n)),
                      a * b * ten(m - n)),
        by_calculator("(%s)/(%s)" % (times_ten(c, -p), times_ten(d, q)),
                      c / d * ten(-p - q)),
        by_calculator("%d/(%s)" % (e, times_ten(f, -s)), e / f * ten(s)),
        question("early_rounding",
                 ["%s works out (%s ÷ 3) × 3." % (who, times_ten(g, t)),
                  "%s rounds the first answer to %s, then multiplies by 3 to "
                  "get %s. What went wrong? Give the correct answer."
                  % (who, early, to_figures(half * 3, 3))],
                 to_figures(F(g) * ten(t), 3),
                 ["%s rounded too soon." % who,
                  "Keep the full answer on the calculator and round only at "
                  "the end."]),
    ]


# ---- M. Standard form in context -------------------------------------

def minutes(seconds):
    whole, left = divmod(int(seconds), 60)
    return "%d minutes %d seconds" % (whole, left)


def light_signal(rng):
    def journey(r):
        t = r.randrange(200, 1000, 20)
        need(t % 60)
        return t
    t = chosen(rng, 500, journey)
    far = SPEED * t
    echo = pick(rng, F("2.6"), [F(n, 10) for n in range(12, 60, 2)])
    away = SPEED * echo / 2

    def reply(r):
        one = r.randrange(400, 1300, 50)
        limit = r.randint(14, 42)
        need(0 < abs(2 * one - 60 * limit) <= 160)
        return one, limit
    one, limit = chosen(rng, (800, 25), reply)
    yes = 2 * one <= 60 * limit
    return [
        question("travel_time",
                 "A signal travels %s km through space. How many seconds does "
                 "it take?" % standard(far), "%d seconds" % t,
                 ["Time = distance ÷ speed",
                  "(%s) ÷ (3 × 10⁵) = %d" % (standard(far), t)]),
        question("travel_time",
                 "A signal takes %d seconds to reach a spacecraft. Write this "
                 "time in minutes and seconds." % t, minutes(t),
                 ["%d × 60 = %d, and %d − %d = %d" % (
                     t // 60, t // 60 * 60, t, t // 60 * 60, t % 60)]),
        question("distance",
                 "A radar pulse travels at the speed of light. It returns "
                 "after %s seconds. How far away is the object it hit?"
                 % full(echo), "%s km" % standard(away),
                 ["The pulse goes there and back, so one way takes %s "
                  "seconds." % full(echo / 2),
                  "3 × 10⁵ × %s = %s" % (full(echo / 2), standard(away))]),
        question("claim",
                 "A probe is %s km away. You send a message and it replies "
                 "immediately. Can the reply arrive within %d minutes?"
                 % (standard(SPEED * one), limit), "Yes" if yes else "No",
                 ["One way: (%s) ÷ (3 × 10⁵) = %d seconds" % (
                     standard(SPEED * one), one),
                  "There and back takes %d seconds. %d minutes is %d seconds."
                  % (2 * one, limit, 60 * limit)]),
    ]


def under_the_microscope(rng):
    a = chosen(rng, F("4.5"), lambda r: coefficient(r, 1, 2))
    count = pick(rng, 200, (200, 300, 400, 500, 600, 800))
    b, fit = chosen(rng, (3, 400), lambda r: (
        r.choice((2, 3, 4, 5, 6, 8)), r.choice((200, 300, 400, 500, 600,
                                                700, 800))))
    size = pick(rng, 25000, (5000, 15000, 20000, 25000, 30000, 40000))
    line = F(b * fit, 1000)                      # millimetres
    image = F(b * size, 10000)                   # centimetres
    need(b != a)
    return [
        question("units", "A cell is %s µm long. Write this length in metres, "
                 "in standard form." % full(a), "%s m" % times_ten(a, -6),
                 ["1 µm = 10⁻⁶ m, so multiply by 10⁻⁶."]),
        question("units",
                 "A cell is %s µm long. %d of these cells touch end to end. "
                 "Find their total length in metres, in standard form."
                 % (full(a), count), "%s m" % standard(a * count * ten(-6)),
                 ["%s × %d = %s µm" % (full(a), count, full(a * count)),
                  "%s = %s" % (times_ten(a * count, -6),
                               standard(a * count * ten(-6)))]),
        question("count_fit",
                 "How many %d µm cells fit exactly along a line %s mm long, "
                 "with no gaps?" % (b, full(line)), str(fit),
                 ["%s mm = %s m and %d µm = %s m" % (
                     full(line), standard(line / 1000), b, times_ten(b, -6)),
                  "(%s) ÷ (%s) = %d" % (standard(line / 1000),
                                        times_ten(b, -6), fit)]),
        question("scale_model",
                 ["A %d µm cell appears %s cm long under a microscope."
                  % (b, full(image)),
                  "Magnification is image length ÷ actual length. Find the "
                  "magnification."], "%d" % size,
                 ["%s cm = %s m" % (full(image), standard(image / 100)),
                  "(%s) ÷ (%s) = %d" % (standard(image / 100),
                                        times_ten(b, -6), size)]),
    ]


def model_solar_system(rng):
    def make(r):
        near = r.randrange(12, 41, 2)
        far = near + r.randrange(6, 31, 2)
        return near, far
    near, far = chosen(rng, (30, 45), make)
    p, q = pick(rng, ("P", "Q"), (("P", "Q"), ("A", "B"), ("X", "Y")))
    data = table([["Planet", p, q],
                  ["Radius of orbit (km)", standard(near * MODEL_SCALE),
                   standard(far * MODEL_SCALE)]], above=True)

    def sketch(gap):
        return picture("orbits", near=near, far=far, names=[p, q],
                       same_side=gap)
    return [
        question("scale_model", "Find the radius of planet %s’s orbit on the "
                 "model." % p, "%d cm" % near,
                 ["(%s) ÷ (5 × 10⁶) = %d" % (standard(near * MODEL_SCALE),
                                             near)], figure=data),
        question("scale_model", "Find the radius of planet %s’s orbit on the "
                 "model." % q, "%d cm" % far,
                 ["(%s) ÷ (5 × 10⁶) = %d" % (standard(far * MODEL_SCALE),
                                             far)], figure=data),
        question("scale_model", "What is the closest that the two planets can "
                 "be on the model?", "%d cm" % (far - near),
                 ["They are closest on the same side of the star.",
                  "%d − %d = %d" % (far, near, far - near)],
                 figure=data, worked=sketch(True)),
        question("scale_model", "What is the greatest real distance between "
                 "the two planets? Give your answer in standard form.",
                 "%s km" % standard((near + far) * MODEL_SCALE),
                 ["They are furthest apart on opposite sides of the star.",
                  "%s + %s = %s" % (
                      standard(near * MODEL_SCALE), standard(far * MODEL_SCALE),
                      standard((near + far) * MODEL_SCALE))],
                 figure=data, worked=sketch(False)),
    ]


def population_density(rng):
    def make(r):
        a, b = r.randrange(100, 600, 50), r.randrange(150, 900, 50)
        s, t = r.randint(3, 9), r.randint(2, 8)
        need(b > a and s > t and b * t < a * s)
        need(F(a * s + b * t, s + t).denominator == 1)
        return a, s, b, t
    a, s, b, t = chosen(rng, (300, 8, 450, 4), make)
    people = [a * s * 1000, b * t * 1000]
    data = table([["Region", "Population", "Area (km²)"],
                  ["A", standard(people[0]), times_ten(s, 3)],
                  ["B", standard(people[1]), times_ten(t, 3)]], above=True)
    both, land = sum(people), (s + t) * 1000
    unit = "people per km²"

    def one(letter, i, area, answer):
        return question("population", "Find the population density of region "
                        "%s." % letter, "%d %s" % (answer, unit),
                        ["(%s) ÷ (%s) = %d" % (standard(people[i]),
                                               times_ten(area, 3), answer)],
                        figure=data)
    return [
        one("A", 0, s, a), one("B", 1, t, b),
        question("density_compare",
                 "Which region is more densely populated, and by how much?",
                 "Region B, by %d %s" % (b - a, unit),
                 ["A: %d and B: %d" % (a, b), "%d − %d = %d" % (b, a, b - a)],
                 figure=data),
        question("density_total",
                 "The two regions become one. Find the population density of "
                 "the combined region.", "%d %s" % (both // land, unit),
                 ["People: %s" % standard(both), "Area: %s km²" % standard(land),
                  "%d ÷ %d = %d" % (both, land, both // land),
                  "The areas are different, so do not just average the two "
                  "densities."], figure=data),
    ]


def area_and_volume(rng):
    a, b = chosen(rng, (3, 4), lambda r: r.sample(range(2, 10), 2))
    n = pick(rng, 3, (2, 3, 4, 5))
    count = pick(rng, 500, range(200, 1000, 100))
    side = "%s m" % times_ten(b, -n)
    cube = b ** 3 * ten(-3 * n)

    def working(factors, value):
        return ["%s × %s = %s" % (" × ".join(str(f) for f in factors),
                                  power(-n * len(factors)),
                                  standard(value))]
    return [
        question("area", "A rectangle measures %s m by %s. Find its area."
                 % (times_ten(a, -n), side),
                 "%s m²" % standard(a * b * ten(-2 * n)),
                 working((a, b), a * b * ten(-2 * n))),
        question("area", "A square has sides of %s. Find its area." % side,
                 "%s m²" % standard(b * b * ten(-2 * n)),
                 working((b, b), b * b * ten(-2 * n))),
        question("volume", "A cube has edges of %s. Find its volume." % side,
                 "%s m³" % standard(cube), working((b, b, b), cube)),
        question("count_fit",
                 "Each small cube has a volume of %s m³. How many of these "
                 "cubes have a total volume of %s m³?" % (
                     standard(cube), standard(cube * count)),
                 "%s cubes" % standard(count),
                 ["(%s) ÷ (%s) = %d" % (standard(cube * count), standard(cube),
                                        count)]),
    ]


def rough(first, n):
    """A measurement and its one-figure rounding, both as text."""
    value = first * ten(n)
    near = rounded(value, 1)
    need(near != value and split(near)[1] == split(value)[1])
    return value, near


def estimating(rng):
    def two_places(r, low=1, high=8):
        return r.randint(low, high) + F(r.choice((*range(3, 20), *range(81, 98))),
                                        100)
    a, m, b = chosen(rng, (F("4.87"), 5, F("2.12")), lambda r: (
        two_places(r), r.randint(4, 7), two_places(r)))
    c, p, d, q = chosen(rng, (F("7.92"), 8, F("1.96"), 6), lambda r: (
        two_places(r), r.randint(8, 10), two_places(r), r.randint(5, 6)))
    e, n = chosen(rng, (F("4.9"), 6), lambda r: (
        r.randint(1, 8) + F(r.choice((1, 2, 8, 9)), 10), r.randint(4, 8)))
    _, boxes1 = rough(a, m)
    _, kilos1 = rough(b, 0)
    _, data1 = rough(c, p)
    _, speed1 = rough(d, q)
    _, cells1 = rough(e, n)
    seconds = data1 / speed1
    need(seconds.denominator == 1)

    def packs(r):
        f, g = coefficient(r), coefficient(r)
        s, k = r.randint(3, 5), 2
        ups = (F(int(f) + 1) * (int(g) + 1), F(int(f)) * int(g))
        goal = r.randint(s + 2, s + 4)
        low, high = ups[1] * ten(s + k), ups[0] * ten(s + k)
        need(high < ten(goal) <= high * 100 or low >= ten(goal) >= low / 100)
        need(rounded(f, 1) < 10 and rounded(g, 1) < 10)
        return f, s, g, k, goal
    f, s, g, k, goal = chosen(rng, (F("3.1"), 4, F("2.9"), 2, 8), packs)
    product = f * g * ten(s + k)
    yes = product >= ten(goal)
    x = (int(f) + (not yes)) * ten(s)
    y = (int(g) + (not yes)) * ten(k)
    near = rounded(f, 1) * rounded(g, 1) * ten(s + k)
    return [
        question("estimate", "There are %s boxes. Each has a mass of %s kg. "
                 "Estimate the total mass." % (times_ten(a, m), full(b)),
                 "About %s kg" % standard(boxes1 * kilos1),
                 ["(%s) × %s = %s" % (standard(boxes1), full(kilos1),
                                      standard(boxes1 * kilos1))]),
        question("estimate", "A file of %s bytes downloads at %s bytes per "
                 "second. Estimate how long it takes." % (
                     times_ten(c, p), times_ten(d, q)),
                 "About %d seconds" % seconds,
                 ["(%s) ÷ (%s) = %d" % (standard(data1), standard(speed1),
                                        seconds)]),
        question("estimate", "A culture of %s cells doubles in size. Estimate "
                 "the new number of cells." % times_ten(e, n),
                 "About %s cells" % standard(cells1 * 2),
                 ["2 × (%s) = %s" % (standard(cells1), standard(cells1 * 2)),
                  "Doubling is exact, so only the number of cells is "
                  "rounded."]),
        question("claim",
                 ["There are %s packets, each with %s seeds. Is that enough "
                  "for 10%s seeds?" % (times_ten(f, s), times_ten(g, k),
                                      power(goal)[2:]),
                  "Estimate first, then explain how you can be certain."],
                 "Yes" if yes else "No",
                 ["Estimate: %s" % standard(near),
                  "To be certain, round both numbers %s: %s × %s = %s, which "
                  "is still %s." % (
                      "down" if yes else "up", full(x), full(y),
                      standard(x * y), "enough" if yes else "too few")]),
    ]


# ---- N. Independent practice -----------------------------------------

def practice_convert(rng):
    a, n = chosen(rng, (F("9.03"), 5), lambda r: (
        r.randint(1, 9) + F(r.randint(1, 9), 100), r.randint(4, 7)))
    b, m = chosen(rng, (F("6.08"), 7), lambda r: (
        r.randint(1, 9) + F(r.randint(1, 9), 100), r.randint(5, 8)))
    c, d, e, p = chosen(rng, (6, 1, F("5.9"), 4), lambda r: (
        r.randint(3, 9), r.randint(1, 9), coefficient(r), r.randint(3, 5)))
    items = [(c + F(d, 10)) * ten(-p), (c + F(d, 100), -p), (e, -p - 1)]
    if rng is not None:
        rng.shuffle(items)
    f, q, s = chosen(rng, (F("5.2"), 2, 4), lambda r: (
        coefficient(r), r.randint(2, 4), r.randint(3, 6)))
    need(a != b)
    first = f * ten(-q)
    ordered = sorted(items, key=size)
    need(rng is None or items not in (ordered, ordered[::-1]))
    order = question("order", ["Write these in ascending order, smallest first.",
                               ",  ".join(show(i) for i in items)],
                     ",  ".join(show(i) for i in ordered),
                     ["%s = %s" % (full(items_full(items)),
                                   standard(items_full(items)))])
    return [
        question("small", "Write %s in standard form." % full(a * ten(-n)),
                 times_ten(a, -n), convert_steps(a * ten(-n))),
        question("ordinary_large", "Write %s as an ordinary number."
                 % times_ten(b, m), full(b * ten(m)),
                 ["%s × %s = %s" % (full(b), full(ten(m)), full(b * ten(m)))]),
        order,
        question("missing_power", "Find n when %s × 10ⁿ = %s." % (
            full(first), full(f * ten(s))), "n = %d" % (q + s),
            ["The first non-zero digit moves %s to the left." % plural(
                q + s, "place")]),
    ]


def items_full(items):
    return next(i for i in items if not isinstance(i, tuple))


def practice_arithmetic(rng):
    a, m, n = chosen(rng, ((3, 7), 7, 4), lambda r: (
        factor_pair(11, 82)(r), r.randint(5, 9), r.randint(2, 4)))
    b, p, q = chosen(rng, ((4, 8), 3, 7), lambda r: (
        quotient_pair(F(11, 100), 1, 0)(r), r.randint(2, 4), r.randint(5, 8)))
    c, d, s = chosen(rng, (F("7.1"), 3, 8), lambda r: (
        coefficient(r, 1, 1, 8), r.randint(2, 9), r.randint(6, 9)))

    def near(r):
        x, y = r.randint(1, 8), r.randint(2, 9)
        need(y > x + 1)
        return 1 + F(x, 100), 9 + F(y, 10), r.randint(3, 7)
    e, f, t = chosen(rng, (F("1.04"), F("9.7"), 4), near)
    return [times("renormalise", a[0], m, a[1], -n),
            over("renormalise", b[0], -p, b[1], -q),
            plus("add", c, s, F(d), s - 2),
            minus("subtract", e, -t, f, -t - 1)]


def practice_calculator(rng):
    a, b, m, n = chosen(rng, (F("6.38"), F("4.72"), 9, 3), lambda r: (
        coefficient(r, 2), coefficient(r, 2), r.randint(6, 10),
        r.randint(3, 7)))
    c, d = chosen(rng, (F("0.00731"), 482000), lambda r: (
        F(r.randint(112, 987), 100000), r.randint(112, 987) * 1000))
    e, p = chosen(rng, (F("8.29"), 4), lambda r: (coefficient(r, 2),
                                                  r.randint(3, 6)))

    def carry(r):
        f, g = 9 + F(r.randint(961, 989), 1000), coefficient(r, 2, 2, 4)
        need(10 < f + g / 100 < F("10.045"))
        return f, g, r.randint(5, 9)
    f, g, q = chosen(rng, (F("9.986"), F("3.18"), 7), carry)
    total = f * ten(q) + g * ten(q - 2)
    return [
        by_calculator("(%s)/(%s)" % (times_ten(a, m), times_ten(b, -n)),
                      a / b * ten(m + n)),
        by_calculator("%s × %d" % (full(c), d), c * d),
        by_calculator("(%s)²" % times_ten(e, -p), e * e * ten(-2 * p)),
        question("calculator", "%s + %s" % (times_ten(f, q),
                                           times_ten(g, q - 2)),
                 exactly(total), ["%s ≈ %s" % (standard(total),
                                               to_figures(total, 3)),
                                  "Keep both zeros to show three significant "
                                  "figures."])]


SENSORS = (("A sensor records", "readings"), ("A camera takes", "images"),
           ("A counter detects", "particles"), ("A scanner reads", "points"))
STRIPS = (("strip", "cut into pieces"), ("wire", "cut into pieces"),
          ("fibre", "cut into pieces"), ("rod", "cut into pieces"))


def practice_context(rng):
    device, things = pick(rng, SENSORS[0], SENSORS)
    a, n, t = chosen(rng, (2, 3, 15), lambda r: (
        r.randint(2, 9), r.choice((3, 4)), r.choice((5, 10, 15, 20, 25, 30))))
    what, cut = pick(rng, STRIPS[0], STRIPS)
    piece, count = chosen(rng, (F("1.5"), 400), lambda r: (
        r.choice((F("1.2"), F("1.5"), F("2.5"), 2, 3, 4, 5, 6, 8)),
        r.choice((200, 300, 400, 500, 600, 800))))

    def fall(r):
        whole, percent = r.randint(2, 9), r.choice((10, 20, 25, 30, 40, 50,
                                                    60, 75))
        left = whole * F(100 - percent, 100)
        need((left * 10).denominator == 1 and left >= 1)
        return whole, left, r.randint(5, 8)
    whole, left, p = chosen(rng, (8, F(6), 6), fall)
    percent = (whole - left) * 100 / whole
    w, h, q = chosen(rng, (8, 3, 4), lambda r: (r.randint(2, 9),
                                                r.randint(2, 9),
                                                r.choice((3, 4, 5))))
    s = pick(rng, 3, (2, 3))
    need(w != h)
    patch = w * h * ten(-q - s)
    total = a * ten(n) * 60 * t
    return [
        question("rate", "%s %s %s every second. How many %s is that in %d "
                 "minutes? Give your answer in standard form."
                 % (device, times_ten(a, n), things, things, t),
                 "%s %s" % (standard(total), things),
                 ["%d minutes = %d seconds" % (t, 60 * t),
                  "(%s) × %d = %s" % (times_ten(a, n), 60 * t,
                                      standard(total))]),
        question("count_fit",
                 "A %s %s m long is %s, each %s m long, with none left over. "
                 "How many pieces are there?" % (
                     what, standard(piece * count * ten(-4)), cut,
                     times_ten(piece, -4)), str(count),
                 ["(%s) ÷ (%s) = %d" % (standard(piece * count * ten(-4)),
                                        times_ten(piece, -4), count)]),
        question("percentage",
                 "The number of particles in a sample falls from %s to %s. "
                 "What percentage of the particles is lost?" % (
                     times_ten(whole, p), times_ten(left, p)),
                 "%s%%" % full(percent),
                 ["Lost: %s" % standard((whole - left) * ten(p)),
                  "(%s) ÷ (%s) = %s" % (
                      standard((whole - left) * ten(p)), times_ten(whole, p),
                      full(percent / 100))]),
        question("area",
                 "A rectangular patch has an area of %s m² and a width of %s m. "
                 "Find its length in standard form." % (standard(patch),
                                                        times_ten(w, -q)),
                 "%s m" % times_ten(h, -s),
                 ["Length = area ÷ width"]
                 + ["(%s) ÷ (%s) = %s" % (standard(patch), times_ten(w, -q),
                                          times_ten(h, -s))]),
    ]


def practice_reasoning(rng):
    a, n = chosen(rng, (F("4.05"), 5), lambda r: (
        r.randint(1, 9) + F(r.randint(1, 9), 100), r.randint(4, 8)))
    k = pick(rng, 2, (2, 3, 4, 5))
    b = pick(rng, F("2.5"), [F(m, 10) for m in range(11, 50)
                             if m % 10 and m * k < 100])
    m = pick(rng, 4, (3, 4, 5, 6))
    true = pick(rng, False, (True, False))
    big = b * k
    low = -m if true else -m - 1
    need(big < 10)
    times_word = {2: "twice", 3: "three times", 4: "four times",
                  5: "five times"}[k]

    def fifth(r):
        c, d, by = r.randint(1, 9), r.randint(1, 9), r.choice((2, 4, 5))
        need(((10 * c + d) * F(100, by)).denominator == 1 and c != d)
        return c, d, by, r.randint(5, 8)
    c, d, by, p = chosen(rng, (2, 3, 5, 6), fifth)
    top = c * ten(p) + d * ten(p - 1)

    def close(r):
        rate, mins, goal = r.randint(2, 9), r.randint(2, 6), r.choice((7, 8))
        speed = rate * ten(goal - 3)
        ratio = speed * mins * 60 / ten(goal)
        need(F(8, 10) <= ratio <= F(13, 10) and ratio != 1)
        return rate, goal - 3, mins, goal
    rate, q, mins, goal = chosen(rng, (8, 4, 2, 7), close)
    made = rate * ten(q) * mins * 60
    return [
        question("large", "%s = a × 10ⁿ, and a × 10ⁿ is in standard form. Find "
                 "a and n." % full(a * ten(n)), "a = %s and n = %d" % (full(a), n),
                 convert_steps(a * ten(n))),
        question("compare_claim", "Is %s equal to %s %s? Explain." % (
            times_ten(big, -m), times_word, times_ten(b, low)),
            "Yes" if true else "No",
            ["%d × (%s) = %s" % (k, times_ten(b, low),
                                 standard(k * b * ten(low)))]
            + ([] if true else ["It is %d times as large." % (10 * k)])),
        question("mixed", ["Work this out. Give your answer in standard form.",
                           "(%s + %s) ÷ %d" % (times_ten(c, p),
                                               times_ten(d, p - 1), by)],
                 standard(top / by),
                 ["Work out the brackets first: %s" % standard(top),
                  "%s ÷ %d = %s" % (full(top), by, full(top / by))]),
        question("claim", "A device sends out %s pulses every second. Will it "
                 "send out at least %s pulses in %d minutes? Explain." % (
                     times_ten(rate, q), times_ten(1, goal), mins),
                 "Yes" if made >= ten(goal) else "No",
                 ["%d minutes = %d seconds" % (mins, 60 * mins),
                  "(%s) × %d = %s" % (times_ten(rate, q), 60 * mins,
                                      standard(made))]),
    ]


# ---- O. Higher connections -------------------------------------------

def missing_powers(rng):
    a, m, n = chosen(rng, ((3, 2), 4, 5), lambda r: (
        factor_pair(4, 10)(r), r.randint(3, 6), r.randint(2, 8)))
    b, p, q = chosen(rng, ((3, 4), 4, 4), lambda r: (
        factor_pair(11, 82)(r), r.randint(3, 7), r.randint(2, 8)))
    c, s, t = chosen(rng, ((8, 2), 3, 5), lambda r: (
        quotient_pair(F(11, 10), 10, 0)(r), r.randint(2, 5), r.randint(4, 9)))
    d, u = chosen(rng, (2, -3), lambda r: (r.choice((2, 3)),
                                           r.choice((-7, -6, -5, -4, -3, -2,
                                                     3, 4, 5, 6))))
    need(s < t and set(a) != set(b))

    def ask(expression, n, steps):
        return question("missing_index", expression, "n = %s" % signed(n), steps)
    return [
        ask("(%s × 10ⁿ) × (%s) = %s" % (full(a[0]), times_ten(a[1], m),
                                       standard(a[0] * a[1] * ten(m + n))), n,
            ["n + %d = %d" % (m, m + n)]),
        ask("(%s × 10ⁿ) × (%s) = %s" % (full(b[0]), times_ten(b[1], p),
                                       standard(b[0] * b[1] * ten(p + q))), q,
            ["%s × %s = %s, so write the answer as %s." % (
                full(b[0]), full(b[1]), full(b[0] * b[1]),
                times_ten(b[0] * b[1], p + q)),
             "n + %d = %d" % (p, p + q)]),
        ask("(%s)/(%s × 10ⁿ) = %s" % (times_ten(c[0], s), full(c[1]),
                                     standard(F(c[0]) / c[1] * ten(s - t))), t,
            ["%d − n = %s" % (s, signed(s - t))]),
        ask("(%d × 10ⁿ)² = %s" % (d, times_ten(d * d, 2 * u)), u,
            ["Squaring doubles the exponent.", "2n = %s" % signed(2 * u)]),
    ]


def connected(rng):
    a, x, b, n = chosen(rng, (3, 4, 2, 5), lambda r: (
        r.randint(2, 6), r.randint(2, 9), r.randint(1, 9), r.randint(4, 7)))
    end = (a * x + b) * ten(n)

    def make(r):
        c, d = r.randint(2, 9), r.choice((2, 3, 4, 5, 6, 8))
        need((F(c * c, d) * 100).denominator == 1 and c != d)
        return c, d, r.randint(3, 7), r.randint(2, 5)
    c, d, m, p = chosen(rng, (3, 6, 5, 3), make)
    s, q = chosen(rng, (8, 4), lambda r: (r.randint(4, 9), r.choice((3, 4, 5))))
    e, t = chosen(rng, (3, 3), lambda r: (r.randint(3, 9),
                                         r.choice((2, 3, 4))))
    area, cube = s * s * ten(-2 * q), e ** 3 * ten(-3 * t)
    return [
        question("equation", ["Solve", "%dx + %s = %s" % (
            a, times_ten(b, n), standard(end))], "x = " + times_ten(x, n),
            ["%dx = %s" % (a, standard(a * x * ten(n))),
             "(%s) ÷ %d = %s" % (standard(a * x * ten(n)), a,
                                 times_ten(x, n))]),
        question("mixed", ["Work out", "(%s)²/(%s)" % (times_ten(c, m),
                                                      times_ten(d, -p))],
                 standard(F(c * c, d) * ten(2 * m + p)),
                 ["(%s)² = %s" % (times_ten(c, m), times_ten(c * c, 2 * m)),
                  "%d ÷ %d = %s and %d − (−%d) = %d" % (
                      c * c, d, full(F(c * c, d)), 2 * m, p, 2 * m + p)]
                 + adjust(F(c * c, d), 2 * m + p)[1:]),
        question("root_length", "A square has an area of %s m². Find its "
                 "perimeter." % standard(area),
                 "%s m" % standard(4 * s * ten(-q)),
                 ["%s = %s, so the side is %s m." % (
                     standard(area), times_ten(s * s, -2 * q),
                     times_ten(s, -q)),
                  "4 × (%s) = %s" % (times_ten(s, -q),
                                     standard(4 * s * ten(-q)))]),
        question("root_length", "A cube has a volume of %s m³. Find the length "
                 "of one edge." % standard(cube), "%s m" % times_ten(e, -t),
                 ["%s = %s" % (standard(cube), times_ten(e ** 3, -3 * t)),
                  "The cube root of %d is %d, and %d ÷ 3 = %d." % (
                      e ** 3, e, 3 * t, t)]),
    ]


def limits(value):
    """(lower, upper) for a value rounded to two significant figures."""
    half = half_unit(value, 2)
    return value - half, value + half


def precise(r, low=1, high=9):
    """A coefficient away from a power of ten on both sides."""
    a = coefficient(r, 1, low, high)
    need(F("1.1") <= a <= F("9.8"))
    return a


def precision(rng):
    a, n, m = chosen(rng, (F("4.2"), 3, 3), lambda r: (
        precise(r), r.randint(2, 6), r.randint(2, 6)))
    b, p = chosen(rng, (F("7.5"), 4), lambda r: (precise(r), r.randint(3, 7)))
    need(a != b)
    big, small, last = a * ten(n), a * ten(-m), b * ten(-p)

    def ask(which, value, i):
        return question(
            "bound", "Write the %s bound for a length of %s m." % (
                which, standard(value)), "%s m" % standard(limits(value)[i]),
            ["The last figure is worth %s, so half of it is %s." % (
                standard(half_unit(value, 2) * 2),
                standard(half_unit(value, 2)))])
    return [
        ask("lower", big, 0), ask("upper", big, 1), ask("lower", small, 0),
        question("interval", "A length L is %s m. Write the error interval for "
                 "L." % standard(last),
                 "%s ≤ L < %s" % tuple(standard(v) for v in limits(last)),
                 ["Half of the last figure is %s." % standard(
                     half_unit(last, 2)),
                  "L can equal the lower bound but not the upper bound."])]


def bounds_in_context(rng):
    def make(r):
        a, b = precise(r, 2), precise(r, 2)
        n = r.choice((2, 3, 4))
        return a * ten(-n), b * ten(-n - 1)
    long, wide = chosen(rng, (F("0.0042"), F("0.00075")), make)
    (l0, l1), (w0, w1) = limits(long), limits(wide)
    need(l0 > w1)
    top, low = l1 * w1, l0 * w0
    over_it = pick(rng, True, (True, False))

    def claims(r):
        value = rounded(top * (1 + F(r.randint(1, 4), 100)) if over_it
                        else top * (1 - F(r.randint(2, 5), 100)), 2)
        need(value > top if over_it else low < value < top)
        return value
    claim = chosen(rng, F("0.0000033"), claims)
    data = table([["", "Length", "Width"],
                  ["Rounded to 2 s.f.", standard(long) + " m",
                   standard(wide) + " m"]], above=True)
    ratio = l1 / w0
    return [
        question("bound_perimeter", "Find the lower bound for the perimeter of "
                 "the rectangle.", "%s m" % standard(2 * (l0 + w0)),
                 ["Use both lower bounds.", "2 × (%s + %s) = %s" % (
                     full(l0), full(w0), full(2 * (l0 + w0)))], figure=data),
        question("bound_area", "Find the upper bound for the area of the "
                 "rectangle.", "%s m²" % standard(top),
                 ["Use both upper bounds.", "%s × %s = %s" % (
                     full(l1), full(w1), full(top))], figure=data),
        question("bound_claim", "Could the area of the rectangle be %s m²? "
                 "Explain." % standard(claim), "No" if over_it else "Yes",
                 ["The area is at least %s and less than %s." % (
                     standard(low), standard(top)),
                  "%s is %s." % (standard(claim), "above the upper bound"
                                 if over_it else "between the bounds")],
                 figure=data),
        question("bound_ratio", "Find the upper bound for the value of length "
                 "÷ width. Give your answer as an exact fraction.",
                 "%d/%d" % (ratio.numerator, ratio.denominator),
                 ["Largest length ÷ smallest width",
                  "%s ÷ %s = %d/%d" % (full(l1), full(w0), ratio.numerator,
                                       ratio.denominator)], figure=data)]


def practice_higher(rng):
    a, m, n = chosen(rng, ((5, 6), 3, 10), lambda r: (
        r.choice(((5, 6), (4, 5), (5, 8), (6, 5), (5, 4), (3, 4), (6, 7),
                  (8, 9))), r.randint(2, 6), r.randint(6, 12)))

    def subtract(r):
        b, c, d = coefficient(r, 1, 2), r.randint(1, 9), r.choice((2, 4, 5))
        value = (b - F(c, 10)) / d
        need((value * 100).denominator == 1 and value > F(1, 10))
        return b, c, d, r.randint(3, 6), r.randint(2, 5)
    b, c, d, p, q = chosen(rng, (F("7.2"), 8, 2, 4, 3), subtract)
    left = (b - F(c, 10)) * ten(-p)

    def square(r):
        side, s = precise(r, 2, 8), r.choice((2, 3, 4))
        high = (side + F(1, 20)) ** 2
        low = (side - F(1, 20)) ** 2
        must = r.choice((True, False))
        mark = rounded(high * (1 + F(r.randint(1, 3), 100)) if must
                       else high * (1 - F(r.randint(1, 2), 100)), 3)
        need(mark >= high if must else low < mark < high)
        return side, s, mark
    side, s, mark = chosen(rng, (F("3.6"), 3, F("13.4")), square)
    high = (side + F(1, 20)) ** 2
    must = mark >= high

    def signals(r):
        speed, mins = r.choice((2, 4, 5, 8)), r.randint(4, 12)
        return speed * ten(3), mins, 9
    speed, mins, goal = chosen(rng, (5 * ten(3), 8, 9), signals)
    seen = speed * mins * 60
    time = ten(goal) / speed
    raw = a[0] * a[1]
    return [
        question("missing_index", ["Find the integer n.",
                                   "(%d × 10ⁿ) × (%s) = %s" % (
                                       a[0], times_ten(a[1], -m),
                                       standard(raw * ten(n - m)))],
                 "n = %d" % n,
                 ["%d × %d = %d, so write the answer as %s." % (
                     a[0], a[1], raw, times_ten(raw, n - m)),
                  "n − %d = %d" % (m, n - m)]),
        question("mixed", ["Work this out. Give your answer in standard form.",
                           "(%s − %s)/(%s)" % (times_ten(b, -p),
                                               times_ten(c, -p - 1),
                                               times_ten(d, q))],
                 standard(left / d * ten(-q)),
                 ["Work out the top first: %s" % standard(left),
                  "(%s) ÷ (%s) = %s" % (standard(left), times_ten(d, q),
                                        standard(left / d * ten(-q)))]),
        question("bound_claim",
                 "The side of a square is %s m, to two significant figures. Must "
                 "its area be less than %s m²? Explain." % (
                     times_ten(side, -s), standard(mark * ten(-2 * s))),
                 "Yes" if must else "No",
                 ["Upper bound for the side: %s m" % times_ten(
                     side + F(1, 20), -s),
                  "Upper bound for the area: %s m²" % standard(
                      high * ten(-2 * s))]),
        question("rate",
                 "A telescope receives %s signals in %d minutes. At this rate, "
                 "how many seconds does it take to receive %s signals? Give "
                 "your answer in standard form." % (
                     standard(seen), mins, times_ten(1, goal)),
                 "%s seconds" % standard(time),
                 ["(%s) ÷ %d = %d signals per second" % (
                     standard(seen), mins * 60, speed),
                  "(%s) ÷ %d = %s" % (times_ten(1, goal), speed,
                                      standard(time))]),
    ]


BUILDERS = (
    reading_displays, rounding, crossing_a_power, calculator_work,
    light_signal, under_the_microscope, model_solar_system,
    population_density, area_and_volume, estimating, practice_convert,
    practice_arithmetic, practice_calculator, practice_context,
    practice_reasoning, missing_powers, connected, precision,
    bounds_in_context, practice_higher)
