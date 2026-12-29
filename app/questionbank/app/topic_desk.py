"""A topic at work: real pages, one question at a time, and what is sent.

Role: run · Part of: questionbank/app

The topic is laid over the library as the window's sheet. topic_page.py draws
it. studio/topic_pages.py makes the pictures, on a background thread, from the
same Typst as the files that are exported.

The page sends these commands:

    library leave return          back to where this was opened from
    tab:ladder tab:worksheets tab:lesson
    next back                     a page, a card or a question, whichever shows
    question:34 page open:9 card:centre stages revisit
    side:1                        the answer is showing (the page did it)
    answers level:hard fresh again
    copy                          the question, or its answer, as ink
    more set:0 part:higher cards:off look:new paper:squared format:pdf
    export stop tool:facts tool:review tool:menu

look:new is the one switch for the new rendering. It is off until the teacher
picks it. Pages, worksheets, answers and exports all follow it together, so the
screen always shows what will be sent. One question by itself, and the teaching
cards on the screen, are always in the new look: they are only ever shown.

Where the teacher was is kept in the library's preferences, and nothing about
any student is. An answer is never showing when a topic is opened again.
"""

import secrets
from types import SimpleNamespace

import console
import editorkit as ek
from editorkit.web import cards, tiles

from questionbank import challenges, facts, ladders, progression, teaching_cards
from questionbank import teaching_plans, worksheets
from studio import output, themed_output, topic_pages, worksheet_output

from . import lesson_folder, library_data, notebook_desk, topic_page
from .ink_desk import question_ink

# ---- Settings (editable) -----------------------------------------------

FIRST_LEVEL = "medium"
FIRST_SHEET = 1              # the worksheet shown until New sheet is tapped
MOST_SHEETS = 999999
PLACE = 1                    # what is kept to come back to. Change it with place


class TopicDesk:
    """app is the QuestionBank application that owns the window."""

    def __init__(self, app):
        self.app = app
        self.tile = tiles.Cards(
            app.win, extra_css=topic_page.CSS, extra_js=topic_page.JS,
            pinch="magnify", pinch_target=".leaf")
        self.tile.page_margin = 0
        self.tile.on_message("topic", self.receive)
        # One job for each kind of picture, so that a fast switch only drops
        # what is no longer wanted.
        self.pages = ek.Job(app.win, self.make_pages, on_done=self.got_pages,
                            on_error=self.no_pages)
        self.single = ek.Job(app.win, self.make_question, on_items=self.got_question,
                             on_error=self.no_question)
        self.send = ek.Job(app.win, self.make_file, on_items=self.told,
                           on_done=self.made_file, on_error=self.no_file)
        self.copying = ek.Job(app.win, self.make_copy, on_done=self.copied,
                              on_error=self.not_copied)
        app.win.on("page", lambda window, name: self.put_away())
        self.row = self.sheet = None
        self.kept = {}           # what is being shown -> its screens
        self.pictures = {}       # (sheet id, stage) -> its questions' pictures

    # ---- Opening and closing -------------------------------------------

    def open(self, row, stage=None, place=None):
        """stage opens at that stage's page. place is one that was kept."""
        place = place or {}
        self.row = row
        self.tab, self.view = place.get("tab", "ladder"), "ladder"
        self.part, self.cards = place.get("part", "full"), True
        self.seed = place.get("seed", 0)
        self.sheets = {self.level_for(place.get("level")): place.get("sheet", 1)}
        self.answers = {"ladder": False, "worksheets": False}
        self.at = {}                     # what is being shown -> which screen
        self.number, self.side = None, 0
        self.failed, self.note, self.trail = "", "", []
        self.build()
        self.wanted = stage or place.get("stage")
        if place.get("question") in self.home:
            self.number = place["question"]
            self.view = "question" if self.tab == "ladder" else "ladder"
        self.app.update_preferences(library_data.remember, row["key"])
        self.show()
        self.app.win.show_sheet(self.tile)

    def resume(self):
        """Open what was open last. A ladder that has changed since opens at
        its beginning, because the same number may be another question now."""
        place = self.app.preferences.get("place") or {}
        row = self.app.lookup.get(place.get("key"))
        if row is None or place.get("v") != PLACE:
            console.hud_alert("That topic is not here any more", "error")
            return
        if place.get("version") != row["version"]:
            console.hud_alert("This ladder has changed. Opening it from the start")
            place = {}
        self.open(row, place=place)

    def again(self):
        """Back here from a tool, just as it was."""
        self.show()
        self.app.win.show_sheet(self.tile)

    def put_away(self):
        if self.app.win.sheet is self.tile:
            self.app.win.close_sheet()
            self.app.refresh_library()

    def keep_place(self):
        """Quietly. The library is drawn again when the topic closes."""
        screen = self.screen()
        stage = self.stage_now(screen)
        self.app.preferences["place"] = {
            "v": PLACE, "key": self.row["key"], "version": self.row["version"],
            "tab": self.tab, "seed": self.seed, "part": self.part, "stage": stage,
            "question": self.number if self.view == "question" else None,
            "level": self.level, "sheet": self.sheet_number}
        try:
            library_data.save_preferences(self.app.preferences)
        except Exception as error:
            print("The place was not kept:", error)

    # ---- What is being shown -------------------------------------------

    @property
    def key(self):
        return self.row["key"]

    @property
    def new(self):
        return self.app.preferences.get("new_look", True) is True

    def showing_new(self, sheet):
        """Whether this set is about to be sent from here, in the new look."""
        return self.new and sheet is self.sheet

    @property
    def notebook(self):
        return self.app.notebook_desk

    def level_for(self, saved):
        offered = worksheets.levels(self.row["key"])
        saved = saved or self.app.preferences.get("worksheet_level", FIRST_LEVEL)
        return saved if saved in offered or not offered else offered[0]

    @property
    def level(self):
        return self.level_for(None)

    @property
    def sheet_number(self):
        return self.sheets.get(self.level, FIRST_SHEET)

    @property
    def stages(self):
        """(first, last) counted from 1, or None for the whole ladder."""
        if self.part == "full":
            return None
        first, last = progression.placed(
            self.key, self.row["version"]).bounds(self.part)
        return first + 1, last

    @property
    def parts(self):
        plan = progression.placed(self.key, self.row["version"])
        return bool(plan and plan.has_foundation and plan.has_higher)

    def build(self):
        self.sheet = ladders.build(self.app.bank, self.key, self.seed)
        self.home = topic_pages.stage_of(self.sheet)
        first, last = self.stages or (1, len(self.sheet["sections"]))
        self.numbers = [n for n, stage in self.home.items()
                        if first <= stage <= last]
        if self.number not in self.numbers:
            self.number = None

    def showing(self):
        """A key for the pages wanted now. It has everything that would make
        them different, so that a late or older picture is never shown."""
        if self.tab == "worksheets":
            return ("worksheet", self.key, self.level, self.sheet_number,
                    self.answers["worksheets"], self.new)
        return ("ladder", self.sheet["id"], self.stages, self.cards,
                self.answers["ladder"], self.new)

    def screens(self):
        return self.kept.get(self.showing())

    def index(self):
        return self.at.get(self.showing(), 0)

    def screen(self):
        found = self.screens()
        return found[min(self.index(), len(found) - 1)] if found else None

    def stage_now(self, screen=None):
        if self.view == "question" and self.number:
            return self.home[self.number]
        kind, shown = screen or ("", None)
        if kind == "page" and shown.stages:
            return shown.stages[0]
        return getattr(self, "wanted", None)

    # ---- Drawing the page ----------------------------------------------

    def show(self, keep=False):
        """Draw what is wanted, and start making it if it is not there."""
        self.side = 0
        if self.view in ("ladder",) and self.tab != "lesson" and not self.screens():
            self.failed = ""
            self.pages.start(self.showing(), self.sheet, self.stages, self.cards)
        if self.view == "stages" and not self.whole():
            self.pages.start(*self.whole_key())
        if self.view == "question":
            self.single.start(self.sheet, self.home[self.number])
        self.draw(keep)
        if self.view in ("ladder", "question"):
            self.keep_place()

    def draw(self, keep=False):
        page = cards.Page()
        html = topic_page.page_html(self.state())
        if keep:                         # the middle stays where it was
            html = html.replace("<main ", '<main data-keep="1" ', 1)
        page.parts.append(html)
        self.tile.show(page, keep_scroll=keep)

    def state(self):
        found = self.screens()
        view = self.view
        if view == "ladder":
            view = self.tab
        s = SimpleNamespace(
            view=view, tab=self.tab, title=self.row["title"], area=self.row["area"],
            main=topic_page.main_colour(self.row["area"]), seed=self.seed,
            part=self.part, answers=self.answers.get(self.tab, False),
            format=self.notebook.format, note=self.note, busy=self.send.running,
            failed=self.failed, screen=None, index=self.index(),
            count=len(found or ()), number=self.number, new=self.new,
            level=self.level, levels=worksheets.levels(self.key),
            sheet=self.sheet_number,
            animation_count=self.animation_count(),
            motion=self.app.preferences.get("teaching_motion") is True)
        if view in ("ladder", "worksheets") and found:
            s.screen = self.dressed(self.screen())
        elif view == "question":
            s.stage = self.home[self.number]
            s.first, s.last = self.numbers[0], self.numbers[-1]
            s.has_card, s.can_copy = bool(self.nearest()), question_ink is not None
            made = self.pictures.get((self.sheet["id"], s.stage))
            s.pictures = made and [topic_pages.data_uri(path) for path in made[
                self.number - min(n for n, at in self.home.items()
                                  if at == s.stage)]]
        elif view == "example":
            s.card = self.dressed(("card", self.revisited))[1]
        elif view == "stages":
            s.stage, s.entries = self.stage_now(self.screen()), self.entries()
        elif view == "lesson":
            s.parts = self.contents()
        elif view == "more":
            s.has_parts = self.parts
            s.has_cards = bool(teaching_plans.plan_for(self.sheet))
            s.cards, s.paper = self.cards, self.notebook.names()
            s.tools = self.tools()
        return s

    def dressed(self, screen):
        kind, shown = screen
        if kind == "page":
            return kind, SimpleNamespace(
                src=topic_pages.data_uri(shown.picture), questions=shown.questions)
        key, faces = shown
        every = topic_pages.card_faces(key, topic_pages.topic_of(self.sheet))
        names = teaching_cards.faces(key)
        return kind, SimpleNamespace(
            key=key, faces=[every[names.index(face)] for face in faces])

    # ---- Making pictures -----------------------------------------------

    def make_pages(self, run, showing, sheet, stages, with_cards):
        """Runs on a background thread, so it never touches the window."""
        kind, answers, new = showing[0], showing[-2], showing[-1]
        if kind == "worksheet":
            path = self.worksheet(showing[2], showing[3], answers, new)
            pages = topic_pages.worksheet_pages(path)
        elif answers:
            pages = topic_pages.answers(sheet, new, stages)
        else:
            return showing, topic_pages.open_pages(
                sheet, new, stages, with_cards).screens
        return showing, [("page", page) for page in pages]

    def got_pages(self, result):
        showing, screens = result
        self.kept[showing] = screens
        if len(self.kept) > 12:
            self.kept.pop(next(iter(self.kept)))
        if showing not in self.at:
            self.at[showing] = self.first_screen(screens)
        if self.view in ("ladder", "stages") and (
                showing == self.showing() or self.view == "stages"):
            self.draw(keep=True)

    def first_screen(self, screens):
        """Where to open: at the stage wanted, or else at the beginning."""
        wanted = self.home.get(self.number) or getattr(self, "wanted", None)
        for index, (kind, shown) in enumerate(screens):
            if kind == "page" and wanted and wanted in shown.stages:
                return index
        return 0

    def no_pages(self, trace):
        print(trace)
        self.failed = trace.strip().splitlines()[-1][:180]
        self.draw()

    def make_question(self, run, sheet, stage):
        """This stage, then the one after it, ready for the next swipe."""
        last = len(sheet["sections"])
        for number in (stage, stage + 1):
            if number > last or run.cancelled:
                return
            if (sheet["id"], number) not in self.pictures:
                run.put((sheet["id"], number,
                         topic_pages.question_pictures(sheet, number)))

    def got_question(self, items):
        for name, stage, made in items:
            self.pictures[name, stage] = made
            if self.view == "question" and name == self.sheet["id"] and (
                    stage == self.home[self.number]):
                self.failed = ""
                self.draw(keep=True)

    def no_question(self, trace):
        print(trace)
        if self.view == "question" and (
                self.sheet["id"], self.home[self.number]) not in self.pictures:
            self.failed = trace.strip().splitlines()[-1][:180]
            self.draw()

    # ---- Stages and cards ----------------------------------------------

    def whole_key(self):
        """The ladder's own pages, even while its answers are showing."""
        showing = ("ladder", self.sheet["id"], self.stages, self.cards, False,
                   self.new)
        return showing, self.sheet, self.stages, self.cards

    def whole(self):
        return self.kept.get(self.whole_key()[0])

    def entries(self):
        """Stages and cards in teaching order. Only a card's question shows."""
        def card(key, where):
            return SimpleNamespace(
                kind="card", key=key, where=where,
                title=teaching_cards.BY_KEY[key].title,
                front=topic_pages.card_faces(
                    key, topic_pages.topic_of(self.sheet))[0])
        small = {}
        for kind, page in self.whole() or ():
            if kind == "page":
                for stage in page.stages:
                    small.setdefault(stage, page.small)
        plan = teaching_plans.plan_for(self.sheet)
        places = plan.places if plan else ()
        first, last = self.stages or (1, len(self.sheet["sections"]))
        out = []
        for stage in range(first, last + 1):
            out += [card(p.card, "  ·  Before stage %d" % stage) for p in places
                    if p.stage == stage and p.side == "before"]
            out.append(SimpleNamespace(
                kind="stage", number=stage,
                title=self.sheet["sections"][stage - 1]["title"],
                tier=topic_page.tier_words(self.key, self.row["version"], stage),
                small=topic_pages.data_uri(small[stage]) if stage in small else "",
                questions=[n for n, home in self.home.items() if home == stage]))
            out += [card(p.card, "  ·  After stage %d" % stage) for p in places
                    if p.stage == stage and p.side == "after"]
        out += [card(p.card, "  ·  Revision") for p in places
                if p.side == "revision" and first <= p.stage <= last]
        return out

    def nearest(self):
        """The teaching card that a question follows, or else the first one."""
        plan = teaching_plans.plan_for(self.sheet)
        if not plan or not self.number:
            return None
        stage = self.home[self.number]
        before = [p for p in plan.places if p.stage < stage or (
            p.stage == stage and p.side == "before")]
        place = max(before, key=lambda p: p.stage) if before else None
        return place and (place.card, teaching_cards.faces(place.card))

    def go_to_stage(self, stage):
        """Its full page, whatever was showing."""
        self.view, self.tab = "ladder", "ladder"
        self.answers["ladder"] = False
        self.wanted, self.number = stage, None
        found = self.screens()
        if found:
            self.at[self.showing()] = self.first_screen(found)
        self.show()

    # ---- Buttons -------------------------------------------------------

    def receive(self, data):
        command, _, value = data["command"].partition(":")
        if command == "side":
            self.side = int(value)
            return
        if command == "stop":
            self.send.cancel()
            self.say("Stopped")
            return
        action = getattr(self, "on_" + command, None)
        if action is None:
            console.hud_alert("Nothing to do for " + command, "error")
        elif value:
            action(value)
        else:
            action()

    def on_library(self):
        self.put_away()

    def on_leave(self):
        """Out of Stages or More, to what was there before."""
        self.view = self.trail.pop() if self.trail else "ladder"
        self.show()

    def on_return(self):
        self.view = "question"
        self.show()

    def on_tab(self, tab):
        self.tab, self.view, self.failed = tab, "ladder", ""
        self.show()

    def on_again(self):
        self.show()

    def on_stages(self):
        if self.view != "stages":
            self.trail.append(self.view)
        self.view = "stages"
        self.show()
        stage = self.stage_now(self.screen())
        if stage:
            self.tile.run("(function(){var n=document.getElementById('tp-stage-%d');"
                          "if(n)n.scrollIntoView({block:'center'});})()" % stage)

    def on_more(self):
        if self.view != "more":
            self.trail.append(self.view)
        self.view = "more"
        self.show()

    def on_open(self, stage):
        self.trail = []
        self.go_to_stage(int(stage))

    def on_page(self):
        self.go_to_stage(self.home[self.number])

    def on_question(self, number):
        self.trail, self.tab, self.view = [], "ladder", "question"
        self.number, self.failed = int(number), ""
        self.show()

    def on_card(self, key):
        """A card from the stage list: its own page of the ladder, or by
        itself when it is kept for revision or the cards are left out."""
        for index, (kind, shown) in enumerate(self.whole() or ()):
            if kind == "card" and shown[0] == key:
                self.trail, self.tab, self.view = [], "ladder", "ladder"
                self.answers["ladder"] = False
                self.at[self.showing()] = index
                self.show()
                return
        self.number = self.number or self.numbers[0]
        self.revisited, self.view = (key, teaching_cards.faces(key)), "example"
        self.show()

    def on_revisit(self):
        self.revisited, self.view = self.nearest(), "example"
        self.show()

    def step(self, way):
        if self.view == "question":
            self.step_question(way)
            return
        found = self.screens()
        if self.view == "ladder" and found and (
                0 <= self.index() + way < len(found)):
            self.at[self.showing()] = self.index() + way
            self.number = None
            self.show()

    def step_question(self, way):
        """To the next question. A teaching card between two stages comes
        first, and going on from it reaches the question."""
        here, there = self.number, self.number + way
        if there not in self.numbers:
            return
        if self.home[here] != self.home[there] and self.cards:
            later = max(self.home[here], self.home[there])
            for index, (kind, shown) in enumerate(self.whole() or ()):
                if kind == "card" and any(
                        p.card == shown[0] and p.stage == later and p.side == "before"
                        for p in teaching_plans.plan_for(self.sheet).places):
                    self.revisited, self.between = shown, there
                    self.view = "between"
                    self.show_between(index)
                    return
        self.number = there
        self.show()

    def show_between(self, index):
        """The card on its own page of the ladder, where next goes on."""
        self.view, self.tab = "ladder", "ladder"
        self.at[self.showing()] = index
        self.show()

    def on_next(self):
        self.pass_card(1) or self.step(1)

    def on_back(self):
        self.pass_card(-1) or self.step(-1)

    def pass_card(self, way):
        """From a card that came between two questions, on to the question."""
        there = getattr(self, "between", None)
        self.between = None
        if there is None or self.view != "ladder" or self.tab != "ladder":
            return False
        kind, shown = self.screen() or ("", None)
        if kind != "card" or shown != self.revisited:
            return False
        forward = self.home[there] >= max(
            p.stage for p in teaching_plans.plan_for(self.sheet).places
            if p.card == shown[0])
        self.number = there if (way > 0) == forward else (
            there - 1 if forward else there + 1)
        self.view = "question"
        self.show()
        return True

    def on_answers(self):
        """The same set, or the same worksheet, with its answers."""
        stage = self.stage_now(self.screen())
        self.answers[self.tab] = not self.answers[self.tab]
        self.wanted = stage
        self.failed = ""
        found = self.screens()
        if found and self.tab == "ladder" and stage:
            self.at[self.showing()] = self.first_screen(found)
        self.show()

    def on_level(self, level):
        def change(preferences, value):
            preferences["worksheet_level"] = value
        self.app.update_preferences(change, level)
        self.failed = ""
        self.show()

    def on_fresh(self):
        self.sheets[self.level] = secrets.randbelow(MOST_SHEETS) + 1
        self.answers["worksheets"] = False
        self.failed = ""
        self.show()

    def on_set(self, seed):
        self.seed = (secrets.randbelow(MOST_SHEETS) + 1 if seed == "new"
                     else int(seed))
        self.begin_again()

    def on_part(self, part):
        self.part = part
        self.begin_again()

    def on_cards(self, value):
        self.cards = value == "on"
        self.begin_again()

    def on_look(self, value):
        def change(preferences, value):
            preferences["new_look"] = value
        self.app.update_preferences(change, value == "new")
        self.begin_again()

    def begin_again(self):
        """The same stage, in whatever was just chosen."""
        self.wanted = self.stage_now(self.screen()) or self.wanted
        self.view, self.trail, self.failed = "ladder", [], ""
        self.build()
        self.show()

    def on_paper(self, which):
        self.notebook.switch(which)
        self.draw(keep=True)

    def animation_count(self):
        if (self.notebook.format != "goodnotes" or not self.cards or
                self.tab not in ("ladder", "lesson") or
                (self.tab == "ladder" and self.answers["ladder"])):
            return 0
        from studio.motion.registry import count
        return count(self.sheet, self.stages)

    def on_motion(self, value):
        if not self.animation_count() or self.send.running:
            return

        def save(preferences, enabled):
            preferences["teaching_motion"] = enabled
        self.app.update_preferences(save, value == "on")
        self.draw(keep=True)

    def on_format(self, value):
        self.notebook.choose_format(value)
        self.draw(keep=True)

    # ---- Other tools ---------------------------------------------------

    def tools(self):
        out = []
        if self.key in facts.CARDS:
            out.append(("Facts card", "Read it, practise it or share it",
                        "tool:facts"))
        out += [("Review and feedback", "Stage notes, saved sets and front pages",
                 "tool:review"),
                ("Earlier ladder menu", "The menu this page replaces",
                 "tool:menu")]
        return out

    def on_tool(self, name):
        self.put_away()
        if name == "facts":
            self.app.facts_desk.read(self.row, "topic")
        elif name == "menu":
            self.app.worksheet_desk.open(self.row)
        else:
            bounds = self.stages
            self.app.open_ladder(self.key, bounds and (bounds[0] - 1, bounds[1]),
                                 self.part)

    # ---- What a lesson has in it ---------------------------------------

    def request(self, answers=False):
        """What output.prepare needs, and the front page to go with it."""
        guided = self.cards and self.notebook.ready and bool(
            teaching_plans.plan_for(self.sheet)) and not answers
        last = (self.stages or (0, len(self.sheet["sections"])))[1]
        whole = last == len(self.sheet["sections"])
        request = {
            "sheet": self.sheet, "title": self.row["title"],
            "mode": "key" if answers else "guided" if guided else "pdf",
            "grades": True, "stages": self.stages,
            "ending": challenges.ending(self.key, self.seed) if whole else []}
        front = self.app.front_source(self.sheet, self.stages, answers=answers,
                                      guided=guided)
        return request, front

    def lesson(self):
        request, front = self.request()
        return {"request": request, "front": front, "row": dict(self.row),
                "number": self.sheet_number, "new": self.new}

    def contents(self):
        """The documents of the folder that Export lesson makes, by name."""
        about = {
            "Guided ladder": ("Questions with teaching cards in place", "tab:ladder"),
            "Ladder": ("Every question of this set", "tab:ladder"),
            "Cards and facts": ("Reference material for this topic", ""),
            "Facts card": ("The key facts on one page", ""),
            "Teaching cards": ("Every card, to print or display", ""),
            "Worksheet answers": ("For all the worksheets above", "")}
        out = []
        for name in lesson_folder.names(
                self.app.bank, self.lesson(), self.notebook.format != "goodnotes"):
            words = about.get(name)
            if words is None:            # a worksheet, or its answers
                level = name.split()[0].lower()
                words = ("Sheet %d" % self.sheet_number, "sheet:" + level)
            out.append(SimpleNamespace(name=name, about=words[0], command=words[1]))
        return out

    def on_sheet(self, level):
        self.tab = "worksheets"
        self.on_level(level)

    # ---- Sending -------------------------------------------------------

    def worksheet(self, level, number, answers, new):
        """The path of the PDF, which is both what shows and what is sent."""
        request = {"ladder": self.key, "title": self.row["title"],
                   "level": level, "number": number}
        if new:
            return themed_output.worksheet(self.app.bank, request, answers)
        return worksheet_output.prepare(self.app.bank, request, answers=answers)

    def on_export(self):
        if self.copying.running:
            console.hud_alert("Still writing the last one…")
            return
        ink = self.notebook.to_goodnotes
        if self.tab == "lesson":
            what = "lesson", self.lesson()
        elif self.tab == "worksheets":
            what = "worksheet", (self.level, self.sheet_number,
                                 self.answers["worksheets"])
        else:
            what = "ladder", self.request(self.answers["ladder"]) + (
                self.answers["ladder"],)
        self.note = "Making it…"
        look = self.notebook.look()
        if (ink and self.app.preferences.get("teaching_motion") is True
                and self.animation_count()):
            look = dict(look, motion=True)
        self.send.start(what, ink, self.new, look)
        self.draw(keep=True)

    def make_file(self, run, what, ink, new, look):
        """(path, characters left out, documents that failed). Runs on a
        background thread."""
        kind, details = what
        if kind == "lesson":
            look = dict(look)
            details = dict(details, motion=ink and look.pop("motion", False))
            return lesson_folder.make(run, self.app.bank, details, look, not ink)
        if kind == "worksheet":
            level, number, answers = details
            if new and ink:
                return themed_output.worksheet_ink(self.app.bank, {
                    "ladder": self.key, "title": self.row["title"],
                    "level": level, "number": number}, answers) + ((),)
            path = self.worksheet(level, number, answers, new)
            written = notebook_desk.write(run, path, look) if ink else (path, ())
            return written and tuple(written) + ((),)
        request, front, answers = details
        if new:
            options = {"motion": True} if ink and look.get("motion") else {}
            return themed_output.ladder(request, front, answers, ink, **options) + ((),)
        if ink:
            written = self.notebook.work(run, request, look, front)
            return written and tuple(written) + ((),)
        if request["mode"] == "guided":
            request = dict(request, mode="lesson")
        return output.prepare(front="" if answers else front, **request), (), ()

    def told(self, messages):
        self.note = "Writing %s…" % messages[-1]
        self.tile.patch("#tp-note", self.note)

    def say(self, words):
        self.note = words
        self.draw(keep=True)

    def made_file(self, result):
        self.say("")
        if result is None:
            return
        path, missing, failed = result
        if failed:
            console.hud_alert("Not made: " + ", ".join(failed), "error", 4)
        notebook_desk.deliver((path, missing))

    def no_file(self, trace):
        print(trace)
        self.say("")
        console.hud_alert(trace.strip().splitlines()[-1][:160], "error", 4)

    # ---- Copying one question ------------------------------------------

    def on_copy(self):
        if self.copying.running or self.send.running:
            console.hud_alert("Still writing the last one…")
            return
        answer = self.side == 1
        console.hud_alert("Writing %s…" % (
            "the answer" if answer else "Q%d" % self.number), "", .8)
        self.copying.start(self.sheet, self.home[self.number], self.number, answer)

    def make_copy(self, run, sheet, stage, number, answer):
        from goodink.clipboard import copy_strokes
        first = min(n for n, at in self.home.items() if at == stage)
        strokes, size, missing = themed_output.question_ink(
            sheet, stage, number - first, answer)
        if not run.cancelled:
            copy_strokes(strokes, size)
        return number, answer, missing

    def copied(self, result):
        number, answer, missing = result
        what = "Q%d%s copied" % (number, " answer" if answer else "")
        if missing:
            console.hud_alert("%s, but without: %s" % (
                what, " ".join(missing)), "error", 3)
        else:
            console.hud_alert(what + " as ink. Paste it in GoodNotes", "success", 1.5)

    def not_copied(self, trace):
        print(trace)
        console.hud_alert(trace.strip().splitlines()[-1][:160], "error", 4)
