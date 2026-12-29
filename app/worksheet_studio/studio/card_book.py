"""Every teaching card in one PDF, or as notebooks for GoodNotes.

Role: store · Part of: worksheet_studio/teaching_cards

    sections(rows, foundation)   the ladders that have cards, in library order
    prepare(sections)            the PDF: contents, then each card's pages
    prepare(sections, pairs=True)    a front and its back beside each other
    prepare_ink(sections)        GoodNotes: one document for each area, in a
                                 folder, or one document for a single area

rows are Library rows, so the book follows the Library: Number, then Algebra,
and so on, with each ladder's cards in the order that they are taught. A card
that two ladders share is printed once, in the first, and both list it.

The PDF's pages are written to the file one at a time. There are hundreds, and
holding them all, or giving them to Typst, is too much for a phone. GoodNotes
needs a whole document at once, 500 MB for every card, so areas are separate.
"""
import os
from collections import namedtuple
from pathlib import Path
import shutil
import tempfile
import zlib

from goodink import my_hand, write_document
from goodink.paper import draw_lines
from questionbank import progression, reference_pages, teaching_cards, teaching_plans

from . import library, teaching_output
from .card_ink import BLUE, FOREST, GREEN, PAPER, RED, SIZE, Canvas

# ---- Settings (editable) -----------------------------------------------

HOME = library.HOME / "cards"
TITLE = "Teaching cards"
GAP = 24                     # between a front and its back, in pairs

FIRST_ROW, LAST_ROW = 166, 796       # the contents, from the top of the page
ROW, AREA_ROW = 22, 38
LEFT, RIGHT = 62, 540                # where its lines start and end
LONGEST = 350                        # room for a ladder's title

Section = namedtuple("Section", "area title cards stages")


# ---- Which cards -------------------------------------------------------

def sections(rows, foundation=False):
    """foundation leaves out the cards that belong to Higher stages."""
    found = []
    for row in rows:
        plan = teaching_plans.PLANS.get((row["key"], row["version"]))
        if not plan:
            continue
        places = {}
        for place in plan.places:
            tier = progression.tier(plan.ladder, plan.version, place.stage)
            if not (foundation and tier == reference_pages.HIGHER):
                places.setdefault(place.card, place.stage)
        if places:
            found.append(Section(row["area"], row["title"], tuple(places),
                                 tuple(places.values())))
    return found


def count(found):
    return len({card for section in found for card in section.cards})


def heading(key):
    """The name at the top of a card's back. Many fronts share a name."""
    card = teaching_cards.BY_KEY[key]
    artist = next(row[2] for row in teaching_output.FAMILIES if card in row[0])
    return artist.BACKS[key][0]


# ---- The file ----------------------------------------------------------

class Writer:
    """A PDF written straight to disk, one object after another."""

    def __init__(self, file):
        self.file, self.offsets = file, {}
        self.last = 2                        # 1 is the catalogue, 2 the pages
        self.file.write(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")

    def reserve(self, many=1):
        first = self.last + 1
        self.last += many
        return first

    def put(self, number, body):
        self.offsets[number] = self.file.tell()
        self.file.write(b"%d 0 obj\n%s\nendobj\n" % (
            number, body if isinstance(body, bytes) else body.encode("ascii")))

    def page(self, number, size, drawing, links=()):
        data = zlib.compress(drawing.encode("ascii"))
        content = self.reserve()
        self.put(content, b"<</Length %d/Filter/FlateDecode>>stream\n%s\nendstream"
                 % (len(data), data))
        notes = "".join(
            "<</Type/Annot/Subtype/Link/Border[0 0 0]/Rect[%d %d %d %d]"
            "/Dest[%d 0 R/Fit]>>" % (left, size[1] - bottom, right,
                                     size[1] - top, target)
            for (left, top, right, bottom), target in links)
        self.put(number, "<</Type/Page/Parent 2 0 R/MediaBox[0 0 %d %d]"
                 "/Resources<<>>/Contents %d 0 R%s>>" % (
                     *size, content, "/Annots[%s]" % notes if notes else ""))

    def finish(self, pages, outline):
        self.put(2, "<</Type/Pages/Kids[%s]/Count %d>>" % (
            " ".join("%d 0 R" % page for page in pages), len(pages)))
        self.put(1, "<</Type/Catalog/Pages 2 0 R/Outlines %d 0 R"
                 "/PageMode/UseOutlines>>" % outline)
        start = self.file.tell()
        self.file.write(b"xref\n0 %d\n0000000000 65535 f \n" % (self.last + 1))
        for number in range(1, self.last + 1):
            self.file.write(b"%010d 00000 n \n" % self.offsets[number])
        self.file.write(b"trailer\n<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n"
                        % (self.last + 1, start))


def words(text):
    """Any text as a PDF string."""
    return "<%s>" % (b"\xfe\xff" + text.encode("utf-16-be")).hex()


def bookmarks(writer, tree):
    """tree is (name, page, more of the same). Returns the outline's object."""
    def branch(rows, parent):
        numbers = [writer.reserve() for _ in rows]
        for at, ((name, page, below), number) in enumerate(zip(rows, numbers)):
            inside = branch(below, number)
            writer.put(number, "<</Title%s/Parent %d 0 R/Dest[%d 0 R/Fit]%s%s%s>>" % (
                words(name), parent, page,
                "/Prev %d 0 R" % numbers[at - 1] if at else "",
                "/Next %d 0 R" % numbers[at + 1] if at + 1 < len(rows) else "",
                # A minus sign keeps the branch closed until it is tapped.
                "/First %d 0 R/Last %d 0 R/Count -%d" % (
                    inside[0], inside[-1], len(inside)) if inside else ""))
        return numbers
    top = writer.reserve()
    numbers = branch(tree, top)
    writer.put(top, "<</Type/Outlines/First %d 0 R/Last %d 0 R/Count %d>>" % (
        numbers[0], numbers[-1], len(numbers)))
    return top


# ---- Drawing -----------------------------------------------------------

def colour(code):
    return "%.3f %.3f %.3f rg" % tuple(
        value / 255 for value in bytes.fromhex(code))


def drawing(canvas, across=0):
    """A canvas as PDF commands: its paper, its flat colour, then the pen."""
    board, top = canvas.flat
    wide, high = canvas.size
    return "q 1 0 0 1 %d 0 cm\n%s 0 0 %d %d re f\n%s 0 0 %d %d re f\n%s\nQ" % (
        across, colour(PAPER), wide, high, colour(board), wide, high - top,
        draw_lines(canvas.size, canvas.page.strokes))


def written(canvas, x, y, value, size, ink, room, right=False, bold=False):
    """Canvas.text is centred. A list needs its words to start or end level."""
    wide = min(room, canvas.measure(value, size) + 4)
    canvas.text(x - wide / 2 if right else x + wide / 2, y, value, size, ink,
                wide, bold)


def contents_layout(found):
    """Rows for each contents page: (y, section number, or an area's name).
    One ladder alone needs no contents."""
    if len(found) == 1:
        return []
    pages, y, area = [[]], FIRST_ROW, None
    for number, section in enumerate(found):
        new = section.area != area
        if y + (AREA_ROW if new else 0) + ROW > LAST_ROW:
            pages.append([])
            y = FIRST_ROW
        if new:
            y += AREA_ROW - ROW if pages[-1] else 0
            pages[-1].append((y, section.area))
            y += ROW + 5
            area = section.area
        pages[-1].append((y, number))
        y += ROW
    return pages


def contents_page(rows, found, starts, hand, cards, how=""):
    canvas = Canvas(hand, band=None)
    canvas.text(300, 74, TITLE, 40, BLUE, bold=True)
    canvas.text(300, 122, "%d cards%s" % (cards, how), 15, GREEN)
    for y, what in rows:
        if isinstance(what, str):
            written(canvas, LEFT, y, what, 20, RED, 300, bold=True)
            continue
        section = found[what]
        size = len(section.cards)
        written(canvas, LEFT, y, section.title, 15, FOREST, LONGEST)
        written(canvas, 480, y, "%d card%s" % (size, "" if size == 1 else "s"),
                12, GREEN, 70, right=True)
        written(canvas, RIGHT, y, str(starts[what]), 15, BLUE, 45, right=True)
    return canvas


def starting_pages(found, before, pairs=False):
    """({card: its first page}, how many pages). before is the contents."""
    first, page = {}, before + 1
    for section in found:
        for key in section.cards:
            if key not in first:
                first[key] = page
                faces = len(teaching_cards.faces(key))
                page += (faces + 1) // 2 if pairs else faces
    return first, page - 1


def prepare(found, name=TITLE, pairs=False, home=HOME, progress=None):
    """Write the PDF and return its path. progress(done, total) counts cards."""
    if not found:
        raise ValueError("None of these ladders has a teaching card")
    path, hand = Path(home) / (name + ".pdf"), my_hand()
    layout, cards = contents_layout(found), count(found)

    # Where every card starts, worked out before anything is drawn.
    first, page = starting_pages(found, len(layout), pairs)
    starts = [first[section.cards[0]] for section in found]

    path.parent.mkdir(parents=True, exist_ok=True)
    handle, pending = tempfile.mkstemp(dir=str(path.parent), suffix=".part")
    try:
        with os.fdopen(handle, "wb") as file:
            writer = Writer(file)
            base = writer.reserve(page)
            numbers = list(range(base, base + page))
            for at, rows in enumerate(layout):
                links = [((LEFT, y - ROW // 2, RIGHT, y + ROW // 2),
                          numbers[starts[what] - 1])
                         for y, what in rows if not isinstance(what, str)]
                writer.page(numbers[at], SIZE, drawing(contents_page(
                    rows, found, starts, hand, cards,
                    ". Tap a line to go to it.")), links)
            for done, (key, at) in enumerate(first.items(), 1):
                sides = teaching_output.render([teaching_cards.BY_KEY[key]], hand)
                step = 2 if pairs else 1
                for turn in range(0, len(sides), step):
                    some = sides[turn:turn + step]
                    size = (SIZE[0] * step + GAP * (step - 1), SIZE[1])
                    # A card with three pages leaves a place empty, so the
                    # whole sheet is paper first.
                    writer.page(numbers[at - 1 + turn // step], size, "\n".join(
                        ["%s 0 0 %d %d re f" % (colour(PAPER), *size)]
                        + [drawing(side, place * (SIZE[0] + GAP))
                           for place, side in enumerate(some)]))
                if progress:
                    progress(done, cards)

            tree = [("Contents", numbers[0], [])] if layout else []
            for section, start in zip(found, starts):
                if not tree or tree[-1][0] != section.area:
                    tree.append((section.area, numbers[start - 1], []))
                tree[-1][2].append((section.title, numbers[start - 1], [
                    (heading(key) + (" (stage %d)" % stage if stage else ""),
                     numbers[first[key] - 1], [])
                    for key, stage in zip(section.cards, section.stages)]))
            writer.finish(numbers, bookmarks(writer, tree))
        os.replace(pending, str(path))
    finally:
        if os.path.exists(pending):
            os.remove(pending)
    return str(path)


# ---- For GoodNotes -----------------------------------------------------

def by_area(found):
    areas = {}
    for section in found:
        areas.setdefault(section.area, []).append(section)
    return areas


def prepare_ink(found, name=TITLE, home=None, progress=None, motion=False):
    """Pages of ink that can be moved and recoloured. Returns the path."""
    from . import notebook

    if not found:
        raise ValueError("None of these ladders has a teaching card")
    areas, hand = by_area(found), my_hand()
    home = Path(home or notebook.HOME)
    home.mkdir(parents=True, exist_ok=True)
    total, done = sum(count(some) for some in areas.values()), 0
    room = Path(tempfile.mkdtemp(prefix="sending", dir=str(home)))
    try:
        made = []
        for area, some in areas.items():
            layout = contents_layout(some)
            first, _ = starting_pages(some, len(layout))
            starts = [first[section.cards[0]] for section in some]
            pages = [contents_page(rows, some, starts, hand, len(first)).page
                     for rows in layout]
            for key in first:
                pages += [side.page for side in teaching_output.render(
                    [teaching_cards.BY_KEY[key]], hand)]
                done += 1
                if progress:
                    progress(done, total)
            title = "%s - %s" % (name, area) if len(areas) > 1 else name
            options = {}
            if motion:
                from .motion.export import prepare
                pages, slots, failed = prepare(pages)
                if any(slots):
                    # Derive contents from actual insertions, including fallback.
                    first = {page.teaching_face[0]: i for i, page in enumerate(pages, 1)
                             if getattr(page, "teaching_face", (None,None))[1] == "front"}
                    starts = [first[section.cards[0]] for section in some]
                    pages[:len(layout)] = [contents_page(rows, some, starts, hand, len(first)).page
                                           for rows in layout]
                    options["placements"] = slots
            made.append(write_document(
                str(room / (title + ".goodnotes")), title, pages, **options))
            del pages
        if len(made) > 1:
            return notebook.pack(name, made, home=home)
        path = home / Path(made[0]).name
        os.replace(made[0], str(path))
        notebook.tidy(home)
        return str(path)
    finally:
        shutil.rmtree(str(room), ignore_errors=True)
