"""Builds homework worksheets from the teaching ladders' own questions.

Role: clean, run · Part of: questionbank/worksheets · Pure

    build(bank, "expanding.full", "medium", seed)   -> a worksheet record
    levels("expanding.full")                        -> the levels it offers

worksheet_plans.py says which ladder positions each level uses. This file
draws those positions from several seeded sets of the ladder, removes
repeats, and lifts the shared instruction out so it is printed once:

    "Simplify 6/8 fully."  "Simplify 18/30 fully."
    -> "Simplify fully"    6/8    18/30

A worksheet record holds
    ladder, version, topic, level, seed, id
    tier        "Foundation", "Higher" or "Foundation + Higher"
    exercises   each with kind, section, tier, say and questions

An exercise offers more questions than one page may need. Worksheet Studio
prints as many as fit. rank is a question's place in the ladder, so any
number of them can still be printed from easier to harder. Every question
keeps its answer in "result", which only the answer sheet prints.
"""

import json
import re

from . import ladders, progression
from .worksheet_plans import GIVENS, LEVELS, PLANS

# ---- Settings (editable) ---------------------------------------------

MOST_SETS = 26       # seeded ladder sets searched before settling for fewer
MOST_FAILURES = 5    # seeds a ladder may refuse before it counts as broken
SAMPLE_SETS = 6      # sets compared to find the wording a position repeats

# Repeated wording is only lifted out when it reads as an instruction: it
# starts with one of these, or it finishes the sentence with one of those.
# Otherwise "3 : 4 = 9 : ?" would lose its ending and a sentence its start.
OPENINGS = ("Calculate", "Find", "Put", "Share", "Simplify", "Solve", "Write")
ENDINGS = ("as", "by", "fully", "in", "into", "using")

# A lettered drill never uses the ladder's teaching questions, even when a
# whole stage is listed: a pupil's mistake, a claim to judge, a proof.
TEACHING = re.compile(
    r"\b(?:[Ee]xplain|student|mistake|[Pp]rove|[Ss]how that|claims?|"
    r"says|writes|tries|answer is|Who is right)\b")

# Openings that lean on the question before, which a worksheet leaves out.
STANDALONE = (
    (r"^Another boat", "A boat"),
    (r"^A (?:second|third) walker", "A walker"),
    (r"^The rectangle has a perimeter", "A rectangle has a perimeter"),
)

# Prompts whose changing parts are easier to read in another order. Each is
# (pattern over the prompt lines joined by " | ", what the student reads).
LAYOUTS = {
    "perimeter.linear": [
        (r"The perimeter of (?:the|this) shape is (.+)\. \| .+",
         ("Perimeter {0}",)),
        (r"The circumference of the circle is (.+)\. \| .+",
         ("Circumference {0}",)),
        (r"The length of the marked arc is (.+)\. \| .+", ("Arc {0}",)),
    ],
    "formulae.full": [
        (r"Make (\w+) the subject of the formula\.(?: \w+ is positive\.)?"
         r" \| ([^|]+)", ("{1}", "[{0}]")),
    ],
    "substitution.full": [
        (r"((?:[a-z] = [^|]+?)(?:, [a-z] = [^|]+?)*) \| ([^|]+)",
         ("{1}", "when {0}")),
        (r"([^|]+) \| ((?:[a-z] = [^|]+?)(?:, [a-z] = [^|]+?)*)",
         ("{0}", "when {1}")),
    ],
    "bearings.full": [
        (r"Write (\d+°) as a three-figure bearing\.", ("{0}",)),
        (r"A route is (.+)\.", ("{0}",)),
        (r"The bearing of B from A is (\d+°)\. \| .+",
         ("The bearing of B from A is {0}",)),
        (r"What is your bearing now\? \| (.+)", ("{0}",)),
    ],
    "straight_lines.full": [
        (r"For (y = .+), put in (x = -?\d+)\. \| .+", ("{0} when {1}",)),
        (r"State the gradient m and the y-intercept c of (.+) and of (.+)\.",
         ("{0} and {1}",)),
        (r"Find the equation of the line with gradient (\S+) that passes "
         r"through (.+)\.", ("gradient {0}, through {1}",)),
        (r"Write the equation of a line parallel to (.+) with (.+)\.",
         ("parallel to {0}, {1}",)),
        (r"Find the equation of the line (parallel|perpendicular) to (.+) "
         r"that passes through (.+)\.", ("{0} to {1}, through {2}",)),
        (r"Find the equation of the line (through [^|]+)\.(?: \| .+)?",
         ("{0}",)),
        (r"Write (.+) in the form y = mx \+ c\. \| .+", ("{0}",)),
        (r"Find the gradient of a line perpendicular to a line with gradient "
         r"(\S+), and to one with gradient (\S+)\.", ("{0} and {1}",)),
        (r"Find the point where (.+) and (.+) meet\.(?: .+)?",
         ("{0} and {1}",)),
    ],
    "simultaneous.linear": [
        (r"([xy] = \S+) \| ([^|]+) \| Find ([xy])\.", ("{1}", "Find {2} when {0}")),
    ],
    "quadratics.graphs": [
        (r"Use y = x²\. \| Find the outputs? when ([^.]+)\..*", ("{0}",)),
        (r"Use (y = .+)\. \| Find y when (.+)\.", ("{0} when {1}",)),
    ],
    "indices.full": [
        (r"Simplify\. \w is a positive number\. \| (.+)", ("{0}",)),
        (r"Write this as a power of (\d+)\. \| (.+)",
         ("{1}", "as a power of {0}")),
    ],
    "ratio.full": [
        (r"(.+)\. Find (.+) in its simplest form\.", ("{1}", "when {0}")),
        (r"(.+)\. Find the value of (.+)\.", ("{1}", "when {0}")),
        (r"(.+), where x and y are positive\. Find x : y\.", ("{0}",)),
        (r"(.+)\. Find (?:x|the ratio x : y|A : B : C)\.", ("{0}",)),
    ],
    "ratio.problems": [
        (r"(.+)\. Find (.+) in its simplest form\.", ("{1}", "when {0}")),
        (r"(.+)\. Find the value of (.+)\.", ("{1}", "when {0}")),
        (r"(.+), where x and y are positive\. Find x : y\.", ("{0}",)),
        (r"(.+)\. Find (?:x|the ratio x : y|A : B : C)\.", ("{0}",)),
    ],
    "circle.theorems": [
        (r"Find angle [A-Z]{3}, marked x\.", ()),
    ],
    "angles.triangles": [
        (r"The (interior|exterior) angle at C is (\d+°)\. .+",
         ("The {0} angle at C is {1}",)),
    ],
    "factors.full": [
        (r"Which whole number is represented by (.+)\?", ("{0}",)),
        (r"Which of (.+) are prime\?", ("{0}",)),
        (r"List all the factors of (\d+)\.", ("{0}",)),
        (r"Write (\d+) as a product of prime factors.*", ("{0}",)),
        (r"Find the HCF of (\d+ and \d+)(?: by listing factors)?\.", ("{0}",)),
        (r"Find the LCM of (\d+ and \d+)(?: by listing multiples)?\.",
         ("{0}",)),
        (r"Find the HCF and LCM of (\d+ and \d+)\.", ("{0}",)),
        (r"Write the first \w+ positive multiples of (\d+)\.", ("{0}",)),
    ],
    "angles.polygons": [
        (r"A regular polygon has (?:exterior|interior) angle (\d+°)\. .+",
         ("{0}",)),
        (r"A polygon has an (?:exterior|interior) angle of (\d+°)\. .+",
         ("{0}",)),
        (r"The interior angles of a polygon sum to (\d+°)\. .+", ("{0}",)),
        (r"Can a regular polygon have an exterior angle of (\d+°)\?.*",
         ("{0}",)),
        (r"Find (?:one interior angle|the exterior and interior angle) of a "
         r"regular (\d+)-sided polygon\.", ("{0} sides",)),
    ],
}


# ---- Reading the plans -----------------------------------------------

def levels(key):
    """The levels this ladder offers, in teaching order."""
    return tuple(level for level in LEVELS if level in PLANS.get(key, {}))


def positions(refs, sizes):
    """'2 3.1-2' as (stage, question) pairs. sizes[i] counts stage i + 1."""
    found = []
    for ref in refs.split():
        match = re.fullmatch(r"(\d+)(?:\.(\d+)(?:-(\d+))?)?", ref)
        if not match:
            raise ValueError("Cannot read the worksheet reference " + ref)
        stage, first, last = (int(n) if n else None for n in match.groups())
        if not 1 <= stage <= len(sizes):
            raise ValueError("There is no stage %d for %s" % (stage, ref))
        first, last = first or 1, last or first or sizes[stage - 1]
        if not 1 <= first <= last <= sizes[stage - 1]:
            raise ValueError("Stage %d has no question for %s" % (stage, ref))
        found.extend((stage, n) for n in range(first, last + 1))
    return found


# ---- Drawing questions from the ladder -------------------------------

class SeededSets:
    """The ladder's sets for one worksheet, built only when needed."""

    def __init__(self, bank, key, seed):
        self.bank, self.key, self.seed = bank, key, seed
        self.sets = []
        self.tried = self.failures = 0

    def __getitem__(self, index):
        while len(self.sets) <= index:
            # Set A (seed 0) is the lesson, so homework never repeats it.
            seed = 1 + (self.seed * 1000 + 7919 * self.tried) % 999983
            self.tried += 1
            try:
                self.sets.append(ladders.homework(self.bank, self.key, seed))
            except ValueError:
                # A ladder rarely finds no numbers for one seed. Any other
                # set serves as well, but a broken ladder must still fail.
                self.failures += 1
                if self.failures > MOST_FAILURES:
                    raise
        return self.sets[index]

    def question(self, index, place):
        stage, number = place
        return self[index]["sections"][stage - 1]["questions"][number - 1]


def prompt(question):
    """The lines a student reads. A bare expression is one line."""
    if "prompt" in question:
        return [str(line) for line in question["prompt"]]
    return [question.get("display", question["expression"])]


def identity(question):
    """Two questions that look the same to a student share an identity."""
    return json.dumps([prompt(question), question.get("figure")],
                      sort_keys=True, ensure_ascii=False)


# ---- Separating the instruction from the question --------------------

def shared_words(lines):
    """How many words of instruction every line starts and ends with."""
    rows = [line.split(" ") for line in lines]
    room = min(len(row) for row in rows) - 1
    start = 0
    if rows[0][0] in OPENINGS:
        while (start < room and len({row[start] for row in rows}) == 1
               and re.fullmatch(r"[A-Za-z]+[.,:]?", rows[0][start])):
            start += 1
        while start and re.fullmatch(r"[a-zA-Z]", rows[0][start - 1]):
            start -= 1                     # the y of "y = 3x + 5"
    end = 0
    for size in range(1, room - start + 1):
        if len({row[-size] for row in rows}) > 1:
            break
        if rows[0][-size].strip(".,") in ENDINGS:
            end = size
    return start, end


def is_worded(line):
    return bool(re.search(r"[A-Za-z]{3,}", line.replace("sqrt", "")))


def tidy(words):
    """An instruction without its final full stop, so '8 : 12' can follow."""
    words = re.sub(r"\s+", " ", " ".join(w for w in words if w)).strip()
    return re.sub(r"[.:]$", "", words)


def bare(line):
    """A lettered part without the full stop its sentence ended with."""
    return line[:-1] if line.endswith(".") and ". " not in line else line


def stand_alone(line):
    for opening, plain in STANDALONE:
        line = re.sub(opening, plain, line)
    return line


def separate(samples, pictured):
    """How to split one position's prompt, from several versions of it.

    pictured: the question has a drawing, so its words may never change.

    Returns a function giving (instruction, changing lines).
    """
    different = {tuple(lines) for lines in samples}
    if len(different) == 1 and pictured:
        return lambda lines: (tidy(lines), [])
    if len(different) < 2 or len({len(lines) for lines in samples}) != 1:
        return lambda lines: ("", list(lines))

    count = len(samples[0])
    fixed = [len({lines[i] for lines in samples}) == 1 for i in range(count)]
    trims = {i: shared_words([lines[i] for lines in samples])
             for i in range(count)
             if not fixed[i] and is_worded(samples[0][i])}
    if len(trims) != 1 or sum(not f for f in fixed) != 1:
        trims = {}

    def split(lines):
        before, after, changing = [], [], []
        for i, line in enumerate(lines):
            if fixed[i]:
                (after if changing else before).append(line)
                continue
            words = line.split(" ")
            start, end = trims.get(i, (0, 0))
            before.append(" ".join(words[:start]))
            after.append(" ".join(words[len(words) - end:]) if end else "")
            changing.append(" ".join(words[start:len(words) - end]))
        return tidy(before + after), changing

    return split


def laid_out(key, lines):
    """The prompt in a ladder's homework layout, or None."""
    joined = " | ".join(lines)
    for pattern, parts in LAYOUTS.get(ladders.parent(key), ()):
        match = re.fullmatch(pattern, joined)
        if match:
            return [part.format(*match.groups()) for part in parts]
    return None


# ---- Exercises -------------------------------------------------------

def draw(sets, places, most):
    """Different questions from these places, taking each place in turn."""
    found, seen = [], set()
    for index in range(MOST_SETS):
        for rank, place in enumerate(places):
            question = sets.question(index, place)
            mark = identity(question)
            if mark in seen:
                continue
            seen.add(mark)
            found.append((rank, place, question))
            if len(found) == most:
                return found
    return found


def given(key, places):
    """What the ladder tells the student above these questions."""
    facts = GIVENS.get(ladders.parent(key), {})
    found = [facts.get(place) or facts.get(place[0]) for place in places]
    return ". ".join(dict.fromkeys(fact for fact in found if fact))


def exercise(key, plan, sets):
    sizes = [len(group["questions"]) for group in sets[0]["sections"]]
    places = positions(plan["refs"], sizes)
    if plan["kind"] == "drill":
        places = [place for place in places if not any(
            TEACHING.search(" ".join(prompt(sets.question(i, place))))
            for i in range(SAMPLE_SETS))]
        if not places:
            raise ValueError("Only teaching questions in " + plan["refs"])
    found = draw(sets, places, plan["most"])

    splits = {}
    for place in places:
        samples = [sets.question(i, place) for i in range(SAMPLE_SETS)]
        splits[place] = separate(
            [prompt(q) for q in samples], all("figure" in q for q in samples))

    questions = []
    says = []
    for rank, place, question in found:
        lines = prompt(question)
        if plan["kind"] == "drill" and not plan["whole"]:
            say, changing = splits[place](lines)
            arranged = laid_out(key, lines)
            changing = [bare(line) for line in
                        (changing if arranged is None else arranged)]
            says.append(say)
        else:
            changing = [stand_alone(line) for line in lines]
        record = {"lines": [line for line in changing if line],
                  "rank": rank, "stage": place[0], "position": place[1],
                  "form": question["form"],
                  "result": str(question.get("result", ""))}
        for name in ("figure", "domain"):
            if name in question and plan["pictures"]:
                record[name] = question[name]
        # For an answer sheet that shows a drawing finished. Not for students.
        if plan["pictures"] and question.get("explanation_figure"):
            record["finished"] = question["explanation_figure"]
        questions.append(record)

    say = plan["say"]
    if says and say is None:
        if len(set(says)) == 1 and says[0]:
            say = says[0]
        else:
            # Different instructions: each question keeps its own.
            for record, (_, _, question) in zip(questions, found):
                record["lines"] = prompt(question)
            plan = dict(plan, kind="problems")

    # Lettered parts share one instruction, so they share its facts too.
    if plan["kind"] == "drill":
        fact = given(key, places)
        say = ". ".join(part for part in (fact, say) if part)
    else:
        for record in questions:
            fact = given(key, [(record["stage"], record["position"])])
            if fact:
                record["lines"].insert(0, fact + ".")
    tiers = {progression.tier(sets[0]["ladder"], sets[0]["version"], *place)
             for place in places}
    if len(tiers) != 1:
        raise ValueError("%s mixes Foundation and Higher in %s"
                         % (key, plan["refs"]))
    return dict(plan, tier=tiers.pop(), say=say or "", questions=questions)


# ---- Worksheet -------------------------------------------------------

def build(bank, key, level, seed):
    """One worksheet. The same seed always gives the same worksheet."""
    if level not in PLANS.get(key, {}):
        raise ValueError("No %s worksheet has been planned for %s"
                         % (level, key))
    sets = SeededSets(bank, key, seed)
    exercises = [exercise(key, plan, sets) for plan in PLANS[key][level]]

    # A question can suit two exercises. It is only printed once.
    seen = set()
    for item in exercises:
        kept = []
        for question in item["questions"]:
            mark = json.dumps([question["lines"], question.get("figure"),
                               item["say"]], sort_keys=True)
            if mark not in seen:
                seen.add(mark)
                kept.append(question)
        item["questions"] = kept

    tiers = {item["tier"] for item in exercises}
    tier = " + ".join(name.capitalize() for name in progression.TIERS
                      if name in tiers)
    module = ladders.LADDERS[key]
    sheet = {"ladder": key, "version": module.VERSION, "topic": module.TOPIC,
             "level": level, "tier": tier, "seed": seed,
             "exercises": exercises}
    sheet["id"] = ladders.digest(sheet)
    return sheet