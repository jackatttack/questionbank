"""Initial teaching classifications for testing QuestionBank's contracts.

Role: settings · Part of: questionbank/curriculum · Pure

These examples deliberately separate mathematical forms that share a
legacy generator. All classifications remain draft teaching estimates.
"""
from .contracts import Skill, QuestionForm


BOTH = ('foundation', 'higher')
HIGHER = ('higher',)


SKILLS = (
    Skill('number.multiply', 'Multiply numbers', 'Number', 'Arithmetic'),
    Skill('number.divide', 'Divide numbers', 'Number', 'Arithmetic'),
    Skill('algebra.expand', 'Expand brackets', 'Algebra', 'Expressions'),
    Skill('algebra.linear', 'Solve linear equations', 'Algebra', 'Equations'),
    Skill(
        'algebra.quadratic',
        'Solve quadratic equations',
        'Algebra',
        'Quadratics',
        ('algebra.expand',),
    ),
    Skill(
        'geometry.trig.right',
        'Use right-angled trigonometry',
        'Geometry',
        'Trigonometry',
        ('number.multiply', 'number.divide'),
    ),
    Skill(
        'geometry.similarity',
        'Use similarity',
        'Geometry',
        'Similarity',
        ('number.multiply', 'number.divide'),
    ),
)


FORMS = (
    QuestionForm(
        id='geometry.trig.right.side',
        title='Find a missing side using a trigonometric ratio',
        skill='geometry.trig.right',
        specification=('G20',),
        tiers=BOTH,
        grades=(4, 5),
        calculator='calculator',
        marks=(2, 3),
        objectives=('AO1',),
        requires=(),
        renders=('maths', 'labelled_triangle'),
        models=('right_triangle',),
        legacy=('geometry.trigonometry.right_angled',),
        build_state='legacy',
    ),
    QuestionForm(
        id='geometry.trig.right.algebra_linear',
        title='Form a linear equation from a trigonometric ratio',
        skill='geometry.trig.right',
        specification=('G20', 'A17', 'A21'),
        tiers=BOTH,
        grades=(5, 6),
        calculator='either',
        marks=(3, 4),
        objectives=('AO1', 'AO2'),
        requires=('algebra.linear',),
        renders=('maths', 'labelled_triangle'),
        models=('right_triangle', 'linear_equation'),
        legacy=('geometry.trigonometry.right_angled',),
        build_state='legacy',
    ),
    QuestionForm(
        id='geometry.trig.right.algebra_quadratic',
        title='Equate trigonometric ratios to form a quadratic',
        skill='geometry.trig.right',
        specification=('G20', 'A4', 'A18', 'A21'),
        tiers=HIGHER,
        grades=(7, 8),
        calculator='either',
        marks=(4, 6),
        objectives=('AO1', 'AO2', 'AO3'),
        requires=('algebra.expand', 'algebra.quadratic'),
        renders=('maths', 'paired_triangles'),
        models=('right_triangle', 'quadratic_equation'),
        legacy=('geometry.trigonometry.right_angled',),
        build_state='legacy',
    ),
    QuestionForm(
        id='geometry.similarity.length',
        title='Calculate a corresponding length in similar figures',
        skill='geometry.similarity',
        specification=('G19', 'R12'),
        tiers=BOTH,
        grades=(4, 5),
        calculator='either',
        marks=(2, 3),
        objectives=('AO1',),
        requires=(),
        renders=('maths', 'similar_figures'),
        models=('similarity',),
        legacy=('geometry.similarity.scale_factors',),
        build_state='legacy',
    ),
    QuestionForm(
        id='geometry.similarity.mass',
        title='Use linear scale factors to compare masses of similar solids',
        skill='geometry.similarity',
        specification=('G19', 'R12', 'R11'),
        tiers=HIGHER,
        grades=(6, 7),
        calculator='either',
        marks=(3, 4),
        objectives=('AO2', 'AO3'),
        requires=(),
        renders=('maths', 'similar_solids'),
        models=('similarity', 'solid', 'density'),
        legacy=('geometry.similarity.scale_factors',),
        build_state='legacy',
    ),
)