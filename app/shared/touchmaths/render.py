"""touchmaths pictures of Typst PDFs: question cards, and whole sheets with tap targets.

Role: render · Part of: touchmaths/render

    card_pictures(source)   Typst with a page per question -> one PNG per page
    sheet_pages(pdf_path)   a sheet's PDF -> its pages as PNGs, each with the
                            rectangles of its links (Teach's tm:q/<n> taps)

Typst makes the PDF, PDFKit draws each page and reads its link annotations,
and everything is cached in a folder named after the source or the PDF's
bytes, so a sheet opened twice is drawn once.
"""
import base64
import ctypes
import hashlib
import json
import os
import tempfile

from touchmaths import kits
from touchmaths.clipboard import save_png

# ---- Settings (editable) ----
CACHE_FOLDER = os.path.join(tempfile.gettempdir(), 'touchmaths_cards')
DONE_FILE = 'pages.txt'
SHEET_FILE = 'sheet.json'
PIXELS_PER_POINT = 3.5          # card sharpness: Copy uses 2.5; cards are zoomed on the Sheet tab
SHEET_PIXELS_PER_POINT = 2.5    # whole A4 pages: about 1490 pixels wide
# ---- End settings ----


def source_key(source):
    text = '%s|%g' % (source, PIXELS_PER_POINT)
    return hashlib.sha1(text.encode('utf-8')).hexdigest()[:16]


# ---- Cards ------------------------------------------------------------------
def card_pictures(source):
    """Paths of one PNG per page of the Typst source, drawn once and cached."""
    folder = os.path.join(CACHE_FOLDER, source_key(source))
    cached = _cached(folder)
    if cached:
        return cached
    os.makedirs(folder, exist_ok=True)
    pdf_path = os.path.join(folder, 'cards.pdf')
    with open(pdf_path, 'wb') as handle:
        handle.write(kits.typst().compile(source))
    names = []
    for index, (_page, image, _size) in enumerate(_pages(pdf_path, PIXELS_PER_POINT)):
        name = 'card_%03d.png' % (index + 1)
        save_png(image, os.path.join(folder, name))
        names.append(name)
    with open(os.path.join(folder, DONE_FILE), 'w') as handle:
        handle.write('\n'.join(names) + '\n')
    return [os.path.join(folder, name) for name in names]


def _cached(folder):
    done = os.path.join(folder, DONE_FILE)
    if not os.path.exists(done):
        return None
    with open(done) as handle:
        paths = [os.path.join(folder, line.strip()) for line in handle if line.strip()]
    if paths and all(os.path.exists(path) for path in paths):
        return paths
    return None


def page_images(path):
    """Each page of the PDF as a UIImage, in order (card sharpness)."""
    for _page, image, _size in _pages(path, PIXELS_PER_POINT):
        yield image


# ---- Sheets with tap targets ---------------------------------------------------
def sheet_pages(pdf_path, prefix='tm:q/'):
    """The sheet's pages: [{'image': png path, 'width': pt, 'height': pt,
    'taps': [{'n': 3, 'left': %, 'top': %, 'width': %, 'height': %}]}].
    Taps come from link annotations whose URL starts with prefix; a link
    split over lines becomes one rectangle around all its pieces."""
    with open(pdf_path, 'rb') as handle:
        digest = hashlib.sha1(handle.read() + b'|%g' % SHEET_PIXELS_PER_POINT).hexdigest()[:16]
    folder = os.path.join(CACHE_FOLDER, 'sheet_' + digest)
    record = os.path.join(folder, SHEET_FILE)
    if os.path.exists(record):
        with open(record, encoding='utf-8') as handle:
            pages = json.load(handle)
        if all(os.path.exists(page['image']) for page in pages):
            return pages
    os.makedirs(folder, exist_ok=True)
    pages = []
    for index, (page, image, size) in enumerate(_pages(pdf_path, SHEET_PIXELS_PER_POINT)):
        path = os.path.join(folder, 'page_%03d.png' % (index + 1))
        save_png(image, path)
        pages.append({'image': path, 'width': size[0], 'height': size[1],
                      'taps': _taps(page, size, prefix)})
    with open(record, 'w', encoding='utf-8') as handle:
        json.dump(pages, handle)
    return pages


def _taps(page, size, prefix):
    from objc_util import CGRect
    page_box = page.boundsForBox_(1, restype=CGRect, argtypes=[ctypes.c_long])
    width, height = size
    boxes = {}
    annotations = page.annotations()
    for index in range(int(annotations.count()) if annotations else 0):
        annotation = annotations.objectAtIndex_(index)
        url = _url_of(annotation)
        if not url or not url.startswith(prefix):
            continue
        try:
            number = int(url[len(prefix):])
        except ValueError:
            continue
        bounds = annotation.bounds(restype=CGRect, argtypes=[])
        left = bounds.origin.x - page_box.origin.x
        bottom = bounds.origin.y - page_box.origin.y
        box = (left, bottom, left + bounds.size.width, bottom + bounds.size.height)
        if number in boxes:
            old = boxes[number]
            box = (min(old[0], box[0]), min(old[1], box[1]), max(old[2], box[2]), max(old[3], box[3]))
        boxes[number] = box
    return [{'n': number,
             'left': round(100.0 * x0 / width, 3),
             'top': round(100.0 * (height - y1) / height, 3),
             'width': round(100.0 * (x1 - x0) / width, 3),
             'height': round(100.0 * (y1 - y0) / height, 3)}
            for number, (x0, y0, x1, y1) in sorted(boxes.items())]


def _url_of(annotation):
    url = None
    if annotation.respondsToSelector_('URL'):
        url = annotation.URL()
    if url is None and annotation.respondsToSelector_('action'):
        action = annotation.action()
        if action is not None and action.respondsToSelector_('URL'):
            url = action.URL()
    return str(url.absoluteString()) if url is not None else None


# ---- PDFKit -----------------------------------------------------------------------
def _pages(path, pixels_per_point):
    """(PDFPage, UIImage, (width, height) in points) for each page, in order."""
    from objc_util import CGRect, CGSize, ObjCClass, ObjCInstance
    ObjCClass('NSBundle').bundleWithPath_('/System/Library/Frameworks/PDFKit.framework').load()
    document = ObjCClass('PDFDocument').alloc().initWithURL_(ObjCClass('NSURL').fileURLWithPath_(path))
    if document is None or int(document.pageCount()) < 1:
        raise RuntimeError('Typst made a PDF that PDFKit cannot open')
    for index in range(int(document.pageCount())):
        page = document.pageAtIndex_(index)
        bounds = page.boundsForBox_(1, restype=CGRect, argtypes=[ctypes.c_long])
        width = int(round(bounds.size.width * pixels_per_point))
        height = int(round(bounds.size.height * pixels_per_point))
        pointer = page.thumbnailOfSize_forBox_(CGSize(width, height), 1,
                                              argtypes=[CGSize, ctypes.c_long], restype=ctypes.c_void_p)
        if not pointer:
            raise RuntimeError('PDFKit drew no picture of page %d' % (index + 1))
        yield page, ObjCInstance(pointer), (float(bounds.size.width), float(bounds.size.height))


def data_uri(path):
    """The PNG as a data: URI, for an <img> in a web page."""
    with open(path, 'rb') as handle:
        return 'data:image/png;base64,' + base64.b64encode(handle.read()).decode('ascii')