"""Sampling and conclusions: teaching plan (v1, all 14 stages).

Role: plan · Part of: questionbank/statistics · Pure

Built to docs/STATS_SAMPLING.txt, the fourth of the eight Statistics ladders
in docs/STATS_FAMILY.txt. Every stage asks who is in the sample, who could be
missing, and what the sample can and cannot tell you. Many answers are reasons
in words, so the key gives one good answer and says when others are fine.
Stages 13 and 14 are independent practice.
"""

TOPIC = "Sampling and conclusions"
KEY = "statistics.sampling"
VERSION = 1

BLOCKS = (
    ("A", "Establish meaning", 1, 4),
    ("B", "Construct and interpret", 5, 8),
    ("C", "Reason and challenge", 9, 12),
    ("D", "Independent practice", 13, 14),
)

IDEAS = "sampling.ideas"
CHOOSING = "sampling.choosing"
ASKING = "sampling.asking"
ESTIMATES = "sampling.estimates"
JUDGING = "sampling.judging"

# Which skill owns each form code used below.
SKILLS = {
    IDEAS: "population sample_size one_observation census choose_method "
           "sample_drawback choose_across easy_to_reach missed_group "
           "bigger_same better_way",
    CHOOSING: "first_valid outside_list repeat_number select_members "
              "number_list use_generator repeats first_names step_size "
              "first_three last_item pattern_risk sampling_fraction "
              "allocation within_sections equal_numbers",
    ASKING: "leading_question fair_question overlapping_boxes better_boxes",
    ESTIMATES: "sample_percent scale_up scale_rest scale_two sample_gap "
               "response_rate two_percents no_reply_fraction least_greatest",
    JUDGING: "must_be_exact vary_or_bias more_reliable too_high "
             "better_sample certain_majority assess_prediction "
             "still_differs check_missing",
}
OWNER = {code: skill for skill, codes in SKILLS.items()
         for code in codes.split()}

# (title, form codes, instruction printed under the stage title)
STAGES = (
    # A. Establish meaning
    ("Who is in the list?",
     "population sample_size one_observation census",
     "The population is everyone the survey is about. The sample is the part "
     "that is asked."),
    ("Ask everyone?",
     "choose_method choose_method sample_drawback choose_across",
     "A census uses everyone or everything. A sample uses only some."),
    ("Who is missing?",
     "easy_to_reach missed_group bigger_same better_way",
     "Think about who has no chance of being asked."),
    ("Fair selection",
     "first_valid outside_list repeat_number select_members",
     "Read the random numbers in order, from left to right."),

    # B. Construct and interpret
    ("Plan a random sample",
     "number_list use_generator repeats first_names",
     "In a random sample, everyone has the same chance of being chosen."),
    ("Regular steps", "step_size first_three last_item pattern_risk",
     "The sample moves through the list in equal steps."),
    ("Keep the proportions",
     "sampling_fraction allocation within_sections equal_numbers",
     "Each section should have the same share of the sample as it has of the "
     "club."),
    ("Better questions",
     "leading_question fair_question overlapping_boxes better_boxes",
     "A fair question does not suggest an answer, and every answer fits "
     "exactly one box."),

    # C. Reason and challenge
    ("Scale up", "sample_percent scale_up scale_rest must_be_exact",
     "Use the share in the sample to estimate the whole group."),
    ("Samples vary", "scale_two sample_gap vary_or_bias more_reliable",
     "Two random samples of the same group do not have to agree."),
    ("People who do not reply",
     "response_rate sample_percent scale_up too_high",
     "Check which group each percentage is a percentage of."),
    ("The council’s decision",
     "two_percents better_sample scale_up certain_majority",
     "Two surveys asked the same question."),

    # D. Independent practice
    ("Sampling: practice 1",
     "sample_percent assess_prediction allocation still_differs",
     "Show your working and give your reasons."),
    ("Sampling: practice 2",
     "scale_up no_reply_fraction least_greatest check_missing",
     "Show your working and give your reasons."),
)


def form_id(code):
    return OWNER[code] + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Sampling stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Sampling position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
