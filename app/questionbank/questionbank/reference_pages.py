"""Illustrated pages that follow a ladder's facts card.

Role: plan · Part of: questionbank/facts · Pure

    pages_for("probability.trees")                every page, in order
    pages_for(key, foundation_only=True)          without the Higher ones
    foundation_only(sheet, stages)                whether a lesson stays below
                                                  Higher

A facts card is one page of what to recall. Some topics want pictures as well,
so a ladder may have any number of these behind it. They are for looking back
at. They give answers, so they never go between the questions of a lesson, and
they have no version with gaps: the recall page is still the facts card's.

To add one: a Page here, then its drawing in studio/reference_drawings.py with
the same key. Everything that shows a facts card finds it by its ladder.
"""

from typing import NamedTuple

from . import progression

FOUNDATION, HIGHER = "foundation", "higher"


class Page(NamedTuple):
    key: str        # its drawing has the same one
    ladder: str
    heading: str
    after: int      # the stage that finishes the idea, in the newest edition
    tier: str       # HIGHER is left out of anything that is Foundation only
    family: str = ""    # its label. The topic of its ladder when this is empty


PAGES = (
    Page("what_is_left", "probability.foundations", "What is left?", 10,
         FOUNDATION),
    Page("part_and_whole", "probability.foundations", "The part and the whole",
         13, FOUNDATION),
    Page("prediction", "probability.foundations", "Chance, prediction, result",
         19, FOUNDATION),
    Page("does_it_go_back", "probability.trees", "Does it go back?", 17, HIGHER),
    Page("one_of_each", "probability.trees", "One of each", 18, HIGHER),
    Page("first_success", "probability.trees", "Stop at the first success", 23,
         HIGHER),
    # Statistics. Each story runs through three ladders.
    Page("read_or_build", "statistics.histogram", "Read it or build it",
         5, HIGHER, "RACE DAY"),
    Page("halfway", "statistics.histogram", "Find the halfway point",
         11, HIGHER, "RACE DAY"),
    Page("classes_to_points", "statistics.cumulative", "From classes to points",
         5, HIGHER, "RACE DAY"),
    Page("between_times", "statistics.cumulative", "From 24 to under 30 minutes",
         8, HIGHER, "RACE DAY"),
    Page("graph_to_box", "statistics.box", "From graph to box",
         10, HIGHER, "RACE DAY"),
    Page("grouping_hides", "statistics.box", "What did grouping hide?",
         10, HIGHER, "RACE DAY"),
    Page("read_the_key", "statistics.displays", "Read the key",
         4, FOUNDATION, "SPORTS DAY"),
    Page("starting_point", "statistics.displays", "Check the starting point",
         10, FOUNDATION, "SPORTS DAY"),
    Page("people_and_angles", "statistics.pie", "People and angles",
         7, FOUNDATION, "SPORTS DAY"),
    Page("share_or_number", "statistics.pie", "Share or number?",
         10, FOUNDATION, "SPORTS DAY"),
    Page("way_and_closeness", "statistics.scatter", "Which way? How close?",
         5, FOUNDATION, "SPORTS DAY"),
    Page("read_the_line", "statistics.scatter", "Read the line",
         9, FOUNDATION, "SPORTS DAY"),
    Page("four_ways", "averages.full", "Four ways to read a list",
         11, FOUNDATION, "BOOK CLUB"),
    Page("which_average", "averages.full", "Which average?",
         13, FOUNDATION, "BOOK CLUB"),
    Page("back_to_total", "averages.full", "Back to the total",
         17, FOUNDATION, "BOOK CLUB"),
    Page("down_the_columns", "statistics.tables", "Read down the columns",
         4, FOUNDATION, "BOOK CLUB"),
    Page("extra_eight", "statistics.tables", "Where did the extra 8 come from?",
         10, FOUNDATION, "BOOK CLUB"),
    Page("random_or_systematic", "statistics.sampling", "Random or systematic?",
         6, FOUNDATION, "BOOK CLUB"),
    Page("sample_to_school", "statistics.sampling", "From sample to school",
         9, FOUNDATION, "BOOK CLUB"),
    # Trigonometry. Each comes after the stages that find what it shows.
    Page("soh_cah_toa", "trigonometry.right", "SOH   CAH   TOA", 5, FOUNDATION),
    Page("where_is_x", "trigonometry.right", "Where is x?", 11, FOUNDATION),
    Page("both_angles", "trigonometry.sine", "Can both angles fit?", 15, HIGHER),
    Page("width_of_v", "trigonometry.cosine", "How wide is the V?", 19, HIGHER),
    Page("same_vee", "trigonometry.area", "Same V. Different questions.", 9,
         HIGHER),
    Page("first_triangle", "trigonometry.connected", "What can I find first?", 9,
         FOUNDATION),
    Page("two_to_remember", "trigonometry.exact", "Two triangles from memory", 8,
         FOUNDATION),
    Page("exact_table", "trigonometry.exact", "Exact values", 19, HIGHER),
    # Ratio. The second page has the three changes that are kept for revision.
    Page("which_piles", "ratio.sharing", "Which piles make £120?", 22, FOUNDATION),
    Page("what_stays", "ratio.sharing", "What stays the same?", 30, FOUNDATION),
    Page("read_units", "proportion.full", "Read the units", 16, FOUNDATION,
         "RATES"),
    Page("stays_fixed", "proportion.full", "What stays fixed?", 18, FOUNDATION,
         "RATES"),
    Page("same_point", "proportion.full", "Same point. Different rules.", 25,
         HIGHER),
    # Quadratics. One curve on both, seen from the square and then whole.
    Page("four_short", "quadratics.square", "Where did the four go?", 29, HIGHER),
    Page("three_ways_in", "quadratics.connected", "One curve, three ways in", 4,
         HIGHER),
)
BY_KEY = {page.key: page for page in PAGES}


def pages_for(ladder, foundation_only=False):
    return tuple(page for page in PAGES if page.ladder == ladder
                 and not (foundation_only and page.tier == HIGHER))


def foundation_only(sheet, stages=None):
    """True when part of a ladder was chosen, and none of it is Higher."""
    if not stages:
        return False
    return all(progression.tier(sheet["ladder"], sheet["version"], stage)
               == FOUNDATION for stage in range(stages[0], stages[1] + 1))
