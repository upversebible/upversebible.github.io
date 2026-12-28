#!/usr/bin/env python3
"""/holy-week/ + /holy-week/print/ : Holy Week day by day (traffic agent preview, Dec 28 2026; spec: upverse-studio promo/seasonal/2027-holy-week-day-by-day).
Listening times come from the site's own BSB audio timings (the-bible-live/bsb/w); reading times use 238 words a minute.
Every quoted verse is taken from the-bible-live/bsb/b and checked word for word against the live /bsb/ chapter page; KJV from search/kjv.json.
Same frame as the Lent plan (_tools/lent_page.py). One stable URL, year in the title. For 2028 change EASTER (the computus checks it).
Run from the repo root: python3 _tools/holy_week_page.py"""
import datetime as dt, html, json, os, re
from lent_page import shell, W, B, KJV, easter
EASTER = dt.date(2027, 3, 28); Y = EASTER.year; PALM = EASTER - dt.timedelta(days=7); PATH = "/holy-week/"; E = html.escape
assert easter(Y) == EASTER
TITLE = f"Holy Week Day by Day {Y}: Timeline and Readings | UpVerse"
DESC = f"What happened each day of Holy Week, Palm Sunday (Mar {PALM.day}) to Easter (Mar {EASTER.day}, {Y}), with a Gospel reading for each day to read or hear in the BSB."
PTITLE = f"Printable Holy Week Reading Plan {Y}: 8-Day Checklist | UpVerse"
PDESC = f"Print the Holy Week reading plan on one page: one Gospel reading for each day from Palm Sunday, March {PALM.day}, to Easter Sunday, March {EASTER.day}, {Y}."
D = json.load(open("the-bible-live/bsb/data.json", encoding="utf-8")); OFF = [0]
for c in D["c"]: OFF.append(OFF[-1] + c)
BK = {"Matthew": (39, "matthew"), "Mark": (40, "mark"), "Luke": (41, "luke"), "John": (42, "john")}
_t, _w = {}, {}
def txt(b): return _t.setdefault(b, json.load(open(f"the-bible-live/bsb/b/{b}.json", encoding="utf-8"))["v"])
def tim(b): return _w.setdefault(b, json.load(open(f"the-bible-live/bsb/w/{b}.json", encoding="utf-8")))
def live(slug, c, v):   # the verse as the live chapter page shows it
    m = re.search(rf'<p id="v{v}"[^>]*>(.*?)</p>', open(f"bsb/{slug}/{c}/index.html", encoding="utf-8").read(), re.S); assert m, (slug, c, v)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.sub(r'<a class="vn".*?</a>', "", m[1])))).strip()
def bsb(book, c, v):
    b, slug = BK[book]; t = txt(b)[c - 1][v - 1]; assert re.sub(r"\s+", " ", t).strip() == live(slug, c, v), (book, c, v, t, live(slug, c, v)); return t
def kjv(book, c, v): return KJV[BK[book][0]][c - 1][v - 1]
def parse(r):
    m = re.match(r"(\w+) (\d+):(\d+)(?:–(?:(\d+):)?(\d+))?$", r); c1, v1 = int(m[2]), int(m[3])
    return m[1], c1, v1, int(m[4] or c1), int(m[5] or v1)
def seg(r):
    book, c1, v1, c2, v2 = parse(r); b, slug = BK[book]; secs = words = 0
    for c in range(c1, c2 + 1):
        vs = tim(b)[c - 1]; dur = D["d"][OFF[b] + c - 1]; a = v1 if c == c1 else 1; z = v2 if c == c2 else len(vs)
        secs += (vs[z][0] if z < len(vs) else dur) - (vs[a - 1][0] if a > 1 else 0.0); words += sum(len(x) for x in vs[a - 1:z])
    url = f"/bsb/{slug}/{c1}/" + (f"#v{v1}" if v1 > 1 else ""); p = f"bsb/{slug}/{c1}/index.html"
    assert os.path.exists(p) and (v1 == 1 or f'id="v{v1}"' in open(p, encoding="utf-8").read()), url
    return secs / 60, words / 238, url
# day offset from Palm Sunday, name, what the text records, main reading, short option, parallels, time-marker verses, how sure the day is
DAYS = [
 (0, "Palm Sunday", "Jesus rides into Jerusalem on a young donkey. The crowds spread their cloaks and branches on the road and shout “Hosanna!”",
  "Mark 11:1–11", None, ["Matthew 21:1–11", "Luke 19:28–44", "John 12:12–19"], [("John", 12, 1), ("John", 12, 12)],
  "Traditional. John counts “six days before the Passover” and then “the next day”, but no Gospel names the weekday."),
 (1, "Monday", "Jesus curses a fig tree with no fruit and drives the buyers and sellers out of the temple.",
  "Mark 11:12–19", None, ["Matthew 21:12–22", "Luke 19:45–48"], [("Mark", 11, 12)],
  "Mark marks it “the next day”. Matthew tells the temple cleansing right after the entry, with no day break."),
 (2, "Tuesday", "The fig tree has withered. Jesus is questioned in the temple, teaches in parables, praises the widow’s offering and foretells the temple’s fall.",
  "Mark 11:20–13:37", "Mark 11:20–12:12", ["Matthew 21:23–25:46", "Luke 20:1–21:38"], [("Mark", 11, 20)],
  "Mark marks it “in the morning” after Monday. It is the longest day in the Gospels."),
 (3, "Wednesday", "The chief priests and scribes look for a way to arrest Jesus. A woman anoints Him at Bethany, and Judas agrees to betray Him.",
  "Mark 14:1–11", None, ["Matthew 26:1–16", "Luke 22:1–6"], [("Mark", 14, 1)],
  "Mark says the Passover was “two days away”. Calling it Wednesday is traditional, and John 12:1–8 places an anointing at Bethany six days before the Passover."),
 (4, "Maundy Thursday", "The Last Supper, the prayer in Gethsemane, the arrest, and Peter’s denial.",
  "Mark 14:12–72", None, ["Matthew 26:17–75", "Luke 22:7–71", "John 13:1–18:27"], [("Mark", 14, 12)],
  "Mark names the day: the first day of the Feast of Unleavened Bread, when the Passover lamb was sacrificed."),
 (5, "Good Friday", "Jesus stands before Pilate, is crucified at the third hour, and dies after darkness from the sixth to the ninth hour. Joseph of Arimathea buries Him.",
  "Mark 15:1–47", None, ["Matthew 27:1–61", "Luke 23:1–56", "John 18:28–19:42"], [("Mark", 15, 25), ("Mark", 15, 33)],
  "Stated in the text: Mark 15:42 calls it “Preparation Day (that is, the day before the Sabbath)”."),
 (6, "Holy Saturday", "The Sabbath. The chief priests have the tomb sealed and guarded, and the women rest.",
  "Matthew 27:62–66", None, ["Luke 23:56"], [("Matthew", 27, 62), ("Luke", 23, 56)],
  "Stated in the text: “the next day, the one after Preparation Day”, and the women rested “on the Sabbath”."),
 (7, "Easter Sunday", "The women find the stone rolled away and the tomb empty. The angel tells them: “He has risen!”",
  "Mark 16:1–8", None, ["Matthew 28:1–20", "Luke 24:1–53", "John 20:1–31"], [("Mark", 16, 2)],
  "Stated in the text: “very early on the first day of the week”."),
]
R = lambda x: max(1, round(x))
ROWS = []
for off, name, what, main, short, par, marks, sure in DAYS:
    lm, rm, url = seg(main); ROWS.append(dict(date=PALM + dt.timedelta(days=off), name=name, what=what, main=main, url=url, lm=lm, rm=rm,
        short=(short, *seg(short)) if short else None, par=[(p, seg(p)[2]) for p in par], marks=marks, sure=sure))
TOT = sum(r["lm"] for r in ROWS); TOTR = sum(r["rm"] for r in ROWS); LONG = max(ROWS, key=lambda r: r["lm"]); assert LONG["name"] == "Tuesday"
assert "Preparation Day (that is, the day before the Sabbath)" in bsb("Mark", 15, 42)
assert "palm" in bsb("John", 12, 13).lower()
L = lambda d: f"{d:%B} {d.day}"
def q(book, c, v, sep=" "):   # BSB quote with link
    b, slug = BK[book]; return f"“{E(bsb(book, c, v))}” (<a href=\"/bsb/{slug}/{c}/#v{v}\">{book} {c}:{v}</a>, BSB)"
def card(r):
    sh = ""
    if r["short"]:
        s, lm, rm, u = r["short"]; sh = f'<p style="margin:8px 0 0">Short on time? Start with <a data-plan href="{u}">{E(s)}</a> ({R(rm)} min read · {R(lm)} min listen) and read the rest later in the day.</p>'
    par = ", ".join(f'<a data-plan href="{u}">{E(p)}</a>' for p, u in r["par"])
    marks = " ".join(f"<p class=\"hwq\">{q(*m)}</p>" for m in r["marks"])
    return (f'<div class="card hw" id="{r["name"].lower().replace(" ", "-")}"><h3 style="margin:0 0 4px">{E(r["name"])} <small>{r["date"]:%a}, {L(r["date"])}, {Y}</small></h3>'
            f'<p style="margin:0 0 10px">{E(r["what"])}</p>'
            f'<p style="margin:0"><a class="btn" data-plan href="{r["url"]}">Read or listen: {E(r["main"])}</a></p><p style="margin:4px 0 0"><small class="lt">{R(r["rm"])} min read · {R(r["lm"])} min listen</small></p>{sh}'
            f'<p style="margin:10px 0 0"><small>Also in {par}</small></p>'
            f'<div class="hwm"><p style="margin:12px 0 4px"><b>What the text says about the day</b></p>{marks}<p style="margin:4px 0 0"><small>{E(r["sure"])}</small></p></div></div>')
FAQ = [
 ("What happened on each day of Holy Week?",
  "<ul class=\"hwl\">" + "".join(f'<li><a href="#{r["name"].lower().replace(" ", "-")}"><b>{E(r["name"])}</b></a>: {E(r["what"])}</li>' for r in ROWS) + "</ul>"),
 (f"When is Holy Week in {Y}?",
  f"<p>Holy Week runs from Palm Sunday, March {PALM.day}, to Easter Sunday, March {EASTER.day}, {Y}, in the Western church calendar. Good Friday is March {EASTER.day - 2}.</p>"),
 ("Does the Bible say which day Jesus entered Jerusalem?",
  f"<p>Not by weekday name. John gives the count: {q('John', 12, 1)} Then: {q('John', 12, 12)} John also records the branches: {q('John', 12, 13)} The name Palm Sunday comes from church tradition.</p>"),
 ("What happened on Holy Saturday?",
  f"<p>Matthew records that the chief priests and Pharisees asked Pilate to secure the tomb, and it was sealed and guarded (<a href=\"/bsb/matthew/27/#v62\">Matthew 27:62–66</a>). Luke says of the women: {q('Luke', 23, 56)}</p>"),
 ("What time was Jesus crucified?",
  f"<p>Mark says the third hour, about 9 in the morning by Jewish reckoning from sunrise: {q('Mark', 15, 25)} Darkness followed from the sixth to the ninth hour (<a href=\"/bsb/mark/15/#v33\">Mark 15:33–34</a>). John 19:14 says it was “about the sixth hour” when Pilate presented Jesus to the crowd.</p>"),
 ("How long does it take to read the Holy Week story?",
  f"<p>All eight readings on this page take about {R(TOT)} minutes to listen to, or about {R(TOTR)} minutes to read. {LONG['name']} is the long one, about {R(LONG['lm'])} minutes of audio, with a shorter option on its card.</p>"),
]
CSS = ("<style>.hw{margin:0 0 14px}.hw h3 small{font-weight:400;font-size:16px;color:var(--muted);margin-left:6px}.hw .btn{margin:0}.hw small{color:var(--muted);font-size:15px}"
       ".hwm{border-top:1px solid var(--line);margin-top:12px}.hwq{margin:0 0 6px;font-size:16px;line-height:1.5}.hwl{padding-left:20px}.hwl li{margin:6px 0}</style>")
def page():
    today = dt.date.today(); f = "holy-week/index.html"; pub = re.search(r'"datePublished": "([^"]+)"', open(f, encoding="utf-8").read())[1] if os.path.exists(f) else today.isoformat()
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"Holy Week day by day {Y}", "description": DESC, "inLanguage": "en", "mainEntityOfPage": B + PATH, "publisher": {"@id": B + "/#organization"},
         "author": {"@type": "Organization", "name": "UpVerse Bible Editorial Team", "url": B + "/about/"}, "datePublished": pub, "dateModified": today.isoformat(), "image": [B + "/og.png"]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "The life of Jesus", "item": B + "/life-of-jesus/"}, {"@type": "ListItem", "position": 2, "name": "Holy Week day by day", "item": B + PATH}]}]}
    m = W(f'<p class="crumbs"><a href="/life-of-jesus/">The life of Jesus</a> › Holy Week day by day</p><span class="pill">Berean Standard Bible</span>'
          f'<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Holy Week day by day</h1>'
          f'<p class="uv-byline" style="font-size:15px;color:var(--muted);margin:6px 0 14px">By <a href="/about/" style="color:inherit">the UpVerse Bible editorial team</a> · Updated <time datetime="{today}">{L(today)}, {today.year}</time></p>'
          f'<p class="lead" style="max-width:none">Holy Week runs from Palm Sunday to Easter Sunday: in {Y}, March {PALM.day} to March {EASTER.day}. Here is what the Gospels record for each day, with one reading a day from Mark, the Gospel that marks the days most clearly, '
          f'and the other Gospels alongside. Every reading can be heard aloud in the Berean Standard Bible, about {R(TOT)} minutes for the whole week. For each day we show the words the text itself uses to mark it, and say when a weekday name comes from tradition.</p>'
          f'<p style="margin:18px 0 0"><a class="btn" href="{PATH}print/">Print the one-page checklist</a></p>'
          '<p><label>Reading links <select id="plan-version" style="font:inherit;padding:6px"><option value="bsb">Berean Standard Bible</option><option value="bible">King James Version</option></select></label></p>'
          '<script>document.getElementById("plan-version").onchange=function(){var k=this.value==="bible";for(const a of document.querySelectorAll("a[data-plan]"))a.pathname=a.pathname.replace(/^\\/(bsb|bible)\\//,"/"+this.value+"/");'
          'for(const x of document.querySelectorAll(".hw .lt"))x.hidden=k}</script>', "40px 0 10px")
    m += W(f'<p>Holy Week is the last part of <a href="/life-of-jesus/#the-final-week">the life of Jesus</a>, and the <a href="/bible-timeline/#crucifixion">crucifixion</a> and <a href="/bible-timeline/#resurrection">resurrection</a> '
           f'sit at the center of the Bible timeline. If you are following the <a href="/lent-reading-plan/">Lent reading plan</a>, its last six days read Matthew’s account of this same week.</p>')
    m += W('<h2>The eight days</h2>' + "".join(map(card, ROWS)))
    m += W(f'<div class="card"><h2 style="font-size:24px;margin:0 0 12px">The verse for Easter morning</h2><blockquote class="kjv bsb"><sup>6</sup><span>{E(bsb("Mark", 16, 6))}</span><cite><a href="/bsb/mark/16/#v6">Mark 16:6 (BSB)</a></cite></blockquote>'
           f'<p class="bsbq kjvq"><span class="bsbl">KJV</span><sup>6</sup> <span>{E(kjv("Mark", 16, 6))}</span><a class="bsbr" href="/bible/mark/16/#v6">King James Version →</a></p></div>')
    m += W("<h2>Questions about Holy Week</h2>" + "".join(f"<h3>{E(a)}</h3>{b}" for a, b in FAQ) +
           '<p><small>Listening times are the real length of our Berean Standard Bible audio, read by Barry Hays. Reading times use 238 words a minute, an average silent reading speed. Hours of the day follow the Gospels’ own counting. Readings that start partway through a chapter open at their first verse; the chapter audio plays the whole chapter.</small></p>'
           '<h2>Keep reading</h2><p class="links"><a href="/stories/the-resurrection-of-jesus/">The resurrection of Jesus</a><a href="/verses/easter-bible-verses/">Easter Bible verses</a><a href="/verses/bible-verses-about-the-cross/">Bible verses about the cross</a>'
           '<a href="/verses/bible-verses-about-resurrection/">Bible verses about resurrection</a><a href="/prophecies-about-jesus/">Prophecies about Jesus</a><a href="/lent-reading-plan/">Lent Bible reading plan</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p>', "20px 0")
    m += ('<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Hear the whole Bible read aloud</h2><p style="margin:8px 0 0;max-width:560px">UpVerse is a free Bible app for iPhone: a daily verse, Lock Screen widgets, '
          'and the Berean Standard Bible read aloud by Barry Hays, with each verse highlighted. No ads.</p></div><a class="btn" href="https://apps.apple.com/app/id6839408539">Get UpVerse on the App Store</a></div></div></section>')
    return og(shell("bible-reading-plan/index.html", TITLE, DESC, PATH, m, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script>\n' + CSS))
def og(s):   # the frame carries the New Year plan's share image; use the site's default card instead (a Holy Week image needs TW)
    s = s.replace(B + "/img/home/upverse-reading-plan-share.jpg", B + "/og.png")
    return re.sub(r'(<meta (?:property="og:image:alt"|name="twitter:image:alt") content=")[^"]*', r"\1UpVerse Bible: Holy Week day by day, with readings to read or hear", s)
def printable():
    rows = "".join(f'<div class="qrow"><span class="qbox" aria-hidden="true"></span><span class="qdate">{r["date"]:%a} {r["date"]:%b} {r["date"].day}</span><span class="qread">{E(r["name"])}: {E(r["main"])}</span></div>' for r in ROWS)
    m = (f'<div class="pq"><header class="noprint"><p class="crumbs"><a href="{PATH}">Holy Week day by day</a> › Printable checklist</p><h1>Printable Holy Week reading plan {Y}</h1>'
         '<p class="lead" style="max-width:none">One reading for each day of Holy Week on one page, with a box to tick. Use it with any Bible. Print it on letter or A4 paper.</p>'
         f'<div class="ptools"><button class="btn" type="button" onclick="window.print()">Print the checklist (1 page)</button><a class="btn2" href="{PATH}">Back to Holy Week day by day</a></div></header>'
         f'<section class="qpage" aria-label="Holy Week {Y}"><h2>Holy Week day by day, {Y}</h2><p class="qsub">Palm Sunday, March {PALM.day}, to Easter Sunday, March {EASTER.day} · one reading a day, mostly from Mark</p>'
         f'<div class="qcols">{rows}</div><p class="qfoot">Read and listen free at upversebible.com/holy-week</p></section></div>')
    return og(shell("bible-reading-plan/print/index.html", PTITLE, PDESC, PATH + "print/", m))
SEE = ["lent-reading-plan", "verses/easter-bible-verses", "stories/the-resurrection-of-jesus", "life-of-jesus"]
def main():
    os.makedirs("holy-week/print", exist_ok=True); a, p = page(), printable()
    open("holy-week/index.html", "w", encoding="utf-8").write(a); open("holy-week/print/index.html", "w", encoding="utf-8").write(p)
    k = "holy-week"
    blk = f'<!--XP:{k}--><section style="padding:6px 0 18px"><div class="wrap" style="max-width:820px"><p style="margin:0"><strong>See also:</strong> <a href="{PATH}">Holy Week day by day</a></p></div></section><!--/XP:{k}-->'
    for q_ in SEE:
        f = q_ + "/index.html"; s = re.sub(rf"<!--XP:{k}-->.*?<!--/XP:{k}-->", "", open(f, encoding="utf-8").read(), flags=re.S)
        i = s.find('<section class="sec after"><div class="wrap"><div class="dark">'); i = s.rindex("</main>") if i < 0 else i
        open(f, "w", encoding="utf-8").write(s[:i] + blk + s[i:])
    s = open("sitemap.xml", encoding="utf-8").read(); line = f"<url><loc>{B}{PATH}</loc><lastmod>{dt.date.today()}</lastmod></url>"
    if f"<loc>{B}{PATH}</loc>" not in s:   # in the middle, after the Lent plan, so later end-of-file appends on main still merge
        anchor = re.search(rf"[ \t]*<url><loc>{re.escape(B)}/lent-reading-plan/</loc>.*?</url>\n", s)
        s = s[:anchor.end()] + "  " + line + "\n" + s[anchor.end():] if anchor else s.replace("</urlset>", "  " + line + "\n</urlset>")
        open("sitemap.xml", "w", encoding="utf-8").write(s)
    print("title", len(TITLE), "desc", len(DESC), "ptitle", len(PTITLE), "pdesc", len(PDESC), f"total listen {TOT:.1f} read {TOTR:.1f}")
    for r in ROWS: print(r["date"], r["name"], r["main"], f'{r["lm"]:.1f}/{r["rm"]:.1f}', r["short"][:1] if r["short"] else "")
if __name__ == "__main__": main()
