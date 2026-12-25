"""Facts cards: what a student should be able to recall for each ladder.

Role: content · Part of: questionbank/facts · Pure

    CARDS["circle.theorems"]   the card for one ladder

The words and mathematics live in the topic files here and the drawings in
figures.py. Worksheet Studio's facts_paper.py prints them. How to write a
card: docs/FACTS_CARDS.txt.
"""

from . import algebra, circles, geometry, number, parts, probability
from . import quadratics
from . import statistics
from .cards import facts_of

CARDS = {item.key: item
         for module in (number, algebra, quadratics, geometry, circles,
                        probability, statistics, parts)
         for item in module.CARDS}