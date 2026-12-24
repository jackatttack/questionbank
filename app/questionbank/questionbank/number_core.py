"""Number curriculum: ordering, arithmetic, factors, counting and powers.

Role: settings · Part of: questionbank/number · Pure

N1 to N7. A planned catalogue of mathematical forms.
Grades and marks are draft teaching estimates.
Shared skills use stable identifiers for later cross-topic composition.
"""
from .catalogue import (
    Catalogue, HIGHER, NON_CALC, CALC, REASONING,
    MIXED, APPLIED, CONNECTED, PROBLEM,
)


def build(bank=None):
    bank = bank if bank is not None else Catalogue()
    form = bank.form

    def skill(key, title, topic, requires=()):
        return bank.skill('number.' + key, title, 'Number', topic, requires)

    def add(primary, key, title, spec, grade, marks, **options):
        return form(primary, key, title, spec, grade, marks, **options)

    # ---- 01 Place value and ordering ----------------------------------

    topic = 'Place value and ordering'

    place = skill('place_value', 'Understand place value', topic)
    order = skill('order', 'Order and compare numbers', topic, place)
    symbols = skill('comparison', 'Use comparison symbols', topic, order)

    add(place, 'integer_digit', 'Value of a digit in a whole number',
        'N2', 1, 1, render='place_value_chart')
    add(place, 'decimal_digit', 'Value of a digit after the decimal point',
        'N2', (1, 2), 1, render='place_value_chart')
    add(place, 'words', 'Convert between words and numerals',
        'N2', 1, 1)
    add(place, 'expanded', 'Construct a number from place values',
        'N2', (1, 2), 1)
    add(place, 'powers_ten', 'Multiply or divide by a power of ten',
        'N2', (1, 2), 1, calc=NON_CALC)
    add(place, 'missing_digit', 'Find a missing digit from numerical clues',
        'N2', (2, 3), 2, ao=REASONING)

    add(order, 'whole', 'Order whole numbers',
        'N1', 1, 1)
    add(order, 'decimal', 'Order decimals with different numbers of places',
        'N1', (1, 2), 1)
    add(order, 'signed', 'Order positive and negative numbers',
        'N1', (1, 2), 1, render='number_line')
    add(order, 'between', 'Find a decimal between two given decimals',
        'N1', (2, 3), 1, ao=REASONING, render='number_line')
    add(order, 'number_line', 'Read or position values on a number line',
        'N1', (1, 3), (1, 2), render='number_line',
        model='number_line')
    add(order, 'interval_scale', 'Determine an unlabelled scale interval',
        'N1', (2, 4), 2, ao=MIXED, render='number_line',
        model='number_line')

    add(symbols, 'compare', 'Insert the correct comparison symbol',
        'N1', (1, 2), 1)
    add(symbols, 'true_false', 'Decide whether an inequality is true',
        'N1', (1, 3), (1, 2), ao=REASONING)
    add(symbols, 'integer_range', 'List integers satisfying numerical limits',
        ('N1', 'A22'), (2, 3), 2, render='number_line',
        model='inequality')

    # ---- 02 Arithmetic -----------------------------------------------

    topic = 'Arithmetic'

    addition = skill('add', 'Add numbers', topic, place)
    subtraction = skill('subtract', 'Subtract numbers', topic, place)
    multiply = skill('multiply', 'Multiply numbers', topic, place)
    divide = skill('divide', 'Divide numbers', topic, multiply)
    inverse = skill('inverse', 'Use inverse operations', topic)
    arithmetic = skill('arithmetic_reasoning',
                       'Choose arithmetic operations', topic)

    add(addition, 'integer', 'Add whole numbers using a written method',
        'N2', (1, 2), 1, calc=NON_CALC, render='column_arithmetic')
    add(addition, 'decimal', 'Add decimals with unequal place values',
        'N2', (1, 2), (1, 2), calc=NON_CALC,
        render='column_arithmetic')
    add(subtraction, 'integer', 'Subtract whole numbers with exchanges',
        'N2', (1, 2), (1, 2), calc=NON_CALC,
        render='column_arithmetic')
    add(subtraction, 'decimal', 'Subtract decimals including exchanges',
        'N2', (2, 3), 2, calc=NON_CALC,
        render='column_arithmetic')

    add(multiply, 'mental', 'Multiply using known number facts',
        'N2', (1, 2), 1, calc=NON_CALC)
    add(multiply, 'three_by_two', 'Multiply three digits by two digits',
        'N2', 2, 2, calc=NON_CALC, render='column_arithmetic')
    add(multiply, 'long', 'Long multiplication with larger integers',
        'N2', 3, (2, 3), calc=NON_CALC,
        render='column_arithmetic')
    add(multiply, 'decimal', 'Multiply two decimal quantities',
        'N2', (2, 3), 2, calc=NON_CALC)
    add(multiply, 'related_fact', 'Use a supplied product to find another',
        ('N2', 'N3'), (2, 4), (1, 2), calc=NON_CALC, ao=MIXED)

    add(divide, 'short', 'Divide by a single-digit integer',
        'N2', (1, 2), (1, 2), calc=NON_CALC,
        render='short_division')
    add(divide, 'long', 'Divide by a two-digit integer',
        'N2', (2, 3), (2, 3), calc=NON_CALC,
        render='long_division')
    add(divide, 'decimal_divisor', 'Divide by a decimal',
        'N2', (3, 4), (2, 3), calc=NON_CALC)
    add(divide, 'decimal_answer', 'Continue division into decimal places',
        'N2', (2, 3), 2, calc=NON_CALC)
    add(divide, 'round_up', 'Find the number of containers required',
        'N2', (2, 4), (2, 3), ao=APPLIED)
    add(divide, 'round_down', 'Find the number of complete groups',
        'N2', (2, 4), (2, 3), ao=APPLIED)

    add(inverse, 'missing_addend', 'Find a missing value in an addition',
        'N3', (1, 2), 1, requires=subtraction)
    add(inverse, 'missing_factor', 'Find a missing factor in a product',
        'N3', (1, 2), 1, requires=divide)
    add(inverse, 'reverse_machine', 'Reverse a sequence of operations',
        'N3', (2, 4), (2, 3), ao=MIXED,
        render='function_machine', model='operation_chain')
    add(inverse, 'verify', 'Check an answer using an inverse operation',
        'N3', (2, 3), 2, ao=REASONING)

    add(arithmetic, 'shopping', 'Calculate a shopping total and change',
        ('N2', 'N13'), (1, 3), (2, 3), ao=APPLIED,
        requires=(addition, subtraction), render='receipt',
        model='money')
    add(arithmetic, 'missing_digits', 'Reconstruct a written calculation',
        ('N2', 'N3'), (3, 5), (2, 4), calc=NON_CALC,
        ao=CONNECTED, render='column_arithmetic')
    add(arithmetic, 'compare_methods', 'Explain two arithmetic methods',
        'N3', (3, 5), (2, 3), ao=REASONING)
    add(arithmetic, 'multi_step', 'Choose operations in a multi-step context',
        ('N2', 'N13'), (3, 5), (3, 5), ao=PROBLEM,
        requires=(multiply, divide))

    # ---- 03 Negative numbers -----------------------------------------

    topic = 'Negative numbers'

    signed = skill('signed', 'Calculate with signed numbers', topic)
    changes = skill('signed_change', 'Interpret changes across zero',
                    topic, signed)

    add(signed, 'add', 'Add positive and negative integers',
        'N2', (1, 2), 1, render='number_line')
    add(signed, 'subtract', 'Subtract a negative number',
        'N2', 2, 1, render='number_line')
    add(signed, 'several', 'Combine several signed terms',
        'N2', (2, 3), (1, 2))
    add(signed, 'multiply', 'Multiply signed numbers',
        'N2', 2, 1, requires=multiply)
    add(signed, 'divide', 'Divide signed numbers',
        'N2', 2, 1, requires=divide)
    add(signed, 'decimal', 'Calculate with negative decimals',
        'N2', (2, 3), 2)
    add(signed, 'sign_reasoning', 'Explain a sign error',
        'N2', (2, 4), 2, ao=REASONING)

    add(changes, 'temperature', 'Change in temperature across zero',
        ('N1', 'N2'), (1, 2), (1, 2),
        render='thermometer', model='signed_quantity')
    add(changes, 'difference', 'Find the difference between signed values',
        'N2', 2, 2, render='number_line')
    add(changes, 'balance', 'Bank balances and overdrafts',
        ('N2', 'N13'), (2, 3), 2, ao=APPLIED, model='money')
    add(changes, 'scoring', 'Calculate scores with penalties',
        'N2', (2, 4), (2, 3), ao=APPLIED, requires=multiply)
    add(changes, 'missing_temperature', 'Recover a missing temperature',
        ('N2', 'S4'), (3, 5), (2, 4), ao=CONNECTED,
        requires=(addition, divide), render='data_table',
        model='data_set')

    # ---- 04 Order of operations --------------------------------------

    topic = 'Order of operations'

    priority = skill('priority', 'Apply operation precedence', topic)
    structure = skill('expression_structure',
                      'Reason about numerical expressions', topic, priority)

    add(priority, 'basic', 'Multiplication or division before addition',
        'N3', (1, 2), 1, calc=NON_CALC)
    add(priority, 'equal_priority', 'Use left-to-right equal precedence',
        'N3', (2, 3), 1, calc=NON_CALC)
    add(priority, 'brackets', 'Evaluate an expression containing brackets',
        'N3', 2, (1, 2), calc=NON_CALC)
    add(priority, 'nested', 'Evaluate nested brackets',
        'N3', (3, 4), 2, calc=NON_CALC)
    add(priority, 'powers', 'Combine powers and arithmetic',
        ('N3', 'N6'), (2, 3), 2, calc=NON_CALC)
    add(priority, 'negative_square', 'Distinguish -a² from (-a)²',
        ('N3', 'N6'), (3, 4), 2, calc=NON_CALC,
        requires=signed)
    add(priority, 'fraction_bar', 'Evaluate a fraction with compound terms',
        'N3', (3, 4), (2, 3), model='expression')
    add(priority, 'calculator', 'Enter a multi-part expression accurately',
        ('N3', 'N15'), (3, 5), (2, 3), calc=CALC,
        model='expression')

    add(structure, 'insert_brackets', 'Insert brackets to reach a target',
        'N3', (2, 4), (1, 2), ao=REASONING,
        model='expression')
    add(structure, 'mistake', 'Diagnose an order-of-operations mistake',
        'N3', (2, 4), 2, ao=REASONING,
        model='expression')
    add(structure, 'missing_operation', 'Choose missing operations',
        'N3', (3, 5), (2, 3), ao=CONNECTED,
        model='expression')

    # ---- 05 Factors, multiples and primes -----------------------------

    topic = 'Factors, multiples and primes'

    factors = skill('factors', 'Find factors and multiples', topic, multiply)
    primes = skill('primes', 'Recognise prime numbers', topic, factors)
    decomposition = skill('prime_factors',
                          'Decompose into prime factors', topic, primes)
    hcf = skill('hcf', 'Find highest common factors', topic, factors)
    lcm = skill('lcm', 'Find lowest common multiples', topic, factors)

    add(factors, 'list', 'List all factors of a positive integer',
        'N4', (1, 2), (1, 2), render='factor_pairs')
    add(factors, 'multiples', 'List multiples in a range',
        'N4', (1, 2), (1, 2))
    add(factors, 'divisibility', 'Use divisibility rules',
        'N4', (2, 3), (1, 2), ao=MIXED)
    add(factors, 'identify', 'Identify factors and multiples from a list',
        'N4', (1, 2), 1)
    add(factors, 'common', 'Find common factors or common multiples',
        'N4', (2, 3), 2)
    add(factors, 'clues', 'Find an integer satisfying several clues',
        'N4', (3, 5), (2, 3), ao=CONNECTED)

    add(primes, 'recognise', 'Identify prime numbers from a list',
        'N4', (1, 2), 1)
    add(primes, 'explain', 'Explain why a given number is composite',
        'N4', (2, 4), (1, 2), ao=REASONING)
    add(primes, 'counterexample', 'Disprove a claim about prime numbers',
        'N4', (3, 5), 2, ao=REASONING)
    add(primes, 'test', 'Determine primality by systematic testing',
        ('N4', 'N5'), (4, 5), (2, 3), ao=MIXED)

    add(decomposition, 'tree', 'Complete a prime factor tree',
        'N4', (2, 3), 2, render='factor_tree',
        model='prime_decomposition')
    add(decomposition, 'product', 'Express a number as a product of primes',
        'N4', (3, 4), (2, 3), model='prime_decomposition')
    add(decomposition, 'index_form', 'Write prime factors in index form',
        ('N4', 'N6'), (3, 4), (2, 3),
        model='prime_decomposition')
    add(decomposition, 'recover', 'Recover an integer from prime factors',
        'N4', (2, 3), 2, model='prime_decomposition')
    add(decomposition, 'square_multiplier',
        'Smallest positive multiplier producing a perfect square',
        ('N4', 'N6'), (5, 6), 3, ao=CONNECTED,
        model='prime_decomposition')
    add(decomposition, 'cube_multiplier',
        'Smallest positive multiplier producing a perfect cube',
        ('N4', 'N6'), (5, 7), (3, 4), ao=CONNECTED,
        model='prime_decomposition')
    add(decomposition, 'square_divisor',
        'Smallest positive divisor producing a perfect square',
        ('N4', 'N6'), (5, 6), 3, ao=CONNECTED,
        model='prime_decomposition')
    add(decomposition, 'cube_divisor',
        'Smallest positive divisor producing a perfect cube',
        ('N4', 'N6'), (6, 7), (3, 4), ao=CONNECTED,
        model='prime_decomposition')

    for primary, label in ((hcf, 'HCF'), (lcm, 'LCM')):
        add(primary, 'listing', 'Find the ' + label + ' by listing',
            'N4', (2, 3), 2)
        add(primary, 'two', 'Find the ' + label + ' of two integers',
            'N4', (3, 4), (2, 3), requires=decomposition,
            model='prime_decomposition')
        add(primary, 'three', 'Find the ' + label + ' of three integers',
            'N4', (4, 5), 3, requires=decomposition,
            model='prime_decomposition')
        add(primary, 'given_factors',
            'Find the ' + label + ' from supplied prime factors',
            'N4', (4, 5), (2, 3), requires=decomposition,
            model='prime_decomposition')
        add(primary, 'venn', 'Represent the ' + label + ' using a Venn diagram',
            ('N4', 'P6'), (4, 5), 3, requires=decomposition,
            render='venn', model='prime_decomposition')
        add(primary, 'missing_power',
            'Recover a missing exponent from the ' + label,
            ('N4', 'N7'), (5, 6), 3, ao=REASONING,
            requires=decomposition, model='prime_decomposition')

    add(hcf, 'equal_groups', 'Make the greatest number of identical groups',
        'N4', (3, 4), (2, 3), ao=APPLIED)
    add(hcf, 'tiling', 'Largest square tile fitting a rectangle',
        ('N4', 'G16'), (4, 5), (3, 4), ao=CONNECTED,
        render='rectangle', model='rectangle')
    add(lcm, 'timetable', 'Find when repeated events next coincide',
        ('N4', 'N13'), (3, 4), (2, 3), ao=APPLIED,
        model='repeating_events')
    add(lcm, 'packs', 'Match quantities sold in different pack sizes',
        'N4', (3, 5), (2, 4), ao=APPLIED)
    add(lcm, 'reconstruct',
        'Reconstruct integers using their HCF and LCM',
        'N4', (6, 8), (3, 5), ao=CONNECTED,
        requires=(hcf, decomposition), model='prime_decomposition')

    # ---- 06 Systematic listing and counting --------------------------

    topic = 'Systematic listing and counting'

    listing = skill('listing', 'List outcomes systematically', topic)
    counting = skill('counting', 'Apply the product rule for counting',
                     topic, (listing, multiply))

    add(listing, 'pairs', 'List all possible pairs',
        'N5', (2, 3), 2, render='outcome_table',
        model='finite_choices')
    add(listing, 'digits', 'Construct integers from given digits',
        'N5', (2, 4), (2, 3), ao=MIXED,
        model='finite_choices')
    add(listing, 'restricted', 'List arrangements satisfying a restriction',
        'N5', (3, 5), (2, 4), ao=CONNECTED,
        model='finite_choices')
    add(listing, 'sample_space', 'Complete a systematic sample space',
        ('N5', 'P7'), (2, 4), (2, 3), render='outcome_table',
        model='finite_choices')
    add(listing, 'missing', 'Explain which outcomes have been missed',
        'N5', (3, 5), (2, 3), ao=REASONING,
        model='finite_choices')

    add(counting, 'independent', 'Count independent choices',
        'N5', (5, 6), 2, tier=HIGHER,
        model='finite_choices')
    add(counting, 'repetition', 'Count codes allowing repeated symbols',
        'N5', 6, (2, 3), tier=HIGHER,
        model='finite_choices')
    add(counting, 'no_repetition', 'Count arrangements without repetition',
        'N5', (6, 7), (2, 3), tier=HIGHER,
        model='finite_choices')
    add(counting, 'restriction', 'Count arrangements with restrictions',
        'N5', (7, 8), (3, 4), tier=HIGHER, ao=CONNECTED,
        model='finite_choices')
    add(counting, 'complement', 'Count by subtracting unwanted arrangements',
        'N5', (7, 9), (3, 5), tier=HIGHER, ao=CONNECTED,
        model='finite_choices')

    # ---- 07 Powers and roots -----------------------------------------

    topic = 'Powers and roots'

    powers = skill('powers', 'Understand positive integer powers',
                   topic, multiply)
    roots = skill('roots', 'Understand roots as inverse powers',
                  topic, powers)

    add(powers, 'square', 'Calculate square numbers',
        'N6', (1, 2), 1, calc=NON_CALC, render='square_array',
        model='power')
    add(powers, 'cube', 'Calculate cube numbers',
        'N6', (2, 3), 1, calc=NON_CALC, render='cube_array',
        model='power')
    add(powers, 'recognise', 'Recognise powers of 2, 3, 4 and 5',
        'N6', (2, 4), (1, 2), calc=NON_CALC, model='power')
    add(powers, 'negative_base', 'Calculate powers of a negative base',
        ('N3', 'N6'), (2, 4), (1, 2),
        requires=signed, model='power')
    add(powers, 'fraction_base', 'Calculate positive integer powers of fractions',
        ('N6', 'N8'), (3, 5), (1, 2), model='power')
    add(powers, 'calculator', 'Evaluate large powers using a calculator',
        'N6', (2, 4), (1, 2), calc=CALC, model='power')
    add(powers, 'estimate', 'Estimate a power using nearby known values',
        'N6', (5, 7), (2, 3), tier=HIGHER, calc=NON_CALC,
        ao=REASONING, model='power')

    add(roots, 'square', 'Find exact square roots',
        'N6', (1, 3), 1, calc=NON_CALC, model='power')
    add(roots, 'cube', 'Find exact cube roots including negative values',
        'N6', (2, 4), 1, calc=NON_CALC, model='power')
    add(roots, 'higher', 'Find higher integer roots',
        'N6', (3, 5), (1, 2), model='power')
    add(roots, 'equation', 'Find both solutions of x² = a',
        ('N6', 'A18'), (3, 5), 2, model='quadratic_equation')
    add(roots, 'between', 'Bound a non-square root between consecutive integers',
        'N6', (4, 5), 2, tier=HIGHER, calc=NON_CALC,
        ao=MIXED, render='number_line', model='power')
    add(roots, 'estimate', 'Refine a root estimate using trial squares',
        'N6', (5, 6), (2, 3), tier=HIGHER,
        ao=REASONING, model='power')

    # ---- 08 Laws of indices ------------------------------------------

    topic = 'Laws of indices'

    indices = skill('indices', 'Use integer index laws', topic, powers)
    fractional = skill('fractional_indices',
                       'Use fractional indices', topic, (indices, roots))
    exponential = skill('index_equations',
                        'Solve equations using a common base', topic, indices)

    add(indices, 'multiply', 'Multiply powers with the same base',
        ('N7', 'A4'), (3, 4), 1, model='expression')
    add(indices, 'divide', 'Divide powers with the same base',
        ('N7', 'A4'), (3, 4), 1, model='expression')
    add(indices, 'power', 'Raise a power to a power',
        ('N7', 'A4'), (3, 4), 1, model='expression')
    add(indices, 'coefficients', 'Combine index laws with coefficients',
        ('N7', 'A4'), (4, 5), 2, model='expression')
    add(indices, 'zero', 'Evaluate a non-zero base to power zero',
        'N7', (3, 4), 1, model='power')
    add(indices, 'negative', 'Interpret negative integer powers as reciprocals',
        'N7', (4, 5), (1, 2), model='power')
    add(indices, 'negative_fraction_base',
        'Evaluate a negative integer power of a fraction',
        ('N7', 'N8'), (4, 6), 2, model='power')
    add(indices, 'combined', 'Simplify a product and quotient of several powers',
        ('N7', 'A4'), (5, 6), (2, 3), model='expression')
    add(indices, 'error', 'Explain an incorrect use of an index law',
        ('N7', 'A4'), (4, 6), 2, ao=REASONING,
        model='expression')

    add(fractional, 'unit', 'Interpret unit fractional powers as roots',
        'N7', (5, 6), (1, 2), tier=HIGHER, model='power')
    add(fractional, 'positive', 'Evaluate positive fractional powers',
        'N7', 6, 2, tier=HIGHER, model='power')
    add(fractional, 'negative', 'Evaluate negative fractional powers',
        'N7', (6, 7), 2, tier=HIGHER, model='power')
    add(fractional, 'rational_base', 'Evaluate a fractional power of a fraction',
        ('N7', 'N8'), (6, 7), (2, 3), tier=HIGHER,
        model='power')
    add(fractional, 'algebraic',
        'Simplify fractional powers of positive algebraic terms',
        ('N7', 'A4'), (7, 8), (2, 3), tier=HIGHER,
        model='expression')
    add(fractional, 'domain',
        'Explain the effect of the sign of a variable on a square root',
        ('N7', 'A6'), (8, 9), (3, 4), tier=HIGHER,
        ao=REASONING, model='expression')

    add(exponential, 'missing', 'Find a missing integer exponent',
        'N7', (4, 5), 2, model='equation')
    add(exponential, 'rewrite', 'Rewrite both sides using a common base',
        ('N7', 'A17'), (6, 7), (2, 3), tier=HIGHER,
        model='equation')
    add(exponential, 'linear_exponents',
        'Form a linear equation from two exponential expressions',
        ('N7', 'A17'), (6, 8), (3, 4), tier=HIGHER,
        ao=MIXED, model='equation')
    add(exponential, 'fractional_solution',
        'Solve a common-base equation with a fractional solution',
        ('N7', 'A17'), (7, 8), (3, 4), tier=HIGHER,
        requires=fractional, model='equation')

    return bank