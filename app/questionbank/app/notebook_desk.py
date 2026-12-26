"""Send a whole ladder or worksheet to GoodNotes, written by hand.

Role: run · Part of: questionbank/app

The Ladder page gets one row of buttons: the ladder, its answers, and two
switches for the look. The stages, grades and set are those on the page, as
for its PDFs. The worksheet menu uses the same look and the same writer, on
its own background thread (worksheet_desk.py).

Like the ink buttons, none of this is shown without the goodink project.
"""

import console
import editorkit as ek

from studio import output

from .ink_desk import question_ink

if question_ink is not None:
    from studio import notebook

# ---- Settings (editable) -----------------------------------------------

SQUARED = False          # until the teacher picks another look
HIGHLIGHT = True


def write(run, pdf, look, vectors=False, tell=None):
    """(path, missing), or None if stopped. For a background thread."""
    def progress(done, total):
        if tell is not None:
            tell("Writing page %d of %d…" % (done, total))
        return not run.cancelled
    return notebook.make(pdf, progress=progress, vectors=vectors, **look)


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
        elif self.job.running:
            console.hud_alert("Still writing the last one…")
        else:
            self.say("Setting the pages…")
            focus = self.app.focus
            self.job.start({
                "sheet": self.app.sheet,
                "mode": "key" if value == "answers" else "pdf",
                "grades": self.app.show_grades,
                "stages": (focus[0] + 1, focus[1]) if focus else None,
                "ending": self.app.closing_problems()}, self.look())

    def work(self, run, request, look):
        """Runs on a background thread, so it never touches the window."""
        pdf = output.prepare(**request)
        vectors = request["sheet"]["ladder"].startswith("vector")
        return write(run, pdf, look, vectors, run.put)

    def say(self, message):
        self.app.ladder.patch(".qb-msg", message)

    def told(self, messages):
        self.say(messages[-1])

    def finished(self, written):
        self.say("")
        if written is not None:
            deliver(written)

    def stopped(self, trace):
        print(trace)
        self.say("")
        console.hud_alert(trace.strip().splitlines()[-1][:160], "error", 4)
