"""Shared runner for block-style ladders.

Role: plan · Part of: questionbank/ladders · Pure

A block-style ladder is a tuple of stage builders. Each builder takes rng
and returns that stage's rows; rng None means the authored Set A. vary()
turns the builders into (title, rows) stages:

    def sections(seed):
        yield from ladder_kit.vary(
            "simplifying", BUILDERS, plan.STAGES, seed, plan.expected_form)

Guarantees, for every seed:
- Set A (seed 0) is exactly the authored rows, or it raises.
- No visible question repeats anywhere in the ladder.
- Each stage's forms match the plan, position by position.
- The same seed always gives the same sheet (named, seeded Random).
"""

import hashlib
import json
from random import Random


def signature(question):
    """What a student sees: the prompt (or display) plus any figure."""
    visible = question.get(
        "prompt", question.get("display", question.get("expression")))
    raw = json.dumps([visible, question.get("figure")], sort_keys=True,
                     separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def vary(name, builders, plan_stages, seed, expected_form,
         first_stage=1, stage_numbers=None, attempts=120,
         retry=(ValueError,), positions=4, mark=signature):
    """Yield (title, rows) for each builder, in order.

    name           seeds the Random, e.g. "ratio.rates" (keep it stable:
                   changing it changes every generated set)
    plan_stages    the plan's STAGES rows; row[0] is the title
    expected_form  plan.expected_form(stage, position)
    first_stage    stage number of the first builder, or give
    stage_numbers  one stage number per builder
    attempts       tries per stage before giving up
    retry          errors that mean "try another rng" (never for Set A)
    """
    if type(seed) is not int or seed < 0:
        raise ValueError("Expected a non-negative integer seed")

    if stage_numbers is None:
        stage_numbers = range(first_stage, first_stage + len(builders))
    stage_numbers = list(stage_numbers)
    if len(stage_numbers) != len(builders):
        raise ValueError(name + ": builders and stage numbers disagree")

    seen = set()

    for index, (builder, stage) in enumerate(zip(builders, stage_numbers)):
        title = plan_stages[stage - 1][0]

        for attempt in range(attempts):
            if seed == 0 and attempt == 0:
                rng = None
            else:
                rng = Random("%s.%d.%d.%d" % (name, index, seed, attempt))

            try:
                rows = builder(rng)
            except retry:
                if rng is None:
                    raise
                continue

            marks = [mark(q) for q in rows]
            if len(set(marks)) == len(marks) and not seen.intersection(marks):
                break
            if rng is None:
                raise ValueError("Set A repeats a question in " + title)
        else:
            raise ValueError("Could not vary " + title)

        expected = [expected_form(stage, p) for p in range(1, positions + 1)]
        if [q["form"] for q in rows] != expected:
            raise ValueError("Unexpected teaching sequence in " + title)

        seen.update(marks)
        yield title, rows