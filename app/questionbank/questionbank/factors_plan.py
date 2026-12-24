"""Factors, multiples and primes: teaching plan (v1, all 30 stages).

Role: plan · Part of: questionbank/factors · Pure

Built to docs/FACTORS_MULTIPLES_PRIMES.txt (19 Dec 2026). Find factors
and multiples, recognise primes, find common factors and multiples by
listing until listing becomes tiresome, break numbers into primes,
compare the prime building blocks in a Venn diagram, express the same
reasoning through powers, then apply and challenge. Forms are the
existing number_core identities plus factors_catalogue.
"""

TOPIC = "Factors, multiples and primes"
KEY = "factors.full"
VERSION = 1

BLOCKS = (
    ("A", "Factors and factor pairs", 1, 3),
    ("B", "Multiples and divisibility", 4, 5),
    ("C", "Prime numbers", 6, 8),
    ("D", "Highest common factor by listing", 9, 11),
    ("E", "Lowest common multiple by listing", 12, 14),
    ("F", "Prime factor decomposition", 15, 18),
    ("G", "Prime factor Venn diagrams", 19, 22),
    ("H", "Highest and lowest powers", 23, 24),
    ("I", "Applications and deeper reasoning", 25, 27),
    ("J", "Connected applications and challenge", 28, 30),
)

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("What multiplies together?",
     "factors.pairs factors.pairs factors.pairs factors.pairs",
     "Use multiplication facts you know. A pair can be written either way round."),
    ("Finding every factor",
     "factors.list factors.list factors.list factors.error",
     "Search from 1 upwards and write down both numbers in each pair."),
    ("When the pairs meet",
     "factors.pairs factors.list factors.list factors.error",
     "Stop searching when the pairs meet."),
    ("Going in the other direction",
     "factors.multiples factors.multiples factors.identify factors.multiples",
     "Multiples are what you get when you multiply a number by 1, 2, 3, …"),
    ("Two ways of saying the same thing",
     "factors.identify factors.identify factors.divisibility factors.divisibility",
     "If a divides b exactly, a is a factor of b and b is a multiple of a."),
    ("Exactly two factors",
     "factors.list factors.list primes.recognise primes.definition",
     "Count how many different factors each number has."),
    ("Recognising primes",
     "primes.recognise primes.recognise primes.explain primes.counterexample",
     "A prime number has exactly two factors: 1 and itself."),
    ("How can we be sure?",
     "primes.test primes.test primes.test factors.error",
     "Test prime divisors in order. Stop once the next prime squared is too big."),
    ("What do the lists share?",
     "factors.list factors.common hcf.listing factors.common",
     "List every factor before choosing the common ones."),
    ("Finding the HCF",
     "hcf.listing hcf.listing hcf.listing hcf.listing",
     "HCF means highest common factor."),
    ("Longer lists",
     "hcf.listing hcf.listing hcf.listing factors.error",
     "List the factors of both numbers. Show all your working."),
    ("When do the lists meet?",
     "factors.multiples factors.common lcm.listing factors.common",
     "List multiples in order until the lists meet."),
    ("Finding the LCM",
     "lcm.listing lcm.listing lcm.listing lcm.listing",
     "LCM means lowest common multiple."),
    ("How far must we keep going?",
     "lcm.listing lcm.listing lcm.listing factors.error",
     "Keep listing multiples until you find one in both lists."),
    ("Keep breaking it down",
     "prime_factors.tree prime_factors.tree prime_factors.tree prime_factors.tree",
     "Split each number that is not prime. Stop when every branch ends in a prime."),
    ("Different routes, same primes",
     "prime_factors.tree prime_factors.tree prime_factors.tree prime_factors.product",
     "Every question uses the same number."),
    ("Writing repeated factors efficiently",
     "prime_factors.index_form prime_factors.index_form prime_factors.index_form "
     "prime_factors.index_form",
     "Write repeated prime factors as powers."),
    ("Reading the decomposition backwards",
     "prime_factors.recover prime_factors.recover prime_factors.recover factors.error",
     "Multiply the prime factors back together."),
    ("Sharing individual prime factors",
     "prime_factors.product hcf.venn hcf.venn hcf.venn",
     "Every question uses the same two numbers."),
    ("Finding the HCF in the diagram",
     "hcf.venn hcf.venn hcf.venn hcf.venn",
     "Multiply the prime factors in the shared region."),
    ("Finding the LCM in the diagram",
     "lcm.venn lcm.venn lcm.venn factors.error",
     "Multiply every prime factor in the whole diagram once."),
    ("One diagram, two answers",
     "hcf.venn hcf.venn hcf.venn hcf.venn",
     "Use one diagram to find both the HCF and the LCM."),
    ("Can we see it without drawing the circles?",
     "hcf.given_factors lcm.given_factors lcm.given_factors factors.error",
     "Line up the powers of each prime."),
    ("Working directly with powers",
     "hcf.given_factors hcf.given_factors hcf.two hcf.two",
     "Find the HCF and LCM of each pair."),
    ("Which calculation do we need?",
     "hcf.equal_groups lcm.timetable hcf.equal_groups lcm.timetable",
     "Decide what each problem needs before you calculate."),
    ("What else can we find?",
     "hcf.two hcf.two hcf.venn lcm.reconstruct",
     "Look for a connection between the answers."),
    ("Independent challenge",
     "prime_factors.square_multiplier prime_factors.cube_multiplier "
     "lcm.reconstruct lcm.reconstruct",
     "Optional challenge. Use prime factors to explain your reasoning."),
    ("Where else does this appear?",
     "hcf.tiling hcf.tiling lcm.packs lcm.packs",
     "Optional challenge. Decide what each problem needs."),
    ("Adding or removing prime factors",
     "prime_factors.square_divisor prime_factors.square_divisor "
     "prime_factors.cube_divisor prime_factors.cube_multiplier",
     "Optional challenge. Look at the powers in the prime factor form."),
    ("What can the powers tell us?",
     "hcf.missing_power lcm.missing_power hcf.missing_power lcm.missing_power",
     "Optional challenge. Every unknown power is a whole number, 0 or more."),
)


def form_id(code):
    return "number." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Factors stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Factors position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]


def block(stage):
    for letter, _, first, last in BLOCKS:
        if first <= stage <= last:
            return letter
    raise ValueError("Invalid Factors stage")