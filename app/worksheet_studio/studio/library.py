"""Local catalogue, saved sets and review notes.

Role: gather, save · Part of: worksheet_studio
"""

from dataclasses import asdict
from datetime import datetime, timezone
import json
from pathlib import Path
import tempfile
import os
from questionbank import ladders
from .ivory import render

HOME = Path(__file__).resolve().parents[1] / "local"


def inventory(bank):
    topics = {}
    for skill in bank.skills.values():
        topics.setdefault(
            (skill.area, skill.topic),
            dict(area=skill.area, title=skill.topic, forms=[], plans=[]),
        )
    for key, plan in ladders.LADDERS.items():
        example = ladders.build(bank, key, 0)
        forms = [q["form"] for q in ladders.questions(example)]
        homes = [
            entry for entry in topics.values()
            if entry["title"] == plan.TOPIC
            and (
                not hasattr(plan, "AREA")
                or entry["area"] == plan.AREA
            )
        ]
        if len(homes) != 1:
            raise ValueError("Expected one catalogue home for " + key)
        homes[0]["plans"].append(
            dict(key=key, order=forms, groups=[g["title"] for g in example["sections"]])
        )
    for f in bank.forms.values():
        skill = bank.skills[f.skill]
        item = asdict(f)
        item.update(
            skill_name=skill.title,
            dependencies=[bank.skills[k].title for k in bank.prerequisites(f.id)],
        )
        topics[skill.area, skill.topic]["forms"].append(item)
    return list(topics.values())


def save(sheet, home=HOME):
    folder = home / "sets" / sheet["id"]
    folder.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=str(folder)) as work:
        tmp = Path(work)
        render(ladders.student(sheet), tmp / "Practice.pdf")
        render(sheet, tmp / "Answers.pdf", True)
        (tmp / "sheet.json").write_text(
            json.dumps(sheet, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        for name in ("Practice.pdf", "Answers.pdf", "sheet.json"):
            os.replace(str(tmp / name), str(folder / name))
    return folder


def recent(home=HOME):
    paths = sorted(
        (home / "sets").glob("*/sheet.json"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    rows = []
    for p in paths:
        data = json.loads(p.read_text(encoding="utf-8"))
        rows.append(dict(id=data["id"], seed=data["seed"], topic=data["topic"]))
    return rows


def note(scope, target, text, home=HOME):
    if not text.strip():
        return
    home.mkdir(parents=True, exist_ok=True)
    entry = dict(
        time=datetime.now(timezone.utc).isoformat(),
        scope=scope,
        target=target,
        note=text,
    )
    with (home / "reviews.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")