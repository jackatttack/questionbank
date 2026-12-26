"""GCSE problem solving for the end of a ladder and Hard homework. No ladder keys, stages or saved sets change.

Role: gather, clean · Part of: questionbank/challenges · Pure
Each problem has one shared question, two prompts, a worked route and a
follow-up with its own solution. Only the presentation decides what to reveal.
"""
from fractions import Fraction
from math import isqrt
from typing import NamedTuple


class Problem(NamedTuple):
    ask: str
    hints: tuple
    steps: tuple
    further: str
    proof: tuple
    figure: tuple = ()


def rectangle(n):
    k = 1 + n % 5
    return Problem(
        f"An inspection robot stops at P inside rectangular hall ABCD. Its distances "
        f"from A, B and C are {5*k} m, {2*k} m and {10*k} m respectively. Find PD.",
        ("Draw a horizontal and a vertical through P. Label the four distances to the walls.",
         "Use Pythagoras four times. Which two sums contain exactly the same four squares?"),
        ("Call the horizontal gaps u and v, and the vertical gaps s and t.",
         "Each opposite pair uses all four gaps once. $P A^2 + P C^2 = P B^2 + P D^2$.",
         f"$P D^2 = {5*k}^2 + {10*k}^2 - {2*k}^2 = {121*k*k}$.",
         f"Take the positive root. PD is {11*k} m."),
        "Would the opposite-pair rule still work if P were outside the rectangle? Justify your answer.",
        ("Yes. Extend the sides and measure perpendicular distances to their lines.",
         "The four squared distances still pair each horizontal gap with each vertical gap once. "
         "Opposite corners still use all four squares."), ("rectangle",))


def wheels(n):
    a, b = ((5, 20), (4, 9), (8, 18), (3, 12), (4, 7))[n % 5]
    square = 4*a*b
    outside = max(i for i in range(1,isqrt(square)+1) if square % (i*i) == 0)
    inside = square // (outside*outside)
    d = outside if inside == 1 else f"${outside} sqrt({inside})$"
    return Problem(
        f"Two circular wheels with radii {a} cm and {b} cm stand on level ground. "
        "Their rims just touch. Find the exact distance between the two points where they meet the ground.",
        ("Join the centres. What is the length of this line?",
         "Draw a horizontal from the lower centre. What is the vertical gap between centres?"),
        (f"The centres are {a+b} cm apart. Their heights differ by {b-a} cm.",
         f"Let the horizontal distance be d. $d^2 = {a+b}^2 - {b-a}^2 = {4*a*b}$.",
         f"The contact points are directly below the centres, so the distance is {d} cm."),
        "Find a formula for the gap for any positive radii r and s.",
        ("Pythagoras gives $d^2 = (r+s)^2 - (r-s)^2$.",
         "The square terms cancel, leaving $4 r s$. Hence $d = 2 sqrt(r s)$."), ("wheels", a, b))


def pair(n):
    a, b, total, diff = ((13, 7, 12, 4), (17, 3, 9, 5), (11, 5, 15, 3), (19, 6, 14, 2))[n % 4]
    c = ((a+b)*total + (a-b)*diff)//2
    d = (a+b)*total-c
    return Problem(
        f"${a}x + {b}y = {c}$ and ${b}x + {a}y = {d}$. "
        "Find $x^2 - y^2$ without calculating x and y separately.",
        ("What happens to the coefficients if you add the equations? What if you subtract them?",
         "Factorise the expression you need."),
        (f"Add. ${a+b}(x+y) = {c+d}$, so $x+y = {total}$.",
         f"Subtract the second from the first. ${a-b}(x-y) = {c-d}$, so $x-y = {diff}$.",
         f"$x^2-y^2 = (x+y)(x-y) = {total} times {diff} = {total*diff}$."),
        "Still without finding either variable, find xy.",
        ("Subtract the two squared expressions. $(x+y)^2 - (x-y)^2 = 4 x y$.",
         f"$x y = frac({total**2} - {diff**2},4) = {(total**2-diff**2)//4}$."))


def reversal(n):
    bound = (100, 150, 200)[n % 3]
    pairs = [(v-100, 100-10000//v) for v in range(101,100+bound) if 10000 % v == 0]
    return Problem(
        f"A price rises by a positive whole percentage below {bound}%. A positive whole "
        "percentage discount then restores the original price. Find all possible pairs and prove your list is complete.",
        ("Start at £100. Call the rise x% and the discount y%.",
         "The two multipliers have product 1. What integer product follows?"),
        ("$(100+x)(100-y)=10000$. The first factor must exceed 100.",
         f"$10000 = 2^4 times 5^4$. Try $2^a times 5^b$ with a and b from 0 to 4. "
         f"Strictly between 100 and {100+bound} this gives " + ", ".join(str(x+100) for x,y in pairs) + ".",
         "Divide 10000 by each first factor to find the second. The possibilities are "
         + " or ".join(f"{x}% up then {y}% off" for x,y in pairs) + "."),
        "Can equal positive percentages ever work? Prove it.",
        ("If both percentages are p, the product becomes $10000-p^2$.",
         "It equals 10000 only when p is zero, so no positive p works."))


def prime(n):
    a = (6, 4, 8, 10, 5)[n % 5]
    p = 2*a+1
    factor = next((i for i in range(2,isqrt(p)+1) if p%i == 0), None)
    conclusion = (f"{p} = {factor} × {p//factor}, so no value works." if factor else
                  f"{p} is prime. The only answer is n = {a+1}.")
    return Problem(
        f"A square has side n units, where n is a positive integer. A smaller square "
        f"of area {a*a} is cut away. For which n is the area left a prime number?",
        ("Write the remaining area as a difference of squares.",
         "Both factors must be positive. What must the smaller one be?"),
        (f"$n^2-{a*a}=(n-{a})(n+{a})$. We need n greater than {a}.",
         f"A prime has no positive factors other than 1 and itself. Thus $n-{a}=1$.",
         f"Test n = {a+1}. The remaining area is {p}. {conclusion}"),
        "Give a test that works for any positive integer side k of the square removed.",
        ("The only possible side is $n=k+1$.",
         "The remaining area is $2k+1$. There is exactly one solution if this is prime and none otherwise."))


def tilted(n):
    a,b = ((2,3),(1,4),(3,4),(1,2))[n % 4]
    side = (a+b)*3
    fraction = Fraction(a*a+b*b,(a+b)**2)
    return Problem(
        f"Walk clockwise around a square of side {side} cm. On each edge mark a point {3*a} cm "
        "from the corner you just left. Join the four marks in order. What fraction of the square is enclosed?",
        ("Find the two shorter sides of each corner triangle.",
         "Subtract the four equal triangle areas from the whole area."),
        (f"A quarter turn maps each corner triangle to the next. Their perpendicular sides are {3*a} cm and {3*b} cm.",
         f"The four triangles cover $4 times frac(1,2) times {3*a} times {3*b} = {18*a*b}$ cm².",
         f"The middle covers {side**2-18*a*b} cm² out of {side**2} cm². The fraction is ${fraction}$."),
        "Move all four marks the same distance along their edges. Prove the smallest possible fraction is one half.",
        ("Let the outer side be 1 and the distance along each edge be x.",
         "Area left = $1-2x(1-x) = 2(x-frac(1,2))^2 + frac(1,2)$.",
         "A squared number cannot be negative. The minimum occurs at the midpoints."), ("tilted",a,b))


def chord(n):
    a,b,r = ((6,8,10),(5,12,13),(8,15,17),(9,12,15))[n%4]
    return Problem(
        f"Two circular pools of light have radius {r} m. Their centres are {2*a} m apart. "
        "How far apart are the two points where the boundaries cross?",
        ("Join the centres and join the crossing points.",
         "Why does each of those lines bisect the other at right angles?"),
        ("Both crossing points are equidistant from the centres. Both centres are equidistant "
         "from the crossing points. Each joining line is the perpendicular bisector of the other.",
         f"Half the chord has length $sqrt({r}^2 - {a}^2) = {b}$ m.",
         f"The full chord is {2*b} m."),
        f"The radius stays fixed but the common chord is now {2*a} m long. Find the new distance between centres.",
        (f"Half the new chord is {a} m. The two legs of the original right triangle exchange roles.",
         f"The new separation is {2*b} m."), ("chord",a,b,r))


def triangle(n):
    a,b,c = ((5,12,13),(8,15,17),(7,24,25),(9,12,15))[n%4]
    return Problem(
        f"A right-angled triangle has perimeter {a+b+c} cm. The sum of the squares of its "
        f"three side lengths is {2*c*c} cm². Find its area without finding both shorter sides.",
        ("How is the sum of all three squares related to the hypotenuse squared?",
         "Call the shorter sides a and b. Compare the square of their sum with the sum of their squares."),
        (f"By Pythagoras the sum is twice the hypotenuse squared. Hence $c = sqrt({c*c}) = {c}$.",
         f"$a+b={a+b}$ and $a^2+b^2={c*c}$.",
         f"$2a b = (a+b)^2 - (a^2+b^2) = {(a+b)**2} - {c*c} = {2*a*b}$.",
         f"The area is half of $a b$, so divide this last value by 4. Area = {a*b//2} cm²."),
        "Find the difference between the two shorter lengths without solving a quadratic.",
        (f"$(a-b)^2 = (a+b)^2 - 4a b = {(a+b)**2} - {4*a*b} = {(a-b)**2}$.",
         f"The positive difference is {b-a} cm."), ("triangle",a,b))


def means(n):
    a,b,c = ((11,15,19),(7,11,18),(13,18,20),(12,16,17))[n%4]
    s = a+b+c
    return Problem(
        f"Three runners compare their times in minutes. The mean for A and B is {a}, "
        f"for B and C it is {b}, and for C and A it is {c}. Find the mean for all three. Give an exact answer.",
        ("Turn each mean into a total for two runners.",
         "How often have you counted each runner?"),
        (f"The pair totals are {2*a}, {2*b} and {2*c}. They add to {2*s}.",
         f"Each runner appears twice. The three times add to {s} minutes.",
         f"Divide by 3. The mean is ${Fraction(s,3)}$ minutes."),
        "Which runner was quickest? Find all three times.",
        (f"Subtract each opposite pair from the total. A took {s-2*b}, B took {s-2*c} and C took {s-2*a} minutes.",
         "B has the shortest time."))


def arrivals(n):
    k = 4+n%7
    return Problem(
        f"At a workshop the ratio of adults to children is 2 : 7. Another {3*k} adults "
        "arrive. Nobody leaves and the ratio becomes 5 : 7. How many people were there originally?",
        ("Which group stayed the same?", "What do the three extra ratio parts represent?"),
        (f"The seven parts for children do not change. Three parts represent {3*k} adults.",
         f"One part is {k}. There were 9 parts altogether.",
         f"The original total was {9*k} people."),
        "Can the original ratio be restored by adding children alone? If so, how many?",
        (f"There are now {5*k} adults. They must represent two new parts.",
         f"The extra children needed would be $frac(7 times {5*k},2) - {7*k} = {Fraction(21*k,2)}$.",
         "So this is impossible with whole children." if k%2 else f"Exactly {21*k//2} children must arrive."))


def tanks(n):
    p = (46,53,67,72,29)[n%5]
    full,part = divmod(p,20)
    return Problem(
        f"Five identical full tanks are emptied in order. When {p}% of all the water has "
        "gone, which tank is being emptied and what fraction of that tank is still full?",
        ("What percentage of all the water does one tank hold?",
         "Subtract the amount already taken from completely empty tanks."),
        (f"Each tank holds 20% of the original total. {full} tanks account for {20*full}%.",
         f"Another {part}% of the original total came out of tank {full+1}.",
         f"Tank {full+1} has $frac({20-part},20) = {Fraction(20-part,20)}$ of its water left."),
        "What percentage of the original total must have gone when the next tank is half full?",
        (f"At that point {full+1} tanks are empty and half of the next has gone.",
         f"The percentage is {20*(full+1)}% + 10% = {20*(full+1)+10}%."))


def dice(n):
    a,b = ((6,3),(4,5),(2,6),(5,2))[n%4]
    return Problem(
        f"Two fair six-sided dice, one red and one blue, are rolled independently. You learn "
        f"that at least one shows {a}. What is the probability that the total is {a+b}?",
        (f"List the outcomes with red showing {a}, then those with blue showing {a}.",
         "Which outcome appears in both lists?"),
        (f"Six outcomes in each list, but ({a}, {a}) appears twice. There are 11 equally likely possibilities.",
         f"Only ({a}, {b}) and ({b}, {a}) work. The probability is $2/11$."),
        f"Suppose you are told instead that the red die shows {a}. How does your answer change?",
        (f"The blue die can show any of six values. Only {b} works.",
         "The probability is now $1/6$. This is different information."))


def mixture(n):
    a,b,u,v = ((30,80,3,2),(15,75,2,3),(20,65,1,2),(25,85,3,1))[n%4]
    mean = (a*u+b*v)//(u+v)
    return Problem(
        f"Drink A is {a}% juice and drink B is {b}% juice. Mix them in the volume ratio "
        f"A : B = {u} : {v}. What percentage of the mixture is juice?",
        ("Imagine one part is 100 ml.", "Work out how much pure juice each drink contributes."),
        (f"Use {100*u} ml of A and {100*v} ml of B. These contribute {a*u} ml and {b*v} ml of juice.",
         f"That is {a*u+b*v} ml of juice in {100*(u+v)} ml. The mixture is {mean}% juice."),
        f"Starting with 1 litre of this mixture, how much water must you add to reduce it to {mean/2:g}% juice?",
        ("The volume of pure juice stays fixed. To halve its percentage, double the total volume.",
         "Add 1 litre of water."))


def growing(n):
    a,k = ((7,6),(5,4),(8,7),(9,5))[n%4]
    b = a+2*k
    side = a+3*k
    return Problem(
        f"A rectangle begins {a} cm wide and {b} cm tall. Each step adds 3 cm to its width "
        "and 1 cm to its height. After how many steps is it square?",
        ("What is the starting difference?", "How much does that difference shrink each step?"),
        (f"After n steps the dimensions are ${a}+3n$ and ${b}+n$.",
         f"Equate them. $2n={2*k}$, so the shape becomes a square after {k} steps."),
        "Compare the areas one step before and one step after the square. How much larger is the second?",
        (f"The square has side {side} cm. Compare ${side+3} times {side+1}$ with ${side-3} times {side-1}$.",
         f"The difference is {8*side} cm²."))


def divisors(n):
    p,q = ((2,3),(2,5),(3,5),(2,7))[n%4]
    return Problem(
        f"A positive integer has exactly 12 positive factors. Both {p*p*q} and {p*q*q} divide it. "
        "Find every possible integer. Explain why no others work.",
        ("Write the two given divisors as products of primes.",
         "If the exponents are a and b, how many choices are there for the exponents in a divisor?"),
        (f"The integer must contain at least ${p}^2 times {q}^2$. This already gives 3 × 3 = 9 factors.",
         "A third prime would at least double that count. So there are just two primes.",
         "Each exponent gives one more choice than its value, including zero. The only product of two counts "
         "at least 3 giving 12 is 3 × 4, in either order.",
         f"The exponents are 2 and 3. The answers are {p**3*q**2} and {p**2*q**3}."),
        "Can a number with the same two divisibility conditions have exactly 15 factors?",
        (f"Yes. The counts can be 3 and 5. The exponents are 2 and 4.",
         f"The two possibilities are {p**4*q**2} and {p**2*q**4}."))


def angles(n):
    a, d = ((3, 2), (7, 2), (1, 1), (6, 1))[n % 4]
    parts = [a + i*d for i in range(4)]
    ratio = " : ".join(map(str, parts))
    unit = 360 // sum(parts)
    sizes = ", ".join(f"{unit*x}°" for x in parts)
    return Problem(
        f"The interior angles of convex quadrilateral ABCD, in order from A, "
        f"are in the ratio {ratio}. Which sides must be parallel? Prove your answer.",
        ("How many degrees does one part represent?", "Which adjacent angles add to 180°?"),
        (f"Divide 360° into {sum(parts)} parts. One part is {unit}°.",
         f"The angles at A, B, C and D are {sizes}, respectively.",
         "B and C add to 180°. By the converse of the co-interior angle rule, "
         "AB is parallel to CD. A and B do not add to 180°, so AD and BC are not parallel."),
        "If the angles form any arithmetic sequence in order, must AB still be parallel to CD?",
        ("Yes. A to B is the same change as C to D. So A + D = B + C.",
         "The two equal sums make 360°, so B + C = 180° and the same argument works."))


def digits(n):
    exponent = 2026 + n % 4
    groups, left = divmod(exponent, 4)
    ending = ("01", "07", "49", "43")[left]
    return Problem(
        f"Only the last two digits of $7^({exponent})$ fit on a display. "
        "What does it show? Explain without calculating the whole power.",
        ("Start with 1 and multiply by 7 repeatedly.", "When does the display return to 01?"),
        ("Starting at $7^0$, the display reads 01, 07, 49, 43, 01.",
         "Multiplying a whole hundred by 7 gives another whole hundred. "
         "So only the displayed digits affect the next display.",
         f"${exponent} = 4 times {groups} + {left}$. After complete cycles, "
         f"take {left} more steps. The display reads {ending}."),
        "Find a two-digit number whose square ends in 49. Explain your choice.",
        ("Try 93, which is 7 below 100.",
         "$(100 - 7)^2 = 100^2 - 14 times 100 + 49$. Only 49 affects the display."))


def remainder(n):
    r = (7, 5, 8, 9)[n % 4]
    total = (120, 84, 144, 180)[n % 4]

    def possible(amount):
        return ", ".join(str(d) for d in range(r+1, amount+1) if amount % d == 0)

    return Problem(
        f"A teacher packs {total+r} counters into full bags of equal size. "
        f"There are {r} left, too few to fill another bag. Find every possible bag capacity.",
        ("How many counters are in full bags?", "Could the leftovers fill a smaller bag?"),
        (f"The full bags contain {total+r} − {r} = {total} counters.",
         f"The capacity must divide {total} and exceed {r}. Otherwise another bag could be filled.",
         f"List factor pairs and keep each qualifying entry. The capacities are {possible(total)}."),
        f"The same bags leave {r} over from {total+total//2+r} counters too. Which capacities still work?",
        (f"The extra {total//2} counters must fill whole bags, with no change to the leftovers.",
         f"Every factor of {total//2} also divides {total}. Keep those above {r}.",
         f"The remaining capacities are {possible(total//2)}."))


def frame(n):
    a, b = ((13, 9), (10, 8), (11, 7), (14, 10))[n % 4]
    square = a*a + b*b
    factor = max(i for i in range(1, isqrt(square)+1) if square % (i*i) == 0)
    root = (str(factor) if factor > 1 else "") + f"sqrt({square//(factor*factor)})"
    return Problem(
        f"A framed print measures {2*a} cm by {2*b} cm including its border. "
        "The border has uniform width and covers exactly half the total area. Find its exact width.",
        ("Subtract the width twice from each dimension.", "Which widths leave a visible print?"),
        (f"Let the width be $x$ cm. The visible rectangle has area ${2*a*b}$ cm².",
         f"$({2*a} - 2x)({2*b} - 2x) = {2*a*b}$, so $2x^2 - {2*(a+b)}x + {a*b} = 0$.",
         f"The quadratic formula gives $x = ({a+b} plus.minus sqrt({square}))/2$.",
         f"The larger root exceeds {b} and leaves no print. The width is $({a+b} - {root})/2$ cm."),
        "If both outside dimensions increase by 50%, how must the width change to keep the same area fraction?",
        ("Enlarge the whole design by scale factor 1.5. Both areas multiply by the same factor, 2.25.",
         "The width increases by 50%. Any wider border would cover more than half, any narrower one less."))


def unfair_coin(n):
    a, b = ((1, 4), (1, 3), (2, 5), (1, 6))[n % 4]
    target = Fraction(2*a*(b-a), b*b)
    return Problem(
        f"A biased coin is tossed twice independently. The probability of exactly one head is "
        f"{target}. Find both possible values of the probability of heads on one toss.",
        ("Which two histories contain exactly one head?",
         "Express the chance of a tail in terms of the chance of a head."),
        ("Let $p$ be the probability of heads. HT and TH each have probability $p(1-p)$.",
         f"So $2p(1-p) = {target}$. Multiply by ${b*b}/2$ and rearrange.",
         f"$({b}p - {a})({b}p - {b-a}) = 0$.",
         f"The answers are {a}/{b} and {b-a}/{b}. Swapping heads and tails preserves the chance of one of each."),
        "Can exactly one head ever have probability greater than one half? Prove your answer.",
        ("Complete the square: $2p(1-p) = 1/2 - 2(p-1/2)^2$.",
         "A square cannot be negative. The maximum is one half, attained by a fair coin."))


# Titles stay neutral so the independent version does not reveal the method.
TOPICS = {
    "unfair": ("Two tosses", unfair_coin, ("probability.trees",)),
    "angles": ("Four corners", angles, ("angles.parallel", "angles.polygons")),
    "digits": ("The two-digit display", digits, ("indices.full",)),
    "remainder": ("The last bag", remainder, ("number.mixed",)),
    "frame": ("The print border", frame, ("quadratics.formula", "quadratics.solving")),
    "rectangle": ("The inspection robot", rectangle, ("pythagoras.full",)),
    "wheels": ("Two wheels", wheels, ("pythagoras.full", "surds.full", "circle.tangents")),
    "pair": ("Two equations, one target", pair, ("simultaneous.linear", "factorising.full")),
    "reversal": ("Back to the original price", reversal, ("percentages.full", "factors.full")),
    "prime": ("A square cut away", prime, ("factors.full", "factorising.full", "quadratics.factorising")),
    "tilted": ("The tilted square", tilted, ("pythagoras.full", "quadratics.square", "transformation.turn")),
    "chord": ("Pools of light", chord, ("circle.theorems", "circle.connected", "pythagoras.full")),
    "triangle": ("The missing lengths", triangle, ("pythagoras.full", "expanding.full", "quadratics.connected")),
    "means": ("Three runners", means, ("averages.full", "simultaneous.linear")),
    "arrivals": ("Late arrivals", arrivals, ("ratio.problems", "ratio.sharing")),
    "tanks": ("Five tanks", tanks, ("fractions.problems", "percentages.full")),
    "dice": ("A glimpse of the dice", dice, ("probability.foundations",)),
    "mixture": ("Two drinks", mixture, ("ratio.problems", "percentages.full")),
    "growing": ("The growing rectangle", growing, ("sequences.full", "linear.full")),
    "divisors": ("Exactly twelve", divisors, ("factors.full",)),
}


def choices(key):
    return [(code, title) for code, (title, _, keys) in TOPICS.items() if key in keys]


def ending(key, seed):
    """All the closing problems in display order, using Set A as variant zero."""
    return [(title, TOPICS[code][1](seed)) for code, title in choices(key)]


def homework(key, level, number):
    """Rotate problems first, then vary the numbers on each complete cycle."""
    options = choices(key) if level == "hard" else []
    if not options:
        return None
    variant, index = divmod(number - 1, len(options))
    code, title = options[index]
    return title, TOPICS[code][1](variant)
