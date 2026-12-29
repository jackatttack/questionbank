"""Send a whole ladder or worksheet to GoodNotes, written by hand.

Role: run · Part of: questionbank/app

The switch between PDF and GoodNotes (export_choice.py) decides what all of
these make. This desk keeps it, and the other pages ask it.

The Ladder page has two main buttons, Export ladder and Lesson folder. Its
answers, and the switches for the look, are folded under More. The stages,
grades and set are those on the page, as for its PDFs. The worksheet menu uses the same look and the same writer, on
its own background thread (worksheet_desk.py).

Lesson folder makes the ladder, its facts card and a worksheet at each level
as one folder (lesson_folder.py).

A ladder whose teaching cards have been placed (teaching_plans.py) is sent
with them inside it, and so is its PDF. One switch leaves them out of both.
Any other ladder is sent as it always was.

The Library sends a whole group, such as Number or the pinned ladders, as
one folder: each is made in turn, and GoodNotes is offered them all at once.

Like the ink buttons, none of this is shown without the goodink project.
"""

import secrets
import shutil
import tempfile
from pathlib import Path

import console
import editorkit as ek

from questionbank import challenges, ladders, teaching_plans
from studio import library, output

from . import catalogue_data, export_choice, library_data

from .ink_desk import question_ink

if question_ink is not None:
    from studio import guided_lesson, notebook

    from . import lesson_folder

# ---- Settings (editable) -----------------------------------------------

SQUARED = False          # until the teacher picks another look
HIGHLIGHT = True
CARDS = True             # teaching cards inside a ladder that has them
MOST_SHEETS = 999999     # worksheet numbers run from 1 to this


def write(run, pdf, look, vectors=False, tell=None, **where):
    """(path, missing), or None if stopped. For a background thread."""
    def progress(done, total):
        if tell is not None:
            tell("page %d of %d" % (done, total))
        return not run.cancelled
    return notebook.make(pdf, progress=progress, vectors=vectors,
                         **look, **where)


def deliver(written):
    """Offer the finished document to GoodNotes and other apps."""
    path, missing = written
    if missing:
        console.hud_alert("Left out: " + " ".join(missing), "error", 3)
    console.open_in(path)


class NotebookDesk:
    """app is the QuestionBank application that owns the window."""

    def __init__(self, app):
        self.app = app
        self.job = ek.Job(app.win, self.work, on_items=self.told,
                          on_done=self.finished, on_error=self.stopped)
        self.lesson = ek.Job(app.win, self.work_lesson, on_items=self.told,
                             on_done=self.lesson_made, on_error=self.stopped)
        self.group = ek.Job(app.win, self.work_group, on_items=self.told_group,
                            on_done=self.sent, on_error=self.stopped_group)
        self.sending = None              # the group's name while it runs
        if callable(getattr(app.win, "on", None)):
            app.win.on("close", self.closed)

    # ---- PDF or GoodNotes ----------------------------------------------

    @property
    def to_goodnotes(self):
        return self.ready and export_choice.chosen(
            self.app.preferences) == "goodnotes"

    @property
    def format(self):
        """What the switch says now, or "" when there is nothing to choose."""
        return export_choice.chosen(self.app.preferences) if self.ready else ""

    def choose_format(self, value):
        """Any page can change it. The Ladder page is put right from here."""
        if value not in dict(export_choice.FORMATS):
            return

        def change(preferences, value):
            preferences["export_format"] = value
        self.app.update_preferences(change, value)
        ladder, folder = self.contents()
        self.app.ladder.patch_many([
            ("#format-choice", export_choice.buttons(
                "qb", "notebook:format:", self.format)),
            ("#main-ladder", ladder), ("#main-lesson", folder)])

    # ---- The look ------------------------------------------------------

    @property
    def ready(self):
        return question_ink is not None

    def look(self):
        saved = self.app.preferences
        return {"squared": saved.get("notebook_squared", SQUARED),
                "highlight": saved.get("notebook_highlight", HIGHLIGHT)}

    def names(self):
        """What the two switches say now."""
        look = self.look()
        return ("Squared paper" if look["squared"] else "Plain paper",
                "Highlighter on" if look["highlight"] else "Highlighter off")

    def switch(self, which):
        """which is "squared", "highlight" or "cards"."""
        def change(preferences, value):
            preferences["notebook_" + which] = value
        now = self.cards_on() if which == "cards" else self.look()[which]
        self.app.update_preferences(change, not now)

    def cards_on(self):
        return self.app.preferences.get("notebook_cards", CARDS)

    def cards_name(self):
        return "Cards on" if self.cards_on() else "Cards off"

    def with_cards(self, sheet):
        """Whether this ladder is sent, or made a PDF, with cards inside."""
        return bool(self.ready and sheet and self.cards_on()
                    and teaching_plans.plan_for(sheet))

    # ---- The Ladder page -----------------------------------------------

    def main(self):
        """The two buttons a lesson needs, or "" without the handwriting."""
        if not self.ready:
            return ""
        return export_choice.switch("qb", "notebook:format:", self.format) + (
            '<div class="main-tools">'
            '<span class="act first" data-qb="notebook:ladder">Export ladder'
            '<small id="main-ladder">%s</small></span>'
            '<span class="act first" data-qb="notebook:lesson">Lesson folder'
            '<small id="main-lesson">%s</small></span></div>' % self.contents())

    def contents(self):
        """What the two buttons say is in them."""
        if not self.with_cards(self.sheet()):
            return ("The whole ladder, %s" % (
                        "for GoodNotes" if self.to_goodnotes else "as a PDF"),
                    "Ladder, facts card and 3 worksheets")
        count = len(teaching_plans.inside(self.plan()))
        return ("With %d teaching card%s inside" % (
                    count, "" if count == 1 else "s"),
                "Ladder, all the cards and facts, 3 worksheets")

    def row(self):
        """What is folded under More: the rest, and how pages look."""
        if not self.ready:
            return ""
        paper, titles = self.names()
        cards = ('<span class="act ink-switch" id="notebook-cards" '
                 'data-qb="notebook:cards">%s</span>' % self.cards_name()
                 if self.plan() else "")
        return (
            '<div class="ink-row"><span class="ink-name">✎ GoodNotes</span>'
            '<span class="act" data-qb="notebook:answers">Answers</span></div>'
            '<div class="ink-row">' + cards +
            '<span class="act ink-switch" id="notebook-squared" '
            'data-qb="notebook:squared">%s</span>'
            '<span class="act ink-switch" id="notebook-highlight" '
            'data-qb="notebook:highlight">%s</span></div>' % (paper, titles))

    def sheet(self):
        return getattr(self.app, "sheet", None)

    def plan(self):
        """Where this ladder's teaching cards go, or None if none are placed."""
        sheet = self.sheet()
        return teaching_plans.plan_for(sheet) if sheet else None

    def pick(self, value):
        if value in ("squared", "highlight"):
            self.switch(value)
            paper, titles = self.names()
            self.app.ladder.patch_many([("#notebook-squared", paper),
                                        ("#notebook-highlight", titles)])
        elif value == "cards":
            self.switch(value)
            ladder, folder = self.contents()
            self.app.ladder.patch_many([("#notebook-cards", self.cards_name()),
                                        ("#main-ladder", ladder),
                                        ("#main-lesson", folder)])
        elif value.startswith("format:"):
            self.choose_format(value[len("format:"):])
        elif self.busy():
            console.hud_alert("Still writing the last one…")
        elif value == "ladder" and not self.to_goodnotes:
            self.app.pick({"item": "share"})     # the Studio makes its PDFs
        else:
            self.say("Setting the pages…")
            focus = self.app.focus
            stages = (focus[0] + 1, focus[1]) if focus else None
            guided = (value in ("ladder", "lesson")
                      and self.with_cards(self.app.sheet))
            front = self.app.front_source(
                self.app.sheet, stages, answers=value == "answers",
                guided=guided)
            request = {
                "sheet": self.app.sheet,
                "title": self.app.file_title(self.app.sheet),
                "mode": ("key" if value == "answers" else
                         "guided" if guided else "pdf"),
                "grades": self.app.show_grades,
                "stages": stages,
                "ending": self.app.closing_problems()}
            motion = (guided and self.to_goodnotes and
                      self.app.preferences.get("teaching_motion") is True)
            if value == "lesson":
                self.lesson.start({
                    "motion": motion,
                    "request": request, "front": front,
                    "row": dict(self.app.lookup[self.app.sheet["ladder"]]),
                    "number": secrets.randbelow(MOST_SHEETS) + 1},
                    self.look(), not self.to_goodnotes)
            else:
                self.job.start(request, dict(self.look(), motion=True) if motion else self.look(), front)

    def work(self, run, request, look, front):
        """Runs on a background thread, so it never touches the window."""
        pdf = output.prepare(**request)
        vectors = request["sheet"]["ladder"].startswith("vector")
        cards = guided_lesson.gaps(request["sheet"], request["stages"]) \
            if request["mode"] == "guided" else ()
        return write(run, pdf, look, vectors, run.put, front=front, cards=cards)

    def work_lesson(self, run, lesson, look, as_pdf=False):
        return lesson_folder.make(run, self.app.bank, lesson, look, as_pdf)

    def lesson_made(self, result):
        self.say("")
        if result is None:
            return
        path, missing, failed = result
        if failed:
            console.hud_alert("Not made: " + ", ".join(failed), "error", 4)
        deliver((path, missing))

    def busy(self):
        return self.job.running or self.group.running or self.lesson.running

    def say(self, message):
        self.app.ladder.patch(".qb-msg", message)

    def told(self, messages):
        self.say("Writing %s…" % messages[-1])

    def finished(self, written):
        self.say("")
        if written is not None:
            deliver(written)

    def stopped(self, trace):
        print(trace)
        self.say("")
        console.hud_alert(trace.strip().splitlines()[-1][:160], "error", 4)

    # ---- The Library: a whole group ------------------------------------

    def rows_in(self, name):
        """The ladders the Library is showing under this heading."""
        app = self.app
        rows = library_data.in_tier(app.rows, app.preferences.get("tier", "All"))
        if name == "Pinned":
            return library_data.selected(rows, app.preferences["pins"])
        return catalogue_data.collections(rows).get(name, [])

    def send(self, name):
        """Start on a group, or stop if it is the one being written."""
        if self.group.running and self.sending == name:
            self.group.cancel()
            self.rest("Stopped")
            return
        if self.busy():
            console.hud_alert("Still writing the last one…")
            return
        rows = self.rows_in(name)
        if not rows:
            return
        self.sending = name
        console.set_idle_timer_disabled(True)        # the screen stays on
        self.say_group("Starting…")
        look = self.look()
        if self.to_goodnotes and self.app.preferences.get("teaching_motion") is True:
            look["motion"] = True
        self.group.start(name, [row["key"] for row in rows], look,
                         self.app.show_grades, not self.to_goodnotes)

    def work_group(self, run, name, keys, look, grades, as_pdf=False):
        """(path, characters left out, ladders that failed), or None."""
        library.HOME.mkdir(parents=True, exist_ok=True)
        for left in library.HOME.glob("sending*"):   # a run that was cut off
            shutil.rmtree(str(left), ignore_errors=True)
        room = Path(tempfile.mkdtemp(prefix="sending", dir=str(library.HOME)))
        made, missing, failed = [], set(), []
        try:
            for number, key in enumerate(keys, 1):
                title = self.app.lookup[key]["title"]

                place = "%d of %d · %s" % (number, len(keys), title)
                if run.cancelled:
                    return None
                run.put(place)
                try:
                    sheet = ladders.build(self.app.bank, key, 0)
                    guided = self.with_cards(sheet)
                    front = self.app.front_source(sheet, guided=guided)
                    # Its own home, so Saved sets does not fill with these.
                    request = {"home": room, "grades": grades, "title": title,
                               "ending": challenges.ending(key, 0)}
                    if as_pdf:
                        made.append(output.prepare(
                            sheet, mode="lesson" if guided else "pdf",
                            front=front, **request))
                        continue
                    pdf = output.prepare(
                        sheet, mode="guided" if guided else "pdf", **request)
                    written = write(
                        run, pdf, look, key.startswith("vector"),
                        lambda page, place=place: run.put(place + " · " + page),
                        front=front,
                        cards=guided_lesson.gaps(sheet) if guided else (),
                        home=room / "documents", keep=len(keys))
                except Exception as error:
                    print("%s: %s" % (title, error))
                    failed.append(title)
                    continue
                if written is None:
                    return None
                made.append(written[0])
                missing.update(written[1])
            if not made:
                raise RuntimeError("None of these ladders could be written")
            run.put("Putting them in one folder…")
            return (notebook.pack_pdfs(name, made) if as_pdf else
                    notebook.pack(name, made)), sorted(missing), failed
        finally:
            shutil.rmtree(str(room), ignore_errors=True)

    def closed(self, *_):
        if self.sending:
            console.set_idle_timer_disabled(False)

    def say_group(self, message):
        self.app.bankpage.patch(
            "#send-" + self.sending.lower(), message + "  ·  tap to stop")

    def told_group(self, messages):
        self.say_group(messages[-1])

    def rest(self, message=""):
        """Put the button back, and let the screen sleep again."""
        self.sending = None
        console.set_idle_timer_disabled(False)
        self.app.refresh_library()
        if message:
            console.hud_alert(message)

    def sent(self, result):
        self.rest()
        if result is None:
            return
        path, missing, failed = result
        if failed:
            console.hud_alert("Not made: " + ", ".join(failed), "error", 4)
        deliver((path, missing))

    def stopped_group(self, trace):
        print(trace)
        self.rest()
        console.hud_alert(trace.strip().splitlines()[-1][:160], "error", 4)
