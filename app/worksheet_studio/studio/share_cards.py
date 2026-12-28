"""Mixed number skills cards: a share of a share, packs, time, pay, no total.

Role: present · Part of: worksheet_studio/teaching_cards
"""
from questionbank import fraction_cards as numbers

from .bar_kit import GREY, LEFT, WIDE, bar, drop, span, told
from .card_ink import BLUE, GREEN, INK, RED
from .card_kit import RULE, arrow, result
from .power_kit import tile


def say(c, y, words, size=24, colour=RED, x=300, room=520):
    c.text(x, y, words, size, colour, room, True)


def nested(c):
    pupils, share, percent = numbers.TEAM
    third = pupils // 3
    sport = int(pupils * share)
    team = sport * percent // 100
    assert team * 100 == sport * percent
    ends = bar(c, 204, [GREEN] * 2 + [GREY], [third] * 3, size=25)
    span(c, ends[0], ends[-1], 204, "%d pupils" % pupils)
    span(c, ends[0], ends[2], 278, "%d play sport" % sport, GREEN, True)
    change = ends[2]
    say(c, 366, "25%% is of the %d, not of the %d." % (sport, pupils), 22, INK)
    drop(c, LEFT, 384, 428)
    drop(c, change, 384, 428)
    ends = bar(c, 428, [RED] + [GREEN] * 3, [team] * 4, wide=change - LEFT, size=25)
    bar(c, 428, [GREY], [third], x=change, wide=LEFT + WIDE - change, size=25)
    span(c, ends[0], ends[1], 502, "the team", RED, True)
    say(c, 590, "%d ÷ 4 = %d" % (sport, team), 27)
    result(c, "%d pupils" % team, "1/4 of 2/3 is 1/6, and %d ÷ 6 = %d" % (
        pupils, pupils // 6), "Who is the 25% a share of?")


def whole_only(c):
    need, pack = numbers.BADGES
    full, over = divmod(need, pack)
    wide, step = 66, 84
    for j in range(full + 1):
        x, colour = 57 + step * j, GREEN if j < full else RED
        for i in range(pack):
            there = j < full or i < over
            c.circle(x + 18 + 30 * (i % 2), 206 + 37 * (i // 2), 11,
                     colour if there else GREY, colour if there else None, 2)
        for a, b in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)),
                     ((0, 1), (0, 0))):
            c.line(x + wide * a[0], 182 + 160 * a[1], x + wide * b[0],
                   182 + 160 * b[1], BLUE, 2)
    span(c, 57, 57 + step * full - step + wide, 342, "%d full packs" % full, GREEN,
         True)
    span(c, 57 + step * full, 57 + step * full + wide, 342, "%d more" % over, RED,
         True, room=90)
    say(c, 436, "%d ÷ %d = %d remainder %d" % (need, pack, full, over), 25, BLUE)
    c.line(52, 474, 548, 474, RULE, 2)
    for y, words, colour in (
            (512, "To buy enough, round up. The last %d need a pack." % over, RED),
            (558, "To fill packs, round down. %d is not a full pack." % over,
             GREEN)):
        say(c, y, words, 20, colour)
    c.text(300, 608, "%d packs is only %d badges." % (full, full * pack), 20, INK)
    result(c, "Buy %d.   Fill %d." % (full + 1, full),
           "%d packs is %d badges, so there are %d spare." % (
               full + 1, (full + 1) * pack, (full + 1) * pack - need),
           "The same sum, but two different questions")


def seconds(c):
    minutes, extra, percent = numbers.RUN
    whole = 60 * minutes + extra
    part = whole // 5
    new = whole - part
    assert percent == 20 and part * 5 == whole and new % 60 == 0
    ends = bar(c, 194, [GREEN] * (whole // 15), high=62)
    for i in range(minutes + 1):
        c.line(ends[4 * i], 188, ends[4 * i], 262, BLUE, 4.4)
    for i in range(minutes):
        span(c, ends[4 * i], ends[4 * i + 4], 256, "60", GREEN, True, room=60)
    span(c, ends[4 * minutes], ends[-1], 256, str(extra), GREEN, True, room=60)
    c.text(300, 158, "3 minutes 45 seconds", 21, INK)
    say(c, 340, "60 + 60 + 60 + 45 = %d seconds" % whole, 24, BLUE)
    say(c, 390, "20% is one fifth:  " + "%d ÷ 5 = %d" % (whole, part), 23)
    ends = bar(c, 428, [GREEN] * 4 + [RED], [part] * 5, high=66, size=25)
    span(c, ends[0], ends[4], 494, "the next run", GREEN, True)
    span(c, ends[4], ends[5], 494, "20% less", RED, True)
    say(c, 584, "%d − %d = %d seconds" % (whole, part, new), 26, GREEN)
    result(c, "%d minutes" % (new // 60), "%d seconds ÷ 60 = %d minutes" % (
        new, new // 60), "Put all of the time into seconds first.")


def split_pay(c):
    rate, normal, worked = numbers.PAY
    extra = worked - normal
    more = rate * 3 // 2
    ends = bar(c, 204, [GREEN] * normal + [RED] * extra, range(1, worked + 1),
               high=70, size=19)
    span(c, ends[0], ends[normal], 204, "normal pay", GREEN)
    span(c, ends[normal], ends[-1], 204, "time and a half", RED)
    say(c, 318, "Every hour pays £%d." % rate, 22, GREEN)
    say(c, 358, "The last %d also pay half again, £%d." % (extra, rate // 2), 22)
    for x, many, pay, colour in ((168, worked, rate, GREEN),
                                 (432, extra, rate // 2, RED)):
        tile(c, x, 442, "%d × £%d" % (many, pay), colour, 204, 74, 29)
        arrow(c, x, 490, x, 532, colour)
        say(c, 568, "£%d" % (many * pay), 31, colour, x, 200)
    c.text(300, 568, "+", 29, INK, bold=True)
    total = worked * rate + extra * rate // 2
    result(c, "£%d" % total, "%d × £%d + %d × £%d = £%d" % (
        normal, rate, extra, more, total), "Time and a half is £%d + £%d." % (
        rate, rate // 2))
    assert normal * rate + extra * more == total


def no_total(c):
    parts, percents = numbers.CLUB
    each = 100
    groups = [part * each for part in parts]
    trains = [group * percent // 100 for group, percent in zip(groups, percents)]
    c.text(300, 146, "No total is given, so choose an easy one.", 20, INK, 500)
    ends = bar(c, 222, [GREEN] * parts[0] + [RED] * parts[1], [each] * sum(parts),
               high=70, size=20)
    middles = []
    for start, end, group, name, colour in (
            (0, parts[0], groups[0], "juniors", GREEN),
            (parts[0], sum(parts), groups[1], "adults", RED)):
        span(c, ends[start], ends[end], 222, "%d %s" % (group, name), colour)
        middles.append((ends[start] + ends[end]) / 2)
    for x, group, percent, there, colour in zip(
            middles, groups, percents, trains, (GREEN, RED)):
        say(c, 336, "%d%% of %d" % (percent, group), 23, colour, x, 200)
        arrow(c, x, 360, x, 408, colour)
        say(c, 446, there, 33, colour, x, 120)
    c.text(sum(middles) / 2, 446, "+", 29, INK, bold=True)
    total, club = sum(trains), sum(groups)
    say(c, 508, "%d out of %d train on Fridays." % (total, club), 23, BLUE)
    say(c, 566, "%d ÷ %d = %s" % (total, club, total / club), 26, BLUE)
    c.text(300, 612, "Halfway between 25% and 60% is 42.5%, which is wrong.", 18,
           INK, 520)
    result(c, "%d%%" % (100 * total // club),
           "Any total in the ratio 4 : 3 gives the same percentage.",
           "Choose 100 people for each part of the ratio.")


FRONTS = {
    "nested": told("A school has 360 pupils.", "Two thirds of them play sport.",
                   "25% of those play for the school."),
    "whole_only": told("Badges come in packs of 8.", "A club needs 43 badges."),
    "seconds": told("A run takes 3 minutes 45 seconds.",
                    "My next run takes 20% less time."),
    "split_pay": told("I work for 12 hours.", "The first 8 hours pay £14 an hour.",
                      "The rest pay time and a half."),
    "no_total": told("Juniors : adults = 4 : 3", "25% of the juniors and",
                     "60% of the adults train on Fridays."),
}
BACKS = {
    "nested": ("Who is the 25% of?", nested),
    "whole_only": ("Round up or round down?", whole_only),
    "seconds": ("All of it in seconds", seconds),
    "split_pay": ("All 12 hours, then the extra", split_pay),
    "no_total": ("Choose your own total", no_total),
}
SECOND = {}
