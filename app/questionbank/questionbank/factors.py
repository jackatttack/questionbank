"""Factors, multiples and primes v1: all 30 stages (blocks A-J).

Role: generate · Part of: questionbank/factors · Pure

Built to docs/FACTORS_MULTIPLES_PRIMES.txt. Every builder takes rng: None
returns the authored Set A; a Random gives a fresh set that keeps each
position's teaching purpose.

The pairs the plan revisits (section 04) are drawn once per seed by
linked(), from their own named Random: the central pair (Q38, Q50 and
later Q73-Q103), the simple pair (Q37), the coprime pair (Q40) and the
three long pairs (Q41-Q43), the Venn pair (Q79, Q83) and the square
number shared by Q105 and Q113. All 30 stages are implemented.

Factor trees are public "factor_tree" figures (study B1, approved in
worksheet_studio/factors_gallery_lab.py): {"value": n or None,
"children": [node, node]}. A value of None is a blank for the student;
explanation_figure holds the complete tree for the key.
"""

from functools import partial
from math import gcd, isqrt
from random import Random

from . import factors_model as model
from . import factors_plan as plan
from . import ladder_kit
from .expanding_questions import maths, words
from .indices import power


TOPIC = plan.TOPIC
KEY = plan.KEY
VERSION = plan.VERSION


# ---- Settings (editable) ---------------------------------------------

SET_A_LINK = {
    "central": (24, 36),
    "simple": (18, 30),
    "coprime": (14, 25),
    "long": ((48, 60), (72, 90), (84, 126)),
    "venn": (40, 60),
    "square": 72,
}
SQUARES = (36, 64, 100, 144, 196, 225)       # squares with four or more pairs
PRIME_SQUARES = (9, 25, 49, 121, 169)
SMALL_PRIMES = (5, 7, 11, 13, 17, 19, 23)
BOTH = ((3, 5), (2, 3), (2, 5), (3, 4), (4, 5))  # "divisible by both" pairs
NUMBER_WORDS = {4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
                9: "nine", 10: "ten"}

# Stage 7 Q4: (claim, counterexample).
CLAIMS = (
    ("all odd numbers greater than 1 are prime",
     "9 = 3 × 3, so 9 is odd but not prime."),
    ("every number ending in 7 is prime",
     "27 = 3 × 9, so 27 ends in 7 but is not prime."),
    ("every number ending in 1 is prime",
     "21 = 3 × 7, so 21 ends in 1 but is not prime."),
    ("adding 2 to a prime number always gives another prime",
     "7 + 2 = 9 and 9 = 3 × 3, so 9 is not prime."),
    ("every prime number is odd",
     "2 is a prime number, and 2 is even."),
)


# ---- Small shared pieces ---------------------------------------------

def need(condition):
    """An unlucky draw: the caller or ladder_kit retries."""
    if not condition:
        raise ValueError("redraw")


def chosen(rng, authored, make, tries=300):
    """Set A's authored value, or a fresh one drawn by make(rng)."""
    if rng is None:
        return authored
    for _ in range(tries):
        try:
            return make(rng)
        except ValueError:
            continue
    raise ValueError("redraw")


def is_square(n):
    return isqrt(n) ** 2 == n


def listed(values):
    return ", ".join(str(v) for v in values)


def listed_joined(values, joiner):
    values = [str(v) for v in values]
    if len(values) == 1:
        return values[0]
    return ", ".join(values[:-1]) + " " + joiner + " " + values[-1]


def listed_and(values):
    return listed_joined(values, "and")


def listed_or(values):
    return listed_joined(values, "or")


def pair_text(pairs):
    return ", ".join("%d × %d" % pair for pair in pairs)


def question(code, prompt, result, steps, task, figure=None, worked=None):
    lines = list(prompt)
    item = {
        "form": plan.form_id(code),
        "version": VERSION,
        "expression": lines[-1],
        "prompt": lines,
        "result": str(result),
        "teaching_steps": list(steps),
        "factors_model": task,
    }
    if figure is not None:
        item["figure"] = figure
    if worked is not None:
        item["explanation_figure"] = worked
    return item


def task(name, *numbers, **extra):
    data = {"task": name, "numbers": list(numbers)}
    data.update(extra)
    return data


def factor_steps(n):
    return [words("Search from 1 upwards. Each factor brings its partner."),
            maths(pair_text(model.factor_pairs(n))),
            words("Factors of %d: %s" % (n, listed(model.factors(n))))]


def both_lists(a, b):
    return "%d: %s. %d: %s." % (a, listed(model.factors(a)),
                                b, listed(model.factors(b)))


def common(a, b):
    return [f for f in model.factors(a) if b % f == 0]


def hcf_steps(a, b):
    return [words("Factors of %d: %s" % (a, listed(model.factors(a)))),
            words("Factors of %d: %s" % (b, listed(model.factors(b)))),
            words("Common factors: %s" % listed(common(a, b))),
            words("HCF = %d" % model.hcf(a, b))]


def lcm_steps(a, b):
    low = model.lcm(a, b)
    return [words("Multiples of %d: %s" % (a, listed(model.multiples(a, low // a)))),
            words("Multiples of %d: %s" % (b, listed(model.multiples(b, low // b)))),
            words("The first number in both lists is %d, so LCM = %d." % (low, low))]


def hcf_question(code, a, b, listing=False):
    tail = " by listing factors" if listing else ""
    return question(code, ["Find the HCF of %d and %d%s." % (a, b, tail)],
                    model.hcf(a, b), hcf_steps(a, b), task("hcf", a, b))


def lcm_question(code, a, b, listing=False):
    tail = " by listing multiples" if listing else ""
    return question(code, ["Find the LCM of %d and %d%s." % (a, b, tail)],
                    model.lcm(a, b), lcm_steps(a, b), task("lcm", a, b))


# ---- Pair makers (each rejects an unlucky draw with need) --------------

def built(r, highs, low, high, spread=7):
    """a = h × x and b = h × y with x, y coprime and above 1: HCF exactly h,
    neither number divides the other, both outer Venn regions occupied."""
    h = r.choice(highs)
    x, y = sorted(r.sample(range(2, spread + 1), 2))
    need(gcd(x, y) == 1)
    a, b = h * x, h * y
    need(low <= a and b <= high)
    return (a, b)


def make_central(r):
    a, b = built(r, (4, 8, 9, 12, 16, 18), 12, 72)
    need(model.lcm(a, b) <= 216)
    return (a, b)


def make_simple(r):
    return built(r, (4, 6, 9, 10, 14, 15), 10, 50)


def make_coprime(r):
    a, b = sorted(r.sample(range(8, 36), 2))
    need(gcd(a, b) == 1 and not model.is_prime(a) and not model.is_prime(b))
    return (a, b)


def make_long(r):
    a, b = built(r, tuple(range(10, 46)), 40, 150)
    need(model.lcm(a, b) <= 630)
    return (a, b)


def make_long_missing(r):
    a, b = make_long(r)
    need(set(model.prime_counts(a)) != set(model.prime_counts(b)))
    return (a, b)


def make_square_link(r):
    """Needs a multiplier (Q105) and a divisor (Q113) to make a square."""
    n = r.randint(20, 200)
    d = model.square_divisor(n)
    need(not is_square(n) and d >= 2 and n // d >= 4)
    return n


def make_venn(r):
    a, b = built(r, (4, 6, 8, 10, 12, 14, 20), 20, 90)
    need(model.lcm(a, b) <= 360)
    return (a, b)


def linked(seed):
    """The pairs the plan revisits, drawn once per seed and all distinct."""
    if seed == 0:
        return dict(SET_A_LINK)
    rng = Random("factors.linked.%d" % seed)
    used = set()

    def fresh(make):
        for _ in range(500):
            try:
                pair = make(rng)
            except ValueError:
                continue
            if pair not in used:
                used.add(pair)
                return pair
        raise ValueError("Could not draw a linked pair")

    return {"central": fresh(make_central), "simple": fresh(make_simple),
            "coprime": fresh(make_coprime),
            "long": (fresh(make_long), fresh(make_long_missing), fresh(make_long)),
            "venn": fresh(make_venn),
            "square": fresh(make_square_link)}


# ---- Block A: factors and factor pairs -------------------------------

def make_many_pairs(r):
    n = r.randint(18, 72)
    need(len(model.factor_pairs(n)) >= 4 and not is_square(n))
    return n


def make_few_pairs(r):
    n = r.randint(10, 60)
    need(len(model.factor_pairs(n)) == 3 and not is_square(n))
    return n


def s01_pairs(rng):
    a, b = chosen(rng, (3, 6), lambda r: tuple(r.sample(range(2, 10), 2)))
    c, d = chosen(rng, (5, 7), lambda r: tuple(r.sample(range(2, 13), 2)))
    some = chosen(rng, 24, make_many_pairs)
    every = chosen(rng, 12, make_few_pairs)
    need(some != every)
    code = "factors.pairs"
    return [
        question(code, ["Find the missing number.", "%d × □ = %d" % (a, a * b)], b,
                 [maths("%d ÷ %d = %d" % (a * b, a, b))], task("missing", a, a * b)),
        question(code, ["Find the missing number.", "□ × %d = %d" % (d, c * d)], c,
                 [maths("%d ÷ %d = %d" % (c * d, d, c))], task("missing", d, c * d)),
        question(code, ["Find two different pairs of positive whole numbers that "
                        "multiply to make %d." % some],
                 "Any two of " + pair_text(model.factor_pairs(some)),
                 [maths(pair_text(model.factor_pairs(some)))], task("some_pairs", some)),
        question(code, ["Find every pair of positive whole numbers that multiply "
                        "to make %d." % every],
                 pair_text(model.factor_pairs(every)), factor_steps(every),
                 task("every_pair", every)),
    ]


def pick(r, low, high, test):
    n = r.randint(low, high)
    need(test(n))
    return n


def make_missing(r):
    n = r.randint(18, 80)
    found = model.factors(n)
    need(len(found) >= 6)
    inner = [f for f in found[1:-1] if f * f != n]
    return (n, r.choice(inner))


def s02_every_factor(rng):
    count = lambda n: len(model.factors(n))
    first = chosen(rng, 16, lambda r: pick(r, 10, 40, lambda n: count(n) in (4, 5)))
    second = chosen(rng, 20, lambda r: pick(r, 12, 60, lambda n: count(n) == 6))
    third = chosen(rng, 30, lambda r: pick(r, 24, 90, lambda n: count(n) >= 8))
    need(len({first, second, third}) == 3)
    n, missing = chosen(rng, (24, 12), make_missing)
    shown = [f for f in model.factors(n) if f != missing]
    partner = n // missing
    rows = [question("factors.list", ["List all the factors of %d." % m],
                     listed(model.factors(m)), factor_steps(m), task("factors", m))
            for m in (first, second, third)]
    rows.append(question(
        "factors.error",
        ["A student lists the factors of %d as" % n, listed(shown) + ".",
         "Which factor is missing? How could they have spotted it?"],
        "%d is missing. %d × %d = %d, so %d pairs with %d."
        % (missing, partner, missing, n, missing, partner),
        factor_steps(n), task("missing_factor", n, missing)))
    return rows


def s03_pairs_meet(rng):
    square = chosen(rng, 36, lambda r: r.choice(SQUARES))
    prime_square = chosen(rng, 49, lambda r: r.choice(PRIME_SQUARES))
    root, small = isqrt(square), isqrt(prime_square)
    return [
        question("factors.pairs", ["Write all the factor pairs of %d." % square],
                 pair_text(model.factor_pairs(square)), factor_steps(square),
                 task("every_pair", square)),
        question("factors.list", ["How many different positive factors does %d have?"
                                  % square],
                 len(model.factors(square)),
                 [words("%d × %d is one pair, but %d counts only once." % (root, root, root)),
                  words("Factors: %s" % listed(model.factors(square)))],
                 task("count", square)),
        question("factors.list", ["List all the factors of %d." % prime_square],
                 listed(model.factors(prime_square)), factor_steps(prime_square),
                 task("factors", prime_square)),
        question("factors.error",
                 ["A student says every positive whole number has an even number of "
                  "factors, because factors come in pairs.",
                  "Is the student correct? Explain."],
                 "No. A square number has a pair of equal factors, which counts once. "
                 "For example, %d = %d × %d, so %d has %d factors."
                 % (prime_square, small, small, prime_square,
                    len(model.factors(prime_square))),
                 [words("Square numbers have an odd number of factors.")],
                 task("square_claim", prime_square)),
    ]


# ---- Block B: multiples and divisibility -----------------------------

def make_candidates(r):
    k = r.randint(4, 9)
    yes = [k * m for m in r.sample(range(2, 11), r.randint(2, 3))]
    near = [m for m in range(2 * k, 10 * k + 1)
            if m % k and (gcd(m, k) > 1 or m % k in (1, k - 1))]
    no = r.sample(near, 5 - len(yes))
    return (k, tuple(sorted(yes + no)))


def multiples_question(k, count):
    return question("factors.multiples",
                    ["Write the first %s positive multiples of %d." % (NUMBER_WORDS[count], k)],
                    listed(model.multiples(k, count)),
                    [words("Multiply %d by 1, 2, 3, …" % k)], task("multiples", k, count))


def s04_multiples(rng):
    first = chosen(rng, 6, lambda r: r.randint(3, 12))
    second = chosen(rng, 9, lambda r: r.randint(3, 12))
    need(first != second)
    k, values = chosen(rng, (6, (18, 24, 32, 42, 48)), make_candidates)
    endless = chosen(rng, 7, lambda r: r.randint(3, 15))
    hits = [v for v in values if v % k == 0]
    return [
        multiples_question(first, 5),
        multiples_question(second, 6),
        question("factors.identify",
                 ["Which of %s are multiples of %d?" % (listed_and(values), k)],
                 listed_and(hits),
                 [words("A multiple of %d divides by %d exactly." % (k, k))],
                 task("identify", k, *values)),
        question("factors.multiples",
                 ["Is it possible to write down every positive multiple of %d? Explain."
                  % endless],
                 "No. You can always add %d to get another multiple, so the list "
                 "never ends." % endless,
                 [words("The multiples of %d go on forever." % endless)],
                 task("endless", endless)),
    ]


def make_divides(r):
    a = r.randint(3, 12)
    return (a, a * r.randint(3, 9))


def make_both(r):
    p, q = r.choice(BOTH)
    both = p * q // gcd(p, q)
    hits = r.sample([m for m in range(100, 1000) if m % both == 0], r.randint(1, 2))
    near = [m for m in range(100, 1000) if (m % p == 0) != (m % q == 0)]
    misses = r.sample(near, 4 - len(hits))
    return ((p, q), tuple(sorted(hits + misses)))


def make_test(r):
    if r.random() < 0.5:
        return (6, 6 * r.randint(17, 166))
    return (15, 15 * (2 * r.randint(4, 32) + 1))     # odd: ends in 5


def digit_sum(n):
    return sum(int(d) for d in str(n))


def test_reason(d, n):
    total = digit_sum(n)
    if d == 6:
        return ("%d is even, so it is divisible by 2. Its digit sum is %d, a multiple "
                "of 3, so it is divisible by 3. Divisible by both 2 and 3 means "
                "divisible by 6." % (n, total))
    return ("%d ends in 5, so it is divisible by 5. Its digit sum is %d, a multiple "
            "of 3, so it is divisible by 3. Divisible by both 3 and 5 means "
            "divisible by 15." % (n, total))


def s05_two_ways(rng):
    a, b = chosen(rng, (8, 40), make_divides)
    (p, q), values = chosen(rng, ((3, 5), (126, 145, 252, 315)), make_both)
    d, n = chosen(rng, (6, 438), make_test)
    hits = [v for v in values if v % p == 0 and v % q == 0]
    gap = "Write factor or multiple in the gap."
    link = [maths("%d × %d = %d" % (a, b // a, b))]
    return [
        question("factors.identify", [gap, "%d is a _____ of %d." % (a, b)], "factor",
                 link, task("word", a, b)),
        question("factors.identify", [gap, "%d is a _____ of %d." % (b, a)], "multiple",
                 link, task("word", b, a)),
        question("factors.divisibility",
                 ["Which of %s are divisible by both %d and %d?" % (listed_and(values), p, q)],
                 listed_and(hits),
                 [words("Test each number for %d and for %d." % (p, q))],
                 task("both", p, q, *values)),
        question("factors.divisibility",
                 ["Without carrying out a full division, explain why %d is divisible "
                  "by %d." % (n, d)],
                 test_reason(d, n), [words("Use divisibility tests.")],
                 task("test", n, d)),
    ]


# ---- Block C: prime numbers ------------------------------------------

def make_run(r):
    start = r.randint(2, 24)
    run = list(range(start, start + 6))
    primes = [n for n in run if model.is_prime(n)]
    need(len(primes) >= 2)
    return tuple(run)


def s06_two_factors(rng):
    first = chosen(rng, 7, lambda r: r.choice(SMALL_PRIMES))
    second = chosen(rng, 11, lambda r: r.choice(SMALL_PRIMES))
    need(first != second)
    run = chosen(rng, (2, 3, 4, 5, 6, 7), make_run)
    primes = [n for n in run if model.is_prime(n)]
    rows = []
    for p in (first, second):
        rows.append(question(
            "factors.list", ["List the factors of %d and the factors of %d." % (p, p + 1)],
            both_lists(p, p + 1),
            [words("%d has exactly two factors." % p)], task("compare", p, p + 1)))
    rows.append(question(
        "primes.recognise",
        ["Which of %s have exactly two positive factors?" % listed_and(run)],
        "%s. Numbers with exactly two factors are called prime numbers."
        % listed_and(primes),
        [words("List the factors of each number and count them.")],
        task("two_factors", *run)))
    rows.append(question(
        "primes.definition", ["Why is 1 not a prime number?"],
        "A prime number has exactly two different factors. 1 has only one factor, "
        "itself, so it is not prime.",
        [words("1 × 1 is the only pair.")], task("one")))
    return rows


def make_odd_run(r):
    start = 2 * r.randint(10, 45) + 1
    run = [start + 2 * i for i in range(5)]
    primes = [n for n in run if model.is_prime(n)]
    need(1 <= len(primes) <= 3)
    return tuple(run)


def make_hidden(r):
    p = r.choice((3, 7))
    q = r.choice([x for x in range(11, 32) if model.is_prime(x) and x > p])
    need(p * q <= 99 and (p * q) % 5)
    return (p * q, p, q)


def s07_recognise(rng):
    limit = chosen(rng, 20, lambda r: r.choice((15, 20, 25, 30, 35, 40)))
    run = chosen(rng, (21, 23, 25, 27, 29), make_odd_run)
    n, p, q = chosen(rng, (51, 3, 17), make_hidden)
    claim, example = chosen(rng, CLAIMS[0], lambda r: r.choice(CLAIMS))
    primes = [x for x in run if model.is_prime(x)]
    return [
        question("primes.recognise",
                 ["Write all the prime numbers less than %d." % limit],
                 listed(model.primes_below(limit)),
                 [words("Check each number for exactly two factors.")],
                 task("primes_below", limit)),
        question("primes.recognise", ["Which of %s are prime?" % listed_and(run)],
                 listed_and(primes),
                 [words("Look for a factor other than 1 and the number itself.")],
                 task("which_prime", *run)),
        question("primes.explain", ["Explain why %d is not prime." % n],
                 "%d = %d × %d, so %d has factors other than 1 and %d."
                 % (n, p, q, n, n),
                 [maths("%d ÷ %d = %d" % (n, p, q))], task("not_prime", n)),
        question("primes.counterexample",
                 ["A student says that %s." % claim,
                  "Give a counterexample to show that the student is wrong."],
                 example, [words("One example that breaks the rule is enough.")],
                 task("counterexample", claim=claim)),
    ]


def make_product(r):
    p = r.choice((7, 11, 13))
    q = r.choice([x for x in range(11, 32) if model.is_prime(x) and x > p])
    need(p * q <= 300)
    return (p * q, p, q)


def make_big_prime(r):
    return pick(r, 31, 199, model.is_prime)


def s08_be_sure(rng):
    n, p, q = chosen(rng, (77, 7, 11), make_product)
    square, root = chosen(rng, (49, 7), lambda r: (lambda p: (p * p, p))(r.choice((7, 11, 13))))
    prime = chosen(rng, 47, make_big_prime)
    m, s, t = chosen(rng, (91, 7, 13), make_product)
    need(n != m)
    below = model.primes_below(prime)
    tested = [x for x in below if x * x <= prime]
    following = [x for x in below if x * x > prime][0]
    stopped = model.primes_below(s)
    return [
        question("primes.test", ["Is %d prime? Justify your answer." % n],
                 "No. %d = %d × %d." % (n, p, q),
                 [maths("%d ÷ %d = %d" % (n, p, q))], task("test", n)),
        question("primes.test", ["Is %d prime? Justify your answer." % square],
                 "No. %d = %d × %d." % (square, root, root),
                 [maths("%d ÷ %d = %d" % (square, root, root))], task("test", square)),
        question("primes.test", ["Explain how you can be certain that %d is prime." % prime],
                 "%d is not divisible by %s. The next prime is %d, and %d × %d = %d is "
                 "greater than %d, so there is nothing more to test. %d is prime."
                 % (prime, listed_or(tested), following, following, following,
                    following * following, prime, prime),
                 [words("Stop testing once the prime squared is bigger than the number.")],
                 task("certain", prime)),
        question("factors.error",
                 ["A student tests whether %d is divisible by %s." % (m, listed_and(stopped)),
                  "None of these divide %d, so the student decides that %d is prime." % (m, m),
                  "Explain the error."],
                 "They stopped too soon: they still need to test %d. %d = %d × %d, so "
                 "%d is not prime." % (s, m, s, t, m),
                 [words("%d × %d = %d is not bigger than %d." % (s, s, s * s, m))],
                 task("stopped", m, s)),
    ]


# ---- Block D: highest common factor by listing -----------------------

def make_sharing(r):
    return built(r, (4, 6, 8, 9), 10, 45, spread=5)


def make_inside(r):
    a = r.randint(3, 20)
    b = a * r.randint(2, 5)
    need(b <= 90)
    return (a, b)


def make_not_highest(r):
    a, b = built(r, (24, 30, 36, 40, 48), 48, 200, spread=4)
    high = model.hcf(a, b)
    c = r.choice([f for f in model.factors(high) if 4 <= f < high])
    return (c, a, b)


def s09_lists_share(rng):
    a, b = chosen(rng, (12, 18), make_sharing)
    c, d = chosen(rng, (16, 24), make_sharing)
    need((a, b) != (c, d))
    return [
        question("factors.list", ["List the factors of %d and the factors of %d." % (a, b)],
                 both_lists(a, b), factor_steps(a) + factor_steps(b), task("lists", a, b)),
        question("factors.common", ["Which numbers are factors of both %d and %d?" % (a, b)],
                 listed(common(a, b)), [words("Look for numbers in both lists.")],
                 task("common", a, b)),
        question("hcf.listing",
                 ["What is the largest number that is a factor of both %d and %d?" % (a, b)],
                 "%d. This is the highest common factor (HCF) of %d and %d."
                 % (model.hcf(a, b), a, b), hcf_steps(a, b), task("hcf", a, b)),
        question("factors.common", ["Find all the common factors of %d and %d." % (c, d)],
                 listed(common(c, d)), hcf_steps(c, d)[:3], task("common", c, d)),
    ]


def s10_hcf(rng, link):
    inside = chosen(rng, (15, 45), make_inside)
    cases = (link["simple"], link["central"], inside, link["coprime"])
    return [hcf_question("hcf.listing", a, b) for a, b in cases]


def s11_longer(rng, link):
    c, a, b = chosen(rng, (12, 96, 144), make_not_highest)
    high = model.hcf(a, b)
    rows = [hcf_question("hcf.listing", x, y, listing=True) for x, y in link["long"]]
    rows.append(question(
        "factors.error",
        ["A student finds that %d is a factor of both %d and %d." % (c, a, b),
         "Have they found the highest common factor of %d and %d? Explain your answer."
         % (a, b)],
        "No. %d is a common factor, but %d is also a factor of both and is higher. "
        "The HCF is %d." % (c, high, high),
        hcf_steps(a, b), task("not_highest", a, b, c)))
    return rows


# ---- Block E: lowest common multiple by listing ----------------------

def make_meeting(r):
    a, b = sorted(r.sample(range(2, 16), 2))
    need(gcd(a, b) > 1 and b % a)
    count = 2 * model.lcm(a, b) // a
    need(4 <= count <= 10)
    return (a, b, count)


def make_small_pair(r):
    a, b = sorted(r.sample(range(2, 16), 2))
    need(gcd(a, b) > 1 and b % a)
    return (a, b)


def s12_lists_meet(rng):
    a, b, count = chosen(rng, (4, 6, 6), make_meeting)
    c, d = chosen(rng, (6, 9), make_small_pair)
    need((a, b) != (c, d))
    low = model.lcm(a, b)
    shared = [m for m in model.multiples(a, count) if m % b == 0]
    return [
        question("factors.multiples",
                 ["Write the first %s positive multiples of %d and of %d."
                  % (NUMBER_WORDS[count], a, b)],
                 "%d: %s. %d: %s." % (a, listed(model.multiples(a, count)),
                                      b, listed(model.multiples(b, count))),
                 [words("Multiply each number by 1, 2, 3, …")],
                 task("two_lists", a, b, count=count)),
        question("factors.common",
                 ["Which numbers appear in both of your lists for %d and %d?" % (a, b)],
                 listed_and(shared), [words("Look for numbers in both lists.")],
                 task("in_both", a, b, count=count)),
        question("lcm.listing",
                 ["What is the smallest number that is a multiple of both %d and %d?"
                  % (a, b)],
                 "%d. This is the lowest common multiple (LCM) of %d and %d." % (low, a, b),
                 lcm_steps(a, b), task("lcm", a, b)),
        question("factors.common",
                 ["Find the first two positive common multiples of %d and %d." % (c, d)],
                 "%d and %d" % (model.lcm(c, d), 2 * model.lcm(c, d)),
                 lcm_steps(c, d), task("common_multiples", c, d)),
    ]


def make_ordinary(r):
    a, b = sorted(r.sample(range(4, 16), 2))
    need(gcd(a, b) > 1 and b % a and model.lcm(a, b) <= 60)
    return (a, b)


def make_inside_small(r):
    a = r.randint(3, 12)
    return (a, a * r.randint(2, 5))


def make_coprime_small(r):
    a, b = sorted(r.sample(range(3, 13), 2))
    need(gcd(a, b) == 1)
    return (a, b)


def s13_lcm(rng, link):
    ordinary = chosen(rng, (6, 8), make_ordinary)
    inside = chosen(rng, (5, 20), make_inside_small)
    coprime = chosen(rng, (7, 9), make_coprime_small)
    cases = (ordinary, link["central"], inside, coprime)
    return [lcm_question("lcm.listing", a, b) for a, b in cases]


def make_medium(r):
    a, b = sorted(r.sample(range(8, 25), 2))
    low = model.lcm(a, b)
    need(gcd(a, b) > 1 and b % a and 40 <= low <= 160 and low // a <= 12)
    return (a, b)


def make_lengthy(r):
    a, b = sorted(r.sample(range(12, 41), 2))
    low = model.lcm(a, b)
    need(300 <= low <= 700 and low // a <= 36)
    return (a, b)


def make_too_short(r):
    a, b = sorted(r.sample(range(11, 31), 2))
    need(model.lcm(a, b) > 10 * a)
    return (a, b)


def s14_how_far(rng):
    first = chosen(rng, (12, 15), make_medium)
    second = chosen(rng, (14, 20), make_medium)
    need(first != second)
    lengthy = chosen(rng, (18, 35), make_lengthy)
    a, b = chosen(rng, (16, 21), make_too_short)
    rows = [lcm_question("lcm.listing", x, y, listing=True)
            for x, y in (first, second, lengthy)]
    rows.append(question(
        "factors.error",
        ["A student writes down the first ten positive multiples of %d and of %d."
         % (a, b),
         "No number appears in both lists.",
         "They say %d and %d have no common multiple. Are they correct? Explain."
         % (a, b)],
        "No. %d × %d = %d is a multiple of both, so a common multiple exists. Their "
        "lists were too short: the LCM is %d." % (a, b, a * b, model.lcm(a, b)),
        lcm_steps(a, b), task("too_short", a, b)))
    return rows


# ---- Block F: prime factor decomposition -----------------------------

def value_of(counts):
    total = 1
    for p, e in counts.items():
        total *= p ** e
    return total


def expanded_counts(counts):
    return " × ".join(str(p) for p in model.expanded(counts))


def expanded_text(n):
    return expanded_counts(model.prime_counts(n))


def index_text(counts):
    return " × ".join(power(p, e) for p, e in sorted(counts.items()))


def split_tree(n, first=None):
    """A complete factor tree: the first split as given, then the smallest
    prime split off each composite."""
    if model.is_prime(n):
        return {"value": n}
    if first is None:
        p = min(model.prime_counts(n))
        first = (p, n // p)
    a, b = first
    return {"value": n, "children": [split_tree(a), split_tree(b)]}


def tree_figure(tree):
    return {"kind": "factor_tree", "study": "B1", "tree": tree}


def opened(tree):
    """The root and its first split, with blank boxes for the next split."""
    children = []
    for child in tree["children"]:
        shown = {"value": child["value"]}
        if "children" in child:
            shown["children"] = [{"value": None}, {"value": None}]
        children.append(shown)
    return {"value": tree["value"], "children": children}


def started(tree):
    """The root and its first split only; the student carries on."""
    return {"value": tree["value"],
            "children": [{"value": child["value"]} for child in tree["children"]]}


def tree_steps(n):
    return [words("Split each number that is not prime until every branch ends "
                  "in a prime."),
            maths("%d = %s" % (n, expanded_text(n)))]


def make_partial(r):
    """A prime times a product of two primes, so the blanks sit on one level."""
    p = r.choice((2, 3, 5))
    c = r.choice((4, 6, 9, 10, 14, 15, 21, 25))
    n = p * c
    need(12 <= n <= 80)
    return (n, (p, c))


def make_shape(r, total, distinct, low, high):
    n = r.randint(low, high)
    found = model.prime_counts(n)
    need(sum(found.values()) == total and len(found) == distinct)
    return n


def s15_trees(rng):
    first = chosen(rng, (12, (3, 4)), make_partial)
    second = chosen(rng, (18, (2, 9)), make_partial)
    need(first[0] != second[0])
    repeat = chosen(rng, 20, lambda r: make_shape(r, 3, 2, 12, 100))
    three = chosen(rng, 30, lambda r: make_shape(r, 3, 3, 30, 110))
    rows = []
    for n, split in (first, second):
        tree = split_tree(n, split)
        rows.append(question(
            "prime_factors.tree",
            ["Complete the factor tree for %d." % n,
             "Then write %d as a product of primes." % n],
            expanded_text(n), tree_steps(n), task("complete_tree", n),
            figure=tree_figure(opened(tree)), worked=tree_figure(tree)))
    for n in (repeat, three):
        rows.append(question(
            "prime_factors.tree",
            ["Draw a factor tree for %d." % n,
             "Then write %d as a product of primes." % n],
            expanded_text(n), tree_steps(n), task("draw_tree", n),
            worked=tree_figure(split_tree(n))))
    return rows


def make_routes(r):
    n = r.randint(36, 120)
    splits = list(model.splits(n))
    need(len(splits) >= 3 and sum(model.prime_counts(n).values()) >= 4)
    return (n, tuple(tuple(s) for s in r.sample(splits, 3)))


def s16_routes(rng):
    n, routes = chosen(rng, (36, ((4, 9), (6, 6), (2, 18))), make_routes)
    rows = []
    for a, b in routes:
        tree = split_tree(n, (a, b))
        rows.append(question(
            "prime_factors.tree",
            ["Draw a factor tree for %d that begins with %d × %d." % (n, a, b),
             "Then write %d as a product of primes." % n],
            expanded_text(n), tree_steps(n), task("route", n, a, b),
            figure=tree_figure(started(tree)), worked=tree_figure(tree)))
    rows.append(question(
        "prime_factors.product",
        ["Compare your three factor trees for %d." % n,
         "What changed, and what stayed the same?"],
        "The branches changed. The prime factors stayed the same: %d = %s."
        % (n, expanded_text(n)),
        [words("Every route ends with the same primes.")], task("compare_routes", n)))
    return rows


def make_two_powers(r):
    p, q = sorted(r.sample((2, 3, 5, 7), 2))
    e, f = r.choice(((3, 1), (1, 3), (2, 1), (1, 2), (4, 1), (2, 2)))
    counts = {p: e, q: f}
    need(value_of(counts) <= 250)
    return counts


def make_three_powers(r):
    primes = sorted(r.sample((2, 3, 5, 7), 3))
    powers = r.choice(((2, 2, 1), (2, 1, 2), (1, 2, 2), (3, 1, 2), (2, 3, 1)))
    counts = dict(zip(primes, powers))
    need(value_of(counts) <= 1200)
    return counts


def make_index_number(r, distinct, low, high):
    n = r.randint(low, high)
    counts = model.prime_counts(n)
    need(len(counts) == distinct and sum(counts.values()) >= 4
         and max(counts.values()) >= 2)
    return n


def s17_index_form(rng):
    two = chosen(rng, {2: 3, 3: 1}, make_two_powers)
    three = chosen(rng, {2: 2, 3: 2, 5: 1}, make_three_powers)
    first = chosen(rng, 72, lambda r: make_index_number(r, 2, 40, 200))
    second = chosen(rng, 180, lambda r: make_index_number(r, 3, 100, 400))
    rows = [question("prime_factors.index_form",
                     ["Write %s in index form." % expanded_counts(c)],
                     index_text(c),
                     [maths("%s = %s" % (expanded_counts(c), index_text(c)))],
                     task("index_form", value_of(c)))
            for c in (two, three)]
    for n in (first, second):
        counts = model.prime_counts(n)
        rows.append(question(
            "prime_factors.index_form",
            ["Write %d as a product of prime factors in index form." % n],
            index_text(counts),
            tree_steps(n) + [maths("%d = %s" % (n, index_text(counts)))],
            task("express", n)))
    return rows


def make_value_three(r):
    p, q, s = sorted(r.sample((2, 3, 5, 7), 3))
    counts = {p: r.randint(1, 3), q: r.randint(1, 2), s: 1}
    need(max(counts.values()) >= 2 and value_of(counts) <= 400)
    return counts


def make_value_two(r):
    p, q = sorted(r.sample((2, 3, 5), 2))
    counts = {p: r.randint(2, 4), q: r.randint(2, 3)}
    need(value_of(counts) <= 600)
    return counts


def make_missing_prime(r):
    known = r.choice(({2: 2, 3: 1}, {2: 1, 3: 2}, {2: 3}, {2: 2},
                      {2: 1, 3: 1}, {3: 2}))
    p = r.choice((5, 7, 11, 13))
    need(value_of(known) * p <= 300)
    return (known, p)


def make_not_prime(r):
    """Two of the primes multiplied together and left as one composite."""
    n = r.randint(24, 200)
    primes = model.expanded(model.prime_counts(n))
    need(len(primes) >= 4)
    i, j = sorted(r.sample(range(len(primes)), 2))
    rest = [p for k, p in enumerate(primes) if k not in (i, j)]
    return (n, tuple(sorted(rest)) + (primes[i] * primes[j],))


def s18_backwards(rng):
    three = chosen(rng, {2: 3, 3: 1, 5: 1}, make_value_three)
    two = chosen(rng, {2: 2, 3: 3}, make_value_two)
    known, missing = chosen(rng, ({2: 2, 3: 1}, 7), make_missing_prime)
    n, shown = chosen(rng, (60, (2, 5, 6)), make_not_prime)
    whole = value_of(known) * missing
    composite = [c for c in shown if not model.is_prime(c)][0]
    rows = [question("prime_factors.recover",
                     ["Which whole number is represented by %s?" % index_text(c)],
                     value_of(c),
                     [maths("%s = %d" % (expanded_counts(c), value_of(c)))],
                     task("recover", value_of(c)))
            for c in (three, two)]
    rows.append(question(
        "prime_factors.recover",
        ["Find the missing prime number.", "%d = %s × □" % (whole, index_text(known))],
        missing, [maths("%d ÷ %d = %d" % (whole, value_of(known), missing))],
        task("missing_prime", whole, missing)))
    rows.append(question(
        "factors.error",
        ["A student writes %d = %s." % (n, " × ".join(map(str, shown))),
         "They say this is the prime factor decomposition of %d." % n,
         "What have they done correctly? What is left to do?"],
        "The product is %d, which is correct, but %d is not prime: %d = %s. The "
        "prime factor decomposition is %d = %s."
        % (n, composite, composite, expanded_text(composite),
           n, index_text(model.prime_counts(n))),
        tree_steps(n), task("not_prime", n, *shown)))
    return rows


# ---- Block G: prime factor Venn diagrams -----------------------------

def venn_figure(a, b, study, filled=True, shade=None):
    """Public Venn figure. filled=False is a blank diagram (C6)."""
    fig = {"kind": "factor_venn", "study": study, "numbers": [a, b]}
    if filled:
        fig["regions"] = [list(r) for r in model.venn_regions(a, b)]
    if shade:
        fig["shade"] = shade
    return fig


def region_text(values):
    return listed(values) if values else "none"


def placements(a, b):
    left, shared, right = model.venn_regions(a, b)
    return "%d only: %s. Both: %s. %d only: %s." % (
        a, region_text(left), region_text(shared), b, region_text(right))


def product_line(values):
    if not values:
        return "1"
    total = 1
    for v in values:
        total *= v
    return "%s = %d" % (" × ".join(str(v) for v in values), total)


def venn_steps(a, b):
    return [maths("%d = %s" % (a, expanded_text(a))),
            maths("%d = %s" % (b, expanded_text(b))),
            words(placements(a, b))]


def hcf_venn_steps(a, b):
    shared = model.venn_regions(a, b)[1]
    return venn_steps(a, b) + [words("HCF: multiply the middle. %s" % product_line(shared))]


def lcm_venn_steps(a, b):
    left, shared, right = model.venn_regions(a, b)
    every = sorted(left + shared + right)
    return venn_steps(a, b) + [
        words("LCM: multiply every prime in the diagram once. %s" % product_line(every))]


def s19_sharing(rng, link):
    a, b = link["central"]
    shared = model.venn_regions(a, b)[1]
    return [
        question("prime_factors.product",
                 ["Write %d and %d as products of prime factors." % (a, b),
                  "Write every prime, including repeats."],
                 "%d = %s. %d = %s." % (a, expanded_text(a), b, expanded_text(b)),
                 tree_steps(a) + tree_steps(b), task("both_products", a, b)),
        question("hcf.venn",
                 ["Pair up the prime factors of %d and %d, one from each number." % (a, b),
                  "Which prime factors do they share?"],
                 listed_and(shared), [words(placements(a, b))], task("shared", a, b)),
        question("hcf.venn",
                 ["Place the prime factors of %d and %d in the Venn diagram." % (a, b)],
                 placements(a, b), venn_steps(a, b), task("place", a, b),
                 figure=venn_figure(a, b, "C6", filled=False),
                 worked=venn_figure(a, b, "C2")),
        question("hcf.venn",
                 ["Use your Venn diagram for %d and %d." % (a, b),
                  "Multiply the prime factors in each whole circle. What do you notice?"],
                 "Left circle: %s = %d. Right circle: %s = %d. Each circle rebuilds its "
                 "number." % (expanded_text(a), a, expanded_text(b), b),
                 venn_steps(a, b), task("rebuild", a, b), worked=venn_figure(a, b, "C2")),
    ]


def s20_hcf_venn(rng, link):
    rows = []
    for a, b in (link["central"], link["simple"]):
        rows.append(question(
            "hcf.venn", ["Use the Venn diagram to find the HCF of %d and %d." % (a, b)],
            model.hcf(a, b), hcf_venn_steps(a, b), task("hcf_venn", a, b),
            figure=venn_figure(a, b, "C2"), worked=venn_figure(a, b, "C3", shade="hcf")))
    a, b = link["venn"]
    rows.append(question(
        "hcf.venn",
        ["Complete the Venn diagram for %d and %d." % (a, b),
         "Use it to find the HCF of %d and %d." % (a, b)],
        model.hcf(a, b), hcf_venn_steps(a, b), task("hcf_venn", a, b),
        figure=venn_figure(a, b, "C6", filled=False),
        worked=venn_figure(a, b, "C3", shade="hcf")))
    a, b = link["coprime"]
    rows.append(question(
        "hcf.venn",
        ["Complete the Venn diagram for %d and %d." % (a, b),
         "Explain what the empty middle tells you."],
        "They share no prime factors, so the middle is empty and the HCF of %d and %d "
        "is 1." % (a, b),
        hcf_venn_steps(a, b), task("coprime_venn", a, b),
        figure=venn_figure(a, b, "C6", filled=False),
        worked=venn_figure(a, b, "C3", shade="hcf")))
    return rows


def s21_lcm_venn(rng, link):
    rows = []
    for a, b in (link["central"], link["simple"]):
        rows.append(question(
            "lcm.venn", ["Use the Venn diagram to find the LCM of %d and %d." % (a, b)],
            model.lcm(a, b), lcm_venn_steps(a, b), task("lcm_venn", a, b),
            figure=venn_figure(a, b, "C2"), worked=venn_figure(a, b, "C4", shade="lcm")))
    a, b = link["venn"]
    rows.append(question(
        "lcm.venn",
        ["Complete the Venn diagram for %d and %d." % (a, b),
         "Use it to find the LCM of %d and %d." % (a, b)],
        model.lcm(a, b), lcm_venn_steps(a, b), task("lcm_venn", a, b),
        figure=venn_figure(a, b, "C6", filled=False),
        worked=venn_figure(a, b, "C4", shade="lcm")))
    a, b = link["central"]
    shared = model.venn_regions(a, b)[1]
    rows.append(question(
        "factors.error",
        ["A student multiplies %d by %d to find the LCM of %d and %d." % (a, b, a, b),
         "Explain why their answer is too large."],
        "%d × %d = %d counts the shared prime factors %s twice. Each prime in the "
        "diagram should be used once: the LCM is %d."
        % (a, b, a * b, listed_and(shared), model.lcm(a, b)),
        lcm_venn_steps(a, b), task("double_count", a, b),
        worked=venn_figure(a, b, "C4", shade="lcm")))
    return rows


def make_contained(r):
    a = r.choice((12, 18, 20, 24, 28, 36, 40, 45, 50))
    b = a * r.choice((2, 3, 5))
    need(b <= 200)
    return (a, b)


def s22_both(rng, link):
    rows = []
    for i, (a, b) in enumerate(link["long"]):
        if i == 0:
            prompt = ["Use a Venn diagram to find the HCF and LCM of %d and %d." % (a, b)]
            figure = venn_figure(a, b, "C6", filled=False)
        else:
            prompt = ["Find the HCF and LCM of %d and %d." % (a, b)]
            figure = None
        rows.append(question(
            "hcf.venn", prompt,
            "HCF = %d, LCM = %d" % (model.hcf(a, b), model.lcm(a, b)),
            hcf_venn_steps(a, b) + lcm_venn_steps(a, b)[-1:], task("both", a, b),
            figure=figure, worked=venn_figure(a, b, "C2")))
    a, b = chosen(rng, (36, 108), make_contained)
    rows.append(question(
        "hcf.venn",
        ["Find the HCF and LCM of %d and %d." % (a, b),
         "Explain why one outer region of the Venn diagram is empty."],
        "HCF = %d, LCM = %d. Every prime factor of %d is also a prime factor of %d, "
        "so the %d-only region is empty." % (a, b, a, b, a),
        hcf_venn_steps(a, b) + lcm_venn_steps(a, b)[-1:], task("contained", a, b),
        worked=venn_figure(a, b, "C2")))
    return rows


# ---- Block H: highest and lowest powers ------------------------------

def tower_figure(a, b, study, mode="plain", coloured=True):
    """Two solid towers of prime chips (teacher's method, gallery D)."""
    return {"kind": "factor_towers", "study": study, "numbers": [a, b],
            "mode": mode, "coloured": coloured}


def picked(first, second, pick):
    """Choose a power of each prime: min for the HCF, max for the LCM."""
    found = {}
    for p in sorted(set(first) | set(second)):
        e = pick(first.get(p, 0), second.get(p, 0))
        if e:
            found[p] = e
    return found


def given(a, b):
    return "%d = %s and %d = %s" % (a, index_text(model.prime_counts(a)),
                                    b, index_text(model.prime_counts(b)))


def power_steps(first, second):
    low, high = picked(first, second, min), picked(first, second, max)
    return [words("Line up the powers of each prime."),
            words("HCF: the lowest power of each prime. %s = %d"
                  % (index_text(low) or "1", value_of(low))),
            words("LCM: the highest power of each prime. %s = %d"
                  % (index_text(high), value_of(high)))]


def make_small_powers(r):
    a, b = sorted(r.sample(range(6, 61), 2))
    need(gcd(a, b) > 1 and b % a)
    return (a, b)


def s23_powers(rng, link):
    a, b = link["central"]
    ca, cb = model.prime_counts(a), model.prime_counts(b)
    rows = [
        question("hcf.given_factors",
                 ["Given %s," % given(a, b),
                  "choose the lowest power of each prime and multiply. What have you found?"],
                 "%s = %d, the HCF." % (index_text(picked(ca, cb, min)), model.hcf(a, b)),
                 power_steps(ca, cb), task("lowest", a, b),
                 figure=tower_figure(a, b, "D2"),
                 worked=tower_figure(a, b, "D3", "hcf")),
        question("lcm.given_factors",
                 ["Given %s," % given(a, b),
                  "choose the highest power of each prime and multiply. What have you found?"],
                 "%s = %d, the LCM." % (index_text(picked(ca, cb, max)), model.lcm(a, b)),
                 power_steps(ca, cb), task("highest", a, b),
                 figure=tower_figure(a, b, "D2"),
                 worked=tower_figure(a, b, "D4", "lcm")),
    ]
    a, b = link["long"][1]
    ca, cb = model.prime_counts(a), model.prime_counts(b)
    m = max(set(ca) ^ set(cb))
    owner, other = (a, b) if m in ca else (b, a)
    rows.append(question(
        "lcm.given_factors",
        ["Given %s," % given(a, b),
         "explain why %d appears in the LCM but not in the HCF." % m],
        "%d has no factor of %d, so %d cannot be shared and is not in the HCF. %d has "
        "%s, the highest power of %d, so it is in the LCM."
        % (other, m, m, owner, power(m, model.prime_counts(owner)[m]), m),
        power_steps(ca, cb), task("missing_base", a, b, m),
        figure=tower_figure(a, b, "D7", coloured=False),
        worked=tower_figure(a, b, "D4", "lcm", coloured=False)))
    a, b = chosen(rng, (8, 12), make_small_powers)
    ca, cb = model.prime_counts(a), model.prime_counts(b)
    rows.append(question(
        "factors.error",
        ["A student uses the highest power of each prime to find the HCF of %d and %d."
         % (a, b), "Explain their mistake."],
        "%s. The highest powers give %s = %d, which is the LCM. The HCF needs the "
        "lowest powers: %s = %d."
        % (given(a, b), index_text(picked(ca, cb, max)), model.lcm(a, b),
           index_text(picked(ca, cb, min)), model.hcf(a, b)),
        power_steps(ca, cb), task("wrong_powers", a, b)))
    return rows


def make_crossing(r):
    """Each number holds the higher power of a different prime."""
    p, q = sorted(r.sample((2, 3, 5), 2))
    x1, x2 = r.sample(range(1, 5), 2)
    y1, y2 = r.sample(range(1, 4), 2)
    need((x1 - x2) * (y1 - y2) < 0)
    first, second = {p: x1, q: y1}, {p: x2, q: y2}
    need(value_of(first) <= 2000 and value_of(second) <= 2000)
    return (first, second)


def make_missing_base(r):
    p, q, s = sorted(r.sample((2, 3, 5, 7), 3))
    first = {p: r.randint(2, 3), s: r.randint(1, 2)}
    second = {p: 1, q: 1, s: r.randint(1, 2)}
    need(value_of(first) <= 2000 and value_of(second) <= 2000)
    return (first, second)


def make_large(r):
    a, b = sorted(r.sample(range(100, 701), 2))
    need(gcd(a, b) >= 12 and b % a and model.lcm(a, b) <= 3000)
    return (a, b)


def s24_directly(rng):
    crossing = chosen(rng, ({2: 4, 3: 2}, {2: 2, 3: 3}), make_crossing)
    missing = chosen(rng, ({2: 3, 5: 2}, {2: 1, 3: 1, 5: 1}), make_missing_base)
    first = chosen(rng, (180, 252), make_large)
    second = chosen(rng, (420, 630), make_large)
    need(first != second)
    rows = []
    for one, two in (crossing, missing):
        low, high = picked(one, two, min), picked(one, two, max)
        rows.append(question(
            "hcf.given_factors",
            ["A = %s and B = %s." % (index_text(one), index_text(two)),
             "Find the HCF and LCM of A and B."],
            "HCF = %s = %d, LCM = %s = %d" % (index_text(low), value_of(low),
                                              index_text(high), value_of(high)),
            power_steps(one, two), task("powers", value_of(one), value_of(two))))
    for a, b in (first, second):
        ca, cb = model.prime_counts(a), model.prime_counts(b)
        rows.append(question(
            "hcf.two", ["Find the HCF and LCM of %d and %d." % (a, b)],
            "HCF = %d, LCM = %d" % (model.hcf(a, b), model.lcm(a, b)),
            [maths(given(a, b))] + power_steps(ca, cb), task("both", a, b)))
    return rows


# ---- Block I: applications and deeper reasoning ----------------------

PACK_CONTEXTS = (
    ("A teacher has %d pencils and %d pens.", "pencils", "pens", "packs"),
    ("A shop has %d apples and %d pears.", "apples", "pears", "bags"),
    ("Sam has %d chocolates and %d toffees.", "chocolates", "toffees", "party bags"),
)
MEET_CONTEXTS = (
    ("Two lights flash every %d seconds and every %d seconds.",
     "They flash together now. How long until they next flash together?", "seconds"),
    ("Two runners take %d seconds and %d seconds to run one lap.",
     "They start together on the line. How long until they are next on the line "
     "together?", "seconds"),
    ("Two bells ring every %d minutes and every %d minutes.",
     "They ring together now. How long until they next ring together?", "minutes"),
)
CUT_CONTEXTS = ("Two ribbons are %d cm and %d cm long.",
                "Two planks are %d cm and %d cm long.",
                "Two lengths of rope are %d cm and %d cm long.")
TIMETABLE_CONTEXTS = (
    ("One bus leaves every %d minutes and another leaves every %d minutes.", "leave"),
    ("One train arrives every %d minutes and another arrives every %d minutes.", "arrive"),
)


def clock(minutes):
    return "%02d:%02d" % divmod(minutes, 60)


def make_meet(r):
    a, b = sorted(r.sample(range(4, 21), 2))
    need(gcd(a, b) > 1 and b % a and model.lcm(a, b) <= 120)
    return (a, b)


def make_timetable(r):
    a, b = sorted(r.sample(range(6, 31), 2))
    need(gcd(a, b) > 1 and b % a and model.lcm(a, b) <= 120)
    return (a, b, r.randrange(420, 660, 5))


def s25_which(rng, link):
    a, b = link["central"]
    opening, first, second, group = chosen(rng, PACK_CONTEXTS[0],
                                           lambda r: r.choice(PACK_CONTEXTS))
    g = model.hcf(a, b)
    c, d = chosen(rng, (8, 12), make_meet)
    say, ask, unit = chosen(rng, MEET_CONTEXTS[0], lambda r: r.choice(MEET_CONTEXTS))
    e, f = link["long"][2]
    cut = chosen(rng, CUT_CONTEXTS[0], lambda r: r.choice(CUT_CONTEXTS))
    s, t, start = chosen(rng, (15, 20, 550), make_timetable)
    timetable, verb = chosen(rng, TIMETABLE_CONTEXTS[0],
                             lambda r: r.choice(TIMETABLE_CONTEXTS))
    later = start + model.lcm(s, t)
    return [
        question("hcf.equal_groups",
                 [opening % (a, b),
                  "They are put into identical %s, using every item." % group,
                  "What is the greatest number of %s that can be made?" % group],
                 "%d %s, each with %d %s and %d %s." % (g, group, a // g, first, b // g, second),
                 hcf_steps(a, b), task("equal_groups", a, b)),
        question("lcm.timetable", [say % (c, d), ask],
                 "%d %s" % (model.lcm(c, d), unit), lcm_steps(c, d), task("meet", c, d)),
        question("hcf.equal_groups",
                 [cut % (e, f),
                  "Both are cut into pieces of the same length, with nothing left over.",
                  "What is the greatest possible length of each piece?"],
                 "%d cm" % model.hcf(e, f), hcf_steps(e, f), task("cut", e, f)),
        question("lcm.timetable",
                 [timetable % (s, t),
                  "Both %s at %s. When will they next %s together?" % (verb, clock(start), verb)],
                 clock(later),
                 lcm_steps(s, t) + [words("%s + %d minutes = %s"
                                          % (clock(start), model.lcm(s, t), clock(later)))],
                 task("timetable", s, t, start)),
    ]


def make_reverse(r):
    h = r.randint(2, 12)
    x, y = sorted(r.sample(range(2, 8), 2))
    need(gcd(x, y) == 1 and h * y <= 150)
    a, b = h * x, h * y
    shown, other = (a, b) if r.random() < 0.5 else (b, a)
    return (h, model.lcm(a, b), shown, other)


def reverse_question(code, h, low, shown, other):
    return question(
        code,
        ["Two positive whole numbers have HCF %d and LCM %d." % (h, low),
         "One of the numbers is %d. Find the other number." % shown],
        other,
        [maths("%d × %d ÷ %d = %d" % (h, low, shown, other)),
         words("Check: the HCF of %d and %d is %d and the LCM is %d." % (shown, other, h, low))],
        task("reverse", h, low, shown))


def s26_what_else(rng, link):
    a, b = link["central"]
    h, low = model.hcf(a, b), model.lcm(a, b)
    shared = model.venn_regions(a, b)[1]
    reverse = chosen(rng, (6, 120, 24, 30), make_reverse)
    return [
        question("hcf.two", ["Find the HCF and LCM of %d and %d." % (a, b)],
                 "HCF = %d, LCM = %d" % (h, low),
                 hcf_venn_steps(a, b) + lcm_venn_steps(a, b)[-1:], task("both", a, b)),
        question("hcf.two",
                 ["Calculate %d × %d and %d × %d." % (a, b, h, low), "What do you notice?"],
                 "%d × %d = %d and %d × %d = %d. The two products are equal."
                 % (a, b, a * b, h, low, h * low),
                 [maths("%d × %d = %d" % (a, b, a * b)), maths("%d × %d = %d" % (h, low, h * low))],
                 task("product", a, b)),
        question("hcf.venn",
                 ["Use the Venn diagram for %d and %d." % (a, b),
                  "Explain why %d × %d = HCF × LCM." % (a, b)],
                 "Multiplying %d by %d multiplies both whole circles, so the shared primes "
                 "%s are counted twice and the others once. HCF × LCM multiplies the "
                 "middle by the whole diagram, which also counts the shared primes twice "
                 "and the others once. Both products are %d."
                 % (a, b, listed_and(shared), a * b),
                 venn_steps(a, b), task("identity", a, b), figure=venn_figure(a, b, "C2")),
        reverse_question("lcm.reconstruct", *reverse),
    ]


def make_cube_multiplier(r):
    n = r.randint(12, 200)
    need(2 <= model.cube_multiplier(n) <= 1000)
    return n


def make_all_pairs(r):
    h = r.randint(2, 12)
    k = r.randint(4, 36)
    need(len(model.prime_counts(k)) == 2 and h * k <= 400)
    return (h, h * k)


def root_of(value, k):
    guess = round(value ** (1 / k))
    for c in (guess - 1, guess, guess + 1):
        if c ** k == value:
            return c
    raise ValueError("Not a perfect power")


def s27_challenge(rng, link):
    n = link["square"]
    m = model.square_multiplier(n)
    cube = chosen(rng, 90, make_cube_multiplier)
    c = model.cube_multiplier(cube)
    reverse = chosen(rng, (8, 96, 24, 32), make_reverse)
    h, low = chosen(rng, (6, 72), make_all_pairs)
    pairs = sorted(tuple(p) for p in model.pairs_with(h, low))
    cores = " or ".join("%d and %d" % (x // h, y // h) for x, y in pairs)
    return [
        question("prime_factors.square_multiplier",
                 ["Find the smallest positive whole number that %d must be multiplied by "
                  "to make a perfect square." % n],
                 "%d. %d = %s, so %d × %d = %d = %d²."
                 % (m, n, index_text(model.prime_counts(n)), n, m, n * m, root_of(n * m, 2)),
                 [words("Every power must be even in a perfect square.")],
                 task("square_multiplier", n)),
        question("prime_factors.cube_multiplier",
                 ["Find the smallest positive whole number that %d must be multiplied by "
                  "to make a perfect cube." % cube],
                 "%d. %d = %s, so multiply by %s = %d to make %d = %d³."
                 % (c, cube, index_text(model.prime_counts(cube)),
                    index_text(model.prime_counts(c)), c, cube * c, root_of(cube * c, 3)),
                 [words("Every power must be a multiple of 3 in a perfect cube.")],
                 task("cube_multiplier", cube)),
        reverse_question("lcm.reconstruct", *reverse),
        question("lcm.reconstruct",
                 ["Find every pair of positive whole numbers with HCF %d and LCM %d." % (h, low),
                  "Explain why your list is complete."],
                 "%s. Divide both numbers by %d: the results share no factor and multiply "
                 "to %d, so they must be %s."
                 % (listed_and(["(%d, %d)" % p for p in pairs]), h, low // h, cores),
                 [words("Both numbers are %d times a pair with no common factor." % h)],
                 task("all_pairs", h, low)),
    ]


# ---- Block J: connected applications and challenge -------------------

def make_floor(r):
    h = r.choice((20, 25, 30, 40, 50, 60, 75, 80))
    x, y = sorted(r.sample(range(2, 7), 2))
    need(gcd(x, y) == 1 and h * y <= 600)
    return (h * x, h * y)


def make_pack_sizes(r):
    x, y = r.sample(range(4, 16), 2)
    need(gcd(x, y) > 1 and x % y and y % x)
    return (x, y)


def make_threshold(r):
    x, y = make_pack_sizes(r)
    low = model.lcm(x, y)
    t = r.choice((50, 60, 75, 80, 100, 120, 150))
    need(low <= 60 and t > low and t % low)
    return (x, y, t)


def s28_elsewhere(rng):
    a, b = chosen(rng, (180, 240), make_floor)
    g = model.hcf(a, b)
    x, y = chosen(rng, (8, 6), make_pack_sizes)
    p, q, t = chosen(rng, (12, 18, 100), make_threshold)
    low, shared = model.lcm(x, y), model.lcm(p, q)
    answer = -(-t // shared) * shared
    return [
        question("hcf.tiling",
                 ["A rectangular floor measures %d cm by %d cm." % (a, b),
                  "It is covered with identical square tiles, with no tiles cut.",
                  "Find the largest possible side length of a tile."],
                 "%d cm" % g, hcf_steps(a, b), task("tile", a, b)),
        question("hcf.tiling",
                 ["How many of these largest tiles cover the %d cm by %d cm floor?" % (a, b)],
                 "%d tiles: %d rows of %d." % ((a // g) * (b // g), a // g, b // g),
                 [maths("%d ÷ %d = %d" % (a, g, a // g)), maths("%d ÷ %d = %d" % (b, g, b // g))],
                 task("tiles", a, b)),
        question("lcm.packs",
                 ["Bread rolls are sold in packs of %d. Burgers are sold in packs of %d." % (x, y),
                  "What is the smallest number of each that can be bought so that there is "
                  "one roll for every burger?"],
                 "%d of each: %d packs of rolls and %d packs of burgers."
                 % (low, low // x, low // y),
                 lcm_steps(x, y), task("packs", x, y)),
        question("lcm.packs",
                 ["Pens are sold in packs of %d and notebooks in packs of %d." % (p, q),
                  "A teacher wants the same number of pens and notebooks, with at least %d "
                  "of each." % t,
                  "What is the smallest number of each that can be bought?"],
                 "%d of each. The common multiples of %d and %d are %d, %d, %d, …"
                 % (answer, p, q, shared, 2 * shared, 3 * shared),
                 lcm_steps(p, q) + [words("Keep going past the LCM until you reach %d." % t)],
                 task("beyond_lcm", p, q, t)),
    ]


def make_square_divisor(r):
    n = r.randint(20, 300)
    d = model.square_divisor(n)
    need(d >= 2 and n // d >= 4)
    return n


def make_cube_both(r):
    n = r.randint(16, 400)
    d, m = model.cube_divisor(n), model.cube_multiplier(n)
    need(d >= 2 and 2 <= m <= 50 and n // d >= 8)
    return n


def divide_question(code, n, k):
    d = model.square_divisor(n) if k == 2 else model.cube_divisor(n)
    word, mark = ("square", "²") if k == 2 else ("cube", "³")
    return question(
        code,
        ["Find the smallest positive whole number that %d must be divided by to make "
         "a perfect %s." % (n, word)],
        "%d. %d ÷ %d = %d = %d%s." % (d, n, d, n // d, root_of(n // d, k), mark),
        [maths("%d = %s" % (n, index_text(model.prime_counts(n)))),
         words("Remove the prime factors that do not fit.")],
        task("divide", n, k))


def s29_add_remove(rng, link):
    n = link["square"]
    other = chosen(rng, 180, make_square_divisor)
    need(other != n)
    cube = chosen(rng, 108, make_cube_both)
    m = model.cube_multiplier(cube)
    return [
        divide_question("prime_factors.square_divisor", n, 2),
        divide_question("prime_factors.square_divisor", other, 2),
        divide_question("prime_factors.cube_divisor", cube, 3),
        question("prime_factors.cube_multiplier",
                 ["Find the smallest positive whole number that %d must be multiplied by "
                  "to make a perfect cube." % cube,
                  "Explain why the answer is different from the previous question."],
                 "%d. %d × %d = %d = %d³. %d = %s: dividing removes the leftover prime "
                 "factors, but multiplying adds the missing ones, so the answers differ."
                 % (m, cube, m, cube * m, root_of(cube * m, 3), cube,
                    index_text(model.prime_counts(cube))),
                 [words("Compare the powers with the next multiple of 3.")],
                 task("cube_both", cube)),
    ]


LETTERS = {"x": "ˣ", "y": "ʸ"}


def term(p, e):
    return "%d%s" % (p, LETTERS[e]) if isinstance(e, str) else power(p, e)


def with_unknowns(counts):
    return " × ".join(term(p, e) for p, e in sorted(counts.items()))


def make_hcf_unknown(r):
    p, q = sorted(r.sample((2, 3, 5), 2))
    bp = r.randint(3, 5)
    t = r.randint(1, bp - 1)
    aq, bq = r.randint(1, 3), r.randint(1, 3)
    h = p ** t * q ** min(aq, bq)
    need(h <= 500 and p ** bp * q ** bq <= 2000)
    return ({p: "x", q: aq}, {p: bp, q: bq}, h, t)


def make_lcm_unknown(r):
    p, q = sorted(r.sample((2, 3, 5), 2))
    bq = r.randint(1, 3)
    t = r.randint(bq + 1, 4)
    ap, bp = r.randint(1, 4), r.randint(1, 4)
    low = p ** max(ap, bp) * q ** t
    need(low <= 3000)
    return ({p: ap, q: "y"}, {p: bp, q: bq}, low, t)


def make_open(r):
    p, q = sorted(r.sample((2, 3, 5), 2))
    bp = r.randint(2, 4)
    aq, bq = r.randint(1, 3), r.randint(1, 3)
    h = p ** bp * q ** min(aq, bq)
    need(h <= 500)
    return ({p: "x", q: aq}, {p: bp, q: bq}, h, bp)


def make_both_unknown(r):
    p, q = sorted(r.sample((2, 3, 5), 2))
    bp, aq = r.randint(2, 4), r.randint(2, 4)
    tx, ty = r.randint(1, bp - 1), r.randint(1, aq - 1)
    h, low = p ** tx * q ** ty, p ** bp * q ** aq
    need(low <= 5000)
    return ({p: "x", q: aq}, {p: bp, q: "y"}, h, low, tx, ty)


def unknown_steps():
    return [words("The HCF takes the lower power of each prime; the LCM takes the higher.")]


def s30_unknown_powers(rng):
    first, second, h, x = chosen(rng, ({2: "x", 3: 1}, {2: 4, 3: 2}, 12, 2), make_hcf_unknown)
    third, fourth, low, y = chosen(rng, ({2: 3, 3: "y"}, {2: 2, 3: 2}, 216, 3), make_lcm_unknown)
    fifth, sixth, h2, least = chosen(rng, ({2: "x", 5: 1}, {2: 3, 5: 2}, 40, 3), make_open)
    seventh, eighth, h3, low3, x3, y3 = chosen(
        rng, ({2: "x", 3: 3}, {2: 3, 3: "y"}, 12, 216, 2, 1), make_both_unknown)
    base = min(fifth)
    pair = lambda one, two: "A = %s and B = %s." % (with_unknowns(one), with_unknowns(two))
    return [
        question("hcf.missing_power",
                 [pair(first, second), "The HCF of A and B is %d." % h, "Find x."],
                 "x = %d" % x, unknown_steps(), task("hcf_unknown", h)),
        question("lcm.missing_power",
                 [pair(third, fourth), "The LCM of A and B is %d." % low, "Find y."],
                 "y = %d" % y, unknown_steps(), task("lcm_unknown", low)),
        question("hcf.missing_power",
                 [pair(fifth, sixth), "The HCF of A and B is %d." % h2,
                  "Can you find x exactly? Explain."],
                 "No. Any whole number x ≥ %d works: the HCF uses the lower power of %d, "
                 "which is %s whenever x is at least %d."
                 % (least, base, power(base, least), least),
                 unknown_steps(), task("open", h2)),
        question("lcm.missing_power",
                 [pair(seventh, eighth),
                  "The HCF of A and B is %d and the LCM is %d." % (h3, low3), "Find x and y."],
                 "x = %d and y = %d" % (x3, y3), unknown_steps(), task("both_unknown", h3, low3)),
    ]


# ---- Public teaching stages ------------------------------------------

BUILDERS = (
    s01_pairs, s02_every_factor, s03_pairs_meet,
    s04_multiples, s05_two_ways,
    s06_two_factors, s07_recognise, s08_be_sure,
    s09_lists_share, s10_hcf, s11_longer,
    s12_lists_meet, s13_lcm, s14_how_far,
    s15_trees, s16_routes, s17_index_form, s18_backwards,
    s19_sharing, s20_hcf_venn, s21_lcm_venn, s22_both,
    s23_powers, s24_directly,
    s25_which, s26_what_else, s27_challenge,
    s28_elsewhere, s29_add_remove, s30_unknown_powers,
)

# Builders that take the per-seed linked pairs.
LINKED = (s10_hcf, s11_longer, s13_lcm,
          s19_sharing, s20_hcf_venn, s21_lcm_venn, s22_both, s23_powers,
          s25_which, s26_what_else, s27_challenge, s29_add_remove)

signature = ladder_kit.signature


def sections(seed):
    link = linked(seed)
    builders = [partial(b, link=link) if b in LINKED else b for b in BUILDERS]
    yield from ladder_kit.vary(
        "factors", builders, plan.STAGES, seed, plan.expected_form,
        stage_numbers=range(1, len(BUILDERS) + 1), retry=(ValueError,))