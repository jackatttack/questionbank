"""Send a whole ladder or worksheet to GoodNotes, written by hand.

Role: run · Part of: questionbank/app

The Ladder page gets one row of buttons: the ladder, its answers, and two
switches for the look. The stages, grades and set are those on the page, as
for its PDFs. The worksheet menu uses the same look and the same writer, on
its own background thread (worksheet_desk.py).

The Library sends a whole group, such as Number or the pinned ladders, as
one folder: each is made in turn, and GoodNotes is offered them all at once.

Like the ink buttons, none of this is shown without the goodink project.
"""

import shutil
import tempfile
from pathlib import Path

import console
import editorkit as ek

from questionbank import challenges, ladders
from studio import library, output

from . import catalogue_data, library_data

from .ink_desk import question_ink

if question_ink is not None:
    from studio import notebook

# ---- Settings (editable) -----------------------------------------------

SQUARED = False          # until the teacher picks another look
HIGHLIGHT = True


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
        self.group = ek.Job(app.win, self.work_group, on_items=self.told_group,
                            on_done=self.sent, on_error=self.stopped_group)
        self.sending = None              # the group's name while it runs
        if callable(getattr(app.win, "on", None)):
            app.win.on("close", self.closed)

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
        """which is "squared" or "highlight"."""
        def change(preferences, value):
            preferences["notebook_" + which] = value
        self.app.update_preferences(change, not self.look()[which])

    # ---- The Ladder page -----------------------------------------------

    def row(self):
        if not self.ready:
            return ""
        paper, titles = self.names()
        return (
            '<div class="ink-row"><span class="ink-name">✎ GoodNotes</span>'
            '<span class="act" data-qb="notebook:ladder">Ladder</span>'
            '<span class="act" data-qb="notebook:answers">Answers</span></div>'
            '<div class="ink-row">'
            '<span class="act ink-switch" id="notebook-squared" '
            'data-qb="notebook:squared">%s</span>'
            '<span class="act ink-switch" id="notebook-highlight" '
            'data-qb="notebook:highlight">%s</span></div>' % (paper, titles))

    def pick(self, value):
        if value in ("squared", "highlight"):
            self.switch(value)
            paper, titles = self.names()
            self.app.ladder.patch_many([("#notebook-squared", paper),
                                        ("#notebook-highlight", titles)])
        elif self.job.running or self.group.running:
            console.hud_alert("Still writing the last one…")
        else:
            self.say("Setting the pages…")
            focus = self.app.focus
            stages = (focus[0] + 1, focus[1]) if focus else None
            front = self.app.front_source(
                self.app.sheet, stages, answers=value == "answers")
            self.job.start({
                "sheet": self.app.sheet,
                "title": self.app.file_title(self.app.sheet),
                "mode": "key" if value == "answers" else "pdf",
                "grades": self.app.show_grades,
                "stages": stages,
                "ending": self.app.closing_problems()}, self.look(), front)

    def work(self, run, request, look, front):
        """Runs on a background thread, so it never touches the window."""
        pdf = output.prepare(**request)
        vectors = request["sheet"]["ladder"].startswith("vector")
        return write(run, pdf, look, vectors, run.put, front=front)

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
        if self.group.running or self.job.running:
            console.hud_alert("Still writing the last one…")
            return
        rows = self.rows_in(name)
        if not rows:
            return
        self.sending = name
        console.set_idle_timer_disabled(True)        # the screen stays on
        self.say_group("Starting…")
        self.group.start(name, [row["key"] for row in rows], self.look(),
                         self.app.show_grades)

    def work_group(self, run, name, keys, look, grades):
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
                    # Its own home, so Saved sets does not fill with these.
                    pdf = output.prepare(
                        sheet, home=room, mode="pdf", grades=grades, title=title,
                        ending=challenges.ending(key, 0))
                    written = write(
                        run, pdf, look, key.startswith("vector"),
                        lambda page, place=place: run.put(place + " · " + page),
                        front=self.app.front_source(sheet),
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
            return notebook.pack(name, made), sorted(missing), failed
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
