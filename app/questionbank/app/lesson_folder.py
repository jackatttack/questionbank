"""Everything for one lesson, as a GoodNotes folder written by hand, or PDFs.

Role: run · Part of: questionbank/app

    make(run, bank, lesson, look)     (path, characters left out, not made)
    make(run, bank, lesson, look, True)     the same, as a zip of PDFs

    1 Ladder         its front page, then the facts card, then the stages
    2 Facts card
    3 Easy worksheet, 4 Medium worksheet, 5 Hard worksheet
    6 Worksheet answers      to all three
    7 Teaching cards         where available, as editable pairs

A ladder whose cards have been placed (teaching_plans.py) has these instead:

    1 Guided ladder          with its cards inside
    2 Cards and facts        the facts card, its illustrated pages if there
                             are any, then every teaching card
    3 to 6                   the worksheets and their answers, as above

As PDFs, the teaching cards are a file of their own, and each worksheet is
followed by its answers.

A lesson on Foundation stages alone leaves out the Higher cards and pages of
its ladder. The numbers keep them in teaching order on the shelf. lesson says which
ladder: {"request": for output.prepare, "row": the library row, "front": the
Typst of its front page, "number": which worksheets}. The number decides the
questions and is printed on every worksheet and its answers.
"""

import shutil
import tempfile
from pathlib import Path

from questionbank import facts, progression, reference_pages
from questionbank import teaching_cards, teaching_plans, worksheets
from studio import card_book, facts_output, guided_lesson, library, notebook, output
from studio import reference_drawings, teaching_output, themed_output
from studio import worksheet_output

# ---- Settings (editable) -----------------------------------------------

FACTS_IN_LADDER = True       # the facts card after the ladder's front page
ANSWERS = True               # a document of answers to the worksheets


# ---- What goes in ------------------------------------------------------

def placed(lesson):
    """The plan when this ladder is to be sent with its cards inside."""
    request = lesson["request"]
    if request.get("mode") != "guided":
        return None
    return teaching_plans.plan_for(request["sheet"])


def kept_cards(plan, below_higher):
    """The keys of the cards to send, once each, in teaching order."""
    return tuple(dict.fromkeys(
        place.card for place in plan.places if not below_higher
        or progression.tier(plan.ladder, plan.version, place.stage)
        != reference_pages.HIGHER))


def documents(bank, lesson, room):
    """(name, a function that makes its PDF, more for notebook.make)"""
    row, request = lesson["row"], lesson["request"]
    key, title = row["key"], row["title"].replace(":", "")
    has_card = key in facts.CARDS

    def card():
        return facts_output.prepare([row], home=room / "facts", by_hand=True)

    def ladder():
        return output.prepare(home=room, **request)

    def asked(level):
        return {"ladder": key, "title": row["title"], "level": level,
                "number": lesson["number"]}

    def worksheet(level, answers=False):
        return worksheet_output.prepare(bank, asked(level), answers=answers,
                                        home=room / "worksheets")

    below_higher = reference_pages.foundation_only(
        request.get("sheet"), request.get("stages"))
    pages = reference_pages.pages_for(key, below_higher)
    more = {"front": lesson["front"], "vectors": key.startswith("vector")}
    new = lesson.get("new")
    card_pages = themed_output.card_pages if new else teaching_output.faces
    plan = placed(lesson)
    motion = lesson.get("motion") is True and bool(plan)
    if plan:
        more["motion"] = motion
        more["cards"] = guided_lesson.gaps(request["sheet"], request["stages"])
        every = teaching_output.every_face(kept_cards(plan, below_higher))
        found = [("Guided ladder", ladder, more),
                 ("Cards and facts", card,
                  {"motion": motion, "extra": lambda: reference_drawings.faces(pages)
                   + card_pages(every)})]
    else:
        if has_card and FACTS_IN_LADDER:
            more["facts"] = card
        found = [("Ladder", ladder, more)]
        if has_card:
            found.append(("Facts card", card, {
                "extra": lambda: reference_drawings.faces(pages)}
                if pages else {}))
    if new:
        # These are written by the new look itself, which has their pages.
        found[0] = found[0][:2] + ({"ready": lambda: themed_output.ladder(
            request, lesson["front"], ink=True, home=room / "new", motion=motion)},)
    for level in worksheets.levels(key):
        found.append((level.capitalize() + " worksheet",
                      lambda level=level: worksheet(level), {}))
        if new:
            found[-1] = found[-1][:2] + ({"ready": lambda level=level:
                                          themed_output.worksheet_ink(
                                              bank, asked(level), False, room / "new")},)
    levels = worksheets.levels(key)
    if levels and ANSWERS and new:
        found.append(("Worksheet answers", None, {
            "ready": lambda: themed_output.all_answers_ink(
                bank, [asked(level) for level in levels], room / "new")}))
    elif levels and ANSWERS:
        found.append(("Worksheet answers", lambda: worksheet(levels[0], True), {
            "after": lambda: [worksheet(level, True) for level in levels[1:]]}))
    return [("%d %s - %s" % (number, name, title), name, pdf, more)
            for number, (name, pdf, more) in enumerate(found, 1)]


def pdfs(bank, lesson, room):
    """(name, a function that makes the PDF), in the order of the folder."""
    row, request = lesson["row"], dict(lesson["request"])
    key, title = row["key"], row["title"].replace(":", "")
    below_higher = reference_pages.foundation_only(
        request.get("sheet"), request.get("stages"))
    plan = placed(lesson)
    if plan:
        request["mode"] = "lesson"               # drawn, with its cards inside
        cards = kept_cards(plan, below_higher)
        stages = {place.card: place.stage for place in reversed(plan.places)}
    else:
        cards = tuple(card.key for card in teaching_cards.for_ladder(key))
        stages = {}

    new = lesson.get("new")

    def worksheet(level, answers=False):
        asked = {"ladder": key, "title": row["title"], "level": level,
                 "number": lesson["number"]}
        if new:
            return themed_output.worksheet(bank, asked, answers, room / "new")
        return worksheet_output.prepare(bank, asked, answers=answers,
                                        home=room / "worksheets")

    def ladder():
        if new:
            return themed_output.ladder(lesson["request"], lesson["front"],
                                        home=room / "new")[0]
        return output.prepare(home=room, front=lesson["front"], **request)

    found = [("Guided ladder" if plan else "Ladder", ladder)]
    if key in facts.CARDS:
        found.append(("Facts card", lambda: facts_output.prepare(
            [row], home=room / "facts",
            pages=reference_pages.pages_for(key, below_higher))))
    if cards and new:
        found.append(("Teaching cards", lambda: themed_output.cards_pdf(
            title, cards, room / "new")))
    elif cards:
        found.append(("Teaching cards", lambda: card_book.prepare(
            [card_book.Section(row["area"], row["title"], cards, tuple(
                stages.get(card) for card in cards))], home=room / "cards")))
    for level in worksheets.levels(key):
        found.append((level.capitalize() + " worksheet",
                      lambda level=level: worksheet(level)))
        if ANSWERS:
            found.append((level.capitalize() + " answers",
                          lambda level=level: worksheet(level, True)))
    return [("%d %s - %s" % (number, name, title), name, pdf)
            for number, (name, pdf) in enumerate(found, 1)]


def names(bank, lesson, as_pdf=False):
    """What the folder will have in it, without making any of it."""
    return [row[1] for row in (pdfs if as_pdf else documents)(
        bank, lesson, library.HOME)]


# ---- Making it ---------------------------------------------------------

def named(make, place):
    """A document that is finished already, under its name in the folder."""
    path, missing = make()
    place.parent.mkdir(exist_ok=True)
    kept = place.with_name(place.name + ".goodnotes")
    shutil.copyfile(path, str(kept))
    return str(kept), missing


def make_pdfs(run, bank, lesson, room):
    """([path, ...], [what failed, ...]), or None if it was stopped."""
    made, failed = [], []
    (room / "documents").mkdir()
    parts = pdfs(bank, lesson, room)
    for number, (name, part, pdf) in enumerate(parts, 1):
        if run.cancelled:
            return None
        run.put("%s, %d of %d" % (part.lower(), number, len(parts)))
        try:
            path = room / "documents" / (name + ".pdf")
            shutil.copyfile(str(pdf()), str(path))
            made.append(str(path))
        except Exception as error:
            print("%s: %s" % (name, error))
            failed.append(part)
    return made, failed


def make(run, bank, lesson, look, as_pdf=False):
    """Runs on a background thread. None if it was stopped.

    One document that fails does not lose the others.
    """
    library.HOME.mkdir(parents=True, exist_ok=True)
    room = Path(tempfile.mkdtemp(prefix="sending", dir=str(library.HOME)))
    made, missing, failed = [], set(), []
    try:
        if as_pdf:
            result = make_pdfs(run, bank, lesson, room)
            if result is None:
                return None
            made, failed = result
            if not made:
                raise RuntimeError("Nothing in this lesson could be made")
            run.put("the folder")
            return (notebook.pack_pdfs(
                lesson["row"]["title"].replace(":", ""), made), [], failed)
        parts = documents(bank, lesson, room)
        for number, (name, part, pdf, more) in enumerate(parts, 1):
            place = "%s, %d of %d" % (part.lower(), number, len(parts))
            run.put(place)

            def progress(done, total):
                run.put("%s · page %d of %d" % (place, done, total))
                return not run.cancelled
            if run.cancelled:
                return None
            try:
                # Extra PDFs are made here, so that a stop comes before them.
                more = {key: value if key == "ready" or not callable(value)
                        else value() for key, value in more.items()}
                if "ready" in more:
                    written = named(more["ready"], room / "documents" / name)
                else:
                    written = notebook.make(
                        pdf(), progress=progress, name=name,
                        home=room / "documents", keep=len(parts), **look, **more)
            except Exception as error:
                print("%s: %s" % (name, error))
                failed.append(part)
                continue
            if written is None:
                return None
            made.append(written[0])
            missing.update(written[1])
        # Cards that are placed went in already. Others come as a document.
        cards = () if placed(lesson) else teaching_cards.for_ladder(
            lesson["row"]["key"])
        if cards:
            if run.cancelled:
                return None
            run.put("Teaching cards")
            try:
                title = lesson["row"]["title"].replace(":", "")
                filename = "%d Teaching cards - %s.goodnotes" % (len(parts) + 1, title)
                made.append(teaching_output.write(cards, room / "documents" / filename))
            except Exception as error:
                print("Teaching cards: %s" % error)
                failed.append("Teaching cards")
            if run.cancelled:
                return None
        if not made:
            raise RuntimeError("Nothing in this lesson could be written")
        run.put("the folder")
        return (notebook.pack(lesson["row"]["title"].replace(":", ""), made),
                sorted(missing), failed)
    finally:
        shutil.rmtree(str(room), ignore_errors=True)
