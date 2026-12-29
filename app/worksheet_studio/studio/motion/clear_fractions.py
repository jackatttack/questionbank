"""Show a multiplier on each term, then account for every copy.

Role: present · Part of: worksheet_studio/motion · Pure

Two positive x terms and a positive integer total. Cancel only exact
matching denominators. The author chooses the order of clearing them.
"""
from PIL import ImageDraw
from studio.card_ink import FOREST
from .moves import LINE, Working, smooth


def product(term, factor):
    top, _, bottom = term.partition("/")
    if top.endswith("x"):
        value = int(top[:-1] or 1) * factor
        return str(value) + "x" + ("/" + bottom if bottom else "")
    return str(int(top) * factor)


def clear(clip, factor, cancel, other):
    row = dict(clip.row)
    numerator, bottom = row[cancel][0].split("/")
    if bottom != str(factor):
        raise ValueError("Only matching factors cancel")
    caption = "Multiply through by %d" % factor
    clip.hold(caption,1300)
    copies = []
    for key in ("a","b","n"):
        name = key + "_times"
        copies.append(name)
        row[name] = ("× "+str(factor),row[key][1]+76)
        clip.add(clip.draw(caption,row,copies,footer="Every term"),380)
    clip.add(clip.draw(caption,row,copies,footer="Every term"),900)

    name = cancel+"_times"
    x = row[cancel][1]
    label = "Cancel the two %ds" % factor
    for i in range(1,7):
        image = clip.draw(label,row,copies+[cancel])
        pen = ImageDraw.Draw(image)
        for cx,cy in ((x,LINE+26),(row[name][1]+17,LINE)):
            pen.line((cx-16,cy+17,cx-16+32*i/6,cy+17-34*i/6),
                     fill="#"+FOREST,width=3)
        clip.add(image,1000 if i==6 else 70)
    del row[name]
    copies.remove(name)
    for i in range(1,7):
        row[cancel] = (numerator,x,LINE-26*(1-smooth(i/6)))
        clip.add(clip.draw(label,row,copies),650 if i==6 else 70)

    row[cancel] = (numerator,x)
    for key in (other,"n"):
        name = key+"_times"
        term,x = row[key]
        result = product(term,factor)
        if key == "n":
            label = "%s × %d" % (term,factor)
        elif "/" in term:
            label = "Multiply the numerator"
        else:
            label = "Multiply the x term"
        clip.add(clip.draw(label,row,copies),650)
        for i in range(1,10):
            t = smooth(i/10)
            row[name] = ("× "+str(factor),x+76*(1-t),LINE-(26 if "/" in term else 0)*t)
            clip.add(clip.draw(label,row,copies,{name:1-.73*t}),80)
        del row[name]
        copies.remove(name)
        row[key] = (result,x)
        if key == "n":
            label += " = "+result
        clip.add(clip.draw(label,row,copies+[key]),1100)
    clip.row = row
    clip.hold("One denominator left" if "/" in row[other][0] else "Get it on one line",1400)


def fractions(hand, first, second, total):
    if not (2 <= first <= 9 and 2 <= second <= 9 and 0 < total < 100):
        raise ValueError("Use two single-digit denominators and a small total")
    number = first*second*total
    coefficient = first+second
    if coefficient > 9 or number > 999 or number % coefficient:
        raise ValueError("This layout needs a small coefficient and exact division")
    clip = Working(hand,dict(a=("x/"+str(first),51),sign=("+",191),
                             b=("x/"+str(second),245),eq=("=",382),n=(str(total),448)))
    clear(clip,second,"b","a")
    clear(clip,first,"a","b")
    # Close up the space previously used for the three multipliers.
    for i in range(1,9):
        t = smooth(i/8)
        row = {k:(piece[0],piece[1]+(end-piece[1])*t)
               for (k,piece),end in zip(clip.row.items(),(105,165,226,300,430))}
        clip.add(clip.draw("Get it on one line",row),80)
    clip.row = dict(a=row["a"],b=("+ "+row["b"][0],207),eq=row["eq"],n=row["n"])
    clip.combine(("a","b"),dict(term=(str(coefficient)+"x",177),eq=row["eq"],
                 n=row["n"]),"term","Combine like terms")
    clip.divide(coefficient,number,number//coefficient)
    return clip
