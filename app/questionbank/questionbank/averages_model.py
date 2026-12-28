"""Averages: exact measures of a collection of observations.

Role: model · Part of: questionbank/averages · Pure

The mathematics behind the Averages ladder (docs/AVERAGES_TEACHING_PLAN.txt).
Three representations stay separate, as the plan requires:

    raw observations     a sequence such as (6, 3, 9, 4, 2, 8, 3)
    frequency tables     ((value, frequency), ...) with values ascending
    grouped intervals    ((low, high, frequency), ...) meaning low <= x < high

Every decision uses integers and Fractions. Decimal text belongs to the
builders and renderers, never to this module.

Mode convention (plan stage 4): when every value occurs once there is no
mode, so modes() returns an empty tuple. Otherwise every value with the
greatest frequency is a mode, so a tie returns two or more values.
"""

from collections import Counter
from fractions import Fraction as F


CLUES = ("mean", "median", "mode", "spread")


# ---- Exact observations -------------------------------------------------

def exact(value):
    """An observation as an exact number.

    Integers and Fractions pass through; decimal text such as "2.4"
    becomes a Fraction. Floats are refused because they are not exact.
    """
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("Observations must be exact numbers, not %r" % (value,))
    if isinstance(value, int):
        return value
    return F(value)


def observations(values):
    values = tuple(exact(v) for v in values)
    if not values:
        raise ValueError("A collection needs at least one observation")
    return values


# ---- Raw observations -----------------------------------------------------

def count(values):
    return len(observations(values))


def total(values):
    return sum(observations(values))


def mean(values):
    """The equal share: total divided by the number of observations."""
    values = observations(values)
    return F(sum(values)) / len(values)


def ordered(values):
    return tuple(sorted(observations(values)))


def middle_positions(size):
    """The 1-based position (odd count) or pair of positions (even count)."""
    if type(size) is not int or size < 1:
        raise ValueError("Expected a positive observation count")
    if size % 2:
        return ((size + 1) // 2,)
    return (size // 2, size // 2 + 1)


def median(values):
    values = ordered(values)
    picks = [values[p - 1] for p in middle_positions(len(values))]
    return F(sum(picks)) / len(picks)


def frequencies(values):
    """Each distinct value with how often it occurs, values ascending."""
    return dict(sorted(Counter(observations(values)).items()))


def modes(values):
    """All modal values under the classroom convention (see the header)."""
    table = frequencies(values)
    top = max(table.values())
    if top == 1:
        return ()
    return tuple(v for v, f in table.items() if f == top)


def spread(values):
    """The range: greatest observation minus smallest."""
    values = observations(values)
    return max(values) - min(values)


def surplus(values, level):
    """Blocks above a proposed equal height."""
    level = exact(level)
    return sum((v - level for v in observations(values) if v > level), 0)


def deficit(values, level):
    """Empty spaces below a proposed equal height."""
    level = exact(level)
    return sum((level - v for v in observations(values) if v < level), 0)


# ---- Frequency tables ---------------------------------------------------

def frequency_table(table):
    """Validate ((value, frequency), ...): values ascending, counts whole."""
    rows = tuple((exact(v), f) for v, f in table)
    if not rows:
        raise ValueError("A frequency table needs at least one row")
    for value, frequency in rows:
        if type(frequency) is not int or frequency < 0:
            raise ValueError("Frequencies must be whole numbers: %r" % (frequency,))
    values = [v for v, _ in rows]
    if values != sorted(set(values)):
        raise ValueError("Table values must be distinct and ascending")
    if not any(f for _, f in rows):
        raise ValueError("A frequency table needs at least one observation")
    return rows


def expand(table):
    """The raw observations a discrete table stands for."""
    return tuple(v for v, f in frequency_table(table) for _ in range(f))


def table_count(table):
    return sum(f for _, f in frequency_table(table))


def table_total(table):
    return sum((v * f for v, f in frequency_table(table)), 0)


def table_mean(table):
    return F(table_total(table)) / table_count(table)


def table_positions(table):
    """(value, first position, last position) for each value that occurs.

    These are the small position ranges the worked solutions show
    ("5 occupies positions 5-11"). Zero-frequency rows are skipped.
    """
    spans = []
    first = 1
    for value, frequency in frequency_table(table):
        if frequency:
            spans.append((value, first, first + frequency - 1))
            first += frequency
    return tuple(spans)


def table_median(table):
    spans = table_positions(table)
    picks = []
    for position in middle_positions(table_count(table)):
        for value, first, last in spans:
            if first <= position <= last:
                picks.append(value)
    return F(sum(picks)) / len(picks)


def table_modes(table):
    rows = [(v, f) for v, f in frequency_table(table) if f]
    top = max(f for _, f in rows)
    if top == 1:
        return ()
    return tuple(v for v, f in rows if f == top)


def table_spread(table):
    """Range from the values that actually occur (zero frequencies ignored)."""
    present = [v for v, f in frequency_table(table) if f]
    return present[-1] - present[0]


# ---- Grouped intervals ----------------------------------------------------

def grouped_table(groups):
    """Validate ((low, high, frequency), ...), each meaning low <= x < high."""
    rows = tuple((exact(lo), exact(hi), f) for lo, hi, f in groups)
    if not rows:
        raise ValueError("A grouped table needs at least one class")
    for low, high, frequency in rows:
        if not low < high:
            raise ValueError("Each class needs low < high")
        if type(frequency) is not int or frequency < 0:
            raise ValueError("Frequencies must be whole numbers")
    for (_, high, _), (low, _, _) in zip(rows, rows[1:]):
        if low < high:
            raise ValueError("Classes must not overlap")
    if not any(f for _, _, f in rows):
        raise ValueError("A grouped table needs at least one observation")
    return rows


def midpoint(low, high):
    """The class midpoint: a representative value, not an observation."""
    return F(exact(low) + exact(high)) / 2


def grouped_count(groups):
    return sum(f for _, _, f in grouped_table(groups))


def grouped_estimate(groups):
    """Estimated mean, each observation represented by its class midpoint."""
    rows = grouped_table(groups)
    weighted = sum((f * midpoint(lo, hi) for lo, hi, f in rows), F(0))
    return weighted / grouped_count(rows)


def modal_classes(groups):
    rows = grouped_table(groups)
    top = max(f for _, _, f in rows)
    return tuple((lo, hi) for lo, hi, f in rows if f == top)


# ---- Changing and combining groups ----------------------------------------

def group_total(size, group_mean):
    """Total = mean x number of observations (plan stage 14)."""
    if type(size) is not int or size < 1:
        raise ValueError("Group size must be a positive whole number")
    return size * exact(group_mean)


def joined_value(size_before, mean_before, mean_after):
    """The observation that joined a group of size_before."""
    return (group_total(size_before + 1, mean_after)
            - group_total(size_before, mean_before))


def left_value(size_before, mean_before, mean_after):
    """The observation that left a group of size_before."""
    return (group_total(size_before, mean_before)
            - group_total(size_before - 1, mean_after))


def combined_mean(groups):
    """Mean of several groups joined together, from (size, mean) pairs."""
    groups = tuple(groups)
    size = sum(n for n, _ in groups)
    return F(sum(group_total(n, m) for n, m in groups)) / size


def remaining_mean(whole_size, whole_mean, part_size, part_mean):
    """Mean of the rest of a group once a known part is taken away."""
    rest = whole_size - part_size
    if rest < 1:
        raise ValueError("The part must be smaller than the whole group")
    return F(group_total(whole_size, whole_mean)
             - group_total(part_size, part_mean)) / rest


# ---- Reconstruction -------------------------------------------------------

def meets(values, clues):
    """True when the completed list has every stated measure.

    clues keys: mean, median, spread, and mode (meaning the unique mode).
    """
    for key, target in clues.items():
        if key == "mean" and mean(values) != target:
            return False
        if key == "median" and median(values) != target:
            return False
        if key == "mode" and modes(values) != (target,):
            return False
        if key == "spread" and spread(values) != target:
            return False
    return True


def completions(template, high, low=1, **clues):
    """Every non-decreasing whole-number list that fills the gaps.

    template  known entries in order, None for each missing entry
    high      largest value a missing entry may take
    low       smallest value a missing entry may take
    clues     any of mean, median, mode (unique), spread

    Returns a tuple of completed lists. Empty means impossible; more
    than one means the clues do not determine the list.
    """
    unknown = set(clues) - set(CLUES)
    if unknown:
        raise ValueError("Unknown clue: " + ", ".join(sorted(unknown)))
    template = tuple(None if v is None else exact(v) for v in template)
    known = [v for v in template if v is not None]
    if known != sorted(known):
        raise ValueError("Known entries must already be in order")

    def next_known(index):
        for value in template[index + 1:]:
            if value is not None:
                return value
        return high

    found = []
    # Most lists have the wrong total, and adding up is the quickest check.
    whole = clues["mean"] * len(template) if "mean" in clues else None

    def fill(index, previous, built):
        if index == len(template):
            if whole is not None and sum(built) != whole:
                return
            if meets(built, clues):
                found.append(tuple(built))
            return
        value = template[index]
        if value is not None:
            if previous is None or value >= previous:
                fill(index + 1, value, built + [value])
            return
        start = low if previous is None else max(low, previous)
        for candidate in range(start, next_known(index) + 1):
            fill(index + 1, candidate, built + [candidate])

    fill(0, None, [])
    return tuple(found)