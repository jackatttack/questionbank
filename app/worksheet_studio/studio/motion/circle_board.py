"""Circle theorems, where the angle is carried or the point really moves.

Role: clean · Part of: worksheet_studio/motion · Pure

Every circle is drawn to scale. Green is what the question gives and orange is
what gets found. Methods: TEACHING_METHODS.txt.
"""
from math import atan, degrees, radians, sin

from studio.card_ink import BLUE, FOREST, GREEN
from studio.card_kit import MINT, PEACH, RUST
from .board import Bar, Dot, Drawing, Path, Piece
from .figure import (LETTER, Angle, begin, carry, chevron, heading, line, mirrored,
                     mix, note, on, opens, rim, settle, square, tick, wedge)

# ---- Settings (editable) ---------------------------------------------
TALL = 345
O, R = (182, 188), 112          # The usual circle
SLIDE = 22                      # Samples while a point moves round


def ring(centre=O, radius=R):
    return rim("ring", centre, 0, 360, radius)


def letters(centre=O, **places):
    """Each letter just outside its point, looking from the centre."""
    row = {}
    for name, p in places.items():
        x, y = on(p, heading(centre, p), 17) if p != centre else (p[0], p[1]-17)
        row["at"+name] = Piece(name, x, y, LETTER)
    return row


def dot(name, p, colour=FOREST):
    return {name: Dot(*p, colour, 9, 9)}


def fits_twice(clip, angle, first, caption):
    """Two copies of the angle at C fill the angle at O exactly."""
    size = abs(angle.size)
    for i, name in enumerate(("half1", "half2")):
        carry(clip, angle, name, O, first+size*i, caption[i], RUST, 46, wait=900)
    clip.pause(caption[2], 2100)


# ---- Angles on an arc --------------------------------------------------
def centre(hand):
    clip = begin(hand)
    a, b, c = on(O, 188, R), on(O, 352, R), on(O, 90, R)
    clip.row = {**ring(), **letters(A=a, B=b, C=c), **dot("o", O),
                "atO": Piece("O", O[0], O[1]-16, 21),
                **line("ac", a, c), **line("bc", b, c), **line("ao", a, O), **line("bo", b, O)}
    clip.pause("One angle at O, and one at C", 2100)
    clip.glide({**clip.row, **rim("arc", O, 188, 164, R, RUST, 6)}, "They stand on the same arc",
               steps=10)
    clip.pause("They stand on the same arc", 1700)
    whole, small = Angle(a, O, b), Angle(a, c, b)
    opens(clip, whole, "big", "164°", "164° at the centre", GREEN, 40, reach=62)
    opens(clip, small, "small", "", "How big is the angle at C?", RUST, 40, 2300)
    fits_twice(clip,
               small, 188, ("Bring it down to O", "And once more", "Two of them fit exactly"))
    clip.row.update(note("n1", "164° ÷ 2 = 82°", 120, RUST))
    clip.pause("So the angle at C is half", 2100, ["n1"])
    for name in ("half1", "half2"):
        del clip.row[name]

    def make(t):
        p = on(O, 90 + 38*(t*2 if t < .5 else 2-2*t), R)
        return {**line("ac", a, p), **line("bc", b, p), **letters(C=p),
                **Angle(a, p, b).draw("small", "82°", RUST, 40)}
    clip.drive(make, "Move C. It is still 82°", 26)
    return settle(clip, "82°", 176, "Same arc, so the angle at O is twice the one at C",
                  "2 × 82 = 164")


def diameter_turn(hand):
    clip = begin(hand)
    a, b, c = on(O, 180, R), on(O, 0, R), on(O, 44, R)
    clip.row = {**ring(), **letters(A=a, B=b, C=c), **dot("o", O),
                "atO": Piece("O", O[0], O[1]-16, 21),
                **line("ab", a, b), **line("ac", a, c), **line("bc", b, c),
                **Angle(b, a, c).draw("given", "22°", GREEN, 40, reach=62)}
    clip.pause("AB is a diameter", 2100)
    opens(clip, Angle(a, O, b), "flat", "180°", "At O it is a straight line, 180°", GREEN, 40,
          1900, 62)
    right = Angle(a, c, b)
    opens(clip, right, "right", "", "The angle at C is half of that", RUST, 26, 1900)
    fits_twice(clip, right, 180, ("Bring it down to O", "And once more", "Two of them make 180°"))
    for name in ("half1", "half2", "right"):
        del clip.row[name]
    clip.row.update(square("sq", c, a, b), **note("n1", "180° ÷ 2 = 90°", 110, GREEN))
    clip.pause("So the angle at C is 90°", 2300, cover=[["n1"]])
    opens(clip, Angle(c, b, a), "x", "x", "Now use the triangle", RUST, 26, 1500)
    clip.row.update(note("n2", "90° − 22° = 68°", 154, RUST))
    clip.pause("90° is left for the other two", 1900, ["n2"])
    return settle(clip, "x = 68°", 206, "An angle in a semicircle is 90°", "22 + 68 + 90 = 180")


def same_chord(hand):
    clip = begin(hand)
    a, b, c = on(O, 225, R), on(O, 315, R), on(O, 148, R)
    clip.row = {**ring(), **letters(A=a, B=b, C=c), **line("ab", a, b, GREEN, 4),
                **line("ac", a, c), **line("bc", b, c),
                **Angle(a, c, b).draw("given", "45°", GREEN, 34, reach=56)}
    clip.pause("The angle at C stands on the chord AB", 2500)
    clip.pause("What if the corner moves round to D?", 2500)

    def make(t):
        p = on(O, 148-91*t, R)
        return {**line("ad", a, p, RUST), **line("bd", b, p, RUST),
                **{"atD": letters(D=p)["atD"]._replace(colour=RUST)},
                **Angle(a, p, b).draw("x", "45°", RUST, 34, reach=56)}
    clip.drive(make, "Watch the angle as it moves", SLIDE)
    clip.pause("It never changes", 2100)
    clip.row.update(note("n1", "C and D are on the", 118, FOREST, 21),
                    **note("n2", "same side of AB", 144, FOREST, 21))
    clip.pause("Both stand on AB, on the same side", 2300)
    return settle(clip, "x = 45°", 200, "Angles in the same segment are equal")


def across_chord(hand):
    clip = begin(hand)
    a, b, c, d = on(O, 225, R), on(O, 315, R), on(O, 148, R), on(O, 276, R)
    clip.row = {**ring(), **letters(A=a, B=b, C=c, D=d), **line("ab", a, b, GREEN, 4),
                **line("ac", a, c), **line("bc", b, c), **line("ad", a, d), **line("bd", b, d),
                **Angle(a, c, b).draw("given", "45°", GREEN, 34, reach=56)}
    clip.pause("C is on one side of AB", 1900)
    clip.pause("D is on the other side. Are they equal?", 2500, ["atD"])
    big = Angle(b, d, a)
    opens(clip, big, "x", "x", "This one is much bigger", RUST, 26, 1900, 40)
    start = big.first + big.size
    carry(clip, Angle(a, c, b), "copy", d, start, "Bring 45° down beside it", GREEN, 34, wait=900)
    end = on(d, start+45, 70)
    clip.glide({**clip.row, **line("flat", on(d, big.first, 60), end, BLUE, 2.5, 7)},
               "Together they make a straight line", steps=8)
    clip.pause("Together they make a straight line", 2300)
    clip.row.update(note("n1", "180° − 45°", 130, RUST))
    clip.pause("So take 45° away from 180°", 1900, ["n1"])
    clip.row["x_"] = clip.row["x_"]._replace(text="135°", y=clip.row["x_"].y-6)
    return settle(clip, "x = 135°", 184, "Opposite angles add up to 180°", "45 + 135 = 180")


def split_chord(hand):
    clip = begin(hand)
    k = R/29
    m = O[0], O[1]+20*k
    a, b = (O[0]-21*k, m[1]), (O[0]+21*k, m[1])
    clip.row = {**ring(), **dot("o", O), **letters(A=a, B=b),
                "atO": Piece("O", O[0], O[1]-17, LETTER),
                "atM": Piece("M", m[0], m[1]+17, LETTER), **line("ab", a, b), **line("om", O, m),
                **square("sq", m, O, b), "l20": Piece("20", O[0]+17, O[1]+36, 21)}
    clip.pause("OM meets the chord at 90°", 2100)
    clip.glide({**clip.row, **line("oa", O, a, GREEN, 3),
                "l29": Piece("29", O[0]-52, O[1]+22, 21, GREEN)},
               "Draw the radius OA", steps=8)
    clip.pause("Draw the radius OA", 1300)
    half = (O, m, a)

    def make(t):
        return {"fold": Path((O, m, mirrored(a, O, m, t)), RUST, 3, PEACH)}
    clip.row["left"] = Path(half, GREEN, 3, MINT)
    clip.pause("What does the other half look like?", 2100)
    clip.drive(make, "Fold it along OM", 18)
    clip.pause("It matches, so M is halfway", 2300)
    clip.row.update(note("n1", "AM² = 29² − 20²", 104, FOREST, 24))
    clip.pause("Pythagoras in the left half", 2100)
    clip.row.update(note("n2", "AM² = 441", 138, FOREST, 24),
                    **note("n3", "AM = 21", 172, GREEN, 26),
                    l1=Piece("21", mix(a, m, .5)[0], m[1]+16, 20, GREEN),
                    l2=Piece("21", mix(m, b, .5)[0], m[1]+16, 20, RUST))
    clip.pause("21 is only half of the chord", 2300, ["l2"], [["l1"]])
    return settle(clip, "AB = 42 cm", 226, "Double it for the whole chord", "21² + 20² = 29²")


# ---- Tangents ----------------------------------------------------------
def floor(point, half=160):
    """The tangent that touches the circle at its lowest point."""
    u, t = (point[0]-half+10, point[1]), (point[0]+half, point[1])
    return u, t, {**line("ut", u, t), "atU": Piece("U", u[0]-1, u[1]+18, LETTER),
                  "atT": Piece("T", t[0]+1, t[1]+18, LETTER), "atA": Piece("A", point[0],
                                                                           point[1]+18, LETTER)}


def touch(hand):
    clip = begin(hand)
    a, b = on(O, 270, R), on(O, 2, R)
    u, t_, row = floor(a)
    clip.row = {**ring(), **row, **letters(B=b), **dot("o", O),
                "atO": Piece("O", O[0], O[1]-17, LETTER),
                **line("oa", O, a, GREEN, 3), **line("ab", a, b)}
    clip.pause("OA is a radius, and UT is a tangent", 2300)
    opens(clip, Angle(t_, a, O), "whole", "", "They always meet at 90°", GREEN, 58, 1900)
    clip.row.update(note("n1", "90°", 110, GREEN, 32))
    clip.pause("They always meet at 90°", 1500, cover=[["n1"]])
    del clip.row["whole"]
    clip.row.update(square("sq", a, O, u))
    opens(clip, Angle(b, a, O), "given", "44°", "44° is used up", GREEN, 46, 1500, 66)
    opens(clip, Angle(t_, a, b), "x", "x", "x is what is left of the 90°", RUST, 46, 1900, 64)
    clip.row.update(note("n2", "90° − 44° = 46°", 158, RUST))
    clip.pause("x is what is left of the 90°", 1700, ["n2"])
    return settle(clip, "x = 46°", 210, "A radius meets a tangent at 90°", "44 + 46 = 90")


def kite(radius, half):
    """Two tangents from P. Half is the angle OPA."""
    o = (116, 190)
    p = (o[0]+radius/sin(radians(half)), o[1])
    return o, p, on(o, 90-half, radius), on(o, half-90, radius)


def two_tangents(hand):
    clip = begin(hand)
    o, p, a, b = kite(84, 27)
    clip.row = {**ring(o, 84), **dot("o", o), "atO": Piece("O", o[0]-16, o[1], LETTER),
                "atP": Piece("P", p[0]+16, p[1], LETTER), **letters(o, A=a, B=b),
                **line("pa", p, a, GREEN, 3), **line("pb", p, b),
                "l1": Piece("23 cm", mix(a, p, .5)[0]+26, mix(a, p, .5)[1]-15, 21, GREEN)}
    clip.pause("Both lines touch the circle and meet at P", 2300)
    clip.glide({**clip.row, **line("oa", o, a), **line("ob", o, b),
                **line("op", o, p, BLUE, 2.5, 7)},
               "Draw both radii, and join OP", steps=9)
    clip.row.update(square("s1", a, o, p), **square("s2", b, o, p))
    clip.pause("Each radius meets its tangent at 90°", 2300)
    clip.row["top"] = Path((o, a, p), GREEN, 3, MINT)
    clip.pause("Look at the top triangle", 1500)
    clip.drive(lambda t: {"fold": Path((o, mirrored(a, o, p, t), p), RUST, 3, PEACH)},
               "Fold it over OP", 20)
    clip.pause("It lands exactly on the bottom one", 2300)
    clip.row["l2"] = Piece("23 cm", mix(b, p, .5)[0]+26, mix(b, p, .5)[1]+16, 21, RUST)
    return settle(clip, "PB = 23 cm", 100, "Two tangents from a point are equal", "", ["l2"])


def tangent_base(hand):
    clip = begin(hand)
    o, p, a, b = kite(84, 27)
    clip.row = {**ring(o, 84), "atP": Piece("P", p[0]+16, p[1], LETTER), **letters(o, A=a, B=b),
                **line("pa", p, a), **line("pb", p, b), **line("ab", a, b),
                **Angle(a, p, b).draw("given", "54°", GREEN, 40, reach=62)}
    clip.pause("PA and PB are both tangents", 2100)
    clip.row.update(tick("t1", a, p), **tick("t2", b, p))
    clip.pause("So they are the same length", 2100)
    top = Angle(b, a, p)
    opens(clip, top, "x1", "x", "How big is this one?", RUST, 34, 1700)
    middle = mix(a, b, .5)

    def make(t):
        return {"x2": Path(tuple(mirrored(q, middle, p, t) for q in clip.row["x1"].points),
                           RUST, 2, PEACH)}
    clip.drive(make, "Fold it in half. They match", 16)
    clip.pause("Equal sides, so equal angles", 2100)
    clip.row.update(note("n1", "180° − 54° = 126°", 104, FOREST, 24))
    clip.pause("126° is left for the two of them", 2100, ["n1"])
    clip.row.update(note("n2", "126° ÷ 2 = 63°", 142, RUST, 24))
    clip.pause("Share it equally", 1700, ["n2"])
    return settle(clip, "x = 63°", 262, "Two tangents make an isosceles triangle",
                  "63 + 63 + 54 = 180")


def segment_start(clip, size, turn):
    """A tangent at A and a chord AB, with the angle between them marked."""
    a, b = on(O, 270, R), on(O, 270+2*size, R)
    u, t_, row = floor(a)
    clip.row = {**ring(), **row, **letters(B=b), **line("ab", a, b, GREEN, 4)}
    between_ = Angle(t_, a, b)
    clip.row.update(between_.draw("given", "%d°" % size, GREEN, 44, reach=74))
    c = on(O, turn, R)
    return a, b, u, t_, c, between_


def choose_vertex(hand):
    clip = begin(hand)
    a, b, u, t_, c, given = segment_start(clip, 47, 132)
    x = (O[0]-22, O[1]+16)
    clip.row.update({**letters(C=c), **line("ac", a, c), **line("bc", b, c), **dot("x", x),
                     "atX": Piece("X", x[0]-14, x[1]-12, 21), **line("ax", a, x, FOREST, 2),
                     **line("bx", b, x, FOREST, 2)})
    clip.pause("Which one is 47°, the angle at C or at X?", 2700, ["atC", "atX"])
    carry(clip, given, "copy", c, heading(c, a), "Take the 47° up to C", RUST, 36, "47°", 1700)
    clip.pause("It fits, because C is on the circle", 2100)

    def make(t):
        p = on(O, 132 - 60*t, R)
        return {**line("ac", a, p), **line("bc", b, p), **letters(C=p),
                **Angle(a, p, b).draw("copy", "47°", RUST, 36)}
    clip.drive(make, "Anywhere on this arc, it stays 47°", 18)
    clip.pause("Anywhere on this arc, it stays 47°", 1700)
    inside = Angle(a, x, b)
    opens(clip, inside, "inside", "", "X is inside the circle", GREEN, 30, 1700)
    clip.pause("This angle is bigger, and we can't say what", 2500)
    clip.row.update(note("n1", "C is on the circle", 130, FOREST, 21),
                    **note("n2", "X is not", 158, FOREST, 21))
    return settle(clip, "ACB = 47°", 212, "All three corners must be on the circle")


def follow_ab(hand):
    clip = begin(hand)
    a, b, u, t_, c, given = segment_start(clip, 71, 138)
    clip.row.update({**letters(C=c), **line("ac", a, c), **line("bc", b, c)})
    clip.pause("71° is between the tangent and AB", 2500, cover=[["given_"]])
    clip.pause("Which corner is opposite AB?", 2500)
    opens(clip, Angle(a, c, b), "x", "x", "C is opposite AB", RUST, 34, 1500)
    del clip.row["x"], clip.row["x_"]
    carry(clip, given, "copy", c, heading(c, a), "Take 71° to the opposite corner", RUST, 34,
          "71°", 2100)
    clip.row.update(note("n1", "the angle in the", 118, FOREST, 21),
                    **note("n2", "alternate segment", 144, FOREST, 21))
    return settle(clip, "x = 71°", 200, "Alternate segment theorem")


def other_ray(hand):
    clip = begin(hand)
    a, b, u, t_, e, given = segment_start(clip, 66, 338)
    clip.row.update({**letters(E=e), **line("ae", a, e), **line("be", b, e)})
    clip.pause("E is on the same side of AB as T", 2700, ["atE", "atT"])
    clip.pause("So 66° is not the one to use", 2300, cover=[["given_"]])
    other = Angle(b, a, u)
    opens(clip, other, "other", "114°", "Use the angle on the other side", RUST, 36, 1500)
    clip.row.update(note("n1", "180° − 66° = 114°", 118, RUST, 24))
    clip.pause("66° and this one make a straight line", 2300, ["n1"])
    carry(clip, other, "copy", e, heading(e, b), "Take 114° to the opposite corner", RUST, 26,
          "x", 2100, 42)
    clip.row["copy_"] = clip.row["copy_"]._replace(text="114°", x=clip.row["copy_"].x-6)
    return settle(clip, "x = 114°", 176, "Alternate segment theorem", "66 + 114 = 180")


# ---- Two steps ---------------------------------------------------------
def radii_chain(hand):
    clip = begin(hand)
    a, b, c = on(O, 203, R), on(O, 337, R), on(O, 106, R)
    clip.row = {**ring(), **letters(A=a, B=b, C=c), **dot("o", O),
                "atO": Piece("O", O[0], O[1]-17, LETTER),
                **line("ac", a, c), **line("bc", b, c), **line("ab", a, b)}
    small = Angle(a, c, b)
    clip.row.update(small.draw("given", "67°", GREEN, 36))
    clip.pause("We know the angle at C", 1900, cover=[["given_"]])
    clip.glide({**clip.row, **line("oa", O, a, GREEN, 3), **line("ob", O, b, GREEN, 3)},
               "Draw both radii", steps=8)
    fits_twice(clip,
               small, 203, ("Bring 67° down to O", "The angle at O is double the angle at C",
                            "2 × 67° = 134°"))
    for name in ("half1", "half2"):
        del clip.row[name]
    clip.row.update(Angle(a, O, b).draw("big", "134°", GREEN, 24, reach=36),
                    **note("n1", "2 × 67° = 134°", 100, GREEN, 24),
                    **tick("t1", O, a), **tick("t2", O, b))
    clip.pause("OA = OB, because both are radii", 2500)
    clip.row.update(note("n2", "180° − 134° = 46°", 138, FOREST, 24))
    clip.pause("46° is left for two equal angles", 2100, ["n2"])
    x1, x2 = Angle(b, a, O), Angle(O, b, a)
    clip.drive(lambda t: {**x1.draw("x1", "", RUST, 40, t),
                          **x2.draw("x2", "", RUST, 40, t)},
               "Share it equally", 9)
    clip.row.update(note("n3", "46° ÷ 2 = 23°", 176, RUST, 24),
                    x1_=Piece("23°", a[0]+36, a[1]+18, 22, RUST),
                    x2_=Piece("23°", b[0]-36, b[1]+18, 22, RUST))
    clip.pause("Share it equally", 1700, ["n3"])
    return settle(clip, "x = 23°", 228, "Double first. Then use the equal radii",
                  "23 + 23 + 134 = 180")


def two_alternates(hand):
    clip = begin(hand)
    a, b, c = on(O, 270, R), on(O, 4, R), on(O, 176, R)
    u, t_, row = floor(a)
    clip.row = {**ring(), **row, **letters(B=b, C=c), **line("cb", c, b),
                **line("ab", a, b, GREEN, 4),
                **line("ac", a, c), **chevron("p1", c, b, .85), **chevron("p2", u, t_, .75)}
    given = Angle(t_, a, b)
    clip.row.update(given.draw("given", "47°", GREEN, 40, reach=62))
    clip.pause("CB is parallel to the tangent", 2300)
    carry(clip, given, "first", b, 180, "Parallel lines, so it goes to B", GREEN, 40, "47°", 1700,
          62, turn=180)
    clip.row.update(note("n1", "B: alternate angles", 100, GREEN, 20))
    clip.pause("Alternate angles are equal", 1700)
    carry(clip, given, "second", c, heading(c, a), "The tangent sends it to C as well", RUST, 40,
          "47°", 1700, 62)
    clip.row.update(note("n2", "C: alternate segment", 130, RUST, 20))
    clip.pause("Alternate segment theorem", 1700)
    opens(clip, Angle(b, a, c), "x", "x", "Now find the last corner", FOREST, 30, 1500)
    clip.row.update(note("n3", "180° − 47° − 47°", 176, FOREST, 24))
    clip.pause("The triangle adds up to 180°", 1900)
    return settle(clip, "x = 86°", 224, "47° goes to B and to C", "47 + 47 + 86 = 180")


def hidden_diameter(hand):
    clip = begin(hand)
    turn = 2*degrees(atan(9/40))
    a, b, c = on(O, 180, R), on(O, 0, R), on(O, turn, R)
    clip.row = {**ring(), **letters(A=a, B=b, C=c), **dot("o", O),
                "atO": Piece("O", O[0], O[1]+17, LETTER),
                **line("ac", a, c), **line("bc", c, b), "l40": Piece("40", 160, 146, 22),
                "l9": Piece("9", b[0]+13, mix(b, c, .5)[1]+2, 22)}
    clip.pause("Something is missing from this picture", 2300)
    clip.glide({**clip.row, **line("ab", a, b, GREEN, 4)}, "Draw the diameter AB", steps=11)
    clip.pause("What is the angle at C now?", 2500)
    clip.row.update(square("sq", c, a, b))
    clip.pause("90°, because AB is a diameter", 2300)
    clip.row.update(note("n1", "AB² = 40² + 9²", 104, FOREST, 24))
    clip.pause("So we can use Pythagoras", 1900)
    clip.row.update(note("n2", "AB² = 1681", 140, FOREST, 24))
    clip.pause("1600 + 81 = 1681", 1500)
    clip.row.update(note("n3", "AB = 41", 176, GREEN, 26))
    clip.pause("41 is the whole diameter", 1900, cover=[["n3"]])
    clip.drive(lambda t: line("half", O, mix(O, b, t), RUST, 6), "The radius is half of it", 9)
    return settle(clip, "41 ÷ 2 = 20.5", 226, "The radius is 20.5 cm", "1600 + 81 = 1681")


# ---- Sectors -----------------------------------------------------------
def sector(hand):
    clip = begin(hand)
    c, r = (165, 190), 116
    clip.row = {**rim("ring", c, 0, 360, r), **wedge("slice", c, 36, 108, GREEN, r),
                "deg": Piece("108°", c[0], c[1]-48, 24, GREEN), "ten": Piece("10 cm", c[0]+76,
                                                                             c[1]-28, 19)}
    clip.pause("How much of the circle is this?", 2300)
    cuts = {}
    for i in range(10):
        cuts.update(line("cut%d" % i, c, on(c, 36*i, r), FOREST, 1.5))
    clip.glide({**clip.row, **cuts}, "36° goes into 108° and into 360°", steps=9)
    clip.pause("10 equal slices, and we have 3", 2500)
    x = 440
    clip.row.update(ft=Piece("108", x, 82, 27), fl=Bar(x, 106, 26), fb=Piece("360", x, 131, 27),
                    e=Piece("=", x+46, 106, 27), gt=Piece("3", x+84, 82, 27, RUST), gl=Bar(x+84,
                                                                                           106, 18),
                    gb=Piece("10", x+84, 131, 27, RUST))
    clip.pause("So it is three tenths", 2100, ["gt", "gb"])
    clip.pause("Take three tenths of the area", 1700, cover=[["deg"]])
    clip.row.update(note("n1", "100π × 3/10", 176, GREEN, 25),
                    **note("n2", "= 30π cm²", 211, GREEN, 27))
    clip.pause("Take three tenths of the area", 2100, cover=[["n2"]])
    clip.drive(lambda t: rim("arc", c, 144, -108*max(t, .02), r, RUST, 7),
               "And three tenths of the edge", 14)
    clip.row.update(note("n3", "20π × 3/10", 256, RUST, 25),
                    **note("n4", "= 6π cm", 291, RUST, 27))
    clip.finish("The same fraction works for both", "", ["n4"], [["n2"]])
    return clip


def arc_backwards(hand):
    clip = begin(hand)
    c, r = (138, 180), 96
    clip.row = {**rim("ring", c, 0, 360, r, FOREST, 1.5), **wedge("slice", c, 50, 80, GREEN, r),
                **rim("arc", c, 130, -80, r, RUST, 6), "x": Piece("x", c[0], c[1]-36, 25),
                "len": Piece("4π", c[0], c[1]-r-16, 23, RUST), "nine": Piece("9 cm", c[0]+54,
                                                                             c[1]-22, 18)}
    clip.pause("The arc is 4π. How far round is that?", 2500)
    clip.row["full"] = Piece("all the way round: 18π", c[0], 306, 20)
    clip.pause("2 × π × 9 = 18π for the whole circle", 2300, ["full"])
    keep, y, eq = dict(clip.row), 116, 470

    def row(after):
        return {**keep, **after}
    f = {"t": Piece("x", 344, y-23, 28), "l": Bar(344, y, 25), "b": Piece("360", 344, y+25, 28),
         "k": Piece("× 18π", 414, y, 28), "eq": Piece("=", eq, y, 28), "r": Piece("4π", 510, y,
                                                                                  28)}
    clip.glide(row(f), "x out of 360, of the 18π", steps=6)
    clip.pause("x out of 360, of the 18π", 2300, ["t"])
    f2 = {**f, "k": Piece("× 18", 410, y, 28), "r": Piece("4", 502, y, 28)}
    clip.glide(row(f2), "π is on both sides, so cancel it", steps=6)
    clip.pause("π is on both sides, so cancel it", 1700, ["k", "r"])
    f3 = {"t": Piece("x", 360, y, 30), "k": Piece("× 18", 408, y, 30), "eq": Piece("=", eq, y, 30),
          "r": Piece("4 ×", 508, y, 30), "b": Piece("360", 562, y, 30)}
    clip.step("Move 360 over. It multiplies", row(f3), {"b": -44}, ["b"], before=1100, wait=1100,
              steps=12)
    f4 = {"t": Piece("x", 390, y, 30), "eq": Piece("=", 424, y, 30),
          "r": Piece("4 ×", 470, y-25, 30),
          "b": Piece("360", 524, y-25, 30), "l2": Bar(494, y, 58), "k": Piece("18", 494, y+27, 30)}
    clip.row["k"] = clip.row["k"]._replace(text="18")
    clip.step("Move 18 over as a division", row(f4), {"k": -46}, ["k"], before=900, wait=1100,
              steps=12)
    done = {"t": Piece("x", 420, y, 34), "eq": Piece("=", 456, y, 34),
            "ans": Piece("80°", 506, y, 34)}
    clip.pinch({"ans": ["r", "b", "l2", "k"]}, row(done), "1440 ÷ 18 = 80")
    clip.pause("1440 ÷ 18 = 80", 1500, ["ans"])
    clip.row["x"] = Piece("80°", c[0], c[1]-40, 24, RUST)
    clip.row.update(note("n9", "80 ÷ 360 × 18 = 4", 196, GREEN, 21))
    clip.finish("The angle is 80°", "", ["ans", "x"])
    return clip


def segment(hand):
    clip = begin(hand)
    c, r = (150, 316), 250
    first, size = 75, 30
    a, b = on(c, 105, r), on(c, 75, r)
    tri = {"tri": Path((c, a, b), GREEN, 3, MINT)}
    clip.row = {**wedge("sector", c, first, size, RUST, r), "deg": Piece("30°", c[0], c[1]-62, 22),
                "l1": Piece("12", a[0]+6, 210, 22), "l2": Piece("12", b[0]-4, 210, 22)}
    clip.pause("Start with the whole sector", 2100)
    clip.row.update(note("n1", "30/360 × π × 12²", 92, RUST, 23),
                    **note("n2", "sector = 12π", 122, RUST, 27))
    clip.pause("30° is one twelfth of the circle", 2300, ["n2"])
    clip.glide({**clip.row, **line("chord", a, b, GREEN, 3)}, "The chord cuts off a triangle",
               steps=7)
    clip.row.update(tri)
    clip.pause("The chord cuts off a triangle", 1700)
    clip.row.update(note("n3", "1/2 × 12 × 12 × sin 30°", 172, GREEN, 20),
                    **note("n4", "triangle = 36", 200, GREEN, 27))
    clip.pause("Half of a × b × sin C", 2300, cover=[["n4"]])
    clip.row["strip"] = Path((a, *(on(c, 105-30*i/8, r) for i in range(1, 8)), b), RUST, 3, PEACH)
    del clip.row["sector"], clip.row["chord"]
    keep = {k: v for k, v in clip.row.items() if k not in ("l1", "l2", "deg")}
    clip.row = keep

    clip.pause("Take the triangle away", 1300)
    clip.drive(lambda t: {"tri": Path((c, mix(a, c, t*.5), mix(b, c, t*.5)), GREEN, 3, MINT)},
               "Take the triangle away", 9)
    clip.glide({k: v for k, v in clip.row.items() if k != "tri"}, "Only the thin strip is left",
               steps=7)
    clip.pause("Only the thin strip is left", 1900)
    return settle(clip, "(12π − 36) cm²", 256, "Segment = sector − triangle")


def drawing(example, make, heading_, title):
    example = example if isinstance(example, tuple) else (example,)
    return Drawing(example, make, TALL, "", heading_, title, BLUE)


THEOREMS, AREAS = "CIRCLE THEOREMS", "CIRCLES AND SECTORS"
STORIES = {
    "centre": drawing(("angle AOB is 164°", "angle ACB is 82°"), centre, THEOREMS,
                      "One arc, two angles"),
    "diameter_turn": drawing("diameter … angle CAB is 22°", diameter_turn, THEOREMS,
                             "Half of a straight line"),
    "same_chord": drawing("same segment … angle ACB is 45°", same_chord, THEOREMS,
                          "Watch it move round"),
    "across_chord": drawing("opposite sides … angle ACB is 45°", across_chord, THEOREMS,
                            "Across the chord"),
    "split_chord": drawing("radius is 29 cm … 20 cm from the centre", split_chord, THEOREMS,
                           "Fold the triangle"),
    "touch": drawing("angle OAB is 44°", touch, THEOREMS, "Find the right angle"),
    "two_tangents": drawing("PA = 23 cm. Find the length of PB", two_tangents, THEOREMS,
                            "Fold the triangle"),
    "tangent_base": drawing("angle APB is 54°", tangent_base, THEOREMS,
                            "Equal lengths, equal angles"),
    "choose_vertex": drawing("Which angle must be 47°, ACB or AXB", choose_vertex, THEOREMS,
                             "On the circle?"),
    "follow_ab": drawing("angle TAB is 71°. Find angle ACB", follow_ab, THEOREMS,
                         "Carry the angle"),
    "other_ray": drawing("angle TAB = 66°. Find angle AEB", other_ray, THEOREMS,
                         "Change to the other side"),
    "radii_chain": drawing("angle ACB is 67°. Find angle OAB", radii_chain, THEOREMS,
                           "Double, then equal radii"),
    "two_alternates": drawing("parallel … angle TAB is 47°", two_alternates, THEOREMS,
                              "One angle, two places"),
    "hidden_diameter": drawing(("AC = 40 cm and BC = 9 cm", "AC = 9 cm and BC = 40 cm"),
                               hidden_diameter,
                               THEOREMS, "Draw the diameter"),
    "sector": drawing(("radius of 10 cm and an arc of 6π cm",
                       "radius of 10 cm and an area of 30π cm²",
                       "angle of 108° and an arc of 6π cm", "angle of 108° and an area of 30π cm²"), sector,
                      AREAS, "How much of the circle?"),
    "arc_backwards": drawing("radius of 9 cm and an arc of 4π cm", arc_backwards, AREAS,
                             "Watch the moves"),
    "segment": drawing(("angle of 30° and a radius of 12 cm",
                        "radius of 12 cm and an angle of 30°"), segment,
                       AREAS, "Take the triangle away"),
}
