"""The Library: where a lesson starts, and the ladders of one subject.

Role: present · Part of: questionbank/app · Pure

    page_html(rows, preferences, field, state)     a whole page
    content(rows, preferences, state)              only what a search changes

state.area is "" for the home page, a subject such as "Geometry", "Pinned",
"Recent" or the shelf of older ladders. state.query is what is being looked
for, and state.format what a whole subject is shared as.

Every count and title comes from the live catalogue. Buttons send one command
to the application: area:Geometry, home, open:key, stage:key:9, pin:key,
tier:Higher, continue, facts, clear, send:Geometry and format:pdf.
"""

from html import escape

from studio.theme import CHALK

from . import catalogue_data, covers, front_page, library_data

# ---- Settings (editable) -----------------------------------------------

GOLD = "#ffd79c"
MOST_RECENT = 6

CSS = """
html{padding:0!important;background:#fafaf5}
body{background:#fafaf5!important;margin:0!important;padding:0!important}
.hm,.hm *{box-sizing:border-box}
.hm{--ink:#193c35;--sub:#5b6f69;--line:#dfe5dc;--pale:#eaeee9;color-scheme:light;
  background:#fafaf5;color:var(--ink);min-height:100vh;max-width:900px;margin:0 auto;
  font:15px/1.35 -apple-system,system-ui,sans-serif;padding-bottom:46px}
.hm [data-library]{cursor:pointer;-webkit-tap-highlight-color:transparent}
.hm .in{padding:0 18px}
.hm .hello{display:flex;align-items:center;justify-content:space-between;
  padding:20px 18px 16px}
.hm .hello h1{font-size:28px;line-height:1.1;margin:0;font-weight:750;color:#143c34}
.hm .hello span{color:#126b57;font-weight:650;padding:8px 0}
.hm header{background:var(--main);color:#fffef8;padding:13px 18px 20px}
.hm header .top{display:flex;justify-content:space-between;font-weight:650}
.hm header .top span{padding:6px 8px;margin:-6px -8px}
.hm header .name{display:flex;align-items:baseline;justify-content:space-between;
  margin-top:20px}
.hm header h1{font-size:28px;line-height:1.1;margin:0;font-weight:700}
.hm .look{position:relative;margin:0 0 15px}
.hm header+.look,.hm header+.tools+.look{margin-top:16px}
.hm .look svg{position:absolute;left:28px;top:14px;width:19px;height:19px;
  pointer-events:none}
.hm input.ek-input{background:var(--pale)!important;color:var(--ink)!important;
  border:0!important;border-radius:14px!important;padding:14px 14px 14px 42px!important;
  font-size:16px!important;width:100%!important;-webkit-text-fill-color:var(--ink)!important}
.hm .again{display:flex;align-items:center;justify-content:space-between;
  background:var(--main);color:#fffef8;border-radius:16px;padding:17px 14px 15px 17px;
  margin-bottom:22px}
.hm .again small{display:block;color:var(--gold);font-weight:700;font-size:11px;
  letter-spacing:.5px}
.hm .again strong{display:block;font-size:20.5px;line-height:1.2;margin:10px 0 8px}
.hm .again em{font-style:normal;font-size:14px;display:block}
.hm .again u{text-decoration:none;color:var(--gold);font-weight:650;display:block;
  margin-top:9px;font-size:14.5px}
.hm .again svg{width:122px;height:auto;flex:none}
.hm h2{display:flex;align-items:baseline;justify-content:space-between;
  font-size:19px;margin:0 0 12px;font-weight:700}
.hm h2 span{font-size:14px;color:var(--sub);font-weight:450}
.hm h2 span[data-library]{color:#126b57;font-weight:650;padding:4px 0}
.hm .subjects{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;
  margin-bottom:26px}
.hm .subject{background:var(--main);color:#fffef8;border-radius:14px;
  padding:11px 13px 12px 15px;display:flex;align-items:center;
  justify-content:space-between}
.hm .subject b{display:block;font-size:16.5px}
.hm .subject small{font-size:12.5px;opacity:.92}
.hm .subject i,.hm .plain i{font-style:normal;font-size:21px}
.hm .tiers{display:flex;gap:8px;margin:0 0 18px}
.hm .tiers span{padding:9px 19px;border-radius:19px;font-weight:650;font-size:14.5px;
  color:var(--sub)}
.hm .tiers .on{background:var(--main);color:#fffef8}
.hm .ladder{display:flex;align-items:center;gap:13px}
.hm .ladder .art{width:76px;height:56px;flex:none;background:#e6ece6;border-radius:9px;
  border-left:3px solid var(--main);padding:4px;display:flex;align-items:center}
.hm .ladder .art svg{width:100%;height:100%;pointer-events:none}
.hm .ladder .on-line{flex:1;display:flex;align-items:center;min-width:0;
  border-bottom:1px solid var(--line);padding:14px 0 13px}
.hm .ladder .words{flex:1;min-width:0}
.hm .ladder b{display:block;font-size:15.5px;line-height:1.25}
.hm .ladder small{color:var(--sub);font-size:13px}
.hm .star{padding:10px 2px 10px 14px;font-size:21px;line-height:1;color:#5b6f69}
.hm .star.on{color:#b34b08}
.hm .family{font-size:17.5px;font-weight:700;margin:22px 0 5px}
.hm .family:first-child{margin-top:0}
.hm .hit{display:block;margin:0 0 8px 89px;background:var(--pale);border-radius:10px;
  padding:10px 12px;font-size:14px;line-height:1.3}
.hm .hit b{color:#126b57;display:block;font-size:12.5px}
.hm .plain{display:flex;justify-content:space-between;align-items:center;
  color:var(--sub);padding:14px 2px;border-bottom:1px solid var(--line)}
.hm .none{color:var(--sub);padding:18px 0}
.hm .tools{padding:14px 18px 0}
.hm .tools[hidden]{display:none}
.hm .tools span{display:block;background:var(--pale);border-radius:11px;padding:13px 14px;
  font-weight:650;margin-bottom:8px}
@media(min-width:640px){.hm .subjects{grid-template-columns:repeat(3,minmax(0,1fr))}
  .hm .rows{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:26px}}
"""

# Going into a subject and out again comes back to the same place, with the
# same search, as going into a topic does.
JS = """
window.hmPlace=window.hmPlace||{};
ekTouch.buttons('data-library',function(node){
  var command=node.getAttribute('data-library');
  var page=document.querySelector('.hm');
  if(command==='tools'){
    var tools=document.querySelector('.hm .tools');
    if(tools)tools.hidden=!tools.hidden;
    return;
  }
  if(page)window.hmPlace[page.getAttribute('data-area')]=window.pageYOffset||0;
  ekSend('library',{command:command});
});
window.hmBack=function(area){window.scrollTo(0,window.hmPlace[area]||0);};
"""

GLASS = ('<svg viewBox="0 0 20 20" fill="none" stroke="#5b6f69" stroke-width="1.8" '
         'stroke-linecap="round"><circle cx="8" cy="8" r="6"/>'
         '<path d="M12.6 12.6L18 18"/></svg>')


def colour(area):
    return getattr(CHALK.areas, area, CHALK.areas.Algebra)


def counted(number, thing="ladder"):
    return "%d %s%s" % (number, thing, "" if number == 1 else "s")


def tier_words(tier):
    return "Both tiers" if " + " in tier else tier


# ---- One ladder --------------------------------------------------------

def ladder(row, pins, query=""):
    """Its picture, its title and its star. Under a search, the stages that
    match each open at that stage."""
    key, title = escape(row["key"], quote=True), escape(row["title"])
    pinned = row["key"] in pins
    about = [tier_words(row["tier"])]
    if row["stages"]:
        about.insert(0, counted(row["stages"], "stage"))
    out = ('<div class="ladder" style="--main:%s"><div class="art" '
           'data-library="open:%s">%s</div><div class="on-line"><div class="words" '
           'role="button" data-library="open:%s"><b>%s</b><small>%s</small></div>'
           '<span class="star%s" role="button" aria-label="%s %s" '
           'data-library="pin:%s">%s</span></div></div>' % (
               colour(row["area"]), key, covers.cover(row["key"], row["title"]),
               key, title, "  ·  ".join(about), " on" if pinned else "",
               "Unpin" if pinned else "Pin", title, key, "★" if pinned else "☆"))
    hits = library_data.stage_matches(row, query) if query else []
    return "<div>%s%s</div>" % (out, "".join(
        '<span class="hit" role="button" data-library="stage:%s:%d"><b>Stage %d</b>'
        '%s</span>' % (key, number, number, escape(stage))
        for number, stage in hits[:4]))


def ladders(rows, pins, query=""):
    return '<div class="rows">%s</div>' % "".join(
        ladder(row, pins, query) for row in rows)


def tiers(chosen):
    return '<div class="tiers">%s</div>' % "".join(
        '<span class="%s" role="button" data-library="tier:%s">%s</span>'
        % ("on" if name == chosen else "", name, name)
        for name in library_data.TIERS)


def plain(words, command):
    return ('<div class="plain" role="button" data-library="%s">%s<i>›</i></div>'
            % (command, words))


# ---- Home --------------------------------------------------------------

def carry_on(rows, preferences):
    """The last topic, at the last place in it. Nothing on the first use."""
    place = preferences.get("place") or {}
    row = next((row for row in rows if row["key"] == place.get("key")), None)
    if row is None:
        return ""
    where = ["Set %s" % (place.get("seed") or "A")]
    if place.get("version") != row["version"]:
        where = ["From the start"]
    elif place.get("tab") == "worksheets":
        where = ["%s worksheet" % str(place.get("level", "")).capitalize()]
    elif place.get("tab") == "lesson":
        where.insert(0, "Lesson")
    elif place.get("question"):
        where.insert(0, "Q%d" % place["question"])
    elif place.get("stage"):
        where.insert(0, "Stage %d" % place["stage"])
    main = colour(row["area"])
    return ('<div class="again" role="button" data-library="continue" '
            'style="--main:%s;--gold:%s"><div><small>CONTINUE  /  %s</small>'
            '<strong>%s</strong><em>%s</em><u>Open page  ›</u></div>%s</div>' % (
                main, GOLD, escape(row["area"].upper()), escape(row["title"]),
                "  ·  ".join(where), front_page.chalk(
                    row["key"], main, GOLD, covers.cover(row["key"]))))


def home(rows, preferences):
    current = library_data.in_use(rows)
    groups = catalogue_data.collections(current)
    out = [carry_on(rows, preferences),
           "<h2>Subjects<span>%s</span></h2>" % counted(len(current)),
           '<div class="subjects">%s</div>' % "".join(
               '<div class="subject" role="button" data-library="area:%s" '
               'style="--main:%s"><div><b>%s</b><small>%s</small></div><i>›</i></div>'
               % (area, colour(area), area, counted(len(items)))
               for area, items in groups.items())]
    pinned = library_data.selected(rows, preferences["pins"])
    recent = library_data.selected(rows, preferences["recent"])
    if pinned:
        out += ["<h2>Pinned%s</h2>" % (
                    '<span role="button" data-library="area:Recent">Recent  ›</span>'
                    if recent else ""), ladders(pinned, preferences["pins"])]
    elif recent:
        out += ["<h2>Recent</h2>", ladders(recent[:3], preferences["pins"])]
    if pinned and len(pinned) > 1:
        out.append(plain("Share the pinned ladders", "area:Pinned"))
    older = [row for row in rows if row.get("older")]
    if older:
        out.append(plain("Older ladders", "area:" + catalogue_data.OLDER))
    return "".join(out)


# ---- One subject -------------------------------------------------------

def in_area(rows, preferences, area):
    if area == "Pinned":
        return library_data.selected(rows, preferences["pins"])
    if area == "Recent":
        return library_data.selected(rows, preferences["recent"])[:MOST_RECENT]
    return catalogue_data.collections(rows).get(area, [])


def subject(rows, preferences, area):
    """A long collection is in families that a teacher would look for."""
    chosen = library_data.in_tier(
        in_area(rows, preferences, area), preferences.get("tier", "All"))
    if not chosen:
        return '<div class="none">Nothing here at this tier.</div>'
    out = []
    for name, items in catalogue_data.families(area, chosen):
        if name:
            out.append('<div class="family">%s</div>' % escape(name))
        out.append(ladders(items, preferences["pins"]))
    return "".join(out)


def share_words(count, format):
    return ("Share all %d as PDFs" if format == "pdf" else
            "Send all %d to GoodNotes") % count


def sharing(rows, preferences, area, format):
    """Every ladder that is showing, as one folder. The words change while it
    is made (notebook_desk.py), and then a tap stops it."""
    count = len(library_data.in_tier(in_area(rows, preferences, area),
                                     preferences.get("tier", "All")))
    if not format or count < 2 or area in (catalogue_data.OLDER, "Recent"):
        return ""
    other = ("goodnotes", "Make GoodNotes instead") if format == "pdf" else (
        "pdf", "Make PDFs instead")
    return ('<span role="button" id="send-%s" data-library="send:%s">%s</span>'
            '<span role="button" data-library="format:%s">%s</span>' % (
                escape(area.lower()), escape(area), share_words(count, format),
                *other))


# ---- Whole pages -------------------------------------------------------

def found(rows, preferences, query, area=""):
    looked = in_area(rows, preferences, area) if area else rows
    if area:
        looked = library_data.in_tier(looked, preferences.get("tier", "All"))
    matches = library_data.search(looked, query)
    heading = counted(len(matches), "result")
    if not matches and area:
        # Keep the chosen scope intact. Label wider results explicitly.
        matches = library_data.search(in_area(rows, preferences, area), query)
        if matches:
            heading = "Other tiers"
        else:
            matches = library_data.search(library_data.in_use(rows), query)
            if matches:
                heading = "Elsewhere in Library"
    head = '<h2>%s<span role="button" data-library="clear">Clear</span></h2>' % heading
    if not matches:
        return head + '<div class="none">No topics or stages match.</div>'
    return head + ladders(matches, preferences["pins"], query)


def content(rows, preferences, state):
    query = state.query.strip()
    out = tiers(preferences.get("tier", "All")) if state.area else ""
    if query:
        return out + found(rows, preferences, query, state.area)
    if state.area:
        return out + subject(rows, preferences, state.area)
    return home(rows, preferences)


def page_html(rows, preferences, field, state):
    look = '<div class="look in">%s%s</div>' % (field, GLASS)
    inside = '<div class="in" id="library-content">%s</div>' % content(
        rows, preferences, state)
    if not state.area:
        return ('<div class="hm" data-area="" style="--main:%s"><div class="hello">'
                '<h1>QuestionBank</h1><span role="button" data-library="facts">'
                'Facts cards</span></div>%s%s</div>' % (
                    CHALK.areas.Algebra, look, inside))
    tools = sharing(rows, preferences, state.area, state.format)
    return ('<div class="hm" data-area="%s" style="--main:%s"><header>'
            '<div class="top"><span role="button" data-library="home">‹ Library</span>'
            '%s</div><div class="name"><h1>%s</h1><span id="library-count">%s</span>'
            '</div></header><div class="tools" hidden>%s</div>%s%s</div>' % (
                escape(state.area), colour(state.area),
                '<span role="button" data-library="tools">More ···</span>'
                if tools else "", escape(state.area),
                counted(len(in_area(rows, preferences, state.area))), tools,
                look, inside))
