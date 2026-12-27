"""What a teaching card is made of. The cards themselves are in
teaching_cards.py, and in statistics_cards.py for the Statistics ladders.

Role: contracts · Part of: questionbank/teaching_cards · Pure
"""
from typing import NamedTuple


class Mark(NamedTuple):
    """A question that would repeat a card: it gives all these facts, and it
    is one of these kinds. No kinds means any. The facts are the ones that
    diagram_givens.givens reads from the words and the diagram."""
    facts: tuple
    forms: tuple = ()


class Card(NamedTuple):
    key: str         # Stable selector and Studio drawing key
    ladder: str      # Exact current ladder key
    title: str       # Topic only, no hint about the method
    question: str    # Front prompt. A newline separates two short lines.
    shows: tuple = ()  # What it works out, in the words of its ladder's
                       # questions. teaching_plans.clashes looks for them.
                       # "30% off … £84" is both, with anything between.
    ways: int = 1      # 2 when a second method follows on a page of its own
    marks: tuple = ()  # the same, for givens that are only on a diagram
    near: tuple = ()   # its numbers, to report when another question has them
    recall: str = ""   # why it may repeat its ladder. Only for facts that
                       # have no other example, and never to excuse a clash
    backwards: tuple = ()  # (form, why): a kind that gives this answer and
                       # asks for the question. Never allowed in Set A. It is
                       # counted on its own, and check prints it
    answered: tuple = ()   # ((forms), why): kinds that may use the same data
                       # because their stage is over when the card comes. The
                       # checks fail if one is ever asked after it
