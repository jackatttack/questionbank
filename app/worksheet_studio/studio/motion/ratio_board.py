"""Ratio stories, where the money or the counters are really shared out.

Role: clean · Part of: worksheet_studio/motion · Pure

One coin goes to every pile in a round, and the amount left goes down to match,
so a pupil can check that nothing was made up. The value of one pile is always
found before it is used. Green is Ava and orange is Ben, as on the cards.
"""
from studio.card_ink import BLUE, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Board, Box, Dot, Drawing, Piece, Stroke

# ---- Settings (editable) ---------------------------------------------
TALL = 360
AVA, BEN = 138, 216              # Lines for the two people.
WORK = 300                       # Line for the working.
FIRST, STEP = 146, 66            # Middle of the first pile, and the spacing.
ROUND = 8                        # Samples while one coin goes to every pile.


def pounds(n):
    return "£%d" % n


def share(hand, paid, coin, ask, count, said, working, start=None):
    """Share £120 between the piles in paid, then use one pile for everybody.

    paid holds pile names such as "a0". Each round puts one coin on each.
    """
    clip = Board(hand, TALL)
    piles = {"a%d" % i: (FIRST+STEP*i, AVA) for i in range(3)}
    piles.update({"b%d" % i: (FIRST+STEP*i, BEN) for i in range(5)})
    total, rounds = 120, 120 // (coin*len(paid))
    if rounds*coin*len(paid) != total:
        raise ValueError("Choose a coin that shares out exactly")
    one = rounds*coin

    def ink(name):
        return GREEN if name[0] == "a" else RUST

    def contents(name, coins):
        x, y = piles[name]
        row = {"coin%s%d" % (name, k): Dot(x, y+1-9*k, ink(name), 34, 14, True)
               for k in range(coins)}
        row["worth"+name] = Piece(pounds(coin*coins), x, y+20, 18, ink(name))
        return row

    clip.row = {"ava": Piece("Ava", 62, AVA, 26, GREEN), "ben": Piece("Ben", 62, BEN, 26, RUST)}
    clip.row.update({"box"+n: Box(x, y, 56, 70, MINT if n[0] == "a" else PEACH)
                     for n, (x, y) in piles.items()})
    clip.row["money"] = Piece("£120", 300, 76, 30)
    unpaid = [n for n in piles if n not in paid]
    resting = ["box"+n for n in unpaid]
    clip.pause(ask, 2800)
    if start:
        start(clip, piles)
    clip.row["note"] = Piece(working[0], 300, WORK, 26)
    clip.pause(count, 2500, faint=resting)
    for k in range(1, rounds+1):
        after = dict(clip.row)
        for name in paid:
            after.update(contents(name, k))
        left = total - k*coin*len(paid)
        after["money"] = clip.row["money"]._replace(text=pounds(left) + " left")
        coins = {"coin%s%d" % (n, k-1): clip.row["money"] for n in paid}
        clip.glide(after, said, start=coins, steps=ROUND, faint=resting)
        clip.pause(said, 700, faint=resting)
    clip.pause("How much is one pile worth?", 2500, faint=resting)
    first = paid[0]
    clip.row["note"] = Piece(working[1], 300, WORK, 26)
    others = [k for k in clip.row if k[:3] in ("box", "coi", "wor")
              and k not in contents(first, rounds) and k != "box"+first]
    clip.pause("One pile is worth %s" % pounds(one), 2700, faint=others)
    del clip.row["money"]

    if unpaid:
        # The other piles are copies of the one we found.
        after, source = dict(clip.row), {}
        for name in unpaid:
            made = contents(name, rounds)
            after.update(made)
            source.update({k: clip.row[k.replace(name, first)] for k in made})
        clip.glide(after, "Every pile is worth the same", start=source, steps=12)
        clip.pause("Every pile is worth the same", 2200)
    for person, number, y in (("a", 3, AVA), ("b", 5, BEN)):
        sum_said = "%d × %s = %s" % (number, pounds(one), pounds(number*one))
        copies = {"sum%d" % i: clip.row["worth%s%d" % (person, i)] for i in range(number)}
        after = {**clip.row, "total"+person: Piece(pounds(number*one), 532, y, 32, ink(person))}
        clip.row.update(copies)
        clip.pinch({"total"+person: list(copies)}, after, sum_said, green=["totala"])
        clip.pause(sum_said, 1800, ["totalb"] if person == "b" else [],
                   [["totala"]] if person == "a" else [])
    clip.row["note"] = Piece(working[2], 300, WORK, 26)
    clip.pause("Check it with the question", 4300, ["totalb"], [["totala"]])
    return clip


def share_total(hand):
    return share(hand, ["a%d" % i for i in range(3)] + ["b%d" % i for i in range(5)], 5,
                 "Which piles is the £120 for?", "£120 is for all of the piles", "£5 for every pile",
                 ("3 + 5 = 8 piles", "£120 ÷ 8 = £15", "£45 + £75 = £120"))


def share_one(hand):
    return share(hand, ["a%d" % i for i in range(3)], 10,
                 "Ava gets £120. Which piles is it for?", "£120 is only for Ava's piles", "£10 for each of Ava's piles",
                 ("Ava has 3 piles", "£120 ÷ 3 = £40", "£200 ÷ 5 = £40 for each pile"))


def share_extra(hand):
    def match(clip, piles):
        links = {"link%d" % i: Stroke(piles["a%d" % i][0], AVA+36, piles["b%d" % i][0], BEN-36,
                                      BLUE) for i in range(3)}
        clip.glide({**clip.row, **links}, "Match Ava's piles with Ben's", steps=9)
        clip.pause("Match Ava's piles with Ben's", 2100)
        rest = [k for k in clip.row if k[:3] == "box" and k not in ("boxb3", "boxb4")]
        clip.pause("Ben has 2 extra piles", 2400, faint=rest+list(links))
        for name in links:
            del clip.row[name]
    return share(hand, ["b3", "b4"], 20, "Ben gets £120 more. Which piles is it for?",
                 "The extra piles are worth £120", "£20 for each extra pile",
                 ("5 − 3 = 2 extra piles", "£120 ÷ 2 = £60", "£300 − £180 = £120"), match)


def same_groups(hand):
    """Deal both colours into the same three groups, then read one group."""
    clip = Board(hand, TALL)
    rows = 178, 238, 298
    greens = {"g%d" % i: Dot(210+20*i, 82, GREEN) for i in range(12)}
    oranges = {"o%d" % i: Dot(120+20*i, 120, RUST) for i in range(21)}
    clip.row = {"twelve": Piece("12", 172, 82, 28, GREEN),
                "twentyone": Piece("21", 80, 120, 28, RUST), **greens, **oranges}
    clip.pause("How many identical groups can we make?", 2900)
    clip.pause("3 goes into 12 and into 21", 2300, ["twentyone"], [["twelve"]])
    clip.row.update({"group%d" % j: Box(300, y, 420, 46, MINT) for j, y in enumerate(rows)})
    clip.pause("So make 3 groups", 1700)
    for letter, each, first, said in (("g", 4, 122, "Share the green between 3 groups"),
                                      ("o", 7, 262, "Share the orange between 3 groups")):
        for k in range(each):
            after = dict(clip.row)
            for j, y in enumerate(rows):
                name = "%s%d" % (letter, 3*k+j)
                after[name] = after[name]._replace(x=first+32*k, y=y)
            clip.glide(after, said, steps=4 if letter == "g" else 3)
            clip.add(clip.show(said, clip.row), 200)
        clip.pause(said, 1300)
    clip.pause("Are the groups the same?", 2400)
    rest = [k for k in clip.row if k not in ("group0", "twelve", "twentyone") and not (
        k[0] in "go" and k[1:].isdigit() and int(k[1:]) % 3 == 0)]
    clip.pause("They are, so read just one", 2300, faint=rest)
    line = clip.line({"twelve": "12", "c1": ":", "twentyone": "21", "eq": "=", "four": "4",
                      "c2": ":", "seven": "7"}, 300, 100)
    colours = {"twelve": GREEN, "four": GREEN, "twentyone": RUST, "seven": RUST}
    line = {k: p._replace(colour=colours.get(k, p.colour)) for k, p in line.items()}
    keep = {k: v for k, v in clip.row.items() if k not in line}
    source = {"four": Piece("4", 170, rows[0]), "seven": Piece("7", 358, rows[0])}
    clip.glide({**keep, **line}, "4 green for every 7 orange", start=source, faint=rest,
               steps=12, hot=["seven"], cover=[["four"]])
    clip.pause("4 green for every 7 orange", 2500, ["seven"], [["four"]], rest)
    clip.pause("12 ÷ 3 = 4 and 21 ÷ 3 = 7", 4200, ["seven"], [["four"]])
    return clip


def drawing(example, make, title, quote=""):
    return Drawing(example, make, TALL, quote, "RATIO", title, BLUE)


STORIES = {
    "share_total": drawing(("Share £120 in the ratio 3 : 5.", "Share £120 in the ratio 5 : 3."),
                           share_total, "Watch the piles", "3 : 5 and £120 in total"),
    "share_one": drawing(("ratio 3 : 5. Ava gets £120",), share_one, "Watch Ava's piles",
                         "3 : 5 and Ava gets £120"),
    "share_extra": drawing(("3 : 5 … £120 more",), share_extra, "Watch the extra piles",
                           "3 : 5 and Ben gets £120 more"),
    "same_groups": drawing(("Simplify 12 : 21", "Simplify 21 : 12", "12 green and 21 orange"),
                           same_groups, "Watch the groups"),
}
