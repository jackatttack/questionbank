"""Everything a teacher has written in QuestionBank, as one file to send.

Role: gather, store · Part of: questionbank/app · Pure

    path = write(titles)       the file written, or None when there is nothing
    text = build_text(...)     its words

Reads the three records the app already keeps: verdicts and notes on ladder
stages, comments on pictures, and notes on single questions. It changes none
of them. Each entry names its ladder, edition and stage, so whoever acts on
it can go straight there.
"""

from datetime import date
import json
from pathlib import Path

from studio import library, stage_reviews

from . import visual_feedback


# ---- Settings (editable) -----------------------------------------------

HOME = Path(__file__).resolve().parents[1] / "local" / "feedback"
RELEASE = Path(__file__).resolve().parents[2] / "release.json"


# ---- Gathering ---------------------------------------------------------

def load_question_notes(home=library.HOME):
    """Notes on questions and topics, skipping any line cut short."""
    path = home / "reviews.jsonl"
    rows = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict) and row.get("note"):
                rows.append(row)
    return rows


def app_version():
    """The release this copy came from. A development copy has none."""
    try:
        release = json.loads(RELEASE.read_text(encoding="utf-8"))
        return "%s (%s)" % (release["version"], release["content"][:8])
    except (OSError, ValueError, KeyError):
        return "development copy"


# ---- The words ---------------------------------------------------------

def day(time):
    return str(time)[:10]


def stage_lines(events, titles):
    """Needs work first in each ladder, then the rest in stage order."""
    ladders = {}
    for event in events:
        key = event["ladder"], event.get("version")
        ladders.setdefault(key, []).append(event)
    lines = []
    for (ladder, version), history in sorted(
            ladders.items(), key=lambda item: titles.get(item[0][0], item[0][0])):
        lines += ["", "%s   [%s v%s]" % (
            titles.get(ladder, ladder), ladder, version)]
        states = stage_reviews.stages(ladder, history)
        order = sorted(states, key=lambda number: (
            states[number]["verdict"] != stage_reviews.NEEDS_WORK, number))
        for number in order:
            state = states[number]
            if not state["verdict"] and not any(
                    event.get("note") for event in state["history"]):
                continue             # a verdict that was taken off again
            verdict = stage_reviews.VERDICTS.get(state["verdict"], "Note")
            lines.append("  Stage %d, %s: %s" % (
                number, state["title"], verdict.upper()
                if state["verdict"] == stage_reviews.NEEDS_WORK else verdict))
            lines += ["      %s  %s" % (day(event["time"]), event["note"])
                      for event in state["history"] if event.get("note")]
    return lines


def question_line(row, titles):
    target = row.get("target")
    if isinstance(target, dict) and "number" in target:
        place = "%s Q%s, set %s   [%s]" % (
            titles.get(target.get("ladder"), target.get("ladder")),
            target["number"], target.get("seed") or "A",
            (target.get("question") or {}).get("form", ""))
    else:
        place = str(target)
    return "  %s  %s: %s" % (day(row.get("time")), place, row["note"])


def picture_line(event):
    label = visual_feedback.LABELS.get(event["action"], event["action"])
    note = ". " + event["note"] if event.get("note") else ""
    return "  %s  %s   [%s]: %s%s" % (
        day(event["time"]), event["visual"]["title"], event["visual"]["key"],
        label, note)


def build_text(stages, questions, pictures, titles, version, today):
    lines = ["QUESTIONBANK FEEDBACK", "%s · version %s" % (today, version)]
    if stages:
        lines += ["", "LADDER STAGES"] + stage_lines(stages, titles)
    if questions:
        lines += ["", "QUESTIONS AND TOPICS", ""]
        lines += [question_line(row, titles) for row in questions]
    if pictures:
        lines += ["", "PICTURES", ""] + [picture_line(row) for row in pictures]
    return "\n".join(lines) + "\n"


# ---- The file ----------------------------------------------------------

def write(titles, home=HOME, today=None):
    """titles is {ladder key: title}. Later files on one day replace earlier
    ones, because each holds everything so far."""
    stages = stage_reviews.events()
    questions = load_question_notes()
    pictures = visual_feedback.events()
    if not (stages or questions or pictures):
        return None
    today = (today or date.today()).isoformat()
    home.mkdir(parents=True, exist_ok=True)
    path = home / ("QuestionBank feedback %s.txt" % today)
    path.write_text(build_text(stages, questions, pictures, titles,
                               app_version(), today), encoding="utf-8")
    return str(path)
