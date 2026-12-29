"""Percentages and mixed problems, where bars show what each part is a part of.

Role: present · Part of: worksheet_studio/motion · Pure

Use strip.py for the bars. The question behind most of these is the same:
which bar is 100%? So the bar being shared always has its own bracket.
"""
from studio.card_ink import BLUE, FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import Box, Dot, Piece, Stroke
from .strip import (LEFT, WIDE, bar, begin, boxes, brace, cut, drawing, go, inside, joined,
                    lifted, paint, without, write)


# ---- Percentages -------------------------------------------------------
def build(hand):
    clip = begin(hand)
    y = 112
    clip.row = bar("a", 1, y)
    clip.row.update(inside(clip.row, "a", ["£60 is 100%"], size=24))
    clip.pause("The whole bar is £60", 2100)
    cut(clip, "a", 10, "Cut it into 10. Each piece is 10%", 900, ["a_0"])
    clip.row.update(inside(clip.row, "a", ["£6"]*10))
    clip.pause("60 ÷ 10 = 6", 1900, ["a_0"])
    clip.pause("How can we make 35%?", 2300)
    # Three tens come down first.
    for i in range(3):
        clip.row = lifted(clip.row, "a%d" % i, "a_%d" % i)
        x = 160 + 48*i + 24
        go(clip, "10% and 10% and 10%",
           {"a%d" % i: Box(x, 214, 48, 46, MINT), "a_%d" % i: Piece("£6", x, 214, 21, GREEN),
            "p%d" % i: Piece("10%", x, 176, 18, GREEN)}, wait=300, steps=7)
    clip.pause("That is 30%. We need 5% more", 2100)
    old = clip.row["a3"]
    clip.row["half"] = Stroke(old.x, y-29, old.x, y+29, RUST, 3, 0)
    go(clip, "5% is half of 10%", {"half": clip.row["half"]._replace(done=1)}, wait=900, steps=6)
    clip.row = without(clip.row, "a3", "a_3", "half")
    clip.row.update(h0=Box(old.x-12, y, 24, 46, PEACH), h1=Box(old.x+12, y, 24, 46, PAPER),
                    h_0=Piece("£3", old.x-12, y, 15, RUST), h_1=Piece("£3", old.x+12, y, 15))
    clip.pause("Half of £6 is £3", 1900, ["h_0"])
    x = 160+48*3+12
    go(clip, "Bring the 5% down", {"h0": Box(x, 214, 24, 46, PEACH),
                                   "h_0": Piece("£3", x, 214, 15, RUST),
                                   "p3": Piece("5%", x+4, 176, 18, RUST)}, wait=900)
    clip.row.update(write("n1", "= 35%", 214, FOREST, 26, 390))
    clip.pause("10 + 10 + 10 + 5 = 35", 2100, ["n1"])
    clip.row.update(write("answer", "6 + 6 + 6 + 3 = 21", 274, RUST, 28))
    clip.finish("35% of £60 is £21", "Half of 60 is 30, so 21 is about right", ["answer"], y=318)
    return clip


def one_factor(hand):
    clip = begin(hand)
    x, unit = 90, 68
    clip.row = bar("a", 5, 126, "ggggg", x, unit)
    a = boxes(clip.row, "a")
    clip.row.update(brace("old", a[0], "Original, 100%", last=a[4]))
    clip.pause("All of it is 100%", 1900)
    clip.pause("Each block is 100 ÷ 5 = 20%", 2300)
    clip.row.update(inside(clip.row, "a", ["20%"]*5))
    clip.pause("Each block is 100 ÷ 5 = 20%", 1500)
    copy = {"b%d" % i: b._replace(y=206) for i, b in enumerate(a)}
    clip.pause("An increase keeps the original", 1500)
    go(clip, "An increase keeps the original", copy,
       start={"b%d" % i: b for i, b in enumerate(a)}, wait=1300)
    extra = Box(x+unit*5.5, 206, unit, 46, PEACH)
    go(clip, "Then it adds 20% more", {"b5": extra},
       start={"b5": a[0]._replace(y=206)}, wait=1700, steps=12)
    clip.row.update(brace("kept", clip.row["b0"], "100%", False, last=clip.row["b4"]))
    clip.row.update(brace("more", extra, "20%", False, RUST))
    clip.pause("How much is there altogether?", 2300)
    clip.row.update(write("n1", "100% + 20% = 120%", 290, FOREST, 26))
    clip.pause("How much is there altogether?", 1700, ["n1"])
    clip.row.update(write("answer", "× 1.2", 206, RUST, 32, 550))
    clip.finish("120 ÷ 100 = 1.2", "The 1 keeps the original. The 0.2 is the extra", ["answer"],
                y=326)
    return clip


def sale_pair(hand):
    clip = begin(hand)
    x, unit = 130, 84
    clip.row = {**bar("a", 5, 120, "ggggg", x, unit), **bar("b", 5, 223, "ggggg", x, unit),
                **write("na", "× 0.8", 120, FOREST, 27, 72),
                **write("nb", "× 0.2", 223, FOREST, 27, 72)}
    clip.pause("Two sales. Which one takes off more?", 2500)
    for name in "ab":
        clip.row.update(inside(clip.row, name, ["20%"]*5))
    clip.pause("5 equal blocks, so each is 20%", 2100)

    def leave(name, stay, said, paid, off):
        old = boxes(clip.row, name)
        going = [n for i in range(stay, 5) for n in ("%s%d" % (name, i), "%s_%d" % (name, i))]
        clip.row.update(brace("s"+name, old[0], paid, last=old[stay-1]))
        clip.pause(said, 2100, ["n"+name])
        clip.row.update(paint(clip.row, name, "g"*stay + "o"*(5-stay)))
        clip.pause("The rest is taken off", 700)
        down = {n: clip.row[n]._replace(y=clip.row[n].y+38) for n in going}
        clip.glide({**clip.row, **down}, "The rest is taken off", steps=8)
        clip.row.update(write("t"+name, off, old[0].y+(38 if stay == 4 else 77), RUST, 23,
                              x+unit*(3.2 if stay == 4 else 3)))
        clip.pause("100 − %s = %s" % (paid[:2], off[:2]), 1900, ["t"+name])
    leave("a", 4, "0.8 means you pay 80%", "80% paid", "20% off")
    leave("b", 1, "0.2 means you pay 20%", "20% paid", "80% off")
    clip.finish("The number is what you pay, not what comes off", "80 + 20 = 100", ["ta", "tb"],
                y=328)
    return clip


def price_return(hand):
    clip = begin(hand)
    y, x, unit = 132, 90, 84
    clip.row = bar("a", 4, y, "gggg", x, unit)
    a = boxes(clip.row, "a")
    clip.row.update(inside(clip.row, "a", ["£12"]*4))
    clip.row.update(brace("s", a[0], "Start at £48", last=a[3]))
    clip.pause("It starts at £48. That is 100%", 2300, ["s_"])
    extra = Box(x+unit*4.5, y, unit, 46, PEACH)
    clip.row["b0"] = extra._replace(y=y+90)
    clip.row["b_0"] = Piece("£12", extra.x, y+90, 21, RUST)
    clip.pause("60 − 48 = 12", 1500, ["b_0"])
    go(clip, "Up to £60", {"b0": extra, "b_0": Piece("£12", extra.x, y, 21, RUST)}, wait=1300)
    clip.pause("What part of £48 is the £12?", 2300, ["b_0"])
    clip.row.update(write("n1", "1 block for every 4", 200, FOREST, 23, 230))
    clip.pause("What part of £48 is the £12?", 1300)
    clip.row.update(write("up", "12 ÷ 48 = 25% up", 234, GREEN, 26, 230))
    clip.pause("1 ÷ 4 = 0.25", 2100, ["up"])
    clip.row = without(clip.row, "n1")
    keep = without(clip.row, "s*")
    clip.row = {**keep, **brace("s", a[0], "Now start at £60", last=extra)}
    clip.pause("Go back. This time £60 is 100%", 2500, ["s_"])
    clip.pause("The same £12, but now it is 1 in 5", 2300, ["b_0"])
    clip.row.update(write("down", "12 ÷ 60 = 20% down", 270, RUST, 26, 230))
    clip.pause("1 ÷ 5 = 0.2", 1500, ["down"])
    away = {"b0": extra._replace(y=y+90), "b_0": Piece("£12", extra.x, y+90, 21, RUST)}
    go(clip, "Back to £48", away, wait=900)
    clip.finish("The price you start from is always 100%", "Up 25%, then down 20%",
                ["up", "down"], y=316)
    return clip


def reverse(hand):
    clip = begin(hand)
    y = 128
    clip.row = bar("a", 10, y, "g"*10)
    a = boxes(clip.row, "a")
    clip.row.update(brace("all", a[0], "The old price, 100%", last=a[9]))
    clip.pause("The old price, in tenths", 2100)
    gone = {"a%d" % i: a[i]._replace(y=y+70, colour=PEACH) for i in (7, 8, 9)}
    go(clip, "30% came off", {**gone, **write("off", "30% off", y+110, RUST, 22, a[8].x)},
       wait=1700)
    clip.row = {**without(clip.row, "all*"), **brace("now", a[0], "£84 is what's left",
                                                     last=a[6])}
    clip.pause("£84 isn't 100%. What is it?", 2500, ["now_"])
    clip.pause("100 − 30 = 70, so £84 is 70%", 2300, ["now_"])
    start = {"a_%d" % i: clip.row["now_"] for i in range(7)}
    go(clip, "Share £84 between 7 blocks", inside(clip.row, "a", ["£12"]*7, 0, GREEN, 19),
       start=start, wait=1100, hot=list(start))
    clip.row.update(write("n1", "84 ÷ 7 = 12", 200, GREEN, 26, 200))
    clip.pause("So 10% is £12", 1900, ["n1"])
    back = {**without({"a%d" % i: a[i] for i in (7, 8, 9)})}
    clip.row = without(clip.row, "off")
    go(clip, "Put the 30% back", {n: b._replace(colour=PEACH) for n, b in back.items()}, wait=500)
    go(clip, "Those blocks are £12 as well", inside(clip.row, "a", ["£12"]*3, 7, RUST, 19),
       start={"a_%d" % i: clip.row["a_6"] for i in (7, 8, 9)}, wait=1300)
    clip.row = {**without(clip.row, "now*"), **brace("all", a[0], "100%", last=a[9])}
    clip.row.update(write("n2", "10 × 12 = 120", 240, FOREST, 26, 200),
                    **write("answer", "It was £120", 220, RUST, 32, 430))
    clip.finish("Find 10%, then 100%", "30% of 120 is 36  and  120 − 36 = 84", ["answer"], y=296)
    return clip


def change(hand):
    clip = begin(hand)
    x, unit, y = 60, 2.6, 118          # unit is the width of £1

    def block(name, left, size, tint, yy=y):
        return bar(name, [size], yy, tint, x+left*unit, unit)
    clip.row = {**block("a", 0, 100, "g"), **write("t", "£100", y, FOREST, 26, x+100*unit+44)}
    clip.pause("Start with £100", 1700)
    clip.pause("Up 50%, then down 50%. Same again?", 2500)
    cut(clip, "a", 2, "Half of £100 is £50", 700)
    clip.row.update(inside(clip.row, "a", ["£50", "£50"]))
    clip.pause("Half of £100 is £50", 1300, ["a_1"])
    new = Box(x+125*unit, y, 50*unit, 46, PEACH)
    go(clip, "Add another £50", {"b0": new, "b_0": Piece("£50", new.x, y, 21, RUST),
                                 "t": Piece("£150", x+150*unit+44, y, 26, FOREST)},
       start={"b0": clip.row["a1"], "b_0": clip.row["a_1"]}, wait=1500)
    clip.pause("100 + 50 = 150", 1500, ["t"])
    clip.pause("Now take off half. Half of what?", 2500)
    whole = joined({"a0": clip.row["a0"], "a1": new}, "a", 0, 1)
    clip.row = {"a0": whole, "t": clip.row["t"]}
    clip.pause("Half of the £150 we have now", 1900, ["t"])
    cut(clip, "a", 2, "150 ÷ 2 = 75", 700)
    clip.row.update(inside(clip.row, "a", ["£75", "£75"]))
    clip.row["a1"] = clip.row["a1"]._replace(colour=PEACH)
    clip.pause("150 ÷ 2 = 75", 1700, ["a_1"])
    go(clip, "Take £75 away", {"a1": clip.row["a1"]._replace(y=y+76),
                               "a_1": clip.row["a_1"]._replace(y=y+76)}, ["t"], wait=1100)
    clip.row.update(t=Piece("£75 left", x+37*unit, y+48, 25, GREEN),
                    mark=Stroke(x+100*unit, y-34, x+100*unit, y+34, FOREST, 2, 1, 6),
                    m_=Piece("£100", x+100*unit, y-46, 19))
    clip.pause("It doesn't get back to £100", 2300, ["t"])
    clip.row.update(write("n1", "Added £50, took away £75", 244, FOREST, 25),
                    **write("answer", "£25 down", 284, RUST, 30))
    clip.finish("The second half is bigger than the first", "100 + 50 − 75 = 75", ["answer"],
                y=322)
    return clip


def interest(hand):
    clip = begin(hand)
    x, unit, top, low = 40, .56, 112, 244

    def money(name, size, left, y, tint):
        return bar(name, [size], y, tint, x+left*unit, unit)["%s0" % name]
    simple, compound, half = [160], [160], 80
    clip.row = {"a0": money("a", 160, 0, top, "g"), "b0": money("b", 160, 0, low, "g"),
                "a_0": Piece("160", x+80*unit, top, 19), "b_0": Piece("160", x+80*unit, low, 19),
                "na": Piece("Simple", x+38, top-40, 22, GREEN),
                "nb": Piece("Compound", x+50, low-40, 22, RUST),
                "ta": Piece("£160", 555, top, 23, GREEN), "tb": Piece("£160", 555, low, 23, RUST)}
    clip.pause("£160 in each, at 50% a year", 2300)
    clip.pause("Simple adds half of the first £160", 2300, ["a_0"])
    clip.pause("Compound adds half of all that's there", 2300, ["tb"])
    for year in range(1, 5):
        said = "Year %d" % year
        grown = sum(compound)//2
        row = {"a%d" % year: money("a", half, sum(simple), top, "o"),
               "b%d" % year: money("b", grown, sum(compound), low, "o")}
        start = {"a%d" % year: money("a", half, 0, top, "o"),
                 "b%d" % year: money("b", grown, 0, low, "o")}
        clip.row.update(half1=Stroke(x, top+30, x+half*unit, top+30, RUST, 4),
                        half2=Stroke(x, low+30, x+grown*unit, low+30, RUST, 4),
                        h1=Piece("half is %d" % half, x+44, top+48, 18, RUST),
                        h2=Piece("half is %d" % grown, x+max(44, grown*unit/2), low+48, 18, RUST))
        clip.pause(said + ". Half of £160, and half of £%d" % sum(compound), 1700, ["h1", "h2"])
        clip.glide({**clip.row, **row}, said, start=start, steps=8)
        simple.append(half)
        compound.append(grown)
        for n, sizes in (("a", simple), ("b", compound)):
            clip.row["%s_%d" % (n, year)] = Piece("+%d" % sizes[-1],
                                                  *clip.row["%s%d" % (n, year)][:2],
                                                  17, RUST)
            clip.row["t"+n] = clip.row["t"+n]._replace(text="£%d" % sum(sizes))
        clip.pause(said, 1500, ["ta", "tb"])
    clip.row = without(clip.row, "half1", "half2", "h1", "h2")
    clip.row.update(write("answer", "£330 more", 290, RUST, 28))
    clip.finish("Interest earns interest", "160 + 4 × 80 = 480  and  810 − 480 = 330",
                ["answer", "ta", "tb"], y=326)
    return clip


# ---- Mixed problems ----------------------------------------------------
def nested(hand):
    clip = begin(hand)
    y = 128
    clip.row = bar("a", 1, y)
    clip.row.update(inside(clip.row, "a", ["360 pupils"], size=24))
    clip.pause("Start with everyone", 1700)
    cut(clip, "a", 3, "Two thirds play sport", 500, ["a_0"])
    clip.row.update(paint(clip.row, "a", "gg."))
    clip.row.update(inside(clip.row, "a", ["120"]*3))
    clip.pause("360 ÷ 3 = 120", 1900, ["a_0", "a_1"])
    a = boxes(clip.row, "a")
    clip.row.update(brace("sp", a[0], "240 play sport", last=a[1]))
    clip.pause("2 × 120 = 240", 1900, ["sp_"])
    clip.pause("25% of those are in the team. 25% of who?", 2700)
    clip.row = {**without(clip.row, "a1", "a2", "a_0", "a_1", "a_2"),
                "a0": joined(clip.row, "a", 0, 1), "a1": a[2], "a_9": Piece("120", *a[2][:2], 21)}
    clip.pause("Only the 240 who play sport", 2100, ["sp_"])
    cut(clip, "a", [4, 1], "25% is one quarter", 700)
    clip.row.update(paint(clip.row, "a", "oggg."), **inside(clip.row, "a", ["60"]*4))
    clip.pause("240 ÷ 4 = 60", 1900, ["a_0"])
    clip.row.update(brace("team", clip.row["a0"], "the team", False, RUST))
    clip.pause("The team is one of those quarters", 1900, ["team_"])
    clip.row.update(write("answer", "60 pupils", 236, RUST, 32))
    clip.pause("What fraction of the whole school?", 2300)
    cut(clip, "a", [1, 1, 1, 1, 2], "The other third makes 2 more", 1500, ["a_9"])
    clip.row.update(inside(clip.row, "a", ["60"]*2, 4))
    clip.finish("Ask who the 25% is a part of", "360 ÷ 6 = 60", ["answer"], y=290)
    return clip


def no_total(hand):
    clip = begin(hand)
    y, unit = 126, WIDE/7
    clip.row = bar("a", 7, y, "ggggooo")
    a = boxes(clip.row, "a")
    clip.row.update(brace("j", a[0], "4 parts juniors", last=a[3]),
                    **brace("d", a[4], "3 parts adults", colour=RUST, last=a[6]))
    clip.pause("There's no total. What can we do?", 2500)
    clip.row.update(inside(clip.row, "a", ["100"]*7))
    clip.row["j_"] = clip.row["j_"]._replace(text="400 juniors")
    clip.row["d_"] = clip.row["d_"]._replace(text="300 adults")
    clip.pause("Choose an easy one. 100 in each part", 2500)
    low = 206
    one = {"p0": Box(LEFT+unit/2, low, unit, 46, MINT),
           "p_0": Piece("100", LEFT+unit/2, low, 21, GREEN)}
    go(clip, "25% of 400 is 100", one, start={"p0": a[0], "p_0": clip.row["a_0"]}, wait=1900)
    wide = 1.8*unit
    two = Box(LEFT+unit+wide/2, low, wide, 46, PEACH)
    go(clip, "60% of 300 is 180", {"q0": two, "q_0": Piece("180", two.x, low, 21, RUST)},
       start={"q0": Box(LEFT+4*unit+wide/2, y, 1, 1)}, wait=1900, steps=12)
    clip.row.update(brace("s", one["p0"], "280 train on Fridays", False, FOREST, two))
    clip.pause("100 + 180 = 280", 1900, ["s_"])
    clip.pause("What part of all 700 is that?", 2300)
    # Ten equal parts of the whole club, so each is 10%.
    clip.row.update({"e%d" % i: Stroke(LEFT+WIDE*i/10, low-29, LEFT+WIDE*i/10, low+29, FOREST, 2,
                                       1, 5)
                     for i in range(11)})
    clip.pause("Cut the whole 700 into tenths", 1700)
    clip.row.update(write("answer", "280 ÷ 700 = 40%", 290, RUST, 29, 400))
    clip.finish("It reaches 4 tenths of the way",
                "Going halfway between 25% and 60% would be wrong",
                ["answer"], y=326)
    return clip


def seconds(hand):
    clip = begin(hand)
    y = 122
    clip.row = bar("a", [60, 60, 60, 45], y, "gggg")
    clip.row.update(inside(clip.row, "a", ["1 min", "1 min", "1 min", "45 s"]))
    clip.pause("3 minutes and 45 seconds", 2100)
    clip.pause("This isn't 3.45 minutes", 2300)
    clip.row.update(inside(clip.row, "a", ["60 s"]*3+["45 s"]))
    clip.pause("Put all of it into seconds", 1700, ["a_0", "a_1", "a_2"])
    row = clip.row
    whole = joined(row, "a", 0, 3)
    clip.pause("60 + 60 + 60 + 45 = 225", 1900)
    clip.row = {"a0": whole, "a_0": Piece("225 seconds", *whole[:2], 24)}
    clip.pause("60 + 60 + 60 + 45 = 225", 1100)
    cut(clip, "a", 5, "20% is one fifth", 700, ["a_0"])
    clip.row.update(inside(clip.row, "a", ["45"]*5))
    clip.row["a4"] = clip.row["a4"]._replace(colour=PEACH)
    clip.pause("225 ÷ 5 = 45", 1900, ["a_4"])
    go(clip, "20% less, so one fifth goes", {"a4": clip.row["a4"]._replace(y=y+80),
                                             "a_4": clip.row["a_4"]._replace(y=y+80)}, wait=1300)
    clip.row.update(brace("s", clip.row["a0"], "225 − 45 = 180", last=clip.row["a3"]))
    clip.pause("That leaves 180 seconds", 1900, ["s_"])
    left = joined(clip.row, "a", 0, 3)
    keep = without(clip.row, "a0", "a1", "a2", "a3", "a_0", "a_1", "a_2", "a_3")
    clip.row = {"a0": left, **keep}
    clip.row["z"], clip.row["z_"] = clip.row.pop("a4"), clip.row.pop("a_4")
    cut(clip, "a", 3, "How many 60s is that?", 500)
    clip.row.update(inside(clip.row, "a", ["60"]*3))
    clip.pause("180 ÷ 60 = 3", 1900, ["a_0", "a_1", "a_2"])
    clip.row.update(write("answer", "3 minutes", 236, RUST, 34, 250))
    clip.finish("Seconds first, minutes at the end", "180 + 45 = 225", ["answer"], y=300)
    return clip


def split_pay(hand):
    clip = begin(hand)
    low, wide = 180, 34               # A block is one hour wide and as tall as its pay
    clip.row = {"a%d" % i: Box(LEFT+wide*(i+.5), low, wide, 56, MINT) for i in range(12)}
    clip.row.update({"n%d" % i: Piece(str(i+1), LEFT+wide*(i+.5), low+46, 18) for i in range(12)})
    clip.pause("12 hours, one block for each", 1900)
    clip.row.update(inside(clip.row, "a", ["£14"]*12, size=16))
    clip.pause("Every hour pays at least £14", 2300)
    clip.pause("The last 4 pay time and a half", 2100, ["n%d" % i for i in range(8, 12)])
    extra = {"b%d" % i: Box(LEFT+wide*(i+8.5), low-42, wide, 28, PEACH) for i in range(4)}
    extra.update({"b_%d" % i: Piece("£7", LEFT+wide*(i+8.5), low-42, 16, RUST) for i in range(4)})
    go(clip, "So add half again, 14 ÷ 2 = 7", extra, wait=2100)
    clip.row.update(write("p1", "12 × 14 = 168", 262, GREEN, 25, 180))
    clip.pause("All 12 hours at the normal rate", 2100, ["p1"])
    clip.row.update(write("p2", "4 × 7 = 28", 262, RUST, 25, 430))
    clip.pause("Then the 4 extra halves", 2100, ["p2"])
    # Two halves stack into one full block, twice. They make hours 13 and 14.
    pairs = {}
    for i in range(4):
        x, y = LEFT+wide*(12.5+i//2), low+14-28*(i % 2)
        pairs["b%d" % i] = Box(x, y, wide, 28, PEACH)
        pairs["b_%d" % i] = Piece("£7", x, y, 16, RUST)
    go(clip, "4 halves are worth 2 more hours", pairs, wait=2100, steps=12)
    clip.row.update(write("answer", "168 + 28 = £196", 308, RUST, 29, 210))
    clip.finish("Pay every hour once, then add the extra", "14 × 14 = 196", ["answer"], y=306,
                x=460)
    return clip


def whole_only(hand):
    clip = begin(hand)
    # 43 badges wait in two rows, then drop into packs of 8.
    def waiting(i):
        return Dot(66+(i % 22)*22.3, 74+(i//22)*20, GREEN, 15, 15)

    def packed(i):
        pack, k = divmod(i, 8)
        return Dot(72+pack*91+(k % 2)*24-12, 146+(k//2)*22, GREEN if pack < 5 else RUST, 16, 16)
    clip.row = {"d%d" % i: waiting(i) for i in range(43)}
    clip.row.update({"p%d" % i: Box(72+i*91, 179, 60, 100, PAPER) for i in range(5)})
    clip.pause("43 badges, in packs of 8", 2100)
    for pack in range(5):
        row = {"d%d" % i: packed(i) for i in range(pack*8, pack*8+8)}
        clip.glide({**clip.row, **row}, "Fill the packs, 8 at a time", steps=7)
        clip.row["c%d" % pack] = Piece(str(8*(pack+1)), 72+pack*91, 246, 21, GREEN)
        clip.pause("Fill the packs, 8 at a time", 450)
    clip.pause("5 full packs is 40 badges", 1900, ["c4"])
    clip.pause("3 are left over. Do they matter?", 2300)
    clip.row.update(p5=Box(72+5*91, 179, 60, 100, PAPER))
    row = {"d%d" % i: packed(i) for i in range(40, 43)}
    go(clip, "To have enough, they need a pack too", row, wait=2100)
    clip.row.update({"h%d" % k: packed(40+k)._replace(hollow=True) for k in range(3, 8)})
    clip.row.update(write("buy", "Buy 6", 284, RUST, 30, 440),
                    **write("fill", "Fill 5", 284, GREEN, 30, 200))
    clip.pause("To fill packs, 3 isn't enough", 2300, cover=[["fill"]])
    clip.finish("The same sum, but two different questions", "5 × 8 + 3 = 43  and  6 × 8 = 48",
                ["buy"], [["fill"]], y=322)
    return clip


def percentages(example, make, title="Watch the blocks"):
    return drawing(example, make, "PERCENTAGES", title, BLUE)


def problems(example, make, title="Watch the bar"):
    return drawing(example, make, "MIXED PROBLEMS", title, BLUE)


STORIES = {
    "build": percentages(("35% of 60", "35% of £60"), build),
    "one_factor": percentages(("Increase by 20%",), one_factor),
    "sale_pair": percentages(("× 0.8", "× 0.2"), sale_pair),
    "price_return": percentages(("£48 to £60", "£60 to £48"), price_return),
    "reverse": percentages(("30% off … £84",), reverse),
    "change": percentages(("£100. It rises by 50%, then falls by 50%",), change),
    "interest": percentages(("£160 at 50%", "50% a year"), interest),
    "nested": problems(("360 pupils … 2/3 of … 25% of",), nested),
    "no_total": problems(("4 : 3 … 25% of the … 60% of the", "3 : 4 … 60% of the … 25% of the"),
                         no_total),
    "seconds": problems(("3 minutes 45 seconds … 20% less", "20% less … 3 minutes 45 seconds"),
                        seconds),
    "split_pay": problems(("£14 an hour for the first 8 hours … 1 1/2 times … 12 hours",),
                          split_pay, "Watch the hours"),
    "whole_only": problems(("43 … packs of 8", "packs of 8 … 43"), whole_only, "Watch the packs"),
}
