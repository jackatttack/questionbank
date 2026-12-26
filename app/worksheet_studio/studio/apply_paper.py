"""One write-on Apply sheet or its separate explanation page.

Role: present · Part of: worksheet_studio/facts · Pure

Use the reader's set and question order. The student source contains
only the questions, even when an explanation was open on screen.
"""

import json

from questionbank import reasoning
from questionbank.worksheet_plans import LEVELS
from . import paper


LAYOUT = r"""
#set page(paper: "a4", margin: 16mm, fill: cream,
  footer: text(9pt, fill: forest)[QuestionBank #h(1fr) #topic · #edition])
#set par(leading: 5pt, spacing: 0pt)
#let task(label, question, answer: none) = block(width: 100%, height: 209pt)[
  #line(length: 100%, stroke: .65pt + pale)
  #v(9pt)
  #text(10pt, fill: rust, tracking: .65pt, weight: "bold", upper(label))
  #v(8pt)
  #text(14pt, question)
  #v(11pt)
  #if answer == none {
    work(7)
  } else {
    block(width: 100%, fill: rgb("#edf3e9"), inset: 11pt, radius: 4pt,
      text(12.5pt, fill: forest, answer))
  }
]
#text(10pt, weight: "bold", fill: rust, tracking: .7pt, upper(edition))
#h(1fr)
#if student { text(10pt, fill: forest)[Name #h(5pt) #box(width: 110pt, line(length: 100%, stroke: .6pt + pale))] }
#v(10pt)
#text(24pt, weight: "bold", fill: forest, topic)
#v(10pt)
#if student [Show how you know. Give a reason for each answer.] else [
  Ask for a first step before showing the explanation.]
#v(16pt)
"""


def source(row, number, answers=False):
    if number not in (1, 2):
        raise ValueError("Choose Apply set 1 or 2.")
    edition = "Apply " + ("A" if number == 1 else "B")
    if answers:
        edition += " · Explanations"
    parts = [paper.STYLE, "#let topic = " + json.dumps(row["title"], ensure_ascii=False),
             "#let edition = " + json.dumps(edition, ensure_ascii=False),
             "#let student = " + ("false" if answers else "true"), LAYOUT]
    for level, label in zip(LEVELS, reasoning.LABELS):
        question, answer = reasoning.discussion(row["key"], level, number)
        shown = ", answer: " + json.dumps(answer, ensure_ascii=False) if answers else ""
        parts.append('#task("%s", %s%s)' % (
            label, json.dumps(question, ensure_ascii=False), shown))
    return "\n".join(parts)
