"""QuestionBank's teaching application in an Editorkit window.

Role: run, present · Part of: questionbank/app

The application owns topic discovery, navigation and review presentation.
Worksheet Studio continues to own mathematical rendering, the ladder
inspection surface, saved sets and PDF delivery.
"""

from copy import deepcopy
from html import escape
import json
import queue
from types import SimpleNamespace

import console
import editorkit as ek
from editorkit.web import cards, fields, tiles
from objc_util import on_main_thread

from questionbank import gcse, progression, review_queue
from studio import desk, feedback_panel, stage_reviews

from . import feedback_file, home_page, library_data, review_page
from . import topic_page
from . import ink_desk
from .facts_desk import FactsDesk
from .notebook_desk import NotebookDesk
from . import front_page
from .visual_browser import VisualLibrary
from .topic_desk import TopicDesk
from .worksheet_desk import WorksheetDesk


# ---- Settings (editable) -----------------------------------------------

WINDOW_KEY = "questionbank.application.02"


# ---- Shared page helpers -----------------------------------------------

def present(tile, markup, keep=False):
    page = cards.Page()
    page.parts.append(markup)
    tile.show(page, keep_scroll=keep)


# ---- Application -------------------------------------------------------

class QuestionBank(desk.Studio):
    """Host Studio's established ladder and gallery actions in a new desk."""

    def __init__(self, bank, rows):
        self.bank = bank
        self.rows = rows
        self.lookup = {row["key"]: row for row in rows}
        self.preferences = library_data.load_preferences()
        self.area, self.queries = "", {}     # which page, and its search

        self.win = ek.Window(
            "QuestionBank", emoji="📖", key=WINDOW_KEY
        )
        self.win.set_panel_look(**desk.PANEL_LOOK)
        self.win.set_full_look(             # the same green when it fills the screen
            background=desk.PANEL_LOOK["panel"], button=desk.PANEL_LOOK["button"],
            text=desk.PANEL_LOOK["text"], accent=desk.PANEL_LOOK["accent"])

        self.bankpage = tiles.Cards(
            self.win,
            extra_css=home_page.CSS,
            extra_js=home_page.JS,
        )
        self.ladder = desk.Inbox(
            self.win, extra_css=desk.CSS + ink_desk.CSS, extra_js=desk.JS
        )
        self.review = tiles.Cards(
            self.win,
            extra_css=desk.CSS + review_page.CSS,
            extra_js=desk.JS,
        )
        self.visual_library = VisualLibrary(self.win, rows)
        self.diagrams = self.visual_library.tile
        self.worksheet_desk = WorksheetDesk(self)
        self.facts_desk = FactsDesk(self)
        self.ink_desk = ink_desk.InkDesk(self)
        self.notebook_desk = NotebookDesk(self)
        self.topic_desk = TopicDesk(self)

        self.mail = queue.Queue()
        self.serial = 0
        self.pending = False
        self.sheet = None
        self.images = []
        self.show_grades = True
        self.focus = None
        self.focus_label = "full"

        self.ladder.receive = self.receive
        self.feedback = feedback_panel.StageFeedback(self)
        self.ladder.on_field(self.feedback.typed)
        self.bankpage.on_field(self.search_field)
        self.bankpage.page_margin = 0
        self.bankpage.on_message("library", self.library_action)

        for name, tile in (
            ("Library", self.bankpage),
            ("Ladder", self.ladder),
            ("Review", self.review),
            ("Diagrams", self.diagrams),
        ):
            tile.page_margin = 0
            if tile is self.ladder or tile is self.review:
                tile.on_message("qb", self.pick)
            self.win.add_page(name, tile)

        self.show_library()
        self.catalogue()
        self.show_diagram_home()

        desk.show(self.ladder, [
            '<h2>Teaching ladder</h2>',
            '<small>Choose a topic from your library to begin.</small>',
            '<div class="bar">',
            desk.act("Browse library", "library", "act first"),
            desk.act("Saved sets", "saved"),
            '</div>',
        ])

        self.win.show()
        self.win.set_page("Library")

    @property
    def query(self):
        return self.queries.get(self.area, "")

    def library_state(self):
        return SimpleNamespace(area=self.area, query=self.query,
                               format=self.notebook_desk.format)

    def show_library(self):
        """The home page, or one subject, where it was left."""
        field = fields.text(
            "topic-search",
            value=self.query,
            placeholder="Search %s" % (self.area or "topics and stages"),
            live=True,
        )
        present(self.bankpage, home_page.page_html(
            self.rows, self.preferences, field, self.library_state()))
        self.bankpage.run("window.hmBack(%s);" % json.dumps(self.area))

    def refresh_library(self):
        """Update the rows without recreating the search field."""
        self.bankpage.patch("#library-content", home_page.content(
            self.rows, self.preferences, self.library_state()))
        self.bankpage.patch(".hm .tools", home_page.sharing(
            self.rows, self.preferences, self.area,
            self.notebook_desk.format) if self.area else "")

    def search_field(self, key, text, how):
        if key != "topic-search":
            return
        query = text.strip()
        if query == self.query:
            return
        self.queries[self.area] = query
        self.refresh_library()

    def update_preferences(self, change, key):
        updated = deepcopy(self.preferences)
        change(updated, key)
        try:
            library_data.save_preferences(updated)
        except Exception as error:
            console.hud_alert(str(error), "error", 3)
            return False
        self.preferences = updated
        self.refresh_library()
        return True

    def library_action(self, data):
        command = data["command"]
        if command == "clear":
            self.queries[self.area] = ""
            self.bankpage.set_field("topic-search", "")
            self.refresh_library()
            return

        if command == "facts":
            self.facts_desk.open()
            return

        if command == "continue":
            self.topic_desk.resume()
            return

        action, _, key = command.partition(":")
        if action in ("area", "home"):
            self.area = key
            self.show_library()
            return
        if action == "stage":
            key, _, value = key.rpartition(":")
            try:
                number = int(value)
            except ValueError:
                number = 0
            row = self.lookup.get(key)
            if not row or not 1 <= number <= len(row["titles"]):
                console.hud_alert("Stage unavailable", "error")
                return
            self.topic_desk.open(row, stage=number)
            return
        if action == "tier":
            def choose(preferences, value):
                preferences["tier"] = value
            self.update_preferences(choose, key)
            return
        if action == "format":
            self.notebook_desk.choose_format(key)
            return
        if action == "send":
            self.notebook_desk.send(key)
            return
        if key not in self.lookup:
            console.hud_alert("Topic unavailable", "error")
            return

        if action == "pin":
            self.update_preferences(library_data.toggle_pin, key)
        elif action == "open":
            self.topic_desk.open(self.lookup[key])

    def open_ladder(self, key, focus=None, label=None):
        """focus is (first, last) stages, counted from 0, or None for all.
        label says why: "foundation", "higher" or a review. A ladder still
        being typeset gives way to this one."""
        self.focus = focus
        self.focus_label = label or ("review" if focus else "full")
        self.win.set_page("Ladder")

        if (
            self.sheet is not None
            and self.sheet["ladder"] == key
            and self.sheet["version"] == self.lookup[key]["version"]
        ):
            self.show_ladder()
        else:
            try:
                self.load(key, 0)
            except Exception as error:
                self.pending = False
                desk.show(self.ladder, [
                    '<h2>Unable to open ladder</h2>',
                    '<small>%s</small>' % escape(str(error)),
                    desk.act("Return to library", "library"),
                ])
                return

        if self.focus_label != "review":
            self.update_preferences(library_data.remember, key)

    def catalogue(self):
        """Studio calls this after saving stage feedback."""
        events = stage_reviews.events()
        waiting = stage_reviews.waiting(review_queue.ENTRIES, events)
        flagged = stage_reviews.needs_work(events)
        markup = review_page.build(self.rows, waiting, flagged)
        present(self.review, markup, keep=True)

    def send_feedback(self):
        """Put every note and verdict in one file and offer to share it."""
        try:
            path = feedback_file.write(
                {row["key"]: row["title"] for row in self.rows})
        except Exception as error:
            console.hud_alert(str(error), "error", 3)
            return
        if path is None:
            console.hud_alert("Nothing to send yet. Review a stage first.")
            return
        console.open_in(path)

    def show_diagram_home(self):
        self.visual_library.home()

    def stage_tools(self, stage, first, count):
        return self.ink_desk.buttons(stage, first, count)

    def main_tools(self):
        return self.notebook_desk.main()

    def pdf_mode(self, kind):
        """A PDF of the ladder has the same cards inside as GoodNotes."""
        if kind in ("pdf", "share") and self.notebook_desk.with_cards(self.sheet):
            return "lesson"
        return kind

    def sheet_tools(self):
        return (
            '<div class="ink-row"><span class="act ink-switch" id="front-look" '
            'data-qb="front:next">%s</span></div>'
            % front_page.LOOKS[self.front_look()]) + self.notebook_desk.row()

    def file_title(self, sheet):
        """The library's title: five ladders on angles need five names."""
        row = self.lookup.get(sheet["ladder"])
        return row["title"] if row else None

    # ---- Front pages ---------------------------------------------------

    def front_look(self):
        look = self.preferences.get("front_page", front_page.LOOK)
        return look if look in front_page.LOOKS else front_page.LOOK

    def next_front(self):
        """The switch goes round every look, and off."""
        def change(preferences, value):
            preferences["front_page"] = value
        looks = list(front_page.LOOKS)
        now = looks[(looks.index(self.front_look()) + 1) % len(looks)]
        self.update_preferences(change, now)
        self.ladder.patch("#front-look", front_page.LOOKS[self.front_look()])

    def front_source(self, sheet, stages=None, answers=False, guided=False):
        """The front page for these stages of a sheet, or "" for none."""
        row = self.lookup.get(sheet["ladder"])
        if row is None:
            return ""
        first, last = stages or (1, len(sheet["sections"]))
        chosen = sheet["sections"][first - 1:last]
        if len(chosen) < front_page.FEWEST:
            return ""
        row = dict(row, stages=len(chosen),
                   questions=sum(len(group["questions"]) for group in chosen),
                   crossing="" if stages else progression.crossing(sheet))
        under = (["Answers"] if answers else
                 ["Guided lesson"] if guided else [])
        if stages:
            under.append("Stage %d" % first if first == last
                         else "Stages %d to %d" % (first, last))
        main = topic_page.main_colour(row["area"])
        return front_page.source(
            row, self.front_look(), "Set %s" % (sheet["seed"] or "A"),
            ", ".join(under).capitalize(),
            (main, topic_page.wash(main), home_page.GOLD)
            if self.topic_desk.showing_new(sheet) else None)

    def front_page(self, kind):
        """The Studio asks this for each PDF. Its answer keys go without."""
        if kind not in ("pdf", "share"):
            return ""
        focus = self.focus
        return self.front_source(
            self.sheet, (focus[0] + 1, focus[1]) if focus else None,
            guided=self.pdf_mode(kind) == "lesson")

    def pick(self, data):
        item = data["item"]
        kind, _, rest = item.partition(":")

        if kind == "library":
            self.win.set_page("Library")
            return

        if kind == "sendfeedback":
            self.send_feedback()
            return

        if kind == "diagramhome":
            self.show_diagram_home()
            self.win.set_page("Diagrams")
            return

        if kind == "review":
            entry = review_queue.ENTRIES[int(rest)]
            key = entry["ladder"]
            if key not in self.lookup:
                console.hud_alert("Ladder unavailable", "error")
                return
            version = entry.get("version", self.lookup[key]["version"])
            if version != self.lookup[key]["version"]:
                console.hud_alert("This review belongs to another edition")
                return
            self.open_ladder(key, (entry["first"] - 1, entry["last"]))
            return

        if kind == "stage":
            key, number = rest.rsplit(":", 1)
            if key not in self.lookup:
                console.hud_alert("Ladder unavailable", "error")
                return
            number = int(number)
            self.open_ladder(key, (number - 1, number))
            return

        if kind == "saved":
            if self.pending:
                console.hud_alert("Working…")
                return
            self.focus = None
            self.focus_label = "full"
            self.win.set_page("Ladder")
            self.work("saved")
            return

        if kind in ("geo", "frac", "angles", "ratio", "lines",
                    "inspect", "geonote"):
            collections = {
                "geo": "geometry",
                "frac": "fractions",
                "angles": "angles",
                "ratio": "ratio",
                "lines": "lines",
            }
            self.win.set_page("Diagrams")
            if kind in collections:
                self.visual_library.receive({
                    "command": "collection:" + collections[kind]
                })
            else:
                self.show_diagram_home()
            return

        if self.sheet is None:
            self.win.set_page("Library")
            return

        if kind == "ink":
            self.ink_desk.pick(rest)
            return

        if kind == "front":
            self.next_front()
            return

        if kind == "notebook":
            self.notebook_desk.pick(rest)
            return

        super().pick(data)


@on_main_thread
def open_window(bank, rows):
    app = QuestionBank(bank, rows)
    app.win.questionbank_app = app
    return app


def main():
    bank = gcse.build()
    rows = library_data.load_rows(bank)
    return open_window(bank, rows)