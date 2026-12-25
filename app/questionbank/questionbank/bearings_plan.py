"""Bearings: teaching plan (v1 draft).

Role: plan · Part of: questionbank/bearings · Pure

Built to docs/BEARINGS_TEACHING_PLAN.txt (28 stages authored 18 Dec;
gallery approved 10/10). Stages are added block by block: Block A,
stages 1-9, is here. Later blocks append rows; never reorder them.
"""

TOPIC = "Bearings"
KEY = "bearings.full"
VERSION = 1

# (title, form codes, instruction printed under the stage title)
STAGES = (
    ("Where are we going?",
     "bearings.displacement bearings.displacement bearings.displacement "
     "bearings.error",
     "Each square on the grid is 1 km. North is up the page."),
    ("Taking the direct route",
     "bearings.direct_route bearings.direct_route bearings.direct_distance "
     "bearings.information",
     "The grid shows the east and north movements from A to B. Each square "
     "is 1 km."),
    ("Two ways to describe the same position",
     "bearings.displacement bearings.information bearings.direction_distance "
     "bearings.information",
     "The diagram shows two ways to describe where B is from A."),
    ("Where am I standing?",
     "bearings.starting_point bearings.starting_point "
     "bearings.starting_point bearings.starting_point",
     "Identify the starting point and the destination. Do not measure any "
     "angles."),
    ("Where does north belong?",
     "bearings.north_line bearings.north_line bearings.north_line "
     "bearings.error",
     "Draw the line joining the two places and a north line at the starting "
     "point. Do not measure."),
    ("Which angle?",
     "bearings.clockwise bearings.clockwise bearings.clockwise bearings.error",
     "The route and north are drawn. Mark the bearing: the angle turned "
     "clockwise from north to the route. Do not measure."),
    ("The four main directions",
     "bearings.three_figure bearings.three_figure bearings.three_figure "
     "bearings.three_figure",
     "A bearing is the angle turned clockwise from north. Write each "
     "direction as a three-figure bearing."),
    ("Between the main directions",
     "bearings.three_figure bearings.three_figure bearings.three_figure "
     "bearings.three_figure",
     "Write each direction as a three-figure bearing."),
    ("Three figures",
     "bearings.three_figure bearings.three_figure bearings.three_figure "
     "bearings.error",
     "A bearing always has three figures. Write each angle as a three-figure "
     "bearing."),
    ("Reading bearings",
     "bearings.measure bearings.measure bearings.measure bearings.measure",
     "Measure each bearing with a protractor. Give a three-figure bearing."),
    ("Continuing clockwise",
     "bearings.reflex bearings.reflex bearings.reflex bearings.reflex",
     "Each route turns past a main direction. Write its bearing."),
    ("Finding the missing turn",
     "bearings.reflex bearings.reflex bearings.reflex bearings.error",
     "Each angle is measured anticlockwise from north. A bearing is the "
     "clockwise turn."),
    ("Independent direction",
     "bearings.measure bearings.measure bearings.measure bearings.measure",
     "Measure the bearing of each route from its north line. Give a "
     "three-figure bearing."),
    ("Walking back",
     "bearings.reverse bearings.reverse bearings.reverse bearings.reverse",
     "Turning around means facing the opposite way."),
    ("Moving the starting point",
     "bearings.north_line bearings.reverse bearings.north_line "
     "bearings.reverse",
     "The diagram shows A and B. Work through the questions in order."),
    ("Why does the bearing change by 180°?",
     "bearings.reverse_reason bearings.reverse_reason bearings.reverse "
     "bearings.error",
     "Use the parallel north lines to explain the bearing back."),
    ("Reverse bearing practice",
     "bearings.reverse bearings.reverse bearings.reverse bearings.error",
     "Find the bearing back: the bearing of A from B."),
    ("Following instructions",
     "bearings.construct bearings.construct bearings.construct "
     "bearings.construct",
     "Scale: 1 cm represents 1 km. Draw each journey from its start point and "
     "mark where it finishes."),
    ("Changing the scale",
     "bearings.scale bearings.scale bearings.construct bearings.error",
     "Use the scale given for each map."),
    ("Locating a point",
     "bearings.construct bearings.construct bearings.construct bearings.scale",
     "Make an accurate scale drawing in the space. Use a ruler and a "
     "protractor."),
    ("A second journey",
     "bearings.starting_point bearings.reverse_reason bearings.reverse "
     "bearings.interior",
     "A ship makes a journey in two legs. Use the diagram."),
    ("Finding interior angles",
     "bearings.interior bearings.interior bearings.interior bearings.interior",
     "Find the interior angle at the turning point B. The first two journeys "
     "are drawn for you."),
    ("What can we find?",
     "bearings.strategy bearings.strategy bearings.strategy bearings.strategy",
     "Plan before you calculate. Do not use trigonometry yet."),
    ("Constructing from words",
     "bearings.sketch bearings.sketch bearings.sketch bearings.error",
     "No diagram is given: sketch your own."),
    ("Independent review",
     "bearings.reverse bearings.reflex bearings.interior bearings.error",
     "Use whichever method each question needs."),
    ("Returning to coordinates",
     "bearings.direct_distance bearings.trig_bearing bearings.trig_bearing "
     "bearings.trig_bearing",
     "Use right-angled trigonometry. Give bearings to the nearest degree."),
    ("Recovering the displacement",
     "bearings.components bearings.components bearings.components "
     "bearings.reverse_reason",
     "Split each journey into its east and north movements. Give exact "
     "answers."),
    ("Connected challenge",
     "bearings.interior bearings.cosine_distance bearings.challenge_bearing "
     "bearings.information",
     "Use the cosine rule and the sine rule. Do not round until the final "
     "answer."),
)


def form_id(code):
    return "geometry." + code


def expected_form(stage, position):
    if type(stage) is not int or not 1 <= stage <= len(STAGES):
        raise ValueError("Invalid Bearings stage")
    if type(position) is not int or not 1 <= position <= 4:
        raise ValueError("Invalid Bearings position")
    return form_id(STAGES[stage - 1][1].split()[position - 1])


def instruction(stage):
    return STAGES[stage - 1][2]