"""Facts cards for the Statistics family.

Role: content · Part of: questionbank/facts · Pure

What each part of a card means: cards.py. How to write one:
docs/FACTS_CARDS.txt.
"""

from .cards import (
    card, compare, fact, group, idea, mistake, mistakes, reading, row, rules,
    step, steps, table)


DISPLAYS = card(
    "statistics.displays",
    compare("Which display?",
            ("", "Good for", "Look out for"),
            row("Pictogram", "a quick, simple picture",
                "the {key}: half a symbol is half its value"),
            row("Bar chart", "{comparing amounts}",
                "an axis that does not {start at 0}"),
            row("Dual bar chart", "comparing {two groups}, side by side",
                "groups of {different sizes}"),
            row("Divided bar", "the parts {and} the total",
                "{subtract} to read the upper parts"),
            row("Line graph", "change over {time}",
                "read values {at} the points, not between them"),
            row("Pie chart", "{shares} of a whole",
                "it does not show {how many}"),
            say="Every chart makes one thing easy to see, and {leaves "
                "something out}."),
    group("Reading marks",
          fact("Pictogram", '3.5 times 4 = {14}',
               "Read the {key} first.",
               picture="ticket_symbols", check="3.5*4 ~ 14"),
          fact("Divided bar", '22 - 14 = {8}',
               "Subtract to find the {top part}.",
               picture="club_bar", check="22-14 ~ 8"),
          fact("Time series", '"day" 1, 2, 3, dots',
               "Plot in {time order}. Join with {straight lines}.",
               picture="five_days")),
    group("The same two numbers, 96 and 100",
          fact("Fair", '"axis from" {0}',
               "The bars look {nearly the same}.", picture="axis_from_zero"),
          fact("Misleading", '"axis from" 95',
               "One bar looks {several times} as tall.",
               picture="axis_cut_short")),
    group("How many, or what share?",
          fact("Two classes", '8/30 < 6/20',
               "8 is more people than 6, but a {smaller share} of the class. "
               "Compare shares when the {totals} are different.",
               check="8/30+1/30 ~ 6/20")))


TABLES = card(
    "statistics.tables",
    compare("Goals in 14 matches",
            ("Goals $x$", "Frequency $f$", "$x times f$", "Running total"),
            row("0", "3", "{0}", "3"),
            row("1", "5", "{5}", "{8}: the 7th and 8th are here",
                check="1*5 ~ 5; 3+5 ~ 8"),
            row("2", "4", "{8}", "12", check="2*4 ~ 8"),
            row("3", "2", "{6}", "14", check="3*2 ~ 6"),
            row("Total", "{14}", "{19}", "",
                check="3+5+4+2 ~ 14; 0+5+8+6 ~ 19"),
            say="Frequency is {how many times} a value happens. It is not the "
                "value."),
    group("From the table",
          fact("Mean", '19/14 = {1.36}', "Total of $x times f$, over total of {f}.",
               check="floor(100*19/14+0.5) ~ 136"),
          fact("Median", '{1}', "Halfway between the {7th} and {8th}."),
          fact("Mode", '{1}', "The value with the largest {frequency}."),
          fact("Range", '3 - 0 = {3}', "Use the values, not the "
               "{frequencies}.", check="3-0 ~ 3")),
    group("Grouped data",
          fact("The classes", '10 <= m < 20',
               "10 is {in} this class. 20 is {in the next one}."),
          fact("Estimated mean", '(10 + 20)/2 = {15}',
               "Use {midpoints}. It is an estimate because the {exact "
               "values} are lost.", check="(10+20)/2 ~ 15")),
    group("Other ways to show it",
          fact("Frequency polygon", '(15, 8)',
               "Plot at the {midpoint}. Join with {straight lines}.",
               picture="one_polygon"),
          fact("Stem and leaf", '1 | 2 "means" 12',
               "Leaves in {order}, with {a key}.",
               picture="leaves"),
          fact("Two-way table", '5/12 "of juniors run"',
               "Divide by the total of the group you are {told about}.",
               picture="sport_table")))


PIE = card(
    "statistics.pie",
    idea("Everyone gets an equal slice", '"whole group" = {360 degree}',
         "Share the full turn between {everyone} in the group. With 30 people, "
         "each person is {12°}.",
         picture="class_pie", label="The whole circle", check="360/30 ~ 12"),
    table("From people to degrees",
          ("", "Total", "One person", "Bus", "Walk", "Cycle"),
          row("People", "30", "1", "12", "10", "8", check="12+10+8 ~ 30"),
          row("Degrees", "360°", "{12°}", "{144°}", "{120°}", "{96°}",
              check="12*12 ~ 144; 10*12 ~ 120; 8*12 ~ 96; "
                    "144+120+96 ~ 360")),
    group("From degrees to people",
          fact("You know the total", '108/{360} times 80 = {24}',
               "Write the angle as a {fraction of 360}.",
               check="108/360*80 ~ 24"),
          fact("You know one sector", '84 div 21 = {4 degree}',
               "84° is 21 people, so one person is {4°} and the total is "
               "{90}.", check="84/21 ~ 4; 360/4 ~ 90")),
    steps("Drawing one",
          step('0 degree -> {144 degree}',
               "Draw a {radius} straight up. Measure Bus from it."),
          step('0 degree -> {120 degree}',
               "Put the protractor on the {line you just drew}. Measure "
               "Walk."),
          step('144 + 120 + 96 = {360}',
               "Cycle should {fit exactly} in what is left.",
               check="144+120+96 ~ 360")),
    mistakes("Watch out",
             mistake("Comparing two charts",
                     '"bigger angle = more people"',
                     '"bigger angle ="  {"bigger share"}',
                     "90° of 80 people is {20}. 120° of 30 people is only "
                     "{10}.", check="90/360*80 ~ 20; 120/360*30 ~ 10"),
             mistake("Rounding too soon", '360 div 7 = 51, "then" times 3',
                     '{360/7 times 3} = 154.3 degree',
                     "Round {at the end}.",
                     check="floor(3600/7*3+0.5) ~ 1543")))


SAMPLING = card(
    "statistics.sampling",
    compare("Three ways to choose",
            ("", "How to do it", "What to know"),
            row("Random", "{number} everyone, then use random numbers. Skip "
                "any {repeats}", "everyone has an {equal chance}"),
            row("Systematic", "pick a random start, then take {every 6th} name",
                "quick, but a {pattern} in the list can spoil it"),
            row("Stratified", "take each group {in proportion}, choosing at "
                "random inside it", "every group keeps its {share}"),
            say="A sample must {stand for} the whole population."),
    group("Systematic",
          fact("Every 6th name", '60 div 10 = {6}',
               "{Population ÷ sample} is the step. Start anywhere in the first "
               "6. This one starts at 4.", picture="every_sixth",
               check="60/10 ~ 6")),
    group("Using shares",
          fact("Stratified", '20/120 times 60 = {10}',
               "Sample 20 from 120. A group of 60 is {half} of them, so it "
               "gets half of the sample.", check="20/120*60 ~ 10; 60/120 ~ 1/2"),
          fact("Scaling up", '14/40 times 600 = {210}',
               "The sample’s share, times the {population}. It is an "
               "{estimate}.", check="14/40*600 ~ 210")),
    table("Words to know",
          ("", "Meaning"),
          row("Population", "{everyone} the survey is about"),
          row("Census", "asking {everyone}. Accurate, but slow and costly"),
          row("Sample", "the {part} you ask. Quicker, but it may not be "
              "typical"),
          row("Bias", "some people are more likely to be {chosen} than "
              "others")),
    table("Is it a good survey?",
          ("Check", "Ask yourself"),
          row("The question", "Is it free of hints? Do any boxes {overlap}, "
              "or leave {gaps}?"),
          row("The place and time", "Who is {missed out}? A gym misses people "
              "who never go"),
          row("The size", "Larger samples vary {less}, but they {do not} fix "
              "bias")))


SCATTER = card(
    "statistics.scatter",
    rules("Correlation: which way do the points go?",
          fact("Positive", "", "As one goes up, the other {goes up}.",
               picture="goes_up"),
          fact("Negative", "", "As one goes up, the other {goes down}.",
               picture="goes_down"),
          fact("None", "", "There is {no pattern}.",
               picture="goes_nowhere"),
          say="Each cross is {one person or thing}, with two measurements. "
              "Never join them up."),
    group("Line of best fit",
          fact("Drawing and using it", '4.5 "hours" -> {19} "marks"',
               "One {straight} line, following the pattern, with about as "
               "many points on {each side}. Go up to the line, then "
               "{across}.", picture="read_line", check="2*4.5+10 ~ 19")),
    table("Words to use",
          ("", "What it means"),
          row("Strong or weak", "how {close} the points are to a line. Not how "
              "{steep} it is"),
          row("Outlier", "a point {far from the rest}. {Check it} before you "
              "leave it out"),
          row("In context", "“more hours of practice, {higher marks}”, not "
              "just “positive”")),
    table("What the line cannot tell you",
          ("", "Why not"),
          row("Outside the data", "the pattern {may not continue}, so an "
              "estimate there is unreliable"),
          row("The cause", "two things can go up together because {something "
              "else} affects both"),
          row("An exact answer", "it is an {estimate}. Another line gives "
              "another answer")))


HISTOGRAM = card(
    "statistics.histogram",
    reading("How long people waited", "queue_times",
            fact("Area is frequency", '"frequency" = {"width" times "density"}',
                 "The {area} of the bar, not its height."),
            fact("4 to 8 minutes", '4 times 3 = {12} "people"',
                 "The tallest bar.", check="4*3 ~ 12"),
            fact("8 to 16 minutes", '8 times 2 = {16} "people"',
                 "Shorter, but {more} people: it is {wider}.",
                 check="8*2 ~ 16")),
    group("Going each way",
          fact("Frequency density", '{"frequency"/"class width"}',
               "Work this out {before} you draw.",
               "12 people, width 4: ${3}$", check="12/4 ~ 3"),
          fact("Frequency", '{"width" times "density"}',
               "Read the height from the {axis}.", "$8 times 2 = {16}$",
               check="8*2 ~ 16"),
          fact("Class width", '{"frequency"/"density"}',
               "When the edge is {missing}.", "$20 div 2.5 = {8}$",
               check="20/2.5 ~ 8")),
    group("No numbers up the side?",
          fact("One bar is known", '40 "people, width" 5 => {8}',
               "Find its {density}. That gives the scale.",
               check="40/5 ~ 8"),
          fact("Only the total", '90 "people", 30 "squares" => {3}',
               "Share it between all the {squares}.", check="90/30 ~ 3")),
    group("Estimating",
          fact("Part of a bar", '(10 - 8) times 2 = {4}',
               "How many waited 8 to 10 minutes? Take that part of the area. "
               "It assumes people are {evenly spread} in the class.",
               picture="part_of_bar", check="(10-8)*2 ~ 4")),
    steps("The median of these 40 people",
          step('40 div 2 = {20}', "Find {half} of the total area.",
               check="40/2 ~ 20"),
          step('4 + 12 = 16, quad 20 - 16 = {4}',
               "Add bars until you are nearly there. {4} more are needed.",
               check="4+12+4 ~ 20"),
          step('8 + 4/2 = {10} "minutes"',
               "Go {4 ÷ 2} minutes into the next bar.",
               check="8+4/2 ~ 10")))


CUMULATIVE = card(
    "statistics.cumulative",
    reading("Reading the curve: 40 people", "three_quartiles",
            fact("Lower quartile", '1/4 "of" 40 = {10} -> {6}',
                 "Go {across} from 10, then {down}.", check="40/4 ~ 10"),
            fact("Median", '1/2 "of" 40 = {20} -> {10}',
                 "Half the people waited {less than} this.",
                 check="40/2 ~ 20"),
            fact("Upper quartile", '3/4 "of" 40 = {30} -> {15}',
                 "Interquartile range: 15 − 6 = {9}.",
                 check="3*40/4 ~ 30; 15-6 ~ 9")),
    table("Making the table: add as you go",
          ("Time t (minutes)", "0 ≤ t < 4", "4 ≤ t < 8", "8 ≤ t < 16",
           "16 ≤ t < 24"),
          row("Frequency", "4", "12", "16", "8"),
          row("Cumulative", "4", "{16}", "{32}", "{40}",
              check="4+12 ~ 16; 16+16 ~ 32; 32+8 ~ 40"),
          row("Plot at", "(4, 4)", "{(8, 16)}", "{(16, 32)}", "{(24, 40)}")),
    group("Plotting and reading",
          fact("Where to plot", '4 <= t < 8 -> {t = 8}',
               "At the {upper end} of the class: only then have you counted "
               "them all."),
          fact("Less than 12 minutes", '12 -> {24}',
               "Go {up} to the curve, then {across}.",
               check="16+(12-8)*2 ~ 24"),
          fact("At least 12 minutes", '40 - 24 = {16}',
               "Subtract from the {total}.", check="40-24 ~ 16")),
    table("Comparing two groups",
          ("Compare", "What to say"),
          row("Medians", "which group was quicker or slower {on average}"),
          row("Interquartile ranges", "a smaller one means {less spread}, so "
              "more consistent"),
          row("Remember", "every reading is an {estimate}: the exact times "
              "are lost")))


BOX = card(
    "statistics.box",
    reading("The five values", "one_box",
            fact("Whiskers", '{1} " and " {23}',
                 "The {smallest} and {largest}. Range = {22}.",
                 check="23-1 ~ 22"),
            fact("Box", '{6} " and " {15}',
                 "The {quartiles}. Interquartile range = {9}.",
                 check="15-6 ~ 9"),
            fact("Line inside", '{10}', "The {median}."),
            fact("Four parts", "",
                 "Each part holds {a quarter} of the values. A wide part is "
                 "{more spread out}, not fuller.")),
    steps("Finding them in a list: 2, 4, 5, 7, 9, 11, 12, 14, 20",
          step('"median" = {9}',
               "The {middle} of the ordered list. For an even list, average "
               "the middle {two}."),
          step('2, 4, 5, 7 -> {4.5}',
               "Lower quartile: the median of the {lower half}, without 9.",
               check="(4+5)/2 ~ 4.5"),
          step('11, 12, 14, 20 -> {13}',
               "Upper quartile: the median of the {upper half}.",
               check="(12+14)/2 ~ 13")),
    group("Comparing R and S",
          fact("Two sentences", '"median" 10 > 7, quad "IQR" 9 > 8',
               "S has the {lower} median, so its waits were {shorter on "
               "average}. S has the {smaller} IQR, so its waits were {more "
               "consistent}.", picture="two_boxes", check="12-4 ~ 8")),
    group("Be careful",
          fact("One extreme value", '23 -> 62',
               "The {range} changes a lot. The {IQR} hardly moves."),
          fact("What it does not show", '"mean, mode, how many"',
               "Different lists can share the {same} box plot.")))


CARDS = (DISPLAYS, TABLES, PIE, SAMPLING, SCATTER, HISTOGRAM, CUMULATIVE,
         BOX)
