"""Apply discussions for number, probability and sequences.

Role: content · Part of: questionbank/worksheets · Pure

Each level pairs a student question with a separate teacher explanation.
"""


SET_A = {
    "probability.trees": {
        "easy": ("Two fair independent tosses. Are zero, one and two heads equally likely?",
                 "No. HT and TH both give one head. HH and TT each give only one route."),
        "medium": ("Two independent tries with win chance 0.6 each. Why is 0.6 + 0.6 wrong for at least one win?",
                   "Two wins would be counted twice. Exclude two losses instead: 1 − 0.4 × 0.4 = 0.84."),
        "hard": ("Stop on the first success or after three tries. Is taking three tries "
                 "the same as succeeding on try three?",
                 "No. Both FFS and FFF take three tries. Only FFS wins on try three."),
    },
    "averages.full": {
        "easy": (
            "The scores are 2, 3, 3 and 8. Move points from the highest score "
            "until all four are equal. What average have you found?",
            "Move 2 points to the first score and 1 to each of the next two. "
            "All four become 4. Sharing the total equally gives the mean."),
        "medium": (
            "Five numbers have mean 8. Removing one leaves four numbers with "
            "mean 9. Which number was removed? Why did the mean rise?",
            "The totals are 40 and 36, so 4 was removed. Removing a number "
            "below the old mean raises the mean."),
        "hard": (
            "A group of 12 has mean 15. Another group of 8 has mean 20. A "
            "pupil says the combined mean is 17.5. Explain why and how to "
            "correct it.",
            "17.5 weights the groups equally. Use their totals instead. The "
            "combined mean is (180 + 160) ÷ 20 = 17, closer to the larger "
            "group’s mean."),
    },
    "probability.foundations": {
        "easy": (
            "A bag contains 3 red and 7 green counters. One counter is chosen "
            "at random. A pupil says there are two colours so each has "
            "probability one half. Explain.",
            "The ten counters are equally likely, not the two colours. Red "
            "has probability 3 out of 10 and green 7 out of 10."),
        "medium": (
            "The chance of rain is 0.35. A pupil expects rain on exactly 7 of "
            "the next 20 days with this forecast. Which word would you change "
            "and why?",
            "Replace ‘exactly’ with ‘about’. The expected number is 20 × 0.35 "
            "= 7, but the observed number can vary."),
        "hard": (
            "A spinner lands on blue 13 times in 20 spins and then 37 times "
            "in 80 more. A pupil averages the two relative frequencies. Find "
            "a better overall estimate.",
            "Use all 100 spins. There were 50 blue results, giving 0.5. An "
            "ordinary average gives the smaller trial too much weight."),
    },
    "factors.full": {
        "easy": (
            "A pupil lists 1, 2, 3, 4, 6 and 12 as factors of 12. How could "
            "you check the list is complete without testing every number up "
            "to 12?",
            "Pair factors as 1 × 12, 2 × 6 and 3 × 4. The next pair, 4 × 3, "
            "repeats one already found."),
        "medium": (
            "Two bells ring together at noon. One rings every 12 minutes and "
            "one every 18 minutes. Why will the next meeting use a common "
            "multiple rather than a common factor?",
            "The elapsed time must be a whole number of both intervals. The "
            "first positive common multiple is 36 minutes, so they next "
            "coincide at 12:36."),
        "hard": (
            "What is the smallest positive integer you can multiply 72 by to "
            "make a perfect square? Explain why it is enough.",
            "72 = 2³ × 3². A square needs even powers in its prime "
            "factorisation. One extra factor of 2 gives 144 = 12²."),
    },
    "sequences.full": {
        "easy": (
            "A sequence starts 3, 6, 9. A pupil says 12 must come next. Give "
            "one rule that gives 12 and one that does not.",
            "Adding 3 gives 12. Repeating the block 3, 6, 9 gives 3 next. The "
            "starting terms alone do not fix the rule."),
        "medium": (
            "An arithmetic sequence starts 7, 11, 15. A pupil uses 4n + 7, "
            "starting with n = 1. What does their rule get wrong? Repair it.",
            "The step of 4 is right but the first term would be 11. Step back "
            "once from 7 to get 3 at position zero. The rule is 4n + 3."),
        "hard": (
            "A quadratic sequence starts 4, 9, 16, 25 at position 1. Find its "
            "rule and decide whether 2025 is a term. Give its position if so.",
            "These are the squares starting at 2², so the rule is (n + 1)². "
            "Since 2025 = 45², it occurs at position 44."),
    },
}


SET_B = {
    "probability.trees": {
        "easy": ("A fork has two branches labelled 0.4 and 0.5. Could it be complete?",
                 "No. The probabilities total 0.9, leaving 0.1 unaccounted for."),
        "medium": ("After replacing a red counter and mixing the bag, is blue more likely than before?",
                   "No. Neither the number of blues nor the total has changed."),
        "hard": ("Draw twice at random without replacement from three red and two blue counters. "
                 "Is red then blue more likely than blue then red?",
                 "No. The products are 3/5 × 2/4 and 2/5 × 3/4. Both give 6/20."),
    },
    "averages.full": {
        "easy": (
            "The times are 6, 6, 7, 9 and 12. If 12 was really 21, which stay "
            "the same out of the median, mode and range?",
            "The middle value stays 7 and the most frequent value stays 6. "
            "The range changes from 6 to 15."),
        "medium": (
            "Four numbers have mean 12. A fifth number makes the mean 10. A "
            "pupil thinks this is impossible. Find the fifth number.",
            "Four numbers total 48. Five must total 50, so adding 2 makes the "
            "mean fall to 10."),
        "hard": (
            "Five different positive integers have median 6 and range 8. Must "
            "their mean be 6? Give two examples to justify your answer.",
            "No. Both 2, 4, 6, 8, 10 and 2, 3, 6, 7, 10 fit. Their totals are "
            "30 and 28, giving means of 6 and 5.6."),
    },
    "probability.foundations": {
        "easy": (
            "A fair six-sided die is rolled. Is getting a number greater than "
            "4 twice as likely as getting a 4? Explain.",
            "Yes. Two faces, 5 and 6, beat 4. Only one face shows 4. The "
            "chances are two sixths and one sixth."),
        "medium": (
            "A spinner always lands on red, blue or green. Red has "
            "probability 0.45 and blue 0.3. Is green more likely than blue?",
            "Red and blue together account for 0.75. Green has probability 1 "
            "− 0.75 = 0.25, so blue is more likely."),
        "hard": (
            "One bag has 3 red and 5 white counters. Only red counters are "
            "added. How many must be added to make red twice as likely as "
            "white on a random draw?",
            "The white count stays 5, so red must reach 10. Add 7 red "
            "counters. The final probabilities are ten fifteenths and five "
            "fifteenths."),
    },
    "factors.full": {
        "easy": (
            "A pupil says every odd number above 1 is prime. Give the "
            "smallest counterexample and explain why it works.",
            "9 is odd but equals 3 × 3. The smaller odd numbers above 1 are "
            "3, 5 and 7, all prime."),
        "medium": (
            "A florist shares 24 roses and 36 tulips into the greatest "
            "possible number of identical bunches with no leftovers. What "
            "goes in each bunch?",
            "The number of bunches must divide both counts. The highest "
            "common factor is 12, so each bunch gets 2 roses and 3 tulips."),
        "hard": (
            "Two positive integers have highest common factor 6 and lowest "
            "common multiple 60. One is 12. Find the other and check both "
            "conditions.",
            "Their product is 6 × 60 = 360, so the other is 30. The greatest "
            "common factor of 12 and 30 is 6, and their first common multiple "
            "is 60."),
    },
    "sequences.full": {
        "easy": (
            "A sequence starts at 31 and subtracts 4 each time. A pupil says "
            "term 5 is 11. Explain the counting error.",
            "There are four steps from term 1 to term 5, not five. Subtract "
            "16 from 31 to get 15. The next term is 11."),
        "medium": (
            "An arithmetic sequence has rule 5n − 2, starting at n = 1. Can "
            "101 occur? Find the two terms either side.",
            "Adding 2 gives 103, which is not a multiple of 5. Terms 20 and "
            "21 are 98 and 103."),
        "hard": (
            "A geometric sequence has first term 3 and third term 12. Must "
            "its second term be 6? Find all possible real ratios.",
            "Two multiplications take 3 to 12, so the square of the ratio is "
            "4. Both 2 and −2 work, giving second terms 6 and −6."),
    },
}
