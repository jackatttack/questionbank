"""Assemble the developing GCSE curriculum.

Role: run · Part of: questionbank/curriculum · Pure

The pilot catalogue remains a separate contract test fixture.
"""
from . import number, algebra_core, linear_catalogue


def build():
    bank = number.build()
    from . import ladders
    algebra_core.build(bank)
    linear_catalogue.build(bank)
    from . import perimeter_catalogue
    perimeter_catalogue.build(bank)
    from . import ratio_catalogue
    ratio_catalogue.build(bank)
    from . import factorising_connected
    factorising_connected.extend(bank)
    from . import trig_catalogue
    trig_catalogue.build(bank)
    from . import straight_lines_catalogue
    straight_lines_catalogue.build(bank)
    from . import indices_catalogue
    indices_catalogue.build(bank)
    from . import bearings_catalogue
    bearings_catalogue.build(bank)
    from . import pythagoras_catalogue
    pythagoras_catalogue.build(bank)
    from . import angles_catalogue
    angles_catalogue.build(bank)
    from . import averages_catalogue
    averages_catalogue.build(bank)
    from . import factors_catalogue
    factors_catalogue.build(bank)
    from . import quadratics_catalogue
    quadratics_catalogue.build(bank)
    from . import circle_theorems_catalogue
    circle_theorems_catalogue.build(bank)
    from . import simultaneous_catalogue
    simultaneous_catalogue.build(bank)
    from . import probability_catalogue
    probability_catalogue.build(bank)
    from . import probability_trees
    probability_trees.register(bank)
    from . import standard_form_catalogue
    standard_form_catalogue.build(bank)
    from . import percentages_catalogue
    percentages_catalogue.build(bank)
    from . import sequences_catalogue
    sequences_catalogue.build(bank)
    from . import inequalities_catalogue
    inequalities_catalogue.build(bank)
    from . import displays_catalogue
    displays_catalogue.build(bank)
    from . import tables_catalogue
    tables_catalogue.build(bank)
    from . import pie_catalogue
    pie_catalogue.build(bank)
    from . import sampling_catalogue
    sampling_catalogue.build(bank)
    from . import scatter_catalogue
    scatter_catalogue.build(bank)
    from . import histogram_catalogue
    histogram_catalogue.build(bank)
    from . import cumulative_catalogue
    cumulative_catalogue.build(bank)
    from . import box_catalogue
    box_catalogue.build(bank)
    from . import similarity_catalogue
    similarity_catalogue.build(bank)
    from . import moves_catalogue
    moves_catalogue.build(bank)
    from . import turn_catalogue
    turn_catalogue.build(bank)
    from . import scale_catalogue
    scale_catalogue.build(bank)
    from . import combine_catalogue
    combine_catalogue.build(bank)
    from . import vector_catalogue
    vector_catalogue.build(bank)
    from . import trig_connected_catalogue
    trig_connected_catalogue.build(bank)
    from . import trig_cosine_catalogue
    trig_cosine_catalogue.build(bank)
    from . import trig_sine_catalogue
    trig_sine_catalogue.build(bank)
    from . import circle_area_catalogue
    circle_area_catalogue.build(bank)
    from . import mixed_catalogue
    mixed_catalogue.build(bank)
    from . import trig_area_catalogue
    trig_area_catalogue.build(bank)
    from . import exact_trig_catalogue
    exact_trig_catalogue.build(bank)
    return ladders.extend(bank)