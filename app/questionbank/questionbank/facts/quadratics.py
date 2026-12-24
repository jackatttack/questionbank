"""Facts cards for the Quadratics ladders.

Role: content · Part of: questionbank/facts · Pure
"""

from .cards import big, card, fact, group


FACTORISING = card(
    "quadratics.factorising",
    big("Multiply to one, add to the other",
        "x^2 + b x + c = (x + p)(x + q)",
        "p and q {multiply} to give c and {add} to give b.",
        "$x^2 + 5 x + 6 = {(x + 2)(x + 3)}$", picture="double_brackets",
        check="(x+p)*(x+q) ~ x**2+(p+q)*x+p*q; x**2+5*x+6 ~ (x+2)*(x+3)"),
    group("Read the signs",
          fact("Both plus", "x^2 + 7 x + 10 = {(x + 2)(x + 5)}",
               "c positive, b positive: {both plus}.",
               check="x**2+7*x+10 ~ (x+2)*(x+5)"),
          fact("Both minus", "x^2 - 7 x + 10 = {(x - 2)(x - 5)}",
               "c positive, b negative: {both minus}.",
               check="x**2-7*x+10 ~ (x-2)*(x-5)"),
          fact("One of each", "x^2 - 3 x - 10 = {(x + 2)(x - 5)}",
               "c negative: {different} signs. The bigger number takes b's "
               "sign.", check="x**2-3*x-10 ~ (x+2)*(x-5)")),
    group("Look for these first",
          fact("Common factor", "x^2 + 6 x = {x(x + 6)}",
               "No number at the end: take out {x}.",
               check="x**2+6*x ~ x*(x+6)"),
          fact("Two squares", "x^2 - 25 = {(x + 5)(x - 5)}",
               "No middle term, and a {minus}.",
               check="x**2-25 ~ (x+5)*(x-5)"),
          fact("Perfect square", "x^2 + 6 x + 9 = {(x + 3)^2}",
               "The two numbers are {the same}.",
               check="x**2+6*x+9 ~ (x+3)**2")),
    group("A number in front",
          fact("Outside and inside", "2 x^2 + 7 x + 3 = {(2 x + 1)(x + 3)}",
               "Try pairs until the two {cross-products} add to the middle "
               "term.", "$2 x times 3 + 1 times x = {7 x}$", higher=True,
               check="2*x**2+7*x+3 ~ (2*x+1)*(x+3); 2*x*3+x ~ 7*x")))


SOLVING = card(
    "quadratics.solving",
    big("If a product is zero", "a b = 0 => {a = 0 \"or\" b = 0}",
        "One of the factors {must be zero}. That gives two solutions.",
        "$x = {3}$ or $x = {8}$", picture="zero_product",
        check="(3-3)*(3-8) ~ 0; (8-3)*(8-8) ~ 0"),
    group("The method",
          fact("Make one side zero", "{x^2 + 2 x - 15} = 0",
               "The rule only works for {zero}.", "from $x^2 + 2 x = 15$"),
          fact("Factorise", "{(x + 5)(x - 3)} = 0",
               "Then set each bracket equal to {0}.",
               check="x**2+2*x-15 ~ (x+5)*(x-3)"),
          fact("Solve both", "x = {-5} quad x = {3}",
               "The {signs change}. Check both in the equation.",
               check="(-5)**2+2*(-5) ~ 15; 3**2+2*3 ~ 15")),
    group("Watch out",
          fact("Square roots", "x^2 = 49 => x = {plus.minus 7}",
               "A square root gives {two} answers.",
               check="7**2 ~ 49; (-7)**2 ~ 49"),
          fact("Never divide by x", "x^2 = 9 x => x = {0} \"or\" {9}",
               "Dividing by x {loses} the solution x = 0.",
               check="0**2 ~ 9*0; 9**2 ~ 9*9"),
          fact("Repeated", "(x - 4)^2 = 0 => x = {4}",
               "Equal brackets give {one} solution.", check="(4-4)**2 ~ 0")))


GRAPHS = card(
    "quadratics.graphs",
    big("Everything is symmetrical", "y = x^2 - 4 x + 3",
        "The turning point is {halfway} between the roots.",
        "roots {1} and {3}, turning point ${(2, -1)}$",
        picture="graph_main",
        check="1-4+3 ~ 0; 3**2-4*3+3 ~ 0; 2**2-4*2+3 ~ -1"),
    group("Reading the graph",
          fact("Roots", "y = {0}", "Where the curve crosses the {x-axis}."),
          fact("y-intercept", "x = {0} => y = {c}",
               "The {number on its own} in the equation."),
          fact("Turning point", "x = {(p + q)/2}",
               "The {mean} of the roots p and q. Then find y.",
               check="(1+3)/2 ~ 2")),
    group("Shape and number of roots",
          fact("Opens up", 'y = x^2 "..."', "x² positive: the turning point is a "
               "{minimum}.", picture="graph_up"),
          fact("Opens down", 'y = -x^2 "..."', "x² negative: it is a {maximum}.",
               picture="graph_down"),
          fact("No roots", "y > 0", "It {never meets} the x-axis.",
               picture="graph_none")),
    group("Solving from a graph",
          fact("Read across, then down", 'x^2 - 4 x + 3 = 3 => x = {0} "or" {4}',
               "Draw the line {y = the number} and read off {both} x values.",
               check="4**2-4*4+3 ~ 3")))


FORMULA = card(
    "quadratics.formula",
    big("The quadratic formula",
        "x = ({-b plus.minus sqrt(b^2 - 4 a c)})/({2 a})",
        "It solves {any} quadratic once one side is {zero}.",
        panel="a x^2 + b x + c = 0",
        check="a*((-b+sqrt(b*b+4*a*c))/(2*a))**2"
              "+b*((-b+sqrt(b*b+4*a*c))/(2*a))-c ~ 0"),
    group("Using it",
          fact("Read a, b and c", "2 x^2 - 5 x - 1 = 0",
               "a = {2}, b = {−5}, c = {−1}. Keep the {signs}."),
          fact("Use brackets", "(-5)^2 = {25}",
               "Put negative numbers in {brackets}. b² is never negative.",
               check="(-5)**2 ~ 25"),
          fact("Two answers", "plus.minus",
               "Work it out {twice}: once with + and once with −.")),
    group("What is inside the root?",
          fact("Positive", "b^2 - 4 a c > 0", "{Two} solutions."),
          fact("Zero", "b^2 - 4 a c = 0", "{One} repeated solution."),
          fact("Negative", "b^2 - 4 a c < 0", "{No} real solutions.")))


SQUARE = card(
    "quadratics.square",
    big("Halve it, square it, adjust",
        "x^2 + 6 x + 2 = (x + {3})^2 - {7}",
        "{Halve} the number with x. Take away its {square}, then tidy up.",
        "$(x + 3)^2 - 9 + 2$", picture="missing_corner",
        check="x**2+6*x+2 ~ (x+3)**2-7; (x+3)**2-9+2 ~ x**2+6*x+2"),
    group("What it tells you",
          fact("Turning point", "y = (x + 3)^2 - 7 => {(-3, -7)}",
               "The x value {changes sign}. The y value does not.",
               check="(-3+3)**2-7 ~ -7"),
          fact("Smallest value", "(x + 3)^2 >= {0}",
               "A square is never {negative}, so the minimum is {−7}."),
          fact("Maximum", "5 - (x - 1)^2",
               "Taking a square away gives a {maximum}: here it is {5}.",
               check="5-(1-1)**2 ~ 5")),
    group("Going further",
          fact("Solve", "(x + 3)^2 = 7 => x = {-3 plus.minus sqrt(7)}",
               "Take the root of both sides. Remember {±}.",
               check="(-3+sqrt(7)+3)**2 ~ 7"),
          fact("A number in front", "2 x^2 + 12 x + 5 = 2(x + 3)^2 - {13}",
               "Take out the {multiplier} first. It multiplies the adjustment "
               "too.", "$2[(x + 3)^2 - 9] + 5$",
               check="2*x**2+12*x+5 ~ 2*(x+3)**2-13; "
                     "2*((x+3)**2-9)+5 ~ 2*x**2+12*x+5")))


CONNECTED = card(
    "quadratics.connected",
    big("One quadratic, three forms", "x^2 - 6 x + 5",
        "Each form shows {something different} about the same graph.",
        picture="graph_forms",
        check="x**2-6*x+5 ~ (x-1)*(x-5); x**2-6*x+5 ~ (x-3)**2-4"),
    group("What each form shows",
          fact("Expanded", "x^2 - 6 x + 5", "Shows the {y-intercept}: {5}."),
          fact("Factorised", "(x - 1)(x - 5)", "Shows the {roots}: {1 and 5}."),
          fact("Completed square", "(x - 3)^2 - 4",
               "Shows the {turning point}: {(3, −4)}.")),
    group("Which method?",
          fact("Factorise", "x^2 - 6 x + 5 = 0",
               "First choice, when it has {whole number} roots."),
          fact("Formula", "x^2 - 6 x + 4 = 0",
               "When it {does not factorise}, or asks for {decimals}."),
          fact("Complete the square", "x^2 - 6 x + 4 = 0",
               "For the {turning point}, or an exact answer.")),
    group("Where graphs meet",
          fact("Line and curve", "x^2 = x + 2 => x = {2} \" or \" {-1}",
               "Make the two rules {equal}.",
               check="2**2 ~ 2+2; (-1)**2 ~ -1+2"),
          fact("Line and circle", "x^2 + y^2 = {r^2}",
               "{Substitute} the line into the circle's equation."),
          fact("How many times?", "b^2 - 4 a c",
               "Positive: {two}. Zero: {one}, a tangent. Negative: {none}.")))


CARDS = (FACTORISING, SOLVING, GRAPHS, FORMULA, SQUARE, CONNECTED)