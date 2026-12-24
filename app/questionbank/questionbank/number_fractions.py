"""Fractions, decimal equivalence, ratio connections and percentages.

Role: settings · Part of: questionbank/number · Pure

Question forms remain draft curriculum plans until independently built,
tested and reviewed. Shared identifiers refer to number_core skills.
"""
from .catalogue import (
    HIGHER, NON_CALC, CALC, REASONING, MIXED,
    APPLIED, CONNECTED, PROBLEM,
)


def build(bank):
    add = bank.form

    def skill(key, title, topic, requires=()):
        return bank.skill('number.' + key, title, 'Number', topic, requires)

    divide = 'number.divide'
    multiply = 'number.multiply'
    order = 'number.order'
    hcf = 'number.hcf'
    lcm = 'number.lcm'
    signed = 'number.signed'
    priority = 'number.priority'

    # ---- 09 Fractions -------------------------------------------------

    topic = 'Fractions'

    meaning = skill('fraction_meaning', 'Interpret fractions', topic)
    equivalent = skill('fraction_equivalent', 'Find equivalent fractions',
                       topic, meaning)
    simplify = skill('fraction_simplify', 'Simplify fractions',
                     topic, equivalent)
    compare = skill('fraction_compare', 'Compare fractions',
                    topic, equivalent)
    mixed = skill('mixed_numbers', 'Use mixed numbers',
                  topic, (meaning, divide))
    add_f = skill('fraction_add', 'Add fractions', topic, equivalent)
    sub_f = skill('fraction_subtract', 'Subtract fractions', topic, equivalent)
    mul_f = skill('fraction_multiply', 'Multiply fractions',
                  topic, (meaning, multiply))
    div_f = skill('fraction_divide', 'Divide fractions', topic, mul_f)
    operations = skill('fraction_operations', 'Combine fractional operations',
                       topic, priority)
    amount = skill('fraction_amount', 'Find fractions of quantities',
                   topic, (meaning, divide))

    add(meaning, 'shaded', 'Identify a shaded fraction',
        'N2', 1, 1, render='fraction_grid', model='fraction')
    add(meaning, 'shade', 'Shade a specified fraction',
        'N2', (1, 2), 1, render='fraction_grid', model='fraction')
    add(meaning, 'bar', 'Read a fraction from a divided bar',
        'N2', (1, 2), 1, render='fraction_bar', model='fraction')
    add(meaning, 'circle', 'Represent a fraction of a circle',
        'N2', (1, 2), 1, render='fraction_circle', model='fraction')
    add(meaning, 'line', 'Place a fraction on a number line',
        'N1', (1, 3), 1, render='number_line', model='fraction')
    add(meaning, 'unequal_parts', 'Explain why unequal parts can mislead',
        'N2', (2, 4), 2, ao=REASONING,
        render='fraction_grid', model='partition')
    add(meaning, 'whole', 'Identify the whole from a fractional diagram',
        'N12', (2, 4), 2, ao=REASONING,
        render='fraction_bar', model='partition')

    add(equivalent, 'numerator', 'Find a missing numerator',
        'N2', (1, 2), 1, model='fraction')
    add(equivalent, 'denominator', 'Find a missing denominator',
        'N2', (2, 3), 1, model='fraction')
    add(equivalent, 'visual', 'Match equivalent visual representations',
        'N2', (1, 3), 2, render='fraction_bars', model='fraction')
    add(equivalent, 'several', 'Complete a chain of equivalent fractions',
        'N2', (2, 3), 2, model='fraction')
    add(equivalent, 'common', 'Express fractions with a common denominator',
        'N2', (2, 4), 2, requires=lcm, model='fraction')
    add(equivalent, 'explain', 'Explain why two fractions are equivalent',
        'N2', (2, 4), 2, ao=REASONING,
        render='fraction_bars', model='fraction')

    add(simplify, 'basic', 'Simplify a proper fraction',
        'N2', (1, 2), 1, calc=NON_CALC, model='fraction')
    add(simplify, 'large', 'Simplify using a common factor',
        ('N2', 'N4'), (2, 3), 2, calc=NON_CALC,
        requires=hcf, model='fraction')
    add(simplify, 'improper', 'Simplify an improper fraction',
        'N2', (2, 3), 2, model='fraction')
    add(simplify, 'error', 'Explain an invalid cancellation',
        'N2', (3, 4), 2, ao=REASONING, model='fraction')
    add(simplify, 'prime', 'Simplify a fraction using prime decompositions',
        ('N2', 'N4'), (4, 5), 3,
        requires='number.prime_factors', model='fraction')

    add(compare, 'same_denominator', 'Order fractions with equal denominators',
        'N1', (1, 2), 1, model='fraction')
    add(compare, 'same_numerator', 'Order fractions with equal numerators',
        'N1', (2, 3), 1, model='fraction')
    add(compare, 'different', 'Order fractions with different denominators',
        'N1', (3, 4), 2, calc=NON_CALC, model='fraction')
    add(compare, 'negative', 'Order positive and negative fractions',
        'N1', (3, 5), 2, requires=signed,
        render='number_line', model='fraction')
    add(compare, 'between', 'Find a fraction between two fractions',
        'N1', (3, 5), 2, ao=REASONING,
        render='number_line', model='fraction')
    add(compare, 'close', 'Compare close fractions without decimals',
        ('N1', 'N8'), (4, 6), 3, calc=NON_CALC,
        ao=REASONING, model='fraction')

    add(mixed, 'to_improper', 'Convert a mixed number to an improper fraction',
        'N2', 2, 1, model='fraction')
    add(mixed, 'to_mixed', 'Convert an improper fraction to a mixed number',
        'N2', 2, 1, model='fraction')
    add(mixed, 'visual', 'Represent a quantity greater than one visually',
        'N2', (1, 3), 2, render='fraction_bars', model='fraction')

    for primary, word in ((add_f, 'Add'), (sub_f, 'Subtract')):
        for key, description, grade, marks in (
            ('same', 'fractions with the same denominator', 2, 1),
            ('related', 'fractions with related denominators', 3, 2),
            ('different', 'fractions with different denominators', (3, 4), 3),
            ('three', 'three fractions', (4, 5), 3),
        ):
            add(primary, key, word + ' ' + description,
                ('N2', 'N8'), grade, marks, calc=NON_CALC,
                model='fraction')

        add(primary, 'mixed', word + ' mixed numbers',
            'N2', (3, 4), 3, requires=mixed, calc=NON_CALC,
            model='fraction')
        add(primary, 'signed', word + ' signed improper fractions',
            'N2', (4, 5), 3, requires=signed, calc=NON_CALC,
            model='fraction')
        add(primary, 'missing', 'Recover a missing fractional term',
            ('N2', 'N3'), (3, 5), 3, ao=MIXED,
            model='fraction')
        add(primary, 'visual', word + ' fractions using a shared partition',
            'N2', (2, 4), 2, render='fraction_bars',
            model='partition')

    add(sub_f, 'exchange', 'Subtract mixed numbers requiring an exchange',
        'N2', (4, 5), 3, requires=mixed, calc=NON_CALC,
        model='fraction')
    add(sub_f, 'remainder', 'Find the fraction remaining after two shares',
        ('N2', 'N12'), (3, 4), 3, requires=add_f,
        ao=APPLIED, model='fraction')

    add(mul_f, 'proper', 'Multiply proper fractions',
        'N2', 2, 2, calc=NON_CALC, model='fraction')
    add(mul_f, 'cancel', 'Cross-cancel before multiplying fractions',
        'N2', (3, 4), 2, calc=NON_CALC,
        requires=simplify, model='fraction')
    add(mul_f, 'integer', 'Multiply an integer by a fraction',
        'N2', (2, 3), 2, model='fraction')
    add(mul_f, 'mixed', 'Multiply mixed numbers',
        'N2', (3, 4), 3, calc=NON_CALC,
        requires=mixed, model='fraction')
    add(mul_f, 'signed', 'Multiply signed fractions',
        'N2', 4, 3, requires=signed, model='fraction')
    add(mul_f, 'fraction_of_fraction', 'Find a fraction of another fraction',
        'N12', (3, 4), 2, ao=APPLIED,
        render='fraction_grid', model='partition')
    add(mul_f, 'area', 'Find area with fractional side lengths',
        ('N2', 'G16'), (3, 5), 3, ao=APPLIED,
        render='rectangle', model='rectangle')

    add(div_f, 'reciprocal', 'Find a reciprocal',
        'N3', (3, 4), 1, model='fraction')
    add(div_f, 'proper', 'Divide by a proper fraction',
        'N2', (3, 4), 2, calc=NON_CALC, model='fraction')
    add(div_f, 'by_integer', 'Divide a fraction by an integer',
        'N2', 3, 2, model='fraction')
    add(div_f, 'into_integer', 'Divide an integer by a fraction',
        'N2', (3, 4), 2, model='fraction')
    add(div_f, 'mixed', 'Divide mixed numbers',
        'N2', (4, 5), 3, calc=NON_CALC,
        requires=mixed, model='fraction')
    add(div_f, 'signed', 'Divide signed fractions',
        'N2', (4, 5), 3, requires=signed, model='fraction')
    add(div_f, 'capacity', 'Find how many fractional portions fit',
        ('N2', 'N13'), (3, 5), 3, ao=APPLIED,
        render='fraction_bar', model='partition')
    add(div_f, 'why', 'Explain division by a fraction visually',
        'N2', (4, 6), 3, ao=REASONING,
        render='fraction_bars', model='partition')

    add(operations, 'brackets', 'Calculate with brackets and fractions',
        ('N2', 'N3'), (4, 5), 3, calc=NON_CALC,
        requires=(add_f, mul_f), model='expression')
    add(operations, 'complex', 'Simplify a fraction of fractional expressions',
        ('N2', 'N3', 'N8'), (5, 6), 4, calc=NON_CALC,
        requires=(add_f, div_f), model='expression')
    add(operations, 'mixed', 'Combine several operations with mixed numbers',
        ('N2', 'N3'), (4, 6), 4, calc=NON_CALC,
        requires=(mixed, sub_f, div_f), model='expression')
    add(operations, 'mistake', 'Identify an incorrect fraction calculation',
        'N2', (3, 5), 2, ao=REASONING,
        requires=(add_f, mul_f), model='fraction')
    add(operations, 'proof', 'Verify a claimed exact fractional result',
        ('N2', 'N8'), (4, 6), 3, calc=NON_CALC,
        ao=REASONING, requires=(add_f, div_f), model='fraction')

    add(amount, 'unit', 'Find a unit fraction of an amount',
        'N12', 1, 1, render='fraction_bar', model='partition')
    add(amount, 'non_unit', 'Find a non-unit fraction of an amount',
        'N12', 2, 2, render='fraction_bar', model='partition')
    add(amount, 'remaining', 'Find an amount left after a fractional change',
        'N12', (2, 3), 2, ao=APPLIED, model='partition')
    add(amount, 'reverse', 'Recover the whole from a fractional part',
        'N12', (3, 4), 3, ao=MIXED,
        render='fraction_bar', model='partition')
    add(amount, 'successive', 'Take a fraction of the remaining amount',
        'N12', (3, 4), 3, ao=APPLIED, model='partition')
    add(amount, 'reverse_successive',
        'Recover the original after successive fractional changes',
        'N12', (5, 6), 4, ao=CONNECTED,
        render='fraction_bars', model='partition')
    add(amount, 'compare', 'Compare different fractions of different amounts',
        ('N1', 'N12'), (3, 5), 3, ao=PROBLEM, model='partition')

    # ---- 10 Fractions, decimals and percentages -----------------------

    topic = 'Fractions, decimals and percentages'

    fdp = skill('fdp', 'Convert between equivalent representations',
                topic, (meaning, 'number.place_value'))
    fdp_order = skill('fdp_order', 'Compare mixed representations',
                      topic, (fdp, order))

    for key, title, grade in (
        ('fraction_decimal', 'Convert a fraction to a decimal', (1, 3)),
        ('decimal_fraction', 'Convert a decimal to a simplified fraction', (1, 3)),
        ('fraction_percentage', 'Convert a fraction to a percentage', (1, 3)),
        ('percentage_fraction', 'Convert a percentage to a fraction', (1, 3)),
        ('percentage_decimal', 'Convert a percentage to a decimal', (1, 2)),
        ('decimal_percentage', 'Convert a decimal to a percentage', (1, 2)),
    ):
        add(fdp, key, title, ('N10', 'N12'), grade, (1, 2),
            model='rational_value')

    add(fdp, 'complete_table', 'Complete an equivalence table',
        ('N10', 'N12'), (1, 3), (2, 3),
        render='fdp_table', model='rational_value')
    add(fdp, 'improper', 'Convert quantities greater than one',
        ('N10', 'N12'), (2, 4), 2,
        requires=mixed, model='rational_value')
    add(fdp, 'small_percentage', 'Convert percentages below one percent',
        ('N10', 'N12'), (3, 5), 2, model='rational_value')
    add(fdp, 'terminating', 'Determine whether a fraction terminates',
        ('N4', 'N10'), (5, 7), 3, tier=HIGHER,
        ao=REASONING, requires=('number.prime_factors', simplify),
        model='rational_value')

    add(fdp_order, 'positive', 'Order fractions, decimals and percentages',
        ('N1', 'N10', 'N12'), (2, 4), 2,
        render='number_line', model='rational_value')
    add(fdp_order, 'signed', 'Order signed mixed representations',
        ('N1', 'N10'), (3, 5), 3, requires=signed,
        render='number_line', model='rational_value')
    add(fdp_order, 'compare', 'Compare differently expressed proportions',
        ('N1', 'N12'), (3, 5), 3, ao=CONNECTED,
        model='rational_value')
    add(fdp_order, 'difference', 'Find an exact difference across representations',
        ('N8', 'N10'), (3, 5), 2, requires=sub_f,
        model='rational_value')

    # ---- 11 Recurring decimals ---------------------------------------

    topic = 'Recurring decimals'

    recurring = skill('recurring', 'Convert recurring decimals',
                      topic, (fdp, simplify))

    for key, title, grade, marks in (
        ('to_decimal', 'Write a fraction as a recurring decimal', (5, 6), 2),
        ('one_digit', 'Convert a single recurring digit to a fraction', (5, 6), 2),
        ('two_digits', 'Convert a two-digit recurring block to a fraction', 6, 2),
        ('three_digits', 'Convert a three-digit recurring block', (6, 7), 3),
        ('delayed', 'Convert a decimal with a non-recurring prefix', (6, 7), 3),
        ('whole_part', 'Convert a recurring decimal greater than one', (6, 7), 3),
        ('leading_zero', 'Handle leading zeros in a recurring block', (6, 7), 3),
    ):
        add(recurring, key, title, 'N10', grade, marks,
            tier=HIGHER, calc=NON_CALC, model='recurring_decimal')

    add(recurring, 'prove', 'Prove a recurring decimal equals a given fraction',
        ('N10', 'A6'), (6, 7), 3, tier=HIGHER,
        calc=NON_CALC, ao=REASONING, model='recurring_decimal')
    add(recurring, 'arithmetic', 'Calculate exactly with recurring decimals',
        ('N8', 'N10'), (7, 8), 4, tier=HIGHER,
        calc=NON_CALC, requires=add_f, model='recurring_decimal')
    add(recurring, 'nine', 'Explain why recurring nines can equal a whole number',
        ('N10', 'A6'), (6, 8), 3, tier=HIGHER,
        calc=NON_CALC, ao=REASONING, model='recurring_decimal')

    # ---- 12 Fractions and ratio --------------------------------------

    topic = 'Fractions and ratio'

    ratio_fraction = skill('ratio_fraction',
                           'Connect ratios and fractions', topic, simplify)

    for key, title, grade, marks in (
        ('part_whole', 'Express one ratio part as a fraction of the total', (2, 3), 2),
        ('part_part', 'Express one ratio part as a fraction of another', (2, 4), 2),
        ('from_fraction', 'Form a ratio from a fraction of the whole', (2, 4), 2),
        ('three_parts', 'Find a fractional share of a three-part ratio', (3, 4), 2),
        ('combine_parts', 'Find the fraction represented by combined parts', (3, 4), 2),
        ('missing_share', 'Recover a missing share from a known fraction', (3, 5), 3),
    ):
        add(ratio_fraction, key, title, ('N11', 'R3', 'R5'),
            grade, marks, render='ratio_bar', model='ratio')

    add(ratio_fraction, 'two_fractions',
        'Form a ratio from two fractional quantities',
        ('N11', 'R4'), (4, 5), 3, requires=lcm,
        render='ratio_bar', model='ratio')
    add(ratio_fraction, 'successive',
        'Combine a ratio with a fraction of what remains',
        ('N11', 'N12', 'R5'), (4, 6), 4, ao=CONNECTED,
        requires=amount, render='ratio_bar', model='ratio')
    add(ratio_fraction, 'transfer',
        'Find a new ratio after transferring a fraction of one share',
        ('N11', 'R5'), (5, 7), 4, ao=CONNECTED,
        requires=amount, render='ratio_bar', model='ratio')
    add(ratio_fraction, 'prove',
        'Show that a given ratio implies a fractional relationship',
        ('N11', 'R6'), (4, 6), 3, ao=REASONING,
        render='ratio_bar', model='ratio')
    add(ratio_fraction, 'compare',
        'Compare savings expressed as ratios, percentages and fractions',
        ('N11', 'N12', 'R9'), (4, 5), 4, ao=CONNECTED,
        requires=fdp_order, model='ratio')

    # ---- 13 Percentages ----------------------------------------------

    topic = 'Percentages'

    percent = skill('percent_amount', 'Calculate percentages of quantities',
                    topic, fdp)
    percent_compare = skill('percent_compare',
                            'Compare percentages of different quantities',
                            topic, percent)

    add(percent, 'ten', 'Find ten percent of an amount',
        'N12', 1, 1, calc=NON_CALC, render='percentage_bar',
        model='percentage')
    add(percent, 'one', 'Find one percent of an amount',
        'N12', (1, 2), 1, calc=NON_CALC,
        render='percentage_bar', model='percentage')
    add(percent, 'familiar', 'Find familiar percentages using fractions',
        'N12', (1, 2), 2, calc=NON_CALC,
        requires=amount, model='percentage')
    add(percent, 'build', 'Build an unfamiliar percentage from known parts',
        'N12', (2, 3), 2, calc=NON_CALC,
        render='percentage_bar', model='percentage')
    add(percent, 'decimal', 'Calculate a decimal percentage of an amount',
        'N12', (3, 4), 2, model='percentage')
    add(percent, 'fractional', 'Calculate a fractional percentage',
        'N12', (3, 5), 2, requires=mul_f, model='percentage')
    add(percent, 'above_hundred', 'Calculate more than one hundred percent',
        'N12', (2, 4), 2, model='percentage')
    add(percent, 'below_one', 'Calculate less than one percent',
        'N12', (3, 5), 2, model='percentage')
    add(percent, 'percentage_of_percentage',
        'Calculate a percentage of a percentage',
        ('N12', 'R9'), (4, 5), 3, ao=APPLIED,
        model='percentage')
    add(percent, 'reverse_part', 'Recover the whole from a percentage part',
        ('N12', 'R9'), (3, 5), 3, ao=MIXED,
        render='percentage_bar', model='percentage')
    add(percent, 'reverse_remaining',
        'Recover a total from a remaining percentage',
        ('N12', 'R9'), (4, 5), 3, ao=APPLIED,
        render='percentage_bar', model='percentage')

    add(percent_compare, 'amounts',
        'Compare percentages of different starting amounts',
        'N12', (3, 4), 3, ao=APPLIED, model='percentage')
    add(percent_compare, 'claim',
        'Evaluate a claim about percentage and absolute amounts',
        ('N12', 'R9'), (3, 5), 3, ao=REASONING,
        model='percentage')
    add(percent_compare, 'discount',
        'Compare a fixed discount against a percentage discount',
        ('N12', 'R9'), (3, 5), 4, ao=PROBLEM,
        model='money')
    add(percent_compare, 'nested',
        'Interpret percentages of overlapping or nested groups',
        ('N12', 'P6'), (4, 6), 4, ao=CONNECTED,
        render='two_way_table', model='data_set')
    add(percent_compare, 'weighted',
        'Recover an overall percentage from unequal group sizes',
        ('N12', 'S4'), (5, 7), 4, ao=CONNECTED,
        render='data_table', model='data_set')

    return bank