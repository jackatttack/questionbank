"""Facts cards at work: choosing cards, making PDFs and opening them.

Role: run · Part of: questionbank/app

Cards open from two places: the Facts cards button at the top of the
Library, and the menu of each ladder. PDFs are made on a background thread
and opened in Folio.
"""

import console
import editorkit as ek
from editorkit.web import cards, tiles

from questionbank import facts
from studio import facts_output

from . import facts_page, library_data, library_page
from .folio import FolioDesk


class FactsDesk:
    """app is the QuestionBank application that owns the window."""

    def __init__(self, app):
        self.app = app
        self.folio = FolioDesk(app.win)
        self.tile = tiles.Cards(
            app.win, extra_css=library_page.CSS + facts_page.STYLE,
            extra_js=facts_page.JS)
        self.tile.page_margin = 0
        self.tile.on_message("facts", self.receive)
        self.job = ek.Job(app.win, self.work, on_done=self.finished,
                          on_error=self.stopped)
        app.win.on("page", lambda window, name: self.put_away())
        self.show = "facts"      # or "recall"
        self.key = None          # the ladder whose card is being made
        self.busy = ""
        self.failed = ""

    # ---- The page of every card ----------------------------------------

    def rows(self):
        """Ladders with a card, at the tier chosen in the Library."""
        tier = self.app.preferences.get("tier", "All")
        return [row for row in library_data.in_tier(self.app.rows, tier)
                if row["key"] in facts.CARDS]

    def open(self):
        self.failed = ""
        self.draw()
        self.app.win.show_sheet(self.tile)

    def put_away(self):
        if self.app.win.sheet is self.tile:
            self.app.win.close_sheet()

    def draw(self):
        page = cards.Page()
        page.parts.append(facts_page.build(
            self.rows(), self.show, self.busy, self.failed))
        self.tile.show(page, keep_scroll=True)

    def redraw(self):
        """Whichever page is open shows the progress."""
        if self.app.win.sheet is self.tile:
            self.draw()
        self.app.worksheet_desk.refresh()

    def receive(self, data):
        command, _, value = data["command"].partition(":")
        if command == "close":
            self.put_away()
        elif command == "show":
            self.show = value
            self.draw()
        elif command == "card":
            self.make([self.app.lookup[value]], self.show == "recall")
        elif command == "area":
            rows = [row for row in self.rows()
                    if value in ("all", row["area"])]
            tier = self.app.preferences.get("tier", "All")
            name = "All topics" if value == "all" else value
            if tier != "All":
                name += " " + tier
            self.make(rows, self.show == "recall", name)

    # ---- Making the PDF ------------------------------------------------

    def make(self, rows, recall, name=""):
        if self.job.running:
            console.hud_alert("Still making the last one…")
            return
        self.key = rows[0]["key"] if len(rows) == 1 else None
        self.failed = ""
        self.busy = ("Making %d cards. This can take a minute…" % len(rows)
                     if len(rows) > 1 else "Making the card…")
        self.redraw()
        self.job.start([dict(row) for row in rows], recall, name)

    def work(self, run, rows, recall, name):
        """Runs on a background thread, so it never touches the window."""
        return facts_output.prepare(rows, recall, name)

    def finished(self, path):
        self.busy = ""
        self.redraw()
        self.folio.show(path)

    def stopped(self, trace):
        print(trace)
        self.busy = ""
        self.failed = ("The card could not be made. "
                       + trace.strip().splitlines()[-1][:160])
        self.redraw()