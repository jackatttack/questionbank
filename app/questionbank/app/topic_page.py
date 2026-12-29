"""What a topic looks like: its ladder, its worksheets and its lesson.

Role: present · Part of: questionbank/app · Pure

    page_html(state)       the whole page, for topic_desk.TopicDesk

Every button sends one command. topic_desk.receive has the list. Turning an
answer or a card over happens in the page itself, so that it is instant and
nothing else moves: both sides are there, one exactly over the other.

A question is tapped through an element that lies over it. The page's picture
and those elements grow together, so a tap lands on the right one at any size,
zoom or turn of the phone. ekTouch ignores a finger that has moved, which is
why a swipe never opens a question.
"""

from html import escape

from questionbank import progression
from studio.theme import CHALK

from . import export_choice

# ---- Settings (editable) -----------------------------------------------

TABS = (("ladder", "Ladder"), ("worksheets", "Worksheets"), ("lesson", "Lesson"))
LEVELS = (("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard"))
SWIPE = 60                   # points across that turn a page

CSS = """
html{padding:0!important;background:#fafaf5}
body{background:#fafaf5!important;margin:0!important;padding:0!important}
.tp,.tp *{box-sizing:border-box}
.tp{--ink:#193c41;--sub:#5b6f69;--edge:#dfe5dc;--gold:#ffd79c;color-scheme:light;
  background:#fafaf5;color:var(--ink);height:100vh;overflow:hidden;display:flex;
  flex-direction:column;font:15px/1.35 -apple-system,system-ui,sans-serif}
.tp [data-topic]{cursor:pointer;-webkit-tap-highlight-color:transparent}
.tp header{background:var(--main);color:#fffef8;padding:13px 16px 0;
  flex:none;z-index:5}
.tp header.low{padding-bottom:12px}
.tp .top{display:flex;align-items:center;justify-content:space-between;
  font-weight:650;font-size:15px}
.tp .top span{padding:6px 8px;margin:-6px -8px}
.tp .top small{font-size:11px;letter-spacing:.8px;font-weight:700;opacity:.92}
.tp h1{font-size:25px;line-height:1.15;font-weight:700;margin:12px 0 0}
.tp h1.long{font-size:20px}
.tp .tabs{display:flex;margin-top:9px}
.tp .tabs span{flex:1;text-align:center;padding:10px 0 11px;font-weight:650;
  color:#fffef8b8;border-bottom:4px solid transparent}
.tp .tabs .on{color:#fffef8;border-color:var(--gold)}
.tp .tools{flex:none;display:flex;align-items:center;gap:6px;padding:7px 12px;min-height:49px;
  background:#fff;color:var(--main);font-weight:650;font-size:14px}
.tp .tools span{padding:8px 7px;border-radius:9px}
.tp .tools .end{margin-left:auto}
.tp .tools .on{background:var(--main);color:#fffef8}
.tp .tools i{font-style:normal;color:var(--sub);font-weight:500}
/* Only the middle moves. On the phone a sticky bar drifts down the page. */
.tp main{flex:1;min-height:0;background:#e9ece6;padding:9px;position:relative;
  overflow:auto;-webkit-overflow-scrolling:touch}
.tp main.paper{background:#fffef8;padding:4px 10px 14px}
.tp .leaf{position:relative;margin:0 auto;max-width:900px}
.tp .leaf img,.tp .leaf svg{display:block;width:100%;height:auto}
.tp .leaf b{position:absolute;border-radius:9px;border:1.5px solid transparent}
.tp .leaf b:active{background:#4f396916;border-color:var(--main)}
.tp .sides{position:relative;margin:0 auto;max-width:620px}
/* A card is all on the screen at once. Its shape is 600 by 840. */
.tp .card{max-width:calc((100vh - 338px) * .714);min-width:250px}
.tp .low~main .card{max-width:calc((100vh - 200px) * .714)}
.tp .sides>div{transition:opacity .22s}
.tp .sides img,.tp .sides svg{display:block;width:100%;height:auto}
.tp .sides .after{position:absolute;top:0;left:0;right:0;opacity:0;pointer-events:none}
.tp .sides .tall{visibility:hidden}
.tp .sides .first{position:absolute;top:0;left:0;right:0}
.tp[data-side="1"] .side1,.tp[data-side="2"] .side2{opacity:1}
.tp .before,.tp[data-side="0"] .only-front,.tp[data-side="1"] .only-back,
.tp[data-side="2"] .only-second{display:inline}
.tp .only-front,.tp .only-back,.tp .only-second{display:none}
.tp footer{background:#fff;border-top:1px solid var(--edge);padding:9px 12px 12px;
  flex:none;z-index:5}
.tp .turn{display:flex;align-items:center;justify-content:space-between;
  color:var(--main);font-weight:600;font-size:14px}
.tp .turn span{padding:5px 18px;font-size:23px;line-height:1.1}
.tp .turn em{font-style:normal}
.tp .motion{display:flex;align-items:center;justify-content:space-between;
  color:var(--main);font-size:14px;font-weight:650;min-height:42px;margin-top:4px}
.tp .motion b{border-radius:14px;padding:5px 13px;background:#eef1ed}
.tp .motion[aria-checked="true"] b{background:var(--main);color:white}
.tp .send{display:flex;gap:8px;margin-top:8px}
.tp .kind{display:flex;background:#eef1ed;border-radius:11px;padding:3px;
  font-weight:650;font-size:13.5px}
.tp .kind span{padding:12px 9px;border-radius:9px}
.tp .kind .on{background:var(--main);color:#fffef8}
.tp .go{flex:1;text-align:center;background:var(--main);color:#fffef8;
  font-weight:700;font-size:15.5px;border-radius:11px;padding:14px 8px}
.tp .step{flex:0 0 54px;text-align:center;background:var(--wash);color:var(--main);
  font-size:23px;font-weight:650;border-radius:11px;padding:8px 0}
.tp .link{display:block;text-align:center;color:var(--main);font-weight:650;
  padding:9px 0 3px}
.tp .off{opacity:.3}
.tp .wait{padding:70px 26px;text-align:center;color:var(--sub)}
.tp .wait strong{display:block;color:var(--main);font-size:17px;margin-bottom:5px}
.tp .note{font-size:13px;color:var(--sub);text-align:center;min-height:0;
  padding:4px 0 0}
.tp .note:empty{display:none}
.tp .list{padding:10px 6px 26px;max-width:640px;margin:0 auto;width:100%}
.tp .list h2{font-size:12.5px;font-weight:600;color:var(--sub);margin:4px 8px 9px;
  letter-spacing:.3px;text-transform:uppercase}
.tp .st{border-radius:14px;padding:9px;margin-bottom:9px}
.tp .st.here{background:var(--wash)}
.tp .row{display:flex;gap:13px;align-items:flex-start}
.tp .row img{width:62px;border:1px solid var(--edge);display:block;background:#fff}
.tp .row small{display:block;color:var(--sub);font-size:13px;margin-top:3px}
.tp .row b{display:block;color:var(--main);font-size:14.5px}
.tp .row strong{display:block;font-size:16px;line-height:1.25;margin-top:2px}
.tp .qs{display:flex;flex-wrap:wrap;gap:7px;margin-top:9px}
.tp .qs span{flex:1 0 21%;text-align:center;font-weight:650;background:#eaeee9;
  border-radius:10px;padding:11px 0}
.tp .here .qs span{background:#fff}
.tp .here .qs .on,.tp .qs .on{background:var(--main);color:#fffef8}
.tp .cd{background:var(--main);color:#fffef8;border-radius:14px;padding:9px;
  margin-bottom:9px;align-items:center}
.tp .cd svg{width:50px;height:70px;flex:none;display:block}
.tp .cd strong{color:#fffef8}
.tp .cd small{color:var(--gold)}
.tp .part{display:flex;align-items:center;justify-content:space-between;gap:10px;
  padding:14px 5px;border-bottom:1px solid #cfd8cd}
.tp .part strong{display:block;color:var(--main);font-size:16.5px}
.tp .part small{color:var(--sub);font-size:13.5px}
.tp .part i{font-style:normal;font-size:22px;color:var(--main)}
.tp .group{margin:18px 8px 6px;color:var(--sub);font-size:13px;font-weight:650}
.tp .picks{display:flex;gap:7px;padding:0 6px;flex-wrap:wrap}
.tp .picks span{flex:1 0 auto;text-align:center;padding:11px 12px;border-radius:10px;
  background:#eaeee9;font-weight:600;font-size:14px}
.tp .picks .on{background:var(--main);color:#fffef8}
.tp .ek-magnified{margin:0}
@media(min-width:700px){.tp main{padding:16px}.tp .leaf{max-width:760px}}
"""

JS = """
(function(){
var LONG=%d;
function root(){return document.querySelector('.tp');}
window.tpSide=function(side){
  var page=root();if(!page)return;
  page.setAttribute('data-side',side);
};
ekTouch.buttons('data-topic',function(node){
  if(node.className.indexOf('off')>=0)return;
  var command=node.getAttribute('data-topic');
  if(command==='reveal'){
    var page=root(),sides=+page.getAttribute('data-sides');
    window.tpSide((+page.getAttribute('data-side')+1)%%sides);
    ekSend('topic',{command:'side:'+page.getAttribute('data-side')});
    return;
  }
  ekSend('topic',{command:command});
});
// The middle scrolls and the page does not. A pinch, and a page drawn again,
// have to be told.
var last=0;
function middle(){return document.querySelector('.tp main');}
window.scrollBy=function(x,y){
  var main=middle();if(main){main.scrollLeft+=x;main.scrollTop+=y;}
};
document.addEventListener('scroll',function(event){
  if(event.target===middle())last=event.target.scrollTop;
},true);
new MutationObserver(function(){
  var main=middle();if(!main||main.tpSeen)return;
  main.tpSeen=true;
  if(main.getAttribute('data-keep'))main.scrollTop=last;else last=0;
}).observe(document.documentElement,{childList:true,subtree:true});
var down=null;
document.addEventListener('touchstart',function(event){
  var one=event.touches.length===1?event.touches[0]:null;
  var on=one&&ekTouch.closest(event.target,'data-swipe',null);
  var big=on&&on.querySelector('.ek-magnified');
  down=on&&!big?{x:one.clientX,y:one.clientY}:null;
},true);
document.addEventListener('touchmove',function(event){
  if(event.touches.length>1)down=null;
},true);
document.addEventListener('touchend',function(event){
  if(!down)return;
  var end=event.changedTouches[0],dx=end.clientX-down.x,dy=end.clientY-down.y;
  down=null;
  if(Math.abs(dx)>LONG&&Math.abs(dy)<Math.abs(dx)*.6){
    ekSend('topic',{command:dx<0?'next':'back'});
  }
},true);
})();
""" % SWIPE


def wash(colour, share=.9):
    """The area's colour with most of it taken out, for a quiet background."""
    parts = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(p + (255 - p) * share) for p in parts)


# ---- Small parts -------------------------------------------------------

def act(words, command, style="", tag="span"):
    return '<%s class="%s" role="button" data-topic="%s">%s</%s>' % (
        tag, style, escape(command, quote=True), words, tag)


def header(s, back, back_to, tabs=True):
    top = ('<div class="top">%s<small>%s</small>%s</div><h1%s>%s</h1>' % (
        act("‹ " + back, back_to), escape(s.area.upper()),
        act("More ···", "more"),
        ' class="long"' if len(s.title) > 22 else "", escape(s.title)))
    if tabs:
        top += '<div class="tabs">%s</div>' % "".join(
            act(name, "tab:" + key, "on" if s.tab == key else "")
            for key, name in TABS)
    return '<header class="%s">%s</header>' % ("" if tabs else "low", top)


def wait(words, more=""):
    return '<div class="wait"><strong>%s</strong>%s</div>' % (
        escape(words), escape(more))


def leaf(page, area=""):
    """A whole page, with an element over each question that can be tapped."""
    return '<div class="leaf"><img alt="%s" src="%s">%s</div>' % (
        escape(area, quote=True), page.src, "".join(
            '<b role="button" aria-label="Question %d" data-topic="question:%d" '
            'style="left:%.2f%%;top:%.2f%%;width:%.2f%%;height:%.2f%%"></b>' % (
                n, n, *(100 * part for part in box))
            for n, box in page.questions.items()))


def turner(s, middle, back=True, on=True):
    return '<div class="turn">%s<em>%s</em>%s</div>' % (
        act("‹", "back", "" if back else "off"), middle,
        act("›", "next", "" if on else "off"))


def sender(s, words):
    """PDF or GoodNotes, and one button that says what it sends."""
    choice = "" if not s.format else '<div class="kind">%s</div>' % "".join(
        act(name.replace("✎ ", ""), "format:" + key, "on" if key == s.format else "")
        for key, name in export_choice.FORMATS)
    toggle = ""
    count = getattr(s, "animation_count", 0)
    if count and s.format == "goodnotes" and not s.busy:
        toggle = ('<div class="motion" role="switch" aria-checked="%s" '
                  'data-topic="motion:%s"><span>%d animated teaching card%s</span>'
                  '<b>%s</b></div>' % (str(s.motion).lower(),
                  "off" if s.motion else "on", count, "" if count == 1 else "s",
                  "On" if s.motion else "Off"))
    return toggle + '<div class="send">%s%s</div><div class="note" id="tp-note">%s</div>' % (
        choice, act("Stop" if s.busy else words, "stop" if s.busy else "export", "go"),
        escape(s.note))


def shell(s, head, tools, body, foot, sides=1, paper=False, swipe=True):
    return (
        '<div class="tp" data-side="0" data-sides="%d" style="--main:%s;--wash:%s">'
        '%s%s<main class="%s"%s>%s</main>%s</div>' % (
            sides, s.main, wash(s.main), head,
            '<div class="tools">%s</div>' % tools if tools else "",
            "paper" if paper else "", ' data-swipe="1"' if swipe else "", body,
            "<footer>%s</footer>" % foot if foot else ""))


def set_name(s):
    return "Set %s" % (s.seed or "A") + {
        "foundation": " · Foundation", "higher": " · Higher"}.get(s.part, "")


# ---- The ladder --------------------------------------------------------

def ladder(s):
    """Its real pages, with its teaching cards where they belong."""
    tools = act(escape(set_name(s)) + " ▾", "more") + act("Stages", "stages") + act(
        "Answers", "answers", "end on" if s.answers else "end")
    words = "Export answers" if s.answers else "Export ladder"
    if s.failed:
        body = wait("This could not be drawn", s.failed) + act(
            "Try again", "again", "link")
        return shell(s, header(s, "Library", "library"), tools, body,
                     sender(s, words), swipe=False)
    if s.screen is None:
        return shell(s, header(s, "Library", "library"), tools,
                     wait("Setting the pages…", "Only the first time for a new set."),
                     sender(s, words), swipe=False)
    kind, shown = s.screen
    place = "%d of %d" % (s.index + 1, s.count)
    move = turner(s, place, s.index > 0, s.index + 1 < s.count)
    if kind == "card":
        body, sides = card_sides(shown)
        foot = reveal_row(sides, s.index > 0, s.index + 1 < s.count)
        return shell(s, header(s, "Library", "library"), tools, body,
                     foot + sender(s, words), sides)
    return shell(s, header(s, "Library", "library"), tools, leaf(shown),
                 move + sender(s, words))


def card_sides(card):
    """(markup, how many sides). They lie exactly over each other."""
    faces = card.faces
    return '<div class="sides card"><div>%s</div>%s</div>' % (faces[0], "".join(
        '<div class="after side%d">%s</div>' % (n, face)
        for n, face in enumerate(faces[1:], 1))), len(faces)


def reveal(sides, front="Reveal answer"):
    """The button that turns the card over, and says what comes next."""
    words = '<span class="only-front">%s</span>' % front
    if sides > 2:
        words += ('<span class="only-back">Another method</span>'
                  '<span class="only-second">Hide answer</span>')
    else:
        words += '<span class="only-back">Hide answer</span>'
    return act(words, "reveal", "go") if sides > 1 else (
        '<span class="go off">%s</span>' % front)


def reveal_row(sides, back, on):
    return '<div class="send">%s%s%s</div>' % (
        act("‹", "back", "step" if back else "step off"), reveal(sides),
        act("›", "next", "step" if on else "step off"))


def question(s):
    """One question by itself. Its answer goes on over the same drawing."""
    copy = ('<span class="only-front">Copy Q%d</span>'
            '<span class="only-back">Copy answer</span>' % s.number)
    tools = ('<span>Q%d <i>· <span class="only-front" style="padding:0">Stage %d'
             '</span><span class="only-back" style="padding:0">Answer</span></i>'
             '</span>' % (s.number, s.stage) + act("Full page", "page", "end")
             + (act(copy, "copy") if s.can_copy else ""))
    head = header(s, "Stages", "stages", tabs=False)
    link = act("Revisit teaching card", "revisit", "link", "div") if s.has_card else ""
    if s.failed or not s.pictures:
        body = (wait("This could not be drawn", s.failed) if s.failed
                else wait("Q%d…" % s.number))
        return shell(s, head, tools, body,
                     link + reveal_row(1, s.first < s.number, s.number < s.last),
                     paper=True)
    asked, answered = s.pictures
    # The answer is the taller one. It keeps its room from the start.
    body = ('<div class="sides"><div class="tall"><img alt="" src="%s"></div>'
            '<div class="first"><img alt="Question %d" src="%s"></div>'
            '<div class="after side1"><img alt="Answer to question %d" src="%s">'
            '</div></div>' % (answered, s.number, asked, s.number, answered))
    return shell(s, head, tools, body, link + reveal_row(
        2, s.first < s.number, s.number < s.last), 2, paper=True)


def example(s):
    """The teaching card again, and the way back to the question."""
    body, sides = card_sides(s.card)
    tools = "<span>Teaching card</span>" + act(
        "Back to Q%d" % s.number, "return", "end")
    foot = '<div class="send">%s</div>' % reveal(sides)
    return shell(s, header(s, "Back to Q%d" % s.number, "return", tabs=False),
                 tools, body, foot, sides, swipe=False)


def stages(s):
    """Every stage with its page and its questions, and each card in place."""
    out = ["<h2>%s</h2>" % escape(set_name(s))]
    for item in s.entries:
        if item.kind == "card":
            out.append(act(
                '%s<div><strong>%s</strong><small>Teaching card%s</small></div>' % (
                    item.front, escape(item.title), escape(item.where)),
                "card:" + item.key, "row cd", "div"))
            continue
        here = item.number == s.stage
        out.append(
            '<div class="st%s" id="tp-stage-%d">%s<div class="qs">%s</div></div>' % (
                " here" if here else "", item.number, act(
                    '%s<div><b>Stage %d%s</b><strong>%s</strong>'
                    '<small>Open full page</small></div>' % (
                        '<img alt="" src="%s">' % item.small if item.small else "",
                        item.number, escape(item.tier), escape(item.title)),
                    "open:%d" % item.number, "row", "div"),
                "".join(act("Q%d" % n, "question:%d" % n,
                            "on" if n == s.number else "")
                        for n in item.questions)))
    body = '<div class="list">%s</div>' % "".join(out)
    return shell(s, header(s, "Back", "leave", tabs=False), "", body, "",
                 paper=True, swipe=False)


# ---- Worksheets --------------------------------------------------------

def worksheets(s):
    offered = [row for row in LEVELS if row[0] in s.levels]
    if not offered:
        return shell(s, header(s, "Library", "library"), "",
                     wait("No worksheets yet", "None are planned for this topic."),
                     "", swipe=False)
    tools = "".join(act(name, "level:" + key, "on" if key == s.level else "")
                    for key, name in offered) + act(
        "Answers", "answers", "end on" if s.answers else "end")
    words = "Export answers" if s.answers else "Export worksheet"
    if s.failed:
        body = wait("This could not be made", s.failed) + act(
            "Try again", "again", "link")
    elif s.screen is None:
        body = wait("Making sheet %d…" % s.sheet)
    else:
        body = leaf(s.screen[1])
    middle = "Sheet %d  ·  %s" % (s.sheet, "%d of %d" % (
        s.index + 1, s.count) if s.screen else "…")
    foot = turner(s, middle, bool(s.screen) and s.index > 0,
                  bool(s.screen) and s.index + 1 < s.count)
    fresh = act("New sheet", "fresh", "link", "div")
    return shell(s, header(s, "Library", "library"), tools, body,
                 foot + fresh + sender(s, words))


# ---- The lesson --------------------------------------------------------

def lesson(s):
    tools = act(escape(set_name(s)) + " ▾", "more") + (
        '<span class="end">%s</span>' % (
            "GoodNotes folder" if s.format == "goodnotes" else "PDFs in a ZIP"))
    rows = "".join(
        '<div class="part"%s><div><strong>%s</strong><small>%s</small></div>%s</div>'
        % (' role="button" data-topic="%s"' % part.command if part.command else "",
           escape(part.name), escape(part.about), "<i>›</i>" if part.command else "")
        for part in s.parts)
    body = ('<div class="list"><div style="font-size:20px;font-weight:700;'
            'margin:6px 5px 4px">In this lesson</div>%s</div>' % rows)
    return shell(s, header(s, "Library", "library"), tools, body,
                 sender(s, "Export lesson"), swipe=False)


# ---- More --------------------------------------------------------------

def picks(rows):
    return '<div class="picks">%s</div>' % "".join(
        act(escape(name), command, "on" if on else "") for name, command, on in rows)


def more(s):
    """Everything that is not needed to teach."""
    out = ['<div class="group">Set</div>', picks([
        ("Set A", "set:0", s.seed == 0), ("Set 17", "set:17", s.seed == 17),
        ("New set", "set:new", s.seed not in (0, 17))])]
    if s.has_parts:
        out += ['<div class="group">Tier</div>', picks([
            (name, "part:" + key, s.part == key) for key, name in (
                ("full", "All"), ("foundation", "Foundation"), ("higher", "Higher"))])]
    if s.has_cards:
        out += ['<div class="group">Teaching cards inside the ladder</div>', picks([
            ("On", "cards:on", s.cards), ("Off", "cards:off", not s.cards)])]
    out += ['<div class="group">Pages and exports</div>', picks([
        ("Usual look", "look:usual", not s.new), ("New look", "look:new", s.new)]),
        '<div class="note" style="text-align:left;padding:7px 8px 0">%s</div>' % (
            "Each subject has its own colour, on the pages and in what you send."
            if s.new else "Pages and exports as they were before version 0.6.")]
    if s.format == "goodnotes" and not s.new:
        out += ['<div class="group">GoodNotes pages</div>', picks([
            (name, "paper:" + key, False) for name, key in
            zip(s.paper, ("squared", "highlight"))])]
    out += ['<div class="group">Other tools</div>']
    for name, about, command in s.tools:
        out.append('<div class="part" role="button" data-topic="%s"><div><strong>%s'
                   '</strong><small>%s</small></div><i>›</i></div>' % (
                       command, escape(name), escape(about)))
    return shell(s, header(s, "Back", "leave", tabs=False), "",
                 '<div class="list">%s</div>' % "".join(out), "", paper=True,
                 swipe=False)


VIEWS = {"ladder": ladder, "question": question, "example": example,
         "stages": stages, "worksheets": worksheets, "lesson": lesson, "more": more}


def page_html(s):
    return VIEWS[s.view](s)


def main_colour(area):
    return getattr(CHALK.areas, area, CHALK.areas.Number)


def tier_words(key, version, stage):
    tier = progression.tier(key, version, stage)
    return "  ·  " + tier.capitalize() if tier else ""
