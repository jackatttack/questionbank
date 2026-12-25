"""Probability foundations: teaching plan (v1, all 26 stages).

Role: plan · Part of: questionbank/probability · Pure

Built to docs/PROBABILITY_FOUNDATIONS.txt. The example changes every stage or
two, and often inside a stage, so a student shows the idea and not the bag.

    A  1-2    what can happen?
    B  3-5    successful over possible
    C  6-8    what does the number mean?
    D  9-11   something has to happen
    E  12-15  work backwards
    F  16-18  what do you expect?
    G  19-21  what actually happened?
    H  22-24  how much evidence?
    I  25-26  put it together
"""

TOPIC = "Probability foundations"
KEY = "probability.foundations"
VERSION = 1

SKILL = "probability.foundations"

BLOCKS = (
    ("A", "What can happen?", 1, 2),
    ("B", "Successful over possible", 3, 5),
    ("C", "What does the number mean?", 6, 8),
    ("D", "Something has to happen", 9, 11),
    ("E", "Work backwards", 12, 15),
    ("F", "What do you expect?", 16, 18),
    ("G", "What actually happened?", 19, 21),
    ("H", "How much evidence?", 22, 24),
    ("I", "Put it together", 25, 26),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Put your hand in the bag",
     "possible possible possible possible_error",
     "One counter is picked from this bag at random, without looking."),
    ("What do we want to happen?",
     "successful successful successful successful_meaning",
     "A fair die is rolled. The outcomes a question asks for are called the "
     "successful outcomes."),
    ("Successful over possible",
     "fraction_boxes fraction_boxes fraction fraction_error",
     "Probability = successful outcomes ÷ possible outcomes. Do not simplify: "
     "the bottom number tells you how many there are to pick from."),
    ("Same bag, different question",
     "fraction fraction extreme extreme",
     "Use this bag for all four questions. One counter is picked at random."),
    ("Count for yourself",
     "fraction fraction fraction fraction_error",
     "Work out how many outcomes are possible, then how many are successful."),
    ("How likely?",
     "scale_word scale_mark extreme_event scale_error",
     "Every probability is between 0 and 1. The closer it is to 1, the more "
     "likely the event."),
    ("Three ways to say it",
     "convert_square convert convert convert_error",
     "A probability can be a fraction, a decimal or a percentage."),
    ("What does that number actually mean?",
     "meaning_square meaning_part meaning_rest meaning_error",
     "Turn a decimal into a percentage, and it tells you about real things."),
    ("Something has to happen",
     "total_one missing missing total_error",
     "Something has to happen, so the probabilities of all the different "
     "outcomes add up to 1."),
    ("It happens or it doesn’t",
     "complement complement complement complement_error",
     "Either it happens or it doesn’t, so the two probabilities add up to 1."),
    ("Share what is left",
     "share_equal share_twice share_algebra easier_event",
     "Find what is left out of 1, then use the extra clue."),
    ("How many are there?",
     "find_part find_part find_rest whole_number",
     "A probability tells you the share. Use it to find the number."),
    ("How many altogether?",
     "find_total find_total find_total total_too_small",
     "You know the share and how many are in it. Build up to the whole "
     "collection."),
    ("Use what is left",
     "left_total left_total left_total left_total",
     "First decide which share the number belongs to."),
    ("Change the bag",
     "change_count change_add change_share compare_bags",
     "When the collection changes, count it again."),
    ("How many heads would you expect?",
     "expect expect_why expect expect",
     "Say what you expect, then say why."),
    ("The same idea with a die",
     "expect_each expect expect expect_error",
     "Expected number = probability × number of times you try."),
    ("Use what you expect",
     "expect expect expect_trials expect_profit",
     "Find the expected number first."),
    ("What actually happened?",
     "observed_expect relative relative relative_error",
     "A die is rolled many times. Relative frequency = number of times "
     "it happened ÷ number of trials."),
    ("Jenny’s coin",
     "observed_expect relative judge_coin predict",
     "Jenny flips a coin 1,000 times to find out whether it is fair."),
    ("Which prediction would you trust?",
     "compare_predictions predict predict predict_error",
     "When nobody tells you the probability, use the results to estimate it."),
    ("Same proportion, more evidence",
     "relative compare_evidence try_it best_estimate",
     "Two results can give the same proportion. Look at how many trials there "
     "were."),
    ("Which results count?",
     "pool pool_error settle memory",
     "Decide which trials are new and which have already been counted."),
    ("Fair or biased?",
     "biased too_few conditions design_test",
     "Compare what happened with what you expected, and ask whether there were "
     "enough trials."),
    ("One calculation, three meanings",
     "known expect predict meanings",
     "Three questions with the same numbers. Do the answers mean the same "
     "thing?"),
    ("On your own",
     "review_table review_predict review_difference design_bag",
     "Decide what to do first. Show your working."),
)


def form_id(code):
    return SKILL + "." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Probability stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Probability position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]
