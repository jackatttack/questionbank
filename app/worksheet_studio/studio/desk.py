"""EditorKit owns navigation, page lifetime and delivery of worker results."""

import html, json, secrets, queue, threading, traceback
import console
import editorkit as ek
from editorkit.web import cards, tiles
from questionbank import challenges, gcse, ladders, spacing
from . import output, library, diagram_gallery, fraction_gallery, ratio_gallery, lines_gallery

esc = html.escape
LADDER_TITLES = {
    "trigonometry.right": "Right-angled trigonometry",
    "trigonometry.connected": "Connected right triangles",
    "trigonometry.area": "Area of any triangle",
    "trigonometry.cosine": "Cosine rule",
    "trigonometry.sine": "Sine rule",
    "area.circles": "Circles and sectors",
    "ratio.full": "Ratio, in one ladder",
    "ratio.sharing": "Ratio and sharing",
    "proportion.full": "Proportion and rates",
    "ratio.problems": "Ratio problems",
    "number.mixed": "Fractions, percentages and ratio",
    "standard_form.full": "Standard form, in one ladder",
    "standard_form.writing": "Writing standard form",
    "standard_form.calculating": "Calculating in standard form",
    "standard_form.problems": "Using standard form",
    "fractions.full": "Fractions, in one ladder",
    "fractions.understanding": "Understanding fractions",
    "fractions.calculating": "Calculating with fractions",
    "fractions.problems": "Fraction problems",
    "straight_lines.full": "Straight lines, in one ladder",
    "straight_lines.equations": "Equations of straight lines",
    "straight_lines.perpendicular": "Perpendicular lines and midpoints",
    "similarity.full": "Similarity, in one ladder",
    "similarity.lengths": "Similar shapes: lengths",
    "similarity.volumes": "Similar shapes: areas and volumes",
    "angles.foundations": "Angle foundations",
    "angles.parallel": "Parallel lines",
    "angles.triangles": "Triangles and quadrilaterals",
    "angles.polygons": "Polygon angles",
    "angles.connected": "Connected angles",
    "circle.theorems": "Circle theorems",
    "circle.tangents": "Tangent theorems",
    "circle.connected": "Connected circle theorems",
    "factorising.full": "Factorising",
    "quadratics.factorising": "Factorising quadratics",
    "quadratics.solving": "Solving quadratic equations",
    "simultaneous.linear": "Linear simultaneous equations",
}


def ladder_title(topic, plan):
    if plan["key"] in LADDER_TITLES:
        return LADDER_TITLES[plan["key"]]
    if len(topic["plans"]) == 1:
        return topic["title"]
    suffix = plan["key"].split(".")[-1].replace("_", " ").capitalize()
    return "%s · %s" % (topic["title"], suffix)
from collections import Counter


from . import feedback_panel, stage_reviews
CSS = """
/* The studio pages share the paper palette. Native window controls keep their theme. */
body {background:#fffef8!important;margin:0!important;padding:0!important}
.qb {--paper:#fffef8;--ink:#192e29;--pine:#134b3f;--sub:#405952;--edge:#cedbd2;--warm:#923b22;
  color-scheme:light;background:var(--paper);color:var(--ink);margin:auto;max-width:720px;
  padding:10px 6px 30px;font:15px/1.35 -apple-system,system-ui,sans-serif}
.qb,.qb * {box-sizing:border-box}
.qb h2 {font:600 23px/1.2 Georgia,serif;color:var(--pine);margin:0 5px 3px}
.qb small {display:block;color:var(--sub);font:13px/1.35 -apple-system,system-ui,sans-serif;margin:3px 5px;overflow-wrap:anywhere}
.qb .bar {display:flex;gap:5px;margin:7px 3px;flex-wrap:wrap}
.qb .act,.qb select {background:var(--paper);color:var(--pine);border:1px solid #aabeb3;border-radius:8px;
  font:600 14px/1.2 -apple-system,system-ui,sans-serif;cursor:pointer;padding:9px 6px;
  flex:1 1 auto;min-height:38px;text-align:center;display:inline-block}
.qb select {min-width:0;flex:1 1 28%;padding:7px 2px;font-size:13px}
.qb .first {background:var(--pine);color:white;border-color:var(--pine)}
.qb .act:active,.qb summary:active {background:#e0ece4;color:var(--pine)}
.qb .sets {display:flex;flex-wrap:wrap;gap:3px;margin:0 3px 6px}
.qb .sets .act {padding:9px 4px;font-size:13px;min-height:35px;border:0;background:#eef3eb}
.qb .sets .chosen {color:var(--warm);box-shadow:inset 0 -2px var(--warm)}
.qb summary,.qb .jump {color:var(--pine);cursor:pointer;font-weight:600;padding:10px 5px}
.qb summary::-webkit-details-marker {display:none}
.qb summary {display:block;list-style:none}
.qb summary:before {content:"›";display:inline-block;width:15px;font:600 17px/1 system-ui}
.qb details[open]>summary:before {transform:rotate(90deg)}
.qb .stage {position:relative;border-top:1px solid var(--edge);margin:0 auto;max-width:490px}
.qb .stage .fold>summary {padding:10px 95px 9px 4px;min-height:40px;font-size:15px}
.qb .range {color:var(--warm);font-size:13px;margin-right:7px;font-variant-numeric:tabular-nums}
.qb img {display:block;width:100%;max-width:100%;height:auto;margin:0;padding:0;border:none}
.qb .qb-topic,.qb .qb-form {border-top:1px solid var(--edge)}
.qb .qb-topic summary small {margin:3px 0 0 16px}
.qb .qb-topic .act {margin:5px 0 9px 18px}
.qb .qb-form {margin-left:14px}
.qb .jump {display:block;color:var(--warm)}
.qb .tier {display:inline-block;min-width:17px;padding:1px 0;margin-right:7px;border-radius:4px;border:1px solid var(--pine);color:var(--pine);font-size:11px;font-weight:700;text-align:center;line-height:1.3}
.qb .tier.higher {background:var(--warm);border-color:var(--warm);color:#fffef8}
.qb .qb-boundary {max-width:490px;margin:21px auto 8px;padding:10px 5px 7px;border-top:2px solid var(--warm);color:var(--warm);font-size:13px}
.qb .qb-boundary span {float:right;font-variant-numeric:tabular-nums}
.qb .qb-boundary div {font:600 20px/1.3 Georgia,serif;color:var(--pine);margin-top:8px}
.qb .bar .qb-grades {font-size:12px;padding-left:5px;padding-right:5px}
.qb .qb-msg:empty,.qb [hidden] {display:none!important}
.qb .home-bar>summary {background:var(--pine);color:#fffef8;border-radius:10px;padding:11px 12px;margin:10px 3px 4px}
.qb .home-bar>summary:before {display:none}
.qb .home-bar .n {background:#fffef8;color:var(--pine);border-radius:9px;padding:0 7px;font-size:13px;margin-left:7px}
.qb .home-bar .go {float:right}
.qb .grid {display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:6px;margin:8px 3px 10px}
.qb .lc {border:1px solid var(--edge);border-radius:10px;padding:9px;cursor:pointer;background:var(--paper)}
.qb .lc:active {background:#e0ece4}
.qb .lc .area {font:700 10px/1 -apple-system,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--warm)}
.qb .lc .t {font-weight:600;color:var(--pine);margin-top:3px}
.qb .lc .m {color:var(--sub);font-size:12px}
.qb .badge {display:inline-block;margin-top:5px;padding:2px 7px;border-radius:7px;background:#f6e7e0;color:var(--warm);font:600 11px/1.3 -apple-system,system-ui,sans-serif}
.qb .home-fold {border-top:1px solid var(--edge);margin:4px 3px 0}
.qb .rv-row {padding:2px 0 6px}
""" + feedback_panel.CSS
JS = """
ekTouch.buttons('data-qb',function(node){
  var data={item:node.getAttribute('data-qb')};
  var panel=node.closest('[data-review-panel]');
  var box=panel&&panel.querySelector('textarea');
  if(box){data.text=box.value;}
  ekSend('qb',data);
});
(function(){
function filter(){
 var root=document.querySelector('.qb-bank');
 if(!root)return;
 var s=root.querySelectorAll('select'), g=+s[0].value,t=s[1].value,c=s[2].value;
 root.querySelectorAll('.qb-topic').forEach(function(topic){
  var count=0;
  topic.querySelectorAll('.qb-form').forEach(function(row){
    var d=row.dataset;
    row.hidden=!!((g&&(g<+d.lo||g>+d.hi))||(t&&d.tier!==t)||(c&&d.calc!=='either'&&d.calc!==c));
    if(!row.hidden)count++;
  });
  topic.hidden=!count;
  topic.querySelector('.qb-count').textContent=count+(count===1?' form':' forms');
 });
}
document.addEventListener('change',filter);
document.addEventListener('input',filter);
window.ekKeepers=window.ekKeepers||{};
window.ekKeepers.qbStudio={
 keep:function(){return {opened:Array.from(document.querySelectorAll('.qb details[open]')).map(function(n){return n.id}),filters:Array.from(document.querySelectorAll('.qb select')).map(function(n){return n.value})}},
 restore:function(state){if(!state)return;document.querySelectorAll('.qb details').forEach(function(n){n.open=state.opened.indexOf(n.id)>=0});document.querySelectorAll('.qb select').forEach(function(n,i){n.value=state.filters[i]||''});filter()}
};
})();
"""


def act(title, item, style="act"):
    return '<span class="%s" data-qb="%s">%s</span>' % (
        style,
        esc(item, quote=True),
        esc(title),
    )


def show(tile, parts, keep=False):
    page = cards.Page()
    page.parts.append('<div class="qb">' + "".join(parts) + "</div>")
    tile.show(page, keep_scroll=keep)


# The window's own header (A2 Pine band, picked 17 Dec): pine header,
# lighter green buttons and chosen tab, ivory words.
PANEL_LOOK = dict(
    panel="#134b3f",      # header and tab strip
    button="#24604f",     # header buttons and the chosen tab
    text="#fffef8",       # title and emoji
    accent="#fffef8",     # button icons and the chosen tab's name
    dim="#9fbab0",        # other tabs and the resize grip
    edge="#0e3a30",       # the frame's hairline
)

class Inbox(tiles.Cards):
    def tick(self, now):
        parent = getattr(super(), "tick", None)
        if parent:
            parent(now)
        if hasattr(self, "receive"):
            self.receive()


def tier_mark(tier):
    """F or H beside a stage's title."""
    if not tier:
        return ""
    return '<span class="tier %s">%s</span>' % (tier, tier[0].upper())


class Studio:
    def __init__(self):
        self.win = ek.Window(
            "Question Bank", emoji="📖", key="questionbank.studio.02"
        )
        if hasattr(self.win, "set_panel_look"):     # editorkit from 17 Dec
            self.win.set_panel_look(**PANEL_LOOK)
        self.ladder = Inbox(self.win, extra_css=CSS, extra_js=JS)
        self.bankpage = tiles.Cards(self.win, extra_css=CSS, extra_js=JS)
        self.diagrams = Inbox(
            self.win,
            extra_css=CSS + diagram_gallery.CSS,
            extra_js=JS + diagram_gallery.JS,
        )
        self.geo_mail = queue.Queue()
        self.geo_serial = 0
        self.geo_seed = 0
        self.geo_rows = []
        self.geo_busy = False
        self.diagrams.receive = self.receive_geometry
        self.mail = queue.Queue()
        self.serial = 0
        self.ladder.receive = self.receive
        self.feedback = feedback_panel.StageFeedback(self)
        self.focus, self.focus_label = None, "full"
        self.ladder.on_field(self.feedback.typed)
        self.bank = gcse.build()
        self.topics = library.inventory(self.bank)
        self.sheet = None
        self.show_grades = True
        self.images = []
        self.pending = False
        for title, tile in [
            ("Ladder", self.ladder),
            ("QuestionBank", self.bankpage),
            ("Diagrams", self.diagrams),
        ]:
            tile.page_margin = 0
            tile.on_message("qb", self.pick)
            self.win.add_page(title, tile)
        self.catalogue()
        show(self.diagrams, [
            '<div class="geo-head">',
            '<div class="geo-kicker">QUESTIONBANK / GEOMETRY</div>',
            '<h2>Diagram gallery</h2>',
            '<small>Explore the mathematical illustrations and teaching studies.</small>',
            '</div>',
            '<div class="bar">',
            act("Geometry", "geo:A", "act first"),
            act("Fractions", "frac:open"),
            act("Angles", "angles:open"),
            act("Ratio", "ratio:open"),
            act("Lines", "lines:open"),
            act("Fresh geometry", "geo:fresh"),
            '</div>',
        ])
        self.win.show()
        self.load("expanding.full", 17)

    def catalogue(self):
        """The QuestionBank home (B1, 17 Dec): To review, the ladder shelf
        and any sections marked needs work, then the diagrams and the full
        catalogue folded away."""
        out = ['<h2>QuestionBank</h2><small>Ladders, work to review and '
               'the full catalogue.</small>']
        out.extend(self.shelf())
        out.append(
            '<details class="home-fold" id="home-diagrams"><summary>Diagrams'
            '<small>Geometry, Angles, Fractions, Ratio and Lines</small></summary>'
            '<div class="bar">'
            + act("Geometry ›", "geo:open")
            + act("Fractions ›", "frac:open")
            + act("Ratio ›", "ratio:open")
            + act("Lines ›", "lines:open")
            + act("Angles ›", "angles:open")
            + "</div></details>"
        )
        forms = sum(len(t["forms"]) for t in self.topics)
        out.append(
            '<details class="home-fold" id="home-catalogue"><summary>All topics'
            '<small>%d topics · %d forms</small></summary>'
            '<div class="qb-bank"><small>Filters apply to the catalogue only.'
            '</small><div class="bar">' % (len(self.topics), forms)
        )
        for choices in [
            [("", "Grades")] + [(str(i), "G%d" % i) for i in range(1, 10)],
            [("", "All tiers"), ("F", "Foundation"), ("H", "Higher only")],
            [
                ("", "Papers"),
                ("calculator", "Calculator"),
                ("non_calculator", "Non-calc"),
            ],
        ]:
            out.append(
                "<select>"
                + "".join('<option value="%s">%s</option>' % p for p in choices)
                + "</select>"
            )
        out.append('</div><small class="qb-msg"></small>')
        # Topics with a built ladder come first; indices stay the same.
        order = sorted(range(len(self.topics)),
                       key=lambda n: not self.topics[n]["plans"])
        for i in order:
            t = self.topics[i]
            out.append(
                '<details class="qb-topic" id="topic%d"><summary>%s<small>%s · <span class="qb-count">%d forms</span> · %s</small></summary>'
                % (
                    i,
                    esc(t["title"]),
                    esc(t["area"]),
                    len(t["forms"]),
                    "Trial" if t["plans"] else "Planned",
                )
            )
            out.append(act("Topic note", "topic:" + str(i)))
            for j, f in enumerate(t["forms"]):
                lo, hi = f["grades"]
                tier = "F" if "foundation" in f["tiers"] else "H"
                out.append(
                    '<details class="qb-form" id="f%d-%d" data-lo="%d" data-hi="%d" data-tier="%s" data-calc="%s"><summary>%s<small>G%d–%d · %s · %s</small></summary>'
                    % (
                        i,
                        j,
                        lo,
                        hi,
                        tier,
                        f["calculator"],
                        esc(f["title"]),
                        lo,
                        hi,
                        "Both tiers" if tier == "F" else "Higher only",
                        f["calculator"].replace("_", "-"),
                    )
                )
                out.append(
                    "<small>"
                    + esc(
                        " · ".join(
                            [
                                f["id"],
                                f["skill_name"],
                                *f["specification"],
                                *f["objectives"],
                                f["review_state"],
                            ]
                        )
                    )
                    + "</small>"
                )
                out.append(
                    "<small>Prerequisites — "
                    + esc(", ".join(f["dependencies"]) or "None")
                    + "</small>"
                )
                out.append(act("Form note", "form:%d:%d" % (i, j)) + "</details>")
            out.append("</details>")
        out.append("</div></details>")
        show(self.bankpage, out, keep=True)

    def shelf(self):
        """To review (open entries, newest first), the ladder cards and any
        sections marked needs work. An entry leaves To review once every
        stage in its range is marked happy (stage_reviews)."""
        from questionbank import review_queue

        events = stage_reviews.events()
        waiting = stage_reviews.waiting(review_queue.ENTRIES, events)
        parts = [
            '<details class="home-bar" id="home-review"><summary>To review'
            '<span class="n">%d</span><span class="go">⌄</span></summary>'
            % len(waiting)
        ]
        for n, entry, counts in waiting:
            parts.append(
                '<div class="rv-row">'
                + act("%s · stages %d–%d ›" % (
                    entry["title"], entry["first"], entry["last"]),
                    "review:%d" % n, "jump")
                + "<small>%s · %s · %s</small></div>" % (
                    esc(entry["date"]),
                    esc(stage_reviews.progress_text(counts)),
                    esc(entry["note"]))
            )
        if not waiting:
            parts.append("<small>Nothing waiting.</small>")
        parts.append("</details>")

        waiting_by_ladder = Counter(entry["ladder"] for _n, entry, _c in waiting)
        titles = {}
        cards = []
        built = [(i, t) for i, t in enumerate(self.topics) if t["plans"]]
        for i, t in sorted(built, key=lambda item: (item[1]["area"], item[1]["title"])):
            for j, plan in enumerate(t["plans"]):
                key = plan["key"]
                title = ladder_title(t, plan)
                titles[key] = title
                count = waiting_by_ladder[key]
                cards.append(
                    '<div class="lc" data-qb="plan:%d:%d"><div class="area">%s</div>'
                    '<div class="t">%s</div><div class="m">%d stages · %d q</div>%s</div>'
                    % (i, j, esc(t["area"]), esc(title), len(plan["groups"]),
                       len(plan["order"]),
                       '<span class="badge">%d to review</span>' % count if count else "")
                )
        parts.append('<div class="grid">%s</div>' % "".join(cards))

        flagged = stage_reviews.needs_work(events)
        if flagged:
            parts.append(
                '<details class="home-fold" id="home-needs"><summary>Needs work'
                '<small>%d section(s) with notes to act on</small></summary>'
                % len(flagged)
            )
            for item in flagged:
                parts.append(
                    '<div class="rv-row">'
                    + act("%s · stage %d · %s ›" % (
                        titles.get(item["ladder"], item["ladder"]),
                        item["stage"], item["title"]),
                        "stage:%s:%d" % (item["ladder"], item["stage"]), "jump")
                    + "<small>%s</small></div>" % esc(item["note"] or "No note yet.")
                )
            parts.append("</details>")
        return parts

    def closing_problems(self):
        """Keep extra material outside published stages and review ranges."""
        sheet = self.sheet
        key = sheet["ladder"]
        if getattr(self, "focus_label", "full") not in ("full", "higher"):
            return []
        if self.focus and self.focus[1] != len(sheet["sections"]):
            return []
        if getattr(ladders.LADDERS.get(key), "VERSION", None) != sheet["version"]:
            return []
        return challenges.ending(key, sheet["seed"])

    def stage_tools(self, stage, first, count):
        """Extra buttons under a stage's picture. QuestionBank adds some."""
        return ""

    def file_title(self, sheet):
        """What to call this ladder's files, or None for its topic."""
        return None

    def front_page(self, kind):
        """Typst to go before a ladder's PDF. QuestionBank adds a cover."""
        return ""

    def pdf_mode(self, kind):
        """What output.prepare is asked for. QuestionBank puts cards in."""
        return kind

    def main_tools(self):
        """The few things a teacher comes here for. When there are some, every
        other button is folded under More. QuestionBank adds them."""
        return ""

    def sheet_tools(self):
        """Extra buttons for the whole ladder. QuestionBank adds some."""
        return ""

    def paint(self, message=""):
        s = self.sheet
        parts = [
            "<h2>"
            + esc(LADDER_TITLES.get(s["ladder"], s["topic"]))
            + "</h2><small>Set %s · %d questions · %d stages</small>"
            % (s["seed"] or "A", len(ladders.questions(s)), len(s["sections"]))
        ]
        main = self.main_tools()
        if main:
            parts.append(main)
        pdf_bar = (
            '<div class="bar">'
            + act("Preview PDF", "pdf", "act" if main else "act first")
            + act("Share PDF", "share")
            + act("Key", "key")
            + (
                act("Worked", "worked")
                if (s["ladder"], s["version"]) == ("expanding.full", 2)
                or (s["ladder"], s["version"]) == ("linear.full", 3)
                or ladders.parent(s["ladder"]) == "fractions.full"
                else ""
            )
            + act(
                "Grades on" if self.show_grades else "Grades off",
                "grades",
                "act qb-grades",
            )
            + "</div>"
        )
        if not main:
            parts.append(pdf_bar)
        parts.append(
            '<div class="sets">'
            + act("Set A", "A", "act chosen" if s["seed"] == 0 else "act")
            + act("Set 17", "17", "act chosen" if s["seed"] == 17 else "act")
            + act("Fresh set", "fresh")
            + act("Saved", "saved")
            + "</div>"
        )
        if main:
            parts.append(
                '<details class="more-fold" id="more-tools"><summary>More'
                '<small>PDFs, answers and how pages look</small></summary>'
                + pdf_bar + self.sheet_tools() + '</details>')
        else:
            parts.append(self.sheet_tools())
        parts.append('<small class="qb-msg">' + esc(message) + "</small>")
        if not self.images and not message:
            parts.append(act("Reload ladder", "retry"))
        from questionbank import progression
        boundary = progression.transition(s)

        focus = getattr(self, "focus", None)
        chosen = getattr(self, "focus_label", "full")
        plan = progression.published(s)
        if plan is not None and plan.has_foundation and plan.has_higher:
            parts.append(
                '<div class="sets">'
                + "".join(
                    act(label, "scope:" + name,
                        "act chosen" if chosen == name else "act")
                    for label, name in (("Full", "full"),
                                        ("Foundation", "foundation"),
                                        ("Higher", "higher"))
                )
                + "</div>"
            )
        challenge = progression.challenge(s)

        if focus:
            parts.append(
                "<small>Showing stages %d–%d of %d · numbering as in the "
                "full ladder · PDFs follow this range</small>"
                % (focus[0] + 1, focus[1], len(s["sections"]))
                + act("Show all", "scope:full")
            )

        states = stage_reviews.stages(
            s["ladder"], stage_reviews.events(), s["version"])
        number = 1
        for i, (g, image) in enumerate(zip(s["sections"], self.images)):
            if focus and not focus[0] <= i < focus[1]:
                number += len(g["questions"])
                continue
            if challenge and i == challenge["index"]:
                parts.append(
                    '<div class="qb-boundary">'
                    '<strong>Higher complete</strong>'
                    '<span>Q%d</span>'
                    '<div>Optional challenge</div>'
                    '</div>'
                    % challenge["questions"]
                )
            if boundary and i == boundary["foundation_stages"]:
                parts.append(
                    '<div class="qb-boundary">'
                    '<strong>Foundation complete</strong>'
                    '<span>Q1–%d</span>'
                    '<div>Higher extension</div>'
                    '</div>'
                    % boundary["foundation_questions"]
                )

            rows = g["questions"]
            state = states.get(i + 1)
            parts.append(
                '<div class="stage"><span id="fbm%d">%s</span><details open class="fold" id="stage%d"><summary><span class="range">%d–%d</span>%s%s</summary><img alt="%s" src="%s">'
                % (
                    i,
                    self.feedback.mark(state),
                    i,
                    number,
                    number + len(rows) - 1,
                    tier_mark(progression.tier(
                        s["ladder"], s["version"], i + 1)),
                    esc(g["title"]),
                    esc(g["title"]),
                    image,
                )
            )
            parts.append(self.stage_tools(i, number, len(rows)))
            parts.append("</details>")
            parts.append(self.feedback.panel(i, number, len(rows), state))
            parts.append("</div>")
            number += len(rows)
        if focus and chosen == "review" and self.images:
            parts.append(self.review_end())
        # Extra cards have no grade, Ink index or teacher review record.
        extra = self.images[len(s["sections"]):]
        if extra:
            for n, ((title, _), image) in enumerate(zip(self.closing_problems(), extra), 1):
                parts.append(
                    '<div class="stage"><details open class="fold"><summary>'
                    '<span class="range">Challenge %d</span>%s</summary>'
                    '<img alt="%s" src="%s"></details></div>'
                    % (n, esc(title), esc(title), image))
        show(self.ladder, parts)

    def show_ladder(self):
        """The sheet at the stages chosen now, typesetting any not made yet."""
        first, last = self.focus or (0, len(self.sheet["sections"]))
        required = len(self.sheet["sections"]) + len(self.closing_problems())
        if self.images and len(self.images) >= required and all(self.images[first:last]):
            self.paint()
            return
        self.images = []
        self.paint("Typesetting…")
        self.work("ladder")

    def load(self, key, seed, snapshot=None):
        self.sheet = snapshot or ladders.build(self.bank, key, seed)
        self.images = []
        self.paint("Typesetting the ladder…")
        self.work("ladder")

    def work(self, kind, target=None):
        self.pending = True
        self.serial += 1
        token = self.serial
        s = self.sheet
        grades = self.show_grades
        selected_focus = getattr(self, "focus", None)
        ending = self.closing_problems() if s and kind in ("ladder", "pdf", "share", "key", "worked") else ()
        front = self.front_page(kind) if s else ""
        mode = self.pdf_mode(kind) if s else kind
        mail = self.mail

        def run():
            try:
                if kind == "note":
                    scope, item = target
                    value = console.input_alert("Review note", scope, "", "Save")
                    library.note(scope, item, value)
                    data = "Saved" if value.strip() else ""
                elif kind == "saved":
                    import dialogs

                    rows = library.recent()
                    labels = [
                        "%s · %s · %s" % (r["topic"], r["seed"] or "A", r["id"][:6])
                        for r in rows
                    ]
                    label = dialogs.list_dialog("Saved sets", labels)
                    data = None
                    if label:
                        path = (
                            library.HOME
                            / "sets"
                            / rows[labels.index(label)]["id"]
                            / "sheet.json"
                        )
                        data = json.loads(path.read_text(encoding="utf8"))
                else:
                    focus = selected_focus
                    ranged = focus and kind in (
                        "ladder", "pdf", "share", "key")
                    if kind == "worked" and (s["ladder"], s["version"]) == ("linear.full", 3):
                        ranged = bool(focus)
                    data = output.prepare(
                        s, mode=mode, grades=grades, ending=ending,
                        front=front, title=self.file_title(s),
                        stages=(focus[0] + 1, focus[1]) if ranged else None,
                        wanted=lambda: token == self.serial,
                    )
                    if data is None:
                        return
                    if kind == "ladder" and ranged:
                        # Only these stages were typeset. The rest are None.
                        data = ([None] * focus[0] + data
                                + [None] * (len(s["sections"]) - focus[1]))
                mail.put((token, kind, data, ""))
            except KeyboardInterrupt:
                mail.put((token, "cancel", None, ""))
            except Exception as exc:
                traceback.print_exc()
                mail.put((token, kind, None, str(exc)))

        threading.Thread(target=run, daemon=True).start()

    def receive(self):
        try:
            token, kind, data, error = self.mail.get_nowait()
        except queue.Empty:
            return
        if token != self.serial:
            return
        self.pending = False
        if error:
            console.hud_alert(error, "error", 3)
            if not self.images:
                self.paint()
            self.ladder.patch(".qb-msg", esc(error))
        elif kind == "ladder":
            self.images = data
            self.paint()
        elif kind == "saved" and data:
            self.load(data["ladder"], data["seed"], data)
        elif kind == "note" and data:
            console.hud_alert("Review saved")
        elif kind in ("pdf", "share", "key", "worked"):
            self.ladder.patch(".qb-msg", "")
            if kind == "share":
                console.open_in(data)
            else:
                console.quicklook(data)

    def load_geometry(self, seed, inspect_index=None):
        self.geo_serial += 1
        token = self.geo_serial
        self.geo_busy = True

        show(self.diagrams, [
            '<div class="geo-head">',
            '<div class="geo-kicker">QUESTIONBANK / GEOMETRY</div>',
            '<h2>Diagram gallery</h2>',
            '<small>Preparing mathematical illustrations…</small>',
            '</div>',
        ])

        mail = self.geo_mail

        def run():
            try:
                rows = diagram_gallery.examples(seed)
                mail.put((token, seed, inspect_index, rows, ""))
            except Exception as error:
                traceback.print_exc()
                mail.put((token, seed, inspect_index, None, str(error)))

        threading.Thread(target=run, daemon=True).start()

    def receive_geometry(self):
        try:
            token, seed, index, rows, error = self.geo_mail.get_nowait()
        except queue.Empty:
            return

        if token != self.geo_serial:
            return

        self.geo_busy = False
        if error:
            show(self.diagrams, [
                "<h2>Diagram gallery</h2>",
                "<small>" + esc(error) + "</small>",
                act("Try again", "geo:A"),
            ])
            return

        self.geo_rows = rows
        self.geo_seed = seed

        if index is None:
            self.paint_geometry()
        else:
            self.inspect_geometry(index)

    def paint_geometry(self):
        if self.geo_rows:
            show(
                self.diagrams,
                diagram_gallery.gallery(
                    self.geo_rows, self.geo_seed, act
                ),
            )

    def inspect_geometry(self, index):
        if 0 <= index < len(self.geo_rows):
            show(
                self.diagrams,
                diagram_gallery.inspect(
                    self.geo_rows, index, self.geo_seed, act
                ),
            )

    def geometry_action(self, kind, args):
        self.win.set_page("Diagrams")

        if kind == "inspect":
            self.inspect_geometry(int(args[0]))
            return

        if kind == "geonote":
            index = int(args[0])
            row = self.geo_rows[index]
            target = {
                "ladder": "perimeter.linear",
                "version": 1,
                "seed": self.geo_seed,
                "number": row["number"],
                "stage": row["stage"],
                "figure": row["scene"],
                "prompt": row["prompt"],
            }

            def save():
                try:
                    value = console.input_alert(
                        "Diagram review", row["name"], "", "Save"
                    )
                    if value.strip():
                        library.note("diagram", target, value)
                        console.hud_alert("Review saved")
                except KeyboardInterrupt:
                    pass
                except Exception:
                    traceback.print_exc()

            threading.Thread(target=save, daemon=True).start()
            return

        action = args[0]

        if action in ("open", "back") and self.geo_rows:
            self.paint_geometry()
            return

        if self.geo_busy:
            return

        if action == "17":
            self.load_geometry(17)
        elif action == "fresh":
            self.load_geometry(secrets.randbelow(999999) + 1)
        elif action == "another":
            self.load_geometry(
                secrets.randbelow(999999) + 1,
                int(args[1]),
            )
        else:
            self.load_geometry(0)

    def give_feedback(self, rest, text):
        """A button under a stage. In a review, Good moves on to the next."""
        good = self.feedback.tapped(rest, text)
        if self.feedback.failed:
            console.hud_alert(self.feedback.failed, "error", 3)
            return
        self.catalogue()
        if good and self.focus_label == "review":
            index = int(rest.partition(":")[0]) + 1
            self.scroll_to("stage%d" % index if index < self.focus[1]
                           else "fb-end")

    def scroll_to(self, name):
        self.ladder.run(
            "(function(){var n=document.getElementById('%s');"
            "if(n){(n.closest('.stage')||n).scrollIntoView("
            "{behavior:'smooth',block:'start'});}})()" % name)

    def approve_rest(self):
        first, last = self.focus or (0, len(self.sheet["sections"]))
        count = self.feedback.all_good(range(first, last))
        self.catalogue()
        console.hud_alert("%d marked good" % count if count
                          else "Every stage here has a verdict")

    def next_review(self):
        """The next open block: this ladder's first, then the newest."""
        from questionbank import review_queue

        waiting = stage_reviews.waiting(
            review_queue.ENTRIES, stage_reviews.events())
        start = self.focus[1] if self.focus else 0
        here = sorted((row for row in waiting if row[1]["ladder"] ==
                       self.sheet["ladder"] and row[1]["first"] > start),
                      key=lambda row: row[1]["first"])
        others = [row for row in waiting
                  if row[1]["ladder"] != self.sheet["ladder"]]
        found = here or others
        if not found:
            console.hud_alert("Nothing else to review", "success")
            return
        self.pick({"item": "review:%d" % found[0][0]})

    def review_end(self):
        """After a review block's last stage."""
        return ('<div class="fb-end" id="fb-end">'
                + act("The rest are good ✓", "allgood")
                + act("Next to review ›", "nextreview", "act first")
                + "</div>")

    def pick(self, data):
        kind, *args = data["item"].split(":")
        if kind == "ratio":
            self.geo_serial += 1
            self.geo_busy = False
            self.win.set_page("Diagrams")
            if args[0] == "open":
                parts = ratio_gallery.gallery(act)
            else:
                parts = ratio_gallery.inspect(
                    int(args[0]), args[1], act
                )
            show(self.diagrams, parts)
            return
        if kind == "angles":
            from . import angles_gallery
            self.geo_serial += 1
            self.geo_busy = False
            self.win.set_page("Diagrams")
            if args[0] == "open":
                parts = angles_gallery.gallery(act)
            else:
                parts = angles_gallery.inspect(int(args[0]), act)
            show(self.diagrams, parts)
            return
        if kind == "lines":
            self.geo_serial += 1
            self.geo_busy = False
            self.win.set_page("Diagrams")
            if args[0] == "open":
                parts = lines_gallery.gallery(act)
            else:
                parts = lines_gallery.inspect(
                    int(args[0]), args[1], act
                )
            show(self.diagrams, parts)
            return
        if kind == "frac":
            self.geo_serial += 1
            self.geo_busy = False
            self.win.set_page("Diagrams")
            if args[0] == "open":
                parts = fraction_gallery.gallery(act)
            else:
                parts = fraction_gallery.inspect(
                    int(args[0]), args[1], act
                )
            show(self.diagrams, parts)
            return
        if kind in ("geo", "inspect", "geonote"):
            self.geometry_action(kind, args)
            return
        s = self.sheet
        if kind == "fb":
            self.give_feedback(":".join(args), data.get("text"))
            return
        if kind == "allgood":
            self.approve_rest()
            return
        if kind == "nextreview":
            self.next_review()
            return
        if kind == "stage":
            number = int(args[1])
            self.win.set_page("Ladder")
            self.focus = (number - 1, number)
            self.focus_label = "review"
            if args[0] != s["ladder"]:
                self.load(args[0], 0)
            else:
                self.show_ladder()
            return
        if kind == "scope":
            from questionbank import progression
            plan = progression.published(s)
            if args[0] == "full" or plan is None:
                self.focus, self.focus_label = None, "full"
            else:
                self.focus = plan.bounds(args[0])
                self.focus_label = args[0]
            self.show_ladder()
            return
        if kind == "review":
            from questionbank import review_queue
            entry = review_queue.ENTRIES[int(args[0])]
            self.win.set_page("Ladder")
            self.focus = (entry["first"] - 1, entry["last"])
            self.focus_label = "review"
            if entry["ladder"] != s["ladder"]:
                self.load(entry["ladder"], 0)
            else:
                self.show_ladder()
            return
        if kind == "plan":
            self.focus, self.focus_label = None, "full"
            self.win.set_page("Ladder")
            index = int(args[1]) if len(args) > 1 else 0
            key = self.topics[int(args[0])]["plans"][index]["key"]
            if key != s["ladder"]:
                self.load(key, 0)
            else:
                self.show_ladder()
        elif kind in ("A", "17", "fresh", "retry"):
            seed = {"A": 0, "17": 17, "retry": s["seed"]}.get(
                kind, secrets.randbelow(999999) + 1
            )
            self.load(s["ladder"], seed, s if kind == "retry" else None)
        elif self.pending:
            console.hud_alert("Working…")
        elif kind == "grades":
            self.show_grades = not self.show_grades
            self.ladder.patch(
                ".qb-grades",
                "Grades on" if self.show_grades else "Grades off",
            )
        elif kind in ("share", "pdf", "key", "worked", "saved"):
            if kind != "saved":
                self.ladder.patch(".qb-msg", "Preparing PDF…")
            self.work(kind)
        elif kind in ("topic", "form"):
            t = self.topics[int(args[0])]
            self.work(
                "note",
                (
                    kind,
                    t["title"] if kind == "topic" else t["forms"][int(args[1])]["id"],
                ),
            )
        elif kind == "note":
            n = int(args[0])
            self.work(
                "note",
                (
                    "question",
                    dict(
                        sheet=s["id"],
                        seed=s["seed"],
                        ladder=s["ladder"],
                        version=s["version"],
                        number=n,
                        question=ladders.questions(s)[n - 1],
                    ),
                ),
            )


def main():
    return Studio().win