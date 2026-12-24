"""Factors, multiples and primes: the exact mathematics.

Role: model · Part of: questionbank/factors · Pure

Built for docs/FACTORS_MULTIPLES_PRIMES.txt. Positive integers only.
Prime multiplicity is explicit, because a prime factor Venn diagram
needs every occurrence:

    prime_counts(72)  -> {2: 3, 3: 2}
    expanded(72)      -> [2, 2, 2, 3, 3]

For each prime with exponents x (in A) and y (in B), missing primes
counting as 0:

    shared     min(x, y)          the intersection, the HCF
    left only  x - min(x, y)
    right only y - min(x, y)
    combined   max(x, y)          the whole diagram, the LCM

The product of no factors is 1. Factor trees are nested dicts
{"value": n, "children": [left, right]}; a leaf has no children.
"""

from math import isqrt


# ---- Factors and multiples ------------------------------------------------

def positive(n):
    if type(n) is not int or n < 1:
        raise ValueError("Expected a positive integer, got %r" % (n,))
    return n


def factors(n):
    """Every positive factor, ascending."""
    n = positive(n)
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    large = [n // d for d in reversed(small) if d * d != n]
    return small + large


def factor_pairs(n):
    """Unordered pairs (a, b), a <= b, a × b = n, smaller member ascending.
    A square number's root pair appears once as (r, r)."""
    n = positive(n)
    return [(d, n // d) for d in range(1, isqrt(n) + 1) if n % d == 0]


def is_prime(n):
    """Exactly two distinct positive factors. 1 is not prime."""
    n = positive(n)
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))


def primes_below(limit):
    return [n for n in range(2, limit) if is_prime(n)]


def multiples(n, count):
    """The first count positive multiples."""
    n = positive(n)
    return [n * k for k in range(1, count + 1)]


def common_multiples(a, b, count):
    """The first count positive common multiples."""
    step = lcm(a, b)
    return [step * k for k in range(1, count + 1)]


def entries_until_match(a, b):
    """How many multiples of a and of b must be listed to reach the LCM."""
    step = lcm(a, b)
    return step // a, step // b


# ---- Prime decomposition ----------------------------------------------------

def prime_counts(n):
    """{prime: exponent} by repeated division, primes ascending."""
    n = positive(n)
    counts = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            counts[p] = counts.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        counts[n] = counts.get(n, 0) + 1
    return counts


def expanded(counts):
    """Individual prime occurrences, ascending: {2: 3, 3: 1} -> [2, 2, 2, 3]."""
    if isinstance(counts, int):
        counts = prime_counts(counts)
    return [p for p in sorted(counts) for _ in range(counts[p])]


def reconstruct(counts):
    """The integer a {prime: exponent} map (or a list of primes) stands for."""
    total = 1
    if isinstance(counts, dict):
        for p, e in counts.items():
            total *= p ** e
    else:
        for p in counts:
            total *= p
    return total


def common_counts(a, b):
    """Lowest power of each prime: the HCF's exponents."""
    ca, cb = prime_counts(a), prime_counts(b)
    shared = {p: min(ca[p], cb[p]) for p in ca if p in cb}
    return {p: e for p, e in sorted(shared.items()) if e}


def combined_counts(a, b):
    """Highest power of each prime: the LCM's exponents."""
    ca, cb = prime_counts(a), prime_counts(b)
    primes = sorted(set(ca) | set(cb))
    return {p: max(ca.get(p, 0), cb.get(p, 0)) for p in primes}


def venn_regions(a, b):
    """(left only, shared, right only) as lists of prime occurrences."""
    ca, cb = prime_counts(a), prime_counts(b)
    left, shared, right = [], [], []
    for p in sorted(set(ca) | set(cb)):
        x, y = ca.get(p, 0), cb.get(p, 0)
        low = min(x, y)
        shared += [p] * low
        left += [p] * (x - low)
        right += [p] * (y - low)
    return left, shared, right


def hcf(a, b):
    return reconstruct(common_counts(a, b))


def lcm(a, b):
    return reconstruct(combined_counts(a, b))


def pairs_with(high, low):
    """Every unordered pair (a, b), a <= b, with HCF high and LCM low.

    Divide by the HCF: the remaining pair is coprime with product low/high.
    """
    if low % high:
        return []
    rest = low // high
    return [(high * x, high * y) for x, y in factor_pairs(rest)
            if hcf(x, y) == 1]


# ---- Perfect powers -----------------------------------------------------------

def power_multiplier(n, k):
    """Smallest positive m with n × m a perfect k-th power."""
    m = 1
    for p, e in prime_counts(n).items():
        m *= p ** ((-e) % k)
    return m


def power_divisor(n, k):
    """Smallest positive d with n ÷ d a perfect k-th power (integer quotient)."""
    d = 1
    for p, e in prime_counts(n).items():
        d *= p ** (e % k)
    return d


def square_multiplier(n):
    return power_multiplier(n, 2)


def cube_multiplier(n):
    return power_multiplier(n, 3)


def square_divisor(n):
    return power_divisor(n, 2)


def cube_divisor(n):
    return power_divisor(n, 3)


def is_power(n, k):
    return all(e % k == 0 for e in prime_counts(n).values())


# ---- Factor trees -------------------------------------------------------------

def splits(n):
    """Non-trivial unordered first splits (a, b), 1 < a <= b, a × b = n."""
    return [(a, b) for a, b in factor_pairs(n) if a > 1]


def tree(n, first=None, rule="smallest", rng=None):
    """A complete factor tree.

    first  the root's split (a, b); otherwise chosen by rule
    rule   "smallest" splits off the smallest prime, "balanced" takes the
           closest pair, "random" uses rng
    """
    n = positive(n)
    if is_prime(n):
        return {"value": n}
    options = splits(n)
    if first is not None:
        if tuple(sorted(first)) not in options:
            raise ValueError("%r does not split %d" % (first, n))
        a, b = sorted(first)
    elif rule == "balanced":
        a, b = options[-1]
    elif rule == "random":
        a, b = rng.choice(options)
    else:
        a, b = options[0]
    return {"value": n,
            "children": [tree(a, rule=rule, rng=rng), tree(b, rule=rule, rng=rng)]}


def leaves(node):
    if "children" not in node:
        return [node["value"]]
    return leaves(node["children"][0]) + leaves(node["children"][1])


def nodes(node):
    found = [node]
    for child in node.get("children", ()):
        found += nodes(child)
    return found


def depth(node):
    if "children" not in node:
        return 0
    return 1 + max(depth(c) for c in node["children"])