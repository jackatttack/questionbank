"""Sampling and conclusions v1: who was asked, and what can they tell you?

Role: generate · Part of: questionbank/statistics · Pure

All 14 stages, and the ladder's public face: KEY, TOPIC and sections(seed).
Built to docs/STATS_SAMPLING.txt. The people asked, the people who reply and
the people who agree are always three separate counts. Facts sit in a panel
over the stage, so any question can also be printed on its own.
"""

from fractions import Fraction as F

from . import ladder_kit
from . import sampling_plan as plan
from .probability_work import chosen, need, pick
from .statistics_work import (
    above, asker, cards, given, joined, numbered, on_card, ordinal, simplest,
    table, together)


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION

question = asker(plan)
OTHERS = "Other sensible answers are fine."


def percent(part, total):
    """A whole-number percentage, or another draw."""
    value = F(100 * part, total)
    need(value.denominator == 1)
    return int(value)


def scaled(part, sample, whole):
    """The estimate for the whole group, as a whole number."""
    value = F(part * whole, sample)
    need(value.denominator == 1)
    return int(value)


def share_step(part, sample, whole):
    return "%d/%d × %d = %d" % (part, sample, whole,
                                scaled(part, sample, whole))


# ---- A. Establish meaning --------------------------------------------

# (place, people, who asks, what is asked, one piece of data)
SURVEYS = (
    ("A swimming club has %d members.", "members", "The coach asks %d of "
     "them how far they travel to training.", "How far one member travels",
     "coach"),
    ("A school has %d teachers.", "teachers", "The head asks %d of them how "
     "many hours they sleep.", "How many hours one teacher sleeps", "head"),
    ("A village has %d houses.", "houses", "The council asks at %d of them "
     "how many people live there.", "How many people live in one house",
     "council"),
    ("A company has %d workers.", "workers", "The manager asks %d of them "
     "how they travel to work.", "How one worker travels to work",
     "manager"),
    ("A choir has %d singers.", "singers", "The leader asks %d of them what "
     "they paid for their music.", "How much one singer paid", "leader"),
)


def who_is_in(rng):
    place, people, asks, data, who = pick(rng, SURVEYS[0], SURVEYS)
    total, some = chosen(rng, (120, 20), lambda r: (
        10 * r.randint(6, 30), 5 * r.randint(2, 10)))
    need(some * 3 <= total)
    seen = above(given(place % total, asks % some))
    home = place.split(" has ")[0].split()[-1]
    return [
        question("population", "What is the population for this survey?",
                 "All %d %s" % (total, people),
                 ["It is everyone the survey is about, not only the %s who "
                  "are asked." % people if people != "houses" else
                  "It is every house in the village, not only the ones that "
                  "are asked."], figure=seen),
        question("sample_size", "What is the sample size?", some,
                 ["%d %s are in the sample." % (some, people)], figure=seen),
        question("one_observation", "What does the %s find out from each one "
                 "in the sample?" % who, data,
                 ["This is one piece of data. There will be %d of them."
                  % some], figure=seen),
        question("census", "What would the %s have to do to carry out a "
                 "census?" % who, "Ask %sall %d %s" % (
                     "at " if people == "houses" else "", total, people),
                 ["A census includes every one of them, so it covers the whole "
                  "%s." % home],
                 figure=seen)]


TEAMS = (
    ("A teacher needs the exact shirt size of each of the %d players in a "
     "team.", "teacher"),
    ("A nurse needs to know the allergies of each of the %d children on a "
     "trip.", "nurse"),
    ("A chef needs to know what each of the %d guests wants to eat.",
     "chef"),
    ("A guide needs the exact boot size of each of the %d walkers in a "
     "group.", "guide"),
)
TESTED = (
    ("batteries", "battery", "how long they last", "Testing a battery uses "
     "it up."),
    ("light bulbs", "bulb", "how long they last", "Testing a bulb uses it "
     "up."),
    ("ropes", "rope", "how much weight they hold", "Testing a rope breaks "
     "it."),
    ("matches", "match", "whether they light", "Testing a match burns it."),
    ("plates", "plate", "how easily they break", "Testing a plate breaks "
     "it."),
)


def ask_everyone(rng):
    team, who = pick(rng, TEAMS[0], TEAMS)
    things, one, aim, uses = pick(rng, TESTED[0], TESTED)
    few, many = chosen(rng, (16, 5000), lambda r: (
        r.randint(8, 24), 500 * r.randint(4, 20)))
    factory = "A factory makes %d %s and wants to know %s." % (
        many, things, aim)
    both = above(given(team % few, factory, uses))
    asked = on_card(both, team % few)
    seen = on_card(both, factory, uses)
    return [
        question("choose_method", "Should the %s use a census or a sample? "
                 "Give a reason." % who, "Census",
                 ["Every person’s answer is needed, and there are only %d."
                  % few], figure=asked),
        question("choose_method", "Should the factory use a census or a "
                 "sample? Give a reason.", "Sample",
                 [uses + " A census would leave nothing to sell."],
                 figure=seen),
        question("sample_drawback", "Give one drawback of testing only a "
                 "sample of the %s." % things,
                 "It could miss faulty %s." % things,
                 ["The ones tested may not be like all the others.", OTHERS],
                 figure=seen),
        question("choose_across", "The factory makes the %s in several "
                 "batches. How should it choose the sample?" % things,
                 "At random from every batch",
                 ["A sample from one batch could miss a problem in "
                  "another."], figure=seen)]


# (what is wanted, how it asks, who is easy, who is missed, a larger sample,
#  who to select, better list, how many it asks). Every size must be sensible
#  when it is five times as large.
MANY = (40, 50, 60, 80, 100, 120, 150)
MISSED = (
    ("A council wants to know how residents travel around town.",
     "Over several weeks it asks %d residents who use the early bus.",
     "Residents who use the early bus",
     "Residents who never use the bus, such as drivers",
     "early-bus users", "residents", "every resident", MANY),
    ("A town wants to know how much exercise its residents do.",
     "Over several weeks it asks %d residents as they leave a gym.",
     "Residents who use the gym",
     "Residents who never go to a gym",
     "gym users", "residents", "every resident", MANY),
    ("A school wants to know how much its pupils read.",
     "Over a term it asks %d pupils who are in the library at lunch.",
     "Pupils who use the library at lunch",
     "Pupils who never go to the library",
     "library users", "pupils", "every pupil in the school",
     (20, 25, 30, 35, 40)),
    ("A city wants to know its residents’ favourite sport.",
     "Over several weeks it asks %d residents at football matches.",
     "Residents who go to football matches",
     "Residents who never go to football matches",
     "people at football matches", "residents", "every resident", MANY),
    ("A shop wants to know what its customers think of its opening hours.",
     "Over several weeks it asks %d customers who come in on weekday "
     "mornings.",
     "Customers who are free on weekday mornings",
     "Customers who are always at work or school on weekday mornings",
     "weekday-morning customers", "customers", "every customer", MANY),
)


def who_is_missing(rng):
    aim, asks, easy, missed, larger, people, everyone, sizes = pick(
        rng, MISSED[0], MISSED)
    some = pick(rng, 100, sizes)
    seen = above(given(aim, asks % some))
    left_out = missed[0].lower() + missed[1:]
    return [
        question("easy_to_reach", "Who is most likely to be asked?", easy,
                 ["They are the ones in that place at that time."],
                 figure=seen),
        question("missed_group", "Give one group that this survey misses.",
                 missed, [OTHERS], figure=seen),
        question("bigger_same", "Would asking %d %s remove the bias? "
                 "Explain." % (5 * some, larger), "No",
                 ["The larger sample comes from the same group. It still "
                  "misses " + left_out + "."], figure=seen),
        question("better_way", "Describe a fairer way to select %s." % people,
                 "Choose people at random from a list of " + everyone,
                 ["Then everyone has a chance of being asked.", OTHERS],
                 figure=seen)]


GROUPS = ("members", "players", "pupils", "runners", "guests")


def fair_selection(rng):
    group = pick(rng, GROUPS[0], GROUPS)
    total, order = 12, [7, 13, 2, 7, 0, 11, 4, 6]
    if rng is not None:
        total = rng.randint(12, 60)
        good = rng.sample(range(1, total + 1), 5)
        order = good[:4]
        high = min(99, total + rng.randint(1, 30))
        order.insert(rng.randint(0, 2), high)
        order.insert(rng.randint(1, 4), 0)
        # The repeat comes after its first copy and before the last choice.
        first = order.index(good[0])
        order.insert(rng.randint(first + 1, order.index(good[3])), good[0])
        order.append(good[4])
        need(order.index(good[3]) == 6)
    two = lambda n: "%02d" % n
    picked = []
    for n in order:
        if 1 <= n <= total and n not in picked and len(picked) < 4:
            picked.append(n)
    high, = [n for n in order if n > total]
    again, = {n for n in order if order.count(n) == 2}
    one = group[:-1]
    seen = above(together(
        given("%d %s are numbered 01 to %s. Four different %s are needed." % (
            total, group, two(total), group),
              "These random numbers are used in order."),
        cards([two(n) for n in order])))
    return [
        question("first_valid", "Which is the first number that you can use?",
                 two(picked[0]),
                 ["It is from 01 to %s." % two(total)], figure=seen),
        question("outside_list", "Why do you skip %s and 00?" % two(high),
                 "No %s has either of these numbers." % one,
                 ["The numbers only go from 01 to %s." % two(total)],
                 figure=seen),
        question("repeat_number", "Why do you skip the second %s?" % two(
            again), "That %s has already been chosen." % one,
                 ["Four different %s are needed." % group], figure=seen),
        question("select_members", "Write the numbers of the four %s chosen, "
                 "in order." % group, ", ".join(map(two, picked)),
                 ["Stop as soon as you have four."], figure=seen)]


# ---- B. Construct and interpret --------------------------------------

LISTS = (
    ("A school has %d pupils on a list.", "pupils", "pupil"),
    ("A club has %d members on a list.", "members", "member"),
    ("A company has %d workers on a list.", "workers", "worker"),
    ("A race has %d runners on a list.", "runners", "runner"),
)


def plan_sample(rng):
    place, people, one = pick(rng, LISTS[0], LISTS)
    total, some = chosen(rng, (630, 40), lambda r: (
        10 * r.randint(15, 95), 5 * r.randint(4, 12)))
    seen = above(given(place % total + " The names are in alphabetical "
                       "order.", "A random sample of %d %s is needed." % (
                           some, people)))
    return [
        question("number_list", "The %s must be numbered first. How should "
                 "this be done?" % people,
                 "From 1 to %d, with one number each" % total,
                 ["Every %s needs a different number." % one], figure=seen),
        question("use_generator", "How could random numbers now be used to "
                 "choose the sample?",
                 "Generate random whole numbers from 1 to %d" % total,
                 ["Choose the %s with each number, until there are %d."
                  % (one, some), OTHERS], figure=seen),
        question("repeats", "What should you do if the same number comes up "
                 "twice?", "Ignore it and generate another number",
                 ["Carry on until there are %d different %s." % (some,
                                                                people)],
                 figure=seen),
        question("first_names", "Why should you not use the first %d names on "
                 "the list?" % some,
                 "Everyone later in the list has no chance.",
                 ["In a random sample, every %s has the same chance." % one],
                 figure=seen)]


ROWS = (
    ("houses", "house", "a corner house"),
    ("seats", "seat", "next to an aisle"),
    ("lockers", "locker", "on the top row"),
    ("tents", "tent", "next to the path"),
)


def regular_steps(rng):
    things, one, special = pick(rng, ROWS[0], ROWS)
    step, some = chosen(rng, (6, 10), lambda r: (r.randint(4, 12),
                                                 r.choice((5, 6, 8, 10, 12))))
    total = step * some
    start = chosen(rng, 4, lambda r: r.randint(1, step))
    need(40 <= total <= 100)
    picked = [start + step * i for i in range(some)]
    seen = above(together(
        given("A list has %d %s, numbered 1 to %d." % (total, things, total),
              "A sample of %d %s is taken in equal steps. The first is number "
              "%d." % (some, things, start)), numbered(total)))
    return [
        question("step_size", "How big is each step?", step,
                 ["%d ÷ %d = %d" % (total, some, step)], figure=seen),
        question("first_three", "Write the first three numbers in the "
                 "sample.", ", ".join(map(str, picked[:3])),
                 ["Start at %d and add %d each time." % (start, step)],
                 figure=seen),
        question("last_item", "What is the last number in the sample?",
                 picked[-1],
                 ["%d more steps: %d + %d × %d = %d" % (
                     some - 1, start, some - 1, step, picked[-1])],
                 figure=seen, worked=numbered(total, picked)),
        question("pattern_risk", "Every %s %s in the list is %s. Why might "
                 "this sample be unfair?" % (ordinal(step), one, special),
                 "It could include all of these %s, or none of them."
                 % things,
                 ["The steps match the pattern in the list."], figure=seen)]


SECTIONS = (
    ("Juniors", "Adults", "Veterans"), ("Swimming", "Cycling", "Running"),
    ("Mornings", "Afternoons", "Evenings"), ("Beginners", "Improvers",
                                             "Experts"),
)


def keep_proportions(rng):
    names = pick(rng, SECTIONS[0], SECTIONS)
    counts, some = chosen(rng, ((60, 36, 24), 20), lambda r: (
        lambda f, shares: (tuple(f * s for s in shares), sum(shares)))(
            r.choice((4, 5, 6, 8, 10)),
            sorted((r.randint(2, 15) for _ in range(3)), reverse=True)))
    total = sum(counts)
    need(len(set(counts)) == 3 and 15 <= some <= 40)
    parts = [scaled(c, total, some) for c in counts]
    rate = F(some, total)
    seen = above(together(
        given("The %d members of a club belong to three sections. A sample of "
              "%d members is needed." % (total, some)),
        table([["Section", "Members"]] + [[n, c] for n, c in zip(
            names, counts)])))
    return [
        question("sampling_fraction", "What fraction of the members will be in "
                 "the sample? Give it in its simplest form.",
                 simplest(some, total), ["%d/%d = %s" % (
                     some, total, simplest(some, total))], figure=seen),
        question("allocation", "How many members should be chosen from each "
                 "section?", joined(parts),
                 ["%d/%d × %d = %d" % (rate.numerator, rate.denominator, c, p)
                  for c, p in zip(counts, parts)]
                 + ["%s = %d" % (" + ".join(map(str, parts)), some)],
                 figure=seen),
        question("within_sections", "How should the members be chosen inside "
                 "each section?", "At random, with no one chosen twice",
                 ["Everyone in the section then has the same chance."],
                 figure=seen),
        question("equal_numbers", "Why should you not choose the same number "
                 "from each section?",
                 "The smallest section would have too large a share.",
                 ["%s has %d of the %d members." % (names[2], counts[2],
                                                    total)], figure=seen)]


# (leading question, fair question, choices, amount question, unit shape)
ASKED = (
    ("You agree that our excellent bus is cheap, don’t you?",
     "What do you think of the bus fare?",
     "too low, about right, too high, not sure",
     "How much did you pay today?", "£%d"),
    ("Don’t you love our tasty school lunches?",
     "What do you think of the school lunches?",
     "good, average, poor, not sure",
     "How much do you spend on lunch?", "£%d"),
    ("Why is our new cinema the best in town?",
     "What do you think of the new cinema?",
     "good, average, poor, not sure",
     "How much did your ticket cost?", "£%d"),
    ("Surely you think pupils get too much homework?",
     "What do you think about the amount of homework?",
     "too little, about right, too much, not sure",
     "How long did you spend on homework?", "%d hours"),
)


def better_questions(rng):
    leading, fair, choices, amount, shape = pick(rng, ASKED[0], ASKED)
    a, b, c = chosen(rng, (2, 4, 5), lambda r: (
        lambda s: (s, 2 * s, 2 * s + r.randint(1, 3)))(r.randint(2, 6)))
    money = lambda n: shape % n
    seen = above(together(
        given("Question 1: “%s”" % leading, "Question 2: “%s”" % amount),
        table([["Answers to question 2", "Tick one"],
               ["%s to %s" % (money(0), money(a)), ""],
               ["%s to %s" % (money(a), money(b)), ""],
               ["More than %s" % money(c), ""]])))
    return [
        question("leading_question", "Give one reason why question 1 is not "
                 "fair.", "It tells people which answer to give.",
                 ["It does not let people disagree easily.", OTHERS],
                 figure=seen),
        question("fair_question", "Rewrite question 1 so that it is fair. "
                 "Include some answers to choose from.",
                 "For example: %s" % fair,
                 ["Answers: %s." % choices, OTHERS], figure=seen),
        question("overlapping_boxes", "Someone’s answer to question 2 is "
                 "exactly %s. What is wrong with the boxes?" % money(a),
                 "%s is in two boxes." % money(a),
                 ["There is also no box for an answer between %s and %s." % (
                     money(b), money(c))], figure=seen),
        question("better_boxes", "Write better answer boxes for question 2.",
                 "Less than %s; from %s to less than %s; %s or more" % (
                     money(a), money(a), money(b), money(b)),
                 ["Every answer fits exactly one box.", OTHERS],
                 figure=seen)]


# ---- C. Reason and challenge -----------------------------------------

# (whole group, sample does, question verb, not, short group)
SCALED = (
    ("the %d pupils in a school", "walk to school", "do not walk to school",
     "pupils"),
    ("the %d members of a gym", "swim every week", "do not swim every week",
     "members"),
    ("the %d workers in a factory", "have a pet", "do not have a pet",
     "workers"),
    ("the %d students in a college", "own a bike", "do not own a bike",
     "students"),
    ("the %d homes in a village", "have solar panels",
     "do not have solar panels", "homes"),
)


def scale_up(rng):
    whole, does, does_not, people = pick(rng, SCALED[0], SCALED)
    total, some, yes = chosen(rng, (600, 40, 14), lambda r: (
        50 * r.randint(6, 40), r.choice((20, 25, 40, 50, 60, 80)),
        r.randint(4, 60)))
    need(yes < some and total >= 8 * some and 10 <= percent(yes, some) <= 90
         and 2 * yes != some)
    estimate = scaled(yes, some, total)
    verb = does if yes != 1 else does + "s"
    seen = above(given("A random sample of %d is taken from %s." % (
        some, whole % total), "%d of the sample %s." % (yes, verb)))
    return [
        question("sample_percent", "What percentage of the sample %s?" % does,
                 "%d%%" % percent(yes, some),
                 ["%d/%d × 100 = %d" % (yes, some, percent(yes, some))],
                 figure=seen),
        question("scale_up", "Estimate how many of the %d %s %s." % (
            total, people, does), estimate, [share_step(yes, some, total)],
                 figure=seen),
        question("scale_rest", "Estimate how many of the %d %s %s." % (
            total, people, does_not), total - estimate,
                 ["%d − %d = %d" % (total, estimate, total - estimate)],
                 figure=seen),
        question("must_be_exact", "Must exactly %d of the %s %s? Explain." % (
            estimate, people, does), "No",
                 ["It is an estimate. The share in the whole group can be "
                  "different from the share in the sample."], figure=seen)]


VOTES = (
    ("a new park", "residents"), ("a later start to the day", "students"),
    ("a new logo", "members"), ("a car-free day", "residents"),
    ("a longer lunch break", "workers"),
)


def samples_vary(rng):
    idea, people = pick(rng, VOTES[0], VOTES)
    total, some, first, second = chosen(
        rng, (800, 50, 18, 23), lambda r: (
            100 * r.randint(4, 20), r.choice((20, 25, 40, 50, 60, 80)),
            r.randint(5, 50), r.randint(5, 50)))
    need(2 <= abs(second - first) <= some // 8 and max(first, second) < some
         and total >= 8 * some
         and F(1, 5) < F(first, some) < F(4, 5))
    one, two = (scaled(n, some, total) for n in (first, second))
    gap = abs(two - one)
    seen = above(given(
        "Two random samples of %d are taken from the same %d %s." % (
            some, total, people),
        "In the first sample %d want %s. In the second sample %d want it." % (
            first, idea, second)))
    return [
        question("scale_two", "Use each sample to estimate how many of the %d "
                 "%s want %s." % (total, people, idea),
                 "%d and %d" % (one, two),
                 [share_step(first, some, total),
                  share_step(second, some, total)], figure=seen),
        question("sample_gap", "What is the difference between the two "
                 "estimates?", gap,
                 ["%d − %d = %d" % (max(one, two), min(one, two), gap)],
                 figure=seen),
        question("vary_or_bias", "The two samples give different results. Does "
                 "this prove that one of them was unfair? Explain.", "No",
                 ["Different random samples contain different %s, so the "
                  "results can vary." % people], figure=seen),
        question("more_reliable", "How could a new survey give a more reliable "
                 "estimate?", "Use a larger random sample",
                 ["Results from larger random samples usually vary less."],
                 figure=seen)]


REPLIES = (
    ("A club has %d members.", "members", "longer opening hours"),
    ("A town has %d households.", "households", "a weekly market"),
    ("A college has %d students.", "students", "a new timetable"),
    ("A union has %d workers.", "workers", "a four-day week"),
)


def no_reply(rng):
    place, people, idea = pick(rng, REPLIES[0], REPLIES)
    total, asked, replied, yes = chosen(
        rng, (1000, 200, 80, 60), lambda r: (
            100 * r.randint(8, 30), 20 * r.randint(5, 20),
            10 * r.randint(4, 25), r.randint(20, 200)))
    need(asked * 4 <= total and replied < asked and yes < replied)
    rate, agree = percent(replied, asked), percent(yes, replied)
    need(20 <= rate <= 70 and 55 <= agree <= 90 and rate != agree)
    estimate = scaled(yes, replied, total)
    seen = above(given(
        place % total + " A survey is sent to %d of them, chosen at random."
        % asked, "%d reply, and %d of these want %s." % (replied, yes, idea)))
    return [
        question("response_rate", "What percentage of the %d %s replied?" % (
            asked, people), "%d%%" % rate,
                 ["%d/%d × 100 = %d" % (replied, asked, rate)], figure=seen),
        question("sample_percent", "What percentage of those who replied want "
                 "%s?" % idea, "%d%%" % agree,
                 ["%d/%d × 100 = %d" % (yes, replied, agree)], figure=seen),
        question("scale_up", "Assume that the replies represent everyone. "
                 "Estimate how many of the %d %s want %s." % (total, people,
                                                              idea),
                 estimate, [share_step(yes, replied, total)], figure=seen),
        question("too_high", "Why might this estimate be too high?",
                 "People who want the change may be more likely to reply.",
                 ["The %d who did not reply could think differently." % (
                     asked - replied)], figure=seen)]


COUNCIL = ("a cycle lane", "a new car park", "longer library hours",
           "a skate park", "a recycling centre")


def council(rng):
    idea = pick(rng, COUNCIL[0], COUNCIL)
    total, crowd, loud, some, yes = chosen(
        rng, (1200, 240, 192, 100, 58), lambda r: (
            100 * r.randint(10, 40), 20 * r.randint(8, 20),
            r.randint(100, 380), r.choice((50, 80, 100)),
            r.randint(26, 66)))
    need(loud < crowd and yes < some and crowd >= 2 * some)
    online, fair = percent(loud, crowd), percent(yes, some)
    need(52 <= fair <= 66 and fair + 12 <= online <= 95)
    estimate = scaled(yes, some, total)
    seen = above(given(
        "A town has %d households. Should it have %s?" % (total, idea),
        "Online poll: %d households chose to reply. %d said yes." % (
            crowd, loud),
        "Random sample: all %d selected households replied. %d said yes." % (
            some, yes)))
    return [
        question("two_percents", "What percentage said yes in each survey?",
                 "Online %d%%, random %d%%" % (online, fair),
                 ["%d/%d × 100 = %d" % (loud, crowd, online),
                  "%d/%d × 100 = %d" % (yes, some, fair)], figure=seen),
        question("better_sample", "Which result is more likely to represent "
                 "the town? Explain.", "The random sample",
                 ["People with strong views may be more likely to answer an "
                  "online poll. A larger number does not correct this."],
                 figure=seen),
        question("scale_up", "Use the more representative sample to estimate "
                 "how many households want %s." % idea, estimate,
                 [share_step(yes, some, total)], figure=seen),
        question("certain_majority", "Can the council be certain that more "
                 "than half of all the households want %s? Explain." % idea,
                 "No", ["It is only a sample. The share in the whole town "
                        "could be different."], figure=seen)]


# ---- D. Independent practice -----------------------------------------

CLUBS = (
    ("An athletics club", "a new kit"), ("A tennis club", "a later finish"),
    ("A chess club", "a new venue"), ("A rowing club", "an extra session"),
)


def practice_one(rng):
    club, idea = pick(rng, CLUBS[0], CLUBS)
    total, juniors, chat, yes, some = chosen(
        rng, (480, 120, 64, 48, 80), lambda r: (
            20 * r.randint(12, 40), 10 * r.randint(6, 30),
            r.choice((40, 50, 60, 64, 75, 80)), r.randint(20, 70),
            10 * r.randint(4, 10)))
    need(yes < chat and juniors * 5 <= total * 2 and total >= 5 * some
         and total >= 5 * chat)
    agree, guess = percent(yes, chat), scaled(yes, chat, total)
    young = scaled(juniors, total, some)
    need(55 <= agree <= 92 and young >= 5)
    seen = above(given(
        "%s has %d members, and %d of them are juniors." % (club, total,
                                                            juniors),
        "Only the %d members in a group chat vote on %s. %d vote yes." % (
            chat, idea, yes)))
    return [
        question("sample_percent", "What percentage of the voters vote yes?",
                 "%d%%" % agree, ["%d/%d × 100 = %d" % (yes, chat, agree)],
                 figure=seen),
        question("assess_prediction", "Someone predicts that %d of the %d "
                 "members want %s. Comment on this prediction." % (
                     guess, total, idea),
                 "The arithmetic is right, but the sample may not be fair.",
                 ["%d%% of %d = %d" % (agree, total, guess),
                  "Members in the group chat may not be like the others."],
                 figure=seen),
        question("allocation", "Plan a random sample of %d members that keeps "
                 "the proportion of juniors in the club." % some,
                 "%d juniors and %d others, chosen at random" % (
                     young, some - young),
                 ["%d/%d × %d = %d" % (juniors, total, some, young),
                  "%d − %d = %d" % (some, young, some - young),
                  "Choose no one twice."], figure=seen),
        question("still_differs", "Why might your sample still give a "
                 "different percentage from the whole club?",
                 "A random sample can differ by chance.",
                 ["Some of the people chosen might also not answer.",
                  OTHERS], figure=seen)]


HOMES = ("recycle every week", "grow vegetables", "use a water meter",
         "own a pet")


def practice_two(rng):
    does = pick(rng, HOMES[0], HOMES)
    total, asked, replied, yes = chosen(
        rng, (1800, 90, 72, 45), lambda r: (
            100 * r.randint(8, 30), 10 * r.randint(6, 15),
            r.randint(40, 130), r.randint(15, 110)))
    missing = asked - replied
    need(5 <= missing <= asked // 3 and yes < replied and yes >= 10
         and total >= 8 * asked and F(missing, asked).denominator <= 12
         and F(1, 4) < F(yes, replied) < F(9, 10))
    estimate = scaled(yes, replied, total)
    seen = above(given(
        "%d of the %d households in a town are chosen at random for a survey."
        % (asked, total),
        "%d of them reply, and %d of these %s." % (replied, yes, does)))
    return [
        question("scale_up", "Use the replies to estimate how many of the %d "
                 "households %s." % (total, does), estimate,
                 [share_step(yes, replied, total),
                  "This assumes that the replies represent every household."],
                 figure=seen),
        question("no_reply_fraction", "What fraction of the %d chosen "
                 "households did not reply? Give it in its simplest form."
                 % asked, simplest(missing, asked),
                 ["%d − %d = %d" % (asked, replied, missing),
                  "%d/%d = %s" % (missing, asked, simplest(missing, asked))]
                 if simplest(missing, asked) != "%d/%d" % (missing, asked)
                 else ["%d − %d = %d" % (asked, replied, missing)],
                 figure=seen),
        question("least_greatest", "Think about all %d chosen households. What "
                 "are the least and the greatest numbers that could %s?" % (
                     asked, does), "%d and %d" % (yes, yes + missing),
                 ["Least: none of the %d missing households do." % missing,
                  "Greatest: all of them do. %d + %d = %d" % (
                      yes, missing, yes + missing)], figure=seen),
        question("check_missing", "How could you check whether the households "
                 "that did not reply are different from the others?",
                 "Contact them in another way, then compare the results",
                 ["For example, visit or phone some of them.", OTHERS],
                 figure=seen)]


# ---- The ladder ------------------------------------------------------

def sections(seed):
    builders = (
        who_is_in, ask_everyone, who_is_missing, fair_selection, plan_sample,
        regular_steps, keep_proportions, better_questions, scale_up,
        samples_vary, no_reply, council, practice_one, practice_two)
    yield from ladder_kit.vary("statistics.sampling", builders, plan.STAGES,
                               seed, plan.expected_form, attempts=20000)
