"""The Proportion and rates teaching cards, and the numbers behind them.

Role: contracts · Part of: questionbank/teaching_cards · Pure

There are two decks for one ladder. RATES has one picture for each kind of
rate. PROPORTION finds k. The numbers are here once, for the cards, the facts
pages and the checks. Some are linked on purpose:

    300 g, 2 eggs, 360 ml     one recipe, made larger and then running out
    1 : 40 000                from the map to the ground, and back
    10 litres a minute        one tap, and then twice the flow
    x = 2, y = 14             four rules through one point. The two with roots
                              go through x = 4, y = 14

Change one number and look at every card that shares it. How a card is
described: teaching_card.py. What a mark can hold: ratio_givens.py.
"""

from fractions import Fraction

from .ratio_givens import facts
from .teaching_card import Card, Mark

LADDER = "proportion.full"

# ---- Numbers (editable) ------------------------------------------------

TAP, LATER = (3, 15), 7              # minutes and litres, then more minutes
PEOPLE, MORE_PEOPLE = 6, 9
RECIPE = (300, 2, 360)               # g of flour, eggs, ml of milk
CUPBOARD = (600, 5, 900)             # what there is of each
POUNDS, EUROS, CHANGE = 15, 18, 45   # 15 pounds buy 18 euros. Then 45 pounds
OATS = ((300, 135), (500, 205))      # grams and pence
NOTEBOOK, WANTED, OFF = 2, 6, 20     # pounds each, how many, and % off
GROUP = 4                            # 4 for the price of 3
SCALE, ON_MAP, GROUND = 40000, 5, 6  # 1 : 40 000, and cm on the map, twice
RIDE = (84, 3)                       # km and hours
PACE = 9                             # metres a second
BLOCK = (42, 6)                      # grams and cm³
WEIGHT, FACES = 96, (6, 3)           # newtons, and cm² underneath
FLOW, TANK = 10, 60                  # litres a minute, and litres
START, RISE = 10, 5                  # litres at the beginning, and a minute
TAPS = (18, 9)                       # hours for each tap alone
POINT, TWICE = (2, 14), 4            # x and y, then x doubles
ROOT_POINT, ROOT_TWICE = (4, 14), 16
BACK, BACK_Y = (3, 25), 9            # x and y, then find x for this y
SIDE = 4                             # and then a quarter more


# ---- What follows from them --------------------------------------------

BATCHES = Fraction(MORE_PEOPLE, PEOPLE)
FEEDS = tuple(Fraction(have, need) * PEOPLE for have, need in zip(CUPBOARD, RECIPE))
MINUTES = TANK // FLOW
BACK_K = BACK[1] * BACK[0] ** 2
assert MINUTES * FLOW == TANK and MINUTES % 2 == 0
assert all(part * BATCHES == int(part * BATCHES) for part in RECIPE)
assert all(many == int(many) for many in FEEDS)


def like(task, **model):
    """A mark for each way that a question can give these numbers."""
    model["task"] = task
    return Mark(tuple(sorted(facts({"ratio_model": model}), key=str)))


def matching(one, two):
    """3 of one is 15 of the other, and 7 of it is 35. Either way round."""
    return like("proportion", known=one, query=two[0], answer=two[1])


def measured(relation, total, base):
    return like("measure", relation=relation, total=total, base=base)


def ruled(n, given, x):
    """The given point is enough to find k. So are both points, turned round."""
    both = facts({"ratio_model": {"task": "equation", "n": n, "given": given,
                                  "x": x}})
    return tuple(Mark((fact,)) for fact in sorted(both, key=str))


# A question about one amount from the recipe is asked in other words, such as
# butter for cakes. Two eggs for six is too small to mean anything.
IN_THE_RECIPE = tuple(matching((PEOPLE, part), (MORE_PEOPLE, part * BATCHES))
                      for part in RECIPE if part > 2)
FORMULA = "Find a formula for y in terms of x.\nThen find y when x = %d."

RATES = (
    Card("one_minute", LADDER, "Filling a tank",
         "How much water flows out in %d minutes?" % LATER,
         ("15 litres in 3 minutes",),
         marks=(matching(TAP, (LATER, TAP[1] // TAP[0] * LATER)),)),
    Card("scale_recipe", LADDER, "Pancakes",
         "How much of each do you need for %d people?" % MORE_PEOPLE,
         ("300 g flour, 2 eggs and 360 ml milk. How much",),
         marks=IN_THE_RECIPE),
    Card("runs_out", LADDER, "Pancakes",
         "How many people can you feed?\nWhat runs out first?",
         ("600 g flour, 5 eggs and 900 ml milk",),
         marks=(like("limiting", people=PEOPLE, amounts=RECIPE, have=CUPBOARD),)),
    Card("same_multiplier", LADDER, "Changing money",
         "How many euros will £%d buy?" % CHANGE, ("£15 is worth €18",),
         marks=(matching((POUNDS, EUROS), (CHANGE, CHANGE // POUNDS * EUROS)),)),
    Card("same_amount", LADDER, "Buying oats", "Which bag is better value?",
         ("300 g for £1.35 … 500 g for £2.05",),
         marks=(like("best_buy", options=[
             (grams, Fraction(pence, 100)) for grams, pence in OATS]),)),
    Card("complete_group", LADDER, "Six notebooks",
         "You need exactly six notebooks.\nWhich shop is cheaper, and by how much?",
         ("4 for the price of 3 … 20% off",),
         marks=(like("tickets", price=NOTEBOOK, people=WANTED, off=OFF),)),
    Card("map_to_ground", LADDER, "A coastal path",
         "How long is the real path in km?", ("scale of 1 : 40 000 … 5 cm",),
         marks=(like("map", scale=SCALE, map_cm=ON_MAP),)),
    Card("ground_to_map", LADDER, "A coastal path",
         "How long is it on the map in cm?", ("scale of 1 : 40 000 … 2.4 km",),
         marks=(like("map", scale=SCALE, map_cm=GROUND),)),
    Card("per_hour", LADDER, "A bike ride", "Find the average speed in km/h.",
         ("84 km in 3 hours.",), marks=(measured("speed", *RIDE),)),
    Card("whole_hour", LADDER, "Changing speed units",
         "What is this speed in km/h?", ("Convert 9 m/s", "Convert 32.4 km/h"),
         marks=(like("speed_units", value=PACE, direction="to_kmh"),)),
    Card("one_cube", LADDER, "A metal block", "Find the density in g/cm³.",
         ("mass of 42 g and a volume of 6 cm³",),
         marks=(measured("density", *BLOCK),)),
    Card("half_area", LADDER, "A block on a table",
         "Find the pressure on the table\nfor each position of the block.",
         ("weighs 96 N … 6 cm²",),
         marks=tuple(measured("pressure", WEIGHT, face) for face in FACES)),
    Card("double_flow", LADDER, "Filling a tank",
         "How long will it take to fill the tank now?",
         ("60 litre tank at 10 litres per minute", "60 litre tank at 20 litres"),
         marks=(like("inverse_rate", pair=(FLOW, MINUTES), new=2 * FLOW,
                     answer=MINUTES // 2),
                measured("flow", TANK, MINUTES), measured("flow", TANK, MINUTES // 2))),
    Card("starts_at_zero", LADDER, "Two tanks",
         "In which tank is the volume of water\ndirectly proportional to time?",
         ("(0, 10) and (6, 40)",),
         marks=(like("fixed_charge", fixed=START, rate=RISE),)),
    Card("two_taps", LADDER, "Two taps",
         "How long to fill the empty tank\nwith both taps running?",
         ("in 18 hours … in 9 hours", "in 9 hours … in 18 hours"),
         marks=(like("taps", times=TAPS),)),
)

PROPORTION = (
    Card("direct_rule", LADDER, "Proportion", FORMULA % TWICE,
         ("directly proportional to x. When x = 2, y = 14",),
         marks=ruled(1, POINT, TWICE)),
    Card("inverse_rule", LADDER, "Proportion", FORMULA % TWICE,
         ("inversely proportional to x. When x = 2, y = 14",),
         marks=ruled(-1, POINT, TWICE)),
    Card("square_rule", LADDER, "Proportion", FORMULA % TWICE,
         ("directly proportional to x². When x = 2, y = 14",),
         marks=ruled(2, POINT, TWICE)),
    Card("inverse_square", LADDER, "Proportion", FORMULA % TWICE,
         ("inversely proportional to x². When x = 2, y = 14",),
         marks=ruled(-2, POINT, TWICE)),
    Card("root_rule", LADDER, "Proportion", FORMULA % ROOT_TWICE,
         ("directly proportional to the square root of x. When x = 4, y = 14",),
         marks=ruled(Fraction(1, 2), ROOT_POINT, ROOT_TWICE)),
    Card("inverse_root", LADDER, "Proportion", FORMULA % ROOT_TWICE,
         ("inversely proportional to the square root of x. When x = 4, y = 14",),
         marks=ruled(Fraction(-1, 2), ROOT_POINT, ROOT_TWICE)),
    Card("whole_square", LADDER, "Find x",
         "Find x when y = %d.\nx is positive." % BACK_Y,
         ("When x = 3, y = 25. Find x when y = 9",),
         marks=ruled(-2, BACK, Fraction(5))),
    Card("quarter_more", LADDER, "Percentage change",
         "By what percentage does y increase?",
         ("proportional to x². x is increased by 25%",),
         marks=(like("effect", n=2, multiplier=Fraction(SIDE + 1, SIDE)),)),
)
