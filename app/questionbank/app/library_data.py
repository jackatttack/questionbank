"""QuestionBank library discovery, search, pins and recent topics.

Role: gather, store · Part of: questionbank/app · Pure

The mathematical registry owns the live catalogue. A derived JSON index
adds public stage titles and counts when the edition matches. A missing
or outdated index must never hide a newly registered ladder.
"""

from pathlib import Path
import json
import os
import tempfile

from . import catalogue_data


# ---- Settings (editable) -----------------------------------------------

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "app" / "library_index.json"
PREFERENCES = ROOT / "local" / "library_preferences.json"
RECENT_LIMIT = 8


# ---- Catalogue enrichment ----------------------------------------------

def load_rows(bank, index_path=INDEX):
    rows = catalogue_data.build_catalogue(bank)
    index = {}

    if index_path.is_file():
        data = json.loads(index_path.read_text(encoding="utf-8"))
        if data.get("schema") != 1:
            raise ValueError("Rebuild the QuestionBank library index.")
        index = data["ladders"]

    for row in rows:
        record = index.get(row["key"], {})
        if record and record.get("version") == row["version"]:
            row.update(
                stages=record["stages"],
                questions=record["questions"],
                titles=record["titles"],
                counts=record["counts"],
            )
        else:
            row.update(stages=None, questions=None, titles=[], counts=[])

    return rows


def search_text(row):
    return " ".join([
        row["title"],
        row["topic"],
        row["area"],
        row["key"].replace(".", " ").replace("_", " "),
        *row["titles"],
    ]).casefold()


def search(rows, query):
    """Exact topics first, then title prefixes and stage words.

    An older ladder comes after every other match.
    """
    import re

    query = query.casefold().strip()
    words = re.findall(r"\w+", query)
    if not words:
        return list(rows)

    results = []
    for row in rows:
        title = row["title"].casefold()
        topic = row["topic"].casefold()
        area = row["area"].casefold()
        headline = " ".join((title, topic, area))
        names = re.findall(r"\w+", headline)
        stages = set(re.findall(r"\w+", " ".join(row["titles"]).casefold()))

        if query == title:
            rank = 0
        elif title.startswith(query):
            rank = 1
        elif all(any(name.startswith(word) for name in names)
                 for word in words):
            rank = 2
        elif all(word in stages or word in names for word in words):
            rank = 3
        else:
            continue
        results.append((rank, row))

    return [row for rank, row in sorted(
        results, key=lambda item: (item[1].get("older", False), item[0]))]


def stage_matches(row, query):
    """Return original stage numbers containing all requested words."""
    import re

    words = set(re.findall(r"\w+", query.casefold()))
    if not words:
        return []

    return [
        (index, title)
        for index, title in enumerate(row["titles"], 1)
        if words.issubset(set(re.findall(r"\w+", title.casefold())))
    ]


# ---- Foundation and Higher ---------------------------------------------

TIERS = ("All", "Foundation", "Higher")


def in_tier(rows, tier):
    """Ladders with stages at this tier. One with both is in both lists."""
    if tier not in TIERS[1:]:
        return list(rows)
    return [row for row in rows if tier in row["tier"]]


# ---- Teacher preferences -----------------------------------------------

def load_preferences(path=PREFERENCES):
    if not path.exists():
        return {"pins": [], "recent": []}

    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Invalid QuestionBank library preferences")

    for name in ("pins", "recent"):
        values = data.get(name)
        if not isinstance(values, list) or not all(
            isinstance(value, str) for value in values
        ):
            raise ValueError("Invalid library preference: " + name)

    return data


def save_preferences(data, path=PREFERENCES):
    if path.exists():
        load_preferences(path)

    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=str(path.parent), delete=False
    ) as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        temporary = Path(handle.name)

    try:
        os.replace(str(temporary), str(path))
    finally:
        if temporary.exists():
            temporary.unlink()


def toggle_pin(data, key):
    pins = data["pins"]
    if key in pins:
        pins.remove(key)
    else:
        pins.append(key)


def remember(data, key):
    data["recent"] = (
        [key] + [item for item in data["recent"] if item != key]
    )[:RECENT_LIMIT]


def in_use(rows):
    """Every ladder that a newer one has not replaced."""
    return [row for row in rows if not row.get("older")]


def selected(rows, keys):
    lookup = {row["key"]: row for row in rows}
    return [lookup[key] for key in keys if key in lookup]