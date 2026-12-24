"""Common page styling for flowing teaching worksheets and preview cards.

Role: present · Part of: worksheet_studio/rendering · Pure

Preserves the established Ivory page dimensions, footer, heading
spacing and teaching grade note. Titles are supplied by each topic.
"""

from . import teaching_margin


def page_style(cards, title):
    if cards:
        return """
#set page(
 width:286pt,height:auto,
 margin:(x:9pt,top:6pt,bottom:14pt),
 fill:cream,
)
#set text(size:13pt)
"""
    return """
#set page(
 paper:"a4",
 margin:(left:20mm,right:10mm,top:15mm,bottom:17mm),
 fill:cream,
 footer:context [
  #set text(size:9pt,fill:forest)
  %s   ·   QuestionBank
  #h(1fr)
  #counter(page).display("1 / 1",both:true)
 ],
)
""" % title


def within(pages, stages):
    """Only the stages from first to last of each page. None keeps all."""
    if not stages:
        return pages
    first, last = stages
    total = max(stage for page in pages for stage in page)
    if not 1 <= first <= last <= total:
        raise ValueError("Stage range outside the ladder")
    kept = [tuple(stage for stage in page if first <= stage <= last)
            for page in pages]
    return [page for page in kept if page]


def heading(seed, key, grades, title):
    parts = [
        '#text(9pt,fill:rust,weight:"bold")[QUESTIONBANK   /   GCSE MATHEMATICS'
        '#h(1fr)%s   /   SET %s]' % ("ANSWERS" if key else "PRACTICE",
                                    seed or "A"),
        "#v(7pt)",
        "#line(length:100%,stroke:1pt+forest)",
        "#v(9pt)",
        '#text(23pt,fill:forest,weight:"bold")[%s]' % title,
    ]
    if grades and not key:
        parts[-1] += "#h(1fr)" + teaching_margin.grade_note()
    parts.append("#v(16pt)")
    return "\n".join(parts)