"""Algebraic language, manipulation, formulae, proof and functions.

Role: settings · Part of: questionbank/algebra · Pure

GCSE A1-A7. Grades, marks and classifications are draft teaching
judgements. Dependencies refer to reusable mathematical skills.
"""
from .catalogue import (
    HIGHER, NON_CALC, CALC, REASONING, MIXED,
    APPLIED, CONNECTED, PROBLEM,
)


def build(bank):
    def skill(key, title, topic, requires=()):
        return bank.skill(
            'algebra.' + key, title, 'Algebra', topic, requires
        )

    def add(primary, key, title, spec, grade, marks, **options):
        options.setdefault('model', 'expression')
        return bank.form(
            primary, key, title, spec, grade, marks, **options
        )

    multiply = 'number.multiply'
    divide = 'number.divide'
    signed = 'number.signed'
    priority = 'number.priority'
    powers = 'number.powers'
    roots = 'number.roots'
    indices = 'number.indices'
    hcf = 'number.hcf'
    fractions = 'number.fraction_meaning'
    fraction_add = 'number.fraction_add'
    fraction_mul = 'number.fraction_multiply'
    fraction_div = 'number.fraction_divide'
    inverse = 'number.inverse'

    # ---- 01 Algebraic language ----------------------------------------

    topic = 'Algebraic language'

    notation = skill(
        'notation', 'Read and write algebraic notation', topic
    )
    vocabulary = skill(
        'vocabulary', 'Recognise algebraic objects', topic, notation
    )
    translate = skill(
        'translate', 'Translate words into algebra', topic, notation
    )

    add(notation, 'product', 'Write a product without multiplication signs',
        'A1', (1, 2), 1)
    add(notation, 'coefficient', 'Write repeated addition as a multiple',
        'A1', (1, 2), 1)
    add(notation, 'power', 'Write repeated multiplication using powers',
        'A1', (1, 2), 1, requires=powers)
    add(notation, 'division', 'Write division as an algebraic fraction',
        'A1', (1, 2), 1, requires=fractions)
    add(notation, 'brackets', 'Use brackets to preserve operation order',
        'A1', (2, 3), 1, requires=priority)
    add(notation, 'conventions', 'Rewrite an expression conventionally',
        'A1', (2, 3), (1, 2))
    add(notation, 'distinguish', 'Distinguish twice a number from its square',
        'A1', (1, 3), 1, ao=REASONING, requires=powers)
    add(notation, 'negative_square', 'Distinguish -x squared from (-x) squared',
        ('A1', 'A2'), (3, 5), 2, ao=REASONING,
        requires=(signed, powers))

    add(vocabulary, 'term', 'Identify individual terms', 'A3', (1, 2), 1)
    add(vocabulary, 'coefficient', 'Identify a signed coefficient',
        'A3', (1, 3), 1)
    add(vocabulary, 'factor', 'Identify factors of an algebraic product',
        'A3', (2, 3), 1)
    add(vocabulary, 'constant', 'Identify a constant term',
        'A3', (1, 2), 1)
    add(vocabulary, 'variable', 'Distinguish a variable from a constant',
        'A3', (1, 3), 1, ao=REASONING)
    add(vocabulary, 'classify', 'Classify expressions, equations and formulae',
        'A3', (2, 4), 2, ao=REASONING,
        model=('expression', 'equation', 'formula'))
    add(vocabulary, 'identity', 'Distinguish an identity from an equation',
        ('A3', 'A6'), (3, 5), 2, ao=REASONING,
        model=('equation', 'identity'))
    add(vocabulary, 'example', 'Construct an example of a named algebraic object',
        'A3', (2, 4), 2, ao=REASONING)

    add(translate, 'one_step', 'Express a single operation in algebra',
        'A1', (1, 2), 1)
    add(translate, 'two_step', 'Express two successive operations',
        'A1', (2, 3), 1)
    add(translate, 'order', 'Distinguish similar phrases with different order',
        'A1', (2, 4), 2, ao=REASONING, requires=priority)
    add(translate, 'difference', 'Translate a subtraction in the correct order',
        'A1', (2, 3), 1)
    add(translate, 'cost', 'Form a total cost expression',
        ('A1', 'A21'), (2, 4), 2, ao=APPLIED, model='money')
    add(translate, 'age', 'Express related ages using one variable',
        ('A1', 'A21'), (2, 4), 2, ao=APPLIED)
    add(translate, 'consecutive', 'Represent consecutive integers',
        'A1', (3, 4), 2, ao=REASONING)
    add(translate, 'parity', 'Represent general even and odd integers',
        ('A1', 'A6'), (3, 5), 2, ao=REASONING)
    add(translate, 'reverse', 'Describe an algebraic expression in words',
        'A1', (2, 4), 2, ao=REASONING)

    # ---- 02 Substitution ---------------------------------------------

    topic = 'Substitution'

    substitute = skill(
        'substitute', 'Substitute numerical values', topic, notation
    )
    evaluate = skill(
        'evaluate', 'Evaluate compound expressions',
        topic, (substitute, priority)
    )

    add(substitute, 'single', 'Substitute a positive integer into one term',
        'A2', (1, 2), 1, requires=multiply)
    add(substitute, 'linear', 'Evaluate a linear expression',
        'A2', (1, 3), (1, 2), requires=multiply)
    add(substitute, 'two_variables', 'Substitute two positive values',
        'A2', (2, 3), 2)
    add(substitute, 'negative', 'Substitute a negative value',
        'A2', (2, 4), 2, requires=signed)
    add(substitute, 'subtract_negative', 'Subtract a substituted negative term',
        'A2', (3, 4), 2, requires=signed)
    add(substitute, 'zero', 'Evaluate an expression containing a zero input',
        'A2', (1, 3), 1)
    add(substitute, 'decimal', 'Substitute decimal values',
        'A2', (2, 4), 2, requires=multiply)
    add(substitute, 'fraction', 'Substitute a fractional value',
        'A2', (3, 5), 2, requires=fraction_mul)
    add(substitute, 'table', 'Complete a table of expression values',
        'A2', (2, 4), (2, 3), render='data_table',
        model=('expression', 'data_table'))
    add(substitute, 'error', 'Explain an incorrect substitution',
        'A2', (2, 4), 2, ao=REASONING)

    add(evaluate, 'cube', 'Evaluate a cube at a supplied value',
        'A2', (2, 4), 2, requires=powers)
    add(evaluate, 'power_scope', 'Distinguish the scope of a power',
        'A2', (3, 5), 2, requires=(powers, signed))
    add(evaluate, 'reciprocal', 'Evaluate a reciprocal at a non-zero value',
        'A2', (3, 5), 2, requires=divide)
    add(evaluate, 'positive_square', 'Substitute into a quadratic expression',
        'A2', (2, 4), 2, requires=powers)
    add(evaluate, 'negative_square', 'Square a substituted negative value',
        'A2', (3, 5), 2, requires=(signed, powers))
    add(evaluate, 'brackets', 'Substitute into a bracketed expression',
        'A2', (2, 4), 2)
    add(evaluate, 'quotient', 'Evaluate a fraction with a compound numerator',
        'A2', (3, 5), 2, requires=divide)
    add(evaluate, 'denominator', 'Evaluate a compound denominator',
        'A2', (3, 5), 2, requires=divide)
    add(evaluate, 'root', 'Evaluate an expression involving a square root',
        'A2', (3, 5), 2, requires=roots)
    add(evaluate, 'three_variables', 'Evaluate a multi-variable expression',
        'A2', (3, 5), (2, 3))
    add(evaluate, 'formula_decimal', 'Evaluate a formula with awkward decimals',
        ('A2', 'A5'), (4, 6), 3, calc=CALC, model='formula')
    add(evaluate, 'compare', 'Compare two expressions at a specified input',
        ('A2', 'A6'), (3, 5), 2, ao=MIXED)
    add(evaluate, 'undefined', 'Identify an input producing division by zero',
        ('A2', 'A4'), (5, 7), 2, tier=HIGHER,
        requires=divide, ao=REASONING, model='rational_expression')

    # ---- 03 Simplifying expressions ----------------------------------

    topic = 'Simplifying expressions'

    collect = skill(
        'collect', 'Collect like terms', topic, notation
    )
    products = skill(
        'products', 'Simplify algebraic products',
        topic, (notation, multiply)
    )

    add(collect, 'unlike', 'Recognise an expression with no like terms',
        'A4', (1, 3), 1, ao=REASONING)
    add(collect, 'positive', 'Collect positive multiples of one variable',
        'A4', (1, 2), 1)
    add(collect, 'subtract', 'Collect terms using subtraction',
        'A4', (1, 3), 1)
    add(collect, 'implicit_one', 'Collect terms with implicit coefficients',
        'A4', (2, 3), 1)
    add(collect, 'constants', 'Collect variable and constant terms',
        'A4', (2, 3), 2)
    add(collect, 'two_variables', 'Collect two families of like terms',
        'A4', (2, 3), 2)
    add(collect, 'negative', 'Collect terms with negative coefficients',
        'A4', (2, 4), 2, requires=signed)
    add(collect, 'cancel', 'Simplify an expression where terms cancel',
        'A4', (2, 4), 2)
    add(collect, 'powers', 'Distinguish terms of different powers',
        'A4', (3, 4), 2, requires=powers)
    add(collect, 'products', 'Recognise ab and ba as like terms',
        'A4', (3, 4), 2)
    add(collect, 'fractions', 'Collect fractional multiples of a variable',
        'A4', (4, 5), 2, requires=fraction_add)
    add(collect, 'perimeter', 'Express the perimeter of a labelled polygon',
        ('A4', 'G17'), (2, 4), (2, 3), ao=APPLIED,
        render='labelled_polygon', model=('polygon', 'expression'))
    add(collect, 'error', 'Explain why two terms cannot be collected',
        'A4', (2, 4), 2, ao=REASONING)
    add(collect, 'missing', 'Recover a missing term from a simplification',
        ('A4', 'A6'), (3, 5), 2, ao=REASONING)

    add(products, 'coefficient', 'Multiply numerical and algebraic factors',
        'A4', (2, 3), 1)
    add(products, 'squared', 'Multiply terms with a repeated variable',
        'A4', (2, 4), 1, requires=powers)
    add(products, 'multiple', 'Simplify products of several variables',
        'A4', (3, 4), 2, requires=indices)
    add(products, 'signed', 'Simplify signed algebraic products',
        'A4', (3, 4), 2, requires=signed)
    add(products, 'powers', 'Simplify powers of algebraic products',
        ('A4', 'N7'), (3, 5), 2, requires=indices)
    add(products, 'quotient', 'Divide monomials with exact cancellation',
        'A4', (3, 5), 2, requires=(indices, divide))
    add(products, 'combined', 'Combine multiplication, division and powers',
        'A4', (4, 6), (2, 3), requires=(indices, divide))
    add(products, 'area', 'Form an area expression from two monomial lengths',
        ('A4', 'G17'), (3, 5), 2, ao=APPLIED,
        render='rectangle', model=('rectangle', 'expression'))

    # ---- 04 Expanding brackets ---------------------------------------

    topic = 'Expanding brackets'

    expand = skill(
        'expand', 'Expand a single bracket', topic, products
    )
    combine = skill(
        'expand_collect', 'Expand and collect like terms',
        topic, (expand, collect)
    )
    double = skill(
        'expand_double', 'Expand two binomials', topic, combine
    )
    polynomial = skill(
        'expand_polynomial', 'Expand products of polynomials',
        topic, double
    )

    add(expand, 'positive', 'Expand a positive integer times x plus a constant',
        'A4', (2, 3), 1)
    add(expand, 'subtract', 'Expand a bracket containing subtraction',
        'A4', (2, 3), 1)
    add(expand, 'coefficient', 'Expand a bracket with a variable coefficient',
        'A4', (2, 3), 1)
    add(expand, 'negative_one', 'Remove a bracket preceded by a minus sign',
        'A4', (2, 4), 1, requires=signed)
    add(expand, 'negative', 'Expand using a negative multiplier',
        'A4', (3, 4), 1, requires=signed)
    add(expand, 'double_negative', 'Expand a negative multiplier over subtraction',
        'A4', (3, 4), 1, requires=signed)
    add(expand, 'three_terms', 'Expand across three terms',
        'A4', (3, 4), 2)
    add(expand, 'two_variables', 'Expand a bracket containing two variables',
        'A4', (2, 4), 1)
    add(expand, 'variable', 'Expand x times a linear expression',
        'A4', (3, 4), 2, requires=powers)
    add(expand, 'monomial', 'Expand an algebraic monomial over a bracket',
        'A4', (3, 5), 2, requires=indices)
    add(expand, 'fraction', 'Expand with a fractional numerical multiplier',
        'A4', (4, 5), 2, requires=fraction_mul)
    add(expand, 'area_partition', 'Complete a partitioned rectangle expansion',
        ('A4', 'G17'), (2, 4), 2, ao=MIXED,
        render='area_partition', model=('rectangle', 'expression'))
    add(expand, 'missing_multiplier', 'Recover the missing outside multiplier',
        ('A4', 'A6'), (3, 5), 2, ao=REASONING, requires=divide)
    add(expand, 'missing_inside', 'Recover missing terms inside a bracket',
        ('A4', 'A6'), (3, 5), 2, ao=REASONING, requires=divide)
    add(expand, 'error', 'Diagnose an incomplete distribution',
        'A4', (2, 4), 2, ao=REASONING)

    add(combine, 'outside_term', 'Expand and collect with an outside term',
        'A4', (2, 4), 2)
    add(combine, 'two_positive', 'Add two expanded linear brackets',
        'A4', (3, 4), 2)
    add(combine, 'subtract_bracket', 'Subtract an entire bracket',
        'A4', (3, 5), 2, requires=signed)
    add(combine, 'two_signed', 'Combine brackets with signed multipliers',
        'A4', (3, 5), 2, requires=signed)
    add(combine, 'cancel_variable', 'Expand until the variable terms cancel',
        'A4', (3, 5), 2)
    add(combine, 'quadratic', 'Collect quadratic terms after expansion',
        'A4', (4, 5), (2, 3), requires=powers)
    add(combine, 'nested', 'Expand a bracket inside another bracket',
        'A4', (4, 6), 3)
    add(combine, 'perimeter', 'Simplify a perimeter with bracketed side lengths',
        ('A4', 'G17'), (3, 5), 3, ao=APPLIED,
        render='labelled_polygon', model=('polygon', 'expression'))
    add(combine, 'cost', 'Simplify the total cost of several grouped purchases',
        ('A4', 'A21'), (3, 5), 3, ao=PROBLEM,
        model=('money', 'expression'))
    add(combine, 'equivalence', 'Show that two bracketed expressions agree',
        ('A4', 'A6'), (3, 5), 3, ao=REASONING,
        model='identity')

    add(double, 'positive', 'Expand two monic binomials with positive constants',
        'A4', (3, 4), 2)
    add(double, 'mixed_sign', 'Expand monic binomials with opposite signs',
        'A4', (3, 5), 2, requires=signed)
    add(double, 'negative', 'Expand two binomials containing subtraction',
        'A4', (3, 5), 2, requires=signed)
    add(double, 'one_coefficient', 'Expand with one non-unit leading coefficient',
        'A4', (4, 5), 2)
    add(double, 'two_coefficients', 'Expand with two non-unit leading coefficients',
        'A4', (4, 6), (2, 3))
    add(double, 'square', 'Expand a squared linear bracket',
        'A4', (4, 5), 2)
    add(double, 'difference', 'Expand conjugate binomials',
        'A4', (4, 5), 2)
    add(double, 'two_variables', 'Expand two binomials in two variables',
        'A4', (4, 6), (2, 3))
    add(double, 'grid', 'Complete an algebraic multiplication grid',
        'A4', (3, 5), 2, render='area_partition',
        model=('area_partition', 'expression'))
    add(double, 'rectangle', 'Find a rectangle area as a quadratic expression',
        ('A4', 'G17'), (4, 5), 3, ao=APPLIED,
        render='rectangle', model=('rectangle', 'expression'))
    add(double, 'compare_areas', 'Compare two algebraic rectangle areas',
        ('A4', 'G17'), (5, 7), (3, 4), ao=CONNECTED,
        render='rectangle', model=('rectangle', 'expression'))
    add(double, 'square_error', 'Explain why squaring terms separately fails',
        ('A4', 'A6'), (4, 5), 2, ao=REASONING)
    add(double, 'missing_coefficient', 'Recover a missing binomial coefficient',
        ('A4', 'A6'), (5, 7), (2, 3), ao=REASONING,
        model='identity')

    add(polynomial, 'three_monic', 'Expand three monic linear brackets',
        'A4', (5, 7), 3, tier=HIGHER)
    add(polynomial, 'three_signed', 'Expand three signed non-monic brackets',
        'A4', (6, 8), (3, 4), tier=HIGHER)
    add(polynomial, 'cube', 'Expand a cubed binomial',
        'A4', (6, 7), 3, tier=HIGHER)
    add(polynomial, 'quadratic_linear', 'Expand a quadratic by a linear bracket',
        'A4', (5, 7), 3, tier=HIGHER)
    add(polynomial, 'cubic_identity', 'Determine a coefficient in a cubic identity',
        ('A4', 'A6'), (7, 9), (3, 4), tier=HIGHER,
        ao=REASONING, model='identity')
    add(polynomial, 'volume', 'Form a cubic expression for a cuboid volume',
        ('A4', 'G16'), (6, 8), (3, 4), tier=HIGHER,
        ao=APPLIED, render='cuboid', model=('cuboid', 'expression'))

    # ---- 05 Factorising ----------------------------------------------

    topic = 'Factorising'

    factor = skill(
        'factor_common', 'Extract a common factor', topic, (expand, hcf)
    )
    monic = skill(
        'factor_monic', 'Factorise monic quadratics', topic, double
    )
    nonmonic = skill(
        'factor_non_monic', 'Factorise non-monic quadratics',
        topic, (monic, factor)
    )
    difference = skill(
        'difference_squares', 'Recognise a difference of squares',
        topic, (double, roots)
    )

    add(factor, 'number_first', 'Take out a common factor in a numerical calculation',
        'A4', (1, 3), 1)
    add(factor, 'undo_expand', 'Factorise by reversing an expansion',
        'A4', (2, 3), 1)
    add(factor, 'given', 'Take out a given common factor',
        'A4', (2, 3), 1)
    add(factor, 'check', 'Check a factorisation by expanding',
        'A4', (2, 4), 2, ao=REASONING)
    add(factor, 'numeric', 'Extract a numerical common factor',
        'A4', (2, 3), 1)
    add(factor, 'letter', 'Extract a common variable',
        'A4', (2, 4), 1)
    add(factor, 'combined', 'Extract a numerical and algebraic common factor',
        'A4', (3, 4), 2)
    add(factor, 'three_terms', 'Factorise three terms fully',
        'A4', (3, 5), 2)
    add(factor, 'powers', 'Extract the highest common power',
        'A4', (3, 5), 2, requires=indices)
    add(factor, 'variables', 'Extract common factors with several variables',
        'A4', (4, 5), 2)
    add(factor, 'negative', 'Extract a specified negative factor',
        'A4', (3, 5), 2, requires=signed)
    add(factor, 'incomplete', 'Explain why factorisation is incomplete',
        'A4', (3, 5), 2, ao=REASONING)
    add(factor, 'rectangle', 'Recover a rectangle length from a factored area',
        ('A4', 'G17'), (3, 5), 3, ao=APPLIED,
        render='rectangle', model=('rectangle', 'expression'))
    add(factor, 'reverse', 'Construct an expression with a specified common factor',
        'A4', (3, 5), 2, ao=REASONING)

    add(monic, 'positive', 'Factorise x squared plus two positive terms',
        'A4', (4, 5), 2)
    add(monic, 'negative_middle', 'Factorise with a negative middle coefficient',
        'A4', (4, 5), 2, requires=signed)
    add(monic, 'negative_constant', 'Factorise with a negative constant',
        'A4', (4, 5), 2, requires=signed)
    add(monic, 'square', 'Recognise a monic perfect-square trinomial',
        'A4', (4, 5), 2)
    add(monic, 'reordered', 'Factorise a quadratic with reordered terms',
        'A4', (4, 5), 2)
    add(monic, 'missing', 'Recover a missing constant from a supplied factor',
        ('A4', 'A6'), (4, 6), 2, ao=REASONING)
    add(monic, 'dimensions', 'Recover possible side expressions from an area',
        ('A4', 'G17'), (4, 6), 3, ao=CONNECTED,
        render='rectangle', model=('rectangle', 'expression'))
    add(monic, 'error', 'Check a proposed quadratic factorisation',
        ('A4', 'A6'), (4, 5), 2, ao=REASONING)

    add(nonmonic, 'positive', 'Factorise a non-monic quadratic with positive terms',
        'A4', (5, 6), 2, tier=HIGHER)
    add(nonmonic, 'signed', 'Factorise a signed non-monic quadratic',
        'A4', (6, 7), 2, tier=HIGHER, requires=signed)
    add(nonmonic, 'common_first', 'Extract a factor before quadratic factorisation',
        'A4', (6, 7), (2, 3), tier=HIGHER)
    add(nonmonic, 'perfect_square', 'Factorise a non-monic perfect square',
        'A4', (6, 7), 2, tier=HIGHER)
    add(nonmonic, 'two_variables', 'Factorise a homogeneous quadratic',
        'A4', (6, 8), (2, 3), tier=HIGHER)
    add(nonmonic, 'parameter', 'Determine possible coefficients from factorability',
        ('A4', 'A6'), (7, 9), (3, 4), tier=HIGHER,
        ao=REASONING, model='identity')

    add(difference, 'monic', 'Factorise x squared minus a square number',
        'A4', (4, 5), 2)
    add(difference, 'coefficient', 'Factorise a difference with a leading square',
        'A4', (5, 6), 2, tier=HIGHER)
    add(difference, 'variables', 'Factorise a difference of two variable squares',
        'A4', (5, 7), 2, tier=HIGHER)
    add(difference, 'common', 'Extract a factor before a difference of squares',
        'A4', (6, 7), 3, tier=HIGHER, requires=factor)
    add(difference, 'repeated', 'Factorise a difference of fourth powers fully',
        'A4', (7, 8), 3, tier=HIGHER)
    add(difference, 'mental', 'Use a difference of squares for exact arithmetic',
        ('A4', 'N2'), (5, 7), 2, calc=NON_CALC, ao=REASONING)

    # ---- 06 Algebraic fractions --------------------------------------

    topic = 'Algebraic fractions'

    rational = skill(
        'algebraic_fraction', 'Simplify algebraic fractions',
        topic, (factor, fractions)
    )
    rational_ops = skill(
        'fraction_operations', 'Operate on algebraic fractions',
        topic, rational
    )

    def higher_fraction(primary, key, title, grade, marks, **options):
        add(primary, key, title, 'A4', grade, marks,
            tier=HIGHER, model='rational_expression', **options)

    higher_fraction(rational, 'number_first',
                    'Cancel common factors in a numerical fraction first',
                    (4, 5), 2)
    higher_fraction(rational, 'monomial', 'Cancel common monomial factors',
                    (5, 6), 2, requires=indices)
    higher_fraction(rational, 'linear', 'Factorise and cancel a linear factor',
                    (5, 7), 2)
    higher_fraction(rational, 'quadratic', 'Cancel after quadratic factorisation',
                    (6, 7), (2, 3), requires=monic)
    higher_fraction(rational, 'non_monic', 'Cancel after non-monic factorisation',
                    (7, 8), 3, requires=nonmonic)
    higher_fraction(rational, 'squares', 'Cancel using a difference of squares',
                    (6, 7), 2, requires=difference)
    higher_fraction(rational, 'opposite', 'Recognise opposite signed factors',
                    (6, 8), 3, requires=signed)
    higher_fraction(rational, 'excluded', 'State excluded values before cancellation',
                    (6, 8), 2, ao=REASONING)
    higher_fraction(rational, 'error', 'Explain an invalid cancellation across a sum',
                    (5, 7), 2, ao=REASONING)

    higher_fraction(rational_ops, 'number_first',
                    'Work with numerical fractions before letters',
                    (4, 5), 2, requires=fraction_add)
    higher_fraction(rational_ops, 'same_denominator', 'Combine like denominators',
                    (5, 6), 2, requires=fraction_add)
    higher_fraction(rational_ops, 'numeric', 'Combine fractions with numerical denominators',
                    (5, 6), 2, requires=fraction_add)
    higher_fraction(rational_ops, 'linear', 'Add fractions with linear denominators',
                    (6, 7), 3, requires=(fraction_add, double))
    higher_fraction(rational_ops, 'subtract', 'Subtract fractions with linear denominators',
                    (6, 8), 3, requires=(fraction_add, double, signed))
    higher_fraction(rational_ops, 'shared_factor', 'Use a shared denominator factor',
                    (7, 8), (3, 4), requires=(fraction_add, monic))
    higher_fraction(rational_ops, 'multiply', 'Multiply and simplify algebraic fractions',
                    (6, 7), 3, requires=fraction_mul)
    higher_fraction(rational_ops, 'divide', 'Divide and simplify algebraic fractions',
                    (6, 8), 3, requires=fraction_div)
    higher_fraction(rational_ops, 'combined', 'Combine several algebraic fraction operations',
                    (7, 9), (3, 5),
                    requires=(fraction_add, fraction_div, monic))
    higher_fraction(rational_ops, 'collapse',
                    'Simplify a long expression that ends in a short answer',
                    (8, 9), 5,
                    requires=(fraction_add, fraction_div, nonmonic))
    higher_fraction(rational_ops, 'show', 'Show a rational identity on its stated domain',
                    (7, 9), 4, requires=(fraction_add, monic), ao=REASONING)

    # ---- 07 Formulae --------------------------------------------------

    topic = 'Formulae'

    formula = skill(
        'formula', 'Use and construct formulae', topic, substitute
    )
    subject = skill(
        'subject', 'Change the subject of a formula',
        topic, (notation, inverse)
    )
    subject_repeat = skill(
        'subject_repeated', 'Rearrange with a repeated subject',
        topic, (subject, factor, combine)
    )

    def formula_form(primary, key, title, grade, marks, **options):
        options.setdefault('model', 'formula')
        add(primary, key, title, 'A5', grade, marks, **options)

    formula_form(formula, 'meaning', 'Interpret each quantity in a formula',
                 (1, 3), 1, ao=REASONING)
    formula_form(formula, 'direct', 'Use a supplied formula with whole numbers',
                 (2, 3), 2)
    formula_form(formula, 'decimal', 'Use a formula with decimal measurements',
                 (3, 5), (2, 3), calc=CALC)
    formula_form(formula, 'negative', 'Evaluate a formula with a negative input',
                 (3, 5), 2, requires=signed)
    formula_form(formula, 'unit', 'Convert units before using a formula',
                 (3, 5), 3, requires='number.unit_conversion', ao=APPLIED)
    formula_form(formula, 'construct', 'Construct a formula from a written rule',
                 (2, 4), 2, requires=translate, ao=PROBLEM)
    formula_form(formula, 'fixed_charge', 'Model a fixed charge and variable cost',
                 (3, 5), 3, requires=translate, ao=APPLIED,
                 model=('money', 'formula'))
    formula_form(formula, 'comparison', 'Compare two pricing formulae at a given input',
                 (3, 5), 3, ao=CONNECTED, model=('money', 'formula'))

    formula_form(subject, 'addition', 'Isolate a subject using addition or subtraction',
                 (2, 4), 1)
    formula_form(subject, 'product', 'Isolate a subject in a product',
                 (3, 4), 1)
    formula_form(subject, 'quotient', 'Make the numerator the subject',
                 (3, 4), 1)
    formula_form(subject, 'two_step', 'Reverse two operations',
                 (3, 5), 2)
    formula_form(subject, 'negative', 'Isolate a subject with a negative coefficient',
                 (4, 5), 2, requires=signed)
    formula_form(subject, 'bracket', 'Change the subject inside a bracket',
                 (4, 5), 2)
    formula_form(subject, 'denominator', 'Make a denominator the subject',
                 (4, 6), (2, 3), requires=divide)
    formula_form(subject, 'square', 'Make a positive squared quantity the subject',
                 (4, 6), 2, requires=roots)
    formula_form(subject, 'root', 'Isolate a quantity inside a square root',
                 (4, 6), (2, 3), requires=powers)
    formula_form(subject, 'compound_fraction', 'Rearrange a fraction with compound terms',
                 (5, 7), 3, tier=HIGHER, requires=combine)
    formula_form(subject, 'cube', 'Rearrange a formula using a cube root',
                 (5, 6), 3, requires=roots)
    formula_form(subject, 'check', 'Check a proposed rearrangement by substitution',
                 (3, 5), 2, requires=substitute, ao=REASONING)

    formula_form(subject_repeat, 'both_sides', 'Collect the subject from both sides',
                 (5, 7), 3, tier=HIGHER)
    formula_form(subject_repeat, 'brackets', 'Expand before collecting the subject',
                 (6, 7), 3, tier=HIGHER)
    formula_form(subject_repeat, 'denominator', 'Collect a subject appearing in a denominator',
                 (6, 8), (3, 4), tier=HIGHER)
    formula_form(subject_repeat, 'quadratic', 'Collect squared terms before taking a positive root',
                 (7, 9), 4, tier=HIGHER, requires=roots)

    # ---- 08 Identities and proof -------------------------------------

    topic = 'Identities and proof'

    identity = skill(
        'identity', 'Establish algebraic equivalence',
        topic, (vocabulary, collect)
    )
    proof = skill(
        'proof', 'Construct an algebraic proof',
        topic, (identity, translate)
    )

    add(identity, 'match', 'Match equivalent algebraic expressions',
        'A6', (2, 4), 2, ao=REASONING, model='identity')
    add(identity, 'expand', 'Establish equivalence by expanding',
        ('A4', 'A6'), (3, 5), 2, requires=combine,
        ao=REASONING, model='identity')
    add(identity, 'factorise', 'Establish equivalence by factorising',
        ('A4', 'A6'), (3, 5), 2, requires=factor,
        ao=REASONING, model='identity')
    add(identity, 'counterexample', 'Disprove an identity by substitution',
        ('A2', 'A6'), (3, 5), 2, requires=substitute,
        ao=REASONING, model='identity')
    add(identity, 'one_value', 'Explain why one successful input is insufficient',
        'A6', (3, 5), 2, ao=REASONING, model='identity')
    add(identity, 'coefficient', 'Compare coefficients to complete a linear identity',
        'A6', (4, 5), 2, requires=expand,
        ao=REASONING, model='identity')
    add(identity, 'quadratic', 'Compare coefficients in a quadratic identity',
        ('A4', 'A6'), (5, 7), 3, requires=double,
        ao=REASONING, model='identity')

    def prove(key, title, grade, marks, requires=()):
        add(proof, key, title, 'A6', grade, marks, tier=HIGHER,
            ao=REASONING, model='proof', requires=requires)

    prove('even_sum', 'Prove that the sum of two even integers is even',
          (5, 6), 2, factor)
    prove('odd_sum', 'Prove that the sum of two odd integers is even',
          (5, 6), 3, factor)
    prove('odd_product', 'Prove that a product of odd integers is odd',
          (6, 7), 3, (double, factor))
    prove('consecutive', 'Prove a divisibility property of consecutive integers',
          (5, 7), 3, factor)
    prove('consecutive_squares', 'Prove a result about consecutive squares',
          (6, 8), 3, double)
    prove('multiple', 'Prove an expression is a multiple of a given integer',
          (6, 8), 3, (double, factor))
    prove('square', 'Prove an expression is always a perfect square',
          (6, 8), 3, monic)
    prove('inequality', 'Prove a comparison by exhibiting a non-negative square',
          (7, 9), (3, 4), monic)
    prove('fraction', 'Prove a rational expression simplifies to a stated result',
          (7, 9), 4, rational_ops)
    prove('critique', 'Find and repair a gap in an algebraic argument',
          (6, 9), (3, 4), combine)

    # ---- 09 Functions -------------------------------------------------

    topic = 'Functions'

    machine = skill(
        'machine', 'Use input and output rules', topic
    )
    function = skill(
        'function', 'Interpret function notation',
        topic, (machine, substitute)
    )
    composite = skill(
        'composite', 'Compose functions', topic, function
    )
    inverse_function = skill(
        'inverse_function', 'Find and use inverse functions',
        topic, (function, subject)
    )

    def fn(primary, key, title, grade, marks, **options):
        options.setdefault('model', 'function')
        add(primary, key, title, 'A7', grade, marks, **options)

    fn(machine, 'single', 'Find the output of a one-step machine',
       (1, 2), 1, render='function_machine')
    fn(machine, 'two_step', 'Find the output of a two-step machine',
       (2, 3), 2, render='function_machine')
    fn(machine, 'reverse', 'Find a missing input by reversing operations',
       (2, 4), 2, render='function_machine', requires=inverse)
    fn(machine, 'operation', 'Find a missing operation from an input and output',
       (2, 4), 2, render='function_machine', ao=REASONING)
    fn(machine, 'rule', 'Find a linear rule from a table of values',
       (3, 5), (2, 3), render='data_table', ao=REASONING,
       model=('function', 'data_table'))
    fn(machine, 'equivalent', 'Compare two machines giving equivalent outputs',
       (3, 5), 2, render='function_machine', requires=expand,
       ao=REASONING)
    fn(machine, 'construct', 'Design a machine for a stated rule',
       (2, 4), 2, render='function_machine', requires=translate,
       ao=PROBLEM)

    fn(function, 'linear', 'Evaluate a linear function in function notation',
       (4, 6), 1, tier=HIGHER)
    fn(function, 'quadratic', 'Evaluate a quadratic function',
       (5, 6), 2, tier=HIGHER, requires=powers)
    fn(function, 'negative', 'Evaluate a function at a negative input',
       (5, 6), 2, tier=HIGHER, requires=signed)
    fn(function, 'fractional', 'Evaluate a rational function',
       (5, 7), 2, tier=HIGHER, requires=divide)
    fn(function, 'symbolic', 'Evaluate f(a) in terms of a',
       (5, 7), 2, tier=HIGHER)
    fn(function, 'shift', 'Simplify f(x + a)',
       (6, 8), (2, 3), tier=HIGHER, requires=combine)
    fn(function, 'restriction', 'Identify an excluded input of a rational function',
       (6, 7), 2, tier=HIGHER, requires=divide, ao=REASONING)

    fn(composite, 'numeric', 'Evaluate a composite function at a number',
       (5, 7), 2, tier=HIGHER)
    fn(composite, 'linear', 'Find a composite of two linear functions',
       (6, 7), 2, tier=HIGHER, requires=combine)
    fn(composite, 'quadratic', 'Compose a linear and quadratic function',
       (6, 8), 3, tier=HIGHER, requires=double)
    fn(composite, 'self', 'Find a function composed with itself',
       (6, 8), (2, 3), tier=HIGHER, requires=combine)
    fn(composite, 'order', 'Explain why the order of composition matters',
       (6, 8), 3, tier=HIGHER, ao=REASONING)
    fn(composite, 'rational', 'Simplify a composite involving a rational function',
       (7, 9), (3, 4), tier=HIGHER, requires=rational_ops)
    fn(composite, 'unknown', 'Recover a missing linear rule from a composition',
       (7, 9), (3, 4), tier=HIGHER, requires=identity,
       ao=REASONING)

    fn(inverse_function, 'linear', 'Find the inverse of a linear function',
       (5, 7), 2, tier=HIGHER)
    fn(inverse_function, 'evaluate', 'Evaluate an inverse at a specified value',
       (5, 7), 2, tier=HIGHER)
    fn(inverse_function, 'fraction', 'Invert a function with a fractional coefficient',
       (6, 7), 3, tier=HIGHER)
    fn(inverse_function, 'rational', 'Invert a linear fractional function',
       (7, 9), (3, 4), tier=HIGHER, requires=subject_repeat)
    fn(inverse_function, 'restricted_square', 'Invert a square on a specified half-domain',
       (7, 8), 3, tier=HIGHER, requires=roots)
    fn(inverse_function, 'verify', 'Verify an inverse by composition',
       (6, 8), 3, tier=HIGHER, requires=composite, ao=REASONING)
    fn(inverse_function, 'notation_error', 'Distinguish an inverse from a reciprocal',
       (5, 7), 2, tier=HIGHER, ao=REASONING)

    return bank