"""Author and validate QuestionBank curriculum catalogues.

Role: contracts, check · Part of: questionbank/curriculum · Pure

A catalogue collects reusable skills and individually classified forms.
Dependencies can point into another topic or curriculum area.
Validation happens after the participating catalogues are assembled.
"""
from .contracts import Skill, QuestionForm, validate_form


BOTH = ('foundation', 'higher')
HIGHER = ('higher',)

EITHER = 'either'
NON_CALC = 'non_calculator'
CALC = 'calculator'

TECHNIQUE = ('AO1',)
REASONING = ('AO2',)
PROBLEM = ('AO3',)
MIXED = ('AO1', 'AO2')
APPLIED = ('AO1', 'AO3')
CONNECTED = ('AO2', 'AO3')


def names(value):
    """Accept a single identifier, a tuple or an empty value."""
    if isinstance(value, str):
        return (value,)
    return tuple(value)


def interval(value):
    """A single grade or mark is an interval with equal endpoints."""
    if type(value) is int:
        return (value, value)
    values = tuple(value)
    if len(values) != 2 or any(type(v) is not int for v in values):
        raise ValueError('Expected an integer or two integer endpoints')
    return values


class Catalogue:
    """Mutable during authoring. Entries are immutable contracts."""

    def __init__(self):
        self.skills = {}
        self.forms = {}

    def skill(self, key, title, area, topic, requires=()):
        if key in self.skills:
            raise ValueError('Duplicate skill: ' + key)
        skill = Skill(key, title, area, topic, names(requires))
        self.skills[key] = skill
        return key

    def form(self, skill, key, title, spec, grade, marks,
             tier=BOTH, calc=EITHER, ao=TECHNIQUE,
             requires=(), render='maths', model='arithmetic',
             legacy=(), state='planned'):
        form_id = skill + '.' + key
        if form_id in self.forms:
            raise ValueError('Duplicate form: ' + form_id)

        form = QuestionForm(
            id=form_id,
            title=title,
            skill=skill,
            specification=names(spec),
            tiers=names(tier),
            grades=interval(grade),
            calculator=calc,
            marks=interval(marks),
            objectives=names(ao),
            requires=names(requires),
            renders=names(render),
            models=names(model),
            legacy=names(legacy),
            build_state=state,
        )
        self.forms[form_id] = form
        return form_id

    def prerequisites(self, form_id):
        """All required skills, in dependency order, without duplicates."""
        form = self.forms[form_id]
        complete = set()
        visiting = set()
        result = []

        def visit(key):
            if key in visiting:
                raise ValueError('Circular prerequisite: ' + key)
            if key in complete:
                return
            if key not in self.skills:
                raise ValueError('Unknown skill: ' + key)
            visiting.add(key)
            for other in self.skills[key].prerequisites:
                visit(other)
            visiting.remove(key)
            complete.add(key)
            if key != form.skill:
                result.append(key)

        visit(form.skill)
        for key in form.requires:
            visit(key)
        return tuple(result)

    def validate(self, specification):
        """Check skill dependencies and the classification of every form."""
        done = set()

        def visit(key, ancestors):
            if key in ancestors:
                raise ValueError('Circular prerequisite: ' + key)
            if key not in self.skills:
                raise ValueError('Unknown prerequisite: ' + key)
            if key in done:
                return
            skill = self.skills[key]
            if not all((skill.id, skill.title, skill.area, skill.topic)):
                raise ValueError('Incomplete skill: ' + key)
            for other in skill.prerequisites:
                visit(other, ancestors + (key,))
            done.add(key)

        for key in self.skills:
            visit(key, ())

        for form in self.forms.values():
            validate_form(form, self.skills, specification)
            self.prerequisites(form.id)

        return True

    def select(self, tier=None, grade=None, calculator=None,
               topic=None, skill=None, spec=None):
        """Find classified forms. Planned forms are included for auditing."""
        if tier not in (None, 'foundation', 'higher'):
            raise ValueError('Unknown tier')
        if calculator not in (None, CALC, NON_CALC, EITHER):
            raise ValueError('Unknown calculator mode')

        grades = interval(grade) if grade is not None else None
        if grades and not 1 <= grades[0] <= grades[1] <= 9:
            raise ValueError('Invalid grade range')

        selected = []
        for form in self.forms.values():
            if tier and tier not in form.tiers:
                continue
            if grades and (
                form.grades[1] < grades[0] or form.grades[0] > grades[1]
            ):
                continue
            if calculator and form.calculator not in (calculator, EITHER):
                continue
            if topic and self.skills[form.skill].topic != topic:
                continue
            if skill and form.skill != skill:
                continue
            if spec and spec not in form.specification:
                continue
            selected.append(form)

        return tuple(selected)