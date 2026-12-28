"""What a topic shows on a screen: its pages, its questions and its cards.

Role: gather, store · Part of: worksheet_studio/teaching_view

    view = open_pages(sheet, new=True)     every page of a ladder, in order
    view.screens                           ("page", Page) or ("card", (key, faces))
    answers(sheet, new=True)               [Page] of its worked answers
    worksheet_pages(path)                  [Page] of any finished PDF
    question_pictures(sheet, stage)        [(question, answer), ...] PNG paths
    card_faces(key, look)                  the sides of a teaching card, as SVG

The pages come from the same Typst as the PDF that is exported, so what is on
the screen is what will be sent. A Page knows where each of its questions is:

    page.picture, page.small     paths of the picture and its thumbnail
    page.questions               {34: (left, top, width, height), ...} as
                                 shares of the page, so any size or zoom fits
    page.stages                  the stages that it has questions from

In the new look Typst says where they are: themed_flow puts an unseen link over
each question for this, and only here. An older page is read instead: the
questions' own numbers are found on it, and unless every one is there the page
has none. A page without places still opens, and its stage list still works.

Pictures are kept in local/topic_pages, under a mark of everything that made
them. Call all of this on a background thread.
"""
from collections import namedtuple
import base64
import hashlib
import json
from pathlib import Path
import re
import shutil

from PIL import Image

from goodink.pdf_page import Letter, Objects, read_pdf
from questionbank import ladders, teaching_cards

from . import guided_lesson, library, output, paper, themed_cards, themed_focus
from . import themed_lesson
from .theme import CHALK

# ---- Settings (editable) -----------------------------------------------

HOME = library.HOME / "topic_pages"
KEEP = 60                    # folders of pictures. The oldest go first
WIDE, SMALL = 1300, 190      # pixels across a page, and its thumbnail
QUALITY = 86
EDITION = "1"                # change it when a page should be drawn again

Page = namedtuple("Page", "number picture small questions stages")
View = namedtuple("View", "sheet screens new")


# ---- Where the questions are -------------------------------------------

def links(pdf):
    """For each page, {name: (left, top, width, height)} from its links."""
    objects = Objects(pdf)
    root = next(value for value in objects.found.values()
                if isinstance(value, dict) and value.get("Type") == "Catalog")
    pages = []

    def visit(value):
        node = objects.get(value)
        if node["Type"] == "Pages":
            for child in objects.get(node["Kids"]):
                visit(child)
            return
        left, low, right, high = objects.get(node["MediaBox"])
        found = {}
        for item in objects.get(node.get("Annots", [])) or []:
            note = objects.get(item)
            action = objects.get(note.get("A", {})) or {}
            name = action.get("URI", b"")
            name = name.decode() if isinstance(name, bytes) else name
            if name.startswith("qb:"):
                a, b, c, d = objects.get(note["Rect"])
                found[name[3:]] = (
                    (min(a, c) - left) / (right - left),
                    (high - max(b, d)) / (high - low),
                    abs(c - a) / (right - left), abs(d - b) / (high - low))
        pages.append(found)
    visit(root["Pages"])
    return pages


LABEL = re.compile(r"Q?(\d{1,3})")


def labels(page):
    """[(number, x, y)] for each question's bold rust number on an older page."""
    found, index, items = [], 0, page.items
    while index < len(items):
        first, end = items[index], index + 1
        if isinstance(first, Letter) and first.bold and (
                first.colour[0] > 2 * first.colour[2]):
            while (end < len(items) and isinstance(items[end], Letter)
                   and items[end].bold and abs(items[end].y - first.y) < .01):
                end += 1
            words = LABEL.fullmatch("".join(i.text for i in items[index:end]))
            if words:
                found.append((int(words[1]), first.x, first.y - first.size))
        index = end
    return found


def read_places(page, wanted):
    """The same as links for one older page, or {} unless its numbers run on
    from wanted, the next question of the ladder."""
    marks, expected = [], wanted
    for number, x, y in labels(page):
        if number == expected:
            marks.append((number, x, y))
            expected += 1
    wide, high = page.size
    places = {}
    for number, x, y in marks:
        beside = [u for _, u, v in marks if u > x + 60 and abs(v - y) < 12]
        under = [v for _, u, v in marks if v > y + 12]
        right = min(beside, default=wide - 42)
        foot = min(under, default=high - 50)
        places[number] = ((x - 6) / wide, (y - 4) / high,
                          (right - x) / wide, (foot - y - 2) / high)
    return places


# ---- Pictures ----------------------------------------------------------

def folder_for(*parts):
    mark = hashlib.sha256("\n".join((EDITION, *parts)).encode()).hexdigest()[:20]
    return HOME / mark


def tidy():
    old = sorted((p for p in HOME.glob("*") if p.is_dir()),
                 key=lambda p: p.stat().st_mtime, reverse=True)[KEEP:]
    for folder in old:
        shutil.rmtree(str(folder), ignore_errors=True)


def draw(pdf_path, folder):
    """A picture of each page and a small one, unless they are there."""
    from touchmaths import render
    for number, page in enumerate(render.sheet_pages(str(pdf_path)), 1):
        with Image.open(page["image"]) as opened:
            whole = opened.convert("RGB")
        for name, wide in (("page", WIDE), ("small", SMALL)):
            wide = min(wide, whole.width)
            whole.resize((wide, round(whole.height * wide / whole.width)),
                         Image.LANCZOS).save(
                str(folder / ("%s%d.jpg" % (name, number))), "JPEG",
                quality=QUALITY)


def finished(folder, make):
    """What make(folder) returned, made once. An unfinished folder is made
    again. Two threads never make at once: Typst is behind output.LOCK."""
    record = folder / "record.json"
    if record.is_file():
        record.touch()
        folder.touch()
        return json.loads(record.read_text(encoding="utf-8"))
    shutil.rmtree(str(folder), ignore_errors=True)
    folder.mkdir(parents=True)
    made = make(folder)
    output.write(record, json.dumps(made).encode())
    tidy()
    return made


def pages_of(source, places, folder):
    """[Page] for this Typst. places(pdf) is [{number: rectangle}, ...]."""
    def make(folder):
        with output.LOCK:
            data = output.kits.typst().compile(source() if callable(source)
                                               else source)
            output.write(folder / "pages.pdf", data)
            found = places(data)
            draw(folder / "pages.pdf", folder)
        return [{str(n): list(box) for n, box in page.items()} for page in found]
    return [(number, folder / ("page%d.jpg" % number),
             folder / ("small%d.jpg" % number),
             {int(n): tuple(box) for n, box in page.items()})
            for number, page in enumerate(finished(folder, make), 1)]


# ---- A ladder ----------------------------------------------------------

def stage_of(sheet):
    """{question number: stage number}"""
    found, number = {}, 0
    for stage, group in enumerate(sheet["sections"], 1):
        for _ in group["questions"]:
            number += 1
            found[number] = stage
    return found


def with_stages(rows, sheet):
    home = stage_of(sheet)
    return [Page(*row, tuple(sorted({home[n] for n in row[3] if n in home})))
            for row in rows]


def ordinary_source(sheet, stages, cards):
    if cards:
        return guided_lesson.source(sheet, True, stages)
    return paper.source(sheet, stages=stages)


def open_pages(sheet, new=True, stages=None, cards=True, theme=CHALK):
    """stages is (first, last) for part of a ladder."""
    cards = cards and any(run[0] == "cards" for run in
                          themed_lesson.runs(sheet, stages))
    first = 1 + sum(len(group["questions"]) for group in
                    sheet["sections"][:(stages[0] - 1 if stages else 0)])

    def older_places(pdf):
        wanted, found = first, []
        for page in read_pdf(pdf):
            places = read_places(page, wanted)
            wanted += len(places)
            found.append(places)
        # One number missed would put every tap after it on the wrong question.
        last = stages[1] if stages else len(sheet["sections"])
        everything = sum(len(g["questions"]) for g in sheet["sections"][:last])
        return found if wanted == everything + 1 else [{} for _ in found]
    if new:
        look = themed_lesson.dress(sheet, theme, zones=True)
        text = themed_lesson.assemble(sheet, look, stages, cards, drawn=False)

        def source():                    # inside the lock, as it uses Typst
            return themed_lesson.written(
                look, text, output.kits.typst().compile)

        def places(pdf):
            return [{int(name): box for name, box in page.items()}
                    for page in links(pdf)]
    else:
        text = source = ordinary_source(sheet, stages, cards)
        places = older_places
    pages = with_stages(pages_of(source, places, folder_for(text)), sheet)
    # Each gap in the document is an empty page, where cards belong.
    screens, left = [], iter(pages)
    gaps = [run[1] for run in themed_lesson.runs(sheet, stages, cards)
            if run[0] == "cards"]
    empty = empty_numbers(folder_for(text) / "pages.pdf") if gaps else ()
    for page in left:
        if page.number in empty:
            if new:                      # one empty page for each side
                for _ in gaps[0][1:]:
                    next(left)
            gap = gaps.pop(0)
            screens += [("card", (key, tuple(f for k, f in gap if k == key)))
                        for key in dict.fromkeys(key for key, _ in gap)]
        else:
            screens.append(("page", page))
    if gaps:
        raise ValueError("A card has no page to go on")
    return View(sheet, screens, new)


def empty_numbers(path):
    """Which pages of a kept PDF are empty, worked out once."""
    kept = path.with_name("empty.json")
    if not kept.is_file():
        found = [n + 1 for n in guided_lesson.empty_pages(path.read_bytes())]
        output.write(kept, json.dumps(found).encode())
    return set(json.loads(kept.read_text(encoding="utf-8")))


def answers(sheet, new=True, stages=None, theme=CHALK):
    text = (themed_lesson.answer_source(sheet, theme, stages) if new else
            paper.source(sheet, key=True, stages=stages))
    rows = pages_of(text, lambda pdf: [{} for _ in links(pdf)], folder_for(text))
    return with_stages(rows, sheet)


def worksheet_pages(path):
    """Any finished PDF, such as a worksheet that was just made."""
    data = Path(path).read_bytes()
    folder = folder_for(hashlib.sha256(data).hexdigest())

    def make(folder):
        output.write(folder / "pages.pdf", data)
        with output.LOCK:
            draw(folder / "pages.pdf", folder)
        return [{} for _ in links(data)]
    return [Page(number, folder / ("page%d.jpg" % number),
                 folder / ("small%d.jpg" % number), {}, ())
            for number, _ in enumerate(finished(folder, make), 1)]


# ---- One question, and one card ----------------------------------------

def question_pictures(sheet, stage, theme=CHALK):
    """A picture of each question in a stage, and of the same one answered."""
    look = themed_lesson.dress(sheet, theme)
    text = themed_focus.source(look, sheet, stage)

    def make(folder):
        from touchmaths import render
        with output.LOCK:
            pictures = render.card_pictures(themed_lesson.written(
                look, text, output.kits.typst().compile))
        for number, picture in enumerate(pictures):
            # The phone gives the path of each picture, and a desk its bytes.
            if not isinstance(picture, bytes):
                picture = Path(picture).read_bytes()
            output.write(folder / ("%d.png" % number), picture)
        return len(pictures)
    folder = folder_for("question", text)
    count = finished(folder, make)
    expected = 2 * len(sheet["sections"][stage - 1]["questions"])
    if count != expected:
        raise ValueError("Expected %d pictures, found %d" % (expected, count))
    return [(folder / ("%d.png" % n), folder / ("%d.png" % (n + 1)))
            for n in range(0, count, 2)]


def card_faces(key, topic, theme=CHALK):
    """(front, back) or (front, back, second), each the text of an SVG."""
    from .theme import Colours
    area = themed_lesson.area_of(teaching_cards.BY_KEY[key].ladder)
    return themed_cards.pictures(key, Colours(theme, area), topic)


def data_uri(path):
    path = Path(path)
    kind = "jpeg" if path.suffix == ".jpg" else "png"
    return "data:image/%s;base64,%s" % (
        kind, base64.b64encode(path.read_bytes()).decode("ascii"))


def topic_of(sheet):
    return ladders.LADDERS[sheet["ladder"]].TOPIC
