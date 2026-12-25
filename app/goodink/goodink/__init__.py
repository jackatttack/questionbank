"""goodink: make real GoodNotes ink from Python.

Role: contracts · Part of: goodink · Pure

    from goodink import Page, Stroke, write_text, write_document
    page = Page('squared')
    write_text(page, 'x = frac{-b ± sqrt{b^2 - 4ac}}{2a}', 40, 40)
    write_document('formula.goodnotes', 'Formula', [page])
"""
from .document import read_document, write_document
from .hand import Hand, load_hand, my_hand, write_text
from .ink import A4, Page, Stroke

__all__ = ['A4', 'Hand', 'Page', 'Stroke', 'load_hand', 'my_hand',
           'read_document', 'write_document', 'write_text']