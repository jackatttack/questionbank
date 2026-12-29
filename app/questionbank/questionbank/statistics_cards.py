"""The Statistics teaching cards: three stories, three ladders in each.

Role: contracts · Part of: questionbank/teaching_cards · Pure

The numbers are in statistics_stories.py. A mark compares the data themselves,
so the same data in a table, a list or a graph is found as well: see
data_givens.py. How a card is described: teaching_card.py.
"""

from fractions import Fraction

from . import statistics_stories as story
from .teaching_card import Card, Mark

RACE = Mark((("classes",) + story.RACE,))
BOX_A = Mark((("five numbers",) + tuple(
    int(value) if value == int(value) else Fraction(str(value))
    for value in story.RACE_FIVE),))
BOX_B = Mark((("five numbers",) + story.RACE_B,))
SURVEY = Mark((("list",) + tuple(sorted(story.BOOKS)),))


def times(start, end):
    return "%d ≤ t < %d" % (start, end)


RACE_DAY = (
    Card("equal_area", "statistics.histogram", "Three groups",
         "Which group has the most runners?\nEach tile stands for one runner.",
         ("rectangle shows 24 runners",), marks=(Mark((("tiles", 24),)),),
         answered=(("histogram.area.count_tiles", "histogram.area.taller_shape",
                    "histogram.area.equal_area"),
                   "Stage 1 counts tiles, and 24 of them in some sets. The race "
                   "is built on 24 runners.")),
    Card("draw_bar", "statistics.histogram", "Drawing a bar",
         "What height should race B's bar be?\nThe axis shows runners per "
         "minute.", ("%s … %d runners" % (times(*story.RACE_B_BAR[:2]),
                                          story.RACE_B_BAR[2]),),
         marks=(Mark((("class", 6, 48),)),)),
    Card("missing_scale", "statistics.histogram", "A missing scale",
         "The first bar holds 8 runners.\nHow many does the last bar hold?",
         ("first bar holds 8 runners",),
         marks=(RACE, Mark((("class", 4, 8), ("class", 12, 24)), (
             "histogram.scale.other_frequencies",))),
         near=(("class", 4, 8), ("class", 12, 24))),
    Card("part_bar", "statistics.histogram", "Part of a bar",
         "Estimate how many runners finished\nfrom %d minutes to just under %d."
         % story.PART_OF_BAR,
         ("from %d minutes up to %d minutes" % story.PART_OF_BAR,), marks=(RACE,)),

    Card("keep_earlier", "statistics.cumulative", "The finish line",
         "How many finished in under 30 minutes?",
         ("finished in under 30 minutes",), marks=(RACE,)),
    Card("upper_end", "statistics.cumulative", "Plotting the race",
         "Where do the four running totals go?\nGive the coordinates.",
         ("cumulative frequency of 56",), marks=(RACE,)),
    Card("both_ways", "statistics.cumulative", "Reading the race",
         "How many finished in under %d minutes?\nEstimate the time for %d "
         "finishers." % (story.READ_UP, story.READ_ACROSS),
         ("under %d minutes" % story.READ_UP,), marks=(RACE,)),
    Card("quarters", "statistics.cumulative", "The middle half",
         "Estimate the lower and upper quartiles\nand the median finish time.",
         ("There are 80 people. Which three totals",), marks=(RACE,),
         answered=(("cumulative.spread.quartile_counts",),
                   "Stage 9 asks which three totals to use, sometimes for 80 "
                   "people.")),

    Card("five_values", "statistics.box", "A box plot",
         "Draw a box plot for these finish times.\nAll times are in minutes.",
         ("22.5 … 25.5 … 31.5",), marks=(BOX_A,)),
    Card("four_sections", "statistics.box", "Four sections",
         "Which section has the most runners?\nThere are 80 different finish "
         "times.", ("80 different finish times",), marks=(BOX_A,)),
    Card("two_races", "statistics.box", "Two races",
         "Which race had the quicker median?\nWhich had the more consistent "
         "middle half?", ("Race A … Race B … 25.5",), marks=(BOX_A, BOX_B)),
)

SPORTS_DAY = (
    Card("symbol_key", "statistics.displays", "Relay entries",
         "How many runners entered the relay?", ("symbol stands for 6 runners",),
         marks=(Mark((("symbol",) + story.ENTRIES,)),)),
    Card("cut_axis", "statistics.displays", "Spectators",
         "“Twice as many came on Saturday.”\nIs that true?",
         ("56 to 60", "from 56 … to 60"),
         marks=(Mark((("bars", story.CROWD[2]) + story.CROWD[:2],)),
                Mark((("bars", 0) + story.CROWD[:2],)))),

    Card("share_turn", "statistics.pie", "Elm House",
         "Everyone chose one event.\nWhat angle represents the relay?",
         ("7 out of 18",),
         marks=(Mark((("part",) + story.ELM,)),), near=(("sector", 140, 18),)),
    Card("reverse_sector", "statistics.pie", "Pine House",
         "%d pupils each chose one event.\nHow many chose the shaded event?"
         % story.PINE[1], ("%d° … %d people" % story.PINE,),
         marks=(Mark((("sector",) + story.PINE,)),),
         near=(("part", 14, 42),)),
    Card("share_or_count", "statistics.pie", "Two houses",
         "The shaded sectors show sprinters.\nWhich house has more sprinters?",
         ("16 pupils … 52 pupils",),
         marks=tuple(Mark((("sector", int(story.degrees(part, whole)), whole),))
                     for _, part, whole in story.SPRINTERS)),

    Card("how_close", "statistics.scatter", "Two patterns",
         "Which graph shows stronger correlation?\nBoth use the same scales.",
         ("Graph A is steeper than graph B",),
         marks=(Mark((("pairs",) + story.WEAK,)),)),
    Card("which_line", "statistics.scatter", "Line of best fit",
         "Which line fits these points best?\nWhat is wrong with the other two?",
         ("Line B fits best",)),
    Card("too_far", "statistics.scatter", "Target throws",
         "Each pupil has ten throws. Can you trust\nthe prediction for ten "
         "hours of practice?", ("hits out of 10",),
         marks=(Mark((("pairs",) + tuple(sorted(story.THROWS)),)),)),
)

BOOK_CLUB = (
    Card("two_middle", "averages.full", "Books read",
         "Each number belongs to one pupil.\nFind the median number of books.",
         (", ".join(map(str, story.SMALL_GROUP)),),
         marks=(Mark((("list",) + tuple(sorted(story.SMALL_GROUP)),)),),
         near=(("middle pair", 3, 4),)),
    Card("share_out", "averages.full", "A class survey",
         "Twelve pupils counted the books they read.\nWhat was the mean?",
         ("total of 36 … 12 pupils",),
         marks=(SURVEY,), near=(("total", 36, 12),)),
    Card("rebuild_total", "averages.full", "Reading group",
         "How many books did they read altogether?", ("Eight … mean of 4 books",),
         marks=(Mark((("mean",) + story.READERS[1],)),)),
    Card("one_missing", "averages.full", "One missing answer",
         "Five pupils read a mean of 6 books.\nHow many did the fifth pupil read?",
         (", ".join(map(str, story.MISSING[0])),),
         marks=(Mark((("all but one", story.MISSING[1] * story.MISSING[2])
                      + tuple(sorted(story.MISSING[0])),)),)),
    Card("two_groups", "averages.full", "Two reading groups",
         "What is the mean number of books\nfor all the pupils together?",
         ("4 pupils … mean of 1 … 8 pupils … mean of 4",),
         marks=(Mark(tuple(("mean",) + group for group in story.READERS)),)),

    Card("table_mean", "averages.full", "Books in the holidays",
         "What is the mean number of books?",
         ("3 books … 7 pupils",),
         marks=(Mark((("list",) + tuple(
             books for books, pupils in story.HOLIDAY
             for _ in range(pupils)),)),)),
    Card("pupils_or_books", "statistics.tables", "A frequency table",
         "How many pupils answered?\nHow many books did they read altogether?",
         ("0, 1, 1, 2, 2, 2, 4, 4, 4, 4, 5, 7",), marks=(SURVEY,)),
    Card("middle_places", "statistics.tables", "The middle of the class",
         "Find the median number of books.",
         ("0, 1, 1, 2, 2, 2, 4, 4, 4, 4, 5, 7",), marks=(SURVEY,)),
    Card("which_whole", "statistics.tables", "Favourite books",
         "What fraction of Year 8 chose fiction?", ("Year 8 chose fiction",),
         marks=(Mark((("part", 9, 12),), (
             "tables.two_way.share_of_row", "tables.two_way.share_of_column")),)),
    Card("use_middles", "statistics.tables", "Grouped answers",
         "Estimate the mean number of books.", ("0 ≤ b < 2",),
         marks=(Mark((("classes",) + story.BOOK_CLASSES,)),)),

    Card("never_asked", "statistics.sampling", "Reading at school",
         "We ask only pupils in the book club.\nCan we speak for the whole "
         "school?", ("pupils in the book club", "pupils at a book club")),
    Card("same_gap", "statistics.sampling", "Choosing pupils",
         "For a systematic sample starting at %d,\nwhich names come next?"
         % story.START, ("list has 48 pupils",),
         marks=(Mark((("systematic", 48, story.PLACES, story.START),)),)),
    Card("same_fraction", "statistics.sampling", "The book club",
         "Choose a stratified sample of %d pupils.\nHow many should come from "
         "each year?" % story.PLACES, ("48 members of a club",),
         marks=(Mark((("strata", story.PLACES) + tuple(
             sorted(size for _, size in story.CLUB)),)),)),
)
