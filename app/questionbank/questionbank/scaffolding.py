"""Optional visual help in teaching order, separate from the maths.

Role: plan · Part of: questionbank · Pure

Each tuple starts at the first question of its stage. A short tuple leaves
the rest unaided. None can leave a discovery question alone before a cue.
Use only the student view to choose support. A given is never a cue.
"""

MATCH = "matching terms"
ROOTS = "matching roots"
PRODUCT = "multiplication sign"
SIGNS = "opposite signs"
CIRCLE = "centre and rim"
ONE_MOVE = "one move"
DIAGRAM = "supporting diagram"

# (Published ladder key, edition) -> stage -> cues in question order.
# Cards still belong to teaching_plans. The product cue follows the
# discussion AFTER Surds stage 10, on the next stage's first question.
PLANS = {
    ("simultaneous.linear", 2): {
        7: (MATCH, MATCH),
        8: (MATCH,),
    },
    ("surds.full", 2): {
        7: (ROOTS,),
        11: (PRODUCT,),
        16: (SIGNS,),
    },
    ("circle.theorems", 1): {
        stage: (CIRCLE,) * 4 for stage in (8, 9, 10)
    },
    ("linear.full", 3): {
        stage: (ONE_MOVE,) * 4 for stage in (1, 2, 3)
    },
}


def for_stage(sheet, stage, students):
    """One cue or None per visible question. No global question numbers."""
    edition = sheet["ladder"], sheet["version"]
    plan = PLANS.get(edition, {}).get(stage, ())
    cues = []
    for index, student in enumerate(students):
        cue = plan[index] if index < len(plan) else None
        # Fraction generators already choose support for the actual
        # variation. Never promote a hidden picture or drop a given.
        figure = student.get("figure")
        if (isinstance(figure, dict) and figure.get("role") == "supporting"
                and figure.get("teaching")):
            cue = DIAGRAM
        cues.append(cue)
    return tuple(cues)
