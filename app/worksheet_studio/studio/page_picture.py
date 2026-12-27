"""Finished pages, such as teaching cards, inside a printed PDF.

Role: present · Part of: worksheet_studio · Pure

    source(pictures)     the Typst for these SVG pages, one to a sheet

They have no header or footer, and the page numbers skip them.
"""
import json

# Card paper is a hair wider than A4 is, so the picture is fitted to the page.
PAGE = ('#page(paper:"a4",margin:0pt,header:none,footer:none)'
        '[#place(top+left,image(bytes(%s),format:"svg",width:100%%,'
        'height:100%%,fit:"stretch"))#counter(page).update(n => n - 1)]')


def source(pictures):
    return "\n".join(PAGE % json.dumps(svg) for svg in pictures)
