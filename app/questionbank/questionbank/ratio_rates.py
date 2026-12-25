"""Ratio stages 44-52: rates and real-world mathematics.

Role: clean · Part of: questionbank/ratio · Pure

A rate is a ratio with "one" built in: price per item, distance per
hour, mass per cubic centimetre, force per square metre. Each compound
measure runs through all three forms of its relationship in turn, using
one shared story where possible: find the speed, then use that speed for
a distance, then for a time. Inverse proportion keeps a product fixed
instead of a ratio. Direct proportion graphs show the ratio as a
straight line through the origin.

Each position draws from a small pool of authored variants; the first
variant is Set A.
"""

from fractions import Fraction as F
from random import Random
import hashlib
import json

from . import ladder_kit
from . import ratio_plan
from .ratio_questions import working, graph, illustration, question
from .ratio_simplifying import decimal_text
from .ratio_scaling import fmt, pence, variant


# ---- Settings (editable) ---------------------------------------------

FIRST_STAGE = ratio_plan.stage_number(ratio_plan.RATES[0])
NAMES = ("Ali", "Jo", "Sam", "Kim", "Mo", "Priya")

# Relationship: (total name, rate name, base name). total = rate × base.
RELATIONS = {
    "speed": ("distance", "speed", "time"),
    "density": ("mass", "density", "volume"),
    "pressure": ("force", "pressure", "area"),
    "flow": ("amount", "rate", "time"),
    "price": ("cost", "price of one", "number"),
}

UNIT_ONE = ((6, "1.80", "apples"), (4, "2.20", "pears"), (8, "3.60", "bagels"))
PETROL = (("1.45", 40), ("1.52", 25), ("1.38", 50))
PACKS = (((12, "4.20"), (6, "2.28")), ((24, "7.20"), (8, "2.56")),
         ((10, "3.50"), (4, "1.48")))
WAGES = (("22.50", 135), ("12.50", 100), ("18.40", 92))

JOURNEYS = ((150, 3, 4, 175), (240, 4, 3, 330), (180, 4, 6, 135))
RUNNERS = ((400, 80), (100, 20), (200, 25), (100, 16), (800, 200), (60, 8),
           (1500, 250))
TRAINS = ((90, 45), (40, 30), (36, 24))
CYCLISTS = ((16, 45), (24, 15), (20, 36), (15, 36), (24, 45), (16, 15),
            (30, 6))
KMH = (72, 90, 54)
MS = (15, 25, 10)

METALS = ((600, 75, 20), (450, 90, 30), (540, 60, 15))
LIGHT = (("2.5", 400), ("0.8", 200), ("1.5", 300))
GOLD = (("19.3", 50), ("11.3", 40), ("7.9", 200))

FORCES = ((120, 4, 6), (200, 5, 3), (90, 6, 8), (150, 6, 4), (240, 8, 5),
          (180, 9, 7), (100, 8, 6))
AREAS = ((500, 250), (360, 120), (75, 50))
BOXES = ((60, "0.5", "0.4"), (48, "0.4", "0.3"), (90, "0.5", "0.6"),
         (50, "0.5", "0.5"), (150, "0.5", "0.6"), (24, "0.4", "0.5"),
         (63, "0.3", "0.6"))

TANKS = ((240, 8, 40), (180, 12, 30), (300, 25, 60), (200, 8, 25),
         (150, 10, 20), (270, 9, 30), (400, 16, 40))
PRINTERS = ((45, 3, 10), (60, 4, 7), (36, 3, 5))
MACHINES = ((360, 90), (240, 60), (480, 200), (300, 100), (180, 90),
            (540, 81), (120, 70))

WALLS = ((4, 6, 3), (6, 4, 8), (5, 6, 3))
CREWS = ((3, 8, 4), (2, 9, 3), (4, 5, 2), (6, 4, 3), (3, 12, 4), (4, 6, 8),
         (5, 6, 2))
DRIVES = ((3, 40, 60), (4, 30, 40), (2, 60, 40), (5, 48, 60), (2, 45, 60),
          (6, 50, 60), (4, 45, 30))
DOGS = ((12, 10, 15), (8, 9, 6), (10, 6, 12))

READINGS = ((8, 12, 20), (4, 10, 10), (6, 9, 15))
FUEL = ((40, "58"), (20, "31"), (50, "72.50"), (30, "42"), (25, "37.50"),
        (10, "16.20"))
EQUATIONS = (("3", "2"), ("4", "1"), ("5", "3"))
ORIGINS = (((0, 5), (4, 13)), ((0, 0), (5, 12)), ((0, 3), (6, 15)))

COACHES = ((210, 60), (135, 90), (260, 80))
BLOCKS = (("2.7", 540), ("0.9", 180), ("1.2", 300), ("2.5", 150),
          ("0.8", 360), ("7.5", 600), ("1.6", 240))
PUMPS = ((6, 4, 3), (5, 6, 10), (4, 9, 6))
SLIPS = ((45, 1, 30), (60, 2, 30), (90, 1, 15))


# ---- Quantities ------------------------------------------------------

# ---- Exact fresh-set variants ----------------------------------------


def extended(pool, rows):
    return tuple(dict.fromkeys(tuple(pool) + tuple(rows)))


def pounds_from_pence(pence_value):
    return "%d.%02d" % divmod(pence_value, 100)


UNIT_ONE = extended(UNIT_ONE, (
    (count, pounds_from_pence(count*price), things)
    for count in (3, 4, 5, 6, 8, 10)
    for price in (20, 25, 30, 35, 40, 45, 50, 55, 60, 65)
    for things in ("apples", "pears", "bagels", "oranges")
))

PETROL = extended(PETROL, (
    (pounds_from_pence(price), litres)
    for price in (128, 132, 135, 138, 140, 142, 145, 148, 150, 155)
    for litres in (10, 15, 20, 25, 30, 35, 40, 45, 50)
))

PACKS = extended(PACKS, (
    ((a, pounds_from_pence(a*p)), (b, pounds_from_pence(b*q)))
    for a, b in ((12, 6), (24, 8), (10, 4), (18, 6), (12, 4))
    for p in (28, 30, 32, 35, 38, 40, 45)
    for q in (p-3, p+3, p+5)
))

WAGES = extended(WAGES, (
    (pounds_from_pence(rate), rate*hours//100)
    for rate in (1250, 1450, 1500, 1750, 1800, 2000, 2250, 2500)
    for hours in range(3, 11)
    if rate*hours % 100 == 0
))

JOURNEYS = extended(JOURNEYS, (
    (speed*time, time, later, speed*half_hours//2)
    for speed in (30, 40, 50, 60, 70, 80, 90)
    for time in (2, 3, 4, 5)
    for later in (2, 3, 4, 5, 6)
    for half_hours in (3, 5, 7, 9, 11)
    if time != later
))

RUNNERS = extended(RUNNERS, (
    (distance, distance//speed)
    for distance in (60, 100, 120, 150, 200, 300, 400, 600, 800, 1200, 1500)
    for speed in (3, 4, 5, 6, 8)
    if distance % speed == 0
    and (distance <= 400 or speed <= 6)
))

TRAINS = extended(TRAINS, (
    (speed*minutes//60, minutes)
    for speed in (40, 50, 60, 70, 80, 90, 100, 110, 120, 140)
    for minutes in (12, 15, 24, 30, 36, 45, 48)
    if speed*minutes % 60 == 0
))

CYCLISTS = extended(CYCLISTS, (
    (speed, minutes)
    for speed in (12, 14, 15, 16, 18, 20, 22, 24, 25, 28, 30)
    for minutes in (6, 12, 15, 24, 30, 36, 45, 48)
))

KMH = extended(KMH, (9*k for k in range(2, 21)))
MS = extended(MS, range(4, 36))

METALS = extended(METALS, (
    (density*volume, volume, other)
    for density in (3, 4, 5, 6, 7, 8, 9)
    for volume in (20, 25, 30, 40, 50, 60, 75, 80, 90)
    for other in (10, 15, 20, 25, 30, 35)
    if volume != other
))

LIGHT = extended(LIGHT, (
    (density, int(F(density)*volume))
    for density in ("0.6", "0.8", "0.9", "1.2", "1.5", "1.8", "2.4", "2.5")
    for volume in range(50, 501, 25)
    if (F(density)*volume).denominator == 1
))

GOLD = extended(GOLD, (
    (density, volume)
    for density in ("2.7", "7.9", "8.9", "10.5", "11.3", "19.3")
    for volume in (20, 25, 40, 50, 60, 75, 80, 100, 150, 200, 250)
))

FORCES = extended(FORCES, (
    (pressure*area, area, other)
    for pressure in (10, 12, 15, 20, 25, 30, 35, 40, 50)
    for area in range(2, 10)
    for other in (2, 3, 4, 5, 6, 8)
    if area != other
))

AREAS = extended(AREAS, (
    (pressure*half_area//2, pressure)
    for pressure in (20, 30, 40, 50, 80, 100, 120, 150, 200, 250)
    for half_area in (3, 4, 5, 6, 8, 10, 12)
))

BOXES = extended(BOXES, (
    (int(F(w)*F(d)*pressure), w, d)
    for w in ("0.2", "0.3", "0.4", "0.5", "0.6")
    for d in ("0.2", "0.3", "0.4", "0.5", "0.6")
    for pressure in (100, 150, 200, 250, 300, 400, 500)
    if (F(w)*F(d)*pressure).denominator == 1
))

TANKS = extended(TANKS, (
    (rate*minutes, rate, empty)
    for rate in (5, 6, 8, 10, 12, 15, 16, 20)
    for minutes in (10, 15, 20, 25, 30, 40)
    for empty in (10, 15, 20, 25, 30, 40)
    if minutes != empty and rate*minutes % empty == 0
))

PRINTERS = extended(PRINTERS, (
    (rate*minutes, minutes, later)
    for rate in (8, 10, 12, 15, 18, 20, 24, 25, 30)
    for minutes in (2, 3, 4, 5)
    for later in (5, 6, 7, 8, 9, 10, 12)
    if later != minutes
))

MACHINES = extended(MACHINES, (
    (rate*60, rate*minutes)
    for rate in range(2, 13)
    for minutes in (5, 8, 10, 12, 15, 18, 20, 25, 30, 35)
))

WALLS = extended(WALLS, (
    (workers, days, new)
    for workers in range(3, 10)
    for days in range(3, 13)
    for new in range(2, workers)
    if workers*days % new == 0
))

CREWS = extended(CREWS, (
    (workers, days, target)
    for workers in range(2, 9)
    for days in range(4, 13)
    for target in range(2, 10)
    if days != target and workers*days % target == 0
    and workers*days//target >= 2
))

DRIVES = extended(DRIVES, (
    (hours, speed, new)
    for hours in (2, 3, 4, 5, 6)
    for speed in (30, 40, 45, 50, 60, 70, 80)
    for new in (30, 40, 45, 50, 60, 70, 80)
    if speed != new and (hours*speed*4) % new == 0
))

DOGS = extended(DOGS, (
    (dogs, days, new)
    for dogs in range(4, 13)
    for days in range(5, 16)
    for new in range(5, 17)
    if dogs != new and dogs*days % new == 0
))

FUEL = extended(FUEL, (
    (litres, pounds_from_pence(price*litres))
    for litres in (10, 20, 25, 30, 40, 50)
    for price in (125, 130, 135, 140, 145, 150, 155, 160)
))

EQUATIONS = extended(EQUATIONS, (
    (str(slope), str(shift))
    for slope in range(2, 10)
    for shift in range(1, 10)
))

ORIGINS = extended(ORIGINS, (
    ((0, start), (x, start+slope*x))
    for start in (0, 1, 2, 3, 4, 5)
    for slope in (1, 2, 3, 4)
    for x in (3, 4, 5, 6)
))

COACHES = extended(COACHES, (
    (speed*quarters//4, speed)
    for speed in (40, 48, 50, 60, 64, 72, 80, 90)
    for quarters in range(5, 25)
    if speed*quarters % 4 == 0
))

BLOCKS = extended(BLOCKS, (
    (density, int(F(density)*volume))
    for density in ("0.6", "0.8", "0.9", "1.2", "1.5", "1.8", "2.5", "2.7", "7.5")
    for volume in range(50, 451, 25)
    if (F(density)*volume).denominator == 1
))

PUMPS = extended(PUMPS, (
    (pumps, hours, new)
    for pumps in range(3, 11)
    for hours in range(3, 13)
    for new in range(2, 11)
    if new != pumps and pumps*hours % new == 0
))

SLIPS = extended(SLIPS, (
    (speed*(hours*60+minutes)//60, hours, minutes)
    for speed in (24, 32, 40, 48, 56, 60, 64, 72, 80)
    for hours in (1, 2, 3, 4)
    for minutes in (15, 30, 45)
))
READINGS = extended(READINGS, (
    (2*k, slope*k, multiple*k)
    for k in range(2, 9)
    for slope in (2, 3, 4, 5, 6, 7, 8)
    for multiple in (1, 3, 4)
))
def show(value, unit):
    if unit == "£":
        return fmt(value, "£")
    if unit == "p":
        return pence(F(value))
    return "%s %s" % (decimal_text(F(value)), unit)


def hours_text(hours):
    hours = F(hours)
    whole = int(hours)
    minutes = (hours - whole) * 60
    if minutes == 0:
        return "%d hours" % whole
    if minutes.denominator != 1:
        return "%s hours" % decimal_text(hours)
    return "%s hours (%d hours %d minutes)" % (
        decimal_text(hours), whole, minutes)


# ---- Question families ----------------------------------------------

def measure(code, prompt, relation, find, units, total=None, rate=None,
            base=None, note=None, answer_text=None):
    """total = rate × base: find whichever of the three is missing."""
    names = RELATIONS[relation]
    total = None if total is None else F(total)
    rate = None if rate is None else F(rate)
    base = None if base is None else F(base)

    if find == "rate":
        rate = total / base
        working_line = "%s = %s ÷ %s = %s ÷ %s = %s" % (
            names[1], names[0], names[2], show(total, units[0]),
            show(base, units[2]), show(rate, units[1]))
        answer, unit = rate, units[1]
    elif find == "total":
        total = rate * base
        working_line = "%s = %s × %s = %s × %s = %s" % (
            names[0], names[1], names[2], show(rate, units[1]),
            show(base, units[2]), show(total, units[0]))
        answer, unit = total, units[0]
    elif find == "base":
        base = total / rate
        working_line = "%s = %s ÷ %s = %s ÷ %s = %s" % (
            names[2], names[0], names[1], show(total, units[0]),
            show(rate, units[1]), show(base, units[2]))
        answer, unit = base, units[2]
    else:
        raise ValueError("Find the total, rate or base")

    steps = []
    if note:
        steps.append(note)
    steps.append("%s = %s × %s." % (names[0].capitalize(), names[1],
                                    names[2]))
    steps.append(working_line[0].upper() + working_line[1:] + ".")

    if answer_text is None:
        answer_text = hours_text(answer) if unit == "hours" else show(
            answer, unit)

    return question(
        code, prompt, answer_text,
        {"task": "measure", "relation": relation, "find": find,
         "total": str(total), "rate": str(rate), "base": str(base),
         "unit": unit},
        working(*steps),
    )


def speed_units(code, value, direction):
    value = F(value)
    if direction == "to_ms":
        answer = value * 1000 / 3600
        prompt = "Convert %s km/h into metres per second." % decimal_text(value)
        result = "%s m/s" % decimal_text(answer)
        steps = ["%s km/h is %s m in 3600 seconds." % (
                     decimal_text(value), decimal_text(value * 1000)),
                 "%s ÷ 3600 = %s m/s." % (decimal_text(value * 1000),
                                          decimal_text(answer))]
    else:
        answer = value * 3600 / 1000
        prompt = "Convert %s m/s into kilometres per hour." % decimal_text(value)
        result = "%s km/h" % decimal_text(answer)
        steps = ["In one hour: %s × 3600 = %s m." % (
                     decimal_text(value), decimal_text(value * 3600)),
                 "%s m = %s km, so %s km/h." % (
                     decimal_text(value * 3600), decimal_text(answer),
                     decimal_text(answer))]

    return question(
        code, prompt, result,
        {"task": "speed_units", "value": str(value), "direction": direction},
        working(*steps),
    )


def inverse_rate(code, prompt, pair, new, unit, changed_word, kept_word):
    """Keep the product fixed: more of one means less of the other."""
    first, second = F(pair[0]), F(pair[1])
    product = first * second
    answer = product / F(new)

    return question(
        code, prompt, "%s %s" % (decimal_text(answer), unit),
        {"task": "inverse_rate", "pair": [str(first), str(second)],
         "new": str(new), "answer": str(answer)},
        working(
            "This is inverse proportion: %s × %s stays the same." % (
                changed_word, kept_word),
            "%s × %s = %s." % (decimal_text(first), decimal_text(second),
                               decimal_text(product)),
            "%s ÷ %s = %s %s." % (decimal_text(product), decimal_text(F(new)),
                                  decimal_text(answer), unit),
        ),
    )


def nice_step(value):
    value = F(value)
    return value / 2 if value.denominator == 1 and value % 2 == 0 else value


def graph_read(code, point, x):
    px, py = F(point[0]), F(point[1])
    answer = py / px * F(x)
    repeats = max(2, -(-F(x) // px))
    x_max, y_max = px * repeats, py * repeats

    return question(
        code,
        "The graph shows two quantities in direct proportion. Find y when "
        "x = %s." % decimal_text(F(x)),
        "y = %s" % decimal_text(answer),
        {"task": "graph_read", "point": [str(px), str(py)], "x": str(x)},
        working(
            "The line passes through (0, 0) and (%s, %s)." % (
                decimal_text(px), decimal_text(py)),
            "At the marked point, y ÷ x = %s ÷ %s = %s." % (
                decimal_text(py), decimal_text(px), decimal_text(py / px)),
            "y = %s × %s = %s." % (decimal_text(py / px), decimal_text(F(x)),
                                   decimal_text(answer)),
        ),
        figure=illustration(graph(
            "x", "y", x_max, y_max, nice_step(px), nice_step(py),
            [(0, 0), (x_max, y_max)], [(px, py)],
        )),
    )


def gradient(code, litres, cost):
    litres, cost = F(litres), F(cost)
    per = cost / litres
    y_max = (cost / 10 + 1).__floor__() * 10

    return question(
        code,
        "The graph shows the cost of petrol. What is the cost of one "
        "litre, and what does this tell you about the graph?",
        "%s per litre: it is the gradient of the line." % fmt(per, "£"),
        {"task": "gradient", "litres": str(litres), "cost": str(cost)},
        working(
            "%s litres cost %s." % (decimal_text(litres), fmt(cost, "£")),
            "%s ÷ %s = %s per litre." % (fmt(cost, "£"),
                                         decimal_text(litres),
                                         fmt(per, "£")),
            "The cost rises by %s for every litre: the gradient." %
            fmt(per, "£"),
        ),
        figure=illustration(graph(
            "Litres", "Cost (£)", litres, y_max, litres / 4, y_max / 4,
            [(0, 0), (litres, cost)], [(litres, cost)],
        )),
    )


def equation_choice(code, slope, shift, rng=None):
    direct = "y = %sx" % slope
    offset = "y = %sx + %s" % (slope, shift)
    inverse = "y = %s/x" % slope
    options = [direct, offset, inverse]
    if rng is not None:
        rng.shuffle(options)
    return question(
        code,
        "Which of these shows y in direct proportion to x? %s. Explain."
        % "; ".join(options),
        "%s: it is a straight line through the origin." % direct,
        {"task": "equation_choice", "options": options,
         "answer": options.index(direct)},
        working(
            "Direct proportion means y = kx for a constant k.",
            "%s passes through the origin." % direct,
            "%s has a value of %s when x = 0." % (offset, shift),
            "%s represents inverse proportion." % inverse,
        ),
    )


def origin_test(code, first, second):
    (x1, y1), (x2, y2) = first, second
    slope = F(y2 - y1, x2 - x1)
    intercept = y1 - slope * x1
    proportional = intercept == 0
    top = max(y1, y2)

    if proportional:
        answer = "Yes. The line passes through (0, 0), so y = %sx." % \
            decimal_text(slope)
    else:
        answer = "No. The line crosses the y-axis at %s, not at (0, 0)." % \
            decimal_text(intercept)

    return question(
        code,
        "A straight line passes through (%d, %d) and (%d, %d). Does it show "
        "direct proportion? Explain." % (x1, y1, x2, y2),
        answer,
        {"task": "origin_test", "points": [[x1, y1], [x2, y2]],
         "proportional": proportional},
        working(
            "Direct proportion graphs are straight lines through (0, 0).",
            "When x = 0, y = %s." % decimal_text(intercept),
        ),
        figure=illustration(graph(
            "x", "y", max(x1, x2), top + 3 - top % 3 if top % 3 else top,
            1, 3, [(0, intercept), (max(x1, x2), top)],
            [first, second],
        )),
    )


def time_error(code, distance, hours, minutes, name):
    wrong = F("%d.%02d" % (hours, minutes))
    right = hours + F(minutes, 60)
    if wrong == right:
        raise ValueError("The mistake must matter")
    speed = F(distance) / right

    return question(
        code,
        "%s travels %d km in %d hour%s %d minutes. %s writes the time as "
        "%s hours and divides %d by %s to find the speed. Explain the "
        "mistake and find the correct speed." % (
            name, distance, hours, "" if hours == 1 else "s", minutes, name,
            decimal_text(wrong), distance, decimal_text(wrong)),
        "%d minutes is %s of an hour, not 0.%02d. %d ÷ %s = %s km/h." % (
            minutes, decimal_text(F(minutes, 60)), minutes, distance,
            decimal_text(right), decimal_text(speed)),
        {"task": "time_error", "distance": distance, "hours": hours,
         "minutes": minutes},
        working(
            "There are 60 minutes in an hour, not 100.",
            "%d minutes = %d ÷ 60 = %s hours." % (
                minutes, minutes, decimal_text(F(minutes, 60))),
            "Speed = %d ÷ %s = %s km/h." % (distance, decimal_text(right),
                                            decimal_text(speed)),
        ),
    )


# ---- Stages ---------------------------------------------------------

def unit_prices(rng):
    count, cost, things = variant(rng, UNIT_ONE)
    litre, litres = variant(rng, PETROL)
    packs = variant(rng, PACKS)
    wage, earned = variant(rng, WAGES)
    each = [F(price) / size for size, price in packs]

    return [
        measure("rates.unit_price",
                "%d %s cost %s. Find the cost of one." % (
                    count, things, fmt(cost, "£")),
                "price", "rate", ("£", "p", "items"),
                total=cost, base=count,
                answer_text=pence(F(cost) / count)),
        measure("rates.unit_price",
                "Petrol costs %s per litre. How much do %d litres cost?" % (
                    fmt(litre, "£"), litres),
                "price", "total", ("£", "£", "litres"),
                rate=litre, base=litres),
        question(
            "rates.unit_price",
            "A %d-pack of cola costs %s. A %d-pack costs %s. Find the price "
            "of one can in each pack." % (
                packs[0][0], fmt(packs[0][1], "£"),
                packs[1][0], fmt(packs[1][1], "£")),
            "%s and %s" % (pence(each[0]), pence(each[1])),
            {"task": "unit_each",
             "packs": [[size, str(price)] for size, price in packs]},
            working(*[
                "%s ÷ %d = %s." % (fmt(price, "£"), size, pence(one))
                for (size, price), one in zip(packs, each)
            ]),
        ),
        measure("rates.unit_price",
                "A plumber earns %s per hour. How many hours does she work "
                "to earn %s?" % (fmt(wage, "£"), fmt(earned, "£")),
                "price", "base", ("£", "£", "hours"),
                total=earned, rate=wage),
    ]


def speeds(rng):
    distance, time, later, far = variant(rng, JOURNEYS)
    speed = F(distance, time)
    metres, seconds = variant(rng, RUNNERS)

    return [
        measure("rates.speed",
                "A car travels %d km in %d hours. Find its average speed." % (
                    distance, time),
                "speed", "rate", ("km", "km/h", "hours"),
                total=distance, base=time),
        measure("rates.speed",
                "The car keeps the same average speed of %s km/h for %d "
                "hours. How far does it travel?" % (
                    decimal_text(speed), later),
                "speed", "total", ("km", "km/h", "hours"),
                rate=speed, base=later),
        measure("rates.speed",
                "How long does the car take to travel %d km at %s km/h?" % (
                    far, decimal_text(speed)),
                "speed", "base", ("km", "km/h", "hours"),
                total=far, rate=speed),
        measure("rates.speed",
                "A runner covers %d m in %d seconds. Find the runner's "
                "average speed in metres per second." % (metres, seconds),
                "speed", "rate", ("m", "m/s", "seconds"),
                total=metres, base=seconds),
    ]


def minutes_and_units(rng):
    km, minutes = variant(rng, TRAINS)
    cycle_speed, cycle_minutes = variant(rng, CYCLISTS)

    return [
        measure("rates.speed",
                "A train travels %d km in %d minutes. Find its speed in "
                "km/h." % (km, minutes),
                "speed", "rate", ("km", "km/h", "hours"),
                total=km, base=F(minutes, 60),
                note="%d minutes = %d ÷ 60 = %s hours." % (
                    minutes, minutes, decimal_text(F(minutes, 60)))),
        measure("rates.speed",
                "A cyclist rides at %d km/h for %d minutes. How far does she "
                "ride?" % (cycle_speed, cycle_minutes),
                "speed", "total", ("km", "km/h", "hours"),
                rate=cycle_speed, base=F(cycle_minutes, 60),
                note="%d minutes = %d ÷ 60 = %s hours." % (
                    cycle_minutes, cycle_minutes,
                    decimal_text(F(cycle_minutes, 60)))),
        speed_units("rates.speed_units", variant(rng, KMH), "to_ms"),
        speed_units("rates.speed_units", variant(rng, MS), "to_kmh"),
    ]


def densities(rng):
    mass, volume, other = variant(rng, METALS)
    density = F(mass, volume)
    light, light_mass = variant(rng, LIGHT)
    gold, gold_volume = variant(rng, GOLD)
    gold_mass = F(gold) * gold_volume

    return [
        measure("rates.density",
                "A metal block has a mass of %d g and a volume of %d cm³. "
                "Find its density." % (mass, volume),
                "density", "rate", ("g", "g/cm³", "cm³"),
                total=mass, base=volume),
        measure("rates.density",
                "Another block of the same metal, density %s g/cm³, has a "
                "volume of %d cm³. Find its mass." % (
                    decimal_text(density), other),
                "density", "total", ("g", "g/cm³", "cm³"),
                rate=density, base=other),
        measure("rates.density",
                "A material has a density of %s g/cm³. Find the volume of "
                "%d g of it." % (light, light_mass),
                "density", "base", ("g", "g/cm³", "cm³"),
                total=light_mass, rate=light),
        measure("rates.density",
                "A metal has a density of %s g/cm³. Find the mass of %d cm³ "
                "in kilograms." % (gold, gold_volume),
                "density", "total", ("g", "g/cm³", "cm³"),
                rate=gold, base=gold_volume,
                answer_text="%s kg" % decimal_text(gold_mass / 1000)),
    ]


def pressures(rng):
    force, area, other = variant(rng, FORCES)
    pressure = F(force, area)
    big_force, big_pressure = variant(rng, AREAS)
    weight, width, depth = variant(rng, BOXES)
    face = F(width) * F(depth)

    return [
        measure("rates.pressure",
                "A force of %d N acts on an area of %d m². Find the "
                "pressure." % (force, area),
                "pressure", "rate", ("N", "N/m²", "m²"),
                total=force, base=area),
        measure("rates.pressure",
                "The same pressure, %s N/m², acts on %d m². Find the force."
                % (decimal_text(pressure), other),
                "pressure", "total", ("N", "N/m²", "m²"),
                rate=pressure, base=other),
        measure("rates.pressure",
                "A force of %d N gives a pressure of %d N/m². Find the area."
                % (big_force, big_pressure),
                "pressure", "base", ("N", "N/m²", "m²"),
                total=big_force, rate=big_pressure),
        measure("rates.pressure",
                "A box weighs %d N. It rests on a face %s m by %s m. Find the "
                "pressure on the floor." % (weight, width, depth),
                "pressure", "rate", ("N", "N/m²", "m²"),
                total=weight, base=face,
                note="Area = %s × %s = %s m²." % (
                    width, depth, decimal_text(face))),
    ]


def work_and_flow(rng):
    tank, fill_rate, empty_time = variant(rng, TANKS)
    pages, minutes, later = variant(rng, PRINTERS)
    per_hour, bottles = variant(rng, MACHINES)

    return [
        measure("rates.rate_of_work",
                "A tap fills a %d litre tank at %d litres per minute. How "
                "long does it take to fill?" % (tank, fill_rate),
                "flow", "base", ("litres", "litres per minute", "minutes"),
                total=tank, rate=fill_rate),
        measure("rates.rate_of_work",
                "The full %d litre tank empties in %d minutes. At what rate "
                "does it empty?" % (tank, empty_time),
                "flow", "rate", ("litres", "litres per minute", "minutes"),
                total=tank, base=empty_time),
        measure("rates.rate_of_work",
                "A printer prints %d pages in %d minutes. How many pages "
                "does it print in %d minutes?" % (pages, minutes, later),
                "flow", "total", ("pages", "pages per minute", "minutes"),
                rate=F(pages, minutes), base=later,
                note="Rate = %d ÷ %d = %s pages per minute." % (
                    pages, minutes, decimal_text(F(pages, minutes)))),
        measure("rates.rate_of_work",
                "A machine fills %d bottles an hour. How many minutes does "
                "it take to fill %d bottles?" % (per_hour, bottles),
                "flow", "base", ("bottles", "bottles per minute", "minutes"),
                total=bottles, rate=F(per_hour, 60),
                note="%d bottles an hour is %s bottles a minute." % (
                    per_hour, decimal_text(F(per_hour, 60)))),
    ]


def inverses(rng):
    workers, days, fewer = variant(rng, WALLS)
    crew, crew_days, target = variant(rng, CREWS)
    hours, speed, faster = variant(rng, DRIVES)
    dogs, lasts, more = variant(rng, DOGS)

    return [
        inverse_rate(
            "rates.inverse",
            "%d workers build a wall in %d days. How long would %d workers "
            "take, working at the same rate?" % (workers, days, fewer),
            (workers, days), fewer, "days", "workers", "days"),
        inverse_rate(
            "rates.inverse",
            "%d workers take %d days to build a wall. How many workers are "
            "needed to build it in %d days?" % (crew, crew_days, target),
            (crew, crew_days), target, "workers", "workers", "days"),
        inverse_rate(
            "rates.inverse",
            "A journey takes %d hours at %d km/h. How long does it take at "
            "%d km/h?" % (hours, speed, faster),
            (hours, speed), faster, "hours", "speed", "time"),
        inverse_rate(
            "rates.inverse",
            "A bag of food feeds %d dogs for %d days. Every dog eats the "
            "same amount each day. How long would it feed %d dogs?" % (dogs, lasts, more),
            (dogs, lasts), more, "days", "dogs", "days"),
    ]


def graphs(rng):
    px, py, x = variant(rng, READINGS)
    litres, cost = variant(rng, FUEL)
    slope, shift = variant(rng, EQUATIONS)
    first, second = variant(rng, ORIGINS)

    return [
        graph_read("rates.direct_graph", (px, py), x),
        gradient("rates.direct_graph", litres, cost),
        equation_choice("rates.direct_graph", slope, shift, rng),
        origin_test("rates.direct_graph", first, second),
    ]


def mixed(rng):
    distance, speed = variant(rng, COACHES)
    density, mass = variant(rng, BLOCKS)
    pumps, hours, fewer = variant(rng, PUMPS)
    slip = variant(rng, SLIPS)

    return [
        measure("rates.speed",
                "A coach travels %d km at an average speed of %d km/h. How "
                "long does the journey take?" % (distance, speed),
                "speed", "base", ("km", "km/h", "hours"),
                total=distance, rate=speed),
        measure("rates.density",
                "A block has a density of %s g/cm³ and a mass of %d g. Find "
                "its volume." % (density, mass),
                "density", "base", ("g", "g/cm³", "cm³"),
                total=mass, rate=density),
        inverse_rate(
            "rates.inverse",
            "%d pumps empty a pond in %d hours. How long would %d pumps "
            "take?" % (pumps, hours, fewer),
            (pumps, hours), fewer, "hours", "pumps", "hours"),
        time_error("rates.speed", *slip, variant(rng, NAMES)),
    ]


# ---- Public teaching stages -----------------------------------------

BUILDERS = (
    unit_prices,
    speeds,
    minutes_and_units,
    densities,
    pressures,
    work_and_flow,
    inverses,
    graphs,
    mixed,
)


signature = ladder_kit.signature


def sections(seed):
    yield from ladder_kit.vary(
        "ratio.rates", BUILDERS, ratio_plan.STAGES, seed,
        ratio_plan.expected_form, first_stage=FIRST_STAGE, attempts=50)