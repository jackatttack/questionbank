"""Read a PDF page as positioned letters and drawn shapes.

Role: gather, clean · Part of: goodink/printed · Pure

    pages = read_pdf(pdf_bytes)          one Printed for each page
    page.size                            (width, height) in points
    page.items                           Letter and Shape, in painting order
    page.patterned                       boxes filled with a repeating pattern

Positions are in points from the top left, y going down. This reads the PDFs
Typst writes: text with a character map, vector shapes and simple clips. It
is not a general PDF reader, and pictures and gradients are left out.
"""
import re
import zlib
from collections import namedtuple

# One printed character. advance is its printed width, up its direction of
# travel as a unit vector (1, 0) for ordinary level text.
Letter = namedtuple('Letter', 'text x y size advance along colour bold')

# A path: lines is [[(x, y), ...], ...]. fill or stroke is None when unused.
Shape = namedtuple('Shape', 'lines closed fill stroke width dash alpha')


class Printed:
    def __init__(self, size):
        self.size, self.items, self.patterned = size, [], []


# ---- PDF objects ---------------------------------------------------------

class Name(str):
    """A /Name, kept apart from text."""


class Ref(int):
    """A pointer to another object."""


class Operator(str):
    """A command inside a page."""


SPACES = b' \t\r\n\x0c\x00'
STOPS = SPACES + b'()<>[]{}/%'
ESCAPES = {b'n': b'\n', b'r': b'\r', b't': b'\t', b'b': b'\b', b'f': b'\f'}
END = object()


class Reader:
    """Reads PDF values one at a time from bytes."""

    def __init__(self, data, position=0):
        self.data, self.position = data, position

    def skip_space(self):
        data = self.data
        while self.position < len(data):
            if data[self.position] in SPACES:
                self.position += 1
            elif data[self.position] == 37:                     # a % comment
                while self.position < len(data) and data[self.position] not in b'\r\n':
                    self.position += 1
            else:
                return

    def word(self):
        start = self.position
        while self.position < len(self.data) and self.data[self.position] not in STOPS:
            self.position += 1
        return self.data[start:self.position]

    def value(self):
        self.skip_space()
        data, start = self.data, self.position
        if start >= len(data):
            return END
        first = data[start:start + 1]
        if data[start:start + 2] == b'<<':
            self.position += 2
            pairs = self.until(b'>>')
            return dict(zip(pairs[::2], pairs[1::2]))
        if first == b'[':
            self.position += 1
            return self.until(b']')
        if first == b'<':
            end = data.index(b'>', start)
            self.position = end + 1
            digits = re.sub(rb'\s', b'', data[start + 1:end])
            return bytes.fromhex((digits + b'0' * (len(digits) % 2)).decode())
        if first == b'(':
            return self.text()
        if first == b'/':
            self.position += 1
            return Name(self.word().decode('latin-1'))
        word = self.word()
        if not word:
            raise ValueError('unexpected %r in the PDF' % first)
        if word[0] in b'0123456789+-.':
            number = float(word) if b'.' in word else int(word)
            pointer = re.compile(rb'\s+\d+\s+R(?![A-Za-z])').match(data, self.position)
            if pointer and isinstance(number, int):
                self.position = pointer.end()
                return Ref(number)
            return number
        return {b'true': True, b'false': False, b'null': None}.get(
            word, Operator(word.decode('latin-1')))

    def until(self, closer):
        values = []
        while True:
            self.skip_space()
            if self.data.startswith(closer, self.position):
                self.position += len(closer)
                return values
            value = self.value()
            if value is END:
                raise ValueError('the PDF ends inside a list')
            values.append(value)

    def text(self):
        out, depth = b'', 0
        while True:
            byte = self.data[self.position:self.position + 1]
            self.position += 1
            if byte == b'\\':
                code = re.compile(rb'[0-7]{1,3}').match(self.data, self.position)
                if code:
                    self.position = code.end()
                    out += bytes([int(code.group(), 8) & 255])
                    continue
                byte = self.data[self.position:self.position + 1]
                self.position += 1
                out += ESCAPES.get(byte, byte)
                continue
            depth += {b'(': 1, b')': -1}.get(byte, 0)
            if depth == 0:
                return out
            if not byte:
                raise ValueError('the PDF ends inside text')
            if depth > 1 or byte != b'(':
                out += byte


class Objects:
    """Every object in the file, by number."""

    def __init__(self, data):
        self.found = {}
        reader = Reader(data)
        heading = re.compile(rb'(\d+)\s+\d+\s+obj')
        while True:
            match = heading.search(data, reader.position)
            if not match:
                break
            reader.position = match.end()
            value = reader.value()
            stream = re.compile(rb'\s*stream\r?\n').match(data, reader.position)
            if stream:
                size = value['Length']
                if isinstance(size, Ref):
                    size = data.index(b'endstream', stream.end()) - stream.end()
                raw = data[stream.end():stream.end() + size]
                reader.position = stream.end() + size
                value = (value, raw)
                if value[0].get('Type') == 'ObjStm':
                    self.unpack(value)
            self.found[int(match.group(1))] = value

    def unpack(self, value):
        details, data = value[0], self.stream(value)
        numbers = Reader(data[:details['First']])
        for _ in range(details['N']):
            number, offset = numbers.value(), numbers.value()
            self.found[number] = Reader(data, details['First'] + offset).value()

    def get(self, value):
        while isinstance(value, Ref):
            value = self.found[int(value)]
        return value

    def stream(self, value):
        details, raw = self.get(value)
        filters = self.get(details.get('Filter', []))
        for name in filters if isinstance(filters, list) else [filters]:
            if name != 'FlateDecode':
                raise ValueError('cannot read %s data' % name)
            raw = zlib.decompress(raw)
        return raw


# ---- Fonts ---------------------------------------------------------------

class Font:
    """Turns the codes in a page into characters and widths."""

    def __init__(self, objects, details):
        details = objects.get(details)
        self.bold = 'Bold' in details.get('BaseFont', '')
        self.characters = {}
        if 'ToUnicode' in details:
            self.read_map(objects.stream(details['ToUnicode']))
        inner = objects.get(objects.get(details['DescendantFonts'])[0])
        self.usual = inner.get('DW', 1000)
        self.widths = {}
        values = [objects.get(value) for value in objects.get(inner.get('W', []))]
        while values:
            first, second = values.pop(0), values.pop(0)
            if isinstance(second, list):
                self.widths.update(enumerate(second, first))
            else:
                self.widths.update(dict.fromkeys(range(first, second + 1), values.pop(0)))

    def read_map(self, data):
        def words(raw):
            return raw.decode('utf-16-be', 'replace')
        reader, waiting = Reader(data), []
        while True:
            value = reader.value()
            if value is END:
                return
            if not isinstance(value, Operator):
                waiting.append(value)
                continue
            if value == 'endbfchar':
                for code, text in zip(waiting[::2], waiting[1::2]):
                    self.characters[int.from_bytes(code, 'big')] = words(text)
            elif value == 'endbfrange':
                for low, high, text in zip(waiting[::3], waiting[1::3], waiting[2::3]):
                    first = int.from_bytes(low, 'big')
                    for step in range(int.from_bytes(high, 'big') - first + 1):
                        if isinstance(text, list):
                            self.characters[first + step] = words(text[step])
                        else:
                            last = int.from_bytes(text[-2:], 'big') + step
                            self.characters[first + step] = words(
                                text[:-2] + last.to_bytes(2, 'big'))
            waiting = []

    def letters(self, data):
        for index in range(0, len(data) - 1, 2):
            code = data[index] << 8 | data[index + 1]
            yield self.characters.get(code, ''), self.widths.get(code, self.usual) / 1000


# ---- Geometry ------------------------------------------------------------

def combine(a, b):
    """The matrix that does a, then b."""
    return (a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3],
            a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3],
            a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5])


def move(matrix, x, y):
    return (matrix[0] * x + matrix[2] * y + matrix[4],
            matrix[1] * x + matrix[3] * y + matrix[5])


def curve_points(p, q, r, s):
    """Points along a curve, close enough together to look smooth."""
    size = sum(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
               for a, b in ((p, q), (q, r), (r, s)))
    steps = max(3, min(40, int(size / 3)))
    for step in range(1, steps + 1):
        t, u = step / steps, 1 - step / steps
        yield tuple(u ** 3 * p[i] + 3 * u * u * t * q[i] + 3 * u * t * t * r[i]
                    + t ** 3 * s[i] for i in (0, 1))


def is_inside(point, lines):
    """Whether a point is inside a shape made of closed lines."""
    x, y = point
    inside = False
    for line in lines:
        for (x1, y1), (x2, y2) in zip(line, line[1:] + line[:1]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                inside = not inside
    return inside


# ---- The page's commands -------------------------------------------------

PAINT = {'S': (0, 1, 0), 's': (0, 1, 1), 'f': (1, 0, 0), 'F': (1, 0, 0),
         'f*': (1, 0, 0), 'B': (1, 1, 0), 'B*': (1, 1, 0), 'b': (1, 1, 1),
         'b*': (1, 1, 1), 'n': (0, 0, 0)}
COLOURS = {'g': 'fill', 'rg': 'fill', 'k': 'fill', 'sc': 'fill', 'scn': 'fill',
           'G': 'stroke', 'RG': 'stroke', 'K': 'stroke', 'SC': 'stroke', 'SCN': 'stroke'}


def to_rgb(values):
    numbers = [value for value in values if isinstance(value, (int, float))]
    if len(numbers) == 1:
        return tuple(numbers * 3)
    if len(numbers) == 3:
        return tuple(numbers)
    if len(numbers) == 4:
        return tuple((1 - n) * (1 - numbers[3]) for n in numbers[:3])
    return None                                       # a pattern or gradient


class Painter:
    """Follows a page's commands and collects what they draw."""

    def __init__(self, objects, printed):
        self.objects, self.printed = objects, printed
        self.state = {'matrix': (1, 0, 0, 1, 0, 0), 'fill': (0, 0, 0),
                      'stroke': (0, 0, 0), 'width': 1, 'dash': (), 'clips': (),
                      'font': None, 'size': 1, 'alpha': 1, 'stroke alpha': 1,
                      'gap': 0, 'word gap': 0, 'rise': 0, 'stretch': 1, 'mode': 0}
        self.fonts = {}

    def run(self, data, resources):
        reader, waiting, saved = Reader(data), [], []
        lines, clip = [], False
        place = line_start = (1, 0, 0, 1, 0, 0)
        resources = self.objects.get(resources) or {}
        while True:
            value = reader.value()
            if value is END:
                return
            if not isinstance(value, Operator):
                waiting.append(value)
                continue
            state, v = self.state, waiting
            waiting = []
            if value == 'q':
                saved.append(dict(state))
            elif value == 'Q':
                self.state = saved.pop()
            elif value == 'cm':
                state['matrix'] = combine(v, state['matrix'])
            elif value == 'w':
                state['width'] = v[0]
            elif value == 'd':
                state['dash'] = tuple(v[0])
            elif value in COLOURS:
                state[COLOURS[value]] = to_rgb(v)
            elif value == 'gs':
                extra = self.objects.get(self.objects.get(resources['ExtGState'])[v[0]])
                state['alpha'] = extra.get('ca', state['alpha'])
                state['stroke alpha'] = extra.get('CA', state['stroke alpha'])
            elif value == 'm':
                lines.append([v])
            elif value == 'l':
                lines[-1].append(v)
            elif value in ('c', 'v', 'y'):
                last = lines[-1][-1]
                if value == 'v':
                    v = list(last) + v
                elif value == 'y':
                    v = v + v[-2:]
                lines[-1] += [list(point) for point in
                              curve_points(last, v[0:2], v[2:4], v[4:6])]
            elif value == 're':
                x, y, w, h = v
                lines.append([[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]])
            elif value == 'h':
                if lines and lines[-1][-1] != lines[-1][0]:
                    lines[-1].append(lines[-1][0])
            elif value in ('W', 'W*'):
                clip = True
            elif value in PAINT:
                self.paint(lines, *PAINT[value])
                if clip:
                    state['clips'] += (self.on_page(lines),)
                lines, clip = [], False
            elif value == 'BT':
                place = line_start = (1, 0, 0, 1, 0, 0)
            elif value == 'Tf':
                state['font'], state['size'] = self.font(resources, v[0]), v[1]
            elif value == 'Tm':
                place = line_start = tuple(v)
            elif value in ('Td', 'TD'):
                place = line_start = combine((1, 0, 0, 1, v[0], v[1]), line_start)
            elif value == 'Tr':
                state['mode'] = v[0]
            elif value == 'Tc':
                state['gap'] = v[0]
            elif value == 'Tw':
                state['word gap'] = v[0]
            elif value == 'Tz':
                state['stretch'] = v[0] / 100
            elif value == 'Ts':
                state['rise'] = v[0]
            elif value == 'Tj':
                place = self.write(v, place)
            elif value == 'TJ':
                place = self.write(v[0], place)
            elif value == 'Do':
                self.draw_form(resources, v[0])

    def font(self, resources, name):
        reference = self.objects.get(resources['Font'])[name]
        if reference not in self.fonts:
            self.fonts[reference] = Font(self.objects, reference)
        return self.fonts[reference]

    def draw_form(self, resources, name):
        form = self.objects.get(self.objects.get(resources['XObject'])[name])
        if form[0].get('Subtype') != 'Form':
            return                                            # a picture
        before, self.state = self.state, dict(self.state)
        self.state['matrix'] = combine(form[0].get('Matrix', (1, 0, 0, 1, 0, 0)),
                                       self.state['matrix'])
        self.run(self.objects.stream(form), form[0].get('Resources', resources))
        self.state = before

    def on_page(self, lines):
        return [[move(self.state['matrix'], *point) for point in line] for line in lines]

    def visible(self, point):
        """Inside every clip, or as good as on its edge."""
        x, y = point
        return all(is_inside(point, clip) or any(
            is_inside((x + dx, y + dy), clip)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)))
            for clip in self.state['clips'])

    def paint(self, lines, fill, stroke, close):
        state = self.state
        if fill and state['fill'] is None and lines:
            points = [point for line in self.on_page(lines) for point in line]
            self.printed.patterned.append(
                (min(x for x, _ in points), min(y for _, y in points),
                 max(x for x, _ in points), max(y for _, y in points)))
        fill = state['fill'] if fill else None
        stroke = state['stroke'] if stroke else None
        lines = [line for line in self.on_page(lines) if len(line) > 1]
        if not lines or (fill is None and stroke is None):
            return
        if close:
            lines = [line if line[0] == line[-1] else line + line[:1] for line in lines]
        m = state['matrix']
        scale = abs(m[0] * m[3] - m[1] * m[2]) ** 0.5
        closed = all(line[0] == line[-1] for line in lines)
        lines = self.clipped(lines, fill)
        if lines:
            self.printed.items.append(Shape(
                lines, closed, fill, stroke, state['width'] * scale,
                tuple(gap * scale for gap in state['dash']),
                state['alpha'] if fill else state['stroke alpha']))

    def clipped(self, lines, fill):
        """Leave out parts of a drawn line that fall outside a clip."""
        if not self.state['clips'] or fill:
            return lines
        kept = []
        for line in lines:
            run = []
            for a, b in zip(line, line[1:]):
                size = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
                steps = max(1, int(size / 1.5))
                for step in range(steps + 1):
                    point = (a[0] + (b[0] - a[0]) * step / steps,
                             a[1] + (b[1] - a[1]) * step / steps)
                    if self.visible(point):
                        if not run or run[-1] != point:
                            run.append(point)
                    elif run:
                        kept.append(run)
                        run = []
            if run:
                kept.append(run)
        return [run for run in kept if len(run) > 1]

    def write(self, parts, place):
        state = self.state
        font, size = state['font'], state['size']
        for part in parts:
            if not isinstance(part, bytes):
                place = combine((1, 0, 0, 1, -part / 1000 * size * state['stretch'], 0), place)
                continue
            for text, width in font.letters(part):
                step = (width * size + state['gap'] +
                        (state['word gap'] if text == ' ' else 0)) * state['stretch']
                full = combine(place, state['matrix'])
                x, y = move(full, 0, state['rise'])
                across = (full[0] ** 2 + full[1] ** 2) ** 0.5
                if text.strip() and state['mode'] != 3 and state['fill']:
                    self.printed.items.append(Letter(
                        text, x, y, size * across, width * size * across,
                        (full[0] / across, full[1] / across), state['fill'], font.bold))
                place = combine((1, 0, 0, 1, step, 0), place)
        return place


def read_pdf(data):
    objects = Objects(data)
    root = next(value for value in objects.found.values()
                if isinstance(value, dict) and value.get('Type') == 'Catalog')
    pages = []

    def visit(value, resources):
        node = objects.get(value)
        resources = node.get('Resources', resources)
        if node['Type'] == 'Pages':
            for child in objects.get(node['Kids']):
                visit(child, resources)
            return
        left, bottom, right, top = objects.get(node['MediaBox'])
        page = Printed((right - left, top - bottom))
        painter = Painter(objects, page)
        painter.state['matrix'] = (1, 0, 0, -1, -left, top)
        contents = objects.get(node['Contents'])
        contents = contents if isinstance(contents, list) else [node['Contents']]
        painter.run(b'\n'.join(objects.stream(item) for item in contents), resources)
        pages.append(page)

    visit(root['Pages'], None)
    return pages