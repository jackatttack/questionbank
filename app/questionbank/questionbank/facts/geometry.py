"""Facts cards for angles, shape, transformations and vectors.

Role: content · Part of: questionbank/facts · Pure

What each part of a card means: cards.py. How to write one:
docs/FACTS_CARDS.txt. For an angle rule, the sentence is the reason to write
in an exam.
"""

from .cards import (
    card, fact, group, idea, mistake, mistakes, reading, row, rules, step,
    steps, table)


# ---- Angles ----------------------------------------------------------

ON_A_LINE = fact(
    "On a straight line", "a + b = {180 degree}",
    "Angles on a straight line {add up to 180°}.", picture="on_a_line")
AT_A_POINT = fact(
    "Around a point", "a + b + c = {360 degree}",
    "Angles around a point {add up to 360°}.", picture="around_a_point")
OPPOSITE = fact(
    "Vertically opposite", "a = {b}",
    "Vertically opposite angles are {equal}.", picture="opposite_angles")
CORRESPONDING = fact(
    "Corresponding", "x = {y}", "Corresponding angles are {equal}.",
    picture="corresponding")
ALTERNATE = fact(
    "Alternate", "x = {y}", "Alternate angles are {equal}.",
    picture="alternate")
CO_INTERIOR = fact(
    "Co-interior", "x + y = {180 degree}",
    "Co-interior angles {add up to 180°}.", picture="co_interior")
IN_A_TRIANGLE = fact(
    "Triangle", "a + b + c = {180 degree}",
    "Angles in a triangle {add up to 180°}.", picture="triangle_line")
ISOSCELES = fact(
    "Isosceles", "b = {c}",
    "Base angles of an isosceles triangle are {equal}.", picture="isosceles")
EXTERIOR = fact(
    "Exterior angle", "d = {a + b}",
    "An exterior angle equals the {two opposite interior angles} added "
    "together.", picture="triangle_exterior")


ANGLES = card(
    "angles.foundations",
    rules("Three rules to know", ON_A_LINE, AT_A_POINT, OPPOSITE),
    group("Names by size",
          fact("Acute", "x < {90 degree}", "Less than a {quarter turn}.",
               picture="acute_angle"),
          fact("Right angle", "x = {90 degree}", "A {quarter} turn.",
               picture="right_angle"),
          fact("Obtuse", "{90 degree} < x < {180 degree}",
               "Less than a {half turn}.", picture="obtuse_angle"),
          fact("Reflex", "x > {180 degree}", "More than a {half turn}.",
               picture="reflex_angle")),
    group("Naming and measuring",
          fact("Three letters", "angle A B C",
               "The angle is at the {middle} letter, B."),
          fact("Protractor", "0 degree -> x",
               "Start from the {0} that is on the first arm."),
          fact("Long arms", '"same turn, same size"',
               "Longer arms {do not} make a bigger angle.")),
    steps("Angles as algebra: $2 x$ and $3 x + 30 degree$ on a straight line",
          step("2 x + 3 x + 30 = {180}", "Write the {rule} as an equation."),
          step("5 x = {150} => x = {30 degree}", "Solve it.",
               check="2*30+3*30+30 ~ 180; 180-30 ~ 150"),
          step("2 x = {60 degree}, quad 3 x + 30 degree = {120 degree}",
               "{Put x back} if the question asks for the angles.",
               check="60+120 ~ 180")))


PARALLEL = card(
    "angles.parallel",
    idea("Only two sizes of angle", "a + b = {180 degree}",
         "Every angle a is {equal} and every angle b is {equal}. An a and a "
         "b make a {straight line}.", picture="two_families"),
    group("The reasons to write", CORRESPONDING, ALTERNATE, CO_INTERIOR),
    table("Telling them apart",
          ("", "Side of the crossing line", "Between the parallel lines?"),
          row("Corresponding", "the {same} side",
              "one inside, one outside: {matching} corners"),
          row("Alternate", "{opposite} sides", "{both} inside"),
          row("Co-interior", "the {same} side", "{both} inside")),
    group("Using them",
          fact("Equal angles", "3 x + 10 = x + 50 => x = {20}",
               "Corresponding or alternate: put them {equal}.",
               check="3*20+10 ~ 20+50"),
          fact("Co-interior angles", "2 x + 3 x = {180} => x = {36}",
               "Add them to make {180}.", check="5*36 ~ 180"),
          fact("Proving lines are parallel", 'x = y => {"parallel"}',
               "Show that corresponding or alternate angles {are equal}, or "
               "co-interior angles {add up to 180°}.")))


TRIANGLES = card(
    "angles.triangles",
    idea("The three corners make a line", "a + b + c = {180 degree}",
         "Angles in a triangle {add up to 180°}. A line through the top shows "
         "why: b and c are {alternate} angles.", picture="apex_line"),
    group("Triangles", ISOSCELES,
          fact("Equilateral", "a = {60 degree}",
               "All three angles are {equal}.", picture="equilateral",
               check="180/3 ~ 60"),
          fact("Right-angled", "a + b = {90 degree}",
               "The other two angles {add up to 90°}.",
               picture="right_corners", check="180-90 ~ 90"),
          EXTERIOR._replace(say="It equals the {two opposite interior angles} "
                            "added together.")),
    group("Quadrilaterals",
          fact("Any quadrilateral", "a + b + c + d = {360 degree}",
               "It splits into {two triangles}.", picture="quadrilateral",
               check="2*180 ~ 360"),
          fact("Parallelogram", "a = {c}",
               "Opposite angles are {equal}. Neighbours add up to {180°}.",
               picture="parallelogram"),
          fact("Kite", "b = {d}", "{One pair} of opposite angles is equal.",
               picture="kite")),
    group("Isosceles triangles, both ways",
          fact("You know the top angle", "(180 - 40)/2 = {70 degree}",
               "Take it from 180°, then {halve}.",
               check="(180-40)/2 ~ 70"),
          fact("You know a base angle", "180 - 2 times 40 = {100 degree}",
               "{Double} it, then take it from 180°.",
               check="180-2*40 ~ 100")))


POLYGONS = card(
    "angles.polygons",
    idea("Count the triangles", '"interior sum" = {(n - 2)} times 180 degree',
         "From one corner, n sides split into {n − 2} triangles.",
         "hexagon: $4 times 180 degree = {720 degree}$",
         picture="polygon_fan", check="(6-2)*180 ~ 720"),
    group("Any polygon",
          fact("Exterior angles", '"exterior sum" = {360 degree}',
               "Walking all the way round is {one full turn}.",
               picture="polygon_walk"),
          fact("At one corner", "i + e = {180 degree}",
               "They make a {straight line}.", picture="polygon_corner"),
          fact("Fitting together", '3 times 120 degree = {360 degree}',
               "No gaps if the angles at a point add up to {360°}.",
               picture="three_hexagons", check="3*120 ~ 360")),
    group("Regular polygons: go through the exterior angle",
          fact("Each angle", "e = {(360 degree)/n}, quad i = {180 degree - e}",
               "In a regular polygon every exterior angle is {equal}."),
          fact("Number of sides", "n = {(360 degree)/e}",
               "Given i, find {e} first.",
               "interior 150°: $360/30 = {12}$ sides",
               check="360/(180-150) ~ 12")),
    table("Regular polygons worth knowing",
          ("Sides", "3", "4", "5", "6", "8", "10"),
          row("Exterior", "120°", "90°", "{72°}", "{60°}", "{45°}", "{36°}",
              check="360/3 ~ 120; 360/5 ~ 72; 360/6 ~ 60; 360/8 ~ 45; "
                    "360/10 ~ 36"),
          row("Interior", "60°", "90°", "{108°}", "{120°}", "{135°}",
              "{144°}", check="180-72 ~ 108; 180-45 ~ 135; 180-36 ~ 144"),
          row("Interior sum", "180°", "360°", "{540°}", "{720°}", "{1080°}",
              "{1440°}", check="3*180 ~ 540; 6*180 ~ 1080; 8*180 ~ 1440")))


CONNECTED = card(
    "angles.connected",
    rules("The reasons, in one place", ON_A_LINE, OPPOSITE, IN_A_TRIANGLE,
          ISOSCELES, EXTERIOR,
          fact("Parallel lines", "x = {y}",
               "Alternate angles are {equal}. Look for the other two as well.",
               picture="alternate")),
    group("Shapes that hide a fact",
          fact("Regular polygon", "e = {(360 degree)/n}",
               "Start with the {exterior} angle.", picture="polygon_corner"),
          fact("Parallelogram", "a = {c}",
               "Two pairs of {parallel} sides.", picture="parallelogram"),
          fact("Kite", "b = {d}", "Two {isosceles} triangles.",
               picture="kite")),
    table("Finding a route",
          ("If you are stuck", "Try this"),
          row("Nothing seems to connect",
              "mark {every angle} you can find, even if not asked for"),
          row("Marks on two sides", "look for an {isosceles} triangle"),
          row("“Give reasons”", "one {reason} beside every angle")))


BEARINGS = card(
    "bearings.full",
    rules("Three rules",
          fact("1. From north", "",
               "Draw a {north} line at the place you are {leaving}.",
               picture="from_north"),
          fact("2. Clockwise", "",
               "Turn {clockwise}, even when it is a long way round.",
               picture="large_bearing"),
          fact("3. Three figures", "",
               "Below 100°, put {0} in front: 65° is {065°}.",
               picture="small_bearing")),
    group("Finding your way back",
          fact("Reverse bearing", '070 degree + 180 degree = {250 degree}',
               "Below 180°, {add} 180°. Otherwise {subtract} it.",
               picture="bearing_back", check="70+180 ~ 250"),
          fact("Why it works", "x + y = {180 degree}",
               "North lines are {parallel}, so x and y are {co-interior}.",
               picture="bearing_norths")),
    table("Directions as bearings",
          ("N", "NE", "E", "SE", "S", "SW", "W", "NW"),
          row("{000°}", "{045°}", "{090°}", "{135°}", "{180°}", "{225°}",
              "{270°}", "{315°}", check="3*45 ~ 135; 5*45 ~ 225")),
    group("Reading a question",
          fact("“B from A”", 'A -> B',
               "Stand at the place after {from}. The north line goes there."),
          fact("Scale drawing", '1 "cm" : 5 "km"',
               "7 cm on paper is {35 km}. Bearings {do not} scale.",
               check="7*5 ~ 35")))


# ---- Length ------------------------------------------------------------

PERIMETER = card(
    "perimeter.linear",
    idea("All the way round", "P = {2 a + 2 b}",
         "Add {every} side. Write in the missing ones first.",
         picture="rectangle_ab", check="a+b+a+b ~ 2*a+2*b"),
    group("Straight sides",
          fact("Missing sides", "a = {b + c}",
               "Short sides facing a long side {add up to} it.",
               picture="l_shape"),
          fact("Equal perimeters", "2(2 x + 6) = {2(x + 11)}",
               "Write both, then make an {equation}.",
               "$x = {5}$", picture="equal_perimeters",
               check="2*(2*5+6) ~ 2*(5+11)")),
    group("Curved sides",
          fact("Circumference", "C = {pi d} = {2 pi r}",
               "d is {twice} r.", picture="circle_radius",
               check="pi*(2*r) ~ 2*pi*r"),
          fact("Arc", 'L = {theta/360} times pi d',
               "A {fraction} of C.",
               picture="arc", check="90/360*pi*2*r ~ pi*r/2"),
          fact("Sector", 'P = L + {2 r}',
               "The arc and {two radii}.", picture="sector_edge"),
          fact("Semicircle", "P = pi r + {2 r}",
               "And the {straight edge}.", picture="semicircle",
               check="pi*2*r/2+2*r ~ pi*r+2*r")),
    group("Joined shapes",
          fact("Outside edges only", "P = pi r + 2 l + {2 r}",
               "Leave out any line {inside} the shape. “In terms of π” means "
               "{keep π} in the answer.", higher=True, picture="rounded_end")))


PYTHAGORAS = card(
    "pythagoras.full",
    idea("Squares on the sides", "a^2 + b^2 = {c^2}",
         "In a {right-angled} triangle, the squares on the two shorter sides "
         "add up to the square on the {hypotenuse}, opposite the right angle.",
         "$3^2 + 4^2 = {5^2}$", picture="squares_on_sides",
         check="3**2+4**2 ~ 5**2"),
    group("Which side is missing?",
          fact("The longest", "c = sqrt({a^2 + b^2})",
               "Square, {add}, square root.", "$sqrt(6^2 + 8^2) = {10}$",
               picture="right_triangle", check="sqrt(6**2+8**2) ~ 10"),
          fact("A shorter one", "a = sqrt({c^2 - b^2})",
               "Square, {subtract}, square root.",
               "$sqrt(13^2 - 12^2) = {5}$", picture="right_triangle_a",
               check="sqrt(13**2-12**2) ~ 5"),
          fact("Is it right-angled?", "7^2 + 24^2 = {25^2}",
               "It is, if the squares {match}.",
               picture="right_triangle_test", check="7**2+24**2 ~ 25**2")),
    group("Where the triangle hides",
          fact("Isosceles triangle", "h^2 + (b/2)^2 = {l^2}",
               "The height cuts the base {in half}.",
               picture="isosceles_height"),
          fact("Two points", 'd^2 = {"across"^2 + "up"^2}',
               "{Subtract} the coordinates.", picture="distance"),
          fact("Chord", "(A M)^2 + (O M)^2 = {r^2}",
               "Draw a {radius} to the end of the chord.",
               picture="half_chord", higher=True),
          fact("Cuboid", "d^2 = {a^2 + b^2 + c^2}",
               "Uses {all three} lengths.", picture="cuboid", higher=True)),
    mistakes("Watch out",
             mistake("Adding for a shorter side", "a = sqrt(13^2 + 12^2)",
                     "a = sqrt({13^2 - 12^2})",
                     check="13**2-12**2 ~ 25"),
             mistake("Adding before squaring", "3^2 + 4^2 = 7^2",
                     "3^2 + 4^2 = {9 + 16 = 25}",
                     check="3**2+4**2 !~ 7**2; 9+16 ~ 25")))


TRIGONOMETRY = card(
    "trigonometry.right",
    reading("Label the sides first", "trig_labels",
            fact("Hypotenuse", "", "Opposite the {right angle}. The longest "
                 "side."),
            fact("Opposite", "", "Across from the {marked angle}."),
            fact("Adjacent", "", "{Next to} the marked angle."),
            fact("If the angle moves", "", "Opposite and adjacent {swap}. "
                 "The hypotenuse stays.")),
    group("Which ratio? SOH CAH TOA",
          fact("SOH", 'sin theta = {"opp"/"hyp"}',
               "{Opposite} and {hypotenuse}."),
          fact("CAH", 'cos theta = {"adj"/"hyp"}',
               "{Adjacent} and {hypotenuse}."),
          fact("TOA", 'tan theta = {"opp"/"adj"}',
               "{Opposite} and {adjacent}.")),
    group("What are you finding?",
          fact("A side on top", "sin 30 degree = x/10 => x = {10 sin 30 degree}",
               "{Multiply} by the bottom.", "$x = {5}$",
               check="10*sin(30) ~ 5"),
          fact("A side underneath",
               "sin 30 degree = 4/x => x = {4/(sin 30 degree)}",
               "{Divide} by the ratio.", "$x = {8}$", check="4/sin(30) ~ 8"),
          fact("The angle", "cos theta = 1/2 => theta = {cos^(-1)(1/2)}",
               "Use the {inverse} button.", "$theta = {60 degree}$",
               check="cos(60) ~ 1/2")),
    group("Before and after",
          fact("No right angle?", 'h = {"side" times sin theta}',
               "Draw the {height} to make one.", picture="trig_height"),
          fact("Is it sensible?", '"side" < "hypotenuse"',
               "sin and cos are never more than {1}. Check the calculator is "
               "in {degrees}.", picture="right_triangle")))


# ---- Similarity ----------------------------------------------------------

SIMILARITY = card(
    "similarity.full",
    idea("What are you measuring?",
         '"length" times k quad "area" times {k^2} quad "volume" times {k^3}',
         "Double every length: each face has {4} times the area, and {8} small "
         "cubes fit inside.", picture="doubled_cube",
         check="2**2 ~ 4; 2**3 ~ 8"),
    group("Lengths",
          fact("Scale factor", 'k = {"new length" / "old length"}',
               "Divide {matching} lengths."),
          fact("Going back", '"old" = "new" {div k}',
               "Or multiply by {1/k}.", check="12*(1/(3/2)) ~ 8"),
          fact("Angles", '"angles stay" {"the same"}',
               "{Equal angles} prove triangles are similar.")),
    group("Triangles inside a picture",
          fact("One inside the other",
               '("AD")/("AB") = ("AE")/("AC") = {("DE")/("BC")}',
               "Compare with the {whole} side, not the part left over.",
               picture="triangle_in_triangle"),
          fact("Across a crossing",
               '("AO")/("DO") = ("BO")/("CO") = {("AB")/("DC")}',
               "A matches {D} and B matches {C}.",
               picture="triangles_crossing")),
    group("Areas and volumes",
          fact("From an area", "k^2 = 9 => k = {3}",
               "{Square root} an area factor to get lengths.",
               higher=True, check="3**2 ~ 9"),
          fact("From a volume", "k^3 = 8 => k = {2}",
               "{Cube root} a volume factor to get lengths.",
               higher=True, check="2**3 ~ 8"),
          fact("Mass", '"mass" times {k^3}',
               "Same {material}: mass follows volume.",
               higher=True)),
    table("Units",
          ("Length", "Area", "Volume"),
          row("1 metre = 100 cm", "1 m² = {10,000} cm²",
              "1 m³ = {1,000,000} cm³",
              check="100**2 ~ 10000; 100**3 ~ 1000000"),
          row("1 cm = 10 mm", "1 cm² = {100} mm²", "1 cm³ = {1000} mm³ and "
              "1 litre = {1000} cm³", check="10**3 ~ 1000")))


# ---- Transformations ---------------------------------------------------

MOVES = card(
    "transformation.moves",
    rules("Two ways to move a shape",
          fact("Translation", "vec(4, -3)",
               "Every corner slides {the same way}: 4 {right} and 3 {down}.",
               picture="slide_over"),
          fact("Reflection", 'x = 0',
               "Each corner goes {straight across} the mirror, the {same "
               "distance} the other side.", picture="fold_simple"),
          across=2, say="Move {one corner at a time}, then join them up."),
    group("Mirror lines",
          fact("Upright", 'x = {1}', "Crosses the {x-axis} at 1. The "
               "y-axis is {x = 0}.", picture="mirror_upright"),
          fact("Flat", 'y = {1}', "Crosses the {y-axis} at 1. The x-axis is "
               "{y = 0}.", picture="mirror_flat"),
          fact("Diagonal", 'y = {x}', "They {swap}: $(a, b) -> {(b, a)}$",
               picture="mirror_diagonal")),
    table("Describe it fully",
          ("", "What to write", "To undo it"),
          row("Translation", "“translation” and the {column vector}",
              "change {both signs}: $vec(-4, 3)$"),
          row("Reflection", "“reflection” and the {equation} of the mirror",
              "reflect in {the same line}")),
    group("Useful to know",
          fact("Finding the mirror", '"halfway from" A "to" A\'',
               "It is {halfway}, and at {right angles} to the join."),
          fact("The line y = −x", "(a, b) -> ({-b}, {-a})",
               "They swap and {both change sign}.")),
    table("What changes?",
          ("", "Lengths and angles", "Order of the corners"),
          row("Translation", "{the same}", "{the same}"),
          row("Reflection", "{the same}, so it is congruent",
              "{reversed}: clockwise becomes anticlockwise")))


TURN = card(
    "transformation.turn",
    rules("Turn the line from the centre",
          fact("90° anticlockwise", "vec(3, 1) -> vec({-1}, {3})",
               "3 right becomes {3 up}.", picture="turn_anticlockwise"),
          fact("90° clockwise", "vec(3, 1) -> vec({1}, {-3})",
               "3 right becomes {3 down}.", picture="turn_clockwise"),
          fact("180°", "vec(3, 1) -> vec({-3}, {-1})",
               "Both numbers {change sign}.", picture="turn_half"),
          say="Every corner turns through the {same angle} and stays the "
              "{same distance} from the centre."),
    group("Finding the centre",
          fact("After a half turn", '"midpoint of" A A\'',
               "Every corner joins to its image {through the centre}.",
               picture="centre_halfway"),
          fact("After any turn", 'O A = {O A\'}',
               "Two {perpendicular bisectors} cross at the centre. Check it "
               "with tracing paper.", picture="centre_bisectors")),
    table("Describe it fully: four things",
          ("The word", "Angle", "Direction", "Centre"),
          row("{rotation}", "90° or {180°}",
              "{clockwise} or anticlockwise. Not needed for {180°}",
              "its {coordinates}")),
    group("Good to know",
          fact("Another centre", '"centre" (2, 1), " corner" (5, 2)',
               "Count the vector from {the centre}: 3 right, 1 up. Turn it, "
               "then start from {the centre} again.",
               check="5-2 ~ 3; 2-1 ~ 1"),
          fact("What stays the same", '"congruent"',
               "{Lengths}, {angles} and the order of the corners.")))


SCALE = card(
    "transformation.scale",
    rules("Multiply the journey from the centre",
          fact("k = 2", "", "{Twice} as far from O. {Twice} as long.",
               picture="made_larger"),
          fact("k = ½", "", "{Half} as far. A fraction makes it {smaller}.",
               picture="made_smaller"),
          across=2, tall=88),
    steps("One corner: $A(4, 1)$, centre $O(1, -1)$, scale factor 2",
          step("arrow(O A) = vec({3}, {2})",
               "Count from {the centre}, not from (0, 0).",
               check="4-1 ~ 3; 1+1 ~ 2"),
          step("2 times vec(3, 2) = vec({6}, {4})",
               "Multiply {both} numbers."),
          step("(1, -1) -> A'({7}, {3})",
               "Start again from {the centre}.",
               check="1+6 ~ 7; -1+4 ~ 3")),
    group("Working backwards, and negative scale factors",
          fact("Find the centre", '"rays meet at" {O}',
               "Join {matching corners} and extend the lines.",
               picture="rays_back"),
          fact("k = −1", "vec(3, 2) -> vec({-3}, {-2})",
               "Through the centre to the {other side}. The same as a "
               "{180°} rotation.", picture="other_side", higher=True)),
    table("Describe it fully",
          ("The word", "Scale factor", "Centre", "To undo it"),
          row("{enlargement}",
              "new length ÷ {old length}",
              "its {coordinates}", "same centre, k becomes {1/k}")),
    table("What changes?",
          ("Angles", "Lengths", "Areas"),
          row("{stay the same}: similar",
              "{× k}", "{× k²}: 9 times as big if k = 3", check="3**2 ~ 9")))


COMBINE = card(
    "transformation.combine",
    rules("Two moves that make one",
          fact("Two parallel mirrors", '{"translation"}',
               "Every point moves {twice} the gap between the mirrors.",
               picture="two_mirrors"),
          fact("Mirrors at 90°", '{"rotation of"} {180 degree}',
               "The centre is where the mirrors {cross}.",
               picture="crossed_mirrors"),
          fact("Two translations", "vec(1, 4) + vec(5, -1) = vec({6}, {3})",
               "{Add} the vectors.", picture="two_slides",
               check="1+5 ~ 6; 4-1 ~ 3"),
          say="Use the {image} from the first step for the second. Changing "
              "the {order} can change where it finishes."),
    table("About the same centre, or in the same line",
          ("", "Together they make"),
          row("Two rotations", "a rotation: {add} the turns, with "
              "opposite directions {taken away}"),
          row("Two enlargements", "an enlargement: {multiply} the scale "
              "factors"),
          row("The same reflection twice", "{no change}")),
    table("What does each one keep?",
          ("", "Lengths", "Angles", "Order round the shape"),
          row("Translation, rotation", "{same}", "{same}", "{same}"),
          row("Reflection", "{same}", "{same}", "{reversed}"),
          row("Enlargement", "{multiplied by k}", "{same}", "{same}")),
    table("To undo two steps, undo the last one first",
          ("Step", "How to undo it"),
          row("Translation", "change {both signs} of the vector"),
          row("Reflection", "reflect in the {same line}"),
          row("Rotation", "same centre and angle, the {other way}"),
          row("Enlargement", "same centre, scale factor {1/k}")))


VECTORS = card(
    "vector.full",
    idea("Any route gives the same vector",
         "arrow(A B) = {arrow(A O)} + {arrow(O B)} = {-bold(a) + bold(b)}",
         "Travel along vectors you {know}. Going backwards along one gives a "
         "{minus} sign.",
         picture="round_the_triangle", label="Higher: finding a route"),
    group("Column vectors",
          fact("What it means", "vec(4, -2)",
               "4 {right}, then 2 {down}."),
          fact("Add", "vec(3, -2) + vec(1, 4) = vec({4}, {2})",
               "Tops together, {bottoms} together.",
               check="3+1 ~ 4; -2+4 ~ 2"),
          fact("Multiply", "2 vec(3, -2) = vec({6}, {-4})",
               "Multiply {both} numbers. It stays {parallel}.",
               check="6/3 ~ -4/-2"),
          fact("Reverse", "arrow(B A) = {-arrow(A B)}",
               "Change {both signs}.")),
    group("Points on a line",
          fact("P is halfway", "arrow(A P) = {1/2} arrow(A B)",
               "Then OP = {OA + AP}.", higher=True, picture="halfway_point"),
          fact("AP : PB = 3 : 1", "arrow(A P) = {3/4} arrow(A B)",
               "3 + 1 is {4} parts.", higher=True, picture="shared_point")),
    table("Proof: compare the vectors",
          ("To show that...", "You need"),
          row("two lines are parallel",
              "$arrow(M N) = k arrow(A B)$: one is a {multiple} of the other",
              higher=True),
          row("A, P and B are on one line",
              "$arrow(A P) = k arrow(A B)$, and they {share the point A}",
              higher=True)))


EXACT = card(
    "trigonometry.exact",
    rules("Two triangles give every value",
          fact("Half an equilateral triangle", '{1}, quad {sqrt(3)}, quad {2}',
               "Side 2, cut {in half}. Pythagoras gives the height.",
               picture="half_equilateral", check="2**2-1**2 ~ sqrt(3)**2"),
          fact("Half a square", '{1}, quad {1}, quad {sqrt(2)}',
               "Side 1, cut along the {diagonal}.",
               picture="half_square", check="1**2+1**2 ~ sqrt(2)**2"),
          across=2, say="Sketch the {triangle}, then read the value from it."),
    table("The values",
          ("", "0°", "30°", "45°", "60°", "90°"),
          row("sin", "{0}", "${1/2}$", "${1/sqrt(2)}$", "${sqrt(3)/2}$",
              "{1}",
              check="sin(0) ~ 0; sin(30) ~ 1/2; sin(45) ~ 1/sqrt(2); "
                    "sin(60) ~ sqrt(3)/2; sin(90) ~ 1"),
          row("cos", "{1}", "${sqrt(3)/2}$", "${1/sqrt(2)}$", "${1/2}$",
              "{0}",
              check="cos(0) ~ 1; cos(30) ~ sqrt(3)/2; cos(45) ~ 1/sqrt(2); "
                    "cos(60) ~ 1/2; cos(90) ~ 0"),
          row("tan", "{0}", "${1/sqrt(3)}$", "{1}", "${sqrt(3)}$",
              "{undefined}",
              check="sin(30)/cos(30) ~ 1/sqrt(3); sin(45)/cos(45) ~ 1; "
                    "sin(60)/cos(60) ~ sqrt(3)")),
    group("Reading them from the triangle",
          fact("30°", 'sin 30 degree = "opp"/"hyp" = {1/2}',
               "The side of 1 is {opposite} 30°.", check="sin(30) ~ 1/2"),
          fact("60°", 'sin 60 degree = "opp"/"hyp" = {sqrt(3)/2}',
               "The side of √3 is {opposite} 60°.",
               check="sin(60) ~ sqrt(3)/2"),
          fact("45°", "sin 45 degree = {cos 45 degree}",
               "The two short sides are {equal}.",
               check="sin(45) ~ cos(45)")),
    group("At the ends",
          fact("tan 90°",
               'tan 90 degree = (sin 90 degree)/(cos 90 degree), quad 1 div {0}',
               "It has {no value}, because you cannot {divide by 0}.")))


CARDS = (MOVES, TURN, SCALE, COMBINE, VECTORS, SIMILARITY, ANGLES, PARALLEL,
         TRIANGLES, POLYGONS, CONNECTED, BEARINGS, PERIMETER, PYTHAGORAS,
         TRIGONOMETRY, EXACT)
