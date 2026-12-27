"""The numbers a ratio question gives, whichever way round it says them.

Role: clean · Part of: questionbank/teaching_cards · Pure

    facts(question)      a set of facts, for a card's marks

Every ratio question carries its own numbers in ratio_model, so a diagram, a
sentence and a line of algebra with the same numbers give the same fact. Swap
the two colours, names or letters and the fact is still the same.

    ("whole", 4, 7)                 parts of one whole, as counters or a fraction
    ("simplify", 12, 21)            amounts to simplify, or groups that make them
    ("piles", (3, 5), 15)           a ratio, and what one pile is worth. The
                                    total, a share and a difference all give it
    ("join", (3, 2), (3, 5))        two ratios. The shared part is inside, last
                                    in the first pair and first in the second
    ("change", (12, 21), (18, 21))  what there was, and what there was after
    ("mixture", (2, 4), (6, 2))     how much of each colour was in each tin
    ("linear", (1, 7), (3, 0), (2, 5))      (x + 7) : 3x = 2 : 5
    ("build", (2, 5), top, bottom)  a ratio, and the terms to make from it
    ("hidden", (4, -3), (0, 4))     4x - 3y = 4y
    ("powers", 2, 25, 49)           x² : y²
    ("every pair", 4, 9, 36)        a ratio, and the limit

Proportion and rates:

    ("scale", (3, 15), (7, 35))     3 of one is 15 of the other, and 7 is 35
    ("recipe", (6, 9), (2, 240, 360))   people, and the amounts for the first
    ("limit", 6, (2, 240, 360), (5, 480, 900))  what a recipe needs, and what
                                    there is
    ("prices", (300, 135), (500, 205))      amounts, and what each costs in p
    ("tickets", 2, 6, 20)           the price, how many, and the percentage off
    ("map", 40000, 5)               a scale, and centimetres on the map
    ("speed", 84, 3)                distance and time in hours. Also "density",
                                    "pressure" and "flow". Any two give a third
    ("metres a second", 9)          from either unit
    ("same product", (5, 6), (10, 3))       inverse proportion
    ("start and rate", 10, 5)       a line that need not start at 0
    ("alone", 6, 12)                hours for each to do one job
    ("power", 2, 2, 10)             y goes with x², and is 10 when x is 2
    ("on one graph", 2, (2, 10), (4, 40))   what is given, and what is found
    ("change", 2, 5/4)              y goes with x², and x is multiplied by 5/4
"""

from fractions import Fraction
from itertools import combinations
from math import gcd
import re


def simplest(pair):
    common = gcd(*pair)
    return tuple(part // common for part in pair)


def first_of(*ways):
    """One name for facts that differ only in which side comes first."""
    return min(ways, key=repr)


# ---- One reader for each kind of question ------------------------------

def whole(model):
    if model["task"] == "from_fraction":
        part, total = model["given"]
        parts = part, total - part
    else:
        parts = model["parts"]
    return {("whole",) + tuple(sorted(simplest(parts)))} if len(parts) == 2 else set()


def simplify(model):
    if model["task"] == "groups":
        given = [part * model["groups"] for part in model["group"]]
    elif "left" in model:                    # two ratios, side by side
        return {("simplify",) + tuple(sorted(side))
                for side in (model["left"], model["right"])}
    elif "given" not in model:               # surds
        return set()
    else:
        given = [Fraction(part) for part in model["given"]]
        if any(part.denominator > 1 for part in given):
            return set()
        given = list(map(int, given))
    return {("simplify",) + tuple(sorted(given))}


def share(model):
    """What is known makes one pile, and one pile makes all the others."""
    parts = model["parts"]
    if model["task"] == "share_error":
        pile = Fraction(model["total"], sum(parts))
    elif not model["known"]:
        return set()
    elif "pile" in model:
        pile = Fraction(model["pile"])
    else:
        known = model["known"]
        at = [parts[i] for i in known.get("indices", range(len(parts)))]
        many = abs(at[0] - at[1]) if known["kind"] == "difference" else sum(at)
        pile = Fraction(known["value"]) / many
    scale = gcd(*parts)
    return {("piles", tuple(sorted(part // scale for part in parts)),
             pile * scale)}


def join(model):
    one, two = tuple(model["left"]), tuple(model["right"])
    return {("join",) + first_of((one, two), (two[::-1], one[::-1]))}


def between(before, after):
    return ("change",) + first_of((before, after), (before[::-1], after[::-1]))


def change(model):
    if "base" not in model:                  # a percentage change
        return set()
    start = tuple(part * model["k"] for part in model["base"])
    if model["task"] == "change":
        return {between(start, tuple(map(sum, zip(start, model["changes"]))))}
    middle = tuple(map(sum, zip(start, model["first"])))
    return {between(start, middle),
            between(middle, tuple(map(sum, zip(middle, model["second"]))))}


def mixture(model):
    tins = []
    for name in ("first", "second"):
        one = Fraction(model[name + "_volume"], sum(model[name]))
        tins.append(tuple(one * part for part in model[name]))
    return {("mixture",) + first_of(
        tuple(sorted(tins)), tuple(sorted(tin[::-1] for tin in tins)))}


def linear(model):
    one, two, ratio = (tuple(model[name]) for name in ("first", "second", "ratio"))
    return {("linear",) + first_of((one, two, ratio), (two, one, ratio[::-1]))}


def build(model):
    """Swap the letters or turn the fraction over, and it is the same work."""
    def terms(side, turned):
        return tuple(sorted((times, b, a) if turned else (times, a, b)
                            for times, a, b in side))
    ways = []
    for turned in (False, True):
        ratio = tuple(model["ratio"])[::-1 if turned else 1]
        top, bottom = (terms(model[side], turned) for side in ("top", "bottom"))
        ways += [(ratio, top, bottom), (ratio, bottom, top)]
    return {("build",) + first_of(*ways)}


def hidden(model):
    if model["kind"] != "equation":
        return set()
    one, two = tuple(model["left"]), tuple(model["right"])
    return {("hidden",) + first_of(
        (one, two), (two, one), (one[::-1], two[::-1]), (two[::-1], one[::-1]))}


def powers(model):
    return {("powers", model["n"]) + tuple(sorted(model["given"]))}


def every(model):
    if model["offset"]:
        return set()
    return {("every pair",) + tuple(sorted(model["ratio"])) + (model["bound"],)}


# ---- Proportion and rates ----------------------------------------------

def two_ways(one, two):
    """Two pairs that match, with either quantity first."""
    return first_of(*(tuple(sorted(tuple(map(plain, pair[::way]))
                                   for pair in (one, two))) for way in (1, -1)))


def plain(value):
    value = Fraction(value)
    return int(value) if value.denominator == 1 else value


def scaled(model):
    if model["task"] == "multiplier":
        pairs = [tuple(model["left"]), (model["right_first"], model["answer"])]
    elif model["task"] == "table":
        pairs = [tuple(column[:2]) for column in model["columns"]]
    elif model["task"] == "graph_read":
        x, y = map(Fraction, model["point"])
        pairs = [(x, y), (model["x"], Fraction(model["x"]) * y / x)]
    else:
        pairs = [tuple(model["known"]), (model["query"], model["answer"])]
    return {("scale",) + two_ways(*both) for both in combinations(pairs, 2)}


def recipe(model):
    needs = tuple(sorted(map(plain, model["amounts"])))
    if model["task"] == "limiting":
        return {("limit", model["people"], needs,
                 tuple(sorted(map(plain, model["have"]))))}
    now, then = model["people"], model["target"]
    return {("recipe", (now, then), needs)} | {
        ("scale",) + two_ways((now, part), (then, Fraction(part) * then / now))
        for part in needs}


def prices(model):
    return {("prices",) + tuple(sorted(
        (amount, plain(Fraction(price) * 100)) for amount, price in model["options"]))}


def tickets(model):
    return {("tickets", model["price"], model["people"], model["off"])}


def on_a_map(model):
    return {("map", model["scale"], plain(model["map_cm"] or model["answer"]))}


def measure(model):
    return {(model["relation"], plain(model["total"]), plain(model["base"]))}


def speed_units(model):
    value = Fraction(model["value"])
    if model["direction"] == "to_ms":
        value = value * 1000 / 3600
    return {("metres a second", plain(value))}


def same_product(model):
    if model["task"] == "inverse":
        one = model["workers"], model["hours"]
        two = model["more"], model["actual"]
    else:
        # The new number is of the same kind as the first, or as the second.
        a, b = map(Fraction, model["pair"])
        new, answer = Fraction(model["new"]), Fraction(model["answer"])
        one, two = (a, b), (new, answer)
    return {("same product",) + two_ways(one, two),
            ("same product",) + two_ways(one, two[::-1])}


def starts(model):
    if model["task"] == "fixed_charge":
        return {("start and rate", model["fixed"], model["rate"])}
    (a, b), (c, d) = model["points"]
    slope = Fraction(d - b, c - a)
    return {("start and rate", plain(b - slope * a), plain(slope))}


def alone(model):
    return {("alone",) + tuple(sorted(model["times"]))}


def power(model):
    """y goes with some power of x. A power below 0 is inverse proportion."""
    n, (x, y) = Fraction(model["n"]), map(Fraction, model["given"])
    if "x" in model:
        other = Fraction(model["x"])
        answer = float(y) * float(other / x) ** float(n)
        end = plain(other), plain(Fraction(answer).limit_denominator(10000))
    else:
        answer = float(x) * float(Fraction(model["y"]) / y) ** float(1 / n)
        end = plain(Fraction(answer).limit_denominator(10000)), plain(model["y"])
    start = plain(x), plain(y)
    return {("power", plain(n)) + start,
            ("on one graph", plain(n)) + tuple(sorted((start, end)))}


def effect(model):
    return {("change", plain(model["n"]), plain(model["multiplier"]))}


READERS = {
    "part_whole": whole, "part_part": whole, "from_fraction": whole,
    "simplify": simplify, "not_fully": simplify, "groups": simplify,
    "missing": simplify, "equivalent": simplify, "unit_form": simplify,
    "share": share, "share_error": share, "pile_k": share,
    "combine": join, "combine_error": join,
    "change": change, "successive": change, "mixture": mixture,
    "linear_parts": linear, "evaluate": build, "construct": build,
    "proof": build, "hidden": hidden, "power": powers, "every": every,
    "proportion": scaled, "multiplier": scaled, "table": scaled,
    "graph_read": scaled, "recipe": recipe, "limiting": recipe,
    "best_buy": prices, "tickets": tickets, "map": on_a_map,
    "measure": measure, "speed_units": speed_units,
    "inverse_rate": same_product, "inverse": same_product,
    "fixed_charge": starts, "origin_test": starts, "taps": alone,
    "joining": alone, "equation": power, "effect": effect,
}


def facts(question):
    model = question.get("ratio_model") or {}
    reader = READERS.get(model.get("task"))
    found = reader(model) if reader else set()
    if model.get("relation") == "flow":      # 45 pages in 3 minutes, then in 10
        said = re.search(r"\b(\d+) \w+ in (\d+) \w+\. How many",
                         " ".join(map(str, question.get("prompt", ()))))
        if said:
            found.add(("scale",) + two_ways(
                (said[2], said[1]), (model["base"], model["total"])))
    return found
