"""Laws of indices v2: integer indices (stages 1-16), fractional indices
(17-27) and common-base equations (28-31).

Role: generate · Part of: questionbank/indices · Pure

Built to docs/INDICES_TEACHING_PLAN.txt (teacher reviewed 18 Dec). Every
law is first met with numbers written out in full, then with letters,
then with coefficients. New meanings are derived the teacher's way: name
the value, apply a rule already known, then solve (x = 2⁻³, so
x × 2³ = 2⁰ = 1). Correction questions sit beside the teaching they test.

Each stage builder takes rng (None gives the authored Set A) and returns
four questions: prompt lines (words and maths), a result, a solution
(maths, words) for explain questions, teaching steps, and a private
indices_model. tests/smoke_indices.py re-reads every displayed given and
answer with SymPy and checks the teaching sequence.

Notation: integer indices are true superscripts (2⁵, a⁻³, 3ⁿ); the
Studio paper prints them as Typst powers.
"""

from fractions import Fraction
from math import gcd

from . import indices_plan as plan
from . import ladder_kit
from .expanding_questions import maths, words
from .probability_work import chosen


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION
SAME_STAGES = plan.SAME_STAGES


# ---- Settings (editable) ---------------------------------------------

NAMES = ("Jo", "Kai", "Sam", "Ali", "Priya", "Bea")
LETTERS = "abxy"
COUNT_WORDS = {2: "two", 3: "three", 4: "four"}
SHARES = {2: "half", 3: "a third", 10: "a tenth"}       # stage 14 pattern
MANY_BASES = ((64, (2, 4, 8)), (256, (2, 4, 16)), (729, (3, 9, 27)))


# ---- Notation -----------------------------------------------------------

SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def need(condition):
    if not condition:
        raise ValueError("Variant rejected")


def sup(index):
    return str(index).translate(SUPERSCRIPT)


def power(base, index):
    """power(2, 5) is 2⁵. Index 1 is hidden: power("a", 1) is a."""
    return str(base) if index == 1 else "%s%s" % (base, sup(index))


def shown(base, index):
    """Like power, but index 1 is written: shown(4, 1) is 4¹."""
    return "%s%s" % (base, sup(index))


def term(coefficient, *letters):
    """term(3, ("a", 2), ("b", 1)) is 3a²b."""
    head = "" if coefficient == 1 else str(coefficient)
    return head + "".join(power(letter, index) for letter, index in letters)


def product(base, count):
    """product(5, 3) is 5 × 5 × 5."""
    return " × ".join([str(base)] * count)


def raised(inside, index):
    """raised("2³", 2) is (2³)²."""
    return "(%s)%s" % (inside, sup(index))


def fraction(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    return "%d/%d" % (value.numerator, value.denominator)


def index_of(value, base):
    """index_of(64, 4) is 3."""
    index = 0
    while value > 1:
        need(value % base == 0)
        value //= base
        index += 1
    return index


def item(code, prompt, result, checks, steps, solution=None, claims=(),
         shapes=(), working=(), **extra):
    """One question.

    checks    (given, answer) pairs as displayed: equal, the given shown in
              the prompt, the answer shown in the result or solution
    claims    statements that must be false (the corrections)
    shapes    (answer, shape): "power:2", "integer", "fraction",
              "monomial", "product:y"
    working   (a, b) pairs from the working that must be equal
    """
    model = dict(checks=[list(c) for c in checks], claims=list(claims),
                 shapes=[list(s) for s in shapes],
                 working=[list(w) for w in working], **extra)
    q = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": checks[0][0] if checks else extra.get("given", prompt[-1]),
        "prompt": list(prompt),
        "result": result,
        "indices_model": model,
        "teaching_steps": list(steps),
    }
    if solution is not None:
        q["solution"] = list(solution)
    return q


def explain(name, noun="answer"):
    return "Explain %s's mistake. Then give the correct %s." % (name, noun)


# ---- A. What a power means ----------------------------------------------

def what_a_power_means(rng):
    if rng is None:
        (b1, n1), (b2, n2), (b3, n3), (b4, n4) = (2, 5), (5, 3), (3, 4), (2, 3)
        name = "Jo"
    else:
        b1, n1 = rng.randint(2, 9), rng.randint(4, 6)
        b2, n2 = rng.randint(2, 9), rng.randint(2, 4)
        b3, n3 = rng.randint(2, 9), rng.randint(3, 4)
        b4, n4 = rng.randint(2, 6), rng.randint(2, 4)
        name = rng.choice(NAMES)
        need(max(b2 ** n2, b3 ** n3, b4 ** n4) <= 1000)
        need(len({(b1, n1), (b2, n2), (b3, n3), (b4, n4)}) == 4)
    need(b4 ** n4 != b4 * n4)

    q1 = item("indices.notation",
              ["Write this as a power of %d." % b1, product(b1, n1)],
              power(b1, n1), [(product(b1, n1), power(b1, n1))],
              [words("Count how many %ds are multiplied: %d." % (b1, n1)),
               maths(power(b1, n1))],
              shapes=[(power(b1, n1), "power:%d" % b1)])

    long2, value2 = product(b2, n2), b2 ** n2
    q2 = item("indices.notation",
              ["Write this power as a multiplication. Then work out its "
               "value.", power(b2, n2)],
              "%s = %d" % (long2, value2),
              [(power(b2, n2), long2), (power(b2, n2), str(value2))],
              [words("The index %d says how many %ds are multiplied."
                     % (n2, b2)), maths(long2), maths(str(value2))])

    value3 = b3 ** n3
    q3 = item("indices.notation",
              ["Work out the value of this power.", power(b3, n3)],
              str(value3), [(power(b3, n3), str(value3))],
              [maths(product(b3, n3)), maths(str(value3))],
              shapes=[(str(value3), "integer")])

    p4, value4 = power(b4, n4), b4 ** n4
    claim = "%s = %d" % (p4, b4 * n4)
    right = "%s = %d" % (p4, value4)
    q4 = item("indices.error",
              ["%s says" % name, claim, explain(name, "value")],
              right, [(p4, str(value4))],
              [words("%s means %s." % (p4, product(b4, n4))), maths(right)],
              solution=[right, "%s multiplied %d by %d. %s means %s, which "
                               "is %d." % (name, b4, n4, p4,
                                           product(b4, n4), value4)],
              claims=[claim])
    return [q1, q2, q3, q4]


def numbers_as_powers(rng):
    if rng is None:
        simple = [(2, 3), (3, 4), (10, 3)]
        many, bases = MANY_BASES[0]
    else:
        second = rng.choice((3, 5, 6, 7))
        simple = [(2, rng.randint(3, 6)), (second, rng.randint(2, 5)),
                  (10, rng.randint(2, 6))]
        need(second ** simple[1][1] <= 400)
        many, bases = rng.choice(MANY_BASES)
        need(2 ** simple[0][1] != many)

    rows = []
    for base, index in simple:
        value = base ** index
        answer = power(base, index)
        rows.append(item(
            "indices.as_power",
            ["Write %d as a power of %d." % (value, base)],
            answer, [(str(value), answer)],
            [words("Multiply %ds until you reach %d." % (base, value)),
             maths("%s = %d" % (product(base, index), value)),
             maths(answer)],
            shapes=[(answer, "power:%d" % base)]))

    answers = [power(base, index_of(many, base)) for base in bases]
    rows.append(item(
        "indices.as_power",
        ["Write %d as a power of %d, as a power of %d and as a power of %d."
         % ((many,) + tuple(bases))],
        ", ".join(answers), [(str(many), a) for a in answers],
        [words("One number can be a power of several different bases."),
         maths(", ".join(answers))],
        shapes=[(a, "power:%d" % b) for a, b in zip(answers, bases)]))
    return rows


def powers_with_letters(rng):
    if rng is None:
        (l1, n1), (l2, n2), (c3, l3, n3) = ("a", 4), ("y", 5), (3, "x", 3)
        k4, l4, name = 3, "x", "Sam"
    else:
        l1, l2, l3 = rng.sample(LETTERS, 3)
        n1, n2 = rng.randint(3, 6), rng.randint(3, 6)
        c3, n3 = rng.randint(2, 9), rng.randint(2, 4)
        k4, l4, name = rng.randint(2, 4), rng.choice(LETTERS), rng.choice(NAMES)

    q1 = item("indices.letters",
              ["Write this as a power of %s." % l1, product(l1, n1)],
              power(l1, n1), [(product(l1, n1), power(l1, n1))],
              [words("Count the letters multiplied together: %d." % n1),
               maths(power(l1, n1))],
              shapes=[(power(l1, n1), "power:%s" % l1)])

    q2 = item("indices.letters",
              ["Write this power as a multiplication.", power(l2, n2)],
              product(l2, n2), [(power(l2, n2), product(l2, n2))],
              [words("The index says how many times the letter is "
                     "multiplied."), maths(product(l2, n2))],
              shapes=[(product(l2, n2), "product:%s" % l2)])

    given3 = "%d × %s" % (c3, product(l3, n3))
    answer3 = term(c3, (l3, n3))
    q3 = item("indices.letters",
              ["Write this as simply as possible.", given3],
              answer3, [(given3, answer3)],
              [words("The number stays in front. Only the letter becomes a "
                     "power."), maths(answer3)],
              shapes=[(answer3, "monomial")])

    added = " + ".join([l4] * k4)
    claim = "%s = %s" % (added, power(l4, k4))
    right = "%s = %d%s" % (added, k4, l4)
    q4 = item("indices.error",
              ["%s writes" % name, claim, explain(name)],
              right, [(added, "%d%s" % (k4, l4))],
              [words("Adding the same letter counts how many there are."),
               maths(right)],
              solution=[right, "Adding %s %d times gives %d%s. %s means %s, "
                               "which is a multiplication."
                        % (l4, k4, k4, l4, power(l4, k4), product(l4, k4))],
              claims=[claim])
    return [q1, q2, q3, q4]


# ---- B. Multiplying powers ----------------------------------------------

def multiplying_numbers(rng):
    if rng is None:
        (b1, m1, n1), (b2, m2, n2) = (2, 3, 4), (5, 2, 3)
        (b3, m3, n3), (b4, n4) = (3, 4, 5), (7, 3)
    else:
        b1, b2, b3, b4 = rng.sample(range(2, 10), 4)
        m1, n1 = rng.randint(2, 4), rng.randint(2, 4)
        m2, n2 = rng.randint(2, 3), rng.randint(2, 4)
        m3, n3 = rng.randint(2, 9), rng.randint(2, 9)
        n4 = rng.randint(2, 9)
        need(m1 + n1 <= 7 and m2 + n2 <= 7 and m3 + n3 <= 15)

    rows = []
    for base, m, n in ((b1, m1, n1), (b2, m2, n2)):
        given = "%s × %s" % (power(base, m), power(base, n))
        answer = power(base, m + n)
        long = "(%s) × (%s)" % (product(base, m), product(base, n))
        rows.append(item(
            "indices.multiply",
            ["Write this as one long multiplication of %ds. Then write it "
             "as a single power of %d." % (base, base), given],
            "%s = %s" % (long, answer), [(given, answer)],
            [maths(long), words("Count them: %d + %d = %d." % (m, n, m + n)),
             maths(answer)],
            shapes=[(answer, "power:%d" % base)], working=[(long, answer)]))

    given3 = "%s × %s" % (power(b3, m3), power(b3, n3))
    answer3 = power(b3, m3 + n3)
    rows.append(item(
        "indices.multiply",
        ["Write this as a single power of %d." % b3, given3],
        answer3, [(given3, answer3)],
        [words("Add the indices: %d + %d = %d." % (m3, n3, m3 + n3)),
         maths(answer3)],
        shapes=[(answer3, "power:%d" % b3)]))

    given4 = "%d × %s" % (b4, power(b4, n4))
    answer4 = power(b4, n4 + 1)
    rows.append(item(
        "indices.multiply",
        ["Write this as a single power of %d." % b4, given4],
        answer4, [(given4, answer4)],
        [words("%d on its own is %s." % (b4, shown(b4, 1))),
         maths("%s × %s = %s" % (shown(b4, 1), power(b4, n4), answer4))],
        shapes=[(answer4, "power:%d" % b4)]))
    return rows


def multiplying_letters(rng):
    if rng is None:
        (l1, m1, n1), (l2, m2), (l3, i3) = ("a", 3, 4), ("x", 5), ("y", (2, 3, 4))
        b4, m4, n4, name = 2, 3, 4, "Kai"
    else:
        l1, l2, l3 = rng.sample(LETTERS, 3)
        m1, n1, m2 = rng.randint(2, 9), rng.randint(2, 9), rng.randint(2, 9)
        i3 = tuple(rng.randint(2, 6) for _ in range(3))
        b4, m4, n4 = rng.randint(2, 5), rng.randint(2, 6), rng.randint(2, 6)
        name = rng.choice(NAMES)

    given1 = "%s × %s" % (power(l1, m1), power(l1, n1))
    q1 = item("indices.multiply", ["Simplify.", given1], power(l1, m1 + n1),
              [(given1, power(l1, m1 + n1))],
              [words("Keep the base. Add the indices."),
               maths(power(l1, m1 + n1))],
              shapes=[(power(l1, m1 + n1), "power:%s" % l1)])

    given2 = "%s × %s" % (power(l2, m2), l2)
    q2 = item("indices.multiply", ["Simplify.", given2], power(l2, m2 + 1),
              [(given2, power(l2, m2 + 1))],
              [words("%s on its own is %s." % (l2, shown(l2, 1))),
               maths(power(l2, m2 + 1))],
              shapes=[(power(l2, m2 + 1), "power:%s" % l2)])

    given3 = " × ".join(power(l3, i) for i in i3)
    q3 = item("indices.multiply", ["Simplify.", given3], power(l3, sum(i3)),
              [(given3, power(l3, sum(i3)))],
              [words("Add all three indices."), maths(power(l3, sum(i3)))],
              shapes=[(power(l3, sum(i3)), "power:%s" % l3)])

    given4 = "%s × %s" % (power(b4, m4), power(b4, n4))
    claim = "%s = %s" % (given4, power(b4 * b4, m4 + n4))
    right = "%s = %s" % (given4, power(b4, m4 + n4))
    q4 = item("indices.error", ["%s writes" % name, claim, explain(name)],
              right, [(given4, power(b4, m4 + n4))],
              [words("The base stays the same."), maths(right)],
              solution=[right, "%s changed the base to %d. The base stays %d; "
                               "only the indices are added: %d + %d = %d."
                        % (name, b4 * b4, b4, m4, n4, m4 + n4)],
              claims=[claim])
    return [q1, q2, q3, q4]


def multiplying_coefficients(rng):
    if rng is None:
        c1, l1, m1, d1, n1 = 3, "a", 2, 4, 5
        c2, l2, m2, d2 = 2, "x", 3, 5
        c3, l3, m3, d3, k3, n3 = 2, "a", 3, 3, "b", 2
        c4, l4, m4, d4, n4, name = 2, "x", 3, 4, 2, "Priya"
    else:
        l1, l2, l4 = (rng.choice(LETTERS) for _ in range(3))
        l3, k3 = rng.sample(LETTERS, 2)
        c1, d1, c2, d2, c3, d3, c4, d4 = (rng.randint(2, 6) for _ in range(8))
        m1, n1, m2, m3, n3 = (rng.randint(2, 6) for _ in range(5))
        m4, n4 = rng.randint(2, 5), rng.randint(2, 5)
        name = rng.choice(NAMES)
    need(m4 * n4 != m4 + n4)

    rows = []
    given1 = "%s × %s" % (term(c1, (l1, m1)), term(d1, (l1, n1)))
    answer1 = term(c1 * d1, (l1, m1 + n1))
    rows.append(item("indices.coefficients", ["Simplify.", given1], answer1,
                     [(given1, answer1)],
                     [words("Multiply the numbers: %d × %d = %d. Add the "
                            "indices: %d + %d = %d." % (c1, d1, c1 * d1, m1,
                                                        n1, m1 + n1)),
                      maths(answer1)],
                     shapes=[(answer1, "monomial")]))

    given2 = "%s × %s" % (term(c2, (l2, m2)), term(d2, (l2, 1)))
    answer2 = term(c2 * d2, (l2, m2 + 1))
    rows.append(item("indices.coefficients", ["Simplify.", given2], answer2,
                     [(given2, answer2)],
                     [words("%s is %d%s." % (term(d2, (l2, 1)), d2,
                                             shown(l2, 1))), maths(answer2)],
                     shapes=[(answer2, "monomial")]))

    given3 = "%s × %s" % (term(c3, (l3, m3)), term(d3, (k3, n3)))
    answer3 = term(c3 * d3, (l3, m3), (k3, n3))
    rows.append(item("indices.coefficients", ["Simplify.", given3], answer3,
                     [(given3, answer3)],
                     [words("Different letters stay separate."),
                      maths(answer3)],
                     shapes=[(answer3, "monomial")]))

    given4 = "%s × %s" % (term(c4, (l4, m4)), term(d4, (l4, n4)))
    claim = "%s = %s" % (given4, term(c4 * d4, (l4, m4 * n4)))
    right = "%s = %s" % (given4, term(c4 * d4, (l4, m4 + n4)))
    rows.append(item("indices.error",
                     ["%s writes" % name, claim,
                      "Find the mistake and correct it."],
                     right, [(given4, term(c4 * d4, (l4, m4 + n4)))],
                     [words("Multiply the numbers, add the indices."),
                      maths(right)],
                     solution=[right, "%s multiplied the indices. They should "
                                      "be added: %d + %d = %d."
                               % (name, m4, n4, m4 + n4)],
                     claims=[claim]))
    return rows


# ---- C. Dividing powers and the zero index ------------------------------

def dividing_numbers(rng):
    if rng is None:
        (b1, m1, n1), (b2, m2, n2) = (2, 5, 2), (3, 6, 2)
        (b3, m3), (b4, m4, n4) = (5, 7), (4, 6, 2)
    else:
        b1, b2, b3, b4 = rng.sample(range(2, 10), 4)
        m1, m2 = rng.randint(4, 6), rng.randint(4, 6)
        n1, n2 = rng.randint(2, m1 - 2), rng.randint(2, m2 - 2)
        m3 = rng.randint(3, 9)
        m4 = rng.randint(4, 8)
        n4 = rng.randint(2, m4 - 2)

    rows = []
    for base, m, n in ((b1, m1, n1), (b2, m2, n2)):
        given = "%s ÷ %s" % (power(base, m), power(base, n))
        answer = power(base, m - n)
        long = "(%s)/(%s)" % (product(base, m), product(base, n))
        rows.append(item(
            "indices.divide",
            ["Write this as a fraction with the %ds written out. Cancel, "
             "then write the answer as a single power of %d." % (base, base),
             given],
            "%s = %s" % (long, answer), [(given, answer)],
            [maths(long), words("%d of the %ds cancel, leaving %d - %d = %d."
                                % (n, base, m, n, m - n)), maths(answer)],
            shapes=[(answer, "power:%d" % base)], working=[(long, answer)]))

    given3 = "%s ÷ %d" % (power(b3, m3), b3)
    answer3 = power(b3, m3 - 1)
    rows.append(item(
        "indices.divide", ["Write this as a single power of %d." % b3, given3],
        answer3, [(given3, answer3)],
        [words("%d on its own is %s." % (b3, shown(b3, 1))), maths(answer3)],
        shapes=[(answer3, "power:%d" % b3)]))

    times = "%s × %s" % (power(b4, m4), power(b4, n4))
    divide = "%s ÷ %s" % (power(b4, m4), power(b4, n4))
    rows.append(item(
        "indices.divide",
        ["Write each of these as a single power of %d." % b4, times, divide],
        "%s, %s" % (power(b4, m4 + n4), power(b4, m4 - n4)),
        [(times, power(b4, m4 + n4)), (divide, power(b4, m4 - n4))],
        [words("Multiplying adds the indices. Dividing subtracts them."),
         maths("%s, %s" % (power(b4, m4 + n4), power(b4, m4 - n4)))],
        shapes=[(power(b4, m4 + n4), "power:%d" % b4),
                (power(b4, m4 - n4), "power:%d" % b4)]))
    return rows


def dividing_letters(rng):
    if rng is None:
        l1, m1, n1 = "a", 7, 3
        q2, d2, l2, m2, n2 = 4, 3, "x", 5, 2
        q3, d3, l3, m3 = 4, 5, "y", 6
        l4, n4, k4, name = "x", 2, 4, "Bea"
    else:
        l1, l2, l3, l4 = (rng.choice(LETTERS) for _ in range(4))
        m1 = rng.randint(4, 9)
        n1 = rng.randint(2, m1 - 2)
        q2, d2 = rng.randint(2, 6), rng.randint(2, 5)
        m2 = rng.randint(4, 9)
        n2 = rng.randint(2, m2 - 2)
        q3, d3, m3 = rng.randint(2, 6), rng.randint(2, 5), rng.randint(3, 9)
        n4, k4, name = rng.randint(2, 4), rng.randint(2, 5), rng.choice(NAMES)
    m4 = n4 * k4
    need(k4 != m4 - n4)

    given1 = "%s ÷ %s" % (power(l1, m1), power(l1, n1))
    q1 = item("indices.divide", ["Simplify.", given1], power(l1, m1 - n1),
              [(given1, power(l1, m1 - n1))],
              [words("Subtract the indices: %d - %d = %d." % (m1, n1, m1 - n1)),
               maths(power(l1, m1 - n1))],
              shapes=[(power(l1, m1 - n1), "power:%s" % l1)])

    given2 = "%s ÷ %s" % (term(q2 * d2, (l2, m2)), term(d2, (l2, n2)))
    answer2 = term(q2, (l2, m2 - n2))
    q2_ = item("indices.coefficients", ["Simplify.", given2], answer2,
               [(given2, answer2)],
               [words("Divide the numbers: %d ÷ %d = %d. Subtract the "
                      "indices." % (q2 * d2, d2, q2)), maths(answer2)],
               shapes=[(answer2, "monomial")])

    given3 = "%s ÷ %s" % (term(q3 * d3, (l3, m3)), term(d3, (l3, 1)))
    answer3 = term(q3, (l3, m3 - 1))
    q3_ = item("indices.coefficients", ["Simplify.", given3], answer3,
               [(given3, answer3)],
               [words("%s is %d%s." % (term(d3, (l3, 1)), d3, shown(l3, 1))),
                maths(answer3)],
               shapes=[(answer3, "monomial")])

    given4 = "%s ÷ %s" % (power(l4, m4), power(l4, n4))
    claim = "%s = %s" % (given4, power(l4, k4))
    right = "%s = %s" % (given4, power(l4, m4 - n4))
    q4 = item("indices.error", ["%s writes" % name, claim, explain(name)],
              right, [(given4, power(l4, m4 - n4))],
              [words("Subtract the indices."), maths(right)],
              solution=[right, "%s divided the indices. They should be "
                               "subtracted: %d - %d = %d."
                        % (name, m4, n4, m4 - n4)],
              claims=[claim])
    return [q1, q2_, q3_, q4]


def zero_index(rng):
    if rng is None:
        b1, n1, b3, b4, name = 3, 4, 4, 6, "Jo"
    else:
        b1, n1 = rng.randint(2, 9), rng.randint(2, 6)
        b3, b4 = rng.randint(2, 9), rng.randint(2, 12)
        name = rng.choice(NAMES)
        need(b3 != b1)

    given = "%s ÷ %s" % (power(b1, n1), power(b1, n1))
    zero = shown(b1, 0)
    q1 = item("indices.zero", ["Work out the value of this division.", given],
              "1", [(given, "1")],
              [words("Any non-zero number divided by itself is 1."),
               maths("1")],
              shapes=[("1", "integer")])

    q2 = item("indices.zero",
              ["Now write the same division as a single power of %d, using "
               "the division rule." % b1, given,
               "What does this tell you about %s?" % zero],
              "%s = 1" % zero, [(given, zero), (zero, "1")],
              [maths("%s = %s" % (given, zero)),
               words("The question before showed the division equals 1."),
               maths("%s = 1" % zero)],
              solution=["%s = 1" % zero,
                        "The division rule gives %d - %d = 0, so the answer "
                        "is %s. The same division equals 1, so %s = 1."
                        % (n1, n1, zero, zero)])

    given3 = "%s + %s" % (shown(b3, 0), shown(b3, 1))
    q3 = item("indices.zero", ["Work out the value.", given3], str(1 + b3),
              [(given3, str(1 + b3))],
              [maths("1 + %d" % b3), maths(str(1 + b3))],
              shapes=[(str(1 + b3), "integer")])

    claim = "%s = 0" % shown(b4, 0)
    right = "%s = 1" % shown(b4, 0)
    q4 = item("indices.error", ["%s says" % name, claim,
                                "Explain why %s is wrong." % name],
              right, [(shown(b4, 0), "1")],
              [maths("%s ÷ %s = 1" % (power(b4, 2), power(b4, 2))),
               maths(right)],
              solution=[right, "%s ÷ %s = 1, and by the division rule it is "
                               "also %s. A power of 0 is 1, not 0."
                        % (power(b4, 2), power(b4, 2), shown(b4, 0))],
              claims=[claim])
    return [q1, q2, q3, q4]


# ---- D. Powers of powers ------------------------------------------------

def power_of_power(rng):
    if rng is None:
        (b1, m1, n1), (b2, m2, n2) = (2, 3, 2), (5, 2, 4)
        (l3, m3, n3), (l4, m4, n4) = ("a", 4, 3), ("x", 2, 5)
    else:
        b1, b2 = rng.sample(range(2, 10), 2)
        m1, n1 = rng.randint(2, 4), rng.randint(2, 3)
        m2, n2 = rng.randint(2, 5), rng.randint(3, 4)
        l3, l4 = rng.sample(LETTERS, 2)
        m3, n3 = rng.randint(2, 6), rng.randint(2, 5)
        m4, n4 = rng.randint(2, 6), rng.randint(2, 6)
    need(m4 * n4 != m4 + n4)

    rows = []
    for base, m, n in ((b1, m1, n1), (b2, m2, n2)):
        given = raised(power(base, m), n)
        long = " × ".join([power(base, m)] * n)
        answer = power(base, m * n)
        rows.append(item(
            "indices.power",
            ["Write this as a multiplication of %s powers. Then write it as "
             "a single power of %d." % (COUNT_WORDS[n], base), given],
            "%s = %s" % (long, answer), [(given, answer)],
            [maths(long), words("Add the indices: %s = %d."
                                % (" + ".join([str(m)] * n), m * n)),
             maths(answer)],
            shapes=[(answer, "power:%d" % base)], working=[(long, answer)]))

    given3 = raised(power(l3, m3), n3)
    rows.append(item("indices.power", ["Simplify.", given3], power(l3, m3 * n3),
                     [(given3, power(l3, m3 * n3))],
                     [words("Multiply the indices: %d × %d = %d."
                            % (m3, n3, m3 * n3)), maths(power(l3, m3 * n3))],
                     shapes=[(power(l3, m3 * n3), "power:%s" % l3)]))

    bracket = raised(power(l4, m4), n4)
    times = "%s × %s" % (power(l4, m4), power(l4, n4))
    rows.append(item(
        "indices.power", ["Simplify each expression.", bracket, times],
        "%s, %s" % (power(l4, m4 * n4), power(l4, m4 + n4)),
        [(bracket, power(l4, m4 * n4)), (times, power(l4, m4 + n4))],
        [words("A power of a power multiplies the indices. Multiplying "
               "powers adds them."),
         maths("%s, %s" % (power(l4, m4 * n4), power(l4, m4 + n4)))],
        shapes=[(power(l4, m4 * n4), "power:%s" % l4),
                (power(l4, m4 + n4), "power:%s" % l4)]))
    return rows


def bracket_to_power(rng):
    if rng is None:
        p1, r1 = 2, 5
        c2, l2 = 3, "a"
        c3, l3, m3, n3 = 2, "x", 3, 4
        c4, l4, m4, n4, name = 3, "y", 2, 3, "Sam"
    else:
        p1, r1 = rng.sample(range(2, 7), 2)
        c2, l2 = rng.randint(2, 6), rng.choice(LETTERS)
        c3, l3 = rng.randint(2, 3), rng.choice(LETTERS)
        m3, n3 = rng.randint(2, 4), rng.randint(2, 4)
        c4, l4 = rng.randint(2, 4), rng.choice(LETTERS)
        m4, n4 = rng.randint(2, 4), rng.randint(2, 3)
        name = rng.choice(NAMES)
        need(c3 ** n3 <= 81 and c4 ** n4 <= 64)
        need((c3, l3, m3, n3) != (c4, l4, m4, n4))

    left = "(%d × %d)%s" % (p1, r1, sup(2))
    right_side = "%s × %s" % (shown(p1, 2), shown(r1, 2))
    value = (p1 * r1) ** 2
    worked = "%s = %s = %d" % (left, shown(p1 * r1, 2), value)
    q1 = item("indices.coefficients",
              ["Show that the two sides are equal by working out each side.",
               "%s = %s" % (left, right_side)],
              worked, [(left, str(value)), (right_side, str(value))],
              [maths(worked),
               maths("%s = %d × %d = %d" % (right_side, p1 ** 2, r1 ** 2,
                                            value))],
              solution=[worked, "%s = %d × %d = %d as well, so both sides are "
                                "equal." % (right_side, p1 ** 2, r1 ** 2,
                                            value)])

    given2 = raised("%d%s" % (c2, l2), 2)
    answer2 = term(c2 * c2, (l2, 2))
    q2 = item("indices.coefficients",
              ["Write this as a multiplication. Then simplify.", given2],
              "%d%s × %d%s = %s" % (c2, l2, c2, l2, answer2),
              [(given2, answer2)],
              [maths("%d%s × %d%s" % (c2, l2, c2, l2)), maths(answer2)],
              shapes=[(answer2, "monomial")])

    given3 = raised(term(c3, (l3, m3)), n3)
    answer3 = term(c3 ** n3, (l3, m3 * n3))
    q3 = item("indices.coefficients", ["Simplify.", given3], answer3,
              [(given3, answer3)],
              [words("Raise the number to the power: %s = %d. Multiply the "
                     "indices." % (shown(c3, n3), c3 ** n3)), maths(answer3)],
              shapes=[(answer3, "monomial")])

    given4 = raised(term(c4, (l4, m4)), n4)
    claim = "%s = %s" % (given4, term(c4, (l4, m4 * n4)))
    right = "%s = %s" % (given4, term(c4 ** n4, (l4, m4 * n4)))
    q4 = item("indices.error",
              ["%s writes" % name, claim, "Find the mistake and correct it."],
              right, [(given4, term(c4 ** n4, (l4, m4 * n4)))],
              [words("The power applies to the number as well."),
               maths(right)],
              solution=[right, "The power %d applies to the %d as well: %s = "
                               "%d." % (n4, c4, shown(c4, n4), c4 ** n4)],
              claims=[claim])
    return [q1, q2, q3, q4]


# ---- E. Choosing and combining rules ------------------------------------

LAW_REASONS = {
    "add": "Add the indices: powers of the same base are multiplied.",
    "subtract": "Subtract the indices: powers of the same base are divided.",
    "multiply": "Multiply the indices: a power is raised to a power.",
}


def which_rule(rng):
    if rng is None:
        letter = "x"
        laws = ("add", "multiply", "subtract")
        add, multiply, subtract = (4, 6), (4, 3), (9, 3)
        last = (3, 2, "+")
    else:
        letter = rng.choice(LETTERS)
        laws = tuple(rng.sample(("add", "multiply", "subtract"), 3))
        add = (rng.randint(2, 9), rng.randint(2, 9))
        multiply = (rng.randint(2, 5), rng.randint(2, 5))
        top = rng.randint(5, 12)
        subtract = (top, rng.randint(2, top - 2))
        m, n = rng.sample(range(2, 7), 2)
        last = (max(m, n), min(m, n), rng.choice("+-"))
    need(multiply[0] * multiply[1] != sum(multiply))

    def expression(law):
        if law == "add":
            return ("%s × %s" % (power(letter, add[0]), power(letter, add[1])),
                    power(letter, sum(add)))
        if law == "subtract":
            return ("%s ÷ %s" % (power(letter, subtract[0]),
                                 power(letter, subtract[1])),
                    power(letter, subtract[0] - subtract[1]))
        return (raised(power(letter, multiply[0]), multiply[1]),
                power(letter, multiply[0] * multiply[1]))

    rows = []
    for law in laws:
        given, answer = expression(law)
        rows.append(item(
            "indices.which_law",
            ["Do you add, subtract or multiply the indices? Then simplify.",
             given],
            answer, [(given, answer)],
            [words(LAW_REASONS[law]), maths(answer)],
            solution=[answer, LAW_REASONS[law]],
            shapes=[(answer, "power:%s" % letter)], law=law, given=given))

    given4 = "%s %s %s" % (power(letter, last[0]), last[2],
                           power(letter, last[1]))
    reason = ("The index laws are for multiplying and dividing powers. %s and "
              "%s are unlike terms, so %s cannot be simplified."
              % (power(letter, last[0]), power(letter, last[1]), given4))
    rows.append(item(
        "indices.which_law",
        ["Can this be simplified using an index law? Explain.", given4],
        "No.", [], [words(reason)], solution=["No.", reason],
        law="none", given=given4))
    return rows


def combining_rules(rng):
    if rng is None:
        l1, (m1, n1, k1) = "a", (3, 5, 2)
        l2, (m2, n2, k2) = "x", (2, 3, 4)
        l3, (c1, m3, c2, n3, c3, k3) = "a", (6, 5, 2, 3, 4, 2)
        l4, (m4, n4) = "x", (3, 2)
        first, second, first_right = "Ali", "Kai", False
    else:
        l1, l2, l3, l4 = (rng.choice(LETTERS) for _ in range(4))
        m1, n1 = rng.randint(2, 6), rng.randint(2, 6)
        k1 = rng.randint(2, m1 + n1 - 2)
        m2, n2, k2 = rng.randint(2, 4), rng.randint(2, 3), rng.randint(2, 5)
        c1, c2, c3 = rng.randint(2, 8), rng.randint(2, 8), rng.randint(2, 8)
        need((c1 * c2) % c3 == 0 and c1 * c2 // c3 >= 2 and c3 not in (c1, c2))
        m3, n3 = rng.randint(2, 6), rng.randint(2, 6)
        k3 = rng.randint(2, m3 + n3 - 2)
        m4, n4 = rng.randint(2, 4), rng.randint(2, 3)
        first, second = rng.sample(NAMES, 2)
        first_right = rng.random() < 0.5

    given1 = "(%s × %s) ÷ %s" % (power(l1, m1), power(l1, n1), power(l1, k1))
    answer1 = power(l1, m1 + n1 - k1)
    q1 = item("indices.combined", ["Simplify.", given1], answer1,
              [(given1, answer1)],
              [maths("%s ÷ %s" % (power(l1, m1 + n1), power(l1, k1))),
               maths(answer1)],
              shapes=[(answer1, "power:%s" % l1)],
              working=[(given1, "%s ÷ %s" % (power(l1, m1 + n1),
                                             power(l1, k1)))])

    given2 = "%s × %s" % (raised(power(l2, m2), n2), power(l2, k2))
    answer2 = power(l2, m2 * n2 + k2)
    q2 = item("indices.combined", ["Simplify.", given2], answer2,
              [(given2, answer2)],
              [maths("%s × %s" % (power(l2, m2 * n2), power(l2, k2))),
               maths(answer2)],
              shapes=[(answer2, "power:%s" % l2)])

    given3 = "%s × %s ÷ %s" % (term(c1, (l3, m3)), term(c2, (l3, n3)),
                               term(c3, (l3, k3)))
    answer3 = term(c1 * c2 // c3, (l3, m3 + n3 - k3))
    q3 = item("indices.combined", ["Simplify.", given3], answer3,
              [(given3, answer3)],
              [words("Numbers: %d × %d ÷ %d = %d. Indices: %d + %d - %d = %d."
                     % (c1, c2, c3, c1 * c2 // c3, m3, n3, k3,
                        m3 + n3 - k3)), maths(answer3)],
              shapes=[(answer3, "monomial")])

    given4 = "%s × %s" % (raised(power(l4, m4), n4), l4)
    right, wrong = power(l4, m4 * n4 + 1), power(l4, m4 * n4)
    said = (right, wrong) if first_right else (wrong, right)
    winner, loser = (first, second) if first_right else (second, first)
    reason = ("%s is right. %s = %s, then %s × %s = %s. %s left out the final "
              "%s." % (winner, raised(power(l4, m4), n4), power(l4, m4 * n4),
                       power(l4, m4 * n4), shown(l4, 1), right, loser, l4))
    q4 = item("indices.error",
              ["%s and %s simplify this expression." % (first, second),
               given4,
               "%s gets %s. %s gets %s. Who is right? Explain."
               % (first, said[0], second, said[1])],
              right, [(given4, right)],
              [maths("%s × %s" % (power(l4, m4 * n4), shown(l4, 1))),
               maths(right)],
              solution=[right, reason],
              claims=["%s = %s" % (given4, wrong)])
    return [q1, q2, q3, q4]


# ---- F. Negative indices ------------------------------------------------

def negative_meaning(rng):
    if rng is None:
        base1, (b2, n2), (b3, n3), n4 = 2, (2, 3), (5, 2), 3
    else:
        base1 = rng.choice((2, 3, 10))
        b2, n2 = rng.randint(2, 5), rng.randint(2, 3)
        b3, n3 = rng.randint(2, 9), rng.randint(1, 3)
        n4 = rng.randint(1, 4)
        need(b2 ** n2 <= 125 and b3 ** n3 <= 1000 and (b2, n2) != (b3, n3))

    seen = ",   ".join("%s = %d" % (shown(base1, i), base1 ** i)
                       for i in (3, 2, 1, 0))
    asked = ",   ".join("%s = ?" % shown(base1, i) for i in (-1, -2))
    answers = [(shown(base1, -1), fraction(Fraction(1, base1))),
               (shown(base1, -2), fraction(Fraction(1, base1 ** 2)))]
    q1 = item("indices.negative",
              ["Each power of %d is %s of the one before. Continue the "
               "pattern." % (base1, SHARES[base1]), seen + ",   " + asked],
              ",  ".join("%s = %s" % pair for pair in answers), answers,
              [words("Keep dividing by %d." % base1),
               maths(",  ".join("%s = %s" % pair for pair in answers))],
              shapes=[(a, "fraction") for _, a in answers])

    x = shown(b2, -n2)
    partner = power(b2, n2)
    value = b2 ** n2
    answer = fraction(Fraction(1, value))
    q2 = item("indices.negative",
              ["Let x stand for this number:", "x = %s" % x,
               "Use the multiplication rule to write this as a single power "
               "of %d:" % b2, "x × %s" % partner,
               "What does this tell you about x?"],
              "x = %s" % answer, [(x, answer)],
              [maths("x × %s = %s = 1" % (partner, shown(b2, 0))),
               maths("%dx = 1" % value), maths("x = %s" % answer)],
              solution=["x = %s" % answer,
                        "x × %s = %s × %s = %s = 1, so %dx = 1 and x = %s."
                        % (partner, x, partner, shown(b2, 0), value, answer)],
              shapes=[(answer, "fraction")],
              working=[("%s × %s" % (x, partner), "1")])

    given3 = shown(b3, -n3)
    answer3 = fraction(Fraction(1, b3 ** n3))
    q3 = item("indices.negative", ["Write this as a fraction.", given3],
              answer3, [(given3, answer3)],
              [maths("1/%s" % power(b3, n3)), maths(answer3)],
              shapes=[(answer3, "fraction")])

    given4 = shown(10, -n4)
    exact = fraction(Fraction(1, 10 ** n4))
    decimal = "0." + "0" * (n4 - 1) + "1"
    q4 = item("indices.negative",
              ["Write this as a fraction and as a decimal.", given4],
              "%s, %s" % (exact, decimal),
              [(given4, exact), (given4, decimal)],
              [maths("1/%s" % power(10, n4)), maths("%s = %s" % (exact, decimal))],
              shapes=[(exact, "fraction")])
    return [q1, q2, q3, q4]


def negative_with_laws(rng):
    if rng is None:
        (b1, n1), (l2, m2, n2), (l3, n3) = (2, 3), ("a", 2, 5), ("x", 4)
        b4, n4, name = 4, 2, "Kai"
    else:
        b1, n1 = rng.randint(2, 5), rng.randint(2, 4)
        l2, l3 = rng.choice(LETTERS), rng.choice(LETTERS)
        m2 = rng.randint(1, 5)
        n2 = rng.randint(m2 + 2, 9)
        n3 = rng.randint(2, 6)
        b4, n4, name = rng.randint(2, 6), rng.randint(2, 3), rng.choice(NAMES)
        need(b1 ** n1 <= 256)

    given1 = "1/%d" % b1 ** n1
    answer1 = shown(b1, -n1)
    q1 = item("indices.negative", ["Write this as a power of %d." % b1, given1],
              answer1, [(given1, answer1)],
              [maths("1/%s" % power(b1, n1)), maths(answer1)],
              shapes=[(answer1, "power:%d" % b1)])

    given2 = "%s × %s" % (power(l2, m2), shown(l2, -n2))
    answer2 = shown(l2, m2 - n2)
    q2 = item("indices.negative", ["Simplify.", given2], answer2,
              [(given2, answer2)],
              [words("Add the indices: %d + (-%d) = %d." % (m2, n2, m2 - n2)),
               maths(answer2)],
              shapes=[(answer2, "power:%s" % l2)])

    given3 = shown(l3, -n3)
    answer3 = "1/%s" % power(l3, n3)
    q3 = item("indices.negative", ["Write this with a positive index.", given3],
              answer3, [(given3, answer3)],
              [words("A negative index means one over the power."),
               maths(answer3)])

    given4 = shown(b4, -n4)
    claim = "%s = -%d" % (given4, b4 ** n4)
    right = "%s = 1/%d" % (given4, b4 ** n4)
    q4 = item("indices.error", ["%s writes" % name, claim, explain(name)],
              right, [(given4, "1/%d" % b4 ** n4)],
              [maths("%s = 1/%s" % (given4, power(b4, n4))), maths(right)],
              solution=[right, "A negative index means one over the power, "
                               "not a negative number. %s = 1/%s = 1/%d."
                        % (given4, power(b4, n4), b4 ** n4)],
              claims=[claim])
    return [q1, q2, q3, q4]


# ---- G. Foundation review -----------------------------------------------

def foundation_review(rng):
    if rng is None:
        b1, m1, n1 = 2, 3, 2
        b2, m2, n2 = 5, 9, 7
        c3, l3, m3, n3 = 2, "a", 2, 3
        b4, k4, total = 3, 4, 10
    else:
        b1, m1, n1 = rng.randint(2, 5), rng.randint(2, 4), rng.randint(2, 4)
        b2, n2 = rng.randint(2, 9), rng.randint(3, 9)
        m2 = n2 + rng.randint(1, 3)
        c3, l3 = rng.randint(2, 3), rng.choice(LETTERS)
        m3, n3 = rng.randint(2, 4), rng.randint(2, 3)
        b4, k4 = rng.randint(2, 9), rng.randint(2, 8)
        total = k4 + rng.randint(2, 8)
        need(b1 ** (m1 + n1) <= 1000 and b2 ** (m2 - n2) <= 1000)

    given1 = "%s × %s" % (power(b1, m1), power(b1, n1))
    value1 = b1 ** (m1 + n1)
    q1 = item("indices.multiply",
              ["Work out the value. Give your answer as an ordinary number.",
               given1],
              str(value1), [(given1, str(value1))],
              [maths(power(b1, m1 + n1)), maths(str(value1))],
              shapes=[(str(value1), "integer")])

    given2 = "%s ÷ %s" % (power(b2, m2), power(b2, n2))
    value2 = b2 ** (m2 - n2)
    q2 = item("indices.divide",
              ["Work out the value. Give your answer as an ordinary number.",
               given2],
              str(value2), [(given2, str(value2))],
              [maths(power(b2, m2 - n2)), maths(str(value2))],
              shapes=[(str(value2), "integer")])

    given3 = "%s × %s" % (raised(term(c3, (l3, m3)), n3), l3)
    answer3 = term(c3 ** n3, (l3, m3 * n3 + 1))
    q3 = item("indices.coefficients", ["Simplify.", given3], answer3,
              [(given3, answer3)],
              [maths("%s × %s" % (term(c3 ** n3, (l3, m3 * n3)), l3)),
               maths(answer3)],
              shapes=[(answer3, "monomial")])

    equation = "%sⁿ × %s = %s" % (b4, power(b4, k4), power(b4, total))
    n = total - k4
    q4 = item("index_equations.missing", ["Find the value of n.", equation],
              "n = %d" % n, [],
              [words("Adding the indices: n + %d = %d." % (k4, total)),
               maths("n = %d" % n)],
              equation=equation, n=n, given=equation)
    return [q1, q2, q3, q4]


# ---- H. Higher: flipping and fractional indices --------------------------

ROOT_WORDS = {2: "square root", 3: "cube root", 4: "fourth root",
              5: "fifth root"}
POWER_WORDS = {2: "square", 3: "cube"}
# (left base, right value, shared base) for common-base equations
PAIRS = tuple(
    (base ** i, base ** j, base)
    for base, maximum in ((2, 8), (3, 5), (5, 3))
    for i in range(2, maximum + 1)
    for j in range(2, maximum + 1)
    if i != j and j % i != 0
    and Fraction(j, i).denominator <= 5
    and Fraction(j, i).numerator <= 9
)
DIVIDING_PAIRS = tuple(p for p in PAIRS if p[1] % p[0] == 0)


def fi(p, q):
    """The fractional index p/q as written in the data: ^(1/2), ^(-3/2).
    The paper prints ½ and ⅓ as glyphs, others on one line (teacher's
    picks A3 and A2, 18 Dec)."""
    return "^(%s%d/%d)" % ("-" if p < 0 else "", abs(p), q)


def fpow(base, p, q):
    return "%s%s" % (base, fi(p, q))


def operations(p, q):
    """Root first, then power, then flip: the teacher's order."""
    ops = [ROOT_WORDS[q]]
    if abs(p) != 1:
        ops.append(POWER_WORDS[abs(p)])
    if p < 0:
        ops.append("flip")
    return ops


def sentence(ops):
    text = ", then ".join(ops) + "."
    return text[0].upper() + text[1:]


def bracketed(base, p, q):
    """((25^(1/2))³)⁻¹ for 25^(-3/2): root, then power, then flip."""
    text = "(%s)" % fpow(base, 1, q)
    if abs(p) != 1:
        text += sup(abs(p))
        if p < 0:
            text = "(%s)" % text
    if p < 0:
        text += sup(-1)
    return text


def worked(base, p, q, root):
    """One line of brackets (teacher's pick B1):
    ((25^(1/2))³)⁻¹ = (5³)⁻¹ = 125⁻¹ = 1/125."""
    m = abs(p)
    value = root ** m
    parts = [bracketed(base, p, q)]
    if p > 0:
        parts += [power(root, m), str(value)]
    elif m > 1:
        parts += ["(%s)%s" % (power(root, m), sup(-1)), shown(value, -1),
                  "1/%d" % value]
    else:
        parts += [shown(root, -1), "1/%d" % root]
    return " = ".join(parts)


def unit_value(root, q):
    given = fpow(root ** q, 1, q)
    return item("fractional_indices.unit", ["Work out the value.", given],
                str(root), [(given, str(root))],
                [words("A power of 1/%d is the %s." % (q, ROOT_WORDS[q])),
                 maths(str(root))],
                shapes=[(str(root), "integer")])


def solve_item(code, prompt, equation, value, steps, solution=None,
               claims=()):
    text = fraction(value)
    return item(code, prompt, "x = %s" % text, [], steps, solution=solution,
                claims=claims, equation=equation, unknown="x", value=text,
                given=equation)


def flipping(rng):
    if rng is None:
        d1, (d2, n2), (a3, b3), (a4, b4), name = 2, (3, 2), (2, 3), (3, 4), "Bea"
    else:
        d1 = rng.randint(2, 9)
        d2, n2 = rng.randint(2, 5), rng.randint(2, 3)
        a3, b3 = rng.randint(2, 6), rng.randint(3, 7)
        a4, b4 = rng.randint(2, 8), rng.randint(3, 9)
        name = rng.choice(NAMES)
        need(d2 ** n2 <= 125 and d2 != d1)
    need(a3 < b3 and gcd(a3, b3) == 1 and a4 < b4 and gcd(a4, b4) == 1)

    unit = "(1/%d)" % d1
    x = unit + sup(-1)
    q1 = item("indices.negative_fraction_base",
              ["Let x stand for this number:", "x = %s" % x,
               "Use the multiplication rule to write this as a single "
               "power of 1/%d:" % d1, "x × %s%s" % (unit, sup(1)),
               "What does this tell you about x?"],
              "x = %d" % d1, [(x, str(d1))],
              [maths("x × %s%s = %s%s = 1" % (unit, sup(1), unit, sup(0))),
               maths("x = %d" % d1)],
              solution=["x = %d" % d1,
                        "x × 1/%d = %s%s = 1, so x = %d."
                        % (d1, unit, sup(0), d1)],
              working=[("%s × %s%s" % (x, unit, sup(1)), "1")])

    given2 = "(1/%d)%s" % (d2, sup(-n2))
    q2 = item("indices.negative_fraction_base", ["Work out the value.", given2],
              str(d2 ** n2), [(given2, str(d2 ** n2))],
              [words("Flip to %d, then %s it." % (d2, POWER_WORDS[n2])),
               maths(str(d2 ** n2))],
              shapes=[(str(d2 ** n2), "integer")])

    given3 = "(%d/%d)%s" % (a3, b3, sup(-2))
    answer3 = fraction(Fraction(b3, a3) ** 2)
    q3 = item("indices.negative_fraction_base", ["Work out the value.", given3],
              answer3, [(given3, answer3)],
              [words("Flip to %d/%d, then square it." % (b3, a3)),
               maths(answer3)],
              shapes=[(answer3, "fraction")])

    given4 = "(%d/%d)%s" % (a4, b4, sup(-1))
    claim = "%s = -%d/%d" % (given4, a4, b4)
    right = "%s = %d/%d" % (given4, b4, a4)
    q4 = item("indices.error", ["%s writes" % name, claim, explain(name)],
              right, [(given4, "%d/%d" % (b4, a4))],
              [words("The index -1 flips the fraction."), maths(right)],
              solution=[right, "The index -1 flips the fraction; it does not "
                               "make it negative. %d/%d flipped is %d/%d."
                        % (a4, b4, b4, a4)],
              claims=[claim])
    return [q1, q2, q3, q4]


def halves_and_thirds(rng):
    if rng is None:
        r1, r2, r3, r4 = 4, 2, 7, 4
    else:
        r1, r3 = rng.sample(range(2, 13), 2)
        r2, r4 = rng.sample(range(2, 11), 2)
        need(r2 <= 6)

    def derive(root, q):
        base = root ** q
        given = fpow(base, 1, q)
        times = " × ".join(["x"] * q)
        sign = "√" if q == 2 else "∛"
        return item(
            "fractional_indices.unit",
            ["Let x stand for this number:", "x = %s" % given,
             "Use the multiplication rule to write this as a single power "
             "of %d:" % base, times,
             ("Then find the positive solution of this equation:"
              if q == 2 else "Then solve this equation:"),
             "%s = %d" % (shown("x", q), base)],
            "x = %d" % root, [(given, str(root))],
            [maths("%s = %s = %d" % (times, shown(base, 1), base)),
             maths("x = %s%d = %d" % (sign, base, root))],
            solution=["x = %d" % root,
                      "%s = %s = %d, so %s = %d and x = %s%d = %d."
                      % (times, shown(base, 1), base, shown("x", q), base,
                         sign, base, root)],
            working=[(" × ".join([given] * q), str(base))])

    return [derive(r1, 2), derive(r2, 3), unit_value(r3, 2), unit_value(r4, 3)]


def roots_as_powers(rng):
    if rng is None:
        r1, r2, (l3, q3), r4, name = 3, 10, ("x", 2), 5, "Ali"
    else:
        r1, r2 = rng.randint(2, 5), rng.randint(2, 10)
        l3, q3 = rng.choice(LETTERS), rng.choice((2, 3))
        r4, name = rng.randint(3, 12), rng.choice(NAMES)

    given3 = ("√" if q3 == 2 else "∛") + l3
    answer3 = fpow(l3, 1, q3)
    q3_ = item("fractional_indices.unit",
               ["Write this as a power of %s." % l3, given3],
               answer3, [(given3, answer3)],
               [words("The %s is the power 1/%d." % (ROOT_WORDS[q3], q3)),
                maths(answer3)],
               shapes=[(answer3, "power:%s" % l3)])

    base = r4 * r4
    half = "%d" % (base // 2) if base % 2 == 0 else "%d.5" % (base // 2)
    given4 = fpow(base, 1, 2)
    claim = "%s = %s" % (given4, half)
    right = "%s = %d" % (given4, r4)
    q4 = item("indices.error", ["%s writes" % name, claim, explain(name)],
              right, [(given4, str(r4))],
              [words("The power 1/2 means square root."), maths(right)],
              solution=[right, "%s halved %d. The power 1/2 means square "
                               "root, and %d × %d = %d."
                        % (name, base, r4, r4, base)],
              claims=[claim])
    return [unit_value(r1, 4), unit_value(r2, 3), q3_, q4]


def reading_the_index(rng):
    if rng is None:
        cases = [(2, 2, 3), (5, 3, 2), (4, -1, 2), (3, -2, 3)]
    else:
        cases = [(rng.randint(2, 5), 2, 3), (rng.randint(2, 9), 3, 2),
                 (rng.randint(2, 6), -1, rng.choice((2, 3))),
                 rng.choice(((rng.randint(2, 5), -2, 3),
                             (rng.randint(2, 6), -3, 2)))]
    rows = []
    for root, p, q in cases:
        given = fpow(root ** q, p, q)
        ops = operations(p, q)
        rows.append(item(
            "fractional_indices.operations",
            ["Which %s operations does this power ask for, and in which "
             "order? Do not work it out." % COUNT_WORDS[len(ops)], given],
            sentence(ops), [],
            [words("The bottom of the index is the root, the top is the "
                   "power and a minus sign means flip."),
             words(sentence(ops))],
            operations=ops, given=given))
    return rows


def writing_in_brackets(rng):
    if rng is None:
        cases = [(2, 2, 3), (5, 3, 2), (4, -1, 2), (5, -3, 2)]
    else:
        cases = [(rng.randint(2, 5), 2, 3), (rng.randint(2, 9), 3, 2),
                 (rng.randint(2, 6), -1, rng.choice((2, 3))),
                 (rng.randint(2, 9), -3, 2)]
    root1, p1, q1 = cases[0]
    base1 = root1 ** q1
    bracket1 = "(%s)%s" % (fpow(base1, 1, q1), sup(p1))
    shown1 = "%s = %s" % (bracket1, fpow(base1, p1, q1))
    reason = ("Multiply the indices: 1/%d × %d = %d/%d, so the two are equal."
              % (q1, p1, p1, q1))
    rows = [item("fractional_indices.brackets",
                 ["Use the power-of-a-power rule to show that",
                  "%s = %s" % (fpow(base1, p1, q1), bracket1)],
                 shown1, [(bracket1, fpow(base1, p1, q1))],
                 [words(reason), maths(shown1)],
                 solution=[shown1, reason])]
    asks = ("Write this as a root in a bracket, raised to a power.",
            "Write this with the root inside a bracket and the flip outside.",
            "Write this with three brackets: the root, then the power, then "
            "the flip.")
    for ask, (root, p, q) in zip(asks, cases[1:]):
        given = fpow(root ** q, p, q)
        answer = bracketed(root ** q, p, q)
        rows.append(item("fractional_indices.brackets", [ask, given], answer,
                         [(given, answer)],
                         [words(sentence(operations(p, q))), maths(answer)]))
    return rows


def root_then_power(rng):
    if rng is None:
        cases = [(2, 2, 3), (3, 2, 3), (2, 3, 2), (2, 3, 4)]
    else:
        cases = []
        for _ in range(4):
            q = rng.choice((2, 3, 4))
            p = rng.choice([n for n in (2, 3) if gcd(n, q) == 1])
            cases.append((rng.randint(2, {2: 10, 3: 5, 4: 3}[q]), p, q))
        need(len(set(cases)) == 4)
    rows = []
    for index, (root, p, q) in enumerate(cases):
        base = root ** q
        given = fpow(base, p, q)
        value = str(root ** p)
        prompt = ["Work out the value of this power.", given]
        if index < 2:
            prompt += ["First find this root:", fpow(base, 1, q),
                       "Then %s it." % POWER_WORDS[p]]
        rows.append(item("fractional_indices.positive", prompt,
                         worked(base, p, q, root), [(given, value)],
                         [words(sentence(operations(p, q))),
                          maths(worked(base, p, q, root))],
                         shapes=[(value, "integer")],
                         working=[(bracketed(base, p, q), value)]))
    return rows


def root_power_flip(rng):
    if rng is None:
        cases = [(5, -3, 2), (2, -1, 2), (2, -2, 3), (2, -3, 4)]
    else:
        cases = [(rng.randint(2, 9), -3, 2),
                 (rng.randint(2, 9), -1, rng.choice((2, 3))),
                 (rng.randint(2, 5), -2, 3),
                 rng.choice(((rng.randint(2, 3), -3, 4),
                             (rng.randint(2, 3), -2, 5)))]
        need(len(set(cases)) == 4)
    rows = []
    for index, (root, p, q) in enumerate(cases):
        base = root ** q
        given = fpow(base, p, q)
        value = fraction(Fraction(root) ** p)
        prompt = ["Work out the value of this power.", given]
        if index < 2:
            prompt.append(sentence(operations(p, q)))
        elif index == 2:
            prompt.append("Show each step.")
        rows.append(item("fractional_indices.negative", prompt,
                         worked(base, p, q, root), [(given, value)],
                         [words(sentence(operations(p, q))),
                          maths(worked(base, p, q, root))],
                         shapes=[(value, "fraction")],
                         working=[(bracketed(base, p, q), value)]))
    return rows


def fractions_and_checking(rng):
    if rng is None:
        (a1, b1), (a2, b2), r3, r4, n3, n4 = (2, 3), (2, 3), 2, 3, "Sam", "Priya"
    else:
        a1, b1 = rng.randint(1, 8), rng.randint(2, 9)
        a2, b2 = rng.randint(2, 4), rng.randint(3, 5)
        r3, r4 = rng.randint(2, 6), rng.randint(2, 5)
        n3, n4 = rng.sample(NAMES, 2)
    need(a1 < b1 and gcd(a1, b1) == 1 and a2 < b2 and gcd(a2, b2) == 1)

    given1 = "(%d/%d)%s" % (a1 * a1, b1 * b1, fi(1, 2))
    answer1 = fraction(Fraction(a1, b1))
    q1 = item("fractional_indices.rational_base", ["Work out the value.", given1],
              answer1, [(given1, answer1)],
              [words("Square root the top and the bottom."), maths(answer1)],
              shapes=[(answer1, "fraction")])

    given2 = "(%d/%d)%s" % (a2 ** 3, b2 ** 3, fi(-2, 3))
    flipped = "(%d/%d)%s" % (b2 ** 3, a2 ** 3, fi(2, 3))
    answer2 = fraction(Fraction(b2, a2) ** 2)
    result2 = "%s = (%d/%d)%s = %s" % (flipped, b2, a2, sup(2), answer2)
    q2 = item("fractional_indices.rational_base", ["Work out the value.", given2],
              result2, [(given2, answer2)],
              [words("Flip the fraction, cube root it, then square it."),
               maths(result2)],
              shapes=[(answer2, "fraction")], working=[(flipped, answer2)])

    given3 = fpow(r3 ** 3, -1, 3)
    claim = "%s = -%d" % (given3, r3)
    right = "%s = 1/%d" % (given3, r3)
    q3 = item("indices.error", ["%s writes" % n3, claim, explain(n3)],
              right, [(given3, "1/%d" % r3)],
              [words("The minus sign means flip."), maths(right)],
              solution=[right, "The minus sign in the index means flip, not "
                               "negative. The cube root is %d, then flip: "
                               "1/%d." % (r3, r3)],
              claims=[claim])

    given4 = fpow(r4 ** 3, -2, 3)
    answer4 = "1/%d" % (r4 * r4)
    q4 = item("fractional_indices.negative",
              ["%s works out this power:" % n4, given4,
               "Cube root: %d. Flip: 1/%d. Square: 1/%d." % (r4, r4, r4 * r4),
               "Is %s's method correct? Explain." % n4],
              answer4, [(given4, answer4)],
              [words("The flip can happen at any point."), maths(answer4)],
              solution=[answer4, "Yes, %s is correct. Root, power and flip "
                                 "can come in any order here: the answer is "
                                 "1/%d either way." % (n4, r4 * r4)],
              shapes=[(answer4, "fraction")],
              true_claims=["%s = %s" % (given4, answer4)])
    return [q1, q2, q3, q4]


def fractional_letters(rng):
    if rng is None:
        l, (a1, b1), k2, (c3, k3), (c4, k4) = "x", (1, 3), 2, (3, 2), (3, 2)
    else:
        l = rng.choice(LETTERS)
        a1, b1 = rng.choice((1, 3, 5)), rng.choice((1, 3, 5))
        k2 = rng.randint(2, 4)
        c3, k3 = rng.randint(2, 6), rng.randint(1, 3)
        c4, k4 = rng.randint(2, 4), rng.randint(1, 3)
    need(a1 != b1 and (a1 + b1) // 2 >= 2)
    ask = "Simplify. %s is a positive number." % l

    given1 = "%s × %s" % (fpow(l, a1, 2), fpow(l, b1, 2))
    answer1 = power(l, (a1 + b1) // 2)
    given2 = "(%s)%s" % (power(l, 3 * k2), fi(1, 3))
    answer2 = power(l, k2)
    given3 = "(%s)%s" % (term(c3 * c3, (l, 2 * k3)), fi(1, 2))
    answer3 = term(c3, (l, k3))
    given4 = "(%s)%s" % (term(c4 ** 3, (l, 3 * k4)), fi(-1, 3))
    answer4 = "1/(%s)" % term(c4, (l, k4))
    return [
        item("fractional_indices.algebraic", [ask, given1], answer1,
             [(given1, answer1)],
             [words("Add the indices: %d/2 + %d/2 = %d."
                    % (a1, b1, (a1 + b1) // 2)), maths(answer1)],
             shapes=[(answer1, "power:%s" % l)]),
        item("fractional_indices.algebraic", [ask, given2], answer2,
             [(given2, answer2)],
             [words("Multiply the indices: %d × 1/3 = %d." % (3 * k2, k2)),
              maths(answer2)],
             shapes=[(answer2, "power:%s" % l)]),
        item("fractional_indices.algebraic", [ask, given3], answer3,
             [(given3, answer3)],
             [words("Square root the number and halve the index."),
              maths(answer3)],
             shapes=[(answer3, "monomial")]),
        item("fractional_indices.algebraic", [ask, given4], answer4,
             [(given4, answer4)],
             [words("Cube root, then flip."), maths(answer4)]),
    ]


def combining_higher(rng):
    if rng is None:
        l1, c1, m1, n1, k1 = "a", 2, 3, 2, 4
        l2, n2, q2, j2 = "x", 2, 3, 1
        l3, c3, d3, a3, b3 = "x", 4, 3, 1, 1
        l4, c4, k4, name = "x", 2, 1, "Jo"
    else:
        l1, l2, l3, l4 = (rng.choice(LETTERS) for _ in range(4))
        c1, m1, n1 = rng.randint(2, 3), rng.randint(2, 4), rng.randint(2, 3)
        k1 = rng.randint(1, m1 * n1 - 2)
        n2, q2, j2 = rng.randint(2, 4), rng.randint(2, 3), rng.randint(1, 2)
        c3, d3 = rng.randint(2, 5), rng.randint(2, 4)
        a3, b3 = rng.choice((1, 3)), rng.choice((1, 3))
        c4, k4, name = rng.randint(2, 6), rng.randint(1, 3), rng.choice(NAMES)

    given1 = "%s × %s" % (raised(term(c1, (l1, m1)), n1), shown(l1, -k1))
    answer1 = term(c1 ** n1, (l1, m1 * n1 - k1))
    given2 = "(%s ÷ %s)%s" % (power(l2, n2 + q2 * j2), power(l2, n2), fi(1, q2))
    answer2 = power(l2, j2)
    given3 = "%d%s ÷ %d%s" % (c3 * d3, fpow(l3, a3, 2), d3, fpow(l3, -b3, 2))
    answer3 = term(c3, (l3, (a3 + b3) // 2))
    given4 = "(%s)%s" % (term(c4 * c4, (l4, 2 * k4)), fi(1, 2))
    claim = "%s = %s" % (given4, term(c4 * c4, (l4, k4)))
    right = "%s = %s" % (given4, term(c4, (l4, k4)))
    return [
        item("indices.combined", ["Simplify.", given1], answer1,
             [(given1, answer1)],
             [maths("%s × %s" % (term(c1 ** n1, (l1, m1 * n1)), shown(l1, -k1))),
              maths(answer1)],
             shapes=[(answer1, "monomial")]),
        item("indices.combined",
             ["Simplify. %s is a positive number." % l2, given2], answer2,
             [(given2, answer2)],
             [maths("(%s)%s" % (power(l2, q2 * j2), fi(1, q2))), maths(answer2)],
             shapes=[(answer2, "monomial")]),
        item("indices.combined",
             ["Simplify. %s is a positive number." % l3, given3], answer3,
             [(given3, answer3)],
             [words("Divide the numbers, subtract the indices: %d/2 - (-%d/2) "
                    "= %d." % (a3, b3, (a3 + b3) // 2)), maths(answer3)],
             shapes=[(answer3, "monomial")]),
        item("indices.error",
             ["%s is a positive number." % l4,
              "%s writes" % name, claim, "Find the mistake and correct it."],
             right, [(given4, term(c4, (l4, k4)))],
             [words("The power 1/2 applies to the number as well."),
              maths(right)],
             solution=[right, "The %d must be square rooted too: the square "
                              "root of %d is %d." % (c4 * c4, c4 * c4, c4)],
             claims=[claim]),
    ]


def higher_review(rng):
    if rng is None:
        (r1, p1, q1), (b2, k2), (r3, p3, q3) = (2, 3, 5), (2, 3), (2, 3, 4)
        base4, m4, j4 = 2, 3, 3
    else:
        q1 = rng.choice((3, 4, 5))
        r1 = rng.randint(2, {3: 6, 4: 3, 5: 3}[q1])
        p1 = rng.choice([n for n in (2, 3) if gcd(n, q1) == 1])
        b2, k2 = rng.choice((2, 3)), rng.choice((1, 3, 5))
        q3 = rng.choice((2, 3, 4))
        r3 = rng.randint(2, 3)
        p3 = rng.choice([n for n in (2, 3) if gcd(n, q3) == 1])
        base4, m4, j4 = rng.choice((2, 3)), rng.randint(2, 4), rng.randint(1, 3)
        need(b2 ** k2 <= 243)

    base1 = r1 ** q1
    given1 = fpow(base1, p1, q1)
    value1 = str(r1 ** p1)
    given2 = "1/√%d" % b2 ** k2
    answer2 = fpow(b2, -k2, 2)
    given3 = "(1/%d)%s" % (r3 ** q3, fi(-p3, q3))
    flipped3 = fpow(r3 ** q3, p3, q3)
    value3 = str(r3 ** p3)
    given4 = "%s × %d" % (power(base4 ** 2, m4), base4 ** j4)
    answer4 = power(base4, 2 * m4 + j4)
    return [
        item("fractional_indices.positive", ["Work out the value.", given1],
             worked(base1, p1, q1, r1), [(given1, value1)],
             [maths(worked(base1, p1, q1, r1))],
             shapes=[(value1, "integer")]),
        item("fractional_indices.negative",
             ["Write this as a power of %d." % b2, given2], answer2,
             [(given2, answer2)],
             [words("A square root is the power 1/2 and one over is the "
                    "power -1."), maths(answer2)],
             shapes=[(answer2, "power:%d" % b2)]),
        item("fractional_indices.rational_base", ["Work out the value.", given3],
             "%s = %s = %s" % (given3, flipped3, value3), [(given3, value3)],
             [maths(flipped3), maths(value3)],
             shapes=[(value3, "integer")], working=[(flipped3, value3)]),
        item("indices.combined",
             ["Write this as a single power of %d." % base4, given4],
             answer4, [(given4, answer4)],
             [maths("%s × %s" % (shown(base4, 2 * m4), shown(base4, j4))),
              maths(answer4)],
             shapes=[(answer4, "power:%d" % base4)]),
    ]


def common_base(rng):
    if rng is None:
        b, (k1, n1), k2, k3, k4 = 3, (2, 2), 3, 2, 2
    else:
        b = rng.choice((2, 3, 5))
        k1, n1 = rng.randint(2, 3), rng.randint(2, 4)
        k2, k3, k4 = rng.randint(2, 3), rng.randint(1, 3), rng.randint(1, 2)
        need(max(b ** k1, b ** k2, b ** k3) <= 125 and b ** k4 <= 25)
    ask = "Write this as a power of %d." % b
    cases = [
        (power(b ** k1, n1), power(b, k1 * n1),
         maths("%s%s" % (raised(shown(b, k1), n1), ""))),
        ("%d^(x)" % b ** k2, "%d^(%dx)" % (b, k2),
         maths("%d = %s" % (b ** k2, shown(b, k2)))),
        ("1/%d" % b ** k3, shown(b, -k3),
         maths("1/%s" % power(b, k3))),
        ("%d√%d" % (b ** k4, b), fpow(b, 2 * k4 + 1, 2),
         maths("%s × %s" % (shown(b, k4), fpow(b, 1, 2)))),
    ]
    return [item("index_equations.rewrite", [ask, given], answer,
                 [(given, answer)], [step, maths(answer)],
                 shapes=[(answer, "power:%d" % b)])
            for given, answer, step in cases]


def matching_indices(rng):
    if rng is None:
        (b1, x1), (b2, x2), (b3, s3, t3), pair = (3, 4), (2, -3), (5, 1, 3), (9, 27, 3)
    else:
        b1 = rng.choice((2, 3, 4, 5))
        x1 = rng.choice([i for i in range(2, 10) if b1 ** i <= 729])
        b2 = rng.choice((2, 3, 4, 5))
        x2 = -rng.choice([i for i in range(1, 9) if b2 ** i <= 256])
        b3 = rng.choice((2, 3, 4, 5))
        s3 = rng.randint(1, 4)
        t3 = rng.choice([i for i in range(2, 10)
                         if b3 ** i <= 729 and i != s3])
        pair = rng.choice(PAIRS)
    eq1 = "%d^(x) = %d" % (b1, b1 ** x1)
    eq2 = "%d^(x) = 1/%d" % (b2, b2 ** -x2)
    eq3 = "%d^(x + %d) = %d" % (b3, s3, b3 ** t3)
    left, right, base = pair
    i, j = index_of(left, base), index_of(right, base)
    eq4 = "%d^(x) = %d" % (left, right)
    ask = "Solve this equation."
    return [
        solve_item("index_equations.missing", [ask, eq1], eq1, x1,
                   [maths("%d = %s" % (b1 ** x1, power(b1, x1))),
                    maths("x = %d" % x1)]),
        solve_item("index_equations.rewrite", [ask, eq2], eq2, x2,
                   [maths("1/%d = %s" % (b2 ** -x2, shown(b2, x2))),
                    maths("x = %d" % x2)]),
        solve_item("index_equations.linear_exponents", [ask, eq3], eq3, t3 - s3,
                   [maths("%d = %s" % (b3 ** t3, power(b3, t3))),
                    maths("x + %d = %d" % (s3, t3)),
                    maths("x = %d" % (t3 - s3))]),
        solve_item("index_equations.fractional_solution", [ask, eq4], eq4,
                   Fraction(j, i),
                   [words("Write both sides as powers of %d." % base),
                    maths("%d^(%dx) = %s" % (base, i, power(base, j))),
                    maths("%dx = %d" % (i, j)),
                    maths("x = %s" % fraction(Fraction(j, i)))]),
    ]


def common_base_equations(rng):
    if rng is None:
        (b1, s1, k1), (b2, j2, t2), (b3, m3, n3) = (2, 1, 3), (2, 3, 5), (3, 3, 2)
        pair, name = (4, 8, 2), "Kai"
    else:
        b1 = rng.choice((2, 3))
        s1, k1 = rng.choice([
            (s, k) for s in range(1, 7) for k in range(3, 6)
            if b1 ** k <= 125 and s % (k - 1) != 0
        ])
        b2 = rng.choice((2, 3))
        j2, t2 = rng.choice([
            (j, t) for j in range(1, 5) for t in range(2, 10)
            if t > j and b2 ** t <= 729
        ])
        b3 = rng.choice((2, 3))
        m3, n3 = rng.choice([
            (m, n) for m in range(3, 7) for n in range(2, m)
            if b3 ** m <= 243
        ])
        pair, name = rng.choice(DIVIDING_PAIRS), rng.choice(NAMES)
    ask = "Solve this equation."

    eq1 = "%d^(x + %d) = %d^(x)" % (b1, s1, b1 ** k1)
    x1 = Fraction(s1, k1 - 1)
    eq2 = "%d^(x) × %s = %d" % (b2 ** 2, power(b2, j2), b2 ** t2)
    x2 = Fraction(t2 - j2, 2)
    eq3 = "%d^(x) = %d^(x + 1)" % (b3 ** m3, b3 ** n3)
    x3 = Fraction(n3, m3 - n3)
    left, right, base = pair
    i, j = index_of(left, base), index_of(right, base)
    x4 = Fraction(j, i)
    naive = right // left
    eq4 = "%d^(x) = %d" % (left, right)
    return [
        solve_item("index_equations.fractional_solution", [ask, eq1], eq1, x1,
                   [maths("%d^(x + %d) = %d^(%dx)" % (b1, s1, b1, k1)),
                    maths("x + %d = %dx" % (s1, k1)),
                    maths("x = %s" % fraction(x1))]),
        solve_item("index_equations.linear_exponents", [ask, eq2], eq2, x2,
                   [maths("%d^(2x + %d) = %s" % (b2, j2, power(b2, t2))),
                    maths("2x + %d = %d" % (j2, t2)),
                    maths("x = %s" % fraction(x2))]),
        solve_item("index_equations.linear_exponents", [ask, eq3], eq3, x3,
                   [maths("%d^(%dx) = %d^(%d(x + 1))" % (b3, m3, b3, n3)),
                    maths("%dx = %dx + %d" % (m3, n3, n3)),
                    maths("x = %s" % fraction(x3))]),
        solve_item("indices.error",
                   ["%s solves this equation:" % name, eq4,
                    "%s writes x = %d, because %d ÷ %d = %d. Explain the "
                    "mistake and solve the equation."
                    % (name, naive, right, left, naive)],
                   eq4, x4,
                   [words("Write both sides as powers of %d." % base),
                    maths("%dx = %d" % (i, j)),
                    maths("x = %s" % fraction(x4))],
                   solution=["x = %s" % fraction(x4),
                             "Dividing %d by %d does not undo a power. %d is "
                             "%s and %d is %s, so %dx = %d and x = %s."
                             % (right, left, left, power(base, i), right,
                                power(base, j), i, j, fraction(x4))],
                   claims=["%d^(%d) = %d" % (left, naive, right)]),
    ]
# ---- When the powers need more algebra ---------------------------------

def index_text(coefficient, letter="x"):
    """index_text(1) is x and index_text(3) is 3x."""
    return ("" if coefficient == 1 else str(coefficient)) + letter


def quadratic_equation(p, q, letter):
    """x² - px - q = 0, with p and q positive or p zero."""
    return "%s² - %s - %d = 0" % (letter, index_text(p, letter), q)


def solutions_item(code, prompt, equation, letter, values, steps):
    """An equation with two solutions, larger first."""
    high, low = sorted(values, reverse=True)
    result = "The solutions are %s and %s." % (high, low)
    return item(code, prompt, result, [], steps, equation=equation,
                unknown=letter, values=[str(high), str(low)], given=equation)


def two_powers(r):
    b, i, j, t = r.choice((2, 3, 5)), r.randint(1, 4), r.randint(1, 3), r.randint(3, 9)
    need(i > j and t != i + j and b ** i <= 125 and b ** t <= 729)
    return b, i, j, t


def three_letters(r):
    b, m, k = r.choice((2, 3, 5)), r.randint(1, 5), r.randint(1, 5)
    need(m != k and k > 1 and b ** max(m, k) <= 125)
    return b, m, k


def squared_index(r):
    """b^(x²) = (b^p)^(x) × b^q, with whole-number solutions."""
    b, high, low = r.choice((2, 3, 5)), r.randint(2, 7), -r.randint(1, 4)
    need(high + low > 0 and b ** (high + low) <= 125
         and b ** (-high * low) <= 1024)
    return b, high, low


def two_primes(r):
    d, u, v = r.choice((3, 5, 7)), r.randint(2, 4), r.randint(1, 2)
    high, low = r.randint(2, 6), -r.randint(1, 3)
    need(high + low > 0 and 2 ** (-high * low) * d ** v <= 700)
    return d, u, v, high, low


def more_algebra(rng):
    """The unknown in two powers, letters only, then two quadratics.

    Q4: (2d)^(un) × 2^(n² - kn) × d^(v - un) over 2^w × d^v. The powers of d
    cancel for every n, and the powers of 2 leave n² + (u - k)n - w = 0.
    """
    b1, i1, j1, t1 = chosen(rng, (2, 3, 1, 6), two_powers)
    b2, m2, k2 = chosen(rng, (2, 2, 3), three_letters)
    b3, high3, low3 = chosen(rng, (3, 3, -1), squared_index)
    d, u, v, high4, low4 = chosen(rng, (5, 2, 1, 2, -1), two_primes)

    left, right, total = b1 ** i1, b1 ** j1, i1 + j1
    eq1 = "%d^(x) × %d^(x) = %d" % (left, right, b1 ** t1)
    x1 = Fraction(t1, total)
    q1 = solve_item(
        "index_equations.both_powers", ["Solve this equation.", eq1], eq1, x1,
        [words("Write every number as a power of %d." % b1),
         maths("%d^(%s) × %d^(%s) = %s" % (
             b1, index_text(i1), b1, index_text(j1), power(b1, t1))),
         maths("%dx = %d" % (total, t1)), maths("x = %s" % fraction(x1))])

    eq2 = "%d^(n) = %d^(x) ÷ %d^(y)" % (b2, b2 ** m2, b2 ** k2)
    answer2 = "n = %s - %s" % (index_text(m2), index_text(k2, "y"))
    q2 = item("index_equations.express",
              ["Find n in terms of x and y.", eq2], answer2, [],
              [words("Write every number as a power of %d." % b2),
               maths("%d^(n) = %d^(%s) ÷ %d^(%s)" % (
                   b2, b2, index_text(m2), b2, index_text(k2, "y"))),
               words("Subtract the indices."), maths(answer2)],
              identity=eq2, given=eq2)

    p3, q3 = high3 + low3, -high3 * low3
    eq3 = "%d^(x²) = %d^(x) × %d" % (b3, b3 ** p3, b3 ** q3)
    q3_item = solutions_item(
        "index_equations.quadratic", ["Find both values of x.", eq3], eq3, "x",
        (high3, low3),
        [maths("%d^(x²) = %d^(%s + %d)" % (b3, b3, index_text(p3), q3)),
         maths(quadratic_equation(p3, q3, "x")),
         maths("(x - %d)(x + %d) = 0" % (high3, -low3))])

    k4, w4 = u + high4 + low4, -high4 * low4
    eq4 = "(%d^(%dn) × 2^(n² - %s) × %d^(%d - %dn))/%d = 1" % (
        2 * d, u, index_text(k4, "n"), d, v, u, 2 ** w4 * d ** v)
    q4 = solutions_item(
        "index_equations.collapse", ["Find both values of n.", eq4], eq4, "n",
        (high4, low4),
        [words("Split %d into 2 × %d. Collect the powers of %d first."
               % (2 * d, d, d)),
         maths("%dn + %d - %dn - %d = 0" % (u, v, u, v)),
         words("The powers of %d cancel for every n. Now collect the powers "
               "of 2." % d),
         maths("%dn + n² - %s - %d = 0" % (u, index_text(k4, "n"), w4)),
         maths(quadratic_equation(k4 - u, w4, "n")),
         maths("(n - %d)(n + %d) = 0" % (high4, -low4))])
    return [q1, q2, q3_item, q4]


BUILDERS = (
    what_a_power_means,
    numbers_as_powers,
    powers_with_letters,
    multiplying_numbers,
    multiplying_letters,
    multiplying_coefficients,
    dividing_numbers,
    dividing_letters,
    zero_index,
    power_of_power,
    bracket_to_power,
    which_rule,
    combining_rules,
    negative_meaning,
    negative_with_laws,
    foundation_review,
    flipping,
    halves_and_thirds,
    roots_as_powers,
    reading_the_index,
    writing_in_brackets,
    root_then_power,
    root_power_flip,
    fractions_and_checking,
    fractional_letters,
    combining_higher,
    higher_review,
    common_base,
    matching_indices,
    common_base_equations,
    more_algebra,
)


signature = ladder_kit.signature


def sections(seed):
    if len(BUILDERS) != len(plan.STAGES):
        raise ValueError("Laws of indices builders and plan disagree")
    yield from ladder_kit.vary(
        "indices", BUILDERS, plan.STAGES, seed, plan.expected_form)