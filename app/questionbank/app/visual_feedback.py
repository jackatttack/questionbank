"""Persistent teacher feedback on QuestionBank illustrations.

Role: store, gather · Part of: questionbank/app · Pure

Visual feedback is independent of teaching-stage approval. Each event
records the illustration identity, exact displayed variant, optional
public rendering data and teacher comment.

The history is append-only. Notes and ideas do not overwrite an existing
visual verdict. Mathematical answers and student data do not belong in
illustration metadata.
"""

from datetime import datetime, timezone
import json
from pathlib import Path
import threading
from uuid import uuid4


# ---- Settings (editable) -----------------------------------------------

HOME = Path(__file__).resolve().parents[1] / "local"
LOG_NAME = "visual_feedback.jsonl"

LABELS = {
    "love": "Love this",
    "needs_work": "Needs work",
    "idea": "Idea",
    "comment": "Comment",
    "resolved": "Resolved",
    "remove": "Marked for deletion",
    "retain": "Keep illustration",
}

VERDICTS = ("love", "needs_work", "resolved")
LOCK = threading.RLock()


# ---- Illustration identity ---------------------------------------------

def reference(key, title, collection, source, variant="default",
              seed=None, version=None, parameters=None):
    """Build a stable, JSON-compatible illustration reference."""
    values = {
        "key": key,
        "title": title,
        "collection": collection,
        "source": source,
        "variant": variant,
    }

    for name, value in values.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Missing illustration " + name)

    if parameters is not None and not isinstance(parameters, dict):
        raise ValueError("Illustration parameters must be a dictionary")

    values.update(
        seed=seed,
        version=version,
        parameters=parameters or {},
    )

    return json.loads(json.dumps(
        values, ensure_ascii=False, allow_nan=False
    ))


def identity(ref):
    """Separate distinct visual treatments and renderer editions."""
    return (
        ref["key"],
        ref.get("variant", "default"),
        ref.get("version"),
    )


def log_path(home=HOME):
    return Path(home) / LOG_NAME


# ---- Recording ----------------------------------------------------------

def record(ref, action, note="", snapshot=None, home=HOME, when=None):
    """Append one teacher observation with an optional public snapshot."""
    if action not in LABELS:
        raise ValueError("Unknown visual feedback action: " + str(action))

    note = (note or "").strip()
    if action in ("comment", "idea") and not note:
        return None

    checked = reference(**ref)

    event = {
        "id": uuid4().hex,
        "time": (when or datetime.now(timezone.utc)).isoformat(
            timespec="seconds"
        ),
        "visual": checked,
        "action": action,
        "note": note,
        "snapshot": snapshot,
    }

    encoded = json.dumps(
        event, ensure_ascii=False, allow_nan=False, separators=(",", ":")
    )

    path = log_path(home)
    with LOCK:
        path.parent.mkdir(parents=True, exist_ok=True)
        prefix = ""
        if path.exists() and path.stat().st_size:
            with path.open("rb") as existing:
                existing.seek(-1, 2)
                if existing.read(1) != b"\n":
                    prefix = "\n"

        with path.open("a", encoding="utf-8") as handle:
            handle.write(prefix + encoded + "\n")

    return json.loads(encoded)


# ---- Reading ------------------------------------------------------------

def read_log(home=HOME):
    """Return valid events and any unreadable line numbers."""
    path = log_path(home)
    if not path.exists():
        return [], []

    valid = []
    damaged = []

    with LOCK:
        with path.open("rb") as handle:
            for number, raw in enumerate(handle, 1):
                if not raw.strip():
                    continue
                try:
                    item = json.loads(raw.decode("utf-8"))
                    if not isinstance(item, dict):
                        raise ValueError("Expected an event")
                    if item["action"] not in LABELS:
                        raise ValueError("Unknown action")
                    if not isinstance(item["note"], str):
                        raise ValueError("Invalid note")
                    if not isinstance(item["time"], str):
                        raise ValueError("Invalid time")
                    reference(**item["visual"])
                    hash(identity(item["visual"]))
                    valid.append(item)
                except (ValueError, TypeError, KeyError, UnicodeError):
                    damaged.append(number)

    return valid, damaged


def events(home=HOME):
    return read_log(home)[0]


def history(ref, records):
    target = identity(ref)
    return [
        event for event in records
        if identity(event["visual"]) == target
    ]


def states(records):
    """Latest verdict and complete discussion for every visual treatment."""
    result = {}

    for event in records:
        ref = event["visual"]
        key = identity(ref)
        state = result.setdefault(key, {
            "visual": ref,
            "verdict": None,
            "history": [],
            "latest": None,
            "verdict_event": None,
        })
        state["visual"] = ref
        state["history"].append(event)
        state["latest"] = event

        if event["action"] in VERDICTS:
            state["verdict"] = event["action"]
            state["verdict_event"] = event

    return result


def outstanding(records):
    """Return illustrations whose latest verdict still requests work."""
    rows = [
        state for state in states(records).values()
        if state["verdict"] == "needs_work"
    ]
    return sorted(
        rows,
        key=lambda row: row["latest"]["time"],
        reverse=True,
    )


def ideas(records):
    return [
        item for item in reversed(records)
        if item["action"] == "idea"
    ]


def removal_queue(records):
    """Outstanding removal requests, independent of visual verdicts."""
    marked = {}
    for event in records:
        key = identity(event["visual"])
        if event["action"] == "remove":
            marked[key] = event
        elif event["action"] == "retain":
            marked.pop(key, None)

    return sorted(
        marked.values(),
        key=lambda event: event["time"],
        reverse=True,
    )


def marked_for_removal(ref, records):
    target = identity(ref)
    return any(
        identity(event["visual"]) == target
        for event in removal_queue(records)
    )
def discussions(records):
    return sorted(
        states(records).values(),
        key=lambda item: item["latest"]["time"],
        reverse=True,
    )