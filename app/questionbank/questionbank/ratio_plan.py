"""The Ratio teaching progression, built block by block.

Role: settings, contracts · Part of: questionbank/ratio · Pure

Each stage places four catalogue forms. Blocks join PARTS as their
generators are written; docs/RATIO_DESIGN.txt holds the full proposal.

Local codes expand to catalogue identifiers: "notation.order" becomes
ratio.notation.order and "fraction.part_whole" becomes the borrowed
number.ratio_fraction.part_whole.
"""

from .connections import Placement


# ---- Teaching settings (editable) ------------------------------------

TOPIC = "Ratio"
KEY = "ratio.full"
VERSION = 1

SKILLS = {
    "notation": "ratio.notation",
    "simplify": "ratio.simplify",
    "share": "ratio.share",
    "scaling": "ratio.scaling",
    "percent": "ratio.percentages",
    "rates": "ratio.rates",
    "change": "ratio.change",
    "proportion": "ratio.proportion",
    "algebraic": "ratio.algebraic",
    "exact": "ratio.exact",
    "fraction": "number.ratio_fraction",
}

# Fraction forms this ladder borrows through the ratio.fractions connection.
BORROWED = (
    "number.ratio_fraction.part_whole",
    "number.ratio_fraction.part_part",
    "number.ratio_fraction.from_fraction",
)

PLACEMENTS = tuple(
    Placement("ratio.fractions", form, TOPIC) for form in BORROWED
)


# ---- Understanding ratio (agreed 15 December 2026) -------------------

UNDERSTANDING = (
    (
        "Reading a ratio from counters",
        "notation.counters notation.counters notation.counters "
        "notation.counters",
    ),
    (
        "Order matters",
        "notation.order notation.order notation.order notation.error",
    ),
    (
        "Three-part ratios",
        "notation.three_part notation.three_part notation.three_part "
        "notation.three_part",
    ),
    (
        "Part-to-part and part-to-whole",
        "fraction.part_whole fraction.part_part fraction.part_whole "
        "fraction.from_fraction",
    ),
    (
        "Ratios from descriptions",
        "notation.description notation.description notation.description "
        "notation.description",
    ),
    (
        "One group makes the whole",
        "notation.equivalent_groups notation.equivalent_groups "
        "notation.equivalent_groups notation.equivalent_groups",
    ),
    (
        "Taking the whole apart into equal groups",
        "notation.equivalent_groups notation.equivalent_groups "
        "notation.equivalent_groups notation.equivalent_groups",
    ),
    (
        "Missing values in equivalent ratios",
        "notation.missing_value notation.missing_value "
        "notation.missing_value notation.missing_value",
    ),
    (
        "Mixed practice and find the mistake",
        "notation.order notation.missing_value fraction.part_whole "
        "notation.error",
    ),
)


# ---- Simplifying and manipulating ------------------------------------

SIMPLIFYING = (
    (
        "Simplifying with equal groups",
        "simplify.integers simplify.integers simplify.integers "
        "simplify.integers",
    ),
    (
        "Simplifying fully",
        "simplify.integers simplify.highest_factor simplify.highest_factor "
        "simplify.error",
    ),
    (
        "Simplifying three-part ratios",
        "simplify.three_part simplify.three_part simplify.three_part "
        "simplify.three_part",
    ),
    (
        "Ratios with units",
        "simplify.units simplify.units simplify.units simplify.units",
    ),
    (
        "Decimals and fractions in ratios",
        "simplify.decimals simplify.decimals simplify.fractions "
        "simplify.fractions",
    ),
    (
        "The form 1 : n",
        "simplify.unit_form simplify.unit_form simplify.unit_form "
        "simplify.unit_form",
    ),
    (
        "Equivalent or not?",
        "simplify.equivalent_check simplify.equivalent_check "
        "simplify.compare simplify.compare",
    ),
    (
        "Mixed simplifying and find the mistake",
        "simplify.units simplify.unit_form simplify.three_part "
        "simplify.error",
    ),
)


# ---- Equal-sized piles -----------------------------------------------

SHARING = (
    (
        "Sharing with drawn piles",
        "share.total_drawn share.total_drawn share.total_drawn "
        "share.total_drawn",
    ),
    (
        "Sharing a total",
        "share.total share.total share.total share.total",
    ),
    (
        "Three-part sharing",
        "share.three_part share.three_part share.three_part "
        "share.three_part",
    ),
    (
        "One share known: find another",
        "share.other_share share.other_share share.other_share "
        "share.other_share",
    ),
    (
        "One share known: find the total",
        "share.total_from_share share.total_from_share "
        "share.total_from_share share.total_from_share",
    ),
    (
        "Using the difference",
        "share.difference share.difference share.difference "
        "share.difference",
    ),
    (
        "Using combined shares",
        "share.combined share.combined share.combined share.combined",
    ),
    (
        "Piles that are not whole numbers",
        "share.fractional_pile share.fractional_pile "
        "share.fractional_pile share.fractional_pile",
    ),
    (
        "Naming one pile k",
        "share.pile_k share.pile_k share.pile_k share.pile_k",
    ),
    (
        "Mixed sharing and find the mistake",
        "share.total share.difference share.other_share share.error",
    ),
)


# ---- Scaling as a general method -------------------------------------

SCALING = (
    (
        "Ratio tables",
        "scaling.ratio_table scaling.ratio_table scaling.ratio_table "
        "scaling.ratio_table",
    ),
    (
        "Finding one",
        "scaling.find_one scaling.find_one scaling.find_one "
        "scaling.find_one",
    ),
    (
        "Scaling directly",
        "scaling.direct scaling.direct scaling.direct scaling.direct",
    ),
    (
        "Fractional multipliers",
        "scaling.fractional_multiplier scaling.fractional_multiplier "
        "scaling.fractional_multiplier scaling.fractional_multiplier",
    ),
    (
        "Recipes and limiting ingredients",
        "scaling.recipe scaling.recipe scaling.recipe scaling.limiting",
    ),
    (
        "Exchange rates",
        "scaling.exchange scaling.exchange scaling.exchange "
        "scaling.exchange",
    ),
    (
        "Best buys",
        "scaling.best_buy scaling.best_buy scaling.best_buy "
        "scaling.best_buy",
    ),
    (
        "Conversions and map scales",
        "scaling.unit_conversion scaling.unit_conversion "
        "scaling.map_scale scaling.map_scale",
    ),
    (
        "Does scaling apply?",
        "scaling.not_proportional scaling.not_proportional "
        "scaling.not_proportional scaling.not_proportional",
    ),
    (
        "Mixed scaling and find the mistake",
        "scaling.find_one scaling.exchange scaling.best_buy "
        "scaling.not_proportional",
    ),
)


# ---- Percentages through ratio ---------------------------------------

PERCENTAGES = (
    (
        "Percentages with a ratio table",
        "percent.of_amount percent.of_amount percent.of_amount "
        "percent.of_amount",
    ),
    (
        "Multipliers",
        "percent.multiplier percent.multiplier percent.multiplier "
        "percent.multiplier",
    ),
    (
        "Percentage change",
        "percent.change percent.change percent.change percent.change",
    ),
    (
        "Shares as percentages",
        "percent.shares percent.shares percent.shares percent.shares",
    ),
    (
        "Reverse percentages",
        "percent.reverse percent.reverse percent.reverse percent.reverse",
    ),
    (
        "Repeated percentage change",
        "percent.repeated percent.repeated percent.repeated "
        "percent.repeated",
    ),
    (
        "Mixed percentages and find the mistake",
        "percent.of_amount percent.change percent.reverse percent.error",
    ),
)


# ---- Rates and real-world mathematics --------------------------------

RATES = (
    (
        "Unit prices",
        "rates.unit_price rates.unit_price rates.unit_price "
        "rates.unit_price",
    ),
    (
        "Speed, distance and time",
        "rates.speed rates.speed rates.speed rates.speed",
    ),
    (
        "Minutes, hours and units of speed",
        "rates.speed rates.speed rates.speed_units rates.speed_units",
    ),
    (
        "Density",
        "rates.density rates.density rates.density rates.density",
    ),
    (
        "Pressure",
        "rates.pressure rates.pressure rates.pressure rates.pressure",
    ),
    (
        "Rates of work and flow",
        "rates.rate_of_work rates.rate_of_work rates.rate_of_work "
        "rates.rate_of_work",
    ),
    (
        "Inverse proportion",
        "rates.inverse rates.inverse rates.inverse rates.inverse",
    ),
    (
        "Direct proportion graphs",
        "rates.direct_graph rates.direct_graph rates.direct_graph "
        "rates.direct_graph",
    ),
    (
        "Mixed rates and find the mistake",
        "rates.speed rates.density rates.inverse rates.speed",
    ),
)


# ---- Combining and changing ratios -----------------------------------
# Foundation ends after stage 55; stages 56-60 are Higher.

CHANGING = (
    (
        "Combining with a shared part",
        "change.combine_equal change.combine_equal change.combine_equal "
        "change.combine_equal",
    ),
    (
        "Combining by scaling the shared part",
        "change.combine_scale change.combine_scale change.combine_scale "
        "change.combine_scale",
    ),
    (
        "Adding to or removing from one quantity",
        "change.add_known change.add_known change.add_known "
        "change.add_known",
    ),
    (
        "Higher - Changes that need equations",
        "change.original_from_change change.original_from_change "
        "change.original_from_change change.original_from_change",
    ),
    (
        "Higher - Quantities that stay the same",
        "change.invariant_part change.invariant_part "
        "change.invariant_total change.invariant_total",
    ),
    (
        "Higher - Transfers between groups",
        "change.transfer_amount change.transfer_amount "
        "change.transfer_amount change.transfer_amount",
    ),
    (
        "Higher - Several changes and mixtures",
        "change.successive change.successive change.mixtures "
        "change.mixtures",
    ),
    (
        "Higher - Mixed changing and find the mistake",
        "change.combine_scale change.add_known change.original_from_change "
        "change.error",
    ),
)


# ---- Higher proportional reasoning -----------------------------------

PROPORTION = (
    (
        "Higher - Similar shapes and lengths",
        "proportion.similar_length proportion.similar_length "
        "proportion.similar_length proportion.similar_length",
    ),
    (
        "Higher - Recognising direct and inverse proportion",
        "proportion.graph_shape proportion.graph_shape "
        "proportion.graph_shape proportion.graph_shape",
    ),
    (
        "Higher - y = kx and y = k/x",
        "proportion.direct_equation proportion.direct_equation "
        "proportion.inverse_equation proportion.inverse_equation",
    ),
    (
        "Higher - Proportion with powers and roots",
        "proportion.direct_power proportion.direct_power "
        "proportion.inverse_power proportion.inverse_power",
    ),
    (
        "Higher - The effect of a change",
        "proportion.scaled_change proportion.scaled_change "
        "proportion.scaled_change proportion.scaled_change",
    ),
    (
        "Higher - Similar areas and volumes",
        "proportion.similar_area_volume proportion.similar_area_volume "
        "proportion.similar_area_volume proportion.similar_area_volume",
    ),
)


# ---- Algebraic ratio ---------------------------------------------------

ALGEBRAIC = (
    (
        "Higher - Ratio, fraction and equation",
        "algebraic.fraction_form algebraic.fraction_form "
        "algebraic.fraction_form algebraic.fraction_form",
    ),
    (
        "Higher - One variable in terms of another",
        "algebraic.in_terms_of algebraic.in_terms_of "
        "algebraic.in_terms_of algebraic.in_terms_of",
    ),
    (
        "Higher - Ratios with linear expressions",
        "algebraic.linear_parts algebraic.linear_parts "
        "algebraic.linear_parts algebraic.linear_parts",
    ),
    (
        "Higher - Constructing new ratios",
        "algebraic.construct algebraic.construct "
        "algebraic.construct algebraic.construct",
    ),
    (
        "Higher - Evaluating algebraic fractions",
        "algebraic.evaluate_fraction algebraic.evaluate_fraction "
        "algebraic.evaluate_fraction algebraic.evaluate_fraction",
    ),
    (
        "Higher - Recovering a hidden ratio",
        "algebraic.hidden_ratio algebraic.hidden_ratio "
        "algebraic.hidden_ratio algebraic.hidden_ratio",
    ),
    (
        "Higher - Powers and nonlinear ratios",
        "algebraic.nonlinear algebraic.nonlinear "
        "algebraic.nonlinear algebraic.nonlinear",
    ),
    (
        "Higher - Every solution and proof",
        "algebraic.all_solutions algebraic.all_solutions "
        "algebraic.proof algebraic.proof",
    ),
)


# ---- Standard form and surd connections ------------------------------

EXACT = (
    (
        "Higher - Standard form ratios",
        "exact.standard_form exact.standard_form "
        "exact.standard_negative exact.standard_negative",
    ),
    (
        "Higher - Surd ratios",
        "exact.surd_common exact.surd_simplify "
        "exact.surd_simplify exact.surd_unit_form",
    ),
)


# ---- Mixed reviews -----------------------------------------------------
#
# Review questions are generated fresh by the original stage builders,
# chosen as (block, stage within block, position). The plan reads each
# pick's form code from the block it comes from.

REVIEW_BLOCKS = {
    "understanding": UNDERSTANDING,
    "simplifying": SIMPLIFYING,
    "sharing": SHARING,
    "scaling": SCALING,
    "percentages": PERCENTAGES,
    "rates": RATES,
    "changing": CHANGING,
    "proportion": PROPORTION,
    "algebraic": ALGEBRAIC,
    "exact": EXACT,
}

FOUNDATION_PICKS = (
    (("sharing", 3, 1), ("scaling", 7, 1), ("percentages", 5, 1),
     ("rates", 2, 1)),
    (("simplifying", 4, 1), ("scaling", 6, 4), ("percentages", 3, 1),
     ("changing", 2, 1)),
)

HIGHER_PICKS = (
    (("changing", 4, 2), ("proportion", 3, 1), ("proportion", 6, 1),
     ("algebraic", 3, 1)),
    (("percentages", 6, 1), ("proportion", 4, 3), ("algebraic", 6, 3),
     ("exact", 2, 2)),
)


def code_at(block, stage, position):
    return REVIEW_BLOCKS[block][stage - 1][1].split()[position - 1]


def review(title, picks):
    return (title, " ".join(code_at(*pick) for pick in picks))


FOUNDATION_REVIEW = (
    review("Foundation review - choose the method", FOUNDATION_PICKS[0]),
    review("Foundation review - mixed problems", FOUNDATION_PICKS[1]),
)

HIGHER_REVIEW = (
    review("Higher - Review: choose the method", HIGHER_PICKS[0]),
    review("Higher - Review: mixed problems", HIGHER_PICKS[1]),
)

# The Foundation boundary falls inside Combining and changing ratios.
CHANGING_FOUNDATION = CHANGING[:3]
CHANGING_HIGHER = CHANGING[3:]


def stage_number(row):
    """Global stage number of a plan row; blocks never hard-code it."""
    for number, candidate in enumerate(STAGES, 1):
        if candidate is row or candidate == row:
            return number
    raise ValueError("Stage not in the Ratio plan: " + row[0])


PARTS = (
    ("Understanding ratio", UNDERSTANDING),
    ("Simplifying and manipulating", SIMPLIFYING),
    ("Equal-sized piles", SHARING),
    ("Scaling as a general method", SCALING),
    ("Percentages through ratio", PERCENTAGES),
    ("Rates and real-world mathematics", RATES),
    ("Combining and changing ratios", CHANGING_FOUNDATION),
    ("Foundation review", FOUNDATION_REVIEW),
    ("Combining and changing ratios (Higher)", CHANGING_HIGHER),
    ("Higher proportional reasoning", PROPORTION),
    ("Algebraic ratio", ALGEBRAIC),
    ("Standard form and surd connections", EXACT),
    ("Higher review", HIGHER_REVIEW),
)

STAGES = tuple(stage for _, group in PARTS for stage in group)


# ---- Curriculum contracts --------------------------------------------

def form_id(short):
    """Expand a local teaching reference to its catalogue identifier."""
    skill, form = short.split(".")
    return SKILLS[skill] + "." + form


def stages():
    """Yield stage title and four planned catalogue identifiers."""
    for title, codes in STAGES:
        yield title, tuple(form_id(code) for code in codes.split())


def expected_form(stage, position):
    """Return a planned form using one-based teaching positions."""
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Ratio teaching stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Ratio teaching position")

    codes = STAGES[stage - 1][1].split()
    return form_id(codes[position - 1])