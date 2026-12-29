"""Write and read whole .goodnotes documents.

Role: store, gather · Part of: goodink/document · Pure

    write_document(path, title, pages)   [Page, ...] -> a .goodnotes file
    read_document(path)                  -> ([Page, ...], [problem, ...])

A .goodnotes file is a zip. The ink of each page is in notes/, the paper is
a PDF in attachments/, and index.events.pb is a diary of how the document
was made. GoodNotes rebuilds the document by replaying that diary, so
_build_events writes the same entries the app writes for a new notebook.
"""
import base64
import io
import os
import zipfile

from . import codec, ink, paper

# ---- Rules (do not tune) -------------------------------------------------

DEFAULT_ID = '5A53E89E-F4C2-4548-8DD3-E9DF9FB4592E'   # same in every file seen
PAPER_COLOURS = bytes.fromhex(
    '0a2e122c0a140ddedd5d3f15dedd5d3f1ddedd5d3f250000803f'
    '12140d0000803f150000803f1d0000803f250000803f')
EMPTY_SEARCH = bytes.fromhex('0410011a00')
PLAIN_JPEG = base64.b64decode(
    '/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDABALDA4MChAODQ4SERATGCgaGBYWGDEjJR0oOj'
    'M9PDkzODdASFxOQERXRTc4UG1RV19iZ2hnPk1xeXBkeFxlZ2P/2wBDARESEhgVGC8aGi9j'
    'QjhCY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2NjY2'
    'P/wAARCAAiABgDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL'
    '/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0f'
    'AkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1'
    'dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1N'
    'XW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQF'
    'BgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRob'
    'HBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVm'
    'Z2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExc'
    'bHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD0CiiigAoo'
    'ooAKKKKACiiigAooooAKKKKAP//Z')


def _order_key(index):
    """Page order: GoodNotes sorts pages by this text."""
    return '43%04d' % (index + 1)


def _build_events(title, sheets, maker, assets=None):
    """The diary. sheets is a list of dicts made by write_document."""
    document, entries = maker.new_id(), []

    def stamped(value=b''):
        """A value with an edit stamp beside it."""
        return (codec.field_bytes(1, value) if value else b'') + \
            codec.field_bytes(2, maker.clock())

    def add(kind, about, before, between=b'', after=b'', device_at=13, schema_at=None):
        body = (before + codec.field_double(10, maker.now) +
                codec.field_bytes(11, maker.new_id()) + between +
                codec.field_int(device_at, maker.device) +
                codec.field_int(device_at + 1, maker.next_sequence()) + after +
                codec.field_int(schema_at or device_at + 2, ink.SCHEMA))
        entries.append([codec.field_bytes(1, about), codec.field_bytes(kind, body)])

    in_document = codec.field_bytes(1, document)
    add(30, document,                                           # new document
        in_document + codec.field_bytes(2, stamped(title)) +
        codec.field_bytes(3, stamped(DEFAULT_ID)) +
        codec.field_bytes(6, stamped('P')) +
        codec.field_bytes(7, stamped(DEFAULT_ID)) + codec.field_bytes(9, 'auto'),
        after=codec.field_bytes(17, b'') + codec.field_bytes(18, b'') +
        codec.field_bytes(19, stamped()), schema_at=20)
    papers = {}
    for sheet in sheets:
        pdf_id = sheet['pdf_id']
        if pdf_id not in papers:
            papers[pdf_id] = maker.new_id()
            add(6, pdf_id,                                      # paper file
                codec.field_bytes(1, pdf_id) + codec.field_bytes(2, pdf_id) +
                codec.field_int(5, len(sheet['pdf'])) + codec.field_bytes(6, document),
                codec.field_bytes(12, codec.field_int(1, 1) + codec.field_int(2, 1)),
                device_at=14)
            width, height = sheet['page'].size
            add(2, papers[pdf_id],                              # paper style
                in_document + codec.field_bytes(2, papers[pdf_id]) +
                codec.field_bytes(4, pdf_id) + codec.field_int(5, 1) +
                codec.field_int(6, 1) +
                codec.field_bytes(8, codec.field_float(1, width * ink.UNITS) +
                                  codec.field_float(2, height * ink.UNITS)) +
                codec.field_bytes(9, maker.new_id() + '_a4_1_2 - White'),
                codec.field_bytes(12, stamped()) + codec.field_bytes(13, stamped()),
                codec.field_bytes(17, codec.field_int(1, 1) +
                                  codec.field_bytes(2, maker.clock())) +
                codec.field_bytes(19, stamped()), device_at=15, schema_at=21)
    for asset, data in (assets or {}).items():
        add(6, asset, codec.field_bytes(1, asset) + codec.field_bytes(2, asset) +
            codec.field_int(5, len(data)) + codec.field_bytes(6, document),
            codec.field_bytes(12, b""), device_at=14)
    for index, sheet in enumerate(sheets):
        add(54, sheet['page_id'],                               # new page
            in_document + codec.field_bytes(2, sheet['page_id']) +
            codec.field_bytes(3, stamped(papers[sheet['pdf_id']])) +
            codec.field_bytes(4, stamped(_order_key(index))))
        entries[-1][1] = _extend_body(entries[-1][1], codec.field_bytes(
            17, stamped(PAPER_COLOURS)))
    for sheet in sheets:
        add(105, sheet['ink_id'],                               # search entry
            codec.field_int(1, 1) + codec.field_bytes(2, document) +
            codec.field_bytes(4, sheet['ink_id']) + codec.field_bytes(6, 'auto'))
    add(10, document, in_document +                             # page to open at
        codec.field_bytes(2, sheets[0]['page_id']) +
        codec.field_bytes(3, 'PagingViewServiceUpdater:' + maker.new_id()))
    for sheet in sheets:
        if sheet['ink']:
            add(102, sheet['ink_id'], codec.field_bytes(1, sheet['ink_id']))
            entries[-1][1] = _extend_body(entries[-1][1],       # page has ink
                                          codec.field_bytes(16, document))
    return b''.join(codec.record(about + body) for about, body in entries)


def _extend_body(entry, extra):
    """Add a last field inside an entry's body."""
    (kind, (body,)), = codec.parse_message(entry).items()
    return codec.field_bytes(kind, body + extra)


def _thumbnail(page):
    image = paper.render_page(page, height=499)
    if image is None:
        return PLAIN_JPEG
    out = io.BytesIO()
    image.save(out, 'JPEG', quality=80)
    return out.getvalue()


def write_document(path, title, pages, seed=None, backup_recipe=False,
                   thumbnail=None, placements=None):
    """Write pages to path and return the path.

    placements optionally supplies one list of ((x,y,width,height), GIF)
    pairs per page. The default path has no dependency on image encoding.
    thumbnail is JPEG bytes for the shelf. Without it the first page's ink is
    drawn, which cannot show a page whose paper is a PDF.

    backup_recipe adds the optional search files that some GoodNotes
    versions write. Use it only if a normal document will not open.
    """
    if not pages:
        raise ValueError('a document needs at least one page')
    maker, sheets, pdf_ids = ink.Maker(seed), [], {}
    for page in pages:
        pdf = page.paper if isinstance(page.paper, bytes) else \
            paper.build_paper(page.paper, page.size, page.ground)
        page_id, ink_id = maker.page_ids()
        sheets.append({
            'page': page, 'pdf': pdf, 'page_id': page_id, 'ink_id': ink_id,
            'pdf_id': pdf_ids.setdefault((pdf, page.size), maker.new_id()),
            'ink': b''.join(ink.stroke_records(stroke, maker)
                            for stroke in page.strokes)})
    pdfs = {sheet['pdf_id']: sheet['pdf'] for sheet in sheets}

    assets = {}
    if placements is not None:
        if len(placements) != len(sheets):
            raise ValueError("Supply one placement list per page")
        from . import pictures
        for sheet, items in zip(sheets, placements):
            sheet["ink"] += pictures.encode(sheet["page"], items, maker, assets)

    def index(folder, names):
        return b''.join(codec.record(codec.field_bytes(1, name) +
                                     codec.field_bytes(2, folder + name))
                        for name in names)

    members, searchable = [], []
    if backup_recipe:
        searchable = list(pdfs) + [sheet['ink_id'] for sheet in sheets]
        members.append(('document.info.pb', b''))
    members += [('index.search.pb', index('search/', searchable)),
                ('index.notes.pb', index('notes/', [s['ink_id'] for s in sheets]))]
    members += [('search/' + name, EMPTY_SEARCH) for name in searchable]
    members += [('notes/' + s['ink_id'], s['ink']) for s in sheets]
    members += [('index.events.pb', _build_events(title, sheets, maker, assets)),
                ('thumbnail.jpg', thumbnail or _thumbnail(pages[0])),
                ('index.attachments.pb', index('attachments/', list(pdfs) + list(assets)))]
    members += [('attachments/' + name, pdf) for name, pdf in pdfs.items()]
    members += [('attachments/' + key, data) for key, data in assets.items()]
    schema = 35 if assets else (25 if backup_recipe else 24)
    members.append(('schema.pb', codec.field_int(1, schema)))

    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as archive:
        for name, data in members:
            archive.writestr(name, data)
    return path


# ---- Reading -------------------------------------------------------------


def _page_details(events):
    """From the diary: {ink id prefix: (order key, paper size)}, and the
    prefixes of deleted pages. A prefix is the id without its last part,
    which is the bit that differs between a page and its ink."""
    sizes, chosen, order, deleted = {}, {}, {}, set()
    for message in codec.split_records(events):
        fields = codec.parse_message(message)
        kind = next((number for number in fields if number != 1), None)
        if kind not in (2, 54, 55, 3, 56):
            continue
        body = codec.parse_message(fields[kind][0])
        if kind == 2:
            size = codec.parse_message(body[8][0])
            sizes[body[2][0]] = (size[1][0] / ink.UNITS, size[2][0] / ink.UNITS)
            continue
        prefix = body[2][0][:23]
        if kind == 56:
            deleted.add(prefix)
        if kind in (54, 3):             # made on, or changed to, this paper
            chosen[prefix] = codec.parse_message(body[3][0]).get(1, [b''])[0]
        if kind in (54, 55):            # made at, or moved to, this place
            order[prefix] = codec.parse_message(
                body[4 if kind == 54 else 3][0]).get(1, [b''])[0]
    return {prefix: (order[prefix], sizes.get(chosen.get(prefix), ink.A4))
            for prefix in order}, deleted


def read_document(path):
    """Pages in reading order, plus a list of anything that was skipped."""
    problems, found = [], []
    with zipfile.ZipFile(path) as archive:
        details, deleted = _page_details(archive.read('index.events.pb'))
        listed = codec.split_records(archive.read('index.notes.pb'))
        for position, message in enumerate(listed):
            fields = codec.parse_message(message)
            prefix = fields[1][0][:23]
            if prefix in deleted:
                continue
            key, size = details.get(prefix, (b'', ink.A4))
            strokes = ink.read_strokes(archive.read(fields[2][0].decode()), problems)
            found.append((key, position, ink.Page('plain', size, strokes)))
    return [page for _, _, page in sorted(found, key=lambda row: row[:2])], problems