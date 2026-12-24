"""Assemble the GCSE Number catalogue.

Role: run · Part of: questionbank/number · Pure

One entry point for all Number topics. Pass a shared catalogue when
assembling a complete multi-strand curriculum.
"""
from . import number_core, number_fractions, number_advanced


def build(bank=None):
    bank = number_core.build(bank)
    number_fractions.build(bank)
    number_advanced.build(bank)
    return bank