"""What a fractions diagram gives: how much is shaded, or what a part is worth.

Role: clean · Part of: questionbank/teaching_cards · Pure

    ("uneven strip", (1, 2, 3, 4), (0, 1))  the sections in order, and which
                                    of them are shaded
    ("over one", 13, 5)             13 fifths, drawn as whole bars and a part
    ("part and amount", 3/8, 27)    3/8 of something is 27. A tank that is 5/8
                                    full and needs 27 more gives the same fact
    ("one after another", 2/5, 1/4) 2/5 of the whole, then 1/4 of what is left

These ladders draw most of their questions, so diagram_givens.givens calls
drawing. A question with only words is matched by a card's shows instead.
"""

from fractions import Fraction


def exact(value):
    return Fraction(value["numerator"], value["denominator"])


def plain(value):
    return int(value) if value.denominator == 1 else value


def drawing(figure):
    drawn = figure.get("drawing", {})
    shape = drawn.get("shape")
    if shape == "unequal_bar":
        return {("uneven strip", tuple(drawn["widths"]),
                 tuple(sorted(drawn["shaded"])))}
    if shape == "multiple_bars":
        return {("over one", sum(drawn["shaded_counts"]),
                 drawn["parts_per_whole"])}
    if shape == "quantity_bar" and drawn["known"] != "whole":
        parts, chosen = drawn["parts"], drawn["selected_parts"]
        if drawn["known"] == "remaining":
            chosen = parts - chosen
        return {("part and amount", Fraction(chosen, parts),
                 plain(exact(drawn["known_value"])))}
    if shape == "successive_bars":
        return {("one after another", exact(drawn["first"]),
                 exact(drawn["second"]))}
    return set()


FIGURES = {"fractions": drawing}
