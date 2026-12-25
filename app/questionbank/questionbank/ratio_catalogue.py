"""Ratio, proportion and rates: skills and classified question forms.

Role: settings · Part of: questionbank/ratio · Pure

build(bank) adds the Ratio topic to an assembled catalogue. Each skill is
one teaching block from docs/RATIO_DESIGN.txt, in teaching order.

Forms connecting ratio with fractions already live in number_fractions.py
(number.ratio_fraction) and linear_catalogue.py (algebra.linear_model.ratio).
Ladders borrow those through connections rather than duplicating them.

Grades are draft estimates for teacher review (review_state 'draft').
GRADE_SOURCES records where each skill's estimates came from, gathered
2026-12-15. Every form is 'planned': a classification is not evidence of
a generator.
"""

from .catalogue import (
    BOTH, HIGHER, NON_CALC,
    TECHNIQUE, REASONING, PROBLEM, APPLIED, CONNECTED,
)


# ---- Settings (editable) ---------------------------------------------

# Curriculum area and topic shown by Atlas, Studio and the catalogue.
AREA = 'Ratio'
TOPIC = 'Ratio'

# Where each skill's draft grades came from. Replace a line with the
# teacher's judgement once its forms have been reviewed in use.
GRADE_SOURCES = {
    'ratio.notation':
        'Maths Genie grade 3 writing and simplifying ratio; Leaf Studio '
        'Foundation list grade 3.',
    'ratio.simplify':
        'Maths Genie grade 3 writing and simplifying ratio; units, '
        'decimals, fractions and 1:n estimated one to two grades higher.',
    'ratio.share':
        'Maths Genie grade 3 sharing in a ratio; ratio as a linear '
        'function (the pile k) grade 5.',
    'ratio.scaling':
        'Maths Genie grade 3 proportion (recipes), exchange rates, scale '
        'drawings and best buys.',
    'ratio.percentages':
        'Maths Genie grade 3 percentages and change, grade 4 compound '
        'interest, grade 5 reverse percentages.',
    'ratio.rates':
        'Maths Genie grade 5 speed and density, direct and inverse '
        'proportion; unit pricing from grade 3 best buys.',
    'ratio.change':
        'Oak National Foundation and Higher Year 10 lessons on combining '
        'and changing ratios; tiered GCSE resources place transfers, '
        'algebraic changes and mixtures at grades 6 to 9.',
    'ratio.proportion':
        'Maths Genie grade 5 lengths in similar shapes, grade 6 area and '
        'volume (Higher only), grade 7 proportion equations (Higher only).',
    'ratio.algebraic':
        'Teacher estimate in RATIO_DESIGN: equality of fractions around '
        'grade 8. Tiered GCSE resources place algebraic ratio at 6 to 9.',
    'ratio.exact':
        'Model estimate: standard form is Foundation content, surds and '
        'rationalising are Higher only. Needs teacher review.',
}


# ---- Building --------------------------------------------------------

def build(bank):
    """Add Ratio skills and forms to an assembled catalogue."""

    def skill(key, title, requires):
        return bank.skill('ratio.' + key, title, AREA, TOPIC, requires)

    def add(skill_id, rows, **defaults):
        """Add (key, title, spec, grades, marks[, options]) rows."""
        for row in rows:
            key, title, spec, grades, marks = row[:5]
            options = dict(defaults)
            if len(row) > 5:
                options.update(row[5])
            bank.form(skill_id, key, title, spec, grades, marks, **options)

    # ---- Understanding ratio ----

    notation = skill(
        'notation', 'Read, write and interpret ratios',
        ('number.multiply',),
    )
    add(notation, (
        ('counters', 'Write a ratio from a picture of counters',
            'R4', (1, 2), 1),
        ('order', 'Write a ratio in the order the question asks',
            'R4', (1, 2), 1),
        ('three_part', 'Write a three-part ratio',
            'R4', (2, 3), 1),
        ('description', 'Write a ratio from a worded description',
            ('R4', 'R5'), (2, 3), 1),
        ('equivalent_groups', 'See equivalent ratios in grouped counters',
            ('R4', 'R7'), (2, 3), 1),
        ('missing_value', 'Complete a pair of equivalent ratios',
            'R7', (2, 3), 1),
        ('error', 'Diagnose a ratio reading misconception',
            ('R4', 'R6'), (2, 4), 2, {'ao': REASONING}),
    ), render=('counters', 'maths'), model='ratio')

    # ---- Simplifying and manipulating ----

    simplify = skill(
        'simplify', 'Simplify and rewrite ratios',
        (notation, 'number.hcf'),
    )
    add(simplify, (
        ('integers', 'Simplify a two-part ratio',
            'R4', (2, 3), 1),
        ('highest_factor', 'Simplify fully in one step using the HCF',
            'R4', (3, 4), 1),
        ('three_part', 'Simplify a three-part ratio',
            'R4', (2, 4), 2),
        ('units', 'Simplify a ratio of quantities in different units',
            ('R4', 'N13'), (3, 4), 2,
            {'requires': 'number.unit_conversion'}),
        ('decimals', 'Simplify a ratio containing decimals',
            'R4', (3, 5), 2),
        ('fractions', 'Simplify a ratio containing fractions',
            ('R4', 'N11'), (4, 5), 2, {'requires': 'number.lcm'}),
        ('unit_form', 'Write a ratio in the form 1:n or n:1',
            'R4', (3, 5), 2),
        ('compare', 'Compare ratios using the form 1:n',
            ('R4', 'R7'), (4, 5), 2, {'ao': REASONING}),
        ('equivalent_check', 'Decide whether two ratios are equivalent',
            'R7', (2, 4), 2, {'ao': REASONING}),
        ('error', 'Diagnose a simplifying misconception',
            'R4', (2, 4), 2, {'ao': REASONING}),
    ), model='ratio')

    # ---- Equal-sized piles ----

    share = skill(
        'share', 'Share and recover quantities using equal-sized piles',
        (notation, 'number.divide'),
    )
    add(share, (
        ('total_drawn', 'Share a total using drawn equal piles',
            'R5', (2, 3), 2, {'render': ('equal_piles', 'maths')}),
        ('total', 'Share a total in a two-part ratio',
            'R5', (2, 3), 2),
        ('three_part', 'Share a total in a three-part ratio',
            'R5', (3, 4), 2),
        ('other_share', 'Find another share from one known share',
            'R5', (3, 4), 2),
        ('total_from_share', 'Find the total from one known share',
            'R5', (3, 4), 2),
        ('difference', 'Use the difference between two shares',
            'R5', (3, 5), 3),
        ('combined', 'Use the sum of selected shares',
            'R5', (4, 5), 3),
        ('fractional_pile', 'Share when one pile is not a whole number',
            'R5', (3, 5), 2),
        ('pile_k', 'Represent each share as a multiple of one pile k',
            ('R5', 'R8'), (4, 5), 2, {'requires': 'algebra.notation'}),
        ('error', 'Diagnose a sharing misconception',
            'R5', (3, 5), 2, {'ao': REASONING}),
    ), render=('ratio_bar', 'maths'), model=('ratio', 'piles'))

    # ---- Scaling as a general method ----

    scaling = skill(
        'scaling', 'Scale paired quantities by finding one',
        (notation, 'number.divide'),
    )
    add(scaling, (
        ('ratio_table', 'Complete a ratio table',
            'R7', (2, 3), 1),
        ('find_one', 'Find the value of one, then scale',
            ('R7', 'R10'), (2, 3), 2),
        ('direct', 'Scale directly by a convenient multiplier',
            'R7', (2, 4), 2),
        ('fractional_multiplier', 'Scale by a fractional multiplier',
            ('R7', 'N11'), (3, 5), 2),
        ('recipe', 'Scale a recipe',
            ('R7', 'R10'), (2, 3), 2),
        ('limiting', 'Find the limiting ingredient',
            'R10', (3, 5), 3, {'ao': APPLIED}),
        ('exchange', 'Convert money using an exchange rate',
            'R10', (2, 3), 2),
        ('best_buy', 'Compare value for money',
            ('R10', 'R11'), (3, 4), 3, {'ao': APPLIED}),
        ('offer', 'Compare value when there is a special offer',
            ('R10', 'R11'), (4, 5), 3, {'ao': APPLIED}),
        ('unit_conversion', 'Convert units by scaling',
            ('R1', 'N13'), (2, 3), 1,
            {'requires': 'number.unit_conversion'}),
        ('map_scale', 'Use a map scale',
            'R2', (2, 4), 2),
        ('not_proportional', 'Decide when scaling does not apply',
            'R10', (3, 5), 2, {'ao': REASONING}),
    ), render=('ratio_table', 'maths'), model=('ratio', 'scaling'))

    # ---- Percentages through ratio ----

    percentages = skill(
        'percentages', 'Reason about percentages as scaling',
        (scaling, 'number.percent_amount'),
    )
    add(percentages, (
        ('of_amount', 'Find a percentage of an amount with a ratio table',
            'R9', (2, 3), 2),
        ('multiplier', 'Increase or decrease using a multiplier',
            'R9', (3, 4), 2),
        ('change', 'Find a percentage change',
            'R9', (3, 4), 2),
        ('shares', 'Express ratio shares as percentages',
            ('R9', 'R5'), (3, 4), 2),
        ('reverse', 'Find an original amount before a percentage change',
            'R9', (4, 5), 3),
        ('repeated', 'Apply a repeated percentage change',
            'R16', (4, 6), 3),
        ('error', 'Diagnose a percentage reasoning misconception',
            'R9', (4, 5), 2, {'ao': REASONING}),
    ), render=('ratio_table', 'maths'), model=('ratio', 'percentage'))

    # ---- Rates and real-world mathematics ----

    rates = skill(
        'rates', 'Use rates and compound measures',
        (scaling, 'number.compound_units'),
    )
    add(rates, (
        ('unit_price', 'Find and compare unit prices',
            'R11', (3, 4), 2),
        ('speed', 'Use speed, distance and time',
            'R11', (4, 5), 2),
        ('speed_units', 'Convert units of speed',
            ('R11', 'N13'), (4, 6), 2),
        ('density', 'Use density, mass and volume',
            'R11', (4, 5), 2),
        ('pressure', 'Use pressure, force and area',
            'R11', (4, 5), 2),
        ('rate_of_work', 'Use a rate of work or flow',
            ('R10', 'R11'), (3, 5), 3),
        ('inverse', 'Use inverse proportion for workers and time',
            ('R10', 'R13'), (4, 6), 3),
        ('direct_graph', 'Interpret a direct proportion graph',
            ('R10', 'R14'), (4, 5), 2),
        ('layered', 'Combine a rate with a number of machines and a time',
            ('R10', 'R11'), (5, 6), 3),
        ('together', 'Find the time taken when two work together',
            ('R10', 'R11'), (6, 7), 4, {'tier': HIGHER}),
        ('two_units', 'Convert a compound measure when both units change',
            ('R11', 'N13'), (5, 7), 3),
    ), ao=APPLIED, model=('ratio', 'rate'))

    # ---- Combining and changing ratios ----

    change = skill(
        'change', 'Combine and change ratios',
        (share, simplify, 'number.lcm'),
    )
    add(change, (
        ('combine_equal', 'Combine two ratios whose shared parts match',
            'R5', (3, 5), 2),
        ('combine_scale', 'Combine two ratios by scaling the shared part',
            'R5', (4, 6), 3),
        ('add_known', 'Find the new ratio after adding to one quantity',
            'R5', (4, 5), 2),
        ('original_from_change',
            'Find original quantities after a ratio changes',
            ('R5', 'A21'), (6, 7), 4,
            {'tier': HIGHER, 'requires': 'algebra.linear_balance'}),
        ('invariant_part',
            'Use a quantity that stays the same across two ratios',
            'R5', (5, 7), 3, {'tier': HIGHER}),
        ('invariant_total',
            'Use a total that stays the same across two ratios',
            'R5', (6, 7), 3, {'tier': HIGHER}),
        ('transfer_amount',
            'Find quantities after an amount moves between groups',
            ('R5', 'A21'), (6, 8), 4,
            {'tier': HIGHER, 'requires': 'algebra.linear_balance'}),
        ('successive', 'Follow several changes to a ratio',
            ('R5', 'A21'), (7, 8), 4,
            {'tier': HIGHER, 'requires': 'algebra.linear_balance'}),
        ('mixtures', 'Combine two mixtures with different ratios',
            'R5', (6, 8), 4, {'tier': HIGHER}),
        ('from_totals', 'Build a ratio from a total and a relationship',
            'R5', (5, 6), 3, {'tier': HIGHER}),
        ('hidden_groups', 'See what a ratio counts and what it does not',
            'R5', (6, 7), 4, {'tier': HIGHER}),
        ('whole_people', 'Use a ratio to fix a whole number of people',
            'R5', (7, 8), 5, {'tier': HIGHER}),
        ('scaled_letters', 'Find a : b : c when the letters are multiplied',
            ('R5', 'A21'), (7, 9), 4, {'tier': HIGHER}),
        ('error', 'Diagnose a combining or changing misconception',
            'R5', (4, 6), 2, {'ao': REASONING}),
    ), ao=PROBLEM, render=('before_after', 'ratio_bar'),
        model=('ratio', 'piles'))

    # ---- Higher proportional reasoning ----

    proportion = skill(
        'proportion', 'Model direct and inverse proportion',
        (scaling, 'algebra.formula'),
    )
    add(proportion, (
        ('similar_length', 'Use a length scale factor for similar shapes',
            'R12', (4, 5), 2, {'tier': BOTH}),
        ('graph_shape', 'Recognise direct and inverse proportion graphs',
            ('R10', 'R13'), (5, 6), 1, {'tier': BOTH}),
        ('direct_equation', 'Form and use y = kx',
            ('R10', 'R13'), (6, 7), 3),
        ('inverse_equation', 'Form and use y = k/x',
            ('R10', 'R13'), (6, 7), 3),
        ('direct_power', 'Use direct proportion with a power or root',
            ('R10', 'R13'), (7, 8), 4,
            {'requires': ('number.powers', 'number.roots')}),
        ('inverse_power', 'Use inverse proportion with a power or root',
            ('R10', 'R13'), (7, 8), 4,
            {'requires': ('number.powers', 'number.roots')}),
        ('scaled_change',
            'Find the effect of scaling one proportional quantity',
            ('R10', 'R13'), (7, 8), 3, {'ao': REASONING}),
        ('back_to_x', 'Find the input of a proportion with a power or root',
            ('R10', 'R13'), (7, 8), 4,
            {'requires': ('number.powers', 'number.roots')}),
        ('similar_area_volume', 'Use area and volume scale factors',
            'R12', (6, 8), 4, {'requires': 'number.roots'}),
    ), tier=HIGHER, ao=APPLIED, model=('ratio', 'proportion'))

    # ---- Algebraic ratio ----

    algebraic = skill(
        'algebraic', 'Reason with algebraic ratios',
        (share, 'algebra.linear_balance'),
    )
    add(algebraic, (
        ('in_terms_of',
            'Express one variable in terms of another from a ratio',
            ('R8', 'A17'), (6, 7), 2),
        ('fraction_form', 'Move between x:y, x/y and an equation',
            ('R6', 'R8'), (7, 8), 3),
        ('linear_parts', 'Solve when ratio parts are linear expressions',
            ('R5', 'A17'), (6, 8), 3),
        ('construct', 'Construct a new ratio from given relationships',
            ('R8', 'A17'), (7, 8), 3),
        ('evaluate_fraction', 'Evaluate an algebraic fraction using a ratio',
            ('R8', 'A17'), (7, 8), 3,
            {'requires': 'algebra.algebraic_fraction'}),
        ('hidden_ratio', 'Recover a ratio from an equation',
            ('R8', 'A17'), (8, 9), 3),
        ('nonlinear', 'Find a ratio from a nonlinear relationship',
            ('R8', 'A17'), (8, 9), 4,
            {'requires': ('number.powers', 'number.roots')}),
        ('all_solutions', 'Find every solution meeting ratio conditions',
            ('R5', 'A17'), (8, 9), 4, {'ao': PROBLEM}),
        ('proof', 'Prove a result about ratios',
            ('R8', 'A17'), (8, 9), 4, {'ao': REASONING}),
    ), tier=HIGHER, ao=CONNECTED, model=('ratio', 'linear'))

    # ---- Standard form and surd connections ----

    exact = skill(
        'exact', 'Simplify ratios of exact, very large or very small values',
        (simplify,),
    )
    add(exact, (
        ('standard_form', 'Simplify a ratio of numbers in standard form',
            ('R4', 'N9'), (5, 6), 2,
            {'tier': BOTH, 'requires': 'number.standard_calculation'}),
        ('standard_negative', 'Simplify a ratio with negative powers of ten',
            ('R4', 'N9'), (5, 7), 2,
            {'tier': BOTH, 'requires': 'number.standard_calculation'}),
        ('surd_common', 'Simplify a ratio of surds sharing a factor',
            ('R4', 'N8'), (6, 7), 2, {'requires': 'number.surds'}),
        ('surd_simplify', 'Simplify surds before simplifying a ratio',
            ('R4', 'N8'), (7, 8), 3, {'requires': 'number.surds'}),
        ('surd_unit_form', 'Write a surd ratio in the form n:1',
            ('R4', 'N8'), (8, 9), 3, {'requires': 'number.rationalise'}),
    ), tier=HIGHER, calc=NON_CALC, ao=TECHNIQUE, model=('ratio', 'exact'))

    return bank