"""Page backgrounds, as small PDFs, and the preview picture.

Role: present · Part of: goodink/paper · Pure

    build_paper(name, size, ground)   one-page PDF: plain, lined, squared or dots
    build_pdf(size, drawing)     one-page PDF from PDF drawing commands
    draw_lines(size, strokes)    PDF commands that print strokes on the paper
    render_page(page, height)    a Pillow image, or None without Pillow
"""
import zlib

# ---- Settings (editable) -------------------------------------------------

LINE_COLOUR = (0.78, 0.84, 0.92)   # red, green, blue from 0 to 1
SQUARE = 14.17                     # squared and dot spacing: 14.17 is 5 mm
LINE_GAP = 22.68                   # lined paper spacing: 22.68 is 8 mm

PAPERS = ('squared', 'lined', 'dots', 'plain')


def _positions(length, gap):
    """Evenly spaced positions, centred so both edges match."""
    count = int(length / gap)
    start = (length - count * gap) / 2
    return [start + gap * index for index in range(count + 1)]


def build_pdf(size, drawing='', ground=(1, 1, 1)):
    width, height = size
    stream = zlib.compress(('%.3f %.3f %.3f rg 0 0 %.2f %.2f re f\n%s' % (
        tuple(ground) + (width, height, drawing))).encode('ascii'))
    objects = [
        b'<</Type/Catalog/Pages 2 0 R>>',
        b'<</Type/Pages/Kids[3 0 R]/Count 1>>',
        ('<</Type/Page/Parent 2 0 R/MediaBox[0 0 %.2f %.2f]/Resources<<>>'
         '/Contents 4 0 R>>' % (width, height)).encode('ascii'),
        b'<</Length %d/Filter/FlateDecode>>stream\n%s\nendstream' %
        (len(stream), stream)]
    out, offsets = b'%PDF-1.4\n', []
    for number, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += b'%d 0 obj%s\nendobj\n' % (number, body)
    table = b''.join(b'%010d 00000 n \n' % offset for offset in offsets)
    return out + (b'xref\n0 5\n0000000000 65535 f \n%strailer<</Size 5/Root 1 0 R>>'
                  b'\nstartxref\n%d\n%%%%EOF\n' % (table, len(out)))


def line_colour(ground):
    """The lines, tinted to sit on the paper's own colour."""
    return tuple(line * part for line, part in zip(LINE_COLOUR, ground))


def build_paper(name, size, ground=(1, 1, 1), clear=()):
    """clear is boxes to leave blank, (left, top, right, bottom) from the top."""
    if name not in PAPERS:
        raise ValueError('paper is one of: ' + ', '.join(PAPERS))
    width, height = size
    colour = '%.3f %.3f %.3f' % line_colour(ground)
    commands = ['0.6 w %s RG' % colour]
    if name == 'lined':
        commands += ['0 %.2f m %.2f %.2f l S' % (y, width, y)
                     for y in _positions(height, LINE_GAP)[1:-1]]
    elif name in ('squared', 'dots'):
        across, down = _positions(width, SQUARE), _positions(height, SQUARE)
        if name == 'squared':
            commands += ['%.2f 0 m %.2f %.2f l S' % (x, x, height) for x in across]
            commands += ['0 %.2f m %.2f %.2f l S' % (y, width, y) for y in down]
        else:
            # A dashed line with round ends draws a whole row of dots at once.
            commands.append('1 J 1.6 w [0 %.2f] 0 d' % SQUARE)
            commands += ['%.2f %.2f m %.2f %.2f l S' %
                         (across[0], y, across[-1] + 1, y) for y in down]
    commands += ['%.3f %.3f %.3f rg %.2f %.2f %.2f %.2f re f' % (
        tuple(ground) + (a, height - d, c - a, d - b)) for a, b, c, d in clear]
    return build_pdf(size, '\n'.join(commands), ground)


def build_patches(size, boxes, gap, ground=(1, 1, 1)):
    """Plain paper with dots only inside boxes, (left, top, right, bottom)
    from the top of the page, for writing an answer in."""
    commands = ['%.3f %.3f %.3f RG 1 J 1.3 w [0 %.2f] 0 d' % (line_colour(ground) + (gap,))]
    for left, top, right, bottom in boxes:
        y = top + gap / 2
        while y < bottom:
            commands.append('%.2f %.2f m %.2f %.2f l S' % (
                left + gap / 2, size[1] - y, right, size[1] - y))
            y += gap
    return build_pdf(size, '\n'.join(commands), ground)


def draw_lines(size, strokes):
    commands = ['1 J 1 j']
    for stroke in strokes:
        points = ['%.2f %.2f' % (x, size[1] - y) for x, y in stroke.points]
        points = points if len(points) > 1 else points * 2
        commands.append('%.3f %.3f %.3f RG %.2f w %s m %s l S' % (
            tuple(stroke.colour) + (stroke.width, points[0],
                                    ' l '.join(points[1:]))))
    return '\n'.join(commands)


def render_page(page, height=842):
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    sharp = 2                           # draw double size, then shrink
    scale = height * sharp / page.size[1]
    width = round(page.size[0] * scale)
    image = Image.new('RGB', (width, height * sharp),
                      tuple(int(value * 255) for value in page.ground))
    draw = ImageDraw.Draw(image)
    line = tuple(int(value * 255) for value in line_colour(page.ground))
    if page.paper in ('squared', 'lined'):
        gap = SQUARE if page.paper == 'squared' else LINE_GAP
        for y in _positions(page.size[1], gap):
            draw.line([(0, y * scale), (width, y * scale)], line, 1)
        if page.paper == 'squared':
            for x in _positions(page.size[0], gap):
                draw.line([(x * scale, 0), (x * scale, height * sharp)], line, 1)
    if page.paper == 'dots':
        spot = max(1, 0.8 * scale)
        for y in _positions(page.size[1], SQUARE):
            for x in _positions(page.size[0], SQUARE):
                draw.ellipse([x * scale - spot, y * scale - spot,
                              x * scale + spot, y * scale + spot], line)
    for stroke in page.strokes:
        colour = tuple(int(255 * value) for value in stroke.colour)
        if stroke.highlighter:
            colour = tuple((value + 255) // 2 for value in colour)
        points = [(x * scale, y * scale) for x, y in stroke.points]
        thick = max(1, round(stroke.width * scale))
        if len(points) > 1:
            draw.line(points, colour, thick, joint='curve')
        for x, y in (points[0], points[-1]):
            draw.ellipse([x - thick / 2, y - thick / 2,
                          x + thick / 2, y + thick / 2], colour)
    return image.resize((width // sharp, height), Image.BILINEAR)