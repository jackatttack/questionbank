"""Copy a ladder question to the clipboard as GoodNotes ink.

Role: run · Part of: questionbank/app

Each stage on the Ladder page gets one button for each question. A tap
typesets that question, writes it by hand with its diagram, and leaves it on
the clipboard, ready to paste into any GoodNotes page.

The line printed above a stage's questions is left out. Some of those
lines hold a fact, such as "AB is parallel to CD", so the Note switch brings
it back until it is turned off again.

The handwriting comes from the goodink project, beside this one, and
ships with QuestionBank from 0.2.0. Without it the buttons are not shown.
"""

from html import escape
from pathlib import Path
import sys

import console
import editorkit as ek

from studio import output

from . import export_choice

GOODINK = str(Path(__file__).resolve().parents[2] / "goodink")
if GOODINK not in sys.path:
    sys.path.append(GOODINK)

try:
    from studio import question_ink
except ImportError as error:
    if (error.name or "").split(".")[0] != "goodink":
        raise
    question_ink = None

CSS = """
.qb .ink-row{display:flex;align-items:center;gap:6px;padding:2px 4px 10px}
.qb .ink-row .ink-name{color:var(--sub);font-size:13px;white-space:nowrap}
.qb .ink-row .act{flex:1 1 0;color:var(--warm);border-color:#dcb9ab}
.qb .ink-row .ink-switch{font-weight:400;border-style:dashed}
.qb .ink-row .ink-note{flex:0 0 auto;font-weight:400;border-style:dashed}
.qb .main-tools{display:flex;gap:8px;margin:9px 3px 10px}
.qb .main-tools .act{flex:1 1 0;padding:14px 10px 13px;border-radius:12px;text-align:left;font-size:17px}
.qb .main-tools .act small{margin:4px 0 0;font-size:12.5px;line-height:1.3;color:inherit;opacity:.85}
.qb .more-fold{margin:0 3px 4px}
.qb .more-fold summary small{display:inline;margin-left:8px;font-weight:400}
""" + export_choice.CSS


class InkDesk:
    """app is the QuestionBank application that owns the window."""

    def __init__(self, app):
        self.app = app
        self.note = False        # whether the stage's own line comes too
        self.job = ek.Job(app.win, self.work, on_done=self.finished,
                          on_error=self.stopped)

    def buttons(self, stage, first, count):
        """The row under a stage. first is its first question's number."""
        if question_ink is None:
            return ""
        switch = ('<span class="act ink-note" id="ink-note-%d" data-qb="ink:note">%s</span>'
                  % (stage, self.note_name()))
        return ('<div class="ink-row"><span class="ink-name">✎ Ink</span>%s%s</div>'
                % ("".join('<span class="act" data-qb="ink:%d:%d:%d">%s</span>'
                          % (stage, index, first + index, escape("Q%d" % (first + index)))
                          for index in range(count)), switch))

    def note_name(self):
        return "Note on" if self.note else "Note off"

    def pick(self, value):
        """A tap: "note", or a question's stage, place and number."""
        if value == "note":
            self.note = not self.note
            self.app.ladder.patch_many([
                ("#ink-note-%d" % stage, self.note_name())
                for stage in range(len(self.app.sheet["sections"]))])
            return
        self.copy(*(int(part) for part in value.split(":")))

    def copy(self, stage, index, number):
        if self.job.running:
            console.hud_alert("Still writing the last one…")
            return
        console.hud_alert("Writing Q%d…" % number, "", 0.8)
        self.job.start(self.app.sheet, stage, index, number, self.note)

    def work(self, run, sheet, stage, index, number, note):
        """Runs on a background thread, so it never touches the window."""
        from goodink import my_hand
        from goodink.clipboard import copy_strokes
        typst, place = question_ink.source(sheet, stage, index)
        # One Typst engine serves the whole app, so everything takes turns.
        with output.LOCK:
            pdf = output.kits.typst().compile(typst)
        question = sheet["sections"][stage]["questions"][index]
        result = question_ink.ink(
            pdf, sheet, place, my_hand(),
            note=note or question_ink.is_wordless(question))
        if not run.cancelled:
            copy_strokes(result.strokes, result.size)
        return number, sorted(result.missing)

    def finished(self, result):
        number, missing = result
        if missing:
            console.hud_alert("Q%d copied, but without: %s"
                              % (number, " ".join(missing)), "error", 3)
        else:
            console.hud_alert("Q%d copied. Paste it in GoodNotes" % number,
                              "success", 1.5)

    def stopped(self, trace):
        print(trace)
        console.hud_alert(trace.strip().splitlines()[-1][:160], "error", 4)