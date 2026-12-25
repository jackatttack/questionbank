"""Three Ratio ladders, made from the stages of the first, long one.

Role: plan · Part of: questionbank/ratio · Pure

    ratio.sharing      Ratio and sharing
    proportion.full    Proportion and rates
    ratio.problems     Ratio problems

Ratio (ratio.full) had 81 stages. These three share its question makers and
its sets, so Set 7 here asks what Set 7 asked there. A number in a plan is a
stage of ratio.full. A name is a stage written in ratio_new.py, and practice
draws one question from each of four stages.

ratio.full stays in ladders.py for work that was saved with it.
"""

from random import Random

from . import ladder_kit, ratio_changing, ratio_ladder, ratio_new
from . import ratio_plan as old
from .ratio_review import MODULES


# ---- Plans (editable) ------------------------------------------------

PREFIX = "Higher - "       # the ladders have their own Higher banner

# (stage of ratio.full, instruction printed under the title)
SHARING = (
    (1, "Keep the order the question uses."),
    (2, "The first word goes with the first number."),
    (3, "Write all three numbers in the order asked."),
    (4, "Decide if the question is about a part or about the whole."),
    (5, "Read each question to see what is being compared."),
    (6, "Every group is the same."),
    (7, "Each group must have the same mix of colours."),
    (8, "Multiply or divide every part by the same number."),
    (10, "Use the largest number that divides both parts."),
    (11, "Keep going until no number divides both parts."),
    (12, "Divide all three parts by the same number."),
    (13, "Change to the same unit first."),
    (14, "Make every part a whole number first."),
    (15, "Divide both parts so that one of them is 1."),
    (16, "Write the ratios in the same form to compare them."),
    (17, "Choose a method for each question."),
    (18, "Every pile holds the same amount."),
    (19, "Find one part first."),
    (20, "Count all three shares when you add the parts."),
    (21, "Use the share you know to find one part."),
    (22, "Use the share you know to find one part, then all the parts."),
    (23, "How many extra parts make the difference?"),
    (24, "How many parts does the amount in the question cover?"),
    (25, "One part can be a fraction or a decimal."),
    (26, "Every part has the same size, k."),
    (27, "Check what the amount in each question stands for."),
    (41, "Find the total number of parts first."),
    (54, "The shared letter already has the same number in both ratios."),
    (55, "Make the shared letter the same number in both ratios."),
    (56, "Find the real amounts first, then make the change."),
    ("practice", "Ratio and sharing: practice",
     "Decide what each amount stands for before you start.",
     (("sharing", 3, 3), ("sharing", 6, 3), ("changing", 2, 3),
      ("changing", 3, 3))),
)

PROPORTION = (
    (28, "Do the same to both rows."),
    (29, "Find the value of one first."),
    (30, "Look for a number to multiply or divide by."),
    (31, "The multiplier can be a fraction."),
    (32, "Compare the number of people first."),
    (33, "Decide if you need to multiply or divide."),
    (34, "Compare the cost of the same amount."),
    ("new", "Special offers",
     "Work out what is really paid, and what is really bought.",
     "scaling.offer scaling.offer scaling.offer scaling.offer",
     ratio_new.offers),
    (35, "Keep track of the units."),
    (36, "If one doubles, does the other double too?"),
    (37, "Choose a method for each question."),
    (45, "The cost of one is a rate."),
    (46, "Speed = distance ÷ time."),
    (47, "Change the units before you use the numbers."),
    (48, "Density = mass ÷ volume."),
    (49, "Pressure = force ÷ area."),
    (50, "Find how much is done in one unit of time."),
    (51, "For the same job, workers × days stays constant if everyone works "
         "at the same rate. What stays constant in each problem?"),
    (52, "A direct proportion graph is a straight line through (0, 0)."),
    (53, "Choose a method for each question."),
    ("practice", "Proportion and rates: practice 1",
     "Choose a method for each question.",
     (("scaling", 4, 1), ("scaling", 7, 4), ("rates", 3, 2),
      ("rates", 7, 4))),
    ("new", "Rates on top of rates",
     "Work out what happens in one minute, or in one hour.",
     "rates.layered rates.layered rates.together rates.together",
     ratio_new.layers),
    ("new", "When both units change",
     "Change one unit at a time.",
     "rates.two_units rates.two_units rates.two_units rates.two_units",
     ratio_new.two_units),
    (65, "In direct proportion y ÷ x stays the same. In inverse proportion "
         "x × y stays the same."),
    (66, "Use the pair you know to find k."),
    (67, "Write the formula with k first."),
    ("new", "Working back to x",
     "Find k first. Then use the new value of y.",
     "proportion.back_to_x proportion.back_to_x proportion.back_to_x "
     "proportion.back_to_x",
     ratio_new.back_to_x),
    (68, "Write the new x as a multiple of the old x. Find the multiplier "
         "for y."),
    ("practice", "Proportion and rates: practice 2",
     "Choose a method for each question.",
     (("proportion", 3, 1), ("proportion", 4, 3), ("proportion", 5, 1),
      ("rates", 3, 3))),
)

PROBLEMS = (
    ("new", "The ratio is a clue",
     "Think about what each ratio counts.",
     "change.from_totals change.hidden_groups change.whole_people "
     "change.scaled_letters",
     ratio_new.clues),
    (59, "Call one part k, and write the change as an equation."),
    (60, "Find what stays the same."),
    (61, "The total stays the same when something moves between groups."),
    (62, "Follow one change at a time."),
    (63, "Choose a method for each question."),
    (70, "x : y = 3 : 4 means x/y = 3/4."),
    (71, "Write the ratio as two equal fractions."),
    (72, "Write each ratio as two equal fractions, then solve."),
    (73, "Write every letter in terms of k."),
    (74, "Write every letter in terms of k."),
    (75, "Collect the x terms on one side and the y terms on the other."),
    (76, "Think about powers and roots."),
    (77, "Show every step."),
    (79, "Simplify each surd first."),
    ("practice", "Ratio problems: practice",
     "Choose a method for each question.",
     (("changing", 4, 2), ("changing", 5, 3), ("algebraic", 3, 1),
      ("algebraic", 6, 3))),
)


# A practice question whose words lean on the question before it, and the
# same question with words of its own.
STANDALONE = {("changing", 4, 2): ratio_changing.club_alone}


# ---- One ladder ------------------------------------------------------

def old_code(block, stage, position):
    return old.REVIEW_BLOCKS[block][stage - 1][1].split()[position - 1]


class Family:
    """A ladder and its plan, as ladders.py and StagePaper use them."""

    VERSION = 1

    def __init__(self, key, topic, rows):
        self.KEY = key
        self.TOPIC = topic
        self.rows = rows
        self.__name__ = __name__      # Atlas names the file a ladder is in
        self.STAGES = tuple(self.stage(row) for row in rows)
        self.PLACEMENTS = old.PLACEMENTS if any(
            form in old.BORROWED for _, forms, _ in self.STAGES
            for form in forms) else ()

    def stage(self, row):
        """(title, four form names, instruction)"""
        if row[0] == "new":
            return row[1], tuple(map(old.form_id, row[3].split())), row[2]
        if row[0] == "practice":
            return (row[1], tuple(old.form_id(old_code(*pick))
                                  for pick in row[3]), row[2])
        title, codes = old.STAGES[row[0] - 1]
        if title.startswith(PREFIX):
            title = title[len(PREFIX):]
        return title, tuple(map(old.form_id, codes.split())), row[1]

    def expected_form(self, stage, position):
        return self.STAGES[stage - 1][1][position - 1]

    def instruction(self, stage):
        return self.STAGES[stage - 1][2]

    def written(self, seed):
        """The new stages, by title."""
        places = [n for n, row in enumerate(self.rows, 1) if row[0] == "new"]
        return dict(ladder_kit.vary(
            self.KEY, [self.rows[n - 1][4] for n in places], self.STAGES,
            seed, self.expected_form, stage_numbers=places))

    def practice(self, stage, picks, seed, seen):
        """One fresh question from each of four stages, never a repeat."""
        for attempt in range(200):
            rng = Random("%s.practice.%d.%d.%d" % (self.KEY, stage, seed,
                                                   attempt))
            try:
                rows = [STANDALONE.get(pick, dict)(
                            MODULES[pick[0]].BUILDERS[pick[1] - 1](
                                rng)[pick[2] - 1]) for pick in picks]
            except ValueError:
                continue
            marks = {ladder_kit.signature(row) for row in rows}
            if len(marks) == len(rows) and not marks & seen:
                return rows
        raise ValueError("Could not build " + self.STAGES[stage - 1][0])

    def sections(self, seed):
        wanted = {old.STAGES[row[0] - 1][0] for row in self.rows
                  if type(row[0]) is int}
        borrowed = {}
        for block in ratio_ladder.BLOCKS[:-1]:         # all but the reviews
            titles = {row[0] for row in block_rows(block)}
            if titles & wanted:
                borrowed.update(block.sections(seed))
        written = self.written(seed)

        found, seen = [], set()
        for number, row in enumerate(self.rows, 1):
            title = self.STAGES[number - 1][0]
            if row[0] == "practice":
                found.append(None)
                continue
            rows = (written[title] if row[0] == "new"
                    else borrowed[old.STAGES[row[0] - 1][0]])
            seen.update(map(ladder_kit.signature, rows))
            found.append(rows)

        for number, row in enumerate(self.rows, 1):
            rows = found[number - 1]
            if rows is None:
                rows = self.practice(number, row[3], seed, seen)
                seen.update(map(ladder_kit.signature, rows))
            if [q["form"] for q in rows] != list(self.STAGES[number - 1][1]):
                raise ValueError("Unexpected teaching sequence in "
                                 + self.STAGES[number - 1][0])
            yield self.STAGES[number - 1][0], rows


def block_rows(block):
    """The plan rows a block of ratio.full teaches."""
    name = next(name for name, module in MODULES.items() if module is block)
    return old.REVIEW_BLOCKS[name]


# ---- The ladders -----------------------------------------------------

LADDERS = tuple(Family(*settings) for settings in (
    ("ratio.sharing", "Ratio", SHARING),
    ("proportion.full", "Ratio", PROPORTION),
    ("ratio.problems", "Ratio", PROBLEMS),
))
