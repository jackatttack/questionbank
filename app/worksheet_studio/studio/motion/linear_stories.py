"""Selected Linear Equations cards and an independent worked question.

Role: clean · Part of: worksheet_studio/motion · Pure

Only the named forms are supported. Check the original question before
using an authored animation with a card or regenerated example.
"""
from questionbank import linear_ladder
from .moves import Working
from .clear_fractions import fractions

QUESTIONS = {
    "two_moves": "4x + 19 = 43",
    "both_sides": "5x = 2x + 36",
    "two_fractions": "x/3 + x/4 = 14",
}


def collect(hand, a, b, total, constant_first=False):
    if not 1 <= b < a <= 9 or not 1 <= total <= 99 or total % (a-b):
        raise ValueError("Use single digit coefficients and a positive exact quotient")
    common = dict(a=(str(a)+"x",121),eq=("=",300),b=(str(b)+"x",390))
    moved = dict(common,n=("+ "+str(total),495))
    if constant_first:
        clip = Working(hand,dict(common,n=("− "+str(total),212)))
        clip.cross("n",moved,"Move %s over" % total)
    else:
        clip = Working(hand,moved)
    left = dict(common,b=("− "+str(b)+"x",213),n=(str(total),430))
    clip.cross("b",left,"Move %sx over" % b)
    clip.combine(("a","b"),dict(term=(str(a-b)+"x",177),eq=("=",300),
                 n=left["n"]),"term","Combine like terms")
    clip.divide(a-b,total,total//(a-b))
    return clip


def story(hand, key, question):
    if question != QUESTIONS[key]:
        raise ValueError("Review the changed example for "+key)
    if key == "both_sides":
        return collect(hand,5,2,36)
    if key == "two_moves":
        fixed = dict(a=("4x",177),eq=("=",300))
        clip = Working(hand,dict(fixed,a=("4x",114),b=("+ 19",213),n=("43",386)))
        clip.cross("b",dict(fixed,n=("43",386),b=("− 19",492)),"Move 19 over")
        clip.combine(("n","b"),dict(fixed,n=("24",430)),"n","Combine the numbers")
        clip.divide(4,24,6)
        return clip
    return fractions(hand,3,4,14)


def example(hand):
    question = list(linear_ladder.sections(0))[7][1][0]
    equation = question["equation"]
    a = int(equation["reduced_left"]["coefficient"])
    b = int(equation["reduced_right"]["coefficient"])
    n = -int(equation["reduced_left"]["constant"])
    if (question["expression"] != f"{a}x - {n} = {b}x" or
            int(equation["solution"]["value"])*(a-b) != n):
        raise ValueError("Stage 8 example has changed")
    return question["expression"], collect(hand,a,b,n,True)
