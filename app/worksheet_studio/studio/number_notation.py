"""Number notation: powers, fractions, money and percentages in plain text.

Role: clean, present · Part of: worksheet_studio/notation · Pure

prose() finds the mathematics in a line, such as 4.07 × 10⁵, 100% − 15% = 85%
or (8 × 10³)/(2 × 10¹), and sets it as native Typst mathematics. The words
around it stay words. A □ prints as an empty box, also in an exponent. Very
long numbers are set in groups of three with alternating colours, and a
calculator display such as 4.2E6 in the letters of a screen. table_source()
prints a small table whose cells use the same notation.
"""

import re

from . import expanding_print as art


# ---- Settings (editable) ---------------------------------------------

UNBROKEN = 30                # symbols in a piece of mathematics kept on one line
QUIET = 11                   # digits in a number before it is set in groups
BOX = "#box(width:24pt,height:15pt,baseline:22%,stroke:0.9pt+rust,radius:2pt)"
SMALL_BOX = "#box(width:12pt,height:10pt,stroke:0.8pt+rust,radius:1.5pt)"
CELL_BOX = "#box(width:44pt,height:15pt,stroke:0.9pt+rust,radius:2pt)"


# ---- Notation --------------------------------------------------------

HIGH = "⁻⁰¹²³⁴⁵⁶⁷⁸⁹ⁿ"
LOW = str.maketrans(HIGH, "-0123456789n")
NUMBER = r"\d+(?:,\d{3})*(?:\.\d+)?"
TOKEN = re.compile(
    r"(?P<amount>£%s|%s%%)|(?P<number>%s)|(?P<high>[%s]+)"
    r"|(?P<inside>\^(?:□|\([^()]*\)))"
    r"|(?P<sign>[×÷+−=<>≤≥≈□()/])|(?P<letter>[xynaL](?![A-Za-z]))|(?P<space> +)"
    % (NUMBER, NUMBER, NUMBER, HIGH + "²³"))
SIGNS = {"×": "times", "÷": "div", "−": "minus", "≤": "lt.eq", "≥": "gt.eq",
         "≈": "approx",
         "□": BOX}
RELATION = "×÷+−=<>≤≥≈"
VALUES = ("number", "amount")
DISPLAY = re.compile(r"\d+(?:\.\d+)?E−?\d+")


def tokens_from(value, start):
    """The longest run of mathematical symbols beginning at start."""
    found, cursor = [], start
    while True:
        match = TOKEN.match(value, cursor)
        if not match:
            return found
        kind = match.lastgroup
        if kind == "letter" and cursor and value[cursor - 1].isalpha():
            return found
        found.append((kind, match.group(), cursor, match.end()))
        cursor = match.end()


def balanced(tokens):
    depth = 0
    for _, text, _, _ in tokens:
        depth += {"(": 1, ")": -1}.get(text, 0)
        if depth < 0:
            return False
    return depth == 0


def complete(tokens):
    """Whether a run is mathematics a reader would write as mathematics."""
    kinds = [t for t in tokens if t[0] != "space"]
    if not kinds or not balanced(kinds):
        return False
    texts = [t[1] for t in kinds]
    if texts[-1] in RELATION + "(/" or texts[0] in "+<>≤≥≈)/":
        return False
    for before, after in zip(kinds, kinds[1:]):
        if before[0] in VALUES and after[0] in VALUES:
            return False
        if before[0] == "letter" and after[0] in VALUES + ("letter",):
            return False
        if (before[0], after[0]) == ("number", "letter") and (
                before[3] != after[2]):
            return False
    lone = len(kinds) == 1
    if lone:
        return texts[0] in ("x", "y", "n", "L", "□")
    return any(k in ("high", "inside", "letter") or t in RELATION + "/□"
               for k, t, _, _ in kinds)


def runs(value):
    """(start, end) of each piece of mathematics in a line."""
    cursor = 0
    while cursor < len(value):
        display = DISPLAY.match(value, cursor)
        if display:
            cursor = display.end()
            continue
        if cursor and value[cursor - 1].isalnum() or not TOKEN.match(
                value, cursor) or value[cursor] == " ":
            cursor += 1
            continue
        found = tokens_from(value, cursor)
        if len(found) > 1 and value[cursor] == "a" and re.match(
                r"a (?:and n|is at)\b", value[cursor:]):
            yield cursor, cursor + 1          # the coefficient a, not a word
            cursor += 1
            continue
        while found and (found[-1][0] == "space" or not complete(found)
                         or DISPLAY.match(
                             value, found[-1][2])):
            found.pop()
        if not found:
            step = re.compile("£?%s%%?" % NUMBER).match(value, cursor)
            cursor = step.end() if step else cursor + 1
            continue
        yield cursor, found[-1][3]
        cursor = found[-1][3]


def convert(value):
    """Typst mathematics for one expression or statement."""
    symbols = [m for m in (TOKEN.match(value, i) for i in positions(value))]
    symbols = [(m.lastgroup, m.group()) for m in symbols
               if m.lastgroup != "space"]
    source, rest = sequence(symbols)
    if rest:
        raise ValueError("Unsupported notation: " + value)
    return source


def positions(value):
    cursor = 0
    while cursor < len(value):
        match = TOKEN.match(value, cursor)
        if not match:
            raise ValueError("Unsupported notation: " + value)
        yield cursor
        cursor = match.end()


def atom(symbols):
    """One number, letter, box or bracket, with its power."""
    kind, text = symbols.pop(0)
    inner = None
    if text == "(":
        inner, symbols = sequence(symbols)
        if not symbols or symbols.pop(0)[1] != ")":
            raise ValueError("A bracket is not closed")
        source = "(%s)" % inner
    elif kind == "amount":
        source = '"%s"' % text
    elif kind == "number":
        source = '"%s"' % text if "," in text else text
    elif kind == "letter":
        source = text
    elif text == "□":
        source = SIGNS[text]
    else:
        raise ValueError("Unsupported symbol " + text)
    if symbols and symbols[0][0] in ("high", "inside"):
        kind, high = symbols.pop(0)
        inner = None
        if kind == "high":
            high = high.replace("²", "2").replace("³", "3").translate(LOW)
        elif high == "^□":
            high = SMALL_BOX
        else:
            high = convert(high[2:-1])
        source += "^(%s)" % high.replace("-", "−")
    return source, inner, symbols


def sequence(symbols):
    output, before = [], ""
    while symbols and symbols[0][1] != ")":
        kind, text = symbols[0]
        if text == "□" and output and before not in SIGNS and (
                before not in RELATION) and symbols[1:2] == [("sign", "−")]:
            # The box stands for a sign, so −7 □ −3 is not a subtraction.
            output.append(("#math.class(\"relation\", %s)" % BOX[1:], None))
            symbols, before = symbols[1:], text
            continue
        before = text
        if text == "/":
            symbols = symbols[1:]
            top = output.pop()
            bottom, inside, symbols = atom(symbols)
            output.append(("frac(%s, %s)" % (top[1] or top[0],
                                              inside or bottom), None))
        elif kind == "sign" and text not in "(□":
            output.append((SIGNS.get(text, text), None))
            symbols = symbols[1:]
        else:
            source, inside, symbols = atom(symbols)
            output.append((source, inside))
    return " ".join(source for source, _ in output), symbols


def grouped(text):
    """A long number in threes from the decimal point, in two colours."""
    whole, _, after = text.partition(".")
    first = len(whole) % 3
    parts = [whole[:first]] if first else []
    parts += [whole[i:i + 3] for i in range(first, len(whole), 3)]
    if after:
        parts[-1] += "."
        parts += [after[i:i + 3] for i in range(0, len(after), 3)]
    return "#box[%s]" % "".join(
        "#text(fill:%s)[%s]" % ("forest" if i % 2 else "rust", art.text(part))
        for i, part in enumerate(parts) if part)


LONG = re.compile(r"(?<![\d,.])\d+(?:\.\d+)?(?![\d,])")
SPECIAL = re.compile(r"%s|%s" % (DISPLAY.pattern, LONG.pattern))


def words(value):
    output, cursor = [], 0
    for match in SPECIAL.finditer(value):
        text = match.group()
        display = "E" in text
        if not display and len(text.replace(".", "")) < QUIET:
            continue
        output.append(art.text(value[cursor:match.start()]))
        output.append(
            '#box(fill:rgb("#eef4ec"),inset:(x:4pt,y:3pt),baseline:3pt,'
            'radius:2pt)[#text(font:"DejaVu Sans Mono",size:0.88em)[%s]]'
            % art.text(text) if display else grouped(text))
        cursor = match.end()
    if cursor < len(value):
        output.append(art.text(value[cursor:]))
    return "".join(output)


def prose(value, size=11, colour=None):
    value = str(value)
    found = list(runs(value))
    alone = found == [(0, len(value))] or bool(
        re.fullmatch(NUMBER, value) and len(value) <= QUIET
        and "," not in value)
    options = "%spt" % (size + 1.5 if alone and size > 10 else size)
    if colour:
        options += ",fill:" + colour
    if alone:
        left, equals, right = value.partition(" = ")
        # A long statement only breaks at its equals sign.
        body = ("$display(%s) = #box($display(%s)$)$" % (convert(left),
                                                        convert(right))
                if left and equals and len(value) > UNBROKEN and
                " = " not in right else "$display(%s)$" % convert(value))
    else:
        parts, cursor = [], 0
        for start, end in found:
            if start > cursor:
                parts.append(words(value[cursor:start]))
            source = "$%s$" % convert(value[start:end])
            # A short piece never splits across two lines.
            parts.append("#box%s" % ("[%s]" % source) if end - start <= UNBROKEN
                         else source)
            cursor = end
        parts.append(words(value[cursor:]) if cursor < len(value) else "")
        body = "".join(parts)
    return "#text(%s)[%s]" % (options, body)


# ---- Tables ----------------------------------------------------------

def table_source(rows, width, cell=prose, box=CELL_BOX):
    """The first row and the first column are headings. "" is an empty box.

    cell(text, size) can set the words of a cell in another way, and box is
    the empty box, for a table with narrow columns.
    """
    cells = []
    for r, row in enumerate(rows):
        for c, text in enumerate(row):
            head = r == 0 or c == 0
            cells.append('[#text(10.5pt%s)[%s]]' % (
                ',fill:forest,weight:"bold"' if head else "",
                cell(text, 10.5) if text or head else box))
    columns = {2: "1fr, 1fr", 3: "1.08fr, 1fr, 1fr"}.get(
        len(rows[0]), "1.9fr" + ", 1fr" * (len(rows[0]) - 1))
    return ("#block(width:%gpt)[#table(columns:(%s),align:center+"
            "horizon,inset:7pt,stroke:0.7pt+forest,fill:(x,y)=>if x==0 or y==0 "
            '{rgb("#e6efe6")},%s)]' % (width, columns, ",".join(cells)))
