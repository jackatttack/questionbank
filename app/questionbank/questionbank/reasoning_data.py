"""Apply discussions for statistics.

Role: content · Part of: questionbank/worksheets · Pure

Each level pairs a student question with a separate teacher explanation.
"""


SET_A = {
    "statistics.displays": {
        "easy": (
            "A tally shows 8 walkers and 6 cyclists. Can you tell who arrived "
            "first? Give two possible starts.",
            "No. A walker followed by a cyclist and a cyclist followed by a "
            "walker both fit. The tally has lost the order."),
        "medium": (
            "Each full symbol means 8 books. Draw a row for 22 books. What "
            "would two and a half symbols show?",
            "Two full symbols count 16. The remaining 6 need three quarters "
            "of a symbol. Two and a half symbols show 20."),
        "hard": (
            "A bar chart for 95 and 100 votes starts at 90. The taller bar "
            "looks twice as high. Are there twice as many votes? Suggest a "
            "repair.",
            "The drawn heights are 5 and 10, but the counts differ by only 5. "
            "Start the bars at zero so their lengths represent the counts."),
    },
    "statistics.tables": {
        "easy": (
            "A table lists scores 0, 1 and 2 with frequencies 3, 5 and 4. How "
            "many pupils played? Why do those scoring zero matter?",
            "There are 3 + 5 + 4 = 12 pupils. A zero score contributes "
            "nothing to the total score but still counts as a pupil."),
        "medium": (
            "A stem-and-leaf row reads 4 | 0 2 2 7 with key 4 | 2 = 42. A "
            "pupil deletes one 2. Which two features of the data change?",
            "There are now three observations instead of four. The frequency "
            "of 42 falls from two to one, so 42 is no longer the unique mode."),
        "hard": (
            "Heights are grouped from 150 up to 160 cm. A frequency polygon "
            "places a point at 155 cm. Must anyone be exactly 155 cm tall? "
            "Give an example.",
            "No. The midpoint represents the class. Heights of 151 and 159 cm "
            "alone would give a point at 155 with frequency 2."),
    },
    "statistics.pie": {
        "easy": (
            "A quarter of a pie chart represents 9 pupils. Find the total and "
            "the angle for one pupil.",
            "Four quarters give 36 pupils. Sharing 360° between 36 pupils "
            "gives 10° each."),
        "medium": (
            "Two sectors have angles in the ratio 2 : 3 and together cover "
            "half the pie. Find their angles. Why do you start with 180°?",
            "Only the half circle is being shared. Each of five parts is 36°, "
            "so the angles are 72° and 108°."),
        "hard": (
            "In a group of 80, a sector measures 90°. In another group of "
            "150, the same category measures 60°. Which contains more people "
            "in that category?",
            "The first has a quarter of 80, or 20. The second has one sixth "
            "of 150, or 25. The smaller angle represents five more people."),
    },
    "statistics.sampling": {
        "easy": (
            "A school wants to know how all pupils travel. It asks only "
            "pupils at the bike racks. Who is likely to be overrepresented? "
            "Suggest a better starting list.",
            "Cyclists are overrepresented. Start with the full school "
            "register and select pupils at random."),
        "medium": (
            "A club has 120 juniors and 80 adults. Select 25 members in "
            "proportion to these groups. Explain how to choose the people "
            "within each group.",
            "Juniors make up three fifths, so select 15 juniors and 10 "
            "adults. Number each list and draw distinct numbers at random "
            "within each group."),
        "hard": (
            "A survey of 500 volunteers reports strong support for a new "
            "skatepark. Explain why 100 randomly selected residents might "
            "give a better estimate of local support.",
            "People with strong opinions may volunteer more often. Random "
            "selection from a complete list of residents reduces that bias, "
            "though non-response can still matter."),
    },
    "statistics.scatter": {
        "easy": (
            "Two pupils record (hours, score) as (1, 80) and (4, 50). Someone "
            "sorts the two columns separately. Which false pairs appear?",
            "The new pairs are (1, 50) and (4, 80). Each score now belongs to "
            "the wrong pupil, reversing the direction of the change."),
        "medium": (
            "A line of best fit passes through (2, 14) and (6, 30). Estimate "
            "the value at 5. Why might the actual value differ?",
            "The rise per unit is 16 ÷ 4 = 4. At 5 the line gives 30 − 4 = "
            "26. Individual points can lie off the line."),
        "hard": (
            "Ice cream sales and sunburn cases show positive correlation. "
            "Would banning ice cream necessarily prevent sunburn? Suggest a "
            "third variable.",
            "No. Sunny weather can increase both ice cream sales and exposure "
            "to sunlight. The association alone does not establish that one "
            "causes the other."),
    },
    "statistics.histogram": {
        "easy": (
            "Two histogram bars have the same height. One is three times as "
            "wide. Compare their frequencies and explain.",
            "Equal height means equal frequency density. The wider bar has "
            "three times the area, so it represents three times the "
            "frequency."),
        "medium": (
            "A bar from 10 to 15 represents 20 people. A bar from 15 to 25 "
            "represents 30. Which is taller and which has greater area?",
            "The densities are 20 ÷ 5 = 4 and 30 ÷ 10 = 3. The first bar is "
            "taller. The second has greater area because it represents 30 "
            "people."),
        "hard": (
            "A histogram covers 80 runners. The bar for 10 to 20 minutes has "
            "density 3. Estimate the probability that a randomly chosen "
            "runner took between 12 and 18 minutes. State the assumption.",
            "The slice has width 6, giving an estimated 18 runners. The "
            "probability is 18 out of 80, or 0.225, assuming times are spread "
            "uniformly within that class."),
    },
    "statistics.cumulative": {
        "easy": (
            "A cumulative frequency table shows 12 journeys under 10 minutes "
            "and 31 under 20. How many lasted at least 10 but under 20 "
            "minutes? Why subtract?",
            "The 31 already include the first 12. Subtracting leaves 19 "
            "journeys in the required interval."),
        "medium": (
            "There are 80 measurements. A pupil reads the upper quartile at "
            "75 on the cumulative frequency axis. What should they do "
            "instead?",
            "Use 75% of 80, which is 60. Read across from 60 to the curve and "
            "then down to the measurement axis."),
        "hard": (
            "A delivery firm claims at least 90% of 150 parcels arrive in "
            "under two days. The curve estimates 132 under two days. Does "
            "this support the claim? How close is it?",
            "The target is 135. The estimate is three parcels short, or 88% "
            "rather than 90%. A graph reading is approximate, so check the "
            "exact counts if close."),
    },
    "statistics.box": {
        "easy": (
            "The box runs from 14 to 26 minutes and the median is 18. Is the "
            "interquartile range 8, 12 or 18 minutes? Explain.",
            "It is 26 − 14 = 12 minutes. The box ends are the quartiles. The "
            "median need not be halfway between them."),
        "medium": (
            "Race A has median 45 seconds and interquartile range 8 seconds. "
            "Race B has median 48 and interquartile range 4. Compare typical "
            "time and consistency.",
            "A has the faster median by 3 seconds. B has the smaller spread "
            "in the middle half, so its central times are more consistent."),
        "hard": (
            "A box plot has lower quartile 12, median 16 and upper quartile "
            "30. Can you read the exact percentage below 20? What can you say "
            "if all values are distinct?",
            "No. The value 20 lies between the median and upper quartile, so "
            "roughly 50% to 75% are below it. The box does not show their "
            "exact positions."),
    },
}


SET_B = {
    "statistics.displays": {
        "easy": (
            "A pictogram shows three and a half stars for 21 tickets. How "
            "many tickets would half a star stand for? Explain your first "
            "step.",
            "There are seven half stars. Each half star represents 21 ÷ 7 = 3 "
            "tickets."),
        "medium": (
            "Daily visitor counts were 12, 30, 15, 24. A pupil sorts them "
            "before plotting a time series. What false impression will the "
            "graph give?",
            "It suggests a steady rise. Keeping the days in order shows a "
            "fall from 30 to 15 between days two and three."),
        "hard": (
            "A stacked bar shows 32 pupils, including 12 cyclists. Another "
            "shows 50, including 15 cyclists. Which class has the larger "
            "share of cyclists? How could you show this visually?",
            "12 out of 32 is 37.5%, whereas 15 out of 50 is 30%. The first "
            "share is larger. Use equal-length bars split by percentage."),
    },
    "statistics.tables": {
        "easy": (
            "A score of 4 has frequency 6. Does this mean four pupils scored "
            "six? Explain the total score contributed by this row.",
            "Six pupils each scored four. Together they contributed 6 × 4 = "
            "24 points."),
        "medium": (
            "A table for whole minutes uses groups 0 to 5 and 5 to 10, both "
            "inclusive. Where does a time of 5 minutes go? Repair the groups.",
            "It fits both. Use 0 to 4 and 5 to 10, for example. Every whole "
            "minute from 0 to 10 now fits exactly once."),
        "hard": (
            "Five times are at least 10 but below 20 seconds. Four are at "
            "least 20 but below 30. What are the least and greatest possible "
            "numbers below 15 seconds? Justify both.",
            "Between 0 and 5. All five in the first class could be 18 seconds "
            "or all could be 12. Nobody in the second class qualifies."),
    },
    "statistics.pie": {
        "easy": (
            "A sector of 120° represents 14 votes. A pupil doubles 14 to find "
            "the total. What should they do instead?",
            "120° fits into 360° three times, so the total is 3 × 14 = 42 "
            "votes."),
        "medium": (
            "A class of 24 has 9 walkers. Find the angle for walkers in two "
            "ways.",
            "One pupil represents 15°, so 9 represent 135°. Alternatively, 9 "
            "out of 24 is three eighths and three eighths of 360° is 135°."),
        "hard": (
            "A sector represents 18 pupils and measures exactly 72°. Could "
            "another sector in the same chart measure exactly 50°? Explain.",
            "The total is 90 pupils, so one pupil represents 4°. A 50° sector "
            "would require 12.5 pupils and cannot be exact."),
    },
    "statistics.sampling": {
        "easy": (
            "A teacher asks every pupil in one class about lunch. For which "
            "group is this a census? For which larger group could it be a "
            "sample?",
            "It is a census of that class and a sample of the school. A "
            "single class may not represent all year groups."),
        "medium": (
            "A list of 240 people must yield a systematic sample of 20. "
            "Explain how to start. If the first number is 7, give the last.",
            "The interval is 12. Choose a random start from 1 to 12. With "
            "start 7, the twentieth number is 7 + 19 × 12 = 235."),
        "hard": (
            "A café asks, ‘How much did you enjoy our excellent service?’ "
            "Rewrite the question to remove two sources of bias and suggest "
            "response options.",
            "Ask ‘How would you rate the service?’ This removes the praise "
            "and the assumption of enjoyment. Offer very poor, poor, fair, "
            "good and very good."),
    },
    "statistics.scatter": {
        "easy": (
            "As the age of a car increases, its value tends to fall. Name the "
            "correlation. Must every older car cost less?",
            "Negative correlation describes the overall trend. An older car "
            "in excellent condition could still be worth more than a newer "
            "one."),
        "medium": (
            "A scatter graph uses ages 8 to 15. You estimate heights for ages "
            "12 and 19 from its line. Which estimate is better supported? "
            "Why?",
            "Age 12 lies inside the observed range. Age 19 needs "
            "extrapolation and growth may have slowed by then."),
        "hard": (
            "One point is far above the general trend. A pupil deletes it to "
            "make the line fit better. What should they check before "
            "deciding?",
            "Check the original pair, units and plotting. Correct an error if "
            "found. A genuine unusual value is evidence and should not be "
            "discarded just to improve the fit."),
    },
    "statistics.histogram": {
        "easy": (
            "A class of width 6 has frequency 24. A pupil draws a bar of "
            "height 24 on a frequency density axis. What frequency would it "
            "show?",
            "Its area would be 6 × 24 = 144. The correct height is 24 ÷ 6 = "
            "4."),
        "medium": (
            "A bar covers 12 grid squares and represents 30 parcels. Another "
            "covers 18 squares. How many parcels does it represent? Must one "
            "square stand for a whole parcel?",
            "Each square represents 2.5 parcels on this scale. The second bar "
            "represents 45. A scale factor need not be a whole number."),
        "hard": (
            "A histogram has just three bars. Their widths are 4, 6 and 10 "
            "and their heights are in the ratio 3 : 2 : 1. The first bar "
            "represents 24 people. Find the total.",
            "The areas are in the ratio 12 : 12 : 10. Each part represents "
            "two people, so the frequencies are 24, 24 and 20. The total is "
            "68."),
    },
    "statistics.cumulative": {
        "easy": (
            "A cumulative frequency curve falls from 32 to 29 as the time "
            "limit increases. Why is this impossible?",
            "Everyone counted below the earlier limit still counts below the "
            "later one. The total can stay level or rise but cannot fall."),
        "medium": (
            "A graph of 120 times gives 84 below 40 seconds. Estimate the "
            "percentage taking at least 40 seconds.",
            "The remaining 36 times are at least 40 seconds. Dividing 36 by "
            "120 gives 30%."),
        "hard": (
            "A curve rises in a straight line from 30 at 10 minutes to 70 at "
            "20 minutes. Estimate the number between 12 and 18 minutes. Why "
            "is this an estimate?",
            "There are 40 observations across ten minutes. Six minutes "
            "account for about 24. The straight segment assumes an even "
            "spread within the class."),
    },
    "statistics.box": {
        "easy": (
            "The minimum is 6 and the maximum is 34. A pupil calls 28 the "
            "interquartile range. What have they actually found? What else is "
            "needed?",
            "They found the range. The interquartile range needs the lower "
            "and upper quartiles instead."),
        "medium": (
            "Every journey takes 5 minutes longer after a diversion. What "
            "changes on its box plot? Name two measures that stay the same.",
            "All five marked values move up by 5 minutes. Differences stay "
            "unchanged, including the range and interquartile range."),
        "hard": (
            "The boxes for two groups are the same length but one group has "
            "twice as many people. Does its box contain twice as many "
            "observations? Explain using distinct values.",
            "Approximately yes. Each box covers the middle half of its group. "
            "The length measures the spread of those values, not the number "
            "of people."),
    },
}
