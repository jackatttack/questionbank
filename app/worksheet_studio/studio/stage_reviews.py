"""Section reviews: the teacher's verdict and notes on each ladder stage.

Role: save, check · Part of: worksheet_studio

Every stage of a ladder can carry a verdict (happy with this, or needs
work) and notes, kept over time as an append-only log in
local/stage_reviews.jsonl. The latest verdict per stage decides the mark
the ladder page shows and whether a To review entry is finished: an entry
leaves the shelf once every stage in its range is marked happy.
Needs-work stages and their notes are the list a later session reads to
act on feedback (tools/stage_feedback.py).

Stages are numbered as in the full ladder (1-based), the same numbers
review_queue ranges use.
"""

from datetime import datetime, timezone
import json
from pathlib import Path
from uuid import uuid4

HOME = Path(__file__).resolve().parents[1] / "local"
LOG_NAME = "stage_reviews.jsonl"

# ---- Verdicts ---------------------------------------------------------------

HAPPY = "happy"
NEEDS_WORK = "needs_work"
CLEARED = "cleared"        # takes an earlier verdict off again
VERDICTS = {HAPPY: "Happy with this", NEEDS_WORK: "Needs work"}


# ---- The log -----------------------------------------------------------------

def log_path(home=HOME):
    return home / LOG_NAME


def record(ladder, version, stage, title, verdict=None, note="", home=HOME,
           when=None, replaces=None):
    """Append one review event for a stage and return it.

    verdict None is a note on its own: the stage keeps its verdict. Nothing
    is recorded (None returned) for a blank note with no verdict. An
    unknown verdict raises ValueError.

    replaces is the id of an event this one corrects, such as a note still
    being typed. events() then leaves the older one out, and a correction
    that is blank takes it back altogether.
    """
    note = (note or "").strip()
    if verdict not in (None, CLEARED) and verdict not in VERDICTS:
        raise ValueError("Unknown verdict: %r" % (verdict,))
    if verdict is None and not note and not replaces:
        return None
    event = dict(
        id=uuid4().hex[:12],
        time=(when or datetime.now(timezone.utc)).isoformat(timespec="seconds"),
        ladder=ladder,
        version=version,
        stage=int(stage),
        title=title,
        verdict=verdict,
        note=note,
    )
    if replaces:
        event["replaces"] = replaces
    home.mkdir(parents=True, exist_ok=True)
    path = log_path(home)
    with path.open("a", encoding="utf-8") as log:
        log.write(fresh_line(path) + json.dumps(event, ensure_ascii=False) + "\n")
    return event


def fresh_line(path):
    """A newline when the log's last line was cut short (an interrupted
    write), so the next event starts its own line instead of being glued on."""
    if not path.exists() or path.stat().st_size == 0:
        return ""
    with path.open("rb") as log:
        log.seek(-1, 2)
        return "" if log.read(1) == b"\n" else "\n"


def events(home=HOME):
    """Every event that still stands, oldest first. A torn line (an
    interrupted write) is skipped so it never hides the rest. An event that
    a later one replaces is left out."""
    path = log_path(home)
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                rows.append(json.loads(line))
            except ValueError:
                continue
    replaced = {row["replaces"] for row in rows if row.get("replaces")}
    return [row for row in rows if row.get("id") not in replaced
            and (row.get("verdict") or row.get("note")
                 or not row.get("replaces"))]


# ---- Reading the log ---------------------------------------------------------

def same_stages(ladder, version):
    """The editions whose verdicts still count for this one.

    A ladder module names earlier editions in SAME_STAGES when a new version
    only added stages at the end, so their stages are here, unchanged.
    """
    from questionbank import ladders

    module = ladders.LADDERS.get(ladder)
    if module is None or version != getattr(module, "VERSION", None):
        return (version,)
    return ((version,) + tuple(getattr(module, "SAME_STAGES", ()))
            + tuple(getattr(module, "MOVED_STAGES", ())))


def stage_now(event, version):
    """The number of an event's stage in this version, or None if it went.

    A ladder module lists MOVED_STAGES, {earlier version: {stage then: stage
    now}}, when a new version left stages out but changed nothing else.
    """
    from questionbank import ladders

    module = ladders.LADDERS.get(event.get("ladder"))
    moved = getattr(module, "MOVED_STAGES", {}).get(event.get("version"))
    if moved is None or version != getattr(module, "VERSION", None):
        return event["stage"]
    return moved.get(event["stage"])


def reworded(ladder, version):
    """[(when, stage numbers)] for the rewordings that this edition has had.

    The numbers are this edition's, even if an earlier one was reworded.
    """
    from questionbank import review_queue

    rows = []
    for when, changed in review_queue.REWORDED:
        edition, numbers = changed.get(ladder, (None, ()))
        if edition in same_stages(ladder, version):
            rows.append((when, {
                stage_now(dict(ladder=ladder, version=edition, stage=number),
                          version) for number in numbers}))
    return rows


def expired(event, number, changes):
    """True for an approval given before the stage's words were changed."""
    return event.get("verdict") == HAPPY and any(
        number in numbers and event["time"] < when
        for when, numbers in changes)


def carried(event, ladder, version):
    """The stage of this ladder that an event on a longer one is about.

    A ladder that was split from a long one lists CARRIED, {(long ladder,
    version): {stage there: stage here}}, so its stages keep their verdicts.
    """
    from questionbank import ladders

    module = ladders.LADDERS.get(ladder)
    if version is not None and version != getattr(module, "VERSION", None):
        return None
    return getattr(module, "CARRIED", {}).get(
        (event.get("ladder"), event.get("version")), {}).get(event["stage"])


def split_ladder(event):
    """(ladder, version) that a stage of a long ladder now belongs to."""
    from questionbank import ladders

    for key, module in ladders.LADDERS.items():
        if carried(event, key, None):
            return key, module.VERSION
    return None


def stages(ladder, all_events, version=None):
    """{stage number: state} for one ladder. A state holds the latest
    verdict (None until one is given), the stage title and its history
    (every event, oldest first).

    An approval that has expired still settles whatever came before it. The
    stage is then waiting for review, not back to its old verdict.
    """
    result = {}
    editions = None if version is None else same_stages(ladder, version)
    for event in all_events:
        if event.get("ladder") != ladder:
            number = carried(event, ladder, version)
        elif editions is not None and event.get("version") not in editions:
            continue
        else:
            number = stage_now(event, version)
        if number is None:
            continue
        state = result.setdefault(
            number, dict(verdict=None, title="", history=[]))
        if event.get("verdict"):
            edition = event.get("version") if version is None else version
            settled = event["verdict"] == CLEARED or expired(
                event, number, reworded(ladder, edition))
            state["verdict"] = None if settled else event["verdict"]
        state["title"] = event.get("title") or state["title"]
        state["history"].append(event)
    return result


def progress(entry, states):
    """(happy, needs work, total) stages in a To review entry's range."""
    numbers = range(entry["first"], entry["last"] + 1)
    verdicts = [states.get(n, {}).get("verdict") for n in numbers]
    return (verdicts.count(HAPPY), verdicts.count(NEEDS_WORK), len(verdicts))


def progress_text(counts):
    happy, needs, total = counts
    if not happy and not needs:
        return "Not started"
    words = "%d of %d happy" % (happy, total)
    if needs:
        words += " · %d needs work" % needs
    return words


def finished(entry, states):
    """True once every stage in the entry's range is marked happy."""
    happy, _needs, total = progress(entry, states)
    return happy == total


def waiting(entries, all_events):
    """Open review ranges for the relevant edition, newest first, as the
    queue lists them."""
    from questionbank import ladders

    cached = {}
    open_entries = []
    for index, entry in enumerate(entries):
        ladder = entry["ladder"]
        module = ladders.LADDERS.get(ladder)
        version = entry.get("version", getattr(module, "VERSION", None))
        key = ladder, version
        if key not in cached:
            cached[key] = stages(ladder, all_events, version)
        states = cached[key]
        if not finished(entry, states):
            open_entries.append((index, entry, progress(entry, states)))
    return open_entries


def needs_work(all_events, current_only=True):
    """Return outstanding feedback with each edition kept separate.

    Studio displays the current edition. Historical feedback remains
    available through current_only=False and the append-only log.
    """
    if current_only:
        from questionbank import ladders

    editions = {}
    for event in all_events:
        ladder, version = event["ladder"], event.get("version")
        if current_only:
            ladder, version = split_ladder(event) or (ladder, version)
            current = getattr(ladders.LADDERS.get(ladder), "VERSION", None)
            if version in same_stages(ladder, current):
                version = current
        editions.setdefault((ladder, version), []).append(event)

    flagged = []
    for (ladder, version), history in editions.items():
        if current_only:
            module = ladders.LADDERS.get(ladder)
            current = getattr(module, "VERSION", None)
            if current is not None and version != current:
                continue

        for number, state in sorted(stages(ladder, history, version).items()):
            if state["verdict"] != NEEDS_WORK:
                continue
            notes = [e["note"] for e in state["history"] if e.get("note")]
            flagged.append(dict(
                ladder=ladder,
                version=version,
                stage=number,
                title=state["title"],
                note=notes[-1] if notes else "",
                notes=notes,
                time=state["history"][-1]["time"],
            ))

    flagged.sort(key=lambda item: item["time"], reverse=True)
    return flagged


def short_date(iso_time):
    """'17 Dec' from an event's time."""
    when = datetime.fromisoformat(iso_time)
    return "%d %s" % (when.day, when.strftime("%b"))