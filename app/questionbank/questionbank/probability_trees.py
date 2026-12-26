"""Probability trees, from spoken histories to working backwards.

Role: generate · Part of: questionbank/probability · Pure
A branch is identified by its complete prefix. Only the probabilities
printed on a student's tree travel with the public figure.
"""
from fractions import Fraction
from functools import partial

from . import ladder_kit
from .catalogue import BOTH, HIGHER, TECHNIQUE, PROBLEM
from .probability_work import question, picture as foundation_picture

KEY = "probability.trees"
TOPIC = "Probability tree diagrams"
VERSION = 1
FOUNDATION = 16

# Stage title and the conversation to start before independent practice.
STAGES = (
    ("Tell the story", "Say the first toss aloud, then the second. What does AND mean here?"),
    ("Every possible history", "Keep the first result fixed while you vary the second."),
    ("Follow one route", "Say the route, then multiply the probabilities along it."),
    ("More than one way", "Write each successful history once. Add their probabilities."),
    ("Grow a tree", "Start with one fork. What can happen after each result?"),
    ("Read a finished tree", "Trace the whole route from left to right."),
    ("Attach the probabilities", "At each fork, account for all the possibilities."),
    ("Missing branches", "Which two branches start at the same point?"),
    ("From words to a tree", "Decide what happens first. Label both sets of branches."),
    ("Two different events", "Independent events need not have the same probability."),
    ("Both happen", "Find the one route that meets both requirements."),
    ("Exactly one", "What are the two possible orders?"),
    ("Same or different?", "Decide which pairs of endings belong together."),
    ("At least one", "Include the case where both happen."),
    ("Turn the question round", "Which event is easier to calculate?"),
    ("Put it back", "Check what is in the bag before the second draw."),
    ("Take one out", "Describe what remains before writing a probability."),
    ("Without replacement", "Change the numerator only for the colour removed."),
    ("Compare the rules", "Keep the bag fixed and change the sampling rule."),
    ("When the first result matters", "Read the second chance from the correct fork."),
    ("A third draw", "Update the bag twice. Keep the order visible."),
    ("Where does it stop?", "A completed history ends as soon as the rule says stop."),
    ("Long jump qualification", "Trace every way to qualify, then find the one way to miss out."),
    ("Another chance", "Compare the gain from each extra attempt."),
    ("Every step must work", "Distinguish expected counts from guaranteed results."),
    ("Recover a branch", "How much of the first branch reaches this endpoint?"),
    ("An unknown chance", "What does independence let you write as a square?"),
    ("Choose a strategy", "Identify the rule before choosing a calculation."),
)


def instruction(stage):
    return STAGES[stage-1][1]


def form(stage, position):
    return KEY + ".tree%d" % stage


def register(bank):
    skill = bank.skill(KEY, "Use probability trees", "Probability", TOPIC, ())
    for i, (title, _) in enumerate(STAGES, 1):
        shared = i <= FOUNDATION
        grades = (2, 3) if i <= 5 else (3, 5) if shared else (5, 6) if i <= 25 else (6, 8)
        bank.form(skill, "tree%d" % i, title, "P9" if i == 26 else "P8", grades,
                  2 if shared else 4, tier=BOTH if shared else HIGHER,
                  ao=TECHNIQUE if i < 12 else PROBLEM, model="probability",
                  state="implemented")


def fork(labels, first, after_top, after_bottom, total=10, second=None):
    branches = {}
    for prefix, count in zip(("", *labels), (first, after_top, after_bottom)):
        size = second if prefix and second else total
        for label, value in zip(labels, (count, size-count)):
            branches[prefix+label] = f"{value}/{size}"
    return branches


def picture(branches, routes=(), hidden=(), counters=None):
    return dict(kind="probability_tree", study="tree",
                branches={p: "?" if p in hidden else v for p, v in branches.items()},
                routes=list(routes), counters=counters)


def item(stage, ask, answer, steps, given=None, worked=None):
    row = question("tree", ask, answer, steps, given, worked)
    row["form"] = form(stage, 1)
    return row


def calculate(stage, ask, tree, routes, given=None, lead=(), complement=False):
    """Retain the actual population sizes in the denominator."""
    products = []
    top = 0
    for route in routes:
        factors = [tree[route[:i+1]] for i in range(len(route))]
        num = den = 1
        for value in factors:
            a, b = map(int, value.split("/"))
            num *= a
            den *= b
        products.append(route + " = " + " × ".join(factors) + f" = {num}/{den}")
        top += num
    steps = list(lead) + products
    if complement:
        steps.append(f"Subtract from one: 1 − {top}/{den} = {den-top}/{den}.")
        top = den-top
    elif len(routes) > 1:
        steps.append(f"These routes cannot occur together. Add to get {top}/{den}.")
    answer = str(Fraction(top, den))
    if stage in (1, 6):
        answer = lead[0] + " " + answer
    elif stage in (4, 14):
        answer = ", ".join(routes) + " giving " + answer
    elif stage == 9:
        answer += ". First W: " + tree["W"] + ". Then W: " + tree["WW"] + " at both forks."
    return item(stage, ask, answer, steps, given, picture(tree, routes))


def coins(stage, j, offset):
    path = ("HT", "TH", "HH", "TT")[(j+offset) % 4]
    words = " then ".join("heads" if x == "H" else "tails" for x in path)
    tree = fork("HT", 1, 1, 1, 2)
    story = "Toss a fair coin twice independently. "
    if stage == 1:
        return calculate(stage, story + f"Describe {path} in words and find its chance.",
                         tree, [path], picture(tree, [path]), [words.capitalize() + "."])
    if stage == 2:
        others = [x for x in ("HH", "HT", "TH", "TT") if x != path]
        return item(stage, story + "A list reads " + ", ".join(others) +
                    ". Which history is missing? Give its probability.", path + ", 1/4",
                    ["Pair each first toss with both H and T.", "1/2 × 1/2 = 1/4."],
                    worked=picture(tree, [path]))
    if stage == 3:
        return calculate(stage, story + "Find the probability of " + words + ".",
                         tree, [path], picture(tree))
    if stage == 4:
        event, routes = (("matching results", ["HH", "TT"]), ("different results", ["HT", "TH"]),
                         ("at least one head", ["HH", "HT", "TH"]),
                         ("at least one tail", ["TT", "HT", "TH"]))[(j+offset) % 4]
        return calculate(stage, story + f"List the routes for {event} and find their total chance.",
                         tree, routes, picture(tree))
    stop = (1, 2, 4, 6)[j]
    partial_tree = dict(list(tree.items())[:stop])
    task = ("Add the other first result.", "Add both possibilities after H.",
            "Finish the second fork after T.", "Write the histories beside the tips.")[j]
    return item(stage, story + task + f" Then complete the tree and find P({path}).",
                f"HH, HT, TH, TT. {path} has probability 1/4.", ["Each fork splits equally. Multiply 1/2 by 1/2."],
                picture(partial_tree), picture(tree, [path]))


def independent(stage, j, offset):
    a = 2 + (j+offset) % 6
    b = 2 + (j+offset+3) % 6
    tree = fork("WM", a, b, b)
    story = (f"Two independent games. Win (W) or miss (M). "
             f"Win chances are {a}/10 then {b}/10. ")
    paths = ["WW", "WM", "MW", "MM"]
    if stage == 6:
        route = paths[j]
        words = " then ".join("win" if c == "W" else "miss" for c in route)
        return calculate(stage, "Read the highlighted route (W win, M miss). Describe it and find its chance.",
                         tree, [route], picture(tree, [route]), [words.capitalize() + "."])
    if stage in (7, 8):
        hidden = list(tree) if stage == 7 else [paths[j], "M" if j%2 else "W"]
        return item(stage, (story if stage == 7 else "Each fork has two outcomes. ") +
                    "Fill each question mark.", ", ".join(p + " " + tree[p] for p in hidden),
                    ["Both probabilities at a fork total 1. Subtract a known branch from 1."],
                    picture(tree, hidden=hidden), picture(tree))
    if stage == 9:
        task = "Draw and label a tree. Find P(" + paths[j] + ")."
        return calculate(stage, story + task, tree, [paths[j]])
    if stage == 10:
        return calculate(stage, story + "Find the chance of " + paths[j] + " in order.",
                         tree, [paths[j]], picture(tree))
    if stage in (12, 13, 14, 15) and j >= 2:
        tree = fork("SF", a, b, b)
        story = (f"Two independent shots have scoring chances {a}/10 and {b}/10. "
                 "S means score, F means fail. ")
        if stage == 12:
            return calculate(stage, story + "Find the chance of exactly one goal.", tree, ["SF", "FS"])
        if stage == 13:
            routes = ["SS", "FF"] if j == 2 else ["SF", "FS"]
            event = "the same result twice" if j == 2 else "two different results"
            return calculate(stage, story + "Find the chance of " + event + ".", tree, routes)
        if stage == 14:
            return calculate(stage, story + "List the ways to score at least once. Find the total chance.",
                             tree, ["SS", "SF", "FS"])
        return calculate(stage, story + "Find the chance of missing at least once.",
                         tree, ["SS"], lead=["Exclude two goals."], complement=True)
    if stage == 11:
        story = f"Two independent lamps work with probabilities {a}/10 and {b}/10. "
        return calculate(stage, story + "Find the chance both work (W) rather than fail (F).",
                         fork("WF", a, b, b), ["WW"])
    if stage == 12:
        return calculate(stage, story + "Find the chance of exactly one win.", tree, ["WM", "MW"])
    if stage == 13:
        same = j % 2 == 0
        event = "matching" if same else "different"
        return calculate(stage, story + f"Find the chance of {event} results.", tree,
                         ["WW", "MM"] if same else ["WM", "MW"])
    if stage == 14:
        return calculate(stage, story + "List all routes with at least one win and add their chances.",
                         tree, paths[:3])
    return calculate(stage, story + "Find the chance of at least one win using just one route.",
                     tree, ["MM"], lead=["Only MM gives no wins."], complement=True)


def bag(stage, j, offset):
    red, blue = ((3, 2), (4, 3), (5, 2), (3, 5), (6, 4), (4, 2))[
        (offset + (0 if stage in (16, 17, 18) else j)) % 6]
    total = red+blue
    replace = stage == 16
    tree = fork("RB", red, red if replace else red-1, red, total,
                total if replace else total-1)
    story = f"A bag holds {red} red and {blue} blue counters. "
    rule = "with replacement" if replace else "without replacement"
    if stage == 17:
        first, next_colour = ("RR", "RB", "BR", "BB")[j]
        r, b = red - int(first == "R"), blue - int(first == "B")
        colour = {"R": "red", "B": "blue"}
        return item(stage, story + f"Remove one {colour[first]}. What remains? "
                    f"Find the chance the next random draw is {colour[next_colour]}.",
                    f"{r} red, {b} blue. Chance {tree[first+next_colour]}.",
                    [f"Only the removed colour loses one. There are {total-1} left."],
                    picture({}, counters=[red, blue]), picture({}, counters=[r, b]))
    if stage == 19:
        again = Fraction(red, total)**2
        taken = Fraction(red*(red-1), total*(total-1))
        return item(stage, story + "For two random draws, compare the chance of two reds "
                    "with and without replacement. Find the difference.",
                    f"Replacement raises the chance by {again-taken}.",
                    [f"With: {red}/{total} × {red}/{total} = {again}.",
                     f"Without: {red}/{total} × {red-1}/{total-1} = {taken}.",
                     "Removing red reduces its share of the remaining bag."])
    if stage == 21:
        route = ("RRB", "RBR", "BRR", "RBB")[j]
        for prefix in ("RR", "RB", "BR", "BB"):
            for label, count in zip("RB", (red, blue)):
                tree[prefix+label] = f"{count-prefix.count(label)}/{total-2}"
        return calculate(stage, story + f"Draw three at random without replacement. Find P({route}) in order.",
                         tree, [route], lead=["Reduce the total and the colour drawn after each pick."])
    event, routes = (("red then blue", ["RB"]), ("blue then red", ["BR"]),
                     ("one of each", ["RB", "BR"]), ("matching colours", ["RR", "BB"]))[j]
    given = picture(tree, counters=[red, blue]) if j < 2 else None
    return calculate(stage, story + f"Draw twice at random {rule}. Find the chance of {event}.",
                     tree, routes, given)


def dependent(stage, j, offset):
    a = 2 + (j+offset) % 5
    tree = fork("WL", a, 8, 3)
    story = (f"A team wins its first game with probability {a}/10. Its chance of winning "
             "game two is 8/10 after a win and 3/10 after a loss. ")
    event, routes = (("two wins", ["WW"]), ("a loss then a win", ["LW"]),
                     ("winning game two", ["WW", "LW"]), ("one win", ["WL", "LW"]))[j]
    return calculate(stage, story + "Find the chance of " + event + ".", tree, routes,
                     picture(tree) if j < 2 else None, ["Use the fork reached after game one."])


def attempts(stage, j, offset):
    a = (9, 4, 6, 2, 5, 7, 3, 8)[(j+offset) % 8]
    miss = 10-a
    tree = {}
    for prefix in ("", "F", "FF"):
        tree[prefix+"S"] = f"{a}/10"
        tree[prefix+"F"] = f"{miss}/10"
    if stage == 22 and j >= 2:
        return item(stage, f"Each independent try succeeds with chance {a}/10. Stop after a success "
                    "or after three tries. A pupil includes SFS. Explain the mistake and find the "
                    "chance of finishing after exactly two tries.",
                    f"S ends the attempt sequence. Only FS works: {miss*a}/100.",
                    [f"Fail then succeed: {miss}/10 × {a}/10. FF requires a third try."],
                    worked=picture(tree, ["FS"]))
    if stage == 22:
        story = (f"A lock opens with chance {a}/10 on each independent try. "
                 "Stop when it opens or after three tries. ")
        return item(stage, story + "List all complete histories (S opens, F fails). Are they equally likely?",
                    "S, FS, FFS, FFF. No.",
                    [f"S has chance {a}/10. FS needs a failure first, so its chance is {miss}/10 × {a}/10.",
                     "Success ends the history immediately."], worked=picture(tree))
    if stage == 23 and j == 2:
        return item(stage, f"A jumper qualifies with chance {a}/10 per independent attempt. "
                    "Stop on success or after three attempts. Find the chance of qualifying on the last attempt.",
                    f"{miss*miss*a}/1000", ["The first two must fail and the third must succeed.",
                    f"FFS = {miss}/10 × {miss}/10 × {a}/10."], worked=picture(tree, ["FFS"]))
    if stage == 23 and j == 3:
        return item(stage, f"A jumper qualifies with chance {a}/10 per independent attempt. "
                    "Stop on success or after three attempts. Is reaching jump three more likely than qualifying?",
                    f"Yes. {miss**2}/100 compared with {1000-miss**3}/1000." if miss**2*10 > 1000-miss**3
                    else f"No. {miss**2}/100 compared with {1000-miss**3}/1000.",
                    [f"Reaching jump three needs FF: {miss}/10 × {miss}/10.",
                     f"Qualifying excludes only FFF: 1 − ({miss}/10)³."], worked=picture(tree))
    if stage == 23:
        story = (f"A jumper needs at least 8 m. Each independent jump succeeds with chance {a}/10. "
                 "Stop on qualifying or after three jumps. Find the chance of qualifying.")
        result = 1000-miss**3
        return item(stage, story, f"{result}/1000",
                    [f"S, FS or FFS: {a*100}/1000 + {miss*a*10}/1000 + {miss*miss*a}/1000.",
                     f"Or subtract FFF: 1 − ({miss}/10)³ = {result}/1000."],
                    picture(tree), picture(tree, ["S", "FS", "FFS"]))
    return item(stage, f"Each independent shot scores with chance {a}/10. Stop on scoring. "
                "How much does allowing a third shot increase the chance of scoring compared with two?",
                f"{miss*miss*a}/1000",
                ["Only missing twice then scoring adds a new success.",
                 f"P(FFS) = {miss}/10 × {miss}/10 × {a}/10."], worked=picture(tree, ["FFS"]))


def finish(stage, j, offset):
    a = 3 + (j+offset) % 6
    if stage == 25 and j >= 2:
        correct = 9 if j == 2 else a
        count = correct**3
        return item(stage, f"Each of three independent steps is correct with probability {correct}/10. "
                    "Out of 1000 attempts, how many would you expect to contain at least one error?",
                    f"About {1000-count}.",
                    [f"All correct: {correct}/10 × {correct}/10 × {correct}/10 = {count}/1000.",
                     f"Subtract {count} from 1000. One attempt may contain several errors."],
                    worked=foundation_picture("dots", count=1000, shaded=1000-count, colour="red")
                    if j == 2 else None)
    if stage == 25:
        rows = [dict(label=f"After check {i}", text=str(count), value=count, look="green")
                for i, count in enumerate((100*a, 10*a*a, a**3), 1)]
        return item(stage, f"A part must pass three independent checks. Each has pass probability {a}/10. "
                    "Of 1000 parts, how many would you expect to pass all three? Is that guaranteed?",
                    f"About {a**3}. No.",
                    [f"Expected counts: 1000 → {100*a} → {10*a*a} → {a**3}.",
                     "Multiply by the pass chance at each check. Actual counts may vary."],
                    worked=foundation_picture("bars", rows=rows, trials=1000))
    if stage == 26 and j >= 2:
        return item(stage, f"A spinner lands on red with probability {a}/10. Only red earns a bonus spin. "
                    f"The overall chance of earning a bonus spin and winning it is {a*(j+1)}/100. "
                    "What fraction of bonus spins are won in this model?", f"{j+1}/10",
                    [f"Out of 100 plays expect {10*a} bonus spins and {(j+1)*a} wins.",
                     f"Among bonus spins the fraction is {(j+1)*a}/{10*a} = {j+1}/10."])
    if stage == 26:
        b = 9-j
        return item(stage, f"Rain has probability {a}/10. Rain and a late bus together have "
                    f"probability {a*b}/100. On rainy days, what is the chance of a late bus?",
                    f"{b}/10", [f"The rain route starts with {a}/10. Multiply by the unknown branch.",
                               f"Undo that multiplication: {a*b}/100 ÷ {a}/10 = {b}/10."])
    if stage == 27:
        return item(stage, f"Two independent spins have the same chance of gold. "
                    f"The chance of at least one gold is {100-a*a}/100. Find the chance on one spin.",
                    f"{10-a}/10", [f"Neither is gold with probability {a*a}/100.",
                                    f"Take the positive square root to get {a}/10 for one miss.",
                                    f"Subtract from one to get {10-a}/10."])
    if j == 0:
        return item(stage, f"A player wins independently with chance {a}/10 each round. "
                    "Play until the first win or for three rounds. Find the chance of playing exactly three.",
                    f"{(10-a)**2}/100", ["Only the first two rounds must be lost. The last result is unrestricted.",
                                         f"{10-a}/10 × {10-a}/10."])
    if j == 1:
        return item(stage, f"A box has {a} good bulbs and 2 faulty ones. Select two randomly without "
                    "replacement. Find the chance of at least one faulty bulb.",
                    str(1-Fraction(a*(a-1), (a+2)*(a+1))),
                    [f"Exclude two good bulbs: 1 − {a}/{a+2} × {a-1}/{a+1}."])
    if j == 2:
        return item(stage, f"An alarm rings on 9/10 of fire days and 1/10 of other days. "
                    f"The probability of fire is {a}/100. Find the probability it rings.",
                    f"{9*a+100-a}/1000", [f"Fire and ring: {a}/100 × 9/10.",
                                          f"No fire and ring: {100-a}/100 × 1/10. Add the routes."])
    return item(stage, f"A robot takes two independent tests with equal pass chance. "
                f"It passes both with probability {a*a}/100. Find the chance it passes exactly one.",
                f"{2*a*(10-a)}/100", [f"One pass chance is the positive square root, {a}/10.",
                                      f"Pass then fail or fail then pass: 2 × {a}/10 × {10-a}/10."])


def build_stage(stage, rng):
    offset = rng.randrange(6) if rng else 0
    builder = next(fn for last, fn in (
        (5, coins), (15, independent), (19, bag), (20, dependent),
        (21, bag), (24, attempts), (28, finish)) if stage <= last)
    return [builder(stage, j, offset) for j in range(4)]


def sections(seed):
    builders = [partial(build_stage, i) for i in range(1, len(STAGES)+1)]
    yield from ladder_kit.vary(KEY, builders, STAGES, seed, form)
