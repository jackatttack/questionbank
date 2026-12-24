"""Shared visual library controller for QuestionBank and its inspection lab.

Role: present · Part of: questionbank/app

Each window owns its artwork cache. Visual feedback is persistent
and independent of teaching-stage review.
"""

import secrets
import traceback

import console
from editorkit.web import cards, fields, tiles
from studio import diagram_gallery

from . import visual_feedback as feedback
from . import visual_page
from .visual_cache import VisualCache


class VisualLibrary:
    def __init__(self, win, rows):
        self.win = win
        self.cache = VisualCache(rows)
        self.records, damaged = feedback.read_log()
        self.collection = ""
        self.items = []
        self.index = 0
        self.seed = 0
        self.mode = "support"

        self.tile = tiles.Cards(
            win,
            extra_css=diagram_gallery.CSS + visual_page.CSS,
            extra_js=visual_page.JS,
        )
        self.tile.page_margin = 0
        self.tile.on_message("visual", self.receive)
        self.tile.on_field(lambda key, value, how: None)

        if damaged:
            console.hud_alert("Some feedback records need inspection", "error")

    def home(self):
        self.show(visual_page.home(self.records))

    def show(self, markup, keep=False):
        page = cards.Page()
        page.parts.append(markup)
        self.tile.show(page, keep_scroll=keep)

    def load(self):
        self.items = self.cache.load(
            self.collection, self.seed, self.mode
        )

    def gallery(self):
        self.show(visual_page.collection_page(
            self.collection, self.items, self.records, self.seed
        ))

    def inspect(self, keep=False):
        item = self.items[self.index]
        field = fields.area(
            "visual-comment",
            placeholder="What would you like to change or remember?",
        )
        self.show(visual_page.inspect_page(
            item, self.index, len(self.items), self.records, field
        ), keep=keep)

    def receive(self, data):
        try:
            self.action(data)
        except Exception as error:
            traceback.print_exc()
            console.hud_alert(str(error), "error", 3)

    def action(self, data):
        command = data["command"]
        action, _, argument = command.partition(":")

        if action == "home":
            self.home()

        elif action == "collection":
            items = self.cache.load(argument, 0, "support")
            self.collection = argument
            self.seed = 0
            self.mode = "support"
            self.index = 0
            self.items = items
            self.gallery()

        elif action == "inspect":
            index = int(argument)
            if not 0 <= index < len(self.items):
                raise ValueError("Illustration unavailable")
            self.index = index
            self.inspect()

        elif action == "back":
            self.gallery()

        elif action in ("previous", "next"):
            step = 1 if action == "next" else -1
            self.index = (self.index + step) % len(self.items)
            self.inspect()

        elif action in ("fresh", "seta", "another"):
            seed = (
                0 if action == "seta"
                else secrets.randbelow(999999) + 1
            )
            items = self.cache.load(self.collection, seed, self.mode)
            self.seed = seed
            self.items = items
            if action == "another":
                self.inspect()
            else:
                self.gallery()

        elif action == "mode":
            if argument == self.mode:
                return
            items = self.cache.load(self.collection, self.seed, argument)
            self.mode = argument
            self.items = items
            self.inspect()

        elif action in ("feedback", "loved", "removal"):
            self.show(visual_page.feedback_page(self.records, action))

        elif action == "save":
            item = self.items[self.index]
            event = feedback.record(
                item["reference"],
                argument,
                data.get("note", ""),
                snapshot={
                    "svg": item["svg"],
                    "caption": item["caption"],
                    "origin": item["origin"],
                    "status": item["status"],
                },
            )
            if event is None:
                console.hud_alert("Enter a comment first")
                return

            self.records.append(event)
            self.inspect(keep=True)
            self.tile.set_field("visual-comment", "")
            console.hud_alert(feedback.LABELS[argument])