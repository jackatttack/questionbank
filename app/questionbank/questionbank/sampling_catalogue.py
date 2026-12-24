"""Curriculum forms for the Sampling and conclusions ladder.

Role: settings · Part of: questionbank/statistics · Pure

GCSE S1 (sampling and its limits), with S5 where a sample describes a
population. Everything here is shared by both tiers. Equal steps and equal
proportions are taught as uses of spacing and ratio, without their formal
names. Grades are teaching estimates.
"""

from .catalogue import APPLIED, BOTH, PROBLEM, REASONING, TECHNIQUE
from .sampling_plan import (ASKING, CHOOSING, ESTIMATES, IDEAS, JUDGING,
                            TOPIC)


# (skill, key, title, specification, grades, marks, objective)
FORMS = (
    (IDEAS, "population", "Name the population of a survey", "S1", (1, 3), 1,
     TECHNIQUE),
    (IDEAS, "sample_size", "State the size of a sample", "S1", (1, 2), 1,
     TECHNIQUE),
    (IDEAS, "one_observation", "Say what one piece of data is", "S1", (2, 3),
     1, REASONING),
    (IDEAS, "census", "Describe a census", "S1", (2, 3), 1, TECHNIQUE),
    (IDEAS, "choose_method", "Choose between a census and a sample", "S1",
     (3, 4), 2, REASONING),
    (IDEAS, "sample_drawback", "Give a drawback of a sample", "S1", (3, 4), 1,
     REASONING),
    (IDEAS, "choose_across", "Take a sample from every batch", "S1", (3, 4),
     1, REASONING),
    (IDEAS, "easy_to_reach", "Say who a survey is likely to reach", "S1",
     (2, 3), 1, REASONING),
    (IDEAS, "missed_group", "Name a group that a survey misses", "S1",
     (3, 4), 1, REASONING),
    (IDEAS, "bigger_same", "Explain why a larger biased sample is biased",
     "S1", (3, 5), 1, REASONING),
    (IDEAS, "better_way", "Suggest a fairer way to take a sample", "S1",
     (3, 4), 2, REASONING),

    (CHOOSING, "first_valid", "Use the first valid random number", "S1",
     (2, 3), 1, TECHNIQUE),
    (CHOOSING, "outside_list", "Explain why a random number is skipped",
     "S1", (2, 3), 1, REASONING),
    (CHOOSING, "repeat_number", "Explain why a repeat is skipped", "S1",
     (2, 3), 1, REASONING),
    (CHOOSING, "select_members", "Choose a sample with random numbers", "S1",
     (3, 4), 2, TECHNIQUE),
    (CHOOSING, "number_list", "Number a list for a random sample", "S1",
     (3, 4), 1, TECHNIQUE),
    (CHOOSING, "use_generator", "Describe how to choose at random", "S1",
     (3, 4), 1, TECHNIQUE),
    (CHOOSING, "repeats", "Say what to do with a repeated number", "S1",
     (3, 4), 1, TECHNIQUE),
    (CHOOSING, "first_names", "Explain why the first names are not random",
     "S1", (3, 4), 1, REASONING),
    (CHOOSING, "step_size", "Find the step through a list", "S1", (2, 3), 1,
     TECHNIQUE),
    (CHOOSING, "first_three", "List a sample taken in equal steps", "S1",
     (2, 3), 1, TECHNIQUE),
    (CHOOSING, "last_item", "Find the last item of a sample", "S1", (3, 4), 1,
     TECHNIQUE),
    (CHOOSING, "pattern_risk", "Explain a risk of equal steps", "S1", (4, 5),
     1, REASONING),
    (CHOOSING, "sampling_fraction", "Find the fraction that is sampled",
     "S1", (3, 4), 1, TECHNIQUE),
    (CHOOSING, "allocation", "Share a sample in proportion", ("S1", "R5"),
     (4, 5), 3, APPLIED),
    (CHOOSING, "within_sections", "Choose at random in each section", "S1",
     (3, 5), 1, REASONING),
    (CHOOSING, "equal_numbers", "Explain why equal numbers are not fair",
     "S1", (4, 5), 1, REASONING),

    (ASKING, "leading_question", "Criticise a survey question", "S1", (3, 4),
     1, REASONING),
    (ASKING, "fair_question", "Write a fair survey question", "S1", (3, 4), 2,
     REASONING),
    (ASKING, "overlapping_boxes", "Criticise response boxes", "S1", (3, 4), 1,
     REASONING),
    (ASKING, "better_boxes", "Write better response boxes", "S1", (3, 4), 2,
     TECHNIQUE),

    (ESTIMATES, "sample_percent", "Find a percentage of a sample", "S1",
     (2, 4), 1, TECHNIQUE),
    (ESTIMATES, "scale_up", "Estimate a total from a sample", ("S1", "S5"),
     (4, 5), 2, APPLIED),
    (ESTIMATES, "scale_rest", "Estimate the rest of a population",
     ("S1", "S5"), (3, 4), 1, TECHNIQUE),
    (ESTIMATES, "scale_two", "Estimate a total from two samples",
     ("S1", "S5"), (4, 5), 3, APPLIED),
    (ESTIMATES, "sample_gap", "Compare two estimates", "S1", (2, 3), 1,
     TECHNIQUE),
    (ESTIMATES, "response_rate", "Find the percentage who reply", "S1",
     (3, 4), 1, TECHNIQUE),
    (ESTIMATES, "two_percents", "Compare the results of two surveys", "S1",
     (3, 4), 2, TECHNIQUE),
    (ESTIMATES, "no_reply_fraction", "Find the fraction who do not reply",
     "S1", (3, 4), 2, TECHNIQUE),
    (ESTIMATES, "least_greatest", "Find the limits when some do not reply",
     "S1", (5, 5), 2, PROBLEM),

    (JUDGING, "must_be_exact", "Say whether an estimate is exact",
     ("S1", "S5"), (3, 4), 1, REASONING),
    (JUDGING, "vary_or_bias", "Explain why two samples differ", ("S1", "S5"),
     (4, 5), 1, REASONING),
    (JUDGING, "more_reliable", "Make an estimate more reliable", "S1",
     (3, 4), 1, REASONING),
    (JUDGING, "too_high", "Explain an effect of people who do not reply",
     "S1", (4, 5), 1, REASONING),
    (JUDGING, "better_sample", "Choose the better of two samples",
     ("S1", "S5"), (4, 5), 2, REASONING),
    (JUDGING, "certain_majority", "Question the certainty of a result",
     ("S1", "S5"), (4, 5), 1, REASONING),
    (JUDGING, "assess_prediction", "Assess a prediction from a sample",
     ("S1", "S5"), (4, 5), 3, REASONING),
    (JUDGING, "still_differs", "Explain the limits of a fair sample",
     ("S1", "S5"), (4, 5), 1, REASONING),
    (JUDGING, "check_missing", "Check for bias from missing replies", "S1",
     (5, 5), 2, PROBLEM),
)


def build(bank):
    skill = bank.skill
    skill(IDEAS, "Say who a sample stands for", "Statistics", TOPIC)
    skill(CHOOSING, "Choose a fair sample", "Statistics", TOPIC, (IDEAS,))
    skill(ASKING, "Write fair survey questions", "Statistics", TOPIC)
    skill(ESTIMATES, "Estimate from a sample", "Statistics", TOPIC, (IDEAS,))
    skill(JUDGING, "Judge what a sample can show", "Statistics", TOPIC,
          (ESTIMATES,))
    for owner, key, title, spec, grade, marks, objective in FORMS:
        bank.form(owner, key, title, spec, grade, marks, tier=BOTH,
                  ao=objective, model="statistics", state="implemented")
    return bank
