"""Foundation or Higher: the tier of every ladder, stage and question.

Role: contracts, settings, check · Part of: questionbank/ladders · Pure

    tier(key, version, stage)     "foundation" or "higher" for one stage
    tier(key, version, stage, 4)  the same for the stage's fourth question
    label(key, version)           "Foundation", "Higher" or "Foundation + Higher"
    placed(key, version)          the ladder's Progression, or None

PUBLISHED gives every ladder its boundary: its Foundation stages come first
and its Higher stages after them. Every question takes the tier of its
stage, apart from the few named in higher_questions. A form's own tiers only say where it may be used, so a Higher stage
may revisit shared content, but a Foundation stage never holds a question
that is Higher only (validate checks this).
"""

from dataclasses import dataclass


FOUNDATION = "foundation"
HIGHER = "higher"
FULL = "full"
TIERS = (FOUNDATION, HIGHER)


@dataclass(frozen=True)
class Progression:
    foundation_stages: int
    total_stages: int
    challenge_stages: int = 0   # optional Grade 9 stages at the very end
    higher_early: tuple = ()    # Higher stages taught before the boundary
    foundation_late: tuple = () # Foundation stages taught after it
    higher_questions: tuple = () # (stage, question) pairs in Foundation stages

    def __post_init__(self):
        if type(self.foundation_stages) is not int:
            raise TypeError("Expected an integer Foundation boundary")

        if type(self.total_stages) is not int:
            raise TypeError("Expected an integer stage count")

        if self.total_stages < 1:
            raise ValueError("A progression must contain a stage")

        if not 0 <= self.foundation_stages <= self.total_stages:
            raise ValueError("Foundation boundary outside progression")

        if type(self.challenge_stages) is not int:
            raise TypeError("Expected an integer challenge count")

        if not 0 <= self.challenge_stages <= self.higher_stages:
            raise ValueError("Challenge stages must sit inside Higher")

        if any(not 1 <= stage <= self.foundation_stages
               for stage in self.higher_early):
            raise ValueError("An early Higher stage is before the boundary")

        if any(not self.foundation_stages < stage <= self.total_stages
               for stage in self.foundation_late):
            raise ValueError("A late Foundation stage is after the boundary")

    @property
    def higher_stages(self):
        return self.total_stages - self.foundation_stages

    @property
    def has_foundation(self):
        return self.foundation_stages > 0

    @property
    def has_higher(self):
        return self.higher_stages > 0

    def placement(self, stage, question=None):
        """The tier of a one-based stage, or of one of its questions."""
        if type(stage) is not int or not 1 <= stage <= self.total_stages:
            raise ValueError("Invalid teaching stage")

        if stage in self.higher_early:
            return HIGHER
        if (stage, question) in self.higher_questions:
            return HIGHER
        if stage in self.foundation_late:
            return FOUNDATION
        return FOUNDATION if stage <= self.foundation_stages else HIGHER

    def bounds(self, scope):
        """Return zero-based section slice boundaries."""
        if scope == FULL:
            return 0, self.total_stages

        if scope == FOUNDATION:
            if not self.has_foundation:
                raise ValueError("No Foundation section")
            return 0, self.foundation_stages

        if scope == HIGHER:
            if not self.has_higher:
                raise ValueError("No Higher extension")
            return self.foundation_stages, self.total_stages

        raise ValueError("Unknown teaching scope: " + str(scope))


# ---- Published teaching boundaries ------------------------------------

# Progression(Foundation stages, all stages). Foundation covers content on
# the Foundation papers up to about Grade 5. Everything else is Higher.
PUBLISHED = {
    # Number
    ("fractions.full", 1): Progression(39, 45, challenge_stages=1),
    ("factors.full", 1): Progression(26, 30, foundation_late=(28,)),
    ("indices.full", 2): Progression(16, 31, challenge_stages=4),
    ("standard_form.full", 1): Progression(71, 76),
    ("standard_form.full", 2): Progression(67, 72),
    ("standard_form.writing", 1): Progression(34, 34),
    ("standard_form.calculating", 1): Progression(25, 25),
    ("standard_form.problems", 1): Progression(8, 13),
    ("fractions.understanding", 1): Progression(17, 17),
    ("fractions.calculating", 1): Progression(17, 17),
    ("fractions.problems", 1): Progression(5, 11, challenge_stages=1),
    ("straight_lines.equations", 1): Progression(29, 29),
    ("straight_lines.perpendicular", 1): Progression(
        0, 14, challenge_stages=2),
    ("similarity.lengths", 1): Progression(19, 19),
    ("similarity.volumes", 1): Progression(
        0, 21, foundation_late=(14, 15, 16, 17)),
    ("percentages.full", 1): Progression(33, 36),
    ("sequences.full", 1): Progression(24, 32),
    ("inequalities.full", 2): Progression(23, 33),
    ("statistics.displays", 1): Progression(14, 14),
    ("statistics.tables", 1): Progression(14, 14),
    ("statistics.pie", 1): Progression(14, 14),
    ("statistics.sampling", 1): Progression(14, 14),
    ("statistics.scatter", 1): Progression(14, 14),
    ("statistics.histogram", 1): Progression(0, 16),
    ("statistics.cumulative", 1): Progression(0, 14),
    ("statistics.box", 1): Progression(0, 14),
    ("surds.full", 2): Progression(0, 24),
    ("ratio.full", 1): Progression(58, 81),
    ("ratio.sharing", 1): Progression(31, 31),
    ("proportion.full", 1): Progression(21, 29),
    ("ratio.problems", 1): Progression(0, 16),
    ("number.mixed", 1): Progression(15, 18, challenge_stages=1),

    # Algebra
    ("simplifying.full", 2): Progression(40, 40),
    ("simplifying.full", 3): Progression(26, 26),
    ("substitution.full", 2): Progression(32, 32),
    ("expanding.full", 2): Progression(18, 25, challenge_stages=1),
    ("factorising.full", 3): Progression(14, 21, challenge_stages=1),
    ("linear.full", 3): Progression(22, 25, higher_early=(14, 16, 17)),
    ("formulae.full", 2): Progression(18, 28),
    ("algebraic_fractions.full", 3): Progression(0, 32),
    ("straight_lines.full", 2): Progression(30, 44, challenge_stages=2),
    ("quadratics.factorising", 1): Progression(16, 30),
    ("quadratics.solving", 1): Progression(16, 24),
    ("quadratics.graphs", 1): Progression(18, 28),
    ("quadratics.formula", 1): Progression(0, 16),
    ("quadratics.square", 1): Progression(0, 29),
    ("quadratics.connected", 2): Progression(0, 17, challenge_stages=2),
    ("simultaneous.linear", 1): Progression(31, 40),
    ("simultaneous.linear", 2): Progression(23, 32),

    # Geometry and statistics
    ("perimeter.linear", 1): Progression(10, 12),
    ("angles.foundations", 1): Progression(18, 18),
    ("angles.parallel", 1): Progression(20, 20),
    ("angles.triangles", 1): Progression(18, 18),
    ("angles.polygons", 1): Progression(17, 18),
    ("angles.polygons", 2): Progression(17, 19),
    ("angles.connected", 1): Progression(17, 17),
    ("bearings.full", 1): Progression(26, 28, higher_early=(23,)),
    ("pythagoras.full", 1): Progression(19, 28, higher_early=(14,),
                                        higher_questions=((18, 4),)),
    ("pythagoras.full", 2): Progression(19, 29, higher_early=(14,),
                                        higher_questions=((18, 4),)),
    ("trigonometry.right", 1): Progression(31, 34),
    ("trigonometry.right", 2): Progression(19, 22),
    ("trigonometry.connected", 1): Progression(12, 16, challenge_stages=1),
    ("trigonometry.area", 1): Progression(0, 20, challenge_stages=1),
    ("trigonometry.cosine", 1): Progression(0, 28, challenge_stages=1),
    ("area.circles", 1): Progression(16, 20, challenge_stages=1),
    ("trigonometry.sine", 1): Progression(0, 27, challenge_stages=1),
    ("trigonometry.sine", 2): Progression(0, 21, challenge_stages=1),
    ("trigonometry.exact", 1): Progression(18, 25, challenge_stages=1),
    ("transformation.moves", 1): Progression(24, 24),
    ("transformation.turn", 1): Progression(24, 24),
    ("transformation.scale", 1): Progression(18, 28),
    ("transformation.combine", 1): Progression(0, 16),
    ("vector.full", 1): Progression(8, 32),
    ("similarity.full", 1): Progression(
        19, 40, foundation_late=(33, 34, 35, 36)),
    ("circle.theorems", 1): Progression(0, 28),
    ("circle.tangents", 1): Progression(0, 24),
    ("circle.connected", 1): Progression(0, 20),
    ("averages.full", 1): Progression(26, 28),
    ("probability.foundations", 1): Progression(26, 26),
    ("probability.trees", 1): Progression(16, 28),

    # Earlier editions, kept for saved sets
    ("factorising.full", 1): Progression(7, 11),
    ("factorising.full", 2): Progression(9, 16, challenge_stages=1),
    ("linear.full", 2): Progression(21, 24),
    ("formulae.full", 1): Progression(13, 18),
    ("straight_lines.full", 1): Progression(18, 26, challenge_stages=1),
    ("indices.full", 1): Progression(16, 30, challenge_stages=3),
    ("inequalities.full", 1): Progression(23, 32),
    ("algebraic_fractions.full", 2): Progression(0, 31),
    ("quadratics.connected", 1): Progression(0, 16, challenge_stages=1),
}


# ---- Asking for a tier ------------------------------------------------

def placed(key, version):
    return PUBLISHED.get((key, version))


def tier(key, version, stage, question=None):
    """The tier of a stage or one question, or None before there is one."""
    plan = placed(key, version)
    return plan.placement(stage, question) if plan else None


def label(key, version):
    plan = placed(key, version)
    if plan is None:
        return ""
    found = {plan.placement(stage)
             for stage in range(1, plan.total_stages + 1)}
    return " + ".join(name.capitalize() for name in TIERS
                      if name in found)


def published(sheet):
    """Return an authored boundary only for a recognised edition."""
    edition = sheet["ladder"], sheet["version"]
    plan = PUBLISHED.get(edition)

    if plan is not None:
        if len(sheet["sections"]) != plan.total_stages:
            raise ValueError("Published progression and sheet disagree")

    return plan


def transition(sheet):
    """Describe the first Higher stage for presentation."""
    plan = published(sheet)

    if plan is None or not plan.has_higher or not plan.has_foundation:
        return None

    return summary(sheet, plan)


def crossing(sheet):
    """Where Foundation stops, in words, or "" for a ladder of one tier."""
    line = transition(sheet)
    if line is None:
        return ""
    words = "Foundation to Q%d, Higher from Q%d" % (
        line["foundation_questions"], line["first_higher_question"])
    early = [str(stage) for stage in published(sheet).higher_early]
    if early:
        words += ". %s %s also Higher" % (
            "Stage" if len(early) == 1 else "Stages",
            early[0] + " is" if len(early) == 1 else
            "%s and %s are" % (", ".join(early[:-1]), early[-1]))
    return words


def challenge(sheet):
    """Describe the optional final challenge block, or None.

    index      zero-based section index of the first challenge stage
    questions  questions before it (the "Higher complete Q60" number)
    """
    plan = published(sheet)

    if plan is None or not plan.challenge_stages:
        return None

    index = plan.total_stages - plan.challenge_stages
    return {
        "index": index,
        "questions": sum(
            len(group["questions"]) for group in sheet["sections"][:index]
        ),
    }


def validate(bank, groups, progression):
    """Check an authored progression against classified question forms."""
    if len(groups) != progression.total_stages:
        raise ValueError(
            "Expected %d stages, received %d"
            % (progression.total_stages, len(groups))
        )

    for stage, group in enumerate(groups, 1):
        if isinstance(group, dict):
            title = group["title"]
            rows = group["questions"]
        else:
            title, rows = group

        if not rows:
            raise ValueError("Empty teaching stage: " + title)

        for position, item in enumerate(rows, 1):
            form = bank.forms[item["form"]]
            placement = progression.placement(stage, position)

            if placement not in form.tiers:
                raise ValueError(
                    "Stage %d question %d in %s is not eligible for %s: %s"
                    % (
                        stage,
                        position,
                        title,
                        placement,
                        form.id,
                    )
                )

    return True


def summary(sheet, progression):
    """Describe the authored stopping point without changing the sheet."""
    groups = sheet["sections"]

    if len(groups) != progression.total_stages:
        raise ValueError("Sheet and progression disagree")

    boundary = progression.foundation_stages

    foundation = sum(
        len(group["questions"])
        for group in groups[:boundary]
    )

    higher = sum(
        len(group["questions"])
        for group in groups[boundary:]
    )

    return {
        "foundation_stages": boundary,
        "higher_stages": progression.higher_stages,
        "total_stages": progression.total_stages,
        "foundation_questions": foundation,
        "higher_questions": higher,
        "total_questions": foundation + higher,
        "first_higher_question": (
            foundation + 1 if higher else None
        ),
    }


def selection(sheet, progression, scope=FULL):
    """Select original sections while retaining their source numbering."""
    groups = sheet["sections"]

    if len(groups) != progression.total_stages:
        raise ValueError("Sheet and progression disagree")

    start, stop = progression.bounds(scope)

    first = 1 + sum(
        len(group["questions"])
        for group in groups[:start]
    )

    selected = groups[start:stop]

    return {
        "sheet_id": sheet["id"],
        "ladder": sheet["ladder"],
        "version": sheet["version"],
        "seed": sheet["seed"],
        "topic": sheet["topic"],
        "scope": scope,
        "first_question": first,
        "first_stage": start + 1,
        "sections": selected,
    }


def available(progression):
    """Return meaningful export choices for a teaching ladder."""
    choices = [FULL]

    if progression.has_foundation and progression.has_higher:
        choices = [FOUNDATION, FULL, HIGHER]

    return tuple(choices)