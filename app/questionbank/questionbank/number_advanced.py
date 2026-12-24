"""Standard form, exact arithmetic, measurement and accuracy.

Role: settings · Part of: questionbank/number · Pure

Complete the remaining Number topic catalogue.
Difficulty and mark estimates are provisional.
"""
from .catalogue import (
    HIGHER, NON_CALC, CALC, REASONING,
    MIXED, APPLIED, CONNECTED, PROBLEM,
)


def build(bank):
    add = bank.form

    def skill(key, title, topic, requires=()):
        return bank.skill('number.' + key, title, 'Number', topic, requires)

    multiply = 'number.multiply'
    divide = 'number.divide'
    powers = 'number.powers'
    roots = 'number.roots'
    indices = 'number.indices'
    place = 'number.place_value'
    signed = 'number.signed'
    compare = 'number.order'

    # ---- 14 Standard form --------------------------------------------

    topic = 'Standard form'

    standard = skill('standard_form', 'Interpret standard form',
                     topic, (place, powers))
    standard_calc = skill('standard_calculation',
                          'Calculate in standard form',
                          topic, (standard, indices))
    standard_apply = skill('standard_application',
                           'Apply standard form in context',
                           topic, standard_calc)

    for key, title, grade in (
        ('large', 'Write a large number in standard form', (3, 4)),
        ('small', 'Write a small positive number in standard form', 4),
        ('ordinary_large', 'Recover an ordinary number with a positive power', 3),
        ('ordinary_small', 'Recover an ordinary number with a negative power', 4),
        ('internal_zeros', 'Convert a number containing internal zeros', 4),
        ('negative', 'Convert a negative quantity into standard form', (4, 5)),
        ('normalise', 'Correct a non-standard coefficient', (4, 5)),
        ('missing_power', 'Recover a missing power of ten', (4, 5)),
        ('missing_coefficient', 'Recover a missing coefficient', (4, 5)),
    ):
        add(standard, key, title, 'N9', grade, (1, 2),
            model='standard_form')

    add(standard, 'order', 'Order quantities written in standard form',
        ('N1', 'N9'), (4, 5), 2, requires=compare,
        render='number_line', model='standard_form')
    add(standard, 'mistake', 'Explain a standard form conversion error',
        'N9', (4, 5), 2, ao=REASONING, model='standard_form')

    for key, title, grade, marks in (
        ('multiply', 'Multiply quantities in standard form', 5, 2),
        ('divide', 'Divide quantities in standard form', 5, 2),
        ('renormalise', 'Calculate and renormalise the coefficient', (5, 6), 3),
        ('add', 'Add quantities with different powers of ten', (5, 6), 3),
        ('subtract', 'Subtract quantities with different powers of ten', (5, 6), 3),
        ('square', 'Square a quantity written in standard form', (5, 6), 3),
        ('mixed', 'Evaluate a multi-operation standard form expression', (6, 7), 4),
    ):
        add(standard_calc, key, title, 'N9', grade, marks,
            model='standard_form')

    add(standard_calc, 'calculator',
        'Interpret calculator notation and give a rounded result',
        ('N9', 'N15'), (4, 5), 2, calc=CALC,
        model='standard_form')
    add(standard_apply, 'population',
        'Calculate population density from large quantities',
        ('N9', 'R11'), (4, 6), 3, ao=APPLIED,
        model='compound_measure')
    add(standard_apply, 'distance',
        'Compare astronomical or microscopic distances',
        ('N9', 'R3'), (5, 6), 3, ao=CONNECTED,
        model='standard_form')
    add(standard_apply, 'units',
        'Combine standard form with unit conversion',
        ('N9', 'R1'), (5, 7), 4, ao=CONNECTED,
        requires='number.unit_conversion', model='quantity')
    add(standard_apply, 'equation',
        'Solve a linear equation involving standard form',
        ('N9', 'A17'), (6, 7), 4, tier=HIGHER,
        ao=CONNECTED, model='linear_equation')
    add(standard_apply, 'estimate',
        'Estimate an order of magnitude in a real situation',
        ('N9', 'N14'), (5, 7), 4, ao=PROBLEM,
        requires='number.estimate', model='standard_form')

    # ---- 15 Surds and exact values -----------------------------------

    topic = 'Surds and exact values'

    exact = skill('exact', 'Preserve exact numerical values',
                  topic, 'number.fraction_meaning')
    surd = skill('surds', 'Simplify and calculate with surds',
                 topic, (roots, 'number.factors'))
    surd_expand = skill('surd_expand', 'Expand expressions involving surds',
                        topic, surd)
    rationalise = skill('rationalise', 'Rationalise denominators',
                        topic, surd)
    surd_apply = skill('surd_application', 'Use surds in connected problems',
                       topic, surd)

    add(exact, 'pi_sum', 'Add and subtract multiples of pi',
        'N8', (3, 5), 2, model='exact_expression')
    add(exact, 'pi_product', 'Multiply or divide multiples of pi',
        'N8', (4, 5), 2, model='exact_expression')
    add(exact, 'circle', 'Give an exact circle measurement in terms of pi',
        ('N8', 'G17'), (4, 5), 2,
        render='circle', model='circle')
    add(exact, 'fraction', 'Preserve an exact fractional answer',
        'N8', (3, 5), 2, model='fraction')
    add(exact, 'compare', 'Explain the effect of using a rounded value',
        ('N8', 'N14'), (4, 6), 3,
        ao=REASONING, model='exact_expression')

    for key, title, grade, marks in (
        ('simplify', 'Extract a square factor from a surd', (5, 6), 2),
        ('inside', 'Move a coefficient inside a square root', 6, 2),
        ('collect', 'Collect like surds', 6, 2),
        ('simplify_collect', 'Simplify before collecting like surds', (6, 7), 3),
        ('multiply', 'Multiply and simplify surds', 6, 2),
        ('divide', 'Divide and simplify surds', 6, 2),
        ('mixed', 'Simplify a sum of surds divided by a surd', (6, 7), 3),
        ('prime', 'Express an answer in the form a root b with b prime', (6, 7), 3),
        ('compare', 'Compare surds without decimal approximations', (6, 7), 3),
    ):
        add(surd, key, title, 'N8', grade, marks,
            tier=HIGHER, calc=NON_CALC, model='surd_expression')

    add(surd, 'number_first', 'Use square numbers to see how roots of products split',
        'N8', (4, 5), 1, tier=HIGHER, calc=NON_CALC, model='surd_expression')
    add(surd, 'false_rule', 'Disprove an incorrect rule for adding roots',
        ('N8', 'A6'), (5, 7), 2, tier=HIGHER,
        ao=REASONING, model='surd_expression')

    for key, title, grade in (
        ('single', 'Expand a surd multiplied by a bracket', 6),
        ('double', 'Expand two brackets involving surds', 7),
        ('square', 'Expand the square of a surd expression', 7),
        ('conjugate', 'Recognise and multiply conjugate pairs', (6, 7)),
        ('collect', 'Expand and collect several different surds', (7, 8)),
    ):
        add(surd_expand, key, title, ('N8', 'A4'), grade, 3,
            tier=HIGHER, calc=NON_CALC, model='surd_expression')

    add(rationalise, 'single', 'Rationalise a single surd denominator',
        'N8', (6, 7), 2, tier=HIGHER, calc=NON_CALC,
        model='surd_expression')
    add(rationalise, 'numerator', 'Rationalise with a compound numerator',
        'N8', 7, 3, tier=HIGHER, calc=NON_CALC,
        model='surd_expression')
    add(rationalise, 'conjugate', 'Rationalise using a conjugate',
        ('N8', 'A4'), (7, 8), 3, tier=HIGHER, calc=NON_CALC,
        requires=surd_expand, model='surd_expression')
    add(rationalise, 'target', 'Find rational coefficients after rationalising',
        ('N8', 'A4'), (7, 8), 4, tier=HIGHER,
        calc=NON_CALC, requires=surd_expand,
        model='surd_expression')

    add(surd_apply, 'triangle', 'Find an exact right-triangle perimeter',
        ('N8', 'G20'), (6, 7), 4, tier=HIGHER,
        ao=CONNECTED, render='labelled_triangle', model='right_triangle')
    add(surd_apply, 'rectangle',
        'Recover exact dimensions and perimeter from a given area',
        ('N8', 'G16'), (7, 8), 5, tier=HIGHER,
        requires=rationalise, ao=CONNECTED,
        render='rectangle', model='rectangle')
    add(surd_apply, 'area', 'Find an exact area with surd dimensions',
        ('N8', 'G16'), (6, 8), 4, tier=HIGHER,
        requires=surd_expand, ao=CONNECTED,
        render='labelled_polygon', model='polygon')
    add(surd_apply, 'equation', 'Solve a linear equation with surd coefficients',
        ('N8', 'A17'), (7, 8), 4, tier=HIGHER,
        ao=CONNECTED, model='linear_equation')
    add(surd_apply, 'proof', 'Prove an expression involving surds is an integer',
        ('N8', 'A6'), (7, 9), 4, tier=HIGHER,
        requires=surd_expand, ao=REASONING, model='surd_expression')

    # ---- 16 Units and measures ---------------------------------------

    topic = 'Units and measures'

    units = skill('unit_conversion', 'Convert standard units',
                  topic, place)
    time = skill('time', 'Calculate with time and timetables', topic)
    dimensional = skill('dimensional_units',
                        'Convert area and volume units',
                        topic, (units, powers))
    compound = skill('compound_units', 'Convert compound units',
                     topic, (units, divide))

    for key, title, grade in (
        ('length', 'Convert metric lengths', (1, 3)),
        ('mass', 'Convert metric masses', (1, 3)),
        ('capacity', 'Convert litres and millilitres', (1, 3)),
        ('money', 'Convert pounds and pence', (1, 2)),
        ('metric_prefix', 'Interpret metric prefixes', (2, 4)),
        ('mixed', 'Calculate using mixed standard units', (2, 4)),
        ('appropriate', 'Choose a sensible unit for a measurement', (1, 2)),
    ):
        add(units, key, title, ('N13', 'R1', 'G14'),
            grade, (1, 2), model='quantity')

    add(units, 'supplied_rate', 'Convert units using a supplied conversion rate',
        ('N13', 'R1'), (2, 4), 2, model='quantity')
    add(units, 'compare', 'Compare measurements given in different units',
        ('N13', 'R1'), (2, 4), 2, ao=REASONING,
        requires=compare, model='quantity')

    for key, title, grade in (
        ('clock', 'Read an analogue clock', 1),
        ('notation', 'Convert between twelve-hour and twenty-four-hour time', (1, 2)),
        ('duration', 'Find elapsed time across an hour boundary', (1, 3)),
        ('midnight', 'Calculate a duration across midnight', (2, 3)),
        ('decimal', 'Convert decimal hours to hours and minutes', (2, 4)),
        ('reverse', 'Find a start or finishing time', (2, 3)),
    ):
        add(time, key, title, 'N13', grade, (1, 2),
            render='clock' if key == 'clock' else 'maths',
            model='time_interval')

    add(time, 'timetable', 'Interpret a journey timetable',
        'N13', (2, 4), 3, ao=APPLIED,
        render='timetable', model='time_interval')
    add(time, 'connection', 'Choose a journey satisfying connection times',
        'N13', (3, 5), 4, ao=PROBLEM,
        render='timetable', model='time_interval')

    for key, title, grade in (
        ('area_smaller', 'Convert area to smaller units', 4),
        ('area_larger', 'Convert area to larger units', 4),
        ('volume_smaller', 'Convert volume to smaller units', (4, 5)),
        ('volume_larger', 'Convert volume to larger units', (4, 5)),
        ('capacity', 'Convert between cubic units and litres', (4, 5)),
        ('capacity_reverse', 'Convert litres into cubic units', (4, 5)),
    ):
        add(dimensional, key, title, ('N13', 'R1'),
            grade, (2, 3), model='quantity')

    add(dimensional, 'explain',
        'Explain why an area conversion factor is squared',
        ('N13', 'R1'), (4, 5), 3, ao=REASONING,
        render='square_grid', model='area_partition')
    add(dimensional, 'error',
        'Identify a mistaken volume conversion factor',
        ('N13', 'R1'), (4, 5), 2, ao=REASONING,
        render='cube_array', model='volume_partition')

    for key, title, grade in (
        ('speed_to_ms', 'Convert kilometres per hour to metres per second', (4, 5)),
        ('speed_to_kmh', 'Convert metres per second to kilometres per hour', (4, 5)),
        ('density', 'Convert density between compound units', (5, 7)),
        ('pressure', 'Convert pressure between area units', (5, 7)),
        ('flow', 'Convert a flow rate between time and capacity units', (4, 6)),
    ):
        add(compound, key, title, ('N13', 'R1', 'R11'),
            grade, (2, 4), model='compound_measure',
            requires=dimensional if key in ('density', 'pressure') else time)

    # ---- 17 Estimation ------------------------------------------------

    topic = 'Estimation'

    estimate = skill('estimate', 'Estimate numerical results',
                     topic, 'number.round')
    checks = skill('estimate_check', 'Check the reasonableness of an answer',
                   topic, estimate)

    for key, title, grade in (
        ('sum', 'Estimate a sum or difference', (2, 3)),
        ('product', 'Estimate a product', (2, 3)),
        ('quotient', 'Estimate a quotient', (3, 4)),
        ('decimal', 'Estimate with quantities below one', (3, 5)),
        ('fraction', 'Estimate a numerical expression involving a fraction bar', (4, 5)),
        ('power', 'Estimate an expression containing a square', (4, 5)),
        ('mixed', 'Estimate an expression with several operations', (4, 6)),
    ):
        add(estimate, key, title, 'N14', grade, (2, 3),
            calc=NON_CALC, model='expression')

    add(estimate, 'context', 'Estimate a cost or practical quantity',
        ('N13', 'N14'), (2, 4), 3, ao=APPLIED,
        model='quantity')
    add(estimate, 'assumptions', 'Choose reasonable assumptions for an estimate',
        'N14', (4, 6), 4, ao=PROBLEM, model='quantity')
    add(checks, 'calculator', 'Identify a misplaced decimal in a calculator result',
        'N14', (2, 4), 2, ao=REASONING)
    add(checks, 'claim', 'Use estimation to assess a numerical claim',
        'N14', (3, 5), 3, ao=REASONING)
    add(checks, 'direction', 'Explain whether an estimate is high or low',
        'N14', (4, 6), 3, ao=REASONING,
        model='expression')
    add(checks, 'ambiguous', 'Explain when rounding gives competing effects',
        'N14', (5, 7), 3, ao=REASONING,
        model='expression')
    add(checks, 'budget', 'Estimate whether a budget is sufficient',
        ('N13', 'N14'), (3, 5), 3, ao=PROBLEM,
        model='money')

    # ---- 18 Rounding --------------------------------------------------

    topic = 'Rounding'

    rounding = skill('round', 'Round numerical values', topic, place)
    precision = skill('precision', 'Choose and interpret precision',
                      topic, rounding)

    for key, title, grade in (
        ('integer', 'Round to the nearest whole number', 1),
        ('tens', 'Round to a multiple of ten, hundred or thousand', (1, 2)),
        ('decimal', 'Round to a stated number of decimal places', (1, 2)),
        ('significant', 'Round to a stated number of significant figures', (2, 3)),
        ('leading_zero', 'Round small quantities with leading zeros', (2, 4)),
        ('carry', 'Round with carrying across place values', (2, 4)),
        ('trailing_zero', 'Retain zeros that communicate precision', (3, 4)),
        ('negative', 'Round a negative value away from tie cases', (2, 4)),
        ('two_ways', 'Round the same value using two different instructions', (2, 4)),
    ):
        add(rounding, key, title, 'N15', grade, (1, 2),
            model='decimal')

    add(rounding, 'calculated', 'Calculate then round a result',
        'N15', (2, 4), 2, calc=CALC,
        model='expression')
    add(rounding, 'fraction', 'Round a non-terminating fractional result',
        ('N10', 'N15'), (3, 4), 2, calc=CALC,
        model='fraction')
    add(precision, 'appropriate', 'Choose suitable precision for a context',
        'N15', (2, 4), 2, ao=REASONING,
        model='quantity')
    add(precision, 'money', 'Round a money calculation to the nearest penny',
        ('N13', 'N15'), (2, 4), 2, model='money')
    add(precision, 'premature', 'Identify the effect of premature rounding',
        ('N14', 'N15'), (4, 6), 3, ao=REASONING,
        model='expression')
    add(precision, 'reverse', 'Find possible original values from a rounded result',
        'N15', (3, 5), 2, ao=REASONING,
        render='number_line', model='interval')

    # ---- 19 Error intervals -------------------------------------------

    topic = 'Error intervals'

    interval = skill('error_interval', 'Construct error intervals',
                     topic, rounding)
    truncate = skill('truncation', 'Interpret truncated values',
                     topic, place)

    for key, title, grade in (
        ('integer', 'Error interval for rounding to a whole number', (3, 4)),
        ('multiple', 'Error interval for rounding to tens or hundreds', (3, 4)),
        ('decimal', 'Error interval for rounding to decimal places', (4, 5)),
        ('significant', 'Error interval for a stated significant figure', (4, 5)),
        ('small', 'Error interval for a small decimal measurement', (4, 5)),
        ('inequality', 'Express an error interval using inequality notation', (4, 5)),
        ('reverse', 'Recover the recorded value and precision from an interval', (4, 6)),
    ):
        add(interval, key, title, 'N15', grade, (2, 3),
            render='number_line', model='interval')

    add(interval, 'possible', 'Decide whether a true value could have been recorded',
        'N15', (3, 5), 2, ao=REASONING,
        render='number_line', model='interval')
    add(interval, 'endpoints', 'Explain open and closed ends of an interval',
        ('N1', 'N15'), (4, 5), 2, ao=REASONING,
        render='number_line', model='interval')
    add(interval, 'resolution', 'Use a measuring scale to determine uncertainty',
        ('N13', 'N15'), (4, 5), 3, ao=APPLIED,
        render='measuring_scale', model='measurement')

    add(truncate, 'decimal', 'Truncate a positive number to decimal places',
        'N15', (2, 4), 1, model='decimal')
    add(truncate, 'interval', 'Give the interval for a positive truncated value',
        'N15', (4, 5), 2, render='number_line', model='interval')
    add(truncate, 'compare', 'Compare truncation and rounding intervals',
        'N15', (4, 6), 3, requires=interval, ao=REASONING,
        render='number_line', model='interval')

    # ---- 20 Bounds ----------------------------------------------------

    topic = 'Bounds'

    limits = skill('accuracy_limits', 'Interpret limits of accuracy',
                   topic, interval)
    bounds = skill('bounds', 'Calculate with upper and lower bounds',
                   topic, interval)
    bound_context = skill('bounds_application', 'Apply bounds to measurements',
                          topic, bounds)
    justified = skill('justified_accuracy',
                      'Justify a suitable degree of accuracy',
                      topic, (bounds, precision))

    add(limits, 'possible', 'Identify possible measurements from stated accuracy',
        'N16', (4, 5), 2, ao=REASONING,
        render='number_line', model='interval')
    add(limits, 'claim', 'Assess a practical claim using measurement accuracy',
        'N16', (4, 5), 3, ao=CONNECTED,
        model='measurement')

    for key, title, grade, marks in (
        ('sum', 'Find a bound for a sum', (5, 6), 2),
        ('difference', 'Find a bound for a difference', 6, 3),
        ('product', 'Find a bound for a product of positive quantities', 6, 3),
        ('quotient', 'Find a bound for a quotient of positive quantities', (6, 7), 3),
        ('square', 'Find a bound for the square of a positive measurement', 6, 3),
        ('root', 'Find a bound involving a square root', (6, 7), 3),
        ('mixed', 'Find a bound for a quotient minus a third quantity', 7, 3),
        ('bracket', 'Find a bound for a difference divided by a quantity', (7, 8), 4),
        ('negative', 'Find extrema when signed intervals cross zero', (8, 9), 4),
    ):
        add(bounds, key, title, 'N16', grade, marks, tier=HIGHER,
            requires=signed if key == 'negative' else (),
            model='interval_expression')

    for key, title, spec, grade, render, model in (
        ('area', 'Bounds of rectangular area',
         'G16', 6, 'rectangle', 'rectangle'),
        ('perimeter', 'Bounds of a perimeter',
         'G16', 6, 'rectangle', 'rectangle'),
        ('volume', 'Bounds of a volume',
         'G16', 7, 'cuboid', 'cuboid'),
        ('circle', 'Bounds for a circular measurement',
         'G17', 7, 'circle', 'circle'),
        ('speed', 'Bounds of average speed',
         'R11', 7, 'maths', 'compound_measure'),
        ('density', 'Bounds of density',
         'R11', 7, 'maths', 'compound_measure'),
        ('pressure', 'Bounds of pressure',
         'R11', 7, 'maths', 'compound_measure'),
        ('pythagoras', 'Bounds of a missing right-triangle length',
         'G20', (7, 8), 'labelled_triangle', 'right_triangle'),
        ('trig', 'Bounds of a trigonometric measurement',
         'G20', (8, 9), 'labelled_triangle', 'right_triangle'),
        ('sine_rule', 'Bounds of a side using the sine rule',
         'G22', (8, 9), 'labelled_triangle', 'triangle'),
    ):
        add(bound_context, key, title, ('N16', spec), grade, (3, 5),
            tier=HIGHER, calc=CALC, ao=CONNECTED,
            render=render, model=model)

    add(bound_context, 'decision',
        'Decide whether a measured quantity is guaranteed to meet a target',
        'N16', (7, 8), 4, tier=HIGHER, ao=PROBLEM,
        model='interval')

    add(justified, 'agreement',
        'Determine the precision at which two bounds agree',
        ('N15', 'N16'), (6, 7), 3, tier=HIGHER,
        ao=REASONING, model='interval')
    add(justified, 'formula',
        'Evaluate a formula to a justified degree of accuracy',
        ('N15', 'N16'), (7, 8), 4, tier=HIGHER,
        calc=CALC, ao=CONNECTED, model='interval_expression')
    add(justified, 'context',
        'Report a practical quantity with justified accuracy',
        ('N13', 'N15', 'N16'), (7, 9), 5, tier=HIGHER,
        calc=CALC, ao=CONNECTED, model='measurement')

    return bank