"""Rates: the cards, and the two facts pages behind them.

Role: present · Part of: worksheet_studio/teaching_cards

Every number comes from questionbank/proportion_cards.py, and every answer is
worked out from it here. What is not known yet is drawn as a question mark
until the line that finds it. Each picture keeps its units beside its numbers.
The drawings are in rates_kit.py, shape_kit.py and chart_kit.py.
"""
from fractions import Fraction
from math import lcm

from questionbank import proportion_cards as rates

from .card_ink import BLUE, GOLD, GREEN, RED
from .card_kit import Moves, bracket, over, question_page, result
from .chart_kit import Chart, cells, outline, pointer
from .rates_kit import minutes, people, step, tile, twin_lines
from .shape_kit import cuboid

ONE_KM = 100000                      # in centimetres
HOUR = 3600                          # in seconds
DEEP = {GREEN: "38937c", RED: "df925d"}      # what a tap has filled
PALE = "deebe9"


def say(c, y, words, colour=BLUE, size=22, x=300, room=515):
    c.text(x, y, words, size, colour, room, True)


def spaced(number):
    """40 000 and 3600, as the ladders print them."""
    number = int(number)
    return "{:,}".format(number).replace(",", " ") if number > 9999 else str(number)


def pounds(pence):
    return "£%.2f" % (pence / 100)


def grams(amounts):
    return ("%d g" % amounts[0], "%d egg%s" % (amounts[1], "s" * (amounts[1] != 1)),
            "%d ml" % amounts[2])


# ---- One, then many ----------------------------------------------------

def one_minute_back(c):
    (some, litres), many = rates.TAP, rates.LATER
    one = litres // some
    rows = (some, litres, "?"), (1, one, str(one)), (many, one * many, str(one))
    for i, (count, amount, words) in enumerate(rows):
        y = 179 + 166 * i
        say(c, y + 27, "%d minute%s" % (count, "s" * (count > 1)), BLUE, 18, 80, 134)
        say(c, y + 27, "%d litres" % amount, GREEN, 18, 524, 126)
        minutes(c, 300 - 22 * (count - 1), y, count, words)
        if i < 2:
            for x in (78, 524):
                step(c, x, y + 66, y + 150, ("÷ %d" % some, "× %d" % many)[i],
                     42 if x < 300 else 40, 18, 64)
    say(c, 290, "%d ÷ %d = %d" % (litres, some, one), RED, 23)
    say(c, 456, "%d × %d = %d" % (one, many, one * many), RED, 23)
    result(c, "%d litres" % (one * many),
           "%d × %d = %d litres, as expected." % (some, one, litres),
           "Each column shows one minute.")


def scale_recipe_back(c):
    now, then = rates.PEOPLE, rates.MORE_PEOPLE
    for x, many in ((95, now), (331, then)):
        people(c, x + 21, 163, many // 3)
        say(c, 208, "%d people" % many, BLUE, 19, x + 21 + 38.5 * (many // 3 - 1), 150)
    pointer(c, 243, 162, 296, 162)
    Moves(c).row(272, ["%d ÷ %d" % (then, now), "=",
                       over(str(rates.BATCHES.numerator),
                            str(rates.BATCHES.denominator))], 22)
    half = tuple(part // 2 for part in rates.RECIPE)
    whole = tuple(int(part * rates.BATCHES) for part in rates.RECIPE)
    for x, many in ((112, now), (300, then - now), (481, then)):
        say(c, 345, "For %d" % many, BLUE, 20, x, 120)
    for i, row in enumerate(zip(*map(grams, (rates.RECIPE, half, whole)))):
        y = 405 + 77 * i
        for x, words, colour in zip((112, 300, 481), row, (BLUE, RED, GREEN)):
            tile(c, x, y, words, colour, 136, 56, 21)
        say(c, y, "+", BLUE, 21, 206, 40)
        say(c, y, "=", BLUE, 21, 391, 40)
    result(c, "%s     %s     %s" % grams(whole),
           "Flour, eggs and milk all scale together.",
           "One batch, then half a batch more.")


def runs_out_back(c):
    feeds = tuple(map(int, rates.FEEDS))
    least = min(feeds)
    say(c, 143, "One tile for each person, in each row", BLUE, 20)
    for i, (name, need, have, many) in enumerate(zip(
            ("Flour", "Eggs", "Milk"), rates.RECIPE, rates.CUPBOARD, feeds)):
        y = 198 + 136 * i
        say(c, y, "%s     %d ÷ %d × %d" % (name, have, need, rates.PEOPLE), BLUE, 21,
            212, 340)
        say(c, y, "%d people" % many, GREEN, 21, 484, 150)
        for place in range(many):
            c.box(52 + 33 * place, y + 32, 28, 36,
                  "65ad98" if place < least else "dceaf1")
        edge = 52 + 33 * least - 2.5
        for dash in range(4):
            c.line(edge, y + 24 + 15 * dash, edge, y + 32 + 15 * dash, RED, 3)
    say(c, 603, "Only %d columns have all three." % least, RED, 23)
    left = [have - need * least / rates.PEOPLE
            for have, need in zip(rates.CUPBOARD, rates.RECIPE)]
    assert left == [0, 1, 180]
    result(c, "%d people" % least, "One egg and %d ml of milk are left over." % left[2],
           "The flour runs out first.")


def same_multiplier_back(c):
    times = rates.CHANGE // rates.POUNDS
    answer = rates.EUROS * times
    at = twin_lines(c, 262, ("Pounds", "Euros"), (rates.POUNDS, rates.EUROS), times,
                    (1, times))
    for y, words in ((192, 168), (503, 484)):
        pointer(c, at(1), y, at(times) - 3, y)
        say(c, words, "× %d" % times, RED, 18, (at(1) + at(times)) / 2, 60)
    say(c, 553, "%d ÷ %d = %d" % (rates.CHANGE, rates.POUNDS, times), BLUE, 23)
    say(c, 608, "%d × %d = %d" % (rates.EUROS, times, answer), GREEN, 25)
    result(c, "%d euros" % answer, "Three lots of £%d buy three lots of %d euros." % (
        rates.POUNDS, rates.EUROS), "Use the same multiplier on both lines.")


def same_amount_back(c):
    each = [Fraction(pence * 100, many) for many, pence in rates.OATS]
    assert all(price.denominator == 1 for price in each)
    for i, ((many, pence), price) in enumerate(zip(rates.OATS, each)):
        y, lots = 163 + 238 * i, many // 100
        say(c, y, "%s     %d g for %s" % ("AB"[i], many, pounds(pence)), BLUE, 24)
        for place in range(lots):
            tile(c, 300 + 98 * (place - (lots - 1) / 2), y + 72, "100 g", BLUE, 90,
                 56, 20)
        say(c, y + 146, "%dp ÷ %d = %dp per 100 g" % (pence, lots, price), GREEN, 23)
    saved = each[0] - each[1]
    result(c, "Bag B saves %dp per 100 g" % saved,
           "%dp − %dp = %dp" % (*each, saved), "Bag A costs less at the till.")


def complete_group_back(c):
    price, wanted, group = rates.NOTEBOOK, rates.WANTED, rates.GROUP
    say(c, 143, "A     %d for the price of %d" % (group, group - 1), BLUE, 23)
    places = [80 + 84 * i + (20 if i >= group else 0) for i in range(wanted)]
    for i, x in enumerate(places):
        free = i == group - 1
        tile(c, x, 210, "Free" if free else "£%d" % price, RED if free else GREEN, 75)
    parts = (group - 1) * price, (wanted - group) * price
    for cost, low, high in ((parts[0], 0, group - 1), (parts[1], group, wanted - 1)):
        bracket(c, places[low] - 38, places[high] + 38, 252, BLUE, -10)
        say(c, 286, "£%d" % cost, BLUE, 24, (places[low] + places[high]) / 2, 90)
    full = price * wanted
    less = Fraction(full * (100 - rates.OFF), 100)
    say(c, 351, "£%d + £%d = £%d" % (*parts, sum(parts)), GREEN, 25)
    c.line(110, 397, 490, 397, "b9d3c9", 2)
    say(c, 443, "B     %d%% off all six" % rates.OFF, BLUE, 23)
    say(c, 515, "%d × £%d = £%d" % (wanted, price, full), BLUE, 23)
    say(c, 588, "£%d × %.2f = %s" % (full, 1 - rates.OFF / 100,
                                     pounds(less * 100)), GREEN, 25)
    saved = sum(parts) - less
    result(c, "Shop B saves %dp" % (saved * 100), "£%d − %s = %s" % (
        sum(parts), pounds(less * 100), pounds(saved * 100)),
           "Only one group of four gets the offer.")


# ---- Maps --------------------------------------------------------------

def on_the_map(c, y, many):
    """One tile for each centimetre, with the ground inside it."""
    for i in range(many):
        x = 300 + 86 * (i - (many - 1) / 2)
        tile(c, x, y, spaced(rates.SCALE), GREEN, 82, 54, 18)
        say(c, y - 45, "1 cm", BLUE, 17, x, 78)
    bracket(c, 300 - 43 * many, 300 + 43 * many, y + 42, BLUE, -10)


MEANS = "1 cm on the map is %s cm on the ground." % spaced(rates.SCALE)


def map_to_ground_back(c):
    ground = rates.SCALE * rates.ON_MAP
    say(c, 143, MEANS, BLUE, 20)
    say(c, 205, "%d cm on the map" % rates.ON_MAP, BLUE, 24)
    on_the_map(c, 306, rates.ON_MAP)
    say(c, 394, "%d × %s = %s cm" % (rates.ON_MAP, spaced(rates.SCALE),
                                     spaced(ground)), GREEN, 24)
    Moves(c).row(528, [over(spaced(ground), spaced(ONE_KM)), "=",
                       str(ground // ONE_KM)], 26)
    result(c, "%d km on the ground" % (ground // ONE_KM),
           "%d km = %s cm" % (ground // ONE_KM, spaced(ground)),
           "There are %s cm in a kilometre." % spaced(ONE_KM))


def ground_to_map_back(c):
    ground = rates.SCALE * rates.GROUND
    far = "%g" % (ground / ONE_KM)
    say(c, 143, MEANS, BLUE, 20)
    say(c, 208, "%s km × %s = %s cm" % (far, spaced(ONE_KM), spaced(ground)), BLUE, 24)
    Moves(c).row(314, [over(spaced(ground), spaced(rates.SCALE)), "=",
                       str(rates.GROUND)], 25)
    on_the_map(c, 463, rates.GROUND)
    say(c, 555, "%s cm on the ground" % spaced(ground), GREEN, 24)
    result(c, "%d cm on the map" % rates.GROUND, "%d × %s cm = %s km" % (
        rates.GROUND, spaced(rates.SCALE), far),
           "How many lots of %s cm?" % spaced(rates.SCALE))


# ---- Per ---------------------------------------------------------------

def formula(c, name, top, bottom, a, b, y=552):
    Moves(c).row(y, [name, "=", over(top, bottom), "=", over(a, b)], 24)


def per_hour_back(c):
    far, hours = rates.RIDE
    say(c, 152, "%d km in %d hours" % rates.RIDE, BLUE, 25)
    bracket(c, 60, 540, 197, BLUE, 12)
    for i in range(hours):
        x = 300 + 162 * (i - (hours - 1) / 2)
        tile(c, x, 257, "? km", GREEN, 154, 64, 23)
        say(c, 321, "1 hour", BLUE, 21, x, 120)
    say(c, 413, "The same distance in every hour", GREEN, 22)
    formula(c, "Speed", "Distance", "Time", "%d km" % far, "%d h" % hours, 528)
    result(c, "%d km/h" % (far // hours), "%d × %d = %d km" % (
        far // hours, hours, far), "Kilometres per hour")


def whole_hour_back(c):
    metres = rates.PACE * HOUR
    rows = (("1 second", "%d m" % rates.PACE),
            ("%s seconds" % spaced(HOUR), "%s m" % spaced(metres)),
            ("1 hour", "%g km" % (metres / 1000)))
    notes = (("× %s" % spaced(HOUR),) * 2,
             ("÷ %s" % spaced(HOUR), "÷ %s" % spaced(1000)))
    for i, row in enumerate(rows):
        y = 177 + 187 * i
        for x, words, colour in zip((150, 450), row, (BLUE, GREEN)):
            tile(c, x, y, words, colour, 224, 62, 23)
        if i < 2:
            for x, words in zip((150, 450), notes[i]):
                step(c, x - 56, y + 43, y + 143, words, 76, 21, 118)
    result(c, "%g km/h" % (metres / 1000), "%s m in %s seconds is %d m/s." % (
        spaced(metres), spaced(HOUR), rates.PACE), "Same journey, different units.")


def one_cube_back(c):
    mass, volume = rates.BLOCK
    say(c, 152, "%d g spread evenly through %d cm³" % rates.BLOCK, BLUE, 24)
    for i in range(volume):
        cuboid(c, 58 + 79 * i, 293, 55, 55, (17, -16), GREEN, 2)
    bracket(c, 55, 529, 318, BLUE, -10)
    say(c, 362, "Six cubes, each 1 cm³", GREEN, 23)
    formula(c, "Density", "Mass", "Volume", "%d g" % mass, "%d cm³" % volume, 509)
    result(c, "%d g/cm³" % (mass // volume), "%d cubes at %d g each make %d g." % (
        volume, mass // volume, mass), "Grams per cubic centimetre")


def half_area_back(c):
    pushes = [rates.WEIGHT // face for face in rates.FACES]
    for i, (face, push) in enumerate(zip(rates.FACES, pushes)):
        x = 158 + 284 * i
        say(c, 147, "%s     %d cm²" % ("AB"[i], face), BLUE, 23, x, 200)
        say(c, 199, "%d N" % rates.WEIGHT, RED, 24, x, 120)
        for along in (-58, 0, 58):
            pointer(c, x + along, 227, x + along, 281, RED, 3)
        for place in range(face):
            left = x - 85 + 58 * (place % 3)
            top = 291 + 58 * (place // 3)
            c.box(left, top, 54, 54, "cceadf")
            outline(c, left, top, 54, 54, GREEN)
        Moves(c).row(471, [over(str(rates.WEIGHT), str(face)), "=", str(push)], 24, x=x)
    Moves(c).row(588, ["Pressure", "=", over("Force", "Area")], 23)
    result(c, "A   %d N/cm²       B   %d N/cm²" % tuple(pushes),
           "Half the area doubles the pressure.", "Each square is 1 cm².")


# ---- Two taps, and two tanks -------------------------------------------

def double_flow_back(c):
    flow, time = rates.FLOW, rates.MINUTES
    say(c, 143, "One column for each minute. Each tile is %d litres." % flow, GREEN, 20)
    for i, (y, many) in enumerate(((195, time), (452, time // 2))):
        minutes(c, 189, y, many, str(flow), i + 1)
        middle = y + 27 - 29.5 * i
        say(c, middle, "%d L per min" % (flow * (i + 1)), GREEN, 19, 85, 150)
        say(c, middle, "%d min" % many, BLUE, 22, 511, 110)
        left, right = 169, 189 + 44 * (many - 1) + 20
        bracket(c, left, right, y + 71, BLUE, -10)
        say(c, y + 100, "%d minutes" % many, BLUE, 19, (left + right) / 2, 160)
    step(c, 81, 262, 363, "× 2", 41, 20, 62)
    step(c, 509, 262, 363, "÷ 2", 41, 20, 62)
    say(c, 350, "Now two tiles go in every minute.", BLUE, 20, 300, 290)
    say(c, 600, "Both pictures hold %d litres." % rates.TANK, GREEN, 21)
    result(c, "%d minutes" % (time // 2), "%d × %d = %d litres" % (
        time // 2, 2 * flow, rates.TANK), "Double the flow. Halve the time.")


def starts_at_zero_back(c):
    start, rise, last = rates.START, rates.RISE, 6
    g = Chart(c, (95, 190, 507, 500), (0, last), (0, start + rise * last))
    g.grid(range(last + 1), range(0, start + rise * last + 1, 5))
    g.frame()
    g.numbers(range(last + 1), range(5, start + rise * last + 1, 5))
    say(c, 153, "Litres", BLUE, 19, 95, 120)
    say(c, 557, "Minutes", BLUE, 19)
    for first, colour, name in ((0, GREEN, "A"), (start, RED, "B")):
        c.line(g.x(0), g.y(first), g.x(last), g.y(first + rise * last), colour, 4)
        c.circle(g.x(0), g.y(first), 6, colour, colour)
        say(c, g.y(first + rise * last), name, colour, 24, 536, 50)
    say(c, 608, "Both gain %d litres every minute." % rise, BLUE, 22)
    result(c, "Tank A only", "At 0 minutes B already has %d litres." % start,
           "A straight line through (0, 0)")


def two_taps_back(c):
    whole = lcm(*rates.TAPS)
    parts = [whole // hours for hours in rates.TAPS]
    both = sum(parts)
    room = 504 / whole
    rows = [("%s fills it in %d hours" % (name, hours), [colour] * part, colour)
            for name, hours, part, colour in zip("AB", rates.TAPS, parts, (GREEN, RED))]
    rows.append(("Together, in 1 hour", rows[0][1] + rows[1][1], BLUE))
    for i, (words, filled, colour) in enumerate(rows):
        y = 191 + 126 * i
        say(c, y - 38, words, colour, 21, 172, 268)
        say(c, y - 38, "%d of %d" % (len(filled), whole), colour, 21, 478, 145)
        for place in range(whole):
            c.box(48 + room * place, y, room - 3, 48,
                  DEEP[filled[place]] if place < len(filled) else PALE)
    share = Fraction(both, whole)
    Moves(c).row(568, [over("1", str(rates.TAPS[0])), "+", over("1", str(rates.TAPS[1])),
                       "=", over(str(both), str(whole)), "=",
                       over(str(share.numerator), str(share.denominator))], 23)
    assert share.numerator == 1
    result(c, "%d hours" % share.denominator, "%d lots of %d parts fill all %d." % (
        share.denominator, both, whole),
           "Add what goes in during one hour, not the times.")


# ---- Facts pages -------------------------------------------------------

def read_units(c):
    for i, (unit, words, name, top, bottom) in enumerate((
            ("km/h", "kilometres per hour", "Speed", "Distance", "Time"),
            ("g/cm³", "grams per cubic centimetre", "Density", "Mass", "Volume"),
            ("N/cm²", "newtons per square centimetre", "Pressure", "Force", "Area"))):
        y = 165 + 171 * i
        tile(c, 111, y, unit, BLUE, 144, 56, 22)
        say(c, y, words, GREEN, 20, 378, 368)
        Moves(c).row(y + 84, [name, "=", over(top, bottom)], 21)
    result(c, "Per means divide", "km/h tells you to divide kilometres by hours.",
           "The unit after per goes underneath.")


def stays_fixed(c):
    flow, tank = rates.FLOW, rates.TANK
    times = [n for n in (1, 2, 3, rates.MINUTES)]
    widths = [158, 88, 88, 88, 88]
    say(c, 148, "Same tap     %d litres per minute" % flow, GREEN, 23)
    cells(c, 45, 182, [["Minutes", *map(str, times)],
                       ["Litres", *(str(flow * n) for n in times)]], widths, size=20)
    say(c, 324, "Litres ÷ minutes = %d" % flow, GREEN, 24)
    say(c, 398, "Same tank     %d litres" % tank, RED, 23)
    cells(c, 45, 432, [["Litres per min", *(str(flow * n) for n in times)],
                       ["Minutes", *(str(tank // (flow * n)) for n in times)]],
          widths, size=19)
    say(c, 575, "Litres per minute × minutes = %d" % tank, RED, 23)
    result(c, "Divide or multiply?", "Inverse proportion keeps the product fixed.",
           "Direct proportion keeps the ratio fixed.")


# ---- Which goes where --------------------------------------------------

def lines(*given, size=38):
    """The front of a card, from what a question gives."""
    return lambda c: [say(c, 398 + 92 * (i - (len(given) - 1) / 2), words, GOLD,
                          size, room=520) for i, words in enumerate(given)]


def named(*rows):
    """A name, then its amount, in two columns that line up."""
    def draw(c):
        for i, (name, amount) in enumerate(rows):
            y = 398 + 96 * (i - (len(rows) - 1) / 2)
            say(c, y, name, GOLD, 36, 142, 190)
            say(c, y, amount, GOLD, 36, 398, 320)
    return draw


def notebooks_front(c):
    say(c, 290, "Each notebook costs £%d." % rates.NOTEBOOK, GOLD, 36)
    for y, name, offer in (
            (398, "Shop A", "%d for the price of %d" % (rates.GROUP, rates.GROUP - 1)),
            (494, "Shop B", "%d%% off everything" % rates.OFF)):
        say(c, y, name, GOLD, 32, 113, 150)
        say(c, y, offer, GOLD, 32, 390, 330)


def runs_out_front(c):
    listed = lambda amounts: "%d g flour, %d eggs, %d ml milk" % amounts
    for y, words, size in ((250, "%d people need" % rates.PEOPLE, 36),
                           (330, listed(rates.RECIPE), 32), (456, "You have", 36),
                           (536, listed(rates.CUPBOARD), 32)):
        say(c, y, words, GOLD, size, room=520)


PLACE = "Map scale     1 : %s" % spaced(rates.SCALE)
FRONTS = {
    "one_minute": lines("A tap runs at a steady rate.",
                        "It gives %d litres in %d minutes." % rates.TAP[::-1]),
    "scale_recipe": lines("For %d people" % rates.PEOPLE, "%d g flour" % rates.RECIPE[0],
                          "%d eggs" % rates.RECIPE[1], "%d ml milk" % rates.RECIPE[2]),
    "runs_out": runs_out_front,
    "same_multiplier": lines("£%d buys %d euros." % (rates.POUNDS, rates.EUROS),
                             "The rate stays the same."),
    "same_amount": named(*(("Bag " + name, "%d g for %s" % (many, pounds(pence)))
                           for name, (many, pence) in zip("AB", rates.OATS))),
    "complete_group": notebooks_front,
    "map_to_ground": lines(PLACE, "The path is %d cm on the map." % rates.ON_MAP),
    "ground_to_map": lines(PLACE, "The path is %g km long." % (
        rates.SCALE * rates.GROUND / ONE_KM)),
    "per_hour": lines("%d km in %d hours" % rates.RIDE, size=46),
    "whole_hour": lines("A cyclist rides at %d m/s." % rates.PACE),
    "one_cube": named(("Mass", "%d g" % rates.BLOCK[0]),
                      ("Volume", "%d cm³" % rates.BLOCK[1])),
    "half_area": named(("Weight", "%d N" % rates.WEIGHT),
                       *(("Face " + name, "%d cm²" % face)
                         for name, face in zip("AB", rates.FACES))),
    "double_flow": lines("An empty tank holds %d litres." % rates.TANK,
                         "The tap gives %d litres a minute." % rates.FLOW,
                         "We double the flow before filling."),
    "starts_at_zero": lines("Both taps give %d litres a minute." % rates.RISE,
                            "A starts empty.", "B starts with %d litres." % rates.START),
    "two_taps": lines("A fills the tank in %d hours." % rates.TAPS[0],
                      "B fills it in %d hours." % rates.TAPS[1],
                      "Both run at steady rates."),
}
BACKS = {
    "one_minute": ("Find one minute first", one_minute_back),
    "scale_recipe": ("From %d people to %d" % (rates.PEOPLE, rates.MORE_PEOPLE),
                     scale_recipe_back),
    "runs_out": ("Which runs out first?", runs_out_back),
    "same_multiplier": ("Match the amounts", same_multiplier_back),
    "same_amount": ("Compare the same amount", same_amount_back),
    "complete_group": ("What about the last two?", complete_group_back),
    "map_to_ground": ("Start with the map", map_to_ground_back),
    "ground_to_map": ("Start with the real distance", ground_to_map_back),
    "per_hour": ("How far in each hour?", per_hour_back),
    "whole_hour": ("How far in a whole hour?", whole_hour_back),
    "one_cube": ("How much mass in one cube?", one_cube_back),
    "half_area": ("Same force. Half the area.", half_area_back),
    "double_flow": ("The same %d litres" % rates.TANK, double_flow_back),
    "starts_at_zero": ("Where does each line start?", starts_at_zero_back),
    "two_taps": ("What goes in during one hour?", two_taps_back),
}
SECOND = {}
PAGES = {"read_units": read_units, "stays_fixed": stays_fixed}


def front(canvas, card):
    question_page(canvas, card, FRONTS[card.key])
