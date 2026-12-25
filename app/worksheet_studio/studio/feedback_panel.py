"""Leaving feedback on a ladder stage: the buttons under each picture.

Role: present, save · Part of: worksheet_studio · Pure

    desk = StageFeedback(host)      host is Studio, or QuestionBank
    desk.panel(index, first, count, state)     the markup under a stage
    desk.mark(state)                           the words beside its title
    desk.tapped("0:happy", text)               a button, with the box's words
    desk.typed(key, text, how)                 the box, as it is typed

Everything saves as it is tapped or typed. One sitting makes one entry for a
stage: changing it replaces the entry, so half a sentence is never kept. The
log is stage_reviews'. Each box remembers its own ladder and stage, so words
that arrive after another ladder has opened still go to the right place.
"""

from html import escape

from . import stage_reviews


# ---- Settings (editable) ---------------------------------------------

REASONS = ("Wording", "Diagram", "Answer", "Too hard", "Too easy",
           "Too long", "Repeats")
EARLIER = 3                  # older notes shown, newest last

CSS = """
.qb .fb {background:#f3f6ee;border-radius:12px;margin:2px 3px 18px;padding:9px}
.qb .fb-row {display:flex;gap:7px}
.qb .fb-row .act {flex:1 1 0;min-height:46px;font-size:15px;padding:13px 4px;border-radius:10px}
.qb .fb-row .good.on {background:var(--pine);border-color:var(--pine);color:#fffef8}
.qb .fb-row .fix.on {background:var(--warm);border-color:var(--warm);color:#fffef8}
.qb .fb-name {font-size:13px;color:var(--sub);margin:12px 2px 6px}
.qb .fb-picks {display:flex;flex-wrap:wrap;gap:6px}
.qb .fb-picks .act {flex:0 0 auto;min-height:40px;padding:11px 12px;font-size:14px;border-radius:20px}
.qb .fb-picks .on {background:#f6e7e0;border-color:var(--warm);color:var(--warm)}
.qb .fb .ek-input {color:var(--ink)!important;background:var(--paper)!important;
  border:1px solid #aabeb3!important;border-radius:10px!important;margin:12px 0 0!important;
  min-height:74px!important;caret-color:var(--pine)!important;-webkit-text-fill-color:var(--ink)!important}
.qb .fb .ek-input::placeholder {color:#7f948d!important;-webkit-text-fill-color:#7f948d!important}
.qb .fb-saved {font-size:13px;color:var(--sub);margin:7px 2px 0;min-height:18px}
.qb .fb-old {font-size:13px;color:var(--sub);padding:5px 2px 0}
.qb .fb-old b {color:var(--pine);font-weight:600;margin-right:5px}
.qb .fb-mark {position:absolute;top:0;right:0;font-size:13px;padding:11px 5px;color:var(--pine)}
.qb .fb-mark.bad {color:var(--warm)}
.qb .fb-end {max-width:490px;margin:6px auto 0;padding:14px 3px;border-top:2px solid var(--pine)}
.qb .fb-end .act {display:block;min-height:48px;padding:15px 6px;margin:8px 0;font-size:15px}
"""


# ---- Pieces ----------------------------------------------------------

def button(words, item, style=""):
    return '<span class="act %s" data-qb="%s" role="button">%s</span>' % (
        style, escape(item, quote=True), escape(words))


def on(chosen):
    return " on" if chosen else ""


def note_words(entry):
    """What the log keeps: the picks, and then what was typed."""
    parts = []
    if entry["questions"]:
        parts.append(", ".join("Q%d" % n for n in sorted(entry["questions"]))
                     + (" in set %s" % entry["seed"] if entry["seed"] else ""))
    if entry["reasons"]:
        parts.append(", ".join(r for r in REASONS if r in entry["reasons"]))
    if entry["text"].strip():
        parts.append(entry["text"].strip())
    return " · ".join(parts)


def earlier(history):
    """Notes from before this sitting."""
    rows = [event for event in history if event.get("note")][-EARLIER:]
    return "".join(
        '<div class="fb-old"><b>%s</b>%s</div>' % (
            escape(stage_reviews.short_date(event["time"])),
            escape(event["note"])) for event in rows)


# ---- One sitting's feedback ------------------------------------------

class StageFeedback:
    """host has the sheet on show, its ladder tile and catalogue()."""

    def __init__(self, host, home=None):
        self.host = host
        self.home = home or stage_reviews.HOME
        self.entries = {}            # box key -> this sitting's entry
        self.failed = ""

    # ---- Entries -------------------------------------------------------

    def entry(self, index):
        sheet = self.host.sheet
        key = "note.%s.%d" % (sheet["id"][:12], index)
        if key not in self.entries:
            self.entries[key] = dict(
                key=key, ladder=sheet["ladder"], version=sheet["version"],
                stage=index + 1, title=sheet["sections"][index]["title"],
                seed=sheet["seed"], verdict=None, questions=set(),
                reasons=set(), text="", open=False, id=None, saved=None)
        return self.entries[key]

    def state(self, entry, without=False):
        """The stage's state in the log. without leaves this entry out."""
        events = stage_reviews.events(self.home)
        if without:
            events = [e for e in events
                      if entry["id"] is None or e.get("id") != entry["id"]]
        return stage_reviews.stages(
            entry["ladder"], events, entry["version"]).get(entry["stage"])

    def save(self, entry):
        """Keep the entry as it is now. True when it is safely in the log."""
        now = entry["verdict"], note_words(entry)
        if now == (entry["saved"] or (None, "")):
            return True
        try:
            event = stage_reviews.record(
                entry["ladder"], entry["version"], entry["stage"],
                entry["title"], now[0], now[1], home=self.home,
                replaces=entry["id"])
        except OSError as error:
            self.failed = "Not saved: %s" % error
            return False
        self.failed = ""
        entry["id"] = event["id"] if event else entry["id"]
        entry["saved"] = now
        return True

    # ---- Markup --------------------------------------------------------

    def mark(self, state):
        """Beside the stage's title: nothing until it has a verdict."""
        verdict = state["verdict"] if state else None
        if verdict == stage_reviews.HAPPY:
            return '<span class="fb-mark">✓ Good</span>'
        if verdict == stage_reviews.NEEDS_WORK:
            return '<span class="fb-mark bad">● Needs work</span>'
        return ""

    def panel(self, index, first, count, state):
        """first is the number of the stage's first question."""
        entry = self.entry(index)
        entry["numbers"] = tuple(range(first, first + count))
        return ('<div class="fb" data-review-panel>'
                '<div class="fb-row" id="fbb%d">%s</div>'
                '<div id="fbx%d">%s</div></div>'
                % (index, self.buttons(index, state), index,
                   self.details(index) if entry["open"] else ""))

    def buttons(self, index, state):
        verdict = state["verdict"] if state else None
        return (button("✓ Good", "fb:%d:happy" % index,
                       "good" + on(verdict == stage_reviews.HAPPY))
                + button("Needs work", "fb:%d:needs_work" % index,
                         "fix" + on(verdict == stage_reviews.NEEDS_WORK))
                + button("Comment", "fb:%d:open" % index, "note"))

    def picks(self, index):
        entry = self.entry(index)
        questions = "".join(
            button("Q%d" % n, "fb:%d:q:%d" % (index, n),
                   on(n in entry["questions"])) for n in entry["numbers"])
        reasons = "".join(
            button(words, "fb:%d:why:%d" % (index, i),
                   on(words in entry["reasons"]))
            for i, words in enumerate(REASONS))
        return ('<div class="fb-name">Which questions?</div>'
                '<div class="fb-picks">%s</div>'
                '<div class="fb-name">What is it about?</div>'
                '<div class="fb-picks">%s</div>' % (questions, reasons))

    def details(self, index):
        """Quick picks and the box. The box is never redrawn while typing."""
        from editorkit.web import fields

        entry = self.entry(index)
        past = self.state(entry, without=True)
        return ('<div id="fbp%d">%s</div>%s<div class="fb-saved" id="fbs%d">'
                '%s</div>%s' % (
                    index, self.picks(index),
                    fields.area(entry["key"], entry["text"], rows=3, live=True,
                                placeholder="Add a comment. It saves as you "
                                "type."), index, self.saved_line(entry),
                    earlier(past["history"]) if past else ""))

    def saved_line(self, entry):
        if self.failed:
            return escape(self.failed)
        words = note_words(entry)
        return "Saved ✓  %s" % escape(words) if words else ""

    # ---- What the teacher does -----------------------------------------

    def tapped(self, rest, text):
        """rest is what follows fb: in the button's name."""
        number, _, action = rest.partition(":")
        index = int(number)
        entry = self.entry(index)
        if text is not None:
            entry["text"] = text
        kind, _, value = action.partition(":")
        was_open = entry["open"]
        if kind == "open":
            entry["open"] = not entry["open"]
        elif kind == "q":
            entry["questions"] ^= {int(value)}
        elif kind == "why":
            entry["reasons"] ^= {REASONS[int(value)]}
        else:
            self.choose(entry, kind)
        kept = self.save(entry)
        self.refresh(index, was_open)
        return kept and kind == stage_reviews.HAPPY and entry[
            "verdict"] == stage_reviews.HAPPY

    def choose(self, entry, verdict):
        """A verdict. Tapping the one that is on takes it off again."""
        state = self.state(entry)
        if state and state["verdict"] == verdict:
            past = self.state(entry, without=True)
            entry["verdict"] = stage_reviews.CLEARED if (
                past and past["verdict"]) else None
        else:
            entry["verdict"] = verdict
        if entry["verdict"] == stage_reviews.NEEDS_WORK:
            entry["open"] = True
        elif not note_words(entry):
            entry["open"] = False

    def put(self, selector, markup):
        """Patch the page. The tile replays its patches in order after a
        resize, so the newest has to be last."""
        tile = self.host.ladder
        getattr(tile, "patches", {}).pop(selector, None)
        tile.patch(selector, markup)

    def refresh(self, index, was_open):
        """Redraw only what changed, so typing and the page stay put."""
        entry = self.entry(index)
        state = self.state(entry)
        self.put("#fbb%d" % index, self.buttons(index, state))
        self.put("#fbm%d" % index, self.mark(state))
        if entry["open"] and was_open:
            self.put("#fbp%d" % index, self.picks(index))
            self.put("#fbs%d" % index, self.saved_line(entry))
        elif entry["open"] != was_open:
            self.put("#fbx%d" % index,
                       self.details(index) if entry["open"] else "")

    def typed(self, key, text, how):
        entry = self.entries.get(key)
        if entry is None:
            return False
        entry["text"] = text
        self.save(entry)
        # The line is patched only while its own ladder is on show.
        index = entry["stage"] - 1
        if key == "note.%s.%d" % (self.host.sheet["id"][:12], index):
            self.put("#fbs%d" % index, self.saved_line(entry))
        return True

    def all_good(self, indexes):
        """✓ Good for every stage here without a verdict. Says how many."""
        done = 0
        for index in indexes:
            entry = self.entry(index)
            state = self.state(entry)
            if state and state["verdict"]:
                continue
            entry["verdict"] = stage_reviews.HAPPY
            if self.save(entry):
                done += 1
            self.refresh(index, entry["open"])
        return done
