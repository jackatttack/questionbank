"""Teaching cards in deck order. Multiple cards can accompany one ladder.

Role: contracts · Part of: questionbank/teaching_cards · Pure

Card keys are independent of ladder versions and saved review positions.
Only authored examples are registered. Empty selection means the whole deck.
"""
from .algebra_cards import ALGEBRA_CORE, NTH_FORMS, PARALLEL_FORMS
from .angle_cards import ANGLES
from .circle_cards import CIRCLES
from .fraction_cards import FRACTIONS
from .geometry_cards import (
    ARC_BACK,
    CENTRE_ANGLE,
    CENTRE_FORMS,
    CUBOID,
    EXACT_LENGTH,
    GEOMETRY_CORE,
    INSIDE,
    ISOSCELES,
    METRES,
    MISSING_SIDE,
    PARTS,
    POLYGON,
    REGULAR,
    RIM_ANGLE,
    SCALE,
    SECTOR,
    SECTOR_ARC,
    SECTOR_AREA,
    SEGMENT,
    SQUARES,
    TWO_POINTS,
    VOLUME_EDGES,
    interior_sum,
    pi_times,
)
from .number_cards import NUMBER_CORE, interest_blocks
from .perimeter_cards import PERIMETER
from .power_cards import POWERS
from .probability_cards import (
    BAG,
    COIN_TESTS,
    COUNTERS,
    GAMES,
    PAIR,
    PICK,
    PROBABILITY,
    SPINS,
    TOSSES,
    TREE,
)
from .proportion_cards import PROPORTION, RATES
from .quadratic_cards import QUADRATICS
from .ratio_cards import RATIO
from .similar_cards import SIMILAR
from .statistics_cards import BOOK_CLUB, RACE_DAY, SPORTS_DAY
from .teaching_card import Card, Mark
from .transform_cards import TRANSFORMATIONS
from .trig_cards import TRIGONOMETRY
from .vector_cards import VECTORS


NUMBER = NUMBER_CORE + POWERS + FRACTIONS
GEOMETRY = GEOMETRY_CORE + ANGLES + CIRCLES + SIMILAR + PERIMETER + VECTORS
ALGEBRA = ALGEBRA_CORE + QUADRATICS
STATISTICS = RACE_DAY + SPORTS_DAY + BOOK_CLUB

CARDS = (NUMBER + GEOMETRY + ALGEBRA + PROBABILITY + STATISTICS + TRIGONOMETRY
         + RATIO + RATES + PROPORTION + TRANSFORMATIONS)
GROUPS = {"number": NUMBER, "geometry": GEOMETRY, "algebra": ALGEBRA,
          "probability": PROBABILITY, "statistics": STATISTICS,
          "trigonometry": TRIGONOMETRY, "ratio": RATIO,
          "rates": RATES, "proportion": RATES + PROPORTION,
          "transformations": TRANSFORMATIONS,
          "race": RACE_DAY, "sports": SPORTS_DAY, "books": BOOK_CLUB,
          "all": CARDS}
BY_KEY = {card.key: card for card in CARDS}


def faces(key):
    """The pages of a card, in order. A second method has a page too."""
    card = BY_KEY.get(key)
    return ("front", "back") + (("second",) if card and card.ways > 1 else ())


def for_ladder(key):
    return tuple(card for card in CARDS if card.ladder == key)


def select(keys=()):
    """Accept card keys or ladder keys. Preserve deck order without repeats."""
    wanted = set(keys)
    for group, members in GROUPS.items():
        if group in wanted:
            wanted.remove(group)
            wanted.update(c.key for c in members)
    unknown = wanted - {c.key for c in CARDS} - {c.ladder for c in CARDS}
    if unknown:
        raise ValueError("Unknown teaching card or ladder: " + ", ".join(sorted(unknown)))
    return tuple(c for c in CARDS if not wanted or c.key in wanted or c.ladder in wanted)