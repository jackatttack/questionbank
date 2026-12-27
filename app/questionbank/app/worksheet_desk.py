"""The ladder menu at work: choosing a level, making and sharing worksheets.

Role: run · Part of: questionbank/app

The menu is laid over the library as the window's sheet. Making a worksheet
runs on a background thread, then opens it in Folio. Answers are typeset
only when they are asked for, from the same worksheet.
"""

import secrets

import console
import editorkit as ek
from editorkit.web import cards, tiles

from questionbank import facts, progression, worksheets
from studio import worksheet_output

from . import ladder_menu, library_data, library_page, notebook_desk
from .folio import FolioDesk


# ---- Settings (editable) -----------------------------------------------

FIRST_LEVEL = "medium"       # chosen until the teacher picks another
MOST_SHEETS = 999999         # worksheet numbers run from 1 to this


# ---- Menu --------------------------------------------------------------

class WorksheetDesk:
    """app is the QuestionBank application that owns the window."""

    def __init__(self, app):
        self.app = app
        self.folio = FolioDesk(app.win)
        self.tile = tiles.Cards(
            app.win, extra_css=library_page.CSS + ladder_menu.CSS,
            extra_js=ladder_menu.JS)
        self.tile.page_margin = 0
        self.tile.on_message("menu", self.receive)
        self.job = ek.Job(app.win, self.work, on_done=self.finished,
                          on_error=self.stopped)
        # A tab of the window is a way out of the menu too.
        app.win.on("page", lambda window, name: self.put_away())
        self.row = None
        self.part = "full"       # how much of the ladder the Ladder button opens
        self.making = None       # the ladder a worksheet is being made for
        self.busy = ""
        self.failed = ""
        self.made = {}           # ladder key -> the worksheet made last

    @property
    def level(self):
        saved = self.app.preferences.get("worksheet_level", FIRST_LEVEL)
        offered = worksheets.levels(self.row["key"])
        return saved if saved in offered or not offered else offered[0]

    @property
    def notebook(self):
        return self.app.notebook_desk

    def open(self, row):
        self.row = row
        self.part = "full"
        self.failed = ""
        self.draw()
        self.app.win.show_sheet(self.tile)

    def put_away(self):
        if self.app.win.sheet is self.tile:
            self.app.win.close_sheet()

    def draw(self):
        key = self.row["key"]
        page = cards.Page()
        card = self.app.facts_desk
        page.parts.append(ladder_menu.build(
            self.row, self.level, part=self.part, busy=self.busy, made=self.made.get(key),
            failed=self.failed, planned=bool(worksheets.levels(key)),
            look=self.notebook.names() if self.notebook.to_goodnotes else None,
            format=self.notebook.format,
            facts=key in facts.CARDS, facts_pages=len(card.pages(key)),
            facts_busy=card.busy if card.key == key else "",
            facts_failed=card.failed if card.key == key else ""))
        self.tile.show(page, keep_scroll=True)

    def refresh(self):
        """Draw the menu again if it is open, for news from FactsDesk."""
        if self.row is not None and self.app.win.sheet is self.tile:
            self.draw()

    # ---- Buttons -------------------------------------------------------

    def receive(self, data):
        command, _, value = data["command"].partition(":")
        if command == "close":
            self.put_away()
        elif command == "ladder":
            self.put_away()
            self.open_ladder()
        elif command in ("facts", "recall"):
            self.app.facts_desk.show = command
            self.app.facts_desk.read(self.row, "menu")
        elif command == "facts-share":
            self.app.facts_desk.make([self.row], False, share=True)
        elif command == "part":
            self.part = value
            self.draw()
        elif command == "level":
            self.choose(value)
        elif command == "format":
            self.notebook.choose_format(value)
            self.draw()
        elif self.job.running:
            console.hud_alert("Still making the last one…")
        elif command == "worksheet":
            self.make()
        elif command == "look":
            self.notebook.switch(value)
            self.draw()
        elif command in ("open", "answers", "share", "share-answers",
                         "notebook", "notebook-answers"):
            self.deliver(command)

    def open_ladder(self):
        focus = None
        if self.part != "full":
            plan = progression.placed(self.row["key"], self.row["version"])
            focus = plan.bounds(self.part)
        self.app.open_ladder(self.row["key"], focus, self.part)

    def choose(self, level):
        def change(preferences, value):
            preferences["worksheet_level"] = value
        self.app.update_preferences(change, level)
        self.draw()

    def make(self):
        """A new worksheet. The number decides which questions are drawn."""
        key = self.row["key"]
        self.app.update_preferences(library_data.remember, key)
        self.start("notebook" if self.notebook.to_goodnotes else "open", {
            "ladder": key, "title": self.row["title"], "level": self.level,
            "number": secrets.randbelow(MOST_SHEETS) + 1})

    def deliver(self, command):
        self.start(command, self.made[self.row["key"]])

    # ---- Making the PDF ------------------------------------------------

    def start(self, command, request):
        self.making = self.row["key"]
        self.failed = ""
        self.busy = ("Writing it out by hand…" if "notebook" in command
                     else "Preparing the answers…" if "answers" in command
                     else "Making your worksheet…")
        self.draw()
        self.job.start(command, dict(request), self.notebook.look())

    def work(self, run, command, request, look):
        """Runs on a background thread, so it never touches the window."""
        path = worksheet_output.prepare(
            self.app.bank, request, answers="answers" in command)
        if "notebook" in command:
            return command, request, notebook_desk.write(run, path, look)
        return command, request, path

    def finished(self, result):
        command, request, made = result
        self.busy = ""
        self.made[request["ladder"]] = dict(
            request, name=worksheet_output.sheet_name(request))
        self.draw()
        if "notebook" in command:
            if made is not None:
                notebook_desk.deliver(made)
        elif "share" in command:
            console.open_in(made)
        else:
            self.folio.show(made)

    def stopped(self, trace):
        print(trace)
        self.busy = ""
        self.failed = ("The worksheet could not be made. "
                       + trace.strip().splitlines()[-1][:160])
        self.draw()