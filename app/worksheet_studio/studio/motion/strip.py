"""Bars that can be cut into equal pieces, picked up and counted.

Role: present · Part of: worksheet_studio/motion · Pure

A bar is a set of boxes called name0, name1 and so on, from left to right.
Every width comes from the sizes it is given, so a picture stays to scale
however often it is cut. Green is what we have, orange is what changes.
"""
from studio.card_ink import FOREST, GREEN, PAPER
from studio.card_kit import MINT, PEACH, RUST
from .board import Bar, Board, Box, Drawing, Piece, Stroke

# ---- Settings (editable) ---------------------------------------------
LEFT, WIDE = 60, 480    # A bar across the whole board
HIGH = 46               # Height of a bar
TEXT = 21               # Numbers inside a bar, and names beside it
NUMBER = 30             # The figures of a fraction
CUT = 7                 # Samples while the cuts are drawn
STEPS = 10              # Samples for one journey
TINTS = {"g": MINT, "o": PEACH, ".": PAPER}


def begin(hand, height=345):
    return Board(hand, height)


def bar(name, sizes, y, tints="", x=LEFT, unit=0, high=HIGH):
    """Boxes side by side. sizes is how many equal parts wide each one is."""
    sizes = [1]*sizes if isinstance(sizes, int) else sizes
    unit = unit or WIDE/sum(sizes)
    row = {}
    for i, size in enumerate(sizes):
        row["%s%d" % (name, i)] = Box(x + size*unit/2, y, size*unit, high,
                                      TINTS[tints[i] if i < len(tints) else "."])
        x += size*unit
    return row


def boxes(row, name):
    """The boxes of one bar, in order."""
    count = 0
    while "%s%d" % (name, count) in row:
        count += 1
    return [row["%s%d" % (name, i)] for i in range(count)]


def paint(row, name, tints):
    """The same bar in new colours."""
    return {"%s%d" % (name, i): box._replace(colour=TINTS[tint])
            for i, (box, tint) in enumerate(zip(boxes(row, name), tints))}


def cut(clip, name, into, caption, wait=1700, gone=()):
    """Cut every box into equal pieces, and leave the outside of the bar alone.

    into is one number for all of them, or a list with one for each box. A
    tuple in that list gives the sizes of pieces that are not all equal.
    """
    old = boxes(clip.row, name)
    into = [into]*len(old) if isinstance(into, int) else into
    marks, new = {}, []
    for i, (box, parts) in enumerate(zip(old, into)):
        parts = [1]*parts if isinstance(parts, int) else parts
        edge = box.x - box.wide/2
        for j, part in enumerate(parts):
            wide = box.wide*part/sum(parts)
            if j:
                marks["cut%d.%d" % (i, j)] = Stroke(edge, box.y-box.high/2-6, edge,
                                                    box.y+box.high/2+6, RUST, 3)
            new.append(box._replace(x=edge+wide/2, wide=wide))
            edge += wide
    keep = {k: v for k, v in clip.row.items() if k not in gone}
    clip.glide({**keep, **marks}, caption, steps=CUT)
    names = {"%s%d" % (name, i) for i in range(len(old))}
    clip.row = {**{"%s%d" % (name, i): box for i, box in enumerate(new)},
                **{k: v for k, v in keep.items() if k not in names}}
    clip.pause(caption, wait)


def joined(row, name, first, last):
    """One box that covers several neighbours."""
    a, b = (row["%s%d" % (name, i)] for i in (first, last))
    left, right = a.x-a.wide/2, b.x+b.wide/2
    return a._replace(x=(left+right)/2, wide=right-left)


def inside(row, name, texts, first=0, colour=FOREST, size=TEXT):
    """Write in the boxes of a bar, starting from one of them."""
    return {"%s_%d" % (name, i): Piece(text, *row["%s%d" % (name, i)][:2], size, colour)
            for i, text in enumerate(texts, first)}


def brace(name, box, text, up=True, colour=GREEN, last=None, size=TEXT):
    """A bracket along a box, or from one box to another, with its name outside."""
    last = last or box
    left, right, way = box.x-box.wide/2+2, last.x+last.wide/2-2, -1 if up else 1
    near = box.y + way*(box.high/2+6)
    far = near + way*7
    return {name+"1": Stroke(left, far, left, near, colour),
            name+"2": Stroke(left, far, right, far, colour),
            name+"3": Stroke(right, far, right, near, colour),
            name+"_": Piece(text, (left+right)/2, far+way*17, size, colour)}


def without(row, *names):
    """A row with some pieces taken out. A star at the end means all that start so."""
    starts = tuple(n[:-1] for n in names if n.endswith("*"))
    return {k: v for k, v in row.items()
            if k not in names and not (starts and k.startswith(starts))}


def lifted(row, *names):
    """The same row with some boxes in front of all the others."""
    return {**without(row, *names), **{n: row[n] for n in names}}


def stack(name, top, bottom, x, y, colour=FOREST, size=NUMBER):
    """One fraction, as pieces that can each be changed or moved."""
    reach = size*.85
    return {name+"t": Piece(top, x, y-reach, size, colour), name+"l": Bar(x, y, size*.75),
            name+"b": Piece(bottom, x, y+reach, size, colour)}


def mixed(name, whole, top, bottom, x, y, colour=FOREST, size=NUMBER):
    """A mixed number. x is the middle of its fraction."""
    return {name+"w": Piece(whole, x-size*1.35, y, size+6, colour),
            **stack(name, top, bottom, x, y, colour, size)}


def sign(name, text, x, y, size=NUMBER):
    return {name: Piece(text, x, y, size)}


def write(name, text, y, colour=FOREST, size=26, x=300):
    """A line of working under the bars."""
    return {name: Piece(text, x, y, size, colour)}


def go(clip, caption, new=None, gone=(), start=None, wait=1500, hot=(), steps=STEPS):
    """Bring in or move some pieces, take others away, and hold the result."""
    after = {**without(clip.row, *gone), **(new or {})}
    moving = [n for n in hot if n in clip.row or n in (start or {})]
    clip.glide(after, caption, start=start, steps=steps, hot=moving)
    clip.pause(caption, wait, [n for n in hot if n in after])


def drawing(example, make, heading, title, board, height=345):
    return Drawing(example, make, height, "", heading, title, board)
