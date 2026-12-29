"""Facts cards at work: the wall of cards, reading one, sharing, PDFs.

Role: run · Part of: questionbank/app

Two sheets are laid over the window. The wall shows every card at once,
opened from the top of the Library. The reader shows one card large, opened
from the wall or from a ladder's menu, and goes back to where it came from.

Pictures are drawn on a background thread and appear one by one. The first
visit typesets every card, later ones use the pictures already made.
"""

import base64
import shutil
import tempfile
from pathlib import Path

import console
import editorkit as ek
from editorkit.web import cards, tiles

from questionbank import facts, reasoning, reference_pages
from studio import facts_output, facts_pictures

from . import catalogue_data, facts_page, library_data, library_page
from . import notebook_desk
from .folio import FolioDesk

if notebook_desk.question_ink is not None:       # it has found the handwriting
    from studio import card_book
else:
    card_book = None


def data_uri(path):
    with open(path, "rb") as picture:
        return ("data:image/jpeg;base64,"
                + base64.b64encode(picture.read()).decode("ascii"))


class FactsDesk:
    """app is the QuestionBank application that owns the window."""

    def __init__(self, app):
        self.app = app
        self.folio = FolioDesk(app.win)
        self.tile = self.make_tile()                  # the wall
        self.reader = self.make_tile(
            pinch="magnify", pinch_target=facts_page.READER_PICTURE)
        self.job = ek.Job(app.win, self.work, on_items=self.told,
                          on_done=self.finished, on_error=self.stopped)
        self.book = ek.Job(app.win, self.draw_book, on_items=self.counted,
                           on_done=self.finished, on_error=self.stopped)
        self.pictures = ek.Job(app.win, self.draw_pictures,
                               on_items=self.drawn, on_error=self.undrawn)
        app.win.on("page", lambda window, name: self.put_away())
        self.show = "facts"      # or "recall"
        self.row = None          # the card in the reader
        self.practice_set = 0     # 1 or 2 only while practising in the reader
        self.reading = None      # the (key, recall) last drawn in the reader
        self.back = "wall"       # where the reader goes back to, or "menu"
        self.ready = {}          # (key, recall) -> facts_pictures' record
        self.broken = {}         # (key, recall) -> why it has no picture
        self.asked = None        # what the pictures job is drawing
        self.wanted = None       # the card to draw before the rest
        self.key = None          # the ladder whose PDF is being made
        self.busy = ""
        self.failed = ""

    def make_tile(self, **options):
        tile = tiles.Cards(
            self.app.win, extra_css=library_page.CSS + facts_page.STYLE,
            extra_js=facts_page.JS, **options)
        tile.page_margin = 0
        tile.on_message("facts", self.receive)
        return tile

    @property
    def recall(self):
        return self.show == "recall"

    @property
    def notebook(self):
        return self.app.notebook_desk

    # ---- Which cards ---------------------------------------------------

    def rows(self):
        """Ladders with a card, at the tier chosen in the Library, in the
        order the wall shows them."""
        tier = self.app.preferences.get("tier", "All")
        chosen = [row for row in library_data.in_tier(
                      library_data.in_use(self.app.rows), tier)
                  if row["key"] in facts.CARDS]
        return [row for group in catalogue_data.collections(chosen).values()
                for row in group]

    def teaching(self):
        """The ladders that have teaching cards, at the tier chosen."""
        if card_book is None:
            return []
        return card_book.sections(
            self.rows(), self.app.preferences.get("tier", "All") == "Foundation")

    def neighbour(self, step):
        """The card before or after this one, going round at the ends."""
        rows = self.rows()
        keys = [row["key"] for row in rows]
        if self.row["key"] not in keys:      # hidden by the tier chosen
            return rows[0] if rows else self.row
        return rows[(keys.index(self.row["key"]) + step) % len(rows)]

    def pages(self, key, recall=False):
        """The illustrated pages behind a card. The recall version has none,
        and neither do Higher ones when the Library shows Foundation."""
        return () if recall else reference_pages.pages_for(
            key, self.app.preferences.get("tier", "All") == "Foundation")

    # ---- The two sheets ------------------------------------------------

    def open(self):
        self.failed = ""
        self.show_wall()

    def show_wall(self):
        self.row = None
        self.draw()
        self.app.win.show_sheet(self.tile)
        self.request(self.rows())

    def read(self, row, back):
        """Open one card large. back is "wall", "menu" or "topic"."""
        self.practice_set = 0
        self.row, self.back = row, back
        self.failed = ""
        self.reader.set_magnify(1.0)
        self.draw_reader()
        self.app.win.show_sheet(self.reader)
        self.wanted = row["key"]
        self.request([row] if back in ("menu", "topic") else self.rows())

    def leave_reader(self):
        if self.back == "menu":
            row = self.row
            self.put_away()
            self.app.worksheet_desk.open(row)
        elif self.back == "topic":
            self.put_away()
            self.app.topic_desk.again()
        else:
            self.show_wall()

    def put_away(self):
        if self.app.win.sheet in (self.tile, self.reader):
            self.app.win.close_sheet()
        self.pictures.cancel()
        self.asked = None

    def draw(self):
        page = cards.Page()
        keys = {card for part in self.teaching() for card in part.cards}
        count = 0
        if self.notebook.format == "goodnotes":
            from studio.motion.registry import available
            count = sum(available(key) for key in keys)
        page.parts.append(facts_page.build(
            self.rows(), self.show, self.busy, self.failed,
            {row["key"]: self.wall_picture(row["key"])
             for row in self.rows()},
            len(keys), self.notebook.format, count,
            self.app.preferences.get("teaching_motion") is True))
        self.tile.show(page, keep_scroll=True)

    def draw_reader(self):
        mine = self.row["key"], self.recall
        if self.practice_set:
            mine = self.row["key"], "apply", self.practice_set
            # A background thumbnail must not close an open explanation.
            if self.reading == mine:
                self.reader.patch("#apply-news", facts_page.news(self.busy, self.failed))
                return
            record = None
        else:
            record = self.ready.get(mine)
        page = cards.Page()
        page.parts.append(facts_page.reader(
            self.row, self.show, data_uri(record["big"]) if record else "",
            "All cards" if self.back == "wall" else self.row["title"],
            self.busy, self.failed or self.broken.get(mine, ""),
            self.practice_set, more=self.more_pictures(record),
            format=self.notebook.format))
        self.reader.show(page, keep_scroll=mine == self.reading)
        self.reading = mine

    def redraw(self):
        """Whichever page is open shows the progress."""
        sheet = self.app.win.sheet
        if sheet is self.tile:
            self.tile.patch("#facts-news",
                            facts_page.news(self.busy, self.failed))
        elif sheet is self.reader:
            self.draw_reader()
        self.app.worksheet_desk.refresh()

    # ---- Pictures ------------------------------------------------------

    def wall_picture(self, key):
        mine = key, self.recall
        if mine in self.ready:
            return data_uri(self.ready[mine]["small"])
        return None if mine in self.broken else ""

    def more_pictures(self, record):
        made = (record or {}).get("more", {})
        return [data_uri(made[page.key]) for page in
                self.pages(self.row["key"], self.recall) if page.key in made]

    def request(self, rows):
        """Draw any of these that have no picture yet."""
        missing = [row for row in rows
                   if (row["key"], self.recall) not in self.ready]
        asked = self.recall, tuple(row["key"] for row in rows)
        if not missing or (self.pictures.running and self.asked == asked):
            return
        self.asked = asked
        self.pictures.start([dict(row) for row in missing], self.recall)

    def draw_pictures(self, run, rows, recall):
        """Runs on a background thread, so it never touches the window."""
        while rows and not run.cancelled:
            row = next((row for row in rows if row["key"] == self.wanted),
                       rows[0])
            rows.remove(row)
            try:
                run.put(facts_pictures.prepare(
                    row, recall, pages=() if recall else
                    reference_pages.pages_for(row["key"])))
            except Exception as error:
                run.put({"key": row["key"], "recall": recall,
                         "failed": str(error)[:160]})

    def drawn(self, records):
        for record in records:
            mine = record["key"], record["recall"]
            if "failed" in record:
                self.broken[mine] = record["failed"]
            else:
                self.broken.pop(mine, None)
                self.ready[mine] = record
        sheet = self.app.win.sheet
        shown = [record["key"] for record in records
                 if record["recall"] == self.recall]
        if sheet is self.tile:
            self.tile.patch_many([
                ("#" + facts_page.slot(key),
                 facts_page.picture(self.app.lookup[key],
                                    self.wall_picture(key)))
                for key in shown])
        elif sheet is self.reader and self.row["key"] in shown:
            self.draw_reader()

    def undrawn(self, trace):
        print(trace)
        self.asked = None

    # ---- Buttons -------------------------------------------------------

    def receive(self, data):
        command, _, value = data["command"].partition(":")
        if command == "close":
            self.put_away()
        elif command == "back":
            self.leave_reader()
        elif command == "apply":
            if (self.row and self.row["key"] in reasoning.SET_A
                    and value in ("1", "2") and self.app.win.sheet is self.reader):
                self.practice_set = int(value)
                self.reader.set_magnify(1.0)
                self.draw_reader()
        elif command in ("apply-pdf", "apply-key", "apply-share"):
            if self.row and self.practice_set and self.app.win.sheet is self.reader:
                self.make([self.row], False, share=command == "apply-share",
                          practice_set=self.practice_set, answers=command == "apply-key")
        elif command == "show":
            self.show = value
            if self.app.win.sheet is self.reader:
                self.read(self.row, self.back)
            else:
                self.show_wall()
        elif command == "motion":
            self.app.update_preferences(
                lambda prefs, flag: prefs.update(teaching_motion=flag), value == "on")
            self.draw()
        elif command == "format":
            self.notebook.choose_format(value)
            self.reading = None                  # so the reader is drawn again
            if self.app.win.sheet is self.reader:
                self.draw_reader()
            else:
                self.draw()
        elif command == "card":
            self.read(self.app.lookup[value], "wall")
        elif command in ("next", "previous"):
            self.read(self.neighbour(1 if command == "next" else -1),
                      self.back)
        elif command in ("pdf", "share"):
            self.make([self.row], self.recall, share=command == "share")
        elif command in ("open-area", "share-area"):
            self.make_area(value, command == "share-area")
        elif command in ("open-teaching", "share-teaching"):
            self.make_book(command == "share-teaching")

    def make_area(self, value, share):
        rows = [row for row in self.rows() if value in ("all", row["area"])]
        tier = self.app.preferences.get("tier", "All")
        name = "All topics" if value == "all" else value
        if tier != "All":
            name += " " + tier
        self.make(rows, self.recall, name, share)

    # ---- Making the PDF ------------------------------------------------

    def make(self, rows, recall, name="", share=False,
             practice_set=0, answers=False):
        """Make a PDF, then open it, or offer it to other apps."""
        if self.job.running or self.book.running:
            console.hud_alert("Still making the last one…")
            return
        self.key = rows[0]["key"] if len(rows) == 1 else None
        self.failed = ""
        self.busy = "Making the Apply PDF…" if practice_set else (
            "Making %d cards. This can take a minute…" % len(rows)
                     if len(rows) > 1 else "Making the card…")
        self.redraw()
        # One card brings its illustrated pages. A whole area stays one page
        # for each ladder, as it has always been.
        pages = self.pages(rows[0]["key"], recall) if len(rows) == 1 else ()
        # The three Apply questions are a PDF either way.
        ink = (self.notebook.look() if self.notebook.to_goodnotes and share
               and not practice_set else None)
        self.job.start([dict(row) for row in rows], recall, name, share,
                       practice_set, answers, pages, ink)

    def make_book(self, share):
        """Every teaching card in one PDF."""
        if self.job.running or self.book.running:
            console.hud_alert("Still making the last one…")
            return
        found = self.teaching()
        tier = self.app.preferences.get("tier", "All")
        name = card_book.TITLE + ("" if tier == "All" else " " + tier)
        self.key, self.failed = None, ""
        self.busy = "Drawing %d teaching cards…" % card_book.count(found)
        self.redraw()
        ink = self.notebook.to_goodnotes
        if ink and self.app.preferences.get("teaching_motion") is True:
            self.book.start(found, name, share, ink, True)
        else:
            self.book.start(found, name, share, ink)

    def draw_book(self, run, found, name, share, ink=False, motion=False):
        """Runs on a background thread, so it never touches the window."""
        make = card_book.prepare_ink if ink else card_book.prepare
        options = {"motion": True} if ink and motion else {}
        return make(found, name, progress=lambda *place: run.put(place), **options), share

    def told(self, messages):
        self.busy = "Writing %s…" % messages[-1]
        self.redraw()

    def counted(self, places):
        self.busy = "Drawing teaching cards, %d of %d…" % places[-1]
        self.redraw()

    def work(self, run, rows, recall, name, share, practice_set=0,
             answers=False, pages=(), ink=None):
        # Capture the requested set, even if the teacher turns the page.
        if practice_set:
            return facts_output.prepare_apply(rows[0], practice_set, answers), share
        """Runs on a background thread, so it never touches the window."""
        if ink:
            return self.write_ink(run, rows, recall, name, pages, ink), share
        return facts_output.prepare(rows, recall, name, pages=pages), share

    def write_ink(self, run, rows, recall, name, pages, look):
        """The cards written by hand: one document, or a folder with one for
        each area. (path, missing characters), or None if stopped."""
        from studio import notebook, reference_drawings

        areas = catalogue_data.collections(rows)
        home = facts_output.HOME / "by_hand"
        home.mkdir(parents=True, exist_ok=True)
        room = Path(tempfile.mkdtemp(prefix="sending", dir=str(home)))
        made, missing = [], set()
        try:
            for area, some in areas.items():
                title = name if len(areas) == 1 else area
                pdf = facts_output.prepare(some, recall, title, home=home,
                                           by_hand=True)
                where = ({"home": room, "keep": len(areas)}
                         if len(areas) > 1 else {})
                written = notebook_desk.write(
                    run, pdf, look, tell=lambda place, title=title: run.put(
                        "%s, %s" % (title or some[0]["title"], place)),
                    extra=reference_drawings.faces(pages), **where)
                if written is None:
                    return None
                made.append(written[0])
                missing.update(written[1])
            path = made[0] if len(made) == 1 else notebook.pack(
                "Recall cards" if recall else "Facts cards", made)
            return path, sorted(missing)
        finally:
            shutil.rmtree(str(room), ignore_errors=True)

    def finished(self, result):
        path, share = result
        self.busy = ""
        self.redraw()
        if path is None:                         # stopped
            return
        if isinstance(path, tuple):              # written for GoodNotes
            notebook_desk.deliver(path)
        elif share:
            console.open_in(path)
        else:
            self.folio.show(path)

    def stopped(self, trace):
        print(trace)
        self.busy = ""
        self.failed = ("The card could not be made. "
                       + trace.strip().splitlines()[-1][:160])
        self.redraw()
