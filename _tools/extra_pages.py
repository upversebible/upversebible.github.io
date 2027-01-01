#!/usr/bin/env python3
"""Editor-approved standalone pages (seasonal hubs etc.) + their inbound links. Approved in the Editorial Desk.
  python3 -I _tools/extra_pages.py
Renders each page with the site theme, adds it to the sitemap, completes structured data, and inserts a small
"See also" link block (between <!--XP:slug--> markers) on related pages. Safe to run repeatedly; also run by the full build.
"""
import os, re, json, html, glob, datetime
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(SITE, "_tools")
exec(open(os.path.join(T, "theme.py")).read())
exec(open(os.path.join(T, "arch_data.py")).read())
KJVQ = json.load(open(os.path.join(SITE, "search", "kjv.json")))
REDQ = json.load(open(os.path.join(T, "red.json")))
urls = []
def write(path, s):
    os.makedirs(f"{SITE}{path}", exist_ok=True); open(f"{SITE}{path}index.html", "w").write(s)
def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}
def appbox():
    return f"""<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Hear the whole Bible read aloud</h2>
<p style="margin:8px 0 0;max-width:560px">Get free daily verses and Lock Screen widgets on iPhone. Listen to the BSB with Barry Hays or the KJV with Michael, an AI voice. No ads.</p></div>
<a class="btn" href="{APP}">Get UpVerse on the App Store</a></div></div></section>"""
exec(open(os.path.join(T, "news_build.py")).read())   # nref, nquote, _bslug, BOOKNAMES

def rslug(r):
    b, c, vs = nref(r); return f"{_bslug(b)}-{c}-{vs[0]}" + (f"-{vs[-1]}" if len(vs) > 1 else "")
def audio_for(r):
    s = rslug(r).replace("psalms-", "psalm-")
    for pre in ("t-", "tl-", "lj-", ""):
        if os.path.exists(f"{SITE}/audio/{pre}{s}.m4a"): return f"/audio/{pre}{s}.m4a"
    return None
def bdir(b):   # folder name under /bible/ (Revelation lives at /bible/revelation-of-john/)
    return "revelation-of-john" if b == 65 else _bslug(b)
def chap_link(r):
    b, c, vs = nref(r); return f"/bible/{bdir(b)}/{c}/#v{vs[0]}"
def verse_card(r, h2=True):
    a = audio_for(r); b, c, _ = nref(r)
    u = chap_link(r)
    listen = (f'<div class="vtools">{listen_btn(a, r, by=False)}</div>' if a else
              f'<div class="vtools"><a class="lbtn" href="{u}"><span class="pi">{PLAY_SVG}</span><span>Read &amp; listen to {html.escape(BOOKNAMES[b])} {c}</span></a></div>')
    head = f'<div class="vh"><h2><a href="{u}">{html.escape(r)}</a></h2><a class="ctx" href="{u}">Read in context →</a></div>' if h2 else ""
    return f'<section style="padding:0"><div class="wrap" style="max-width:820px"><article class="vcard">{head}<div class="scripture">{nquote(r)}</div>{listen}</article></div></section>'

TODAY = datetime.date.today().isoformat()

# ---------------- Page 1: Prophecies About the Birth of Jesus ----------------
BIRTH = [
 ("The offspring of the woman", "Genesis 3:15", "Galatians 4:4", "first-gospel", "Christians have long called this the first promise of a Redeemer; Paul says God's Son was “made of a woman”."),
 ("A ruler from Judah", "Genesis 49:10", "Luke 3:33-34", None, "Luke traces Jesus' family line through Judah. The meaning of “Shiloh” is debated."),
 ("A Star out of Jacob", "Numbers 24:17", "Matthew 2:2", None, "Matthew does not quote Numbers; many Christians connect the star of Bethlehem to this verse. That connection is an interpretation."),
 ("Born of a virgin", "Isaiah 7:14", "Matthew 1:22-23", "virgin-birth", "Matthew quotes Isaiah directly. Jewish readers translate the Hebrew word as “young woman”; the KJV and Matthew's Greek read “virgin”."),
 ("A child with a divine name on David's throne", "Isaiah 9:6", "Luke 1:31-33", None, "The angel tells Mary her son will receive “the throne of his father David”."),
 ("A Branch from Jesse, David's family", "Isaiah 11:1", "Luke 1:31-33", "son-of-david", "Jesse was King David's father; the Gospels present Jesus as the Son of David."),
 ("Born in Bethlehem", "Micah 5:2", "Matthew 2:5-6", "born-in-bethlehem", "The chief priests quote Micah to Herod when the wise men ask where the King was to be born."),
 ("Weeping in Ramah", "Jeremiah 31:15", "Matthew 2:17-18", None, "Matthew applies Jeremiah's lament to Herod's killing of Bethlehem's children."),
 ("Called out of Egypt", "Hosea 11:1", "Matthew 2:14-15", "out-of-egypt", "Hosea speaks of Israel; Matthew sees Jesus retracing Israel's story. It is a pattern, not a prediction in the usual sense."),
 ("A messenger to prepare the way", "Malachi 3:1", "Matthew 11:10", "messenger-prepares-the-way", "Jesus himself applies Malachi's words to John the Baptist, whose birth Luke tells alongside his own."),
]
def page_birth():
    path = "/bible-prophecies/birth-of-jesus/"
    title = "Prophecies About the Birth of Jesus (KJV) | UpVerse Bible"
    desc = "Ten Old Testament prophecies Christians connect with the birth of Jesus, each beside its New Testament fulfillment in the King James Bible."
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Prophecies About the Birth of Jesus (KJV)", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Bible prophecies", "/bible-prophecies/"), ("Birth of Jesus", path)])]}).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="explore")
    s += ('<section class="sec" style="padding-bottom:20px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/bible-prophecies/">Bible prophecies</a> › Birth of Jesus</p><span class="pill">Advent &amp; Christmas</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Prophecies about the birth of Jesus</h1>'
          '<p class="lead" style="max-width:none">The Old Testament contains passages that Christians have long read as pointing to the birth of Jesus: '
          'that the Messiah would come from the line of David, be born in Bethlehem and be born of a virgin. The Gospels of Matthew and Luke tell the '
          'Christmas story with these words in mind. Here are ten of them, each beside its New Testament fulfillment in the King James Version.</p></div></section>')
    for i, (t, ot, nt, link, note) in enumerate(BIRTH, 1):
        more = f' <a href="/bible-prophecies/{link}/">More on this prophecy →</a>' if link else ""
        s += (f'<section style="padding:10px 0"><div class="wrap" style="max-width:820px"><div class="card"><h2 style="font-size:24px;margin:0 0 12px">{i}. {html.escape(t)}</h2>'
              f'<p class="muted" style="margin:0 0 4px"><strong>Prophecy</strong></p>{nquote(ot)}<p class="muted" style="margin:12px 0 4px"><strong>Fulfillment</strong></p>{nquote(nt)}'
              f'<p style="margin:10px 0 0">{html.escape(note)}{more}</p></div></div></section>')
    s += ('<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:820px"><h2>A note on interpretation</h2>'
          '<p>Christians read these passages in light of Jesus, following the Gospel writers. Jewish interpreters read many of them differently, and some '
          '(Hosea 11:1, Jeremiah 31:15) first described events in Israel’s own history; Matthew presents Jesus as fulfilling them by repeating and '
          'completing that story. This page sets the texts side by side so you can see the connections for yourself.</p>'
          '<h2>Keep reading</h2><p class="links"><a href="/stories/the-birth-of-jesus/">The birth of Jesus (story)</a><a href="/verses/christmas-bible-verses/">Christmas Bible verses</a>'
          '<a href="/bible-timeline/annunciation/">The Annunciation</a><a href="/bible-timeline/birth-of-jesus/">The birth of Jesus (timeline)</a>'
          '<a href="/bible-timeline/shepherds/">The shepherds</a><a href="/bible-timeline/wise-men/">The wise men</a><a href="/bible-timeline/flight-into-egypt/">The flight into Egypt</a>'
          '<a href="/prophecies-about-jesus/">All messianic prophecies</a><a href="/bible/luke/2/">Read Luke 2</a></p></div></section>')
    s += appbox() + footer(); write(path, s); urls.append(path)

# ---------------- Page 2: Christmas Bible Verses ----------------
XMAS = [("Prophecies of His coming", ["Isaiah 9:6", "Isaiah 7:14", "Micah 5:2"]),
        ("The Christmas story", ["Luke 1:30-31", "Luke 1:46-47", "Luke 2:7", "Luke 2:10-11", "Luke 2:14", "Luke 2:19", "Matthew 2:10-11", "Luke 2:29-30"]),
        ("Why He came", ["John 1:14", "John 3:16", "Galatians 4:4", "1 John 4:9"]),
        ("For Christmas cards and blessings", ["Romans 15:13"])]
def page_xmas():
    path = "/verses/christmas-bible-verses/"
    title = "Christmas Bible Verses (KJV) | UpVerse Bible"
    desc = "The best-loved Christmas Bible verses in the King James Version: Isaiah 9:6, Luke 2:10-11, Luke 2:14, John 3:16 and more, with read-aloud."
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Christmas Bible Verses (KJV)", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Bible verses", "/verses/"), ("Christmas Bible verses", path)])]}).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="verses")
    s += ('<section class="sec" style="padding-bottom:20px"><div class="wrap" style="max-width:820px"><span class="pill">King James Version</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Christmas Bible verses</h1>'
          '<p class="lead">The Christmas story is told in Luke 1–2 and Matthew 1–2, and announced centuries earlier by the prophets. These are the '
          'best-loved Christmas verses in the King James Version, the words many of us first heard read aloud at church or at home. Tap play to hear a verse, '
          'or open the chapter to read and listen to the whole passage.</p></div></section>')
    for h, refs in XMAS:
        s += f'<section style="padding:18px 0 0"><div class="wrap" style="max-width:820px"><h2 style="margin:0">{html.escape(h)}</h2></div></section>'
        s += "".join(verse_card(r) for r in refs)
        if h.startswith("For Christmas cards"):
            s += ('<section style="padding:10px 0"><div class="wrap" style="max-width:820px"><p class="muted">Also lovely in a card: Luke 2:14 '
                  '(“Glory to God in the highest…”) and Isaiah 9:6 (“For unto us a child is born…”), both above.</p></div></section>')
    s += ('<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:820px"><h2>Keep reading</h2><p class="links">'
          '<a href="/bible-prophecies/birth-of-jesus/">Prophecies about the birth of Jesus</a><a href="/stories/the-birth-of-jesus/">The birth of Jesus (story)</a>'
          '<a href="/bible/luke/2/">Read and listen to Luke 2</a><a href="/verses/bible-verses-about-hope/">Bible verses about hope</a>'
          '<a href="/verses/bible-verses-about-peace/">Bible verses about peace</a><a href="/verses/">All Bible verse topics</a></p></div></section>')
    s += appbox() + footer(); write(path, s); urls.append(path)

# ---------------- Page 3: New Year Bible Verses (approved Dec 4 2026) ----------------
NEWYEAR = [("God's faithfulness every morning", ["Lamentations 3:22-23", "Psalm 65:11", "Deuteronomy 11:12"]),
           ("A new beginning", ["Isaiah 43:18-19", "2 Corinthians 5:17", "Revelation 21:5"]),
           ("Pressing forward", ["Philippians 3:13-14", "Isaiah 40:31", "Joshua 1:9"]),
           ("Wisdom for the days ahead", ["Psalm 90:12", "Proverbs 3:5-6", "James 4:14", "Ecclesiastes 3:1"])]
def page_newyear():
    path = "/verses/new-year-bible-verses/"
    title = "New Year Bible Verses (KJV) | UpVerse Bible"
    desc = "Bible verses for the New Year in the King James Version: Lamentations 3:22-23, Isaiah 43:18-19, Philippians 3:13-14 and more, with read-aloud."
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "New Year Bible Verses (KJV)", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Bible verses", "/verses/"), ("New Year Bible verses", path)])]}).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="verses")
    s += ('<section class="sec" style="padding-bottom:20px"><div class="wrap" style="max-width:820px"><span class="pill">King James Version</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">New Year Bible verses</h1>'
          '<p class="lead">A new year is a good time to start again with Scripture. These verses speak of God’s mercies that are new every morning, '
          'of the new life He gives, and of wisdom for the days ahead, all in the King James Version. Tap play to hear a verse, or open the chapter to read and '
          'listen to the whole passage.</p></div></section>')
    for h, refs in NEWYEAR:
        s += f'<section style="padding:18px 0 0"><div class="wrap" style="max-width:820px"><h2 style="margin:0">{html.escape(h)}</h2></div></section>'
        s += "".join(verse_card(r) for r in refs)
    s += ('<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:820px"><h2>Start the year in the Word</h2>'
          f'<p>Want to read the whole Bible this year? Our <a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a> takes you from Genesis to Revelation '
          'in 365 days, about three or four chapters a day.</p><h2>Keep reading</h2><p class="links">'
          f'<a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a><a href="/verses/bible-verses-about-hope/">Bible verses about hope</a>'
          '<a href="/verses/bible-verses-about-peace/">Bible verses about peace</a><a href="/verses/christmas-bible-verses/">Christmas Bible verses</a>'
          '<a href="/bible/lamentations/3/">Read and listen to Lamentations 3</a><a href="/verses/">All Bible verse topics</a></p></div></section>')
    s += appbox() + footer(); write(path, s); urls.append(path)

# ---------------- Page 4: Bible reading plan for 2027 (approved Dec 4 2026) ----------------
PLAN_YEAR = 2027
def plan_days():
    import calendar
    if calendar.isleap(PLAN_YEAR):   # 366 days: decide the Feb 29 policy (e.g. a catch-up day) before rolling over
        raise SystemExit(f"PLAN_YEAR {PLAN_YEAR} is a leap year: add a Feb 29 policy to plan_days() first")
    chs = [(b, c) for b in range(66) for c in range(1, len(KJVQ[b]) + 1)]
    n = len(chs); return [chs[d * n // 365:(d + 1) * n // 365] for d in range(365)]
def matt_day():   # date the plan reaches Matthew 1, computed so the text stays right when PLAN_YEAR changes
    for i, chs in enumerate(plan_days()):
        if (39, 1) in chs: d = datetime.date(PLAN_YEAR, 1, 1) + datetime.timedelta(days=i); return f"{d.strftime('%B')} {d.day}"
def day_html(chs):
    out, cur = [], None
    for b, c in chs:
        u = f"/bible/{bdir(b)}/{c}/"
        if b != cur:
            if out: out.append("; ")
            out.append(f'<a href="{u}">{html.escape(BOOKNAMES[b])} {c}</a>'); cur = b
        else: out.append(f', <a href="{u}">{c}</a>')
    return "".join(out)
def page_plan():
    path = "/bible-reading-plan/"
    title = f"Bible Reading Plan for {PLAN_YEAR} (KJV) | UpVerse Bible"
    desc = f"Read the whole King James Bible in {PLAN_YEAR}: a free 365-day plan from Genesis to Revelation, about three or four chapters a day, with every chapter linked."
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"Bible Reading Plan for {PLAN_YEAR} (KJV)", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Bible reading plan", path)])]}).replace("<", "\\u003c")
    s = head(title, desc, path, image=f"{BASE}/img/home/upverse-reading-plan-share.jpg",
             extra='<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="UpVerse Bible: A daily rhythm with Scripture. Daily Bible verse, KJV audio Bible, and reading plans."><meta name="twitter:image:alt" content="UpVerse Bible: A daily rhythm with Scripture. Daily Bible verse, KJV audio Bible, and reading plans.">\n' + f'<script type="application/ld+json">{ld}</script>\n') + header(active="explore")
    s += ('<section class="sec" style="padding-bottom:20px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Bible reading plan</p><span class="pill">King James Version</span>'
          f'<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Bible reading plan for {PLAN_YEAR}</h1>'
          f'<p class="lead" style="max-width:none">Read the whole Bible in {PLAN_YEAR}. This free plan takes you through all 1,189 chapters of the King James Version '
          'in order, from Genesis to Revelation, in 365 days: about three or four chapters a day: roughly 10 minutes of reading or 14 minutes of listening in the BSB, 17 in the KJV '
          '(<a href="/how-long-does-it-take-to-read-the-bible/">how we worked that out</a>). Every chapter below links to the '
          'full text, where you can also listen.</p>'
          '<p style="margin:18px 0 0"><a class="btn2" href="/bible-reading-plan/print/">Printable checklist (4 pages)</a></p></div></section>')
    s += ('<section style="padding:10px 0"><div class="wrap" style="max-width:820px"><div class="card"><h2 style="font-size:24px;margin:0 0 12px">How to keep going</h2>'
          '<p style="margin:0 0 8px">Pick a set time each day, and if you miss a day, simply pick up with today’s reading rather than trying to catch up all at once. '
          f'The plan follows the order of the Bible, so you reach Matthew on {matt_day()}; if you would like variety, add a psalm a day alongside it.</p>'
          f'{nquote("Psalm 119:105")}</div></div></section>')
    days = plan_days(); d0 = datetime.date(PLAN_YEAR, 1, 1); months = {}
    for i, chs in enumerate(days):
        dt = d0 + datetime.timedelta(days=i); months.setdefault(dt.month, []).append((i + 1, dt, chs))
    for m, rows in months.items():
        name = rows[0][1].strftime("%B")
        li = "".join(f'<li style="margin:0 0 6px"><strong>{name[:3]} {dt.day}</strong> <span class="muted">(Day {n})</span>: {day_html(chs)}</li>' for n, dt, chs in rows)
        s += (f'<section style="padding:6px 0"><div class="wrap" style="max-width:820px"><details class="card"{" open" if m == 1 else ""}>'
              f'<summary style="cursor:pointer;font-weight:700;font-size:20px">{name} {PLAN_YEAR}</summary>'
              f'<ul style="list-style:none;padding:0;margin:12px 0 0">{li}</ul></details></div></section>')
    s += ('<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:820px"><h2>Keep reading</h2><p class="links">'
          '<a href="/bible/">Read the Bible</a><a href="/verses/new-year-bible-verses/">New Year Bible verses</a><a href="/bible-timeline/">Bible timeline</a>'
          '<a href="/verse-of-the-day/">Verse of the day</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a><a href="/explore-the-bible/">Explore the Bible</a></p></div></section>')
    s += appbox() + footer(); write(path, s); urls.append(path)

def day_text(chs):   # plain text for print: "Genesis 1–3", "Exodus 40; Leviticus 1–2"
    groups = []
    for b, c in chs:
        if groups and groups[-1][0] == b and groups[-1][2] == c - 1: groups[-1][2] = c
        else: groups.append([b, c, c])
    return "; ".join(f"{BOOKNAMES[b]} {a}" + (f"–{z}" if z != a else "") for b, a, z in groups)
def page_plan_print():
    """Printable quarterly checklist of the same plan (approved prototype, Dec 2026). One quarter per printed page."""
    path = "/bible-reading-plan/print/"
    title = f"Printable Bible Reading Plan {PLAN_YEAR} (KJV): Quarterly Checklist | UpVerse Bible"
    desc = f"Print the free {PLAN_YEAR} King James Bible reading plan as a four-page checklist: one page per quarter, Genesis to Revelation in 365 days."
    days = plan_days(); d0 = datetime.date(PLAN_YEAR, 1, 1)
    qs = [[], [], [], []]
    for i, chs in enumerate(days):
        dt = d0 + datetime.timedelta(days=i); qs[(dt.month - 1) // 3].append((i + 1, dt, chs))
    css = ("<style>.pq{max-width:900px;margin:0 auto;padding:0 20px}.pq h1{font-size:clamp(28px,4vw,40px);margin:12px 0 8px}"
           ".ptools{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin:18px 0 28px}"
           ".qpage{border:1px solid var(--line);border-radius:14px;background:var(--card);padding:22px 24px;margin:0 0 24px}"
           ".qpage h2{font-size:22px;margin:0 0 2px}.qpage .qsub{color:var(--muted);font-size:14px;margin:0 0 12px}"
           ".qcols{columns:2;column-gap:28px}.qrow{display:flex;gap:8px;align-items:baseline;break-inside:avoid;padding:3px 0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.35}"
           ".qbox{flex:none;width:13px;height:13px;border:1.5px solid var(--text);border-radius:2px;transform:translateY(2px)}"
           ".qdate{flex:none;width:56px;font-weight:600;white-space:nowrap}.qread{flex:1}.qfoot{color:var(--muted);font-size:13px;margin:10px 0 0}"
           "@media(max-width:640px){.qcols{columns:1}}"
           "@page{margin:0.45in 0.5in}"
           "@media print{html,body{background:#fff!important;color:#000!important}body{font:10pt/1.2 Georgia,'Times New Roman',serif}"
           ".top,.foot,.skip,.ptools,.noprint,#upv-cb,.after{display:none!important}"
           ".pq{max-width:none;padding:0}.pq>header{display:none}"
           ".qpage{border:0;border-radius:0;padding:0;margin:0;break-after:page;page-break-after:always}.qpage:last-child{break-after:auto;page-break-after:auto}"
           ".qpage h2{font:700 14pt Georgia,serif;color:#000;margin:0}.qpage .qsub{font-size:8.5pt;color:#333;margin:2px 0 6px}"
           ".qcols{columns:2;column-gap:0.25in}.qrow{font-size:10pt;line-height:1.12;padding:1pt 0;border-bottom:0.5pt solid #bbb;gap:5pt}"
           ".qbox{width:8pt;height:8pt;border:0.9pt solid #000;transform:translateY(1pt)}.qdate{width:0.5in}"
           ".qfoot{font-size:8pt;color:#333;margin:5pt 0 0}a{color:#000;text-decoration:none}}</style>")
    s = head(title, desc, path, image=f"{BASE}/img/home/upverse-reading-plan-share.jpg",
             extra='<meta name="robots" content="noindex,follow">\n' + css) + header(active="explore")
    s += ('<div class="pq"><header class="noprint"><p class="crumbs"><a href="/bible-reading-plan/">Bible reading plan</a> › Printable checklist</p>'
          f'<h1>Printable {PLAN_YEAR} reading plan</h1>'
          '<p class="lead" style="max-width:none">The same 365-day King James Bible plan, as a checklist you can print: one page per quarter, '
          'with a box to tick for every day. Print it on letter or A4 paper.</p>'
          '<div class="ptools"><button class="btn" type="button" onclick="window.print()">Print the checklist (4 pages)</button>'
          f'<a class="btn2" href="/bible-reading-plan/">Back to the online plan</a></div></header>')
    names = ["January – March", "April – June", "July – September", "October – December"]
    for qi, rows in enumerate(qs):
        li = "".join(f'<div class="qrow"><span class="qbox" aria-hidden="true"></span><span class="qdate">{dt.strftime("%b")} {dt.day}</span>'
                     f'<span class="qread">{html.escape(day_text(chs))}</span></div>' for n, dt, chs in rows)
        s += (f'<section class="qpage" aria-label="{names[qi]} {PLAN_YEAR}"><h2>{names[qi]} {PLAN_YEAR}</h2>'
              f'<p class="qsub">Bible reading plan · King James Version · Days {rows[0][0]}–{rows[-1][0]} of 365</p>'
              f'<div class="qcols">{li}</div>'
              '<p class="qfoot">Missed a day? Just pick up with today’s reading. Read and listen free at upversebible.com/bible-reading-plan</p></section>')
    s += '</div>' + footer(); write(path, s)   # utility page: noindex, not added to the sitemap

# ---------------- Wise men Q&A block on the timeline page (approved Dec 4 2026) ----------------
def wise_men_qa():
    f = f"{SITE}/bible-timeline/wise-men/index.html"
    if not os.path.exists(f): print("missing page bible-timeline/wise-men"); return 0
    def q(r): return nquote(r)
    blk = ('<!--XP:wise-men-qa--><h2>Questions about the wise men</h2>'
           '<h3>How many wise men were there?</h3><p>Matthew does not give a number. The tradition of three comes from the three gifts: gold, frankincense and myrrh (Matthew 2:11).</p>'
           '<h3>When did they arrive?</h3><p>Later than the shepherds. Matthew says they found the child in “the house,” not at the manger, and Herod afterward ordered the killing '
           'of boys “from two years old and under, according to the time which he had diligently enquired of the wise men.” From this many readers infer the visit came some months, '
           'perhaps up to two years, after the birth. That is an inference; Matthew gives no date.</p>' + q("Matthew 2:16") +
           '<h3>What was the star?</h3><p>Matthew says the wise men saw “his star in the east” and that it “went before them” to Bethlehem (Matthew 2:2, 2:9). '
           'Explanations differ: a miraculous light, a conjunction of planets, a comet or a nova. None has been established, and Matthew presents it as a sign from God.</p>' + q("Matthew 2:9") +
           '<h3>Which prophecies are connected with their visit?</h3><p>The chief priests answered Herod from Micah 5:2: the ruler of Israel would come from Bethlehem (Matthew 2:5-6). '
           'Christians have also connected the star with Numbers 24:17 (“there shall come a Star out of Jacob”) and the visitors with Isaiah 60:3 (“the Gentiles shall come to thy light”); '
           'Matthew does not quote these two, so the connection is an interpretation. See <a href="/bible-prophecies/born-in-bethlehem/">Born in Bethlehem</a> and '
           '<a href="/bible-prophecies/birth-of-jesus/">Prophecies about the birth of Jesus</a>.</p>'
           '<h3>When is Epiphany?</h3><p>Many churches remember the visit of the wise men at Epiphany on January 6, twelve days after Christmas.</p><!--/XP:wise-men-qa-->')
    t = open(f).read()
    if "<!--XP:wise-men-qa-->" in t: t2 = re.sub(r"<!--XP:wise-men-qa-->.*?<!--/XP:wise-men-qa-->", lambda m: blk, t, flags=re.S)
    else:
        i = t.find("<h2>Related events</h2>")
        if i < 0: print("wise-men: anchor not found"); return 0
        t2 = t[:i] + blk + t[i:]
    if t2 != t: open(f, "w").write(t2); return 1
    return 0

# ---------------- Page 5: The Christmas Story (KJV) hub (Dec 2026, preview branch) ----------------
# Full KJV text of Luke 2:1-20 and Matthew 1:18-2:12 (from search/kjv.json), each passage playable on the page from the
# same chapter audio and verse timings as its /bible/ chapter page, plus the prophecies and a live countdown to the
# next time The Bible, Live reaches these chapters (same shared clock + data.json as the player).
def chapter_audio(b, c):
    """(audio src, [verse start seconds]) exactly as the /bible/<book>/<c>/ reader uses them."""
    t = open(f"{SITE}/bible/{bdir(b)}/{c}/index.html", encoding="utf-8").read()
    src = re.search(r'<audio id="chap-audio"[^>]*\ssrc="([^"]+)"', t).group(1)
    ts = [float(x) for x in re.findall(r'<p id="v\d+" data-t="([\d.]+)"', t)]
    if len(ts) != len(KJVQ[b][c - 1]): raise SystemExit(f"timings mismatch {b} {c}")
    return src, ts
XMAS_STORY = [   # (anchor, heading, book, chapter, first verse, last verse, short lead-in)
 ("luke-2", "The birth of Jesus and the shepherds", 41, 2, 1, 20,
  "Luke tells of the journey to Bethlehem, the baby laid in a manger, the angel’s good news to shepherds keeping watch by night, and the shepherds’ visit to the manger."),
 ("matthew-1", "Joseph’s dream and the birth of Jesus", 39, 1, 18, 25,
  "Matthew tells the story from Joseph’s side: an angel tells him in a dream to take Mary as his wife and to name the child Jesus."),
 ("matthew-2", "The wise men and the star", 39, 2, 1, 12,
  "Wise men from the east follow a star to Jerusalem and on to Bethlehem, where they worship the young child and give him gold, frankincense and myrrh."),
]
XMAS_PROPHECY = [("Isaiah 7:14", "A virgin shall conceive: Matthew quotes this verse in Matthew 1:23."),
                 ("Isaiah 9:6", "“For unto us a child is born”: the best-known Christmas prophecy, read in carol services every year."),
                 ("Micah 5:2", "Bethlehem: the chief priests quote this verse to Herod in Matthew 2:5-6.")]
XMAS_FAQ = [
 ("Where is the Christmas story in the Bible?",
  "The birth of Jesus is told in two Gospels: Luke 2:1-20 (the journey to Bethlehem, the manger, the angels and the shepherds) and Matthew 1:18-2:12 (Joseph’s dream and the visit of the wise men). Luke 1 tells of the angel Gabriel’s visit to Mary before the birth."),
 ("Where was Jesus born?",
  "In Bethlehem of Judaea, the city of David (Luke 2:4-7; Matthew 2:1). Mary laid him in a manger “because there was no room for them in the inn” (Luke 2:7)."),
 ("Who were the first people told about the birth of Jesus?",
  "Shepherds keeping watch over their flock by night near Bethlehem. An angel told them, “unto you is born this day in the city of David a Saviour, which is Christ the Lord” (Luke 2:11), and they went with haste to find the baby."),
 ("How many wise men were there?",
  "Matthew does not say. He names three gifts, gold, frankincense and myrrh (Matthew 2:11), and the tradition of three wise men comes from the three gifts."),
 ("What does Emmanuel mean?",
  "Matthew explains it himself: Emmanuel, “being interpreted is, God with us” (Matthew 1:23), quoting the prophecy of Isaiah 7:14."),
]
def xmas_passage(anchor, h, b, c, v0, v1, lead):
    src, ts = chapter_audio(b, c)
    t0 = ts[v0 - 1]; t1 = ts[v1] if v1 < len(ts) else 0   # 0 = play to the end of the chapter
    r = f"{BOOKNAMES[b]} {c}:{v0}-{v1}"; u = f"/bible/{bdir(b)}/{c}/#v{v0}"
    vs = " ".join(f'<span class="cv" id="{anchor}-{v}" data-t="{ts[v-1]}"><sup>{v}</sup>{html.escape(KJVQ[b][c-1][v-1])}</span>' for v in range(v0, v1 + 1))
    return (f'<section class="xs" id="{anchor}" aria-labelledby="{anchor}-h"><div class="wrap" style="max-width:820px"><article class="card xcard">'
            f'<p class="eyebrow">{html.escape(r)} · King James Version</p><h2 id="{anchor}-h">{html.escape(h)}</h2><p class="muted xlead">{html.escape(lead)}</p>'
            f'<div class="vtools"><button class="lbtn xplay" type="button" data-psrc="{src}" data-start="{t0}" data-end="{t1}" data-for="{anchor}" aria-pressed="false" aria-label="Listen to {html.escape(r)}">'
            f'<span class="pi">{PLAY_SVG}</span><span class="lt">Listen</span><span class="tm"></span><span class="by">· {html.escape(r)}, Michael (AI voice)</span></button>{size_ctl()}</div>'
            f'<blockquote class="kjv xtext" data-passage="{b}_{c}_{v0}_{v1}">{vs}</blockquote>'
            f'<p class="xmore"><a href="{u}">Read &amp; listen to all of {html.escape(BOOKNAMES[b])} {c} →</a></p></article></div></section>')
XMAS_CSS = """<style>
.xhero{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:34px;align-items:center}
.xhero figure{margin:0}.xhero img{width:100%;height:auto;border-radius:16px;display:block;box-shadow:var(--shadow);filter:sepia(.18)}
.xhero figcaption{font-size:13px;color:var(--muted);margin-top:8px}
.xcta{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0 0}.xcta .btn,.xcta .btn2{min-height:48px;display:inline-flex;align-items:center}
.xjump{display:flex;flex-wrap:wrap;gap:8px 18px;margin:18px 0 0;font-size:16px}.xjump a{font-weight:600}
.xs{padding:12px 0}.xcard h2{margin:4px 0 6px;font-size:clamp(24px,3.4vw,30px)}.xlead{margin:0 0 12px}
.xtext{margin:16px 0 0;font-size:var(--fs,21px)}.xtext .cv{transition:background .25s;border-radius:4px;padding:1px 0}.xtext .cv sup{margin-right:3px}
.xtext .cv.on{background:var(--tint);box-shadow:0 0 0 3px var(--tint)}.xmore{margin:14px 0 0}
.xlive{background:#101a2b;color:#fff;border-radius:18px;padding:22px 24px;display:grid;gap:10px}
.xlive h2{color:#fff;margin:0;font-size:clamp(22px,3vw,28px)}.xlive p{margin:0;color:#e9e6df}.xlive a{color:#fff}
.xlive .xl-tag{display:inline-flex;align-items:center;gap:8px;font:700 12px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase}
.xlive .xl-tag i{width:9px;height:9px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 8px #ff3b3b}
.xlive ul{list-style:none;margin:4px 0 0;padding:0;display:grid;gap:6px}.xlive li{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid #ffffff1f;padding:6px 0;font-size:16px}
.xlive li b{font-variant-numeric:tabular-nums;white-space:nowrap}.xlive .btn{background:#fff;color:#111;justify-self:start}
@media(max-width:760px){.xhero{grid-template-columns:1fr}.xhero figure{max-width:240px}}
</style>"""
XMAS_JS = """<script>(function(){
var A=null,cur=null;function fmt(s){s=Math.max(0,Math.round(s||0));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function st(b,on){b.setAttribute('aria-pressed',on?'true':'false');b.querySelector('.lt').textContent=on?'Pause':'Listen'}
function clear(){[].forEach.call(document.querySelectorAll('.xtext .cv.on'),function(x){x.classList.remove('on')})}
function hl(){if(!cur)return;var t=A.currentTime,s=+cur.dataset.start,e=+cur.dataset.end,m=cur.querySelector('.tm');if(m)m.textContent=fmt(t-s)+' / '+fmt((e||A.duration||0)-s);
 if(e&&t>=e){A.pause();A.currentTime=s;clear();return}var on=null;[].forEach.call(document.querySelectorAll('#'+cur.dataset.for+' .cv'),function(x){if(+x.dataset.t<=t+.05)on=x});
 [].forEach.call(document.querySelectorAll('.xtext .cv'),function(x){x.classList.toggle('on',x===on)})}
function go(b){if(!A){A=new Audio();A.preload='none';A.addEventListener('timeupdate',hl);A.addEventListener('pause',function(){if(cur)st(cur,false)});A.addEventListener('play',function(){if(cur)st(cur,true)});A.addEventListener('ended',function(){if(cur)st(cur,false);clear()})}
 if(cur===b&&!A.paused){A.pause();return}
 if(cur!==b){if(cur)st(cur,false);clear();cur=b;var s=+b.dataset.start;if(A.src!==b.dataset.psrc){A.src=b.dataset.psrc;A.addEventListener('loadedmetadata',function(){A.currentTime=s},{once:true})}else A.currentTime=s}
 A.play().catch(function(){st(b,false)})}
document.addEventListener('click',function(e){var b=e.target.closest('.xplay');if(b){go(b);return}var h=e.target.closest('[data-xplay]');if(h){e.preventDefault();var t=document.querySelector('.xplay[data-for="'+h.dataset.xplay+'"]');if(t){document.getElementById(h.dataset.xplay).scrollIntoView({behavior:'smooth',block:'start'});go(t)}}});
// The Bible, Live: when does the shared 24/7 reading next reach these chapters? (same clock + data as /the-bible-live/)
var box=document.getElementById('xlive-when');if(!box||!window.fetch)return;var EP=Date.parse('%EPOCH%');
function hm(s){s=Math.max(0,Math.round(s));var d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);return d?d+'d '+h+'h':h?h+'h '+m+'m':m+'m'}
fetch('/the-bible-live/data.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(D){var cum=[],L=0,i;for(i=0;i<D.d.length;i++){cum.push(L);L+=D.d[i]}if(!(L>0))throw 0;
 var now=((Date.now()-EP)/1000)%L;if(now<0)now+=L;function idx(b,c){var k=0;for(var j=0;j<b;j++)k+=D.c[j];return k+c-1}var h='';
 [['Luke 2',41,2],['Matthew 1',39,1],['Matthew 2',39,2]].forEach(function(x){var k=idx(x[1],x[2]),s=cum[k],into=now-s,txt;
  if(into>=0&&into<D.d[k])txt='<a href="/the-bible-live/">On now · listen live</a>';else{var dt=(s-now+L)%L;txt='in '+hm(dt)+' · '+new Date(Date.now()+dt*1000).toLocaleString([],{weekday:'short',hour:'numeric',minute:'2-digit'})}
  h+='<li><span>'+x[0]+'</span><b>'+txt+'</b></li>'});box.innerHTML=h;box.hidden=false}).catch(function(){})
})();</script>"""
def page_christmas():
    path = "/christmas/"
    title = "The Christmas Story in the Bible (KJV) | UpVerse Bible"
    desc = "Read and listen to the Christmas story in the KJV: key passages from Luke 2 and Matthew 1–2, plus the prophecies of Isaiah and Micah."
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "The Christmas Story (KJV)", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Bible stories", "/stories/"), ("The Christmas story", path)]),
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in XMAS_FAQ]}]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + XMAS_CSS) + header(active="")
    s += ('<section class="sec" style="padding-bottom:16px"><div class="wrap" style="max-width:980px"><p class="crumbs"><a href="/stories/">Bible stories</a> › The Christmas story</p>'
          '<div class="xhero"><div><span class="pill">King James Version · Luke 2 &amp; Matthew 1–2</span>'
          '<h1 style="font-size:clamp(34px,5vw,50px);margin:16px 0 12px">The Christmas Story (KJV)</h1>'
          '<p class="lead" style="max-width:none">The first Christmas is told in two Gospels. Luke gives us the journey to Bethlehem, the baby laid in a manger '
          'and the angels’ good news to shepherds in the fields. Matthew tells of Joseph’s dream and the wise men who followed a star. Here are both accounts '
          'word for word from the King James Bible, with the prophecies spoken centuries before. Press Listen on any passage to hear it read aloud '
          'and follow along verse by verse.</p>'
          '<div class="xcta"><a class="btn" href="#luke-2" data-xplay="luke-2">Listen to the Christmas story</a>'
          '<a class="btn2" href="/the-bible-live/">The Bible, Live</a></div>'
          '<nav class="xjump" aria-label="On this page"><a href="#luke-2">Luke 2:1-20</a><a href="#matthew-1">Matthew 1:18-25</a><a href="#matthew-2">Matthew 2:1-12</a>'
          '<a href="#prophecies">Prophecies</a><a href="#questions">Questions</a></nav></div>'
          '<figure><img src="/story-of-eternity/art/NT-Gospel-162-480.webp" srcset="/story-of-eternity/art/NT-Gospel-162-480.webp 480w, /story-of-eternity/art/NT-Gospel-162-1000.webp 1000w" '
          'sizes="(max-width:760px) 240px, 360px" width="480" height="595" alt="The shepherds kneel before the newborn Jesus in the manger, with Mary and Joseph beside him" fetchpriority="high">'
          '<figcaption>The Nativity, engraving by Gustave Doré (1866). <a href="/image-credits/">Credits</a></figcaption></figure></div></div></section>')
    for p in XMAS_STORY: s += xmas_passage(*p)
    s += ('<section class="xs"><div class="wrap" style="max-width:820px"><div class="xlive" aria-labelledby="xlive-h"><span class="xl-tag"><i aria-hidden="true"></i>Live 24/7</span>'
          '<h2 id="xlive-h">Hear the Christmas story on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole King James Bible aloud around the clock, on one shared schedule, so everyone listening hears the same verse at the same moment. '
          'Here is when the reading next reaches the Christmas chapters (times shown in your time zone):</p>'
          '<ul id="xlive-when" hidden></ul>'
          '<p>Or start them yourself now: <a href="/bible/luke/2/">listen to Luke 2</a>, <a href="/bible/matthew/1/">Matthew 1</a> and <a href="/bible/matthew/2/">Matthew 2</a>.</p>'
          '<a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="xs" id="prophecies" style="padding-top:26px"><div class="wrap" style="max-width:820px"><h2 style="margin:0 0 6px">Prophecies of the birth</h2>'
          '<p class="muted" style="margin:0">Centuries before Bethlehem, the prophets spoke of a child to come. Matthew quotes two of these verses in his account.</p></div></section>')
    for r, note in XMAS_PROPHECY:
        s += verse_card(r)
        s += f'<section style="padding:0 0 6px"><div class="wrap" style="max-width:820px"><p class="muted" style="margin:0 0 8px">{html.escape(note)}</p></div></section>'
    s += ('<section style="padding:4px 0 10px"><div class="wrap" style="max-width:820px"><p style="margin:0">See all ten, each beside its fulfillment: '
          '<a href="/bible-prophecies/birth-of-jesus/">Prophecies about the birth of Jesus →</a></p></div></section>')
    s += ('<section class="sec" id="questions" style="padding-top:24px"><div class="wrap" style="max-width:820px"><h2>Questions about the Christmas story</h2>'
          + "".join(f'<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>' for q, a in XMAS_FAQ) +
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/verses/christmas-bible-verses/">Christmas Bible verses</a><a href="/stories/the-birth-of-jesus/">The birth of Jesus (story)</a>'
          '<a href="/bible-timeline/annunciation/">The Annunciation</a><a href="/bible-timeline/birth-of-jesus/">The birth of Jesus (timeline)</a>'
          '<a href="/bible-timeline/shepherds/">The shepherds and the angels</a><a href="/bible-timeline/wise-men/">The visit of the wise men</a>'
          '<a href="/bible-timeline/presentation-at-temple/">Jesus presented at the Temple</a><a href="/bible-timeline/flight-into-egypt/">The flight into Egypt</a>'
          '<a href="/life-of-jesus/">The life of Jesus</a><a href="/bible-prophecies/born-in-bethlehem/">Born in Bethlehem (prophecy)</a>'
          '<a href="/bible-prophecies/virgin-birth/">Born of a virgin (prophecy)</a><a href="/prophecies-about-jesus/">Prophecies about Jesus</a>'
          '<a href="/verses/bible-verses-about-peace/">Bible verses about peace</a><a href="/verses/bible-verses-about-hope/">Bible verses about hope</a>'
          '<a href="/bible/luke/1/">Read Luke 1</a></p></div></section>')
    s += appbox() + XMAS_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z") + footer(); write(path, s); urls.append(path)

# ---------------- Page 6: How to catch up on a Bible reading plan (daily page, Dec 18 2026) ----------------
# Catch-up times are computed from the BSB audio the site plays (the-bible-live/bsb/data.json, seconds per chapter)
# over the same 365-day plan as /bible-reading-plan/ (plan_days()), so they stay right if the plan or audio changes.
CATCHUP_JS = """<script>(function(){var box=document.getElementById('cu-live');if(!box||!window.fetch)return;var EP=Date.parse('%EPOCH%');
function hm(s){s=Math.max(0,Math.round(s));var d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);return d?d+'d '+h+'h':h?h+'h '+m+'m':m+'m'}
fetch('/the-bible-live/bsb/data.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(D){var L=0,i,k=0,s=0;for(i=0;i<D.d.length;i++)L+=D.d[i];if(!(L>0))throw 0;
 var now=((Date.now()-EP)/1000)%L;if(now<0)now+=L;for(i=0;i<D.d.length;i++){if(s+D.d[i]>now){k=i;break}s+=D.d[i]}
 var b=0,c=k;while(c>=D.c[b]){c-=D.c[b];b++}var nm=(D.n[b]==='Psalms'?'Psalm':D.n[b])+' '+(c+1),dt=L-now;
 box.innerHTML='<li><span>Reading now</span><b><a href="/the-bible-live/">'+nm+'</a></b></li><li><span>Back to Genesis 1</span><b>in '+hm(dt)+' · '+new Date(Date.now()+dt*1000).toLocaleString([],{weekday:'short',month:'short',day:'numeric',hour:'numeric',minute:'2-digit'})+'</b></li>';box.hidden=false}).catch(function(){})})();</script>"""
CATCHUP_CSS = """<style>
.cu h2{margin:28px 0 10px}.cu h3{margin:22px 0 6px;font-size:21px}.cu ol{padding-left:22px}.cu ol li{margin:0 0 10px}
.cu-tbl{width:100%;border-collapse:collapse;font-size:16px;margin:8px 0 4px}.cu-tbl th,.cu-tbl td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
.cu-tbl th{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}.cu-tbl td:last-child,.cu-tbl th:last-child{text-align:right;white-space:nowrap}
.cu-wrap{overflow-x:auto}.cu .blockquote-gap{margin:10px 0 0}
.cu-live{background:#101a2b;color:#fff;border-radius:18px;padding:22px 24px;display:grid;gap:10px;margin:14px 0}
.cu-live h2{color:#fff;margin:0;font-size:clamp(22px,3vw,28px)}.cu-live p{margin:0;color:#e9e6df}.cu-live a{color:#fff}
.cu-live ul{list-style:none;margin:4px 0 0;padding:0;display:grid;gap:6px}.cu-live li{display:flex;justify-content:space-between;flex-wrap:wrap;gap:4px 12px;border-bottom:1px solid #ffffff1f;padding:6px 0;font-size:16px}
.cu-live li b{font-variant-numeric:tabular-nums}.cu-live .btn{background:#fff;color:#111;justify-self:start}
</style>"""
def catchup_minutes():
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    chs = [(b, c) for b in range(66) for c in range(1, len(KJVQ[b]) + 1)]
    if len(D["d"]) != len(chs): raise SystemExit("BSB audio data does not match the chapter list")
    sec = dict(zip(chs, D["d"]))
    return [sum(sec[ch] for ch in day) / 60 for day in plan_days()], sum(D["d"])
def hmin(m):
    m = int(round(m)); return f"{m // 60} hour{'s' if m // 60 > 1 else ''} {m % 60} minutes" if m >= 60 else f"{m} minutes"
def page_catchup():
    path = "/how-to-catch-up-on-a-bible-reading-plan/"
    days = plan_days(); mins, total = catchup_minutes()
    week = sum(mins) / len(mins) * 7; per_week = round(sum(len(d) for d in days) / len(days) * 7)
    title = "How to Catch Up on a Bible Reading Plan | UpVerse Bible"
    desc = (f"Behind on your Bible reading plan? Read today's reading first, then listen to what you missed: "
            f"a week of our {PLAN_YEAR} plan is about {int(round(week))} minutes of audio.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "How to catch up on a Bible reading plan", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Bible reading plan", "/bible-reading-plan/"), ("How to catch up", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS) + header(active="explore")
    d0 = datetime.date(PLAN_YEAR, 1, 1); rows = ""
    for w in range(4):
        a, z = w * 7, w * 7 + 7; chs = [ch for d in days[a:z] for ch in d]
        da, dz = d0 + datetime.timedelta(days=a), d0 + datetime.timedelta(days=z - 1)
        rows += (f'<tr><td style="white-space:nowrap">{da.strftime("%b")} {da.day}–{dz.day}</td><td><a href="/bsb/{_bslug(chs[0][0])}/{chs[0][1]}/">{html.escape(day_text(chs))}</a>'
                 f' <span class="muted">({len(chs)} chapters)</span></td><td>{int(round(sum(mins[a:z]))) // 60} h {int(round(sum(mins[a:z]))) % 60} min</td></tr>')
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-reading-plan/">Bible reading plan</a> › How to catch up</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">How to catch up on a Bible reading plan</h1>'
          '<p class="lead" style="max-width:none">If you fall behind on a Bible reading plan, you don’t need to start over. Read today’s reading first, so you are '
          'back on the plan’s date, then make up the missed days a little at a time or listen to them. In our '
          f'<a href="/bible-reading-plan/">{PLAN_YEAR} reading plan</a> an average week is {per_week} chapters, about {hmin(week)} of audio in the BSB, so a missed week '
          'fits into two evenings of listening. Scripture sets no daily chapter count, and Lamentations 3:22–23 says the LORD’s mercies “are new every morning.”</p>'
          '<h2>Four ways to catch up</h2><ol>'
          '<li><strong>Read today’s reading first.</strong> Then the dates on your plan are true again and you are not further behind tomorrow. The missed days become extra reading you can spread out.</li>'
          f'<li><strong>Add one extra chapter a day.</strong> A missed week of our plan is about {per_week} chapters, so one extra chapter a day brings you level in about three weeks; two extra chapters, in under two.</li>'
          '<li><strong>Listen to the missed days.</strong> Every chapter on the plan opens in the <a href="/bsb/">Berean Standard Bible reader</a> with its audio, so you can catch up on a walk, '
          'a drive or while you do the dishes. The times below are the real length of each recording.</li>'
          '<li><strong>Reset the dates.</strong> If you are a month or more behind, treat the plan’s dates as day numbers and carry on from where you stopped. '
          'You will finish a little later, and you will still read every chapter.</li></ol>'
          f'<h2>How long a missed week takes to hear</h2><p>Listening time for the first four weeks of the {PLAN_YEAR} plan, added up from the BSB audio each chapter page plays:</p>'
          f'<div class="cu-wrap"><table class="cu-tbl"><thead><tr><th>Days</th><th>Reading</th><th>Listening</th></tr></thead><tbody>{rows}</tbody></table></div>'
          f'<p class="muted" style="margin:6px 0 0">Across the whole year a day of the plan is about {int(round(sum(mins) / len(mins)))} minutes of audio. The longest day, '
          f'{day_text(days[mins.index(max(mins))])}, is about {int(round(max(mins)))} minutes. Reading silently is usually faster: see '
          '<a href="/how-long-does-it-take-to-read-the-bible/">how long it takes to read the Bible</a>, or work out your own pace with the '
          '<a href="/bible-reading-time-calculator/">Bible reading time calculator</a>.</p>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Or listen along with The Bible, Live</h2>'
          f'<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule: {int(total // 3600)} hours {int(round(total % 3600 / 60))} minutes from Genesis 1 to Revelation 22, then it starts again. '
          'If a plan has slipped, you can join wherever it is and hear Scripture with everyone listening at that moment.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Scripture for when you fall behind</h2>'
          '<h3>Lamentations 3:21–23: new every morning</h3><p>These lines are spoken by a man who says “I am the man who has seen affliction” (Lamentations 3:1). '
          'The book grieves over the ruin of Jerusalem (Lamentations 1:7), whose fall is told in 2 Kings 25. In the middle of the lament he turns to hope, and the next verse goes on: '
          '“The LORD is my portion” (Lamentations 3:24).</p>' + nquote("Lamentations 3:21-23") +
          '<h3>Nehemiah 8:3: a whole morning of listening</h3><p>After the wall of Jerusalem was finished (Nehemiah 6:15), the people gathered in the square before the Water Gate. They asked Ezra '
          'to bring out the Book of the Law (Nehemiah 8:1). On the first day of the seventh month he read it aloud and they listened for hours. In verse 8 they explain what was read so the people could understand.</p>'
          + nquote("Nehemiah 8:3") +
          '<h3>Acts 17:11: every day</h3><p>Paul and Silas had been sent away from Thessalonica by night (Acts 17:10). In Berea the listeners checked what they heard against the Scriptures, '
          'daily. Acts praises them for examining the Scriptures every day.</p>' + nquote("Acts 17:11") +
          '<h2>BSB and KJV: two wordings readers ask about</h2>'
          '<p><strong>Lamentations 3:22.</strong> The KJV reads “It is of the Lord’s mercies that we are not consumed, because his compassions fail not.” The BSB reads “Because of the loving devotion '
          'of the LORD we are not consumed, for His mercies never fail.” The KJV’s “mercies” and the BSB’s “loving devotion” translate the same Hebrew word, <em>chesed</em>. '
          'Both translations agree on the line people remember: “They are new every morning.”</p>'
          '<p><strong>Acts 17:11.</strong> The KJV says they “searched the scriptures daily”; the BSB says they “examined the Scriptures every day.” The KJV opens with “These were more noble”; '
          'the BSB names them, “Now the Bereans were more noble-minded.”</p>'
          '<h2>Questions about falling behind</h2>'
          '<h3>What should I do if I fall behind on my Bible reading plan?</h3><p>Read today’s reading first, then make up the missed chapters a little at a time; the LORD’s mercies '
          '“are new every morning” (Lamentations 3:23), and so is your next reading. Listening to the missed days is the quickest way back.</p>'
          '<h3>Should I start my Bible reading plan over?</h3><p>Usually not: Psalm 1:2 praises meditating on God’s law “day and night” but sets no pace, so keep the current date and fold the missed chapters in.'
          ' If you are far behind and would rather begin again, treat the dates as day numbers.</p>' + nquote("Psalm 1:2") +
          '<h3>Is it wrong to miss a day of Bible reading?</h3><p>The Bible commends daily attention to God’s word (Acts 17:11) but gives no reading schedule. A plan that '
          'covers the Bible in a year is a modern tool to help you do that. Missing a day only means the plan’s dates and your place differ for a while.</p>'
          f'<h3>How long does it take to catch up a week?</h3><p>An average week of our {PLAN_YEAR} plan ({per_week} chapters) is about {hmin(week)} of listening, far less than the morning of listening in Nehemiah 8:3. '
          f'The first week, Genesis 1–22, is about {hmin(sum(mins[:7]))}. Reading silently usually takes less time: our plan works out at about 10 minutes of reading a day.</p>'
          '<h3>Can I listen to the Bible instead of reading it?</h3><p>Yes: Revelation 1:3 blesses both “the one who reads aloud the words of this prophecy” and “those who hear.” John addresses the book to seven churches (Revelation 1:4). '
          'In Nehemiah 8:3 the whole assembly listened from daybreak until noon.</p>' + nquote("Revelation 1:3") +
          '<p>Here the KJV reads “they that hear… and keep”; the BSB reads “those who hear and obey.”</p>'
          '<h3>How do I stay on track once I have caught up?</h3><p>Choose a set time, such as before breakfast or on the way to work, and keep it daily, like the Bereans who examined the Scriptures '
          '“every day” (Acts 17:11). Tick each day on the <a href="/bible-reading-plan/print/">printable checklist</a>, and if a full year feels long, a shorter plan such as the '
          '<a href="/lent-reading-plan/">Lent reading plan</a> keeps Sundays free for catching up.</p>'
          '<h2>Keep reading</h2><p class="links">'
          f'<a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a><a href="/bible-reading-plan/print/">Printable reading plan checklist</a>'
          '<a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a><a href="/audio-bible/">Free audio Bible</a>'
          '<a href="/verses/new-year-bible-verses/">New Year Bible verses</a><a href="/bsb/lamentations/3/">Read and listen to Lamentations 3</a>'
          '<a href="/bible-reading-time-calculator/">Bible reading time calculator</a><a href="/explore-the-bible/">Explore the Bible</a></p></div></section>')
    s += appbox() + CATCHUP_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z") + footer(); write(path, s); urls.append(path)

# ---------------- Page 7: Where to start reading the Bible (daily page, Dec 19 2026) ----------------
# Listening times are computed from the BSB audio the site plays (the-bible-live/bsb/data.json, seconds per chapter).
START_BOOKS = [   # (BSB book name, why start here)
 ("Mark", "The shortest Gospel. It opens: “This is the beginning of the gospel of Jesus Christ, the Son of God” (Mark 1:1)."),
 ("John", "The writer says why he wrote it, near the end of chapter 20 (John 20:31)."),
 ("Luke", "Written as “an orderly account” so the reader may “know the certainty” of what he was taught (Luke 1:3–4)."),
 ("Acts", "The same writer’s second book (Acts 1:1; Luke 1:3): what the apostles did after Jesus rose."),
 ("Genesis", "The Bible's opening: creation, the flood, Abraham, Isaac, Jacob and Joseph."),
 ("Psalms", "Prayers and songs. Jesus names “the Psalms” with the Law and the Prophets (Luke 24:44). Read one at a time."),
]
def book_minutes():
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    out, i = {}, 0
    for b, n in enumerate(D["c"]):
        out[D["n"][b]] = (b, n, sum(D["d"][i:i + n]) / 60); i += n
    return out, sum(D["d"]), sum(D["d"]) / len(D["d"]) / 60
def page_start():
    path = "/where-to-start-reading-the-bible/"
    bm, total, avg = book_minutes()
    mk, jn = bm["Mark"], bm["John"]
    title = "Where to Start Reading the Bible | UpVerse Bible"
    desc = ("Where to start reading the Bible: begin with Mark or John, then Acts and Genesis. "
            "Listening times for each book, and answers to beginners' questions.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Where to start reading the Bible", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Where to start reading the Bible", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS) + header(active="explore")
    rows = ""
    for name, why in START_BOOKS:
        b, n, m = bm[name]
        rows += (f'<tr><td style="white-space:nowrap"><a href="/bsb/{_bslug(b)}/1/">{html.escape(name)}</a></td><td>{why}</td>'
                 f'<td>{n} chapters<br>{int(round(m)) // 60} h {int(round(m)) % 60} min</td></tr>')
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Where to start reading the Bible</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Where to start reading the Bible</h1>'
          '<p class="lead" style="max-width:none">A good place to start reading the Bible is one of the Gospels, Mark or John. '
          f'Mark is the shortest Gospel: {mk[1]} chapters, about {hmin(mk[2])} in our BSB audio. '
          'John tells you why it was written: “so that you may believe that Jesus is the Christ, the Son of God” (John 20:31). '
          'After a Gospel, read Acts, then go back to Genesis. You don’t have to start on page one.</p>'
          '<h2>A simple order for your first books</h2>'
          '<p>Read one chapter a day and each book takes as many days as it has chapters. The times are the real length of each book in the BSB audio on our chapter pages, '
          'if you would rather listen.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl"><thead><tr><th>Book</th><th>Why read it early</th><th>Length</th></tr></thead><tbody>{rows}</tbody></table></div>'
          f'<p class="muted" style="margin:6px 0 0">Across the whole Bible an average chapter is about {int(round(avg))} minutes of audio. '
          'For every book, see <a href="/how-long-does-it-take-to-read-the-bible/">how long it takes to read the Bible</a>. '
          'To see where each book’s events fall in the whole story, open the <a href="/story-of-eternity/">Story of Eternity timeline</a>.</p>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Or start by listening with The Bible, Live</h2>'
          f'<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule: {int(total // 3600)} hours {int(round(total % 3600 / 60))} minutes from Genesis 1 to Revelation 22, then it starts again. '
          'Join at any time and you hear the same chapter as everyone else listening right now.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>What the Gospel writers say about their own books</h2>'
          '<h3>John 20:30–31: written so that you may believe</h3><p>Thomas had said “I will never believe” without seeing (John 20:25). Eight days later he sees the risen Jesus and says '
          '“My Lord and my God!” (John 20:26–28). Jesus answers, “blessed are those who have not seen and yet have believed” (John 20:29). '
          'These verses come straight after that, as the writer turns to the reader. Chapter 21 goes on with Jesus by the Sea of Tiberias.</p>' + nquote("John 20:30-31") +
          '<h3>Luke 1:1–4: an orderly account</h3><p>Luke opens with a short preface to “most excellent Theophilus.” He says others had already written accounts, handed down by eyewitnesses, '
          'and that he investigated everything before he wrote. The story itself begins in verse 5, with a priest named Zechariah in the time of Herod king of Judea.</p>'
          + nquote("Luke 1:1-4") +
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p><strong>Luke 1:3.</strong> The KJV says the writer had “perfect understanding of all things from the very first.” The BSB says he “carefully investigated everything from the beginning.”</p>'
          '<p><strong>John 20:31.</strong> The KJV reads “that believing ye might have life through his name.” The BSB reads “that by believing you may have life in His name.”</p>'
          '<p><strong>Acts 8:31.</strong> In the KJV he asks “How can I, except some man should guide me?” The BSB has “How can I,” he said, “unless someone guides me?”</p>'
          '<h2>Questions beginners ask</h2>'
          '<h3>Where should a beginner start reading the Bible?</h3><p>Start with a Gospel, Mark or John: John 20:31 says these things “are written so that you may believe that Jesus is the Christ, the Son of God.” '
          f'Mark takes about {hmin(mk[2])} to hear and John about {hmin(jn[2])}. <a href="/bsb/mark/1/">Read and listen to Mark 1</a> or <a href="/bsb/john/1/">John 1</a>.</p>'
          '<h3>Should I read the Bible from Genesis to Revelation in order?</h3><p>You can, but you don’t have to: Jesus himself spoke of the Scriptures in groups, “the Law of Moses, the Prophets, and the Psalms” (Luke 24:44). '
          'Leviticus, the third book, is mostly laws for Israel, starting with offerings (Leviticus 1:1–2). Starting with a story, such as a Gospel or Genesis, gives you the people and events first. '
          'If you want to read it all in order, our <a href="/bible-reading-plan/">Bible reading plan</a> covers it in a year.</p>' + nquote("Luke 24:44") +
          '<h3>Which Gospel should I read first?</h3><p>Mark is the shortest, and Mark 1:1 starts straight in: “This is the beginning of the gospel of Jesus Christ, the Son of God.” '
          'Choose John if you want the writer’s purpose spelled out (John 20:31), or Luke if you want “an orderly account” from the start (Luke 1:3).</p>'
          f'<h3>How much of the Bible should I read a day?</h3><p>One chapter a day is an easy start: Acts 17:11 praises the Bereans, who “examined the Scriptures every day,” but the Bible sets no daily amount. '
          f'In our BSB audio an average chapter is about {int(round(avg))} minutes. If you miss days, see '
          '<a href="/how-to-catch-up-on-a-bible-reading-plan/">how to catch up on a reading plan</a>.</p>'
          '<h3>What should I read after the Gospels?</h3><p>Read Acts next: it opens “In my first book, O Theophilus” (Acts 1:1). Luke is addressed to the same Theophilus (Luke 1:3), so Acts is the same writer’s second book. '
          'It tells what the apostles did after Jesus rose. Then go back to Genesis for the beginning, and add a psalm a day.</p>'
          '<h3>How can I understand the Bible when I read it?</h3><p>Ask questions and read with others, as the official from Ethiopia did in Acts 8:31: “How can I,” he said, “unless someone guides me?” '
          'He had gone to Jerusalem to worship, and on the way home he sat in his chariot and read Isaiah (Acts 8:27–28). Philip “began with this very Scripture and told him the good news about Jesus” (Acts 8:35). '
          'Read the whole chapter around a verse, and ask who is speaking and to whom. The story is on our <a href="/bible-timeline/philip-and-the-ethiopian/">Philip and the Ethiopian timeline page</a>.</p>'
          + nquote("Acts 8:30-31") + nquote("Psalm 119:130") +
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/mark/1/">Read and listen to Mark 1</a><a href="/bsb/john/1/">Read and listen to John 1</a>'
          f'<a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a>'
          '<a href="/how-long-does-it-take-to-read-the-bible/">How long it takes to read the Bible</a><a href="/verses/new-year-bible-verses/">New Year Bible verses</a>'
          '<a href="/story-of-eternity/">The Story of Eternity timeline</a><a href="/explore-the-bible/">Explore the Bible</a></p></div></section>')
    s += appbox() + CATCHUP_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z") + footer(); write(path, s); urls.append(path)

# ---------------- Page 8: Is Ash Wednesday in the Bible? (daily page, Dec 20 2026) ----------------
# Listening times come from the BSB audio the site plays (the-bible-live/bsb/data.json). The live box shows when
# The Bible, Live next reads the chapters quoted here (same shared clock and data as the player).
ASH_LIVE = [("Joel", 2), ("Jonah", 3), ("Matthew", 6)]
ASH_JS = """<script>(function(){var box=document.getElementById('cu-live');if(!box||!window.fetch)return;var EP=Date.parse('%EPOCH%'),T=%TARGETS%;
function hm(s){s=Math.max(0,Math.round(s));var d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);return d?d+'d '+h+'h':h?h+'h '+m+'m':m+'m'}
function when(dt){return new Date(Date.now()+dt*1000).toLocaleString([],{weekday:'short',month:'short',day:'numeric',hour:'numeric',minute:'2-digit'})}
fetch('/the-bible-live/bsb/data.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(D){var L=0,i,k=0,s=0,st=[];for(i=0;i<D.d.length;i++){st.push(L);L+=D.d[i]}if(!(L>0))throw 0;
 var now=((Date.now()-EP)/1000)%L;if(now<0)now+=L;for(i=0;i<D.d.length;i++){if(s+D.d[i]>now){k=i;break}s+=D.d[i]}
 var b=0,c=k;while(c>=D.c[b]){c-=D.c[b];b++}var h='<li><span>Reading now</span><b><a href="/the-bible-live/">'+(D.n[b]==='Psalms'?'Psalm':D.n[b])+' '+(c+1)+'</a></b></li>';
 T.forEach(function(t){var j=0,q;for(q=0;q<t[0];q++)j+=D.c[q];j+=t[1]-1;var dt=st[j]-now;if(dt<0)dt+=L;
  h+='<li><span>Next reading of '+D.n[t[0]]+' '+t[1]+'</span><b>'+(dt<D.d[j]&&now>=st[j]?'on now':'in '+hm(dt)+' · '+when(dt))+'</b></li>'});
 box.innerHTML=h;box.hidden=false}).catch(function(){})})();</script>"""
def page_ash():
    path = "/is-ash-wednesday-in-the-bible/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def mins(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1] / 60
    rcl = [("Joel", 2), ("Psalms", 51), ("2 Corinthians", 5), ("2 Corinthians", 6), ("Matthew", 6)]
    rcl_min = int(round(sum(mins(n, c) for n, c in rcl)))
    targets = json.dumps([[D["n"].index(n), c] for n, c in ASH_LIVE])
    title = "Is Ash Wednesday in the Bible? | UpVerse Bible"
    desc = ("Ash Wednesday is not named in the Bible, but ashes as a sign of repentance are: Jonah 3:6, Daniel 9:3, Job 42:6. "
            "The verses in context, BSB and KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Is Ash Wednesday in the Bible?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Lent reading plan", "/lent-reading-plan/"), ("Is Ash Wednesday in the Bible?", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}</style>') + header(active="explore")
    rows = ""
    for ref, what, link in [
        ("Genesis 3:19", "“For dust you are, and to dust you shall return.” God speaks to Adam after he ate from the tree.", "/bsb/genesis/3/"),
        ("Genesis 18:27", "Abraham, pleading for Sodom: “though I am but dust and ashes.”", "/bsb/genesis/18/"),
        ("Esther 4:1–3", "Mordecai puts on sackcloth and ashes; the Jews fast, weep and lament.", "/bsb/esther/4/"),
        ("Job 42:6", "Job, after the LORD answers him: “I repent in dust and ashes.”", "/bsb/job/42/"),
        ("Daniel 9:3", "Daniel seeks God “with fasting, sackcloth, and ashes.”", "/bsb/daniel/9/"),
        ("Jonah 3:6", "The king of Nineveh “covered himself with sackcloth, and sat in ashes.”", "/bsb/jonah/3/"),
        ("Matthew 11:21", "Jesus: Tyre and Sidon “would have repented long ago in sackcloth and ashes.”", "/bsb/matthew/11/"),
    ]:
        rows += f'<tr><td style="white-space:nowrap"><a href="{link}">{ref}</a></td><td>{what}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/lent-reading-plan/">Lent reading plan</a> › Is Ash Wednesday in the Bible?</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Is Ash Wednesday in the Bible?</h1>'
          '<p class="lead" style="max-width:none">No. The Bible never mentions Ash Wednesday or Lent; both come from later church practice. '
          'Ashes as a sign of repentance and grief are in the Bible, though. The king of Nineveh “sat in ashes” (Jonah 3:6), and Daniel prayed “with fasting, sackcloth, and ashes” (Daniel 9:3). '
          'The words many churches say with the ashes come from Genesis 3:19: “For dust you are, and to dust you shall return.” '
          'In 2027 Ash Wednesday falls on February 10, the first day of our <a href="/lent-reading-plan/">40-day Lent reading plan</a>.</p>'
          '<h2>Where ashes appear in Scripture</h2>'
          '<p>These are the main passages that pair dust or ashes with sorrow or repentance. Each link opens the chapter in the Berean Standard Bible with its audio.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Passage</th><th>What happens</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<p class="muted" style="margin:6px 0 0">Ashes were also a sign of grief without any sin in view: Mordecai mourns a decree against his people (Esther 3:13; 4:1–3). '
          'For more verses on turning back to God, see <a href="/verses/bible-verses-about-repentance/">Bible verses about repentance</a> and '
          '<a href="/verses/bible-verses-about-fasting/">Bible verses about fasting</a>.</p>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear these chapters on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule. Here is what it is reading now, and when it next reaches Joel 2, Jonah 3 and Matthew 6, '
          'three of the chapters this page quotes.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>The key passages in context</h2>'
          '<h3>Genesis 3:19: dust you are</h3><p>The LORD God speaks to Adam after he has eaten from the tree he was told not to eat from (Genesis 3:17). '
          'He has just spoken to the serpent and to the woman (Genesis 3:14–16). Right after this verse Adam names his wife Eve (Genesis 3:20). Then the LORD God sends him out of the Garden of Eden '
          '“to work the ground from which he had been taken” (Genesis 3:23).</p>' + nquote("Genesis 3:19") +
          '<h3>Joel 2:12–13: return with all your heart</h3><p>Joel speaks to the people of Zion (Joel 2:1) after a plague of locusts has stripped the land (Joel 1:4). Chapter 2 opens with an alarm: '
          '“Blow the ram’s horn in Zion” (Joel 2:1). Then the LORD calls the people to return to Him. A few verses later the call widens to everyone: the aged, children and even a bride and bridegroom (Joel 2:15–16). '
          'Verse 18 gives the answer: “the LORD became jealous for His land, and He spared His people.”</p>' + nquote("Joel 2:12-13") +
          '<h3>Jonah 3:5–6: a city in sackcloth</h3><p>God sends Jonah to Nineveh “a second time” (Jonah 3:1). Jonah proclaims, “Forty more days and Nineveh will be overturned!” (Jonah 3:4). '
          'The people believe God and fast, and the king leaves his throne to sit in ashes. When God sees that they have turned from their evil ways, He relents (Jonah 3:10). '
          'In chapter 4 Jonah is angry at that mercy (Jonah 4:1). Our <a href="/bible-timeline/jonah/">Jonah timeline page</a> places the story in the 8th century BC, in the reign of Jeroboam II (2 Kings 14:25).</p>'
          + nquote("Jonah 3:5-6") +
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p><strong>Joel 2:13.</strong> The BSB says the LORD is “abounding in loving devotion. And He relents from sending disaster.” The KJV reads “of great kindness, and repenteth him of the evil.” '
          'Both describe the LORD turning back from sending disaster.</p>'
          '<p><strong>Job 42:6.</strong> The BSB reads “Therefore I despise myself, and I repent in dust and ashes.” The KJV reads “Wherefore I abhor myself, and repent in dust and ashes.”</p>'
          '<p><strong>Isaiah 61:3.</strong> The KJV promises “beauty for ashes”; the BSB says “a crown of beauty for ashes,” given “to console the mourners in Zion.”</p>'
          '<h2>Questions people ask about Ash Wednesday</h2>'
          '<h3>Is Ash Wednesday in the Bible?</h3><p>No: Scripture never names Ash Wednesday or Lent, though it shows people sitting in ashes to repent (Jonah 3:6). '
          'Daniel also prayed with ashes (Daniel 9:3), and Job repented “in dust and ashes” (Job 42:6). Churches that keep Ash Wednesday draw on those passages. Other churches do not keep the day, and the Bible does not mention it.</p>'
          '<h3>Where does “dust you are and to dust you shall return” come from?</h3><p>It comes from Genesis 3:19, God’s words to Adam after the first sin: “For dust you are, and to dust you shall return.” '
          'The KJV has “For dust thou art, and unto dust shalt thou return.” It looks back to Genesis 2:7, where the LORD God formed the man “from the dust of the ground.” '
          '<a href="/bsb/genesis/3/">Read and listen to Genesis 3</a>.</p>'
          '<h3>What do ashes mean in the Bible?</h3><p>In the Bible ashes show sorrow and humility, often with repentance: Job says “I repent in dust and ashes” (Job 42:6). Abraham calls himself “but dust and ashes” before the Lord (Genesis 18:27). '
          'They often go with sackcloth and fasting (Esther 4:3; Daniel 9:3). Joel 2:13 adds a warning about outward signs: “rend your hearts and not your garments.”</p>' + nquote("Job 42:5-6") +
          '<h3>Why is Lent 40 days?</h3><p>Many churches connect Lent’s forty days with Matthew 4:2, where Jesus fasted “forty days and forty nights” in the wilderness before He was tempted. '
          'Moses was with the LORD forty days and forty nights without bread or water (Exodus 34:28), and Elijah walked forty days and forty nights to Horeb (1 Kings 19:8). '
          'The forty-day season itself is a church tradition. See <a href="/bible-timeline/temptation/">the temptation in the wilderness</a> on our timeline.</p>' + nquote("Matthew 4:1-2") +
          '<h3>What does Matthew 6 say about fasting in public?</h3><p>In Matthew 6:16–18 Jesus tells those who fast to “anoint your head and wash your face, so that your fasting will not be obvious to men.” '
          'It is part of the Sermon on the Mount. This section opens with “Be careful not to perform your righteous acts before men to be seen by them” (Matthew 6:1). '
          'The same passage is the Gospel reading many churches use on Ash Wednesday. Christians draw different conclusions from it about ashes.</p>' + nquote("Matthew 6:16-18") +
          f'<h3>What Bible readings are used on Ash Wednesday?</h3><p>In the Revised Common Lectionary, used by many churches, the Ash Wednesday readings are Joel 2:1–2, 12–17 (or Isaiah 58:1–12), Psalm 51:1–17, 2 Corinthians 5:20b–6:10 and Matthew 6:1–6, 16–21. '
          f'Heard whole in our BSB audio, those five chapters take about {rcl_min} minutes: '
          '<a href="/bsb/joel/2/">Joel 2</a>, <a href="/bsb/psalms/51/">Psalm 51</a>, <a href="/bsb/2-corinthians/5/">2 Corinthians 5</a>, <a href="/bsb/2-corinthians/6/">2 Corinthians 6</a> and <a href="/bsb/matthew/6/">Matthew 6</a>. '
          'Source: <a href="https://pcusa.org/devotion/revised-common-lectionary/2018/2/14/" rel="noopener">Revised Common Lectionary, Ash Wednesday (PC(USA))</a>.</p>' + nquote("Psalm 51:10") +
          '<h3>When is Ash Wednesday in 2027?</h3><p>Ash Wednesday is February 10, 2027, counted back from Easter Sunday on March 28, the day that remembers the resurrection on “the first day of the week” (Matthew 28:1). Those are Western calendar dates; Scripture gives no date for Ash Wednesday itself. '
          'Our <a href="/lent-reading-plan/">Lent reading plan</a> starts that day with Psalm 6, one of the penitential psalms, and has a <a href="/lent-reading-plan/print/">printable checklist</a>.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/lent-reading-plan/">Lent reading plan 2027</a><a href="/verses/bible-verses-about-repentance/">Bible verses about repentance</a>'
          '<a href="/verses/bible-verses-about-fasting/">Bible verses about fasting</a><a href="/prayers/prayer-for-forgiveness/">Prayer for forgiveness</a>'
          '<a href="/bsb/joel/2/">Read and listen to Joel 2</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a>'
          '<a href="/verses/easter-bible-verses/">Easter Bible verses</a><a href="/explore-the-bible/">Explore the Bible</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets) + footer(); write(path, s); urls.append(path)

# ---------------- Page 9: How to reflect on a Bible verse (daily page, Dec 21 2026) ----------------
# The first box shows today's verse from /daily/<n>.json (same day number as /verse-of-the-day/). The live box shows when
# The Bible, Live next reads three chapters quoted here (ASH_JS, same shared clock and data as the player).
REFLECT_LIVE = [("Joshua", 1), ("Psalms", 1), ("Philippians", 4)]
REFLECT_JS = """<script>(function(){var box=document.getElementById('rf-today');if(!box||!window.fetch)return;var d=new Date(),s=new Date(d.getFullYear(),0,0),day=Math.floor((d-s)/864e5),y=d.getFullYear();
if(((y%4===0&&y%100!==0)||y%400===0)&&day>59)day--;var i=(day-1+365)%365;
fetch('/daily/'+i+'.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(v){
 box.querySelector('.rf-v').textContent=(v.bsb||v.segs).map(function(x){return x[0]}).join('');
 if(v.bsb){var k=box.querySelector('.rf-k');k.textContent='KJV: '+v.segs.map(function(x){return x[0]}).join('');k.hidden=false}
 var a=box.querySelector('.rf-r');a.textContent=v.ref+(v.bsb?' (BSB)':' (KJV)');a.href=v.bsbchap||v.chap;box.querySelector('.rf-c').href=v.bsbchap||v.chap;box.querySelector('.rf-d').href=v.url;
 box.querySelector('.rf-t').hidden=false}).catch(function(){})})();</script>"""
def page_reflect():
    path = "/how-to-reflect-on-a-bible-verse/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    ps1, php4 = int(round(secs("Psalms", 1))), secs("Philippians", 4) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in REFLECT_LIVE])
    title = "How to Reflect on a Bible Verse | UpVerse Bible"
    desc = ("How to reflect on a Bible verse in five steps, with Philippians 4:13 as a worked example, today's verse to try, "
            "and what Joshua 1:8 means by meditate.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "How to reflect on a Bible verse", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Verse of the day", "/verse-of-the-day/"), ("How to reflect on a Bible verse", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.rf-t .rf-v{font:400 21px/1.6 Literata,Georgia,serif;color:#fff}.rf-t{display:grid;gap:10px}.rf-t[hidden]{display:none}</style>') + header(active="explore")
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/verse-of-the-day/">Verse of the day</a> › How to reflect on a Bible verse</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">How to reflect on a Bible verse</h1>'
          '<p class="lead" style="max-width:none">To reflect on a Bible verse, read it slowly, find out who is speaking and to whom, and read the verses before and after it. '
          'Then ask what it says, and choose one thing to pray or do. Psalm 1:2 describes a man who meditates on God’s law “day and night.” '
          'You can start with ten quiet minutes and today’s <a href="/verse-of-the-day/">verse of the day</a>.</p>'
          '<h2>Five steps for one verse</h2><ol>'
          '<li><strong>Read it slowly, then read it aloud.</strong> The LORD told Joshua that the Book of the Law “must not depart from your mouth” (Joshua 1:8).</li>'
          '<li><strong>Ask who is speaking, and to whom.</strong> A promise to Joshua, a prayer of David and a letter to a church each need a different first question.</li>'
          '<li><strong>Read what comes just before and after.</strong> Open the whole chapter. Most take only a few minutes to read or hear.</li>'
          '<li><strong>Notice the words.</strong> Look for a repeated word, a “therefore,” a “but” or a command. Compare two translations where they differ.</li>'
          '<li><strong>Answer it.</strong> Turn the verse into a short prayer, and pick one thing to do today. James 1:22 says, “Be doers of the word, and not hearers only.”</li>'
          '</ol></div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" id="rf-today" aria-labelledby="rf-h">'
          '<h2 id="rf-h">Try it with today’s verse</h2>'
          '<div class="rf-t" hidden><p class="rf-v"></p><p class="rf-k" hidden></p><p><a class="rf-r" href="/verse-of-the-day/">Verse of the day</a></p>'
          '<p><a class="rf-c" href="/verse-of-the-day/">Open the chapter</a> to see who is speaking and what comes before. Then compare your notes with <a class="rf-d" href="/devotional/">our short devotional on this verse</a>.</p></div>'
          '<p>A new verse appears here each day.</p>'
          '<a class="btn" href="/verse-of-the-day/">Open the verse of the day</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>A worked example: Philippians 4:13</h2>' + nquote("Philippians 4:13") +
          '<p><strong>Who is speaking?</strong> Paul, writing to “all the saints in Christ Jesus at Philippi” (Philippians 1:1). He writes as a prisoner: “I am in chains for Christ” (Philippians 1:13).</p>'
          '<p><strong>What comes before?</strong> Paul thanks the Philippians for their concern (Philippians 4:10). He says he has “learned to be content regardless of my circumstances” (Philippians 4:11). '
          'Then he names those circumstances:</p>' + nquote("Philippians 4:12") +
          '<p><strong>What comes after?</strong> “Nevertheless, you have done well to share in my affliction” (Philippians 4:14). The church at Philippi had sent him gifts with Epaphroditus (Philippians 4:18).</p>'
          '<p><strong>What do I notice?</strong> Read alone, “all things” can sound like a promise of success at anything. In the chapter it follows being filled and being hungry, having plenty and having need. '
          'Paul is speaking about staying content in both, with strength that comes from Christ.</p>'
          '<p><strong>How do I answer?</strong> A prayer might be: “Lord, give me strength to be content today, with much or with little.” One thing to do might be to help someone in need, as the Philippians did. '
          f'All of <a href="/bsb/philippians/4/">Philippians 4</a> takes about {php4:.1f} minutes to hear in our BSB audio. More on the verse itself is on our <a href="/verses/philippians-4-13/">Philippians 4:13 page</a>.</p>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear these chapters on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule. Here is what it is reading now, and when it next reaches three chapters this page quotes.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Three passages about reflecting, in context</h2>'
          '<h3>Joshua 1:8: day and night</h3><p>Moses has died, and the LORD speaks to Joshua, who must now lead Israel across the Jordan (Joshua 1:1–2). '
          'The verse before tells him to observe all the law Moses commanded (Joshua 1:7). The verse after is the well-known “Have I not commanded you to be strong and courageous?” (<a href="/verses/joshua-1-9/">Joshua 1:9</a>). '
          'On our Bible timeline this stands at the start of the era of the Promised Land and the Judges: see <a href="/bible-timeline/joshua-leads-israel/">Joshua becomes Israel’s leader</a>.</p>'
          + nquote("Joshua 1:8") +
          '<h3>Psalm 1:1–3: a tree by the water</h3><p>This is how the book of Psalms opens. The man who meditates on the law is compared to a tree with a steady supply of water. '
          f'The next verse compares the wicked to chaff blown off by the wind (Psalm 1:4). The whole psalm is six verses, about {ps1} seconds in our BSB audio: <a href="/bsb/psalms/1/">read and listen to Psalm 1</a>.</p>'
          + nquote("Psalm 1:1-3") +
          '<h3>Luke 2:19: Mary pondered</h3><p>After Jesus is born, <a href="/bible-timeline/shepherds/">shepherds</a> hurry to Bethlehem and repeat what the angel told them about the Child (Luke 2:15–17). '
          'Everyone who hears is amazed (Luke 2:18). Mary does something quieter. Then the shepherds go back and praise God (Luke 2:20). '
          'Twelve years later, after finding Jesus in the temple, she again “treasured up all these things in her heart” (Luke 2:51).</p>' + nquote("Luke 2:19") +
          '<h2>BSB and KJV: wordings that change how you read</h2>'
          '<p><strong>Psalm 77:12.</strong> The BSB says “I will reflect on all You have done and ponder Your mighty deeds.” The KJV reads “I will meditate also of all thy work, and talk of thy doings.” '
          'Where one has “ponder,” the other has “talk.”</p>'
          '<p><strong>Psalm 63:6.</strong> The BSB has “I think of You through the watches of the night.” The KJV has “meditate on thee in the night watches.”</p>'
          '<p><strong>Psalm 119:148.</strong> The KJV says “Mine eyes prevent the night watches.” The BSB reads “My eyes anticipate the watches of night,” which shows the older sense of “prevent”: to come before.</p>'
          '<h2>Questions people ask about reflecting on Scripture</h2>'
          '<h3>What does it mean to meditate on God’s word?</h3><p>In Joshua 1:8 it means keeping God’s words in your mouth and mind “day and night, so that you may be careful to do everything written in it.” '
          'The Hebrew verb there is <em>hagah</em>, which Strong’s dictionary explains as “to murmur” and “to ponder.” The same verb is used for the peoples who “plot in vain” (Psalm 2:1), a dove’s moan (Isaiah 38:14) and a lion over its prey (Isaiah 31:4). '
          'It can be a sound as well as a thought, which is a good reason to read a verse aloud. Source: <a href="https://biblehub.com/hebrew/1897.htm" rel="noopener">Strong’s Hebrew 1897 (Bible Hub)</a>.</p>'
          '<h3>What questions should I ask about a Bible verse?</h3><p>Start with the request in Psalm 119:18, “Open my eyes that I may see wondrous things from Your law,” then ask these five:</p><ul>'
          '<li>Who is speaking, and to whom?</li><li>What has just happened, and what happens next?</li><li>What does this verse say about God?</li>'
          '<li>Is there a command, a promise or an example here, and who is it for?</li><li>What will I pray or do because of it?</li></ul>' + nquote("Psalm 119:18") +
          '<h3>How do I avoid taking a verse out of context?</h3><p>Read the verses around it and compare it with the rest of Scripture, as Jesus did in Matthew 4:7: “It is also written.” '
          'In <a href="/bible-timeline/temptation/">the temptation in the wilderness</a>, the devil quotes Psalm 91:11–12 to urge Jesus to throw Himself down from the temple (Matthew 4:5–6). '
          'Psalm 91:11 also says the angels will “guard you in all your ways,” words that the quotation in Matthew 4:6 does not include. Jesus answers from Deuteronomy 6:16.</p>' + nquote("Matthew 4:6-7") +
          '<h3>How long should I spend reflecting on one verse?</h3><p>The Bible gives no set time: Psalm 119:97 says of God’s law, “All day long it is my meditation.” '
          'Ten minutes is usually enough to read a verse, its chapter and a translation beside it. Then keep the verse with you and come back to it at a meal or before you sleep. In Psalm 119:148 the writer is awake before the night watches to meditate on God’s word.</p>'
          '<h3>What if I don’t understand the verse?</h3><p>Keep it and ask for help: Luke 2:50–51 says Mary and Joseph “did not understand” what Jesus told them, yet Mary treasured it in her heart. '
          'Philip asked an official who was reading Isaiah if he understood it. “How can I,” he said, “unless someone guides me?” (Acts 8:31). In Nehemiah 8:8 the readers explained the Law “so that the people could understand.” '
          'Read the chapter again, try the other translation, and ask someone who knows the Bible well.</p>' + nquote("Nehemiah 8:8") +
          '<h3>What should I do after reflecting on a verse?</h3><p>Do what it says: James 1:22 warns those who only hear the word, “you are deceiving yourselves.” '
          'James compares them to a man who looks in a mirror and at once forgets his own face (James 1:23–24). '
          'So write down one action small enough for today, such as an apology, a call or a gift.</p>' + nquote("James 1:22-25") +
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/verse-of-the-day/">Bible verse of the day</a><a href="/devotional/">Short devotionals, one verse each</a>'
          '<a href="/verses/bible-verses-about-the-word-of-god/">Bible verses about the Word of God</a><a href="/verses/bible-verses-about-the-mind/">Bible verses about the mind</a>'
          '<a href="/where-to-start-reading-the-bible/">Where to start reading the Bible</a>'
          f'<a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a>'
          '<a href="/prayers/morning-prayer/">Morning prayer</a><a href="/explore-the-bible/">Explore the Bible</a></p></div></section>')
    s += appbox() + REFLECT_JS + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("'+D.n[t[0]]+' '", "'+(D.n[t[0]]==='Psalms'?'Psalm':D.n[t[0]])+' '") + footer(); write(path, s); urls.append(path)

# ---------------- Daily page 6: What happened after David killed Goliath (Dec 22, 2026) ----------------
DAVID_LIVE = [("1 Samuel", 17), ("1 Samuel", 18), ("1 Samuel", 19)]
def page_david():
    path = "/what-happened-after-david-killed-goliath/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def mins(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1] / 60
    s18 = mins("1 Samuel", 18)
    s1719 = int(round(mins("1 Samuel", 17) + mins("1 Samuel", 18) + mins("1 Samuel", 19)))
    targets = json.dumps([[D["n"].index(n), c] for n, c in DAVID_LIVE])
    title = "What Happened After David Killed Goliath? | UpVerse Bible"
    desc = ("After David killed Goliath, Israel chased the Philistines, Jonathan made a covenant with him and Saul grew jealous. "
            "1 Samuel 17:51 to 19:12 in order.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "What happened after David killed Goliath?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Bible timeline", "/bible-timeline/"), ("What happened after David killed Goliath?", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS) + header(active="explore")
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-timeline/">Bible timeline</a> › What happened after David killed Goliath?</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">What happened after David killed Goliath?</h1>'
          '<p class="lead" style="max-width:none">After David killed Goliath, he cut off the giant’s head with Goliath’s own sword, and Israel chased the fleeing Philistines to Gath and Ekron (1 Samuel 17:51–52). '
          'Saul kept David at court, and Jonathan made a covenant with him (1 Samuel 18:1–3). Then the women sang “Saul has slain his thousands, and David his tens of thousands,” and Saul grew jealous (1 Samuel 18:7–9). '
          'Saul hurled his spear at David more than once, and David finally fled (1 Samuel 18:10–11; 19:9–10).</p>'
          '<p>Here is the whole sequence from <a href="/bsb/1-samuel/17/#v51">1 Samuel 17:51</a> to 19:12, in the order the Bible tells it. '
          f'The three chapters take about {s1719} minutes to hear in our BSB audio. For the fight itself, see <a href="/stories/david-and-goliath/">the story of David and Goliath</a>.</p>'
          '</div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>What happened next, in order</h2>'
          '<h3>1. The Philistines ran, and Israel chased them</h3>'
          '<p>David had no sword in his hand (1 Samuel 17:50). He took Goliath’s. When the Philistine army saw their champion dead, they fled.</p>' + nquote("1 Samuel 17:51-52") +
          '<p>On the way back, Israel plundered the Philistine camps (1 Samuel 17:53). David had told Goliath, “the battle is the LORD’s” (1 Samuel 17:47), and the rout followed at once.</p>'
          '<h3>2. David took the head to Jerusalem and kept the weapons</h3>' + nquote("1 Samuel 17:54") +
          '<h3>3. Saul asked, “Whose son are you?”</h3>'
          '<p>Saul had watched David go out and asked Abner, his army commander, who the young man’s father was. Abner did not know (1 Samuel 17:55–56). '
          'Abner brought David to Saul with Goliath’s head still in his hand.</p>' + nquote("1 Samuel 17:58") +
          '<h3>4. Jonathan made a covenant with David</h3>'
          '<p>Jonathan was Saul’s son. As soon as David finished speaking with Saul, Jonathan “loved him as himself” (1 Samuel 18:1). From that day Saul kept David with him and did not let him go home (1 Samuel 18:2).</p>' + nquote("1 Samuel 18:3-4") +
          '<h3>5. David was promoted, and the women’s song made Saul jealous</h3>'
          '<p>Saul set David over the men of war, and the people and Saul’s officers were pleased (1 Samuel 18:5). As the army came home, women from every town met King Saul with tambourines and singing (1 Samuel 18:6).</p>'
          + nquote("1 Samuel 18:7-9") +
          '<h3>6. Saul threw a spear at David</h3>'
          '<p>The next day a spirit of distress came on Saul while David played the harp, as he had done before (1 Samuel 18:10; 16:23).</p>' + nquote("1 Samuel 18:10-12") +
          '<p>Saul then sent David away to command a thousand men. All Israel and Judah loved David, because he led them out to battle and back (1 Samuel 18:13–16).</p>'
          '<h3>7. Saul offered his daughters and hoped the Philistines would kill David</h3>'
          '<p>Saul offered his older daughter Merab if David would fight the LORD’s battles. His real thought was “let the hand of the Philistines be against him” (1 Samuel 18:17). '
          'Merab was given to Adriel of Meholah instead (1 Samuel 18:19). Saul’s younger daughter Michal loved David, and Saul asked for a hundred Philistine foreskins as the bride price. '
          'David and his men killed two hundred Philistines, and Saul gave him Michal (1 Samuel 18:25–27).</p>'
          '<h3>8. Saul became David’s enemy, and David fled</h3>'
          '<p>“From then on Saul was David’s enemy” (1 Samuel 18:29). Saul told Jonathan and his servants to kill David. Jonathan warned David and spoke up for him: “He took his life in his hands when he struck down the Philistine” (1 Samuel 19:5). '
          'Saul swore David would not be put to death (1 Samuel 19:6). After David won another battle, Saul threw his spear again.</p>' + nquote("1 Samuel 19:10") +
          '<p>That night Saul sent men to watch David’s house. Michal let him down through a window, and he escaped (1 Samuel 19:11–12). '
          'The title of <a href="/bsb/psalms/59/">Psalm 59</a> ties that psalm to this night: “A Miktam of David, when Saul sent men to watch David’s house in order to kill him.”</p>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear these chapters on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule. Here is what it is reading now, and when it next reaches 1 Samuel 17, 18 and 19.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Where this sits on the Bible timeline</h2>'
          '<p>On our <a href="/bible-timeline/">Bible timeline</a> these chapters belong to the Kings of Israel era. The events run in this order:</p><ol>'
          '<li><a href="/bible-timeline/saul-becomes-king/">Saul becomes king</a> (1 Samuel 10)</li>'
          '<li><a href="/bible-timeline/david-anointed/">Samuel anoints David</a> in Bethlehem (1 Samuel 16)</li>'
          '<li><a href="/bible-timeline/david-and-goliath/">David and Goliath</a>, about 1020 BC (1 Samuel 17)</li>'
          '<li><a href="/bible-timeline/david-and-jonathan/">David and Jonathan</a>, about 1015 BC (1 Samuel 18–20)</li>'
          '<li><a href="/bible-timeline/david-becomes-king/">David becomes king</a>, about 1010–1003 BC (2 Samuel 2–5)</li></ol>'
          '<p>The dates are approximate. Scripture gives no year for the battle in the Valley of Elah.</p>'
          '<h2>BSB and KJV: “prospered” or “behaved himself wisely”?</h2>'
          '<p>Four verses in 1 Samuel 18 describe David’s success with the same Hebrew verb, and the two translations bring out different sides of it:</p><ul>'
          '<li><strong>18:5.</strong> BSB: “David marched out and prospered in everything Saul sent him to do.” KJV: “David went out whithersoever Saul sent him, and behaved himself wisely.”</li>'
          '<li><strong>18:14.</strong> BSB: “he continued to prosper in all his ways.” KJV: “David behaved himself wisely in all his ways.”</li>'
          '<li><strong>18:15.</strong> BSB: “When Saul saw that David was very successful.” KJV: “when Saul saw that he behaved himself very wisely.”</li>'
          '<li><strong>18:30.</strong> BSB: “David was more successful than all of Saul’s officers.” KJV: “David behaved himself more wisely than all the servants of Saul.”</li></ul>'
          '<p>The verb is <em>sakal</em>, whose meanings in Strong’s dictionary include acting circumspectly or wisely and having success. Source: <a href="https://biblehub.com/hebrew/7919.htm" rel="noopener">Strong’s Hebrew 7919 (Bible Hub)</a>. '
          'Read together, the two translations show what Saul saw: a young man who acted wisely and kept winning. One more wording to notice is 1 Samuel 18:9. The BSB says Saul “kept a jealous eye on David,” and the KJV simply says “Saul eyed David from that day and forward.”</p>'
          '<h2>Questions people ask about what happened after Goliath</h2>'
          '<h3>What did David do with Goliath’s head?</h3><p>David took Goliath’s head to Jerusalem, according to 1 Samuel 17:54, and put Goliath’s weapons in his own tent. '
          'The Jebusites still held Jerusalem (Joshua 15:63; Judges 1:21). David captured its fortress, “the fortress of Zion,” only after he became king (2 Samuel 5:6–7). The text does not say why he took the head there.</p>'
          '<h3>What happened to Goliath’s sword?</h3><p>Goliath’s sword ended up with the priests at Nob, and David took it back when he fled from Saul (1 Samuel 21:8–9). '
          'It was wrapped in a cloth behind the ephod. David had arrived without a weapon.</p>' + nquote("1 Samuel 21:9") +
          '<p>Saul later learned that the priest Ahimelech had given David “the sword of Goliath the Philistine” (1 Samuel 22:10).</p>'
          '<h3>Why did Saul ask whose son David was?</h3><p>1 Samuel 17:55–58 does not say why Saul asked, even though David had already served him as harpist and armor-bearer (1 Samuel 16:21–23). '
          'Saul asked Abner “whose son is this young man?” and then asked David himself. One suggestion readers make is that Saul needed the father’s name because he had promised to exempt the winner’s father’s house from taxation (1 Samuel 17:25). That is an interpretation. '
          'What the text records is David’s answer: “I am the son of your servant Jesse of Bethlehem.”</p>'
          '<h3>Did David get the reward Saul promised for killing Goliath?</h3><p>Partly, and late: 1 Samuel 17:25 promised great riches, the king’s daughter and a tax exemption for the winner’s family. '
          'The first daughter, Merab, was given to another man (1 Samuel 18:19). Saul gave David his daughter Michal only after setting a bride price of a hundred Philistine foreskins. Saul hoped David would die winning it (1 Samuel 18:25–27). '
          'Scripture does not say whether the riches or the exemption were ever paid.</p>' + nquote("1 Samuel 17:25") +
          '<h3>Why was Saul jealous of David?</h3><p>Saul was jealous because the women’s song gave David more credit than the king (1 Samuel 18:8). “They have ascribed tens of thousands to David,” he said, “but only thousands to me.” '
          'He feared the kingdom would go to David. 1 Samuel 18:12 adds why he was afraid: “the LORD was with David but had departed from Saul.” Samuel had already told Saul that the LORD had torn the kingdom from him (1 Samuel 15:28).</p>'
          '<h3>How long after Goliath did David become king?</h3><p>The Bible gives no exact number of years, but 2 Samuel 5:4 says David “was thirty years old when he became king.” Before the battle Saul called him “just a boy” (1 Samuel 17:33). '
          'Between the two come years of running from Saul (1 Samuel 19–30) and Saul’s death (1 Samuel 31). Then came seven and a half years as king of Judah in Hebron, and then the kingship over all Israel (2 Samuel 5:3–5). '
          f'Our timeline places Goliath about 1020 BC and David’s reign from about 1010 BC. Outside the Bible, the 9th-century BC <a href="/biblical-archaeology/tel-dan-stele/">Tel Dan Stele</a>, found in 1993, includes a phrase most scholars read as “House of David,” the name of Judah’s royal line.</p>'
          + nquote("2 Samuel 5:4-5") +
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/stories/david-and-goliath/">The story of David and Goliath</a><a href="/bible-timeline/david-and-jonathan/">David and Jonathan on the timeline</a>'
          '<a href="/people-of-the-bible/david/">David in the Bible</a><a href="/people-of-the-bible/saul/">Saul, the first king of Israel</a>'
          f'<a href="/bsb/1-samuel/18/">Read and listen to 1 Samuel 18 ({s18:.0f} min)</a><a href="/verses/bible-verses-about-friendship/">Bible verses about friendship</a>'
          '<a href="/verses/bible-verses-about-jealousy/">Bible verses about jealousy</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a>'
          '<a href="/bible-timeline/">The Bible timeline</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets) + footer(); write(path, s); urls.append(path)

# ---------------- Daily page 7: Psalm 4 evening devotional (Dec 23, 2026) ----------------
# Listening times come from the BSB audio the site plays (the-bible-live/bsb/data.json). The live box shows when
# The Bible, Live next reads Psalms 3, 4 and 5 (ASH_JS, same shared clock and data as the player).
PSALM4_LIVE = [("Psalms", 3), ("Psalms", 4), ("Psalms", 5)]
def page_psalm4():
    path = "/psalm-4-evening-devotional/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    p4 = int(round(secs("Psalms", 4)))
    p35 = secs("Psalms", 3) + secs("Psalms", 4) + secs("Psalms", 5)
    targets = json.dumps([[D["n"].index(n), c] for n, c in PSALM4_LIVE])
    title = "Psalm 4 Evening Devotional and Prayer | UpVerse Bible"
    desc = ("An evening devotional on Psalm 4 in the BSB with the KJV: what Psalm 4:8 means, “be angry and sin not” in 4:4, "
            "and a short prayer before sleep.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Psalm 4: an evening devotional", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Devotionals", "/devotional/"), ("Psalm 4 evening devotional", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.p4-pr{border-left:4px solid var(--tint);padding:4px 0 4px 16px;font:400 20px/1.6 Literata,Georgia,serif}</style>') + header(active="explore")
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/devotional/">Devotionals</a> › Psalm 4 evening devotional</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Psalm 4: an evening devotional</h1>'
          '<p class="lead" style="max-width:none">Psalm 4 is a short prayer of David that ends at bedtime: “I will lie down and sleep in peace, for You alone, O LORD, make me dwell in safety” (Psalm 4:8). '
          'In eight verses David moves from distress to a calm heart. He tells the people who shame him to search their hearts “on your bed” and to trust the LORD (Psalm 4:2–5). '
          f'Many readers pray it at the end of the day. The whole psalm takes about {p4} seconds to hear in our BSB audio.</p>'
          '<p>Below: the psalm itself, a five-part devotional for tonight, a short prayer, the psalm in context, '
          'the BSB and KJV wordings readers ask about, and answers to common questions. You can also <a href="/bsb/psalms/4/">read and listen to Psalm 4</a> in the BSB reader.</p>'
          '<h2>Read Psalm 4</h2>' + nquote("Psalm 4:1-8") +
          '</div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Five steps for tonight</h2>'
          '<h3>1. Call, and remember (verse 1)</h3>'
          '<p>David starts with a request, “Answer me when I call,” and a memory: “You have relieved my distress.” He asks for help tonight because God has helped before. '
          'Before you sleep, name one time God carried you through a hard day.</p>'
          '<h3>2. Turn from what is empty (verses 2–3)</h3>'
          '<p>David speaks to people who shame him: “How long will you love vanity and seek after lies?” Then he answers them: “the LORD hears when I call to Him” (Psalm 4:3). '
          'Ask what words from today are still loud in your head, and set them beside that verse.</p>'
          '<h3>3. Search your heart on your bed (verses 4–5)</h3>' + nquote("Psalm 4:4-5") +
          '<p>The bed is where David sends his listeners: think it through, say nothing rash, “be still.” Then “trust in the LORD.” '
          'If anger or worry from the day is still with you, bring it to God by name, and leave it with Him.</p>'
          '<h3>4. Ask for the light of His face (verses 6–7)</h3>'
          '<p>“Many ask, ‘Who can show us the good?’” David turns that question into a prayer: “Shine the light of Your face upon us, O LORD” (Psalm 4:6). '
          'The picture is the same as in the priestly blessing: “may the LORD cause His face to shine upon you” (Numbers 6:25). '
          'Verse 7 says this gladness is greater than a full harvest of grain and new wine. Thank God for one good thing from today.</p>'
          '<h3>5. Lie down in peace (verse 8)</h3>' + nquote("Psalm 4:8") +
          '<p>David does not say the trouble is gone. He says who keeps him safe: “You alone, O LORD.” That is the last line to say before you close your eyes.</p>'
          '<h2>A prayer from Psalm 4</h2>'
          '<p class="p4-pr">LORD, You hear me when I call. You have helped me before; help me tonight. Quiet my heart on my bed, and keep me from sin in my anger. '
          'Let the light of Your face shine on us. Fill my heart with Your joy. I will lie down and sleep in peace, for You alone make me dwell in safety. Amen.</p>'
          '<p class="muted">This prayer uses the words of Psalm 4:1, 3, 4, 6, 7 and 8. For more prayers like it, see our <a href="/prayers/night-prayer/">night prayer</a>.</p>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear Psalm 4 on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule. Here is what it is reading now, and when it next reaches Psalms 3, 4 and 5. '
          f'The three psalms together take about {p35 / 60:.0f} minutes.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Psalm 4 in context</h2>'
          '<p><strong>Who is speaking, and to whom?</strong> The title says “A Psalm of David,” written “for the choirmaster” and “with stringed instruments” (Psalm 4:1). '
          'David speaks to God in verses 1, 6, 7 and 8, and to people in verses 2 to 5. Verse 2 names them “O men,” and most readers take verses 4 and 5 as still spoken to them.</p>'
          '<p><strong>What comes before?</strong> Psalm 3 is titled “A Psalm of David, when he fled from his son Absalom” (Psalm 3:1). It also has a night in it:</p>' + nquote("Psalm 3:5") +
          '<p>Psalm 4 gives no occasion in its title. Some readers place it in the same days as Psalm 3; the text does not say so.</p>'
          '<p><strong>What comes after?</strong> Psalm 5 turns to the morning: “In the morning, O LORD, You hear my voice” (Psalm 5:3). So in Psalm 3 David lies down and wakes, Psalm 4 ends as he lies down, and in Psalm 5 he rises to pray.</p>'
          '<p><strong>Where it sits on the timeline.</strong> Our <a href="/bible-timeline/psalms-of-david/">David and the Psalms</a> page places David’s psalms about 1000 BC, in the era of the kings of Israel. '
          'Read more about him on <a href="/people-of-the-bible/david/">David in the Bible</a>.</p>'
          '<h2>BSB and KJV: wordings readers ask about</h2>'
          '<p><strong>4:1.</strong> BSB: “You have relieved my distress.” KJV: “Thou hast enlarged me when I was in distress.” The KJV keeps the picture of being given room; the BSB gives the sense.</p>'
          '<p><strong>4:2.</strong> BSB: “seek after lies.” KJV: “seek after leasing.” <em>Leasing</em> is an old English word for lying. The KJV uses it twice, here and in Psalm 5:6, where the BSB has “those who tell lies.”</p>'
          '<p><strong>4:4.</strong> BSB: “Be angry, yet do not sin; on your bed, search your heart and be still.” KJV: “Stand in awe, and sin not: Commune with your own heart upon your bed, and be still.” '
          'The Hebrew verb is <em>ragaz</em>, which Strong’s dictionary defines as “to quiver (with any violent emotion, especially anger or fear).” The KJV reads it as fear and awe; the BSB reads it as anger. '
          'Source: <a href="https://biblehub.com/hebrew/7264.htm" rel="noopener">Strong’s Hebrew 7264 (Bible Hub)</a>.</p>'
          '<p><strong>4:8.</strong> BSB: “I will lie down and sleep in peace, for You alone, O LORD, make me dwell in safety.” KJV: “I will both lay me down in peace, and sleep: For thou, Lord, only makest me dwell in safety.” '
          'The KJV’s “both … and” links the two actions, lying down and falling asleep.</p>'
          '<h2>Questions people ask about Psalm 4</h2>'
          '<h3>What is Psalm 4 about?</h3><p>Psalm 4 is David’s prayer for help when others shame him, and it ends in trust: “I will lie down and sleep in peace” (Psalm 4:8). '
          'He asks God to answer (4:1), warns his accusers (4:2–5), asks for the light of God’s face (4:6) and says God has given him more joy than a rich harvest (4:7).</p>'
          '<h3>What does Psalm 4:8 mean?</h3><p>In Psalm 4:8 David says he can sleep in peace because the LORD alone keeps him safe. '
          'The psalm does not say his troubles are over, and verse 2 shows people still shaming him. Psalm 3:5 has the same trust: “I lie down and sleep; I wake again, for the LORD sustains me.” Proverbs 3:24 adds, “when you rest, your sleep will be sweet.” '
          'More verses like it are on <a href="/verses/bible-verses-about-sleep/">Bible verses about sleep</a>.</p>'
          '<h3>Does Ephesians 4:26 quote Psalm 4:4?</h3><p>Yes, most likely: Ephesians 4:26 begins “Be angry, yet do not sin,” the same words as the BSB’s Psalm 4:4. '
          'A translators’ commentary from the United Bible Societies says the first part of Ephesians 4:26 seems to quote Psalm 4:4 in the Greek Septuagint, word for word. '
          'Paul then adds, “Do not let the sun set upon your anger.” Source: <a href="https://tips.translation.bible/story/translation-commentary-on-ephesians-426/" rel="noopener">Translation commentary on Ephesians 4:26 (Translation Insights and Perspectives)</a>.</p>'
          + nquote("Ephesians 4:26") +
          '<p>For more on this, see <a href="/verses/bible-verses-about-anger/">Bible verses about anger</a>.</p>'
          '<h3>What does “commune with your own heart upon your bed” mean?</h3><p>In Psalm 4:4 (KJV) it means to think things over quietly at night instead of acting on anger or fear. The BSB puts it as “on your bed, search your heart and be still.” '
          'The KJV uses a similar phrase in Psalm 77:6, from a night when the writer could not sleep (Psalm 77:4): “I commune with mine own heart.” Psalm 63:6 says, “When I remember You on my bed, I think of You through the watches of the night.”</p>'
          '<h3>What does Selah mean in Psalm 4?</h3><p>The Bible does not explain the word Selah, which comes twice in Psalm 4, at the end of Psalm 4:2 and 4:4. '
          'In our text it appears in 71 verses of the Psalms and three times in Habakkuk 3. Many readers take it as a pause or a direction for the musicians. That is a suggestion; no verse defines it.</p>'
          '<h3>Who wrote Psalm 4, and when?</h3><p>David wrote it, says Psalm 4:1 (“A Psalm of David”), and the title gives no date or event. It is set for the choirmaster with stringed instruments; the KJV has “on Neginoth,” the Hebrew word the BSB translates as “stringed instruments.” '
          'Psalm 3, just before it, is tied to David’s flight from Absalom, which is why some link the two.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/psalms/4/">Read and listen to Psalm 4</a><a href="/bsb/psalms/3/">Psalm 3</a><a href="/bsb/psalms/5/">Psalm 5</a>'
          '<a href="/verses/bible-verses-for-night/">Bible verses for night</a><a href="/verses/bible-verses-about-sleep/">Bible verses about sleep</a>'
          '<a href="/verses/bible-verses-about-peace/">Bible verses about peace</a><a href="/prayers/night-prayer/">Night prayer</a>'
          '<a href="/prayers/morning-prayer/">Morning prayer</a><a href="/how-to-reflect-on-a-bible-verse/">How to reflect on a Bible verse</a>'
          '<a href="/devotional/">Short devotionals, one verse each</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("'+D.n[t[0]]+' '", "'+(D.n[t[0]]==='Psalms'?'Psalm':D.n[t[0]])+' '").replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

# ---------------- Daily page 8: What is Epiphany in the Bible? (Dec 24, 2026) ----------------
# Listening times come from the BSB audio the site plays (the-bible-live/bsb/data.json). The live box shows when
# The Bible, Live next reads Matthew 2, Isaiah 60 and Matthew 3 (ASH_JS, same shared clock and data as the player).
# Word counts for epiphaneia (Strong's 2015) and magos (Strong's 3097) are from Bible Hub, linked on the page.
EPIPHANY_LIVE = [("Matthew", 2), ("Isaiah", 60), ("Matthew", 3)]
def page_epiphany():
    path = "/what-is-epiphany-in-the-bible/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    m2 = secs("Matthew", 2) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in EPIPHANY_LIVE])
    title = "What Is Epiphany in the Bible? | UpVerse Bible"
    desc = ("Many churches keep Epiphany on January 6 for the Magi’s visit in Matthew 2:1–12. The word is not in English Bibles, "
            "but its Greek original is. BSB with KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "What is Epiphany in the Bible?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("The visit of the wise men", "/bible-timeline/wise-men/"), ("What is Epiphany in the Bible?", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}</style>') + header(active="explore")
    rows = ""
    for ref, bsb, kjv in [
        ("Matthew 2:1", "“Magi from the east”", "“wise men from the east”"),
        ("Matthew 2:9", "“where the Child was”", "“where the young child was”"),
        ("Matthew 2:10", "“they rejoiced with great delight”", "“they rejoiced with exceeding great joy”"),
        ("Matthew 2:12", "“having been warned in a dream”", "“being warned of God in a dream”"),
        ("Isaiah 60:6", "“bearing gold and frankincense”", "“bring gold and incense”"),
        ("Titus 2:13", "“glorious appearance”", "“glorious appearing”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-timeline/wise-men/">The visit of the wise men</a> › What is Epiphany?</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">What is Epiphany in the Bible?</h1>'
          '<p class="lead" style="max-width:none">Epiphany is a feast many Western churches keep on January 6 to remember the Magi, the wise men from the east, coming to worship the child Jesus (Matthew 2:1–12). '
          'The word “Epiphany” is not in English Bibles, and Scripture gives no date for the feast. The event is in the Bible, though, and so is the Greek word behind the name, '
          '<em>epiphaneia</em>, “appearing.” Paul uses it for Christ’s coming: “the appearing of our Savior, Christ Jesus” (2 Timothy 1:10). '
          'In 2027 Epiphany falls on Wednesday, January 6.</p>'
          '<p>Below: the Magi’s visit in Matthew 2, the passage in context, the BSB and KJV wordings readers notice, and answers to common questions. '
          f'You can also <a href="/bsb/matthew/2/">read and listen to Matthew 2</a>; the whole chapter takes about {m2:.0f} minutes in our BSB audio.</p>'
          '<h2>The visit of the Magi: Matthew 2:1–12</h2>'
          '<p>Matthew is the only Gospel that tells this story. The Magi follow a star to Jerusalem, Herod sends them on to Bethlehem, and they find the child and worship him.</p>'
          + nquote("Matthew 2:1-2") +
          '<p>Herod is disturbed (Matthew 2:3). He asks the chief priests and scribes where the Christ was to be born. They answer with the prophecy of Micah 5:2: “out of you will come a ruler” (Matthew 2:6). '
          'Herod sends the Magi on to Bethlehem and asks them to report back “so that I too may go and worship Him” (Matthew 2:8).</p>'
          + nquote("Matthew 2:9-11") + nquote("Matthew 2:12") +
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear Matthew 2 on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule. Here is what it is reading now. It also shows when it next reaches Matthew 2 (the Magi), '
          'Isaiah 60 (“Nations will come to your light”) and Matthew 3 (the baptism).</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Matthew 2 in context</h2>'
          '<p><strong>Who speaks, and to whom?</strong> The Magi speak first, asking in Jerusalem: “Where is the One who has been born King of the Jews?” (Matthew 2:2). '
          'Herod then questions the chief priests and scribes (2:4), meets the Magi in secret to learn “the exact time the star had appeared” (2:7) and sends them to Bethlehem (2:8). '
          'Matthew records no more words from the Magi. They are warned in a dream and go home “by another route” (2:12).</p>'
          '<p><strong>What comes before?</strong> Matthew 1:18–25 tells of Joseph’s dream and the birth: “he gave Him the name Jesus” (Matthew 1:25). '
          'Matthew 2:1 picks up “after Jesus was born in Bethlehem in Judea, during the time of King Herod.” Luke tells the shepherds’ visit, the presentation in the temple and the return to Nazareth (Luke 2:8–39); '
          'Matthew does not mention them. The Bible does not say how the two accounts fit in time.</p>'
          '<p><strong>What comes after?</strong> An angel tells Joseph in a dream to flee to Egypt with the child and his mother (Matthew 2:13–15). Herod, “outwitted by the Magi,” has the boys of Bethlehem two years old and under killed (2:16). '
          'After Herod dies the family settles in Nazareth (2:19–23).</p>'
          '<p><strong>Where it sits on the timeline.</strong> Our Bible timeline places <a href="/bible-timeline/wise-men/">the visit of the wise men</a> in the life of Jesus, within about two years of the birth. '
          'It sits between <a href="/bible-timeline/presentation-at-temple/">Jesus presented at the temple</a> and <a href="/bible-timeline/flight-into-egypt/">the flight into Egypt</a>. The timing is an estimate; Matthew gives no date.</p>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>The BSB keeps the Greek word <em>magoi</em> as “Magi”; the KJV translates it “wise men.” The other differences are small. Each row is quoted from our own BSB and KJV text.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about Epiphany</h2>'
          '<h3>Is Epiphany in the Bible?</h3><p>The feast is not: no verse names Epiphany or January 6, but the event it remembers is Matthew 2:1–12. '
          'The Greek noun <em>epiphaneia</em> does appear, six times in Paul’s letters, for example “the glorious appearance of our great God and Savior Jesus Christ” (Titus 2:13). '
          'The BSB translates it “appearing” or “appearance” (and “majesty” in 2 Thessalonians 2:8, where the KJV has “brightness”). '
          'Source: <a href="https://biblehub.com/greek/2015.htm" rel="noopener">Strong’s Greek 2015, epiphaneia (Bible Hub)</a>, which lists 2 Thessalonians 2:8, 1 Timothy 6:14, 2 Timothy 1:10, 4:1, 4:8 and Titus 2:13.</p>'
          + nquote("Titus 2:13") +
          '<h3>What does the word Epiphany mean?</h3><p>Epiphany means “appearing” or “manifestation,” from the Greek word Paul uses in 2 Timothy 1:10: God’s grace was revealed “through the appearing of our Savior, Christ Jesus.” '
          'Strong’s dictionary defines <em>epiphaneia</em> as “a manifestation, i.e. (specially) the advent of Christ (past or future).” A related verb is in Titus 2:11: “the grace of God has appeared, bringing salvation to everyone.” '
          'Western churches link the name to Matthew 2, where the child is shown to Magi “from the east.”</p>'
          '<h3>When is Epiphany in 2027?</h3><p>Many churches keep Epiphany on Wednesday, January 6, 2027, the twelfth day after Christmas Day, though Matthew 2:1 gives no date. It says only that the Magi came “during the time of King Herod.” '
          'Churches that follow the older Julian calendar keep January 6 on what is January 19 on our calendar. Some churches move the celebration to the nearest Sunday, January 3 in 2027.</p>'
          '<h3>Who were the Magi?</h3><p>Matthew 2:1 calls them “Magi from the east” and says no more about where they came from. '
          'Strong’s dictionary defines <em>magos</em> as “a Magian, i.e. Oriental scientist,” and by implication “a magician.” The same Greek word appears in only one other New Testament passage, '
          'for the sorcerer Bar-Jesus, also called Elymas (Acts 13:6, 8). Matthew does not give their names or their number. '
          'Source: <a href="https://biblehub.com/greek/3097.htm" rel="noopener">Strong’s Greek 3097, magos (Bible Hub)</a>. Read more on <a href="/bible-timeline/wise-men/">the visit of the wise men</a>, which also covers how many came and what the star was.</p>'
          '<h3>Were the wise men kings?</h3><p>Matthew never calls them kings; he calls them Magi (Matthew 2:1). The only king on a throne in the story is Herod, and the Magi call the child “King of the Jews” (Matthew 2:2). '
          'The idea of kings comes from Old Testament verses Christians have long read alongside Matthew 2. One is “Nations will come to your light, and kings to the brightness of your dawn” (Isaiah 60:3). '
          'Another is “may the kings of Sheba and Seba offer gifts” (Psalm 72:10). Matthew does not quote either verse, so the link is an interpretation.</p>'
          + nquote("Isaiah 60:3") + nquote("Isaiah 60:6") +
          '<h3>What do gold, frankincense and myrrh mean?</h3><p>Matthew 2:11 names the three gifts but does not explain them. Isaiah 60:6 pictures people from Sheba “bearing gold and frankincense and proclaiming the praises of the LORD.” '
          'Myrrh comes back at the end of the Gospels. At the crucifixion Jesus is offered “wine mixed with myrrh” (Mark 15:23). For His burial Nicodemus brings “a mixture of myrrh and aloes” (John 19:39). '
          'A traditional reading sees gold for a king, frankincense for worship and myrrh for His death. Matthew 2:11 itself gives the gifts no meaning.</p>'
          '<h3>Why do some churches connect Epiphany with the baptism of Jesus?</h3><p>Because at the baptism a voice from heaven names Jesus: “This is My beloved Son, in whom I am well pleased!” (Matthew 3:17). '
          'Many Eastern churches keep January 6 mainly as the feast of the baptism, which they call Theophany. Other churches remember the baptism on the Sunday after Epiphany. '
          'Some also read John 2:11, the first sign at Cana, where Jesus “revealed His glory.” See <a href="/bible-timeline/baptism-of-jesus/">the baptism of Jesus</a> and <a href="/bible-timeline/wedding-at-cana/">the wedding at Cana</a> on our timeline.</p>'
          + nquote("Matthew 3:16-17") +
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/matthew/2/">Read and listen to Matthew 2</a><a href="/bible-timeline/wise-men/">The visit of the wise men</a>'
          '<a href="/christmas/">The Christmas story</a><a href="/verses/christmas-bible-verses/">Christmas Bible verses</a>'
          '<a href="/bible-prophecies/born-in-bethlehem/">Born in Bethlehem (prophecy)</a><a href="/bible-prophecies/birth-of-jesus/">Prophecies about the birth of Jesus</a>'
          '<a href="/bsb/isaiah/60/">Isaiah 60</a><a href="/stories/the-baptism-of-jesus/">The baptism of Jesus (story)</a>'
          '<a href="/bible-reading-plan/">Bible reading plan</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

# ---------------- Daily page #9: how to listen to the Bible while reading along (Dec 25 2026) ----------------
LISTEN_LIVE = [("Nehemiah", 8), ("Romans", 10), ("Luke", 4)]
def page_listen():
    path = "/how-to-listen-to-the-bible-while-reading-along/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    def book_secs(name):
        b = D["n"].index(name); i = sum(D["c"][:b]); return sum(D["d"][i:i + D["c"][b]])
    def hm(sec):
        m = int(round(sec / 60)); return f"{m // 60} h {m % 60} min"
    tot = sum(D["d"])
    n8 = secs("Nehemiah", 8) / 60
    avg = tot / len(D["d"])
    targets = json.dumps([[D["n"].index(n), c] for n, c in LISTEN_LIVE])
    title = "How to Listen to the Bible While Reading Along | UpVerse"
    desc = ("Open a chapter, press Listen and follow the highlighted verse, free in the BSB or KJV. Steps, listening times "
            "and what Nehemiah 8 shows.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "How to listen to the Bible while reading along", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Audio Bible", "/audio-bible/"), ("How to listen while reading along", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}.ls-steps li{margin:0 0 10px}</style>') + header(active="explore")
    rows = ""
    for ref, bsb, kjv in [
        ("Nehemiah 8:3", "“all the people listened attentively”", "“the ears of all the people were attentive”"),
        ("Nehemiah 8:8", "“explaining it and giving insight”", "“distinctly, and gave the sense”"),
        ("Revelation 1:3", "“the one who reads aloud”", "“he that readeth”"),
        ("1 Timothy 4:13", "“the public reading of Scripture”", "“give attendance to reading”"),
        ("Luke 8:18", "“Pay attention, therefore, to how you listen.”", "“Take heed therefore how ye hear”"),
        ("Romans 10:17", "“hearing by the word of Christ”", "“hearing by the word of God”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    trows = ""
    for label, sec in [("Whole Bible at 1× (1,189 chapters)", tot), ("Whole Bible at 1.25×", tot / 1.25), ("Whole Bible at 1.5×", tot / 1.5),
                       ("Gospel of Mark (16 chapters)", book_secs("Mark")), ("Gospel of John (21 chapters)", book_secs("John"))]:
        trows += f'<tr><td>{label}</td><td>{hm(sec)}</td></tr>'
    trows += f'<tr><td>An average chapter</td><td>about {avg / 60:.0f} min</td></tr>'
    trows += f'<tr><td>Whole Bible in a year, at 1×</td><td>about {tot / 60 / 365:.0f} min a day</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/audio-bible/">Audio Bible</a> › How to listen while reading along</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">How to listen to the Bible while reading along</h1>'
          '<p class="lead" style="max-width:none">To listen to the Bible while reading along, open a chapter with its text and audio on one page, press Listen and follow the highlighted verse. '
          'Every chapter on UpVerse works this way, from Genesis 1:1 to Revelation 22:21, free and with no sign-up. Choose the Berean Standard Bible read by Barry Hays, or the King James Version read by Michael, an AI voice. '
          'Hearing Scripture read aloud is also how the people of Nehemiah 8 received it: Ezra read the Law “from daybreak until noon,” and “all the people listened attentively” (Nehemiah 8:3).</p>'
          '<p>Below: the steps, how long listening takes, the scene in Nehemiah 8 in context, the BSB and KJV wordings about reading and hearing, and answers to common questions. '
          'Try it now with <a href="/bsb/nehemiah/8/">Nehemiah 8 read aloud</a>; the chapter takes about '
          f'{n8:.0f} minutes in our BSB audio.</p>'
          '<h2>Five steps to read along with the audio</h2><ol class="ls-steps">'
          '<li><strong>Open a chapter.</strong> Pick a book in the <a href="/bsb/">Berean Standard Bible</a> or the <a href="/bible/">King James Version</a>. A link at the top of each chapter switches to the other translation.</li>'
          '<li><strong>Press Listen.</strong> The verse being read is highlighted as the audio plays, so you always know where you are on the page.</li>'
          '<li><strong>Set the pace and the size.</strong> Speed offers 0.75×, 1×, 1.25× and 1.5×. A− and A+ change the text size. This browser remembers both.</li>'
          '<li><strong>Jump to a verse.</strong> Tap a verse number to start the audio from that verse, for example to hear a verse again.</li>'
          '<li><strong>Keep going.</strong> Tick “Auto-play next chapter” to move on without stopping. When you come back, the chapter offers to pick up where you stopped, such as “Resume at 2:14 · verse 16.” '
          'That position is saved only in your browser.</li></ol>'
          '<h2>How long it takes to listen</h2>'
          '<p>These times come from the length of every chapter recording in our BSB audio, the same timings The Bible, Live plays from. The KJV audio is slower; see <a href="/how-long-does-it-take-to-read-the-bible/">how long it takes to read the Bible</a> for its times and for silent reading.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>BSB audio, read by Barry Hays</th><th>Time</th></tr></thead><tbody>{trows}</tbody></table></div>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Read along on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone who opens it hears the same verse. Tap “Read this chapter” there to follow the text. '
          'Here is what it is reading now. It also shows when it next reaches Nehemiah 8 (Ezra reads the Law), Romans 10 (“faith comes by hearing”) and Luke 4 (Jesus reads in the synagogue).</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Nehemiah 8 in context: a whole city listens</h2>'
          + nquote("Nehemiah 8:2-3") +
          '<p><strong>Who reads, and to whom?</strong> Ezra the scribe brings out the Book of the Law of Moses (8:1) and stands on “a high wooden platform built for this occasion” (8:4). '
          'He reads to “the assembly of men and women and all who could listen and understand” (8:2). The Levites “instructed the people in the Law as they stood in their places” (8:7).</p>'
          + nquote("Nehemiah 8:8") +
          '<p><strong>When?</strong> “On the first day of the seventh month” (8:2). Just before, the wall of Jerusalem “was completed in fifty-two days” (6:15), and “by the seventh month the Israelites had settled in their towns” (7:73). '
          'Our Bible timeline places <a href="/bible-timeline/nehemiah/">Nehemiah rebuilding the walls</a> in 445 BC, in the era “Exile, Faith and Restoration,” after <a href="/bible-timeline/ezra/">Ezra restores worship</a>.</p>'
          '<p><strong>What comes after?</strong> The people weep “as they heard the words of the Law” (8:9). Nehemiah tells them, “Do not grieve, for the joy of the LORD is your strength” (8:10). '
          'They rejoice “because they understood the words that had been made known to them” (8:12). Reading on, they find the command to live in booths during the feast of the seventh month (8:14). '
          'Then, “day after day, from the first day to the last, Ezra read from the Book of the Law of God” (8:18).</p>'
          '<h2>BSB and KJV: wordings about reading and hearing</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. The biggest difference is Romans 10:17, where the BSB has “the word of Christ” and the KJV “the word of God.”</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about listening to the Bible</h2>'
          '<h3>Does listening to the Bible count as reading it?</h3><p>Scripture blesses both in Revelation 1:3: “Blessed is the one who reads aloud the words of this prophecy, and blessed are those who hear and obey what is written in it” (Revelation 1:3). '
          'In Scripture the text is often read aloud to a gathered people. Moses gave the law to the priests and elders and told them to “read this law in the hearing of all Israel” (Deuteronomy 31:9–11). Paul asked the Colossians to have his letter read in the church of the Laodiceans too (Colossians 1:1–2; 4:16). '
          'Reading itself was often aloud: Philip “heard the man reading Isaiah the prophet” (Acts 8:30).</p>'
          + nquote("Revelation 1:3") +
          '<h3>Why read along instead of only listening?</h3><p>Nehemiah 8:8 shows the goal of public reading: “so that the people could understand what was being read.” Reading along is a practical help toward that goal, because your eyes stay on the words you hear. '
          'Jesus says, “Pay attention, therefore, to how you listen” (Luke 8:18). With the text in front of you, a name or a list is easier to follow, and you can tap a verse number to hear a line again.</p>'
          + nquote("Luke 8:18") +
          f'<h3>How long does it take to listen to the whole Bible?</h3><p>About {hm(tot)} for all 1,189 chapters from Genesis 1:1 to Revelation 22:21 in our BSB audio, at normal speed. '
          f'That is about {tot / 60 / 365:.0f} minutes a day to hear the whole Bible in a year, or {hm(tot / 1.5)} at 1.5× speed. The Bible, Live plays the same recordings end to end in a little over three and a half days.</p>'
          '<h3>Can I speed up the audio Bible?</h3><p>Yes: every chapter, from Genesis 1:1 to Revelation 22:21, has a Speed setting of 0.75×, 1×, 1.25× or 1.5×, and the highlight keeps pace with the voice at any speed. '
          'Slower speeds help with long lists of names, such as the Levites in Nehemiah 8:7.</p>'
          '<h3>Which translation should I listen to?</h3><p>UpVerse has two, compared here on Nehemiah 8:3: the Berean Standard Bible, read by Barry Hays, and the King James Version, read by Michael, an AI voice. You can switch on any chapter. '
          'The BSB uses modern English, as in “all the people listened attentively” (Nehemiah 8:3). The KJV keeps its older wording: “the ears of all the people were attentive.” The table above shows more pairs.</p>'
          '<h3>What does “faith comes by hearing” mean?</h3><p>In Romans 10:17 Paul links faith to hearing the message about Christ that is preached. He writes, “faith comes by hearing, and hearing by the word of Christ.” '
          'Just before, he asks, “how can they believe in the One of whom they have not heard? And how can they hear without someone to preach?” (Romans 10:14). '
          'Read in context, the verse is about the message being proclaimed. Reading and listening both fit it.</p>'
          + nquote("Romans 10:14-17") +
          '<h3>Is there a free audio Bible that highlights the text?</h3><p>Yes: every chapter on UpVerse, for example <a href="/bsb/john/3/">John 3</a> with John 3:16, highlights each verse as it is read, free, with no ads and no account. '
          'For a nonstop reading with no chapter to choose, open <a href="/the-bible-live/">The Bible, Live</a>. More options are on the <a href="/audio-bible/">Audio Bible</a> page and <a href="/free-audio-bible-no-ads/">free audio Bible with no ads</a>.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/nehemiah/8/">Read and listen to Nehemiah 8</a><a href="/bsb/romans/10/">Romans 10</a><a href="/bsb/luke/4/">Luke 4</a>'
          '<a href="/audio-bible/">Audio Bible</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a>'
          '<a href="/bible-reading-plan/">Bible reading plan</a><a href="/how-to-catch-up-on-a-bible-reading-plan/">How to catch up on a reading plan</a>'
          '<a href="/where-to-start-reading-the-bible/">Where to start reading the Bible</a><a href="/how-long-does-it-take-to-read-the-bible/">How long it takes to read the Bible</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

# ---------------- Daily page #10: why was Jesus baptized? (Dec 26 2026) ----------------
BAPTIZED_LIVE = [("Matthew", 3), ("Mark", 1), ("Luke", 3), ("John", 1)]
def page_baptized():
    path = "/why-was-jesus-baptized/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    m3 = secs("Matthew", 3) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in BAPTIZED_LIVE])
    title = "Why Was Jesus Baptized? What Matthew 3:15 Says | UpVerse"
    desc = ("Jesus told John it was “to fulfill all righteousness” (Matthew 3:15). What all four Gospels say about His baptism, "
            "in context. BSB with KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Why was Jesus baptized?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("The baptism of Jesus", "/bible-timeline/baptism-of-jesus/"), ("Why was Jesus baptized?", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}.bz-list li{margin:0 0 10px}</style>') + header(active="explore")
    rows = ""
    for ref, bsb, kjv in [
        ("Matthew 3:14", "“John tried to prevent Him”", "“John forbad him”"),
        ("Matthew 3:15", "“It is fitting for us to fulfill all righteousness in this way.”", "“thus it becometh us to fulfil all righteousness”"),
        ("Mark 1:4", "“for the forgiveness of sins”", "“for the remission of sins”"),
        ("Mark 1:10", "“the heavens breaking open”", "“the heavens opened”"),
        ("Luke 3:22", "“in a bodily form like a dove”", "“in a bodily shape like a dove”"),
        ("John 1:28", "“Bethany beyond the Jordan”", "“Bethabara beyond Jordan”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    grows = ""
    for g, ref, voice, detail in [
        ("Matthew", "3:13–17", "“This is My beloved Son”", "John objects and Jesus answers him (3:14–15)."),
        ("Mark", "1:9–11", "“You are My beloved Son”", "Jesus sees “the heavens breaking open” (1:10)."),
        ("Luke", "3:21–22", "“You are My beloved Son”", "Jesus is praying when heaven opens; the Spirit comes “in a bodily form like a dove” (3:21–22)."),
        ("John", "1:29–34", "Not recorded", "John the Baptist tells what he saw: “I saw the Spirit descending from heaven like a dove and resting on Him” (1:32)."),
    ]:
        grows += f'<tr><td style="white-space:nowrap">{g} {ref}</td><td>{voice}</td><td>{detail}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-timeline/baptism-of-jesus/">The baptism of Jesus</a> › Why was Jesus baptized?</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Why was Jesus baptized?</h1>'
          '<p class="lead" style="max-width:none">Jesus gave the reason Himself when John the Baptist tried to stop Him: “It is fitting for us to fulfill all righteousness in this way” (Matthew 3:15). '
          'The Gospels add three more. John says he came baptizing so “that He might be revealed to Israel” (John 1:31). At the baptism the Spirit came down on Jesus and a voice from heaven said, '
          '“This is My beloved Son, in whom I am well pleased!” (Matthew 3:17). And right after it Luke says Jesus was about thirty “when He began His ministry” (Luke 3:23).</p>'
          '<p>Below: the baptism in Matthew 3, what each Gospel adds, the passage in context, the BSB and KJV wordings readers notice, and answers to common questions. '
          f'You can also <a href="/bsb/matthew/3/">read and listen to Matthew 3</a>; the whole chapter takes about {m3:.0f} minutes in our BSB audio.</p>'
          '<h2>The baptism of Jesus: Matthew 3:13–17</h2>'
          + nquote("Matthew 3:13-17") +
          '<h2>Four reasons the Bible gives</h2><ol class="bz-list">'
          '<li><strong>“To fulfill all righteousness.”</strong> These are Jesus’ own words to John, and they are the only reason Jesus states (Matthew 3:15). Matthew does not explain the phrase further. Then “John permitted Him.”</li>'
          '<li><strong>So He would be revealed to Israel.</strong> John the Baptist says, “the reason I came baptizing with water was that He might be revealed to Israel” (John 1:31). '
          'He was told the sign to look for: “The man on whom you see the Spirit descend and rest is He who will baptize with the Holy Spirit” (John 1:33).</li>'
          '<li><strong>The Spirit came on Him and a voice from heaven named Him.</strong> “He saw the Spirit of God descending like a dove and resting on Him” (Matthew 3:16). '
          'Speaking at the house of Cornelius, Peter says that after “the baptism that John proclaimed,” “God anointed Jesus of Nazareth with the Holy Spirit and with power” (Acts 10:37–38).</li>'
          '<li><strong>It came at the start of His public ministry.</strong> Luke says Jesus “was about thirty years old when He began His ministry” (Luke 3:23), straight after the baptism. '
          'When Peter tells the believers that someone must replace Judas, he counts the time with Jesus “beginning from John’s baptism” (Acts 1:21–22).</li></ol>'
          + nquote("John 1:31-34") +
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear the baptism on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone listening hears the same verse. Here is what it is reading now. '
          'It also shows when it next reaches the four chapters that tell of the baptism: Matthew 3, Mark 1, Luke 3 and John 1.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Matthew 3 in context</h2>'
          '<p><strong>Who speaks, and to whom?</strong> John speaks first, to Jesus: “I need to be baptized by You, and do You come to me?” (Matthew 3:14). '
          'Jesus answers him (3:15). After the baptism “a voice from heaven said, ‘This is My beloved Son, in whom I am well pleased!’” (3:17). '
          'In Mark and Luke the voice speaks to Jesus: “You are My beloved Son; in You I am well pleased” (Mark 1:11; Luke 3:22).</p>'
          '<p><strong>What comes before?</strong> John has been preaching in the wilderness of Judea, “Repent, for the kingdom of heaven is near” (Matthew 3:2). '
          'Crowds come from Jerusalem and Judea, and “confessing their sins, they were baptized by him in the Jordan River” (3:6). '
          'John tells them that One “more powerful than I” is coming, who “will baptize you with the Holy Spirit and with fire” (3:11). Then “Jesus came from Galilee to the Jordan to be baptized by John” (3:13).</p>'
          '<p><strong>What comes after?</strong> “Then Jesus was led by the Spirit into the wilderness to be tempted by the devil” (Matthew 4:1). '
          'Mark says it happened “at once” (Mark 1:12) and that He was there “for forty days” (1:13). The Spirit who came down at the Jordan leads Him there.</p>'
          '<p><strong>Where it sits on the timeline.</strong> Our Bible timeline places <a href="/bible-timeline/baptism-of-jesus/">the baptism of Jesus</a> in the era “The Life of Jesus Christ,” about AD 26–29. '
          'That date is an estimate; the Gospels give none. It comes after <a href="/bible-timeline/john-the-baptist-announced/">John the Baptist prepares the way</a> and before <a href="/bible-timeline/temptation/">the temptation in the wilderness</a>.</p>'
          '<h2>What each Gospel adds</h2>'
          '<p>All four Gospels tell of the Spirit coming down like a dove. Only Matthew records John’s objection and Jesus’ answer. John’s Gospel does not describe the baptism itself; it gives John the Baptist’s testimony about it.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Gospel</th><th>The voice from heaven</th><th>What it adds</th></tr></thead><tbody>{grows}</tbody></table></div>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. The one row where the underlying Greek differs is John 1:28: the BSB reads “Bethany,” the KJV “Bethabara.” Greek manuscripts differ here, and translations follow different ones.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about the baptism of Jesus</h2>'
          '<h3>Why was Jesus baptized if He had no sin?</h3><p>Jesus gave the reason as “to fulfill all righteousness” (Matthew 3:15), and the Bible never says He was baptized for His own sins. John himself objects: “I need to be baptized by You” (Matthew 3:14). '
          'Hebrews says Jesus “was tempted in every way that we are, yet was without sin” (Hebrews 4:15). Paul calls Him the One “who knew no sin” (2 Corinthians 5:21). '
          'Christians explain the baptism in three main ways. He obeyed what God asked of His people. He stood with the sinners He came to save. And the baptism showed Israel who He was. '
          'Those are interpretations; the text gives His words without comment.</p>'
          + nquote("Hebrews 4:15") +
          '<h3>What does “fulfill all righteousness” mean?</h3><p>Matthew 3:15 does not define it, but one common reading is that Jesus means doing what God requires, here by being baptized. '
          'That reading draws on how Matthew uses “righteousness” elsewhere, as in “Blessed are those who hunger and thirst for righteousness” (Matthew 5:6). '
          'On that reading, Jesus is saying the baptism is right for Him and John to do; other readings exist, and Matthew gives no comment. The KJV puts it, “thus it becometh us to fulfil all righteousness.”</p>'
          '<h3>Who baptized Jesus, and where?</h3><p>John the Baptist baptized Jesus in the Jordan River: “Jesus came from Nazareth in Galilee and was baptized by John in the Jordan” (Mark 1:9). '
          'John 1:28 places John’s baptizing at “Bethany beyond the Jordan,” on the east side of the river. See <a href="/people-of-the-bible/john-the-baptist/">John the Baptist</a> and <a href="/places-of-the-bible/jordan-river/">the Jordan River</a>.</p>'
          '<h3>How old was Jesus when He was baptized?</h3><p>About thirty: Luke 3:23 says “Jesus Himself was about thirty years old when He began His ministry,” right after telling of the baptism. '
          'The KJV reads, “Jesus himself began to be about thirty years of age.” Luke’s “about” marks the age as approximate.</p>'
          '<h3>Did the Holy Spirit appear as a real dove?</h3><p>Luke 3:22 says the Spirit “descended on Him in a bodily form like a dove,” so something visible appeared, and all four Gospels describe it as “like” a dove. '
          'Matthew, Mark and John use the words “like a dove.” John the Baptist says, “I saw the Spirit descending from heaven like a dove” (John 1:32).</p>'
          + nquote("Luke 3:21-22") +
          '<h3>Who heard the voice from heaven?</h3><p>Mark 1:11 and Luke 3:22 say the voice spoke to Jesus, “You are My beloved Son,” and the Gospels do not say whether the crowd heard it. In Matthew 3:17 it speaks of Him: “This is My beloved Son.” '
          'Matthew 3:16 says Jesus “saw the Spirit of God descending,” and John the Baptist saw it too (John 1:32–34).</p>'
          '<h3>What happened after Jesus was baptized?</h3><p>The Spirit led Him into the wilderness, where He fasted forty days: “Then Jesus was led by the Spirit into the wilderness to be tempted by the devil” (Matthew 4:1–2). '
          'Luke adds that He went “full of the Holy Spirit” (Luke 4:1). Afterward He “returned to Galilee in the power of the Spirit” (Luke 4:14). In John’s Gospel, John the Baptist calls Him “the Lamb of God” (John 1:29), and the next day two of his disciples hear him say it again and follow Jesus (John 1:35–37).</p>'
          + nquote("Matthew 4:1") +
          '<h3>When do churches remember the baptism of Jesus?</h3><p>The Bible gives no date (Matthew 3:13 says only “at that time”), and many Western churches remember it on the Sunday after Epiphany, January 10 in 2027. '
          'Many Eastern churches remember the baptism on January 6, which they call Theophany (January 19 on the civil calendar in churches that follow the Julian calendar). See <a href="/what-is-epiphany-in-the-bible/">what is Epiphany in the Bible?</a></p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/matthew/3/">Read and listen to Matthew 3</a><a href="/bsb/mark/1/">Mark 1</a><a href="/bsb/luke/3/">Luke 3</a><a href="/bsb/john/1/">John 1</a>'
          '<a href="/stories/the-baptism-of-jesus/">The baptism of Jesus (story)</a><a href="/bible-timeline/baptism-of-jesus/">The baptism of Jesus (timeline)</a>'
          '<a href="/verses/bible-verses-about-baptism/">Bible verses about baptism</a><a href="/people-of-the-bible/john-the-baptist/">John the Baptist</a>'
          '<a href="/bible-timeline/temptation/">The temptation in the wilderness</a><a href="/what-is-epiphany-in-the-bible/">What is Epiphany?</a>'
          '<a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

TEMPTED_LIVE = [("Matthew", 4), ("Mark", 1), ("Luke", 4), ("Deuteronomy", 8)]
def page_tempted():
    path = "/why-was-jesus-tempted/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    m4 = secs("Matthew", 4) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in TEMPTED_LIVE])
    title = "Why Was Jesus Tempted? The Three Temptations | UpVerse"
    desc = ("Jesus was “led by the Spirit into the wilderness to be tempted” (Matthew 4:1). The three temptations and the verses He quoted, "
            "in context. BSB with KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Why was Jesus tempted?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("The temptation in the wilderness", "/bible-timeline/temptation/"), ("Why was Jesus tempted?", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}.bz-list li{margin:0 0 10px}</style>') + header(active="explore")
    trows = ""
    for n, test, ref, answer, src in [
        ("1", "“Tell these stones to become bread.”", "Matthew 4:3–4", "“Man shall not live on bread alone, but on every word that comes from the mouth of God.”",
         "Deuteronomy 8:3: Moses reminds Israel that God fed them with manna in the wilderness."),
        ("2", "“Throw Yourself down” from the pinnacle of the temple, quoting Psalm 91:11–12.", "Matthew 4:5–7", "“Do not put the Lord your God to the test.”",
         "Deuteronomy 6:16: “as you tested Him at Massah,” where Israel asked, “Is the LORD among us or not?” (Exodus 17:7)."),
        ("3", "“All this I will give You … if You will fall down and worship me.”", "Matthew 4:8–10", "“Worship the Lord your God and serve Him only.”",
         "Deuteronomy 6:13: “Fear the LORD your God, serve Him only.”"),
    ]:
        trows += f'<tr><td>{n}</td><td>{test} <span class="muted">({ref})</span></td><td>{answer}</td><td>{src}</td></tr>'
    rows = ""
    for ref, bsb, kjv in [
        ("Matthew 4:7", "“Do not put the Lord your God to the test.”", "“Thou shalt not tempt the Lord thy God.”"),
        ("Matthew 4:10", "“Away from Me, Satan!”", "“Get thee hence, Satan”"),
        ("Luke 4:4", "“Man shall not live on bread alone.”", "“That man shall not live by bread alone, but by every word of God.”"),
        ("Luke 4:8", "“But Jesus answered, ‘It is written: …’”", "“Get thee behind me, Satan: for it is written …”"),
        ("Luke 4:13", "“he left Him until an opportune time”", "“he departed from him for a season”"),
        ("Hebrews 4:15", "“tempted in every way that we are, yet was without sin”", "“in all points tempted like as we are, yet without sin”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-timeline/temptation/">The temptation in the wilderness</a> › Why was Jesus tempted?</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Why was Jesus tempted?</h1>'
          '<p class="lead" style="max-width:none">Matthew says it plainly: “Jesus was led by the Spirit into the wilderness to be tempted by the devil” (Matthew 4:1). '
          'The Spirit who had just come down on Him at His baptism led Him there. The New Testament gives the result too. Jesus “was tempted in every way that we are, yet was without sin” (Hebrews 4:15). '
          'And “because He Himself suffered when He was tempted, He is able to help those who are being tempted” (Hebrews 2:18).</p>'
          '<p>Below: the three temptations and Jesus’ answers, the passage in context, the Gospel accounts compared, BSB and KJV wordings, and common questions. '
          f'You can also <a href="/bsb/matthew/4/">read and listen to Matthew 4</a>; the whole chapter takes about {m4:.0f} minutes in our BSB audio.</p>'
          '<h2>The temptation of Jesus: Matthew 4:1–11</h2>'
          + nquote("Matthew 4:1-11") +
          '<h2>The three temptations and how Jesus answered</h2>'
          '<p>Each time, Jesus answers with “It is written” (“It is also written” in 4:7) and a verse from Deuteronomy 6–8. In those chapters Moses is speaking to Israel about their forty years in the wilderness.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>#</th><th>The devil’s offer</th><th>Jesus’ answer</th><th>Where it comes from</th></tr></thead><tbody>{trows}</tbody></table></div>'
          '<p>In the second temptation the devil quotes Scripture too: Psalm 91:11–12, “He will command His angels concerning you.” Jesus answers that verse with another one.</p>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear the temptation on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone listening hears the same verse. Here is what it is reading now. '
          'It also shows when it next reaches Matthew 4, Mark 1 and Luke 4, and Deuteronomy 8, where Jesus’ first answer comes from.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Matthew 4 in context</h2>'
          '<p><strong>What comes before?</strong> Jesus has just been baptized by John in the Jordan. The Spirit came down on Him, and a voice from heaven said, “This is My beloved Son, in whom I am well pleased!” (Matthew 3:17). '
          'The next verse begins with “Then” (Matthew 4:1). Luke says Jesus went “full of the Holy Spirit” and “returned from the Jordan” (Luke 4:1). See <a href="/why-was-jesus-baptized/">why Jesus was baptized</a>.</p>'
          '<p><strong>Who speaks, and to whom?</strong> Only two speak: “the tempter” (Matthew 4:3), whom Jesus calls “Satan” (4:10), and Jesus. Twice the devil begins, “If You are the Son of God” (4:3, 4:6), the title the voice from heaven had just used. '
          'Jesus never answers with His own words alone. Each reply quotes Scripture with “It is written” (4:4, 4:10) or “It is also written” (4:7).</p>'
          '<p><strong>What comes after?</strong> “Then the devil left Him, and angels came and ministered to Him” (Matthew 4:11). Luke adds that the devil “left Him until an opportune time” (Luke 4:13). '
          'Jesus then “returned to Galilee in the power of the Spirit” (Luke 4:14). “From that time on Jesus began to preach, ‘Repent, for the kingdom of heaven is near’” (Matthew 4:17).</p>'
          '<p><strong>Where it sits on the timeline.</strong> Our Bible timeline places <a href="/bible-timeline/temptation/">the temptation in the wilderness</a> in the era “The Life of Jesus Christ,” about AD 27–29. '
          'That date is an estimate; the Gospels give none. It comes after <a href="/bible-timeline/baptism-of-jesus/">the baptism of Jesus</a> and before <a href="/bible-timeline/calling-the-disciples/">Jesus calls His disciples</a>.</p>'
          '<h2>What Matthew, Mark and Luke each tell</h2>'
          '<p>John’s Gospel does not tell of the temptation. Matthew and Luke give the same three temptations in a different order. Mark gives two verses.</p>'
          '<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Gospel</th><th>Order of the temptations</th><th>What it adds</th></tr></thead><tbody>'
          '<tr><td style="white-space:nowrap">Matthew 4:1–11</td><td>Bread, the temple, the mountain</td><td>The devil comes after the forty days of fasting (4:2–3); Jesus says “Away from Me, Satan!” (4:10); angels minister to Him (4:11).</td></tr>'
          '<tr><td style="white-space:nowrap">Mark 1:12–13</td><td>Not listed</td><td>“At once the Spirit drove Jesus into the wilderness”; “He was with the wild animals, and the angels ministered to Him.”</td></tr>'
          '<tr><td style="white-space:nowrap">Luke 4:1–13</td><td>Bread, the kingdoms, the temple</td><td>He was tempted “for forty days” (4:2); the devil says the kingdoms’ authority “has been relinquished to me” (4:6); he leaves “until an opportune time” (4:13).</td></tr>'
          '</tbody></table></div>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. In Luke 4:4 and 4:8 the KJV has words the BSB does not: “but by every word of God” and “Get thee behind me, Satan.” '
          'Greek manuscripts differ in these two verses, and the two translations follow different ones. The same words of Jesus, “Get behind Me, Satan!”, are in both translations at Matthew 16:23, spoken to Peter.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about the temptation of Jesus</h2>'
          '<h3>Why did the Spirit lead Jesus into the wilderness to be tempted?</h3><p>Matthew 4:1 says the Spirit led Him there “to be tempted by the devil,” but no Gospel explains why. The New Testament letters give two results. '
          'Jesus can sympathize with our weaknesses because He “was tempted in every way that we are” (Hebrews 4:15). And He “is able to help those who are being tempted” (Hebrews 2:18). '
          'Many Christians also see a link with Israel. Israel was tested in the wilderness for forty years (Deuteronomy 8:2), and Jesus answers from the chapters about those years. That link is an interpretation; the Gospels do not state it.</p>'
          + nquote("Hebrews 2:18") +
          '<h3>What were the three temptations of Jesus?</h3><p>In Matthew 4:3–10 the devil tells Jesus to turn stones into bread and to throw Himself down from the pinnacle of the temple. Then he offers “all the kingdoms of the world and their glory” if Jesus will fall down and worship him. '
          'Jesus refuses each one with a verse from Deuteronomy: 8:3, 6:16 and 6:13.</p>'
          '<h3>How long was Jesus in the wilderness?</h3><p>Forty days: Matthew 4:2 says He fasted “forty days and forty nights,” and Mark 1:13 and Luke 4:2 also say forty days. '
          'Luke says He “ate nothing during those days” and was tempted through them (Luke 4:2). Matthew tells of the tempter coming at the end, when Jesus was hungry (Matthew 4:2–3).</p>'
          '<h3>Was Jesus really tempted if He never sinned?</h3><p>Yes: Hebrews 4:15 says He “was tempted in every way that we are, yet was without sin,” and Hebrews 2:18 says “He Himself suffered when He was tempted.” '
          'James 1:13 adds that “God cannot be tempted by evil.” Christians have long discussed how those verses fit together and whether Jesus could have sinned. The texts state that He was tempted and did not sin.</p>'
          + nquote("Hebrews 4:15") +
          '<h3>Where did the temptation happen?</h3><p>Matthew names three places: “the wilderness” (Matthew 4:1), “the pinnacle of the temple” in “the holy city” (4:5), and “a very high mountain” (4:8). '
          'Luke names the city as Jerusalem (Luke 4:9) and says Jesus came “from the Jordan” (4:1). No Gospel names the wilderness or the mountain. See <a href="/places-of-the-bible/jerusalem/">Jerusalem</a>.</p>'
          '<h3>Why is the order different in Matthew and Luke?</h3><p>Neither Gospel explains it: Matthew 4:5–8 has the temple second and the mountain third, and Luke 4:5–12 has the kingdoms second and the temple last. '
          'Matthew’s account ends with Jesus sending Satan away (4:10). Luke’s ends at the temple in Jerusalem (4:9–12), the city where his Gospel ends. Why each writer chose his order is not stated, so any reason is a reading of the text.</p>'
          '<h3>Is Lent forty days because of the temptation?</h3><p>Many churches connect Lent’s forty days with Jesus’ forty days of fasting in Matthew 4:2, but the Bible does not mention Lent. '
          'The forty-day season is a church tradition. In 2027 it begins on Ash Wednesday, February 10. See <a href="/is-ash-wednesday-in-the-bible/">is Ash Wednesday in the Bible?</a> and our <a href="/lent-reading-plan/">Lent reading plan</a>.</p>'
          '<h3>What can we learn from how Jesus answered?</h3><p>Jesus answered every temptation with Scripture, quoting Deuteronomy each time (Matthew 4:4, 4:7, 4:10). The Bible also gives a promise and a prayer for people who are tempted. '
          'The promise: “God is faithful; He will not let you be tempted beyond what you can bear” (1 Corinthians 10:13). And Jesus taught His disciples to pray, “lead us not into temptation, but deliver us from the evil one” (Matthew 6:13). '
          'For more, see <a href="/verses/bible-verses-about-temptation/">Bible verses about temptation</a>.</p>'
          + nquote("1 Corinthians 10:13") +
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/matthew/4/">Read and listen to Matthew 4</a><a href="/bsb/mark/1/">Mark 1</a><a href="/bsb/luke/4/">Luke 4</a><a href="/bsb/deuteronomy/8/">Deuteronomy 8</a>'
          '<a href="/bible-timeline/temptation/">The temptation in the wilderness (timeline)</a><a href="/why-was-jesus-baptized/">Why was Jesus baptized?</a>'
          '<a href="/verses/bible-verses-about-temptation/">Bible verses about temptation</a><a href="/verses/bible-verses-about-fasting/">Bible verses about fasting</a>'
          '<a href="/is-ash-wednesday-in-the-bible/">Is Ash Wednesday in the Bible?</a><a href="/lent-reading-plan/">Lent reading plan</a>'
          '<a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

# ---------------- Daily page #12: Why did Herod kill the babies? (Dec 28, 2026) ----------------
HEROD_LIVE = [("Matthew", 2), ("Jeremiah", 31), ("Hosea", 11)]
def page_herod():
    path = "/why-did-herod-kill-the-babies/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    m2 = secs("Matthew", 2) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in HEROD_LIVE])
    title = "Why Did Herod Kill the Babies in Bethlehem? | UpVerse"
    desc = ("Herod “put to death all the boys in Bethlehem” after the Magi outwitted him (Matthew 2:16). Why he did it, how Jesus escaped. BSB with KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Why did Herod kill the babies in Bethlehem?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("The flight into Egypt", "/bible-timeline/flight-into-egypt/"), ("Why did Herod kill the babies?", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}</style>') + header(active="explore")
    trows = ""
    for ref, what in [
        ("Matthew 2:2–3", "The Magi arrive in Jerusalem asking for “the One who has been born King of the Jews.” Herod “was disturbed, and all Jerusalem with him.”"),
        ("Matthew 2:4–6", "Herod asks the chief priests and scribes where the Christ was to be born. They answer “In Bethlehem in Judea” and quote Micah 5:2."),
        ("Matthew 2:7–8", "Herod calls the Magi “secretly,” learns “the exact time the star had appeared,” and tells them to report back “so that I too may go and worship Him.”"),
        ("Matthew 2:12", "The Magi are “warned in a dream not to return to Herod” and go home “by another route.”"),
        ("Matthew 2:13–15", "An angel tells Joseph in a dream to flee to Egypt, “for Herod is going to search for the Child to kill Him.” Joseph leaves by night."),
        ("Matthew 2:16", "Herod sees he “had been outwitted by the Magi” and orders the death of “all the boys in Bethlehem and its vicinity who were two years old and under.”"),
        ("Matthew 2:19–23", "After Herod dies, Joseph brings the family back. He avoids Judea, where Herod’s son Archelaus reigns, and settles in Nazareth."),
    ]:
        trows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{what}</td></tr>'
    rows = ""
    for ref, bsb, kjv in [
        ("Matthew 2:1", "“Magi from the east”", "“wise men from the east”"),
        ("Matthew 2:13", "“Herod is going to search for the Child to kill Him”", "“Herod will seek the young child to destroy him”"),
        ("Matthew 2:16", "“he had been outwitted by the Magi”", "“he was mocked of the wise men”"),
        ("Matthew 2:16", "“all the boys in Bethlehem and its vicinity”", "“all the children that were in Bethlehem, and in all the coasts thereof”"),
        ("Matthew 2:18", "“refusing to be comforted, because they are no more”", "“would not be comforted, because they are not”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-timeline/flight-into-egypt/">The flight into Egypt</a> › Why did Herod kill the babies?</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Why did Herod kill the babies in Bethlehem?</h1>'
          '<p class="lead" style="max-width:none">Matthew gives the reason in one verse: “When Herod saw that he had been outwitted by the Magi, he was filled with rage” (Matthew 2:16). '
          'He had learned from the Magi that a child had been “born King of the Jews” (Matthew 2:2), and he meant to kill that child (Matthew 2:13). '
          'When the Magi did not come back to tell him where the child was, he “put to death all the boys in Bethlehem and its vicinity who were two years old and under.” '
          'Jesus was not among them. An angel had already sent Joseph to Egypt with the child and His mother.</p>'
          '<p>Below: the events in order, the passage in context and on the timeline, the BSB and KJV wordings, and the questions people ask. '
          f'You can also <a href="/bsb/matthew/2/">read and listen to Matthew 2</a>; the whole chapter takes about {m2:.0f} minutes in our BSB audio.</p>'
          '<h2>Herod and the children of Bethlehem: Matthew 2:13–18</h2>'
          + nquote("Matthew 2:13-18") +
          '<h2>What happened, step by step</h2>'
          '<p>Matthew tells the whole story in one chapter. Each row is a short summary with the words quoted from the BSB.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verses</th><th>What happens</th></tr></thead><tbody>{trows}</tbody></table></div>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear Matthew 2 on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone listening hears the same verse. Here is what it is reading now. '
          'It also shows when it next reaches Matthew 2, Jeremiah 31, where “Rachel weeping for her children” comes from, and Hosea 11, the source of “Out of Egypt I called My son.”</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Matthew 2 in context</h2>'
          '<p><strong>What comes before?</strong> Jesus has been born in Bethlehem “during the time of King Herod” (Matthew 2:1). Magi from the east have seen His star (2:2), found the Child in a house with His mother Mary and worshiped Him (2:11). '
          'Herod had told them he wanted to worship the Child too (2:8), but verse 13 shows what he really meant to do. See <a href="/bible-timeline/wise-men/">the visit of the wise men</a> and <a href="/what-is-epiphany-in-the-bible/">what Epiphany is</a>.</p>'
          '<p><strong>Who speaks, and to whom?</strong> The Magi ask where the new King is (2:2), the chief priests and scribes answer Herod (2:5–6), and Herod speaks to the Magi (2:8). An angel of the Lord speaks to Joseph in dreams twice, saying “Get up!” in 2:13 and 2:20, and a third dream warns him in 2:22. '
          'In Matthew 2 Joseph never says a word. Each time he simply “got up” and went (2:14, 2:21). Matthew himself adds the Scripture notes: “This fulfilled what the Lord had spoken through the prophet” (2:15) and “what was spoken through the prophet Jeremiah was fulfilled” (2:17).</p>'
          '<p><strong>What comes after?</strong> “After Herod died, an angel of the Lord appeared in a dream to Joseph in Egypt” (Matthew 2:19). Joseph heard that Archelaus was reigning in Judea “in place of his father Herod,” so he settled in Nazareth in Galilee (2:22–23). '
          'Luke does not tell of Egypt or of Herod’s order. He says that after the presentation at the temple the family “returned to Galilee, to their own town of Nazareth” (Luke 2:39).</p>'
          '<p><strong>Where it sits on the timeline.</strong> Our Bible timeline places <a href="/bible-timeline/flight-into-egypt/">the flight into Egypt</a> in the era “The Life of Jesus Christ,” about 5–4 BC. That date is an estimate. '
          'It comes after <a href="/bible-timeline/wise-men/">the visit of the wise men</a> and before <a href="/bible-timeline/jesus-at-twelve/">Jesus at twelve in the Temple</a>. '
          'Herod died in 4 BC according to most historians (see <a href="/bible-timeline/roman-rule-and-herod/">Roman rule and Herod the Great</a>). To see the whole story in order, open the <a href="/story-of-eternity/">Story of Eternity timeline</a>.</p>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. The BSB says “boys” where the KJV says “children.” Matthew’s Greek uses a masculine plural here (<em>tous paidas</em>), so many modern translations read “boys.” '
          'In the KJV, “coasts” means the borders or the district around a town, not a seashore. “Mocked” in the KJV means Herod had been tricked, which the BSB puts as “outwitted.”</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about Herod and the children</h2>'
          '<h3>Why did Herod kill the babies?</h3><p>Matthew 2:16 says Herod acted because “he had been outwitted by the Magi” and “was filled with rage.” '
          'The Magi had come looking for “the One who has been born King of the Jews” (2:2), and Herod “was disturbed” (2:3). The angel tells Joseph plainly what Herod wanted: “Herod is going to search for the Child to kill Him” (2:13). '
          'The text implies that once the Magi went home another way, Herod no longer knew which child it was, so he ordered the death of every boy of that age in the area.</p>'
          '<h3>How many children did Herod kill?</h3><p>Matthew 2:16 gives no number. It says only “all the boys in Bethlehem and its vicinity who were two years old and under.” '
          'Bethlehem was a small town: Micah calls it “small among the clans of Judah” (Micah 5:2). Any number you may read is an estimate or a later tradition, not something the Bible states.</p>'
          + nquote("Micah 5:2") +
          '<h3>Why did Herod kill boys two years old and under?</h3><p>Matthew 2:16 says the age was “according to the time he had learned from the Magi.” '
          'Herod had asked them “the exact time the star had appeared” (2:7). The text does not say how long ago that was. It only shows that Herod set the age limit from their answer. '
          'Many readers connect this with the Magi finding Jesus in “the house” (2:11), some time after the birth.</p>'
          '<h3>How did Jesus escape Herod?</h3><p>Matthew 2:13–14 says an angel of the Lord warned Joseph in a dream, and Joseph “took the Child and His mother by night, and withdrew to Egypt.” '
          'They stayed there “until the death of Herod” (2:15). Matthew sees Hosea 11:1 fulfilled here: “Out of Egypt I called My Son” (2:15). See <a href="/bible-prophecies/out-of-egypt/">Out of Egypt I called My Son</a> and <a href="/places-of-the-bible/egypt/">Egypt in the Bible</a>.</p>'
          '<h3>What does “Rachel weeping for her children” mean?</h3><p>Matthew 2:17–18 applies Jeremiah 31:15 to Bethlehem: “A voice is heard in Ramah, weeping and great mourning, Rachel weeping for her children” (Matthew 2:18). '
          'Rachel was Jacob’s wife, and she “was buried on the way to Ephrath (that is, Bethlehem)” (Genesis 35:19). In Jeremiah the verse mourns Israel’s children taken into exile. At Ramah, Jeremiah was found in chains among the captives being taken to Babylon (Jeremiah 40:1). '
          'Matthew hears the same mother weeping again at Bethlehem. The next verses in Jeremiah add hope: “your children will return to their own land” (Jeremiah 31:17).</p>'
          + nquote("Jeremiah 31:15") +
          '<h3>Is the killing of the children recorded outside the Bible?</h3><p>Not in any record from the time: Matthew 2:16 is the only first-century account of it, and no other Gospel tells it. '
          'The Jewish historian Josephus wrote at length about Herod’s reign in his <em>Antiquities of the Jews</em> but does not mention it. Later writers mention it, but all of them wrote long after Matthew. Historians weigh that silence differently. '
          'Matthew places it in a small town, near the end of the reign of a king whom Josephus shows putting even his own wife and sons to death. For this event the Bible’s account rests on Matthew alone.</p>'
          '<h3>What is the Feast of the Holy Innocents?</h3><p>It is a church tradition remembering the children of Matthew 2:16, not a day named in the Bible. '
          'Many Western churches keep it on December 28 and many Eastern churches on December 29. The name “Holy Innocents” comes from that tradition; Matthew does not use it.</p>'
          '<h3>What happened to Herod?</h3><p>He died while Jesus was in Egypt: Matthew 2:19 says, “After Herod died, an angel of the Lord appeared in a dream to Joseph in Egypt,” and told him “those seeking the Child’s life are now dead” (2:20). '
          'Herod’s son Archelaus then reigned in Judea (2:22). Most historians date Herod’s death to 4 BC, so Jesus was born a little before that.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/matthew/2/">Read and listen to Matthew 2</a><a href="/bsb/jeremiah/31/">Jeremiah 31</a><a href="/bsb/hosea/11/">Hosea 11</a>'
          '<a href="/bible-timeline/flight-into-egypt/">The flight into Egypt (timeline)</a><a href="/bible-timeline/wise-men/">The visit of the wise men</a>'
          '<a href="/places-of-the-bible/bethlehem/">Bethlehem</a><a href="/places-of-the-bible/nazareth/">Nazareth</a>'
          '<a href="/stories/the-birth-of-jesus/">The birth of Jesus</a><a href="/what-is-epiphany-in-the-bible/">What is Epiphany?</a>'
          '<a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

TEMPLE12_LIVE = [("Luke", 2), ("Luke", 3), ("Deuteronomy", 16)]
def page_temple12():
    path = "/jesus-in-the-temple-at-12/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    l2 = secs("Luke", 2) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in TEMPLE12_LIVE])
    title = "Jesus in the Temple at 12: Why Did He Stay Behind? | UpVerse"
    desc = ("At twelve, Jesus stayed in the temple after Passover: “I had to be in My Father’s house” (Luke 2:49). Why He stayed and how He was found. BSB with KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "Jesus in the temple at twelve: why did He stay behind?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Jesus at twelve in the Temple", "/bible-timeline/jesus-at-twelve/"), ("Why did Jesus stay behind?", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}</style>') + header(active="explore")
    trows = ""
    for ref, what in [
        ("Luke 2:41–42", "“Every year His parents went to Jerusalem for the Feast of the Passover.” When Jesus was twelve, they went up “according to the custom of the Feast.”"),
        ("Luke 2:43", "When the days of the Feast were over, “the boy Jesus remained behind in Jerusalem, but His parents were unaware He had stayed.”"),
        ("Luke 2:44", "“Assuming He was in their company,” they traveled a day, then looked for Him “among their relatives and friends.”"),
        ("Luke 2:45–46", "They went back to Jerusalem. “After three days” they found Him in the temple courts, “sitting among the teachers, listening to them and asking them questions.”"),
        ("Luke 2:47–48", "All who heard Him “were astounded at His understanding and His answers.” His mother asked, “Child, why have You done this to us?”"),
        ("Luke 2:49–50", "Jesus answered, “Did you not know that I had to be in My Father’s house?” His parents “did not understand the statement He was making to them.”"),
        ("Luke 2:51–52", "He went down to Nazareth “and was obedient to them.” Mary “treasured up all these things in her heart,” and Jesus “grew in wisdom and stature.”"),
    ]:
        trows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{what}</td></tr>'
    rows = ""
    for ref, bsb, kjv in [
        ("Luke 2:43", "“the boy Jesus remained behind”", "“the child Jesus tarried behind”"),
        ("Luke 2:46", "“sitting among the teachers”", "“sitting in the midst of the doctors”"),
        ("Luke 2:48", "“Child, why have You done this to us?”", "“Son, why hast thou thus dealt with us?”"),
        ("Luke 2:48", "“Your father and I have been anxiously searching for You”", "“thy father and I have sought thee sorrowing”"),
        ("Luke 2:49", "“I had to be in My Father’s house”", "“I must be about my Father’s business”"),
        ("Luke 2:51", "“was obedient to them”", "“was subject unto them”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-timeline/jesus-at-twelve/">Jesus at twelve in the Temple</a> › Why did Jesus stay behind?</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Jesus in the temple at twelve: why did He stay behind?</h1>'
          '<p class="lead" style="max-width:none">Jesus gives the reason Himself: “Did you not know that I had to be in My Father’s house?” (Luke 2:49). '
          'He was twelve, and His family had gone up to Jerusalem for the Passover, as they did every year (Luke 2:41–42). '
          'When they left for home, He stayed behind without their knowing. After three days they found Him in the temple courts, listening to the teachers and asking them questions (Luke 2:46). '
          'Then He went home to Nazareth and “was obedient to them” (Luke 2:51).</p>'
          '<p>Below: the passage, the events in order, the story in context and on the timeline, the BSB and KJV wordings, and the questions people ask. '
          f'You can also <a href="/bsb/luke/2/">read and listen to Luke 2</a>; the whole chapter takes about {l2:.0f} minutes in our BSB audio.</p>'
          '<h2>The boy Jesus at the temple: Luke 2:41–52</h2>'
          + nquote("Luke 2:41-52") +
          '<h2>What happened, step by step</h2>'
          '<p>Luke tells the story in twelve verses. Each row is a short summary with the words quoted from the BSB.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verses</th><th>What happens</th></tr></thead><tbody>{trows}</tbody></table></div>'
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear Luke 2 on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone listening hears the same verse. Here is what it is reading now. '
          'It also shows when it next reaches Luke 2, Luke 3, where Jesus begins His ministry at about thirty, and Deuteronomy 16, the law of the three yearly pilgrim feasts.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>Luke 2:41–52 in context</h2>'
          '<p><strong>What comes before?</strong> When the time of purification was complete, Jesus’ parents brought Him to Jerusalem “to present Him to the Lord” (Luke 2:22), where Simeon and Anna spoke about Him. '
          'Then “they returned to Galilee, to their own town of Nazareth” (Luke 2:39). Luke sums up the years that follow in one verse: “the Child grew and became strong. He was filled with wisdom, and the grace of God was upon Him” (Luke 2:40). '
          'The story of the temple ends with a similar summary in Luke 2:52. See <a href="/bible-timeline/presentation-at-temple/">Jesus presented at the Temple</a>.</p>'
          '<p><strong>Who speaks, and to whom?</strong> Only two people speak in the whole passage. Mary speaks to Jesus: “Your father and I have been anxiously searching for You” (2:48). '
          'Jesus answers both parents: “Why were you looking for Me?” (2:49). These are the first words of Jesus that Luke records. Joseph says nothing, and Luke does not quote the teachers. '
          'Mary says “your father,” meaning Joseph, and Jesus answers with “My Father’s house.” Many readers take this as Jesus naming God as His Father. Years later, in John 2:16, He calls the temple “My Father’s house” again.</p>'
          '<p><strong>What comes after?</strong> Luke goes straight from this scene to the adult ministry. “In the fifteenth year of the reign of Tiberius Caesar … the word of God came to John son of Zechariah in the wilderness” (Luke 3:1–2). '
          'After His baptism, “Jesus Himself was about thirty years old when He began His ministry” (Luke 3:23). See <a href="/why-was-jesus-baptized/">why Jesus was baptized</a>.</p>'
          '<p><strong>Where it sits on the timeline.</strong> Our Bible timeline places <a href="/bible-timeline/jesus-at-twelve/">Jesus at twelve in the Temple</a> in the era “The Life of Jesus Christ,” about AD 8. That date is an estimate, since Luke gives the age but not the year. '
          'It comes after <a href="/bible-timeline/flight-into-egypt/">the flight into Egypt</a> and before <a href="/bible-timeline/john-prepares-the-way/">John the Baptist prepares the way</a>. To see the whole story in order, open the <a href="/story-of-eternity/">Story of Eternity timeline</a>.</p>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. The best-known difference is in verse 49. The BSB reads “in My Father’s house” and the KJV “about my Father’s business.” '
          'Luke’s Greek is short and open (<em>en tois tou patros mou</em>, literally “in the things of My Father”), so both readings are possible. The BSB follows the setting, since Jesus is in the temple. '
          'In the KJV, “doctors” means teachers, not physicians, and “tarried” means stayed.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about Jesus in the temple</h2>'
          '<h3>Why did Jesus stay behind in the temple?</h3><p>Luke 2:49 gives His own answer: “Did you not know that I had to be in My Father’s house?” '
          'Luke does not say He stayed to defy His parents. In the BSB wording, His answer is that the temple, His Father’s house, was where He had to be. His parents “did not understand the statement He was making to them” (2:50). '
          'He then went home with them “and was obedient to them” (2:51).</p>'
          '<h3>How old was Jesus when He was found in the temple?</h3><p>He was twelve: Luke 2:42 says, “when He was twelve years old, they went up according to the custom of the Feast.” '
          'Luke does not explain why he gives the age. A later Jewish custom, the bar mitzvah, marks a boy taking on the commandments at thirteen. A saying in the Mishnah (tractate Avot, chapter 5), written down about AD 200, also names thirteen. Luke does not mention any ceremony.</p>'
          '<h3>How did Mary and Joseph lose Jesus?</h3><p>Luke 2:44 says they were “assuming He was in their company” and traveled a whole day before they missed Him. '
          'They then searched “among their relatives and friends,” which shows they were traveling home in a larger group. Nazareth is roughly 65 miles (105 km) from Jerusalem in a straight line, and farther by road, so the trip took several days on foot. '
          'The Law called the men of Israel to appear “in the place He will choose” for three feasts each year:</p>'
          + nquote("Deuteronomy 16:16") +
          '<h3>Why did it take three days to find Jesus?</h3><p>Luke 2:46 says only, “after three days they found Him in the temple courts.” '
          'Luke does not say how the days were counted. One common reading is a day’s journey out (2:44), a day back (2:45), and a day of searching in the city. Where He spent the nights, the text does not say.</p>'
          '<h3>What does “My Father’s business” mean?</h3><p>In Luke 2:49 the KJV has Jesus say He “must be about my Father’s business,” meaning the things of God, His Father. The BSB reads, “Did you not know that I had to be in My Father’s house?” '
          'The Greek can mean either the place of His Father or the things of His Father. Either way, most readers take Jesus to mean God as His Father, and His parents “did not understand the statement” (Luke 2:50). '
          'Mary did not forget it: she “treasured up all these things in her heart” (2:51), as she had after the shepherds came (Luke 2:19).</p>'
          '<h3>What did Jesus do between age 12 and 30?</h3><p>The Bible says very little: “Jesus grew in wisdom and stature, and in favor with God and man” (Luke 2:52), living in Nazareth and obedient to His parents (2:51). '
          'In Mark 6:3 the people of His hometown call Him “the carpenter, the son of Mary.” Matthew 13:55 has “the carpenter’s son.” Luke 3:23 says He was “about thirty years old when He began His ministry.” '
          'Nothing else about those years is recorded in Scripture.</p>'
          '<h3>Is this the only story of Jesus as a child in the Bible?</h3><p>Luke 2:41–52 is the only story the Bible tells from Jesus’ boyhood, after the infancy accounts of Luke 2:22–39 and Matthew 2. It is the only event recorded between the return to Nazareth (Luke 2:39, Matthew 2:23) and the ministry of John the Baptist (Luke 3). '
          'Stories of Jesus’ boyhood in later writings outside the Bible are not part of Scripture. Luke frames this one with two short summaries of His growth, Luke 2:40 and 2:52.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/luke/2/">Read and listen to Luke 2</a><a href="/bsb/luke/3/">Luke 3</a><a href="/bsb/deuteronomy/16/">Deuteronomy 16</a>'
          '<a href="/bible-timeline/jesus-at-twelve/">Jesus at twelve (timeline)</a><a href="/bible-timeline/presentation-at-temple/">Jesus presented at the Temple</a>'
          '<a href="/bible-timeline/cleansing-the-temple/">Jesus cleanses the Temple</a><a href="/people-of-the-bible/mary-mother-of-jesus/">Mary, the mother of Jesus</a>'
          '<a href="/people-of-the-bible/joseph-of-nazareth/">Joseph of Nazareth</a><a href="/places-of-the-bible/nazareth/">Nazareth</a><a href="/places-of-the-bible/jerusalem/">Jerusalem</a>'
          '<a href="/why-did-herod-kill-the-babies/">Why did Herod kill the babies?</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

# ---------------- Daily page #14: New Year's resolutions in the Bible (Dec 30 2026) ----------------
RESOLVE_LIVE = [("James", 4), ("Ecclesiastes", 5), ("Lamentations", 3)]
def page_resolutions():
    path = "/new-years-resolutions-in-the-bible/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    j4 = secs("James", 4) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in RESOLVE_LIVE])
    title = "New Year’s Resolutions: What Does the Bible Say? | UpVerse"
    desc = ("The Bible never names January 1, but James 4:15 says to plan with “If the Lord is willing.” What Scripture says about resolutions and vows. BSB and KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "What does the Bible say about New Year’s resolutions?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Bible verses", "/verses/"), ("New Year Bible verses", "/verses/new-year-bible-verses/"), ("New Year’s resolutions in the Bible", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}</style>') + header(active="verses")
    rows = ""
    for ref, bsb, kjv in [
        ("James 4:14", "“You are a mist”", "“It is even a vapour”"),
        ("James 4:15", "“If the Lord is willing”", "“If the Lord will”"),
        ("Ecclesiastes 5:4", "“do not delay in fulfilling it”", "“defer not to pay it”"),
        ("Ecclesiastes 5:5", "“than to make a vow and not fulfill it”", "“than that thou shouldest vow and not pay”"),
        ("Proverbs 16:9", "“the LORD determines his steps”", "“the Lord directeth his steps”"),
        ("Lamentations 3:22", "“Because of the loving devotion of the LORD we are not consumed”", "“It is of the Lord’s mercies that we are not consumed”"),
        ("Philippians 3:14", "“I press on toward the goal”", "“I press toward the mark”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/verses/">Bible verses</a> › <a href="/verses/new-year-bible-verses/">New Year Bible verses</a> › New Year’s resolutions in the Bible</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">What does the Bible say about New Year’s resolutions?</h1>'
          '<p class="lead" style="max-width:none">The Bible never mentions New Year’s resolutions or January 1, but it does speak to making plans for a year. '
          'James 4:15 says how to hold them, with the words “If the Lord is willing, we will live and do this or that.” '
          'The fault James names is boasting about tomorrow (James 4:16). '
          'And for promises made to God, Ecclesiastes 5:5 says, “It is better not to vow than to make a vow and not fulfill it.”</p>'
          '<p>Below: the key passage, each passage in context, when the year begins in the Bible, the BSB and KJV wordings, and the questions people ask. '
          f'You can also <a href="/bsb/james/4/">read and listen to James 4</a>; the whole chapter takes about {j4:.0f} minutes in our BSB audio.</p>'
          '<h2>The key passage: James 4:13–17</h2>'
          + nquote("James 4:13-17") +
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear these chapters on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone listening hears the same verse. When the schedule loads, it shows what it is reading now '
          'and when it next reaches three chapters: James 4, Ecclesiastes 5 on vows, and Lamentations 3. In Lamentations 3, God’s mercies are “new every morning.”</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>James 4:13–17 in context</h2>'
          '<p><strong>Who is speaking, and to whom?</strong> The letter opens, “James, a servant of God and of the Lord Jesus Christ, To the twelve tribes of the Dispersion” (James 1:1). '
          'In chapter 4 he turns to people with a plan. They say, “Today or tomorrow we will go to this or that city, spend a year there, carry on business, and make a profit” (James 4:13). '
          'That is a plan for a whole year, made as if the year were already theirs.</p>'
          '<p><strong>What comes before?</strong> Just before, James warns, “Brothers, do not slander one another” (James 4:11), and asks, “But who are you to judge your neighbor?” (4:12). '
          'One way to read the link: both warnings are about speaking as if we held the place that belongs to God.</p>'
          '<p><strong>What James says.</strong> He tells them what they do not know: “You do not even know what will happen tomorrow! What is your life? You are a mist that appears for a little while and then vanishes” (4:14). '
          'Then he gives the words to use instead (4:15). Verse 17 adds a warning: “Anyone, then, who knows the right thing to do, yet fails to do it, is guilty of sin.”</p>'
          '<p><strong>What comes after?</strong> Chapter 5 opens with the same call, this time to the rich: “Come now, you who are rich, weep and wail over the misery to come upon you” (James 5:1).</p>'
          '<h2>Ecclesiastes 5:1–7 in context</h2>'
          '<p>Ecclesiastes is presented as “the words of the Teacher, the son of David, king in Jerusalem” (Ecclesiastes 1:1). Chapter 5 is about coming to worship: “Guard your steps when you go to the house of God” (5:1) and “let your words be few” (5:2). '
          'The verses on vows follow from that. A vow here is a promise made to God, and the Teacher says to keep it without delay (5:4). '
          'He also says not to tell the messenger “that your vow was a mistake” (5:6), and he ends, “Therefore, fear God” (5:7). The Law says the same in Deuteronomy 23:21–23.</p>'
          '<h2>When does the year begin in the Bible?</h2>'
          '<p>In the Bible the year begins in spring. In Egypt, before the first Passover, “the LORD said to Moses and Aaron” (Exodus 12:1):</p>'
          + nquote("Exodus 12:2") +
          '<p>That month is called Abib, “Today, in the month of Abib, you are leaving” (Exodus 13:4), and later Nisan, “the first month, the month of Nisan” (Esther 3:7). '
          'The Law also set “the first day of the seventh month” as “a sacred assembly announced by trumpet blasts” (Leviticus 23:24). Jewish tradition keeps that day as Rosh Hashanah, the Jewish New Year. '
          'January 1 comes from the Roman calendar, which Julius Caesar reformed; his Julian calendar, in use from 45 BC, began each year on January 1 (HISTORY.com, “New Year’s Day”).</p>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. In James 4:15 the KJV “If the Lord will” means “if the Lord wills it,” which the BSB spells out as “If the Lord is willing.” '
          'In Ecclesiastes 5 the KJV says to “pay” a vow, the old way of saying fulfill it. In Philippians 3:14 the KJV “mark” is the finish line the BSB calls “the goal.”</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about New Year’s resolutions and the Bible</h2>'
          '<h3>Does the Bible talk about New Year’s resolutions?</h3><p>No verse mentions New Year’s resolutions, but James 4:15 and Proverbs 16:9 speak directly to plans for the year ahead. '
          'Proverbs puts it this way: “A man’s heart plans his course, but the LORD determines his steps” (Proverbs 16:9). The custom itself is not in the Bible, but planning and holding plans humbly are.</p>'
          '<h3>Is it wrong for a Christian to make New Year’s resolutions?</h3><p>James 4:13–16 does not forbid plans; it warns against boasting about them. The warning is in James 4:16: “As it is, you boast in your proud intentions. All such boasting is evil.” '
          'Jesus uses a builder’s planning as a picture of counting the cost of following Him (Luke 14:28). He asks, “Which of you, wishing to build a tower, does not first sit down and count the cost to see if he has the resources to complete it?” '
          'And Proverbs 16:3 says, “Commit your works to the LORD and your plans will be achieved.”</p>'
          '<h3>Is a New Year’s resolution a vow to God?</h3><p>Ecclesiastes 5:4–5 is about vows made to God, and it says, “It is better not to vow than to make a vow and not fulfill it.” '
          'A resolution you make for yourself is usually a plan. If you do promise God something, the Law says to keep it. It also says no one has to vow: “But if you refrain from making a vow, you will not be guilty of sin” (Deuteronomy 23:22). '
          'Jesus said, “Simply let your ‘Yes’ be ‘Yes,’ and your ‘No,’ ‘No’” (Matthew 5:37).</p>'
          '<h3>When does the new year start in the Bible?</h3><p>Exodus 12:2 sets the first month in spring, at the first Passover: “This month is the beginning of months for you; it shall be the first month of your year.” '
          'That month is Abib (Exodus 13:4), later called Nisan (Esther 3:7). See the section above for the trumpet day of Leviticus 23:24 and where January 1 comes from.</p>'
          '<h3>What is a good Bible verse for the new year?</h3><p>Lamentations 3:22–23 is often read for a new start: God’s mercies “are new every morning; great is Your faithfulness!” '
          'Two verses speak of the whole year. Deuteronomy 11:12 says of the land, “the eyes of the LORD your God are always on it, from the beginning to the end of the year.” Psalm 65:11 says, “You crown the year with Your bounty.” '
          'Psalm 90:12 is a prayer for the year ahead: “So teach us to number our days, that we may present a heart of wisdom.” '
          'More are on our page of <a href="/verses/new-year-bible-verses/">New Year Bible verses</a> and <a href="/verses/lamentations-3-22-23/">Lamentations 3:22–23</a>.</p>'
          '<h3>What does the Bible say about starting over after you fail?</h3><p>Proverbs 24:16 says, “For though a righteous man may fall seven times, he still gets up.” '
          'Paul says he has not arrived yet: “But one thing I do: Forgetting what is behind and straining toward what is ahead, I press on toward the goal” (Philippians 3:13–14). '
          'If your resolution is to read the Bible this year, a missed week is not the end of it. See <a href="/how-to-catch-up-on-a-bible-reading-plan/">how to catch up on a Bible reading plan</a>.</p>'
          '<h2>A resolution to read the Bible</h2>'
          f'<p>Our <a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a> takes you from Genesis to Revelation in 365 days, about three or four chapters a day. '
          'If you would rather listen, <a href="/the-bible-live/">The Bible, Live</a> reads the BSB aloud all day, and every chapter page has its own audio. '
          'For the first day of the year, there is also a <a href="/prayers/new-year-prayer/">New Year prayer</a>.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/james/4/">Read and listen to James 4</a><a href="/bsb/ecclesiastes/5/">Ecclesiastes 5</a><a href="/bsb/exodus/12/">Exodus 12</a><a href="/bsb/lamentations/3/">Lamentations 3</a>'
          '<a href="/verses/new-year-bible-verses/">New Year Bible verses</a><a href="/verses/bible-verses-about-new-beginnings/">Bible verses about new beginnings</a>'
          '<a href="/verses/bible-verses-about-the-future/">Bible verses about the future</a><a href="/prayers/new-year-prayer/">New Year prayer</a>'
          f'<a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a><a href="/how-to-catch-up-on-a-bible-reading-plan/">Catch up on a reading plan</a>'
          '<a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

FIRSTMIRACLE_LIVE = [("John", 1), ("John", 2), ("John", 4)]
def page_firstmiracle():
    path = "/what-was-jesus-first-miracle/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    j2 = secs("John", 2) / 60
    targets = json.dumps([[D["n"].index(n), c] for n, c in FIRSTMIRACLE_LIVE])
    title = "What Was Jesus’ First Miracle? Water Into Wine | UpVerse"
    desc = ("Jesus’ first miracle was turning water into wine at a wedding in Cana, “the first of His signs” (John 2:11). The story in context, BSB with KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "What was Jesus’ first miracle?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Life of Jesus", "/life-of-jesus/"), ("Miracles", "/life-of-jesus/miracles/"), ("Turning water into wine", "/life-of-jesus/miracles/water-into-wine/"), ("Jesus’ first miracle", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}</style>') + header(active="explore")
    rows = ""
    for ref, bsb, kjv in [
        ("John 2:3", "“They have no more wine.”", "“They have no wine.”"),
        ("John 2:4", "“Woman, what is that to you and to Me?”", "“Woman, what have I to do with thee?”"),
        ("John 2:6", "“from twenty to thirty gallons”", "“two or three firkins apiece”"),
        ("John 2:8", "“the master of the banquet”", "“the governor of the feast”"),
        ("John 2:10", "“the fine wine” … “the cheap wine”", "“good wine” … “that which is worse”"),
        ("John 2:11", "“the first of His signs”", "“This beginning of miracles”"),
        ("John 2:11", "“He thus revealed His glory”", "“manifested forth his glory”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/life-of-jesus/">Life of Jesus</a> › <a href="/life-of-jesus/miracles/">Miracles</a> › <a href="/life-of-jesus/miracles/water-into-wine/">Turning water into wine</a> › Jesus’ first miracle</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">What was Jesus’ first miracle?</h1>'
          '<p class="lead" style="max-width:none">Jesus’ first miracle was turning water into wine at a wedding in Cana in Galilee. '
          'John 2:11 says, “Jesus performed this, the first of His signs, at Cana in Galilee. He thus revealed His glory, and His disciples believed in Him.” '
          'John calls the miracles signs, and he says why he wrote them down: “so that you may believe that Jesus is the Christ, the Son of God” (John 20:31).</p>'
          '<p>Below: the account, what comes before and after it, Jesus’ second sign at Cana, the BSB and KJV wordings, and the questions people ask. '
          f'You can also <a href="/bsb/john/2/">read and listen to John 2</a>; the whole chapter takes about {j2:.0f} minutes in our BSB audio.</p>'
          '<h2>The account: John 2:1–11</h2>'
          + nquote("John 2:1-11") +
          '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear these chapters on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone listening hears the same verse. When the schedule loads, it shows what it is reading now '
          'and when it next reaches three chapters. They are John 1, where Jesus calls His first disciples; John 2, the wedding at Cana; and John 4, the second sign at Cana.</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += ('<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px">'
          '<h2>John 2:1–11 in context</h2>'
          '<p><strong>Who speaks, and to whom?</strong> Jesus’ mother tells Him, “They have no more wine” (John 2:3). Then she tells the servants, “Do whatever He tells you” (2:5). '
          'Jesus gives the servants two orders: “Fill the jars with water” and “Now draw some out” (2:7–8). '
          'The master of the banquet does not know where the wine came from, “but the servants who had drawn the water knew” (2:9). He calls the bridegroom aside and praises the wine (2:10).</p>'
          '<p><strong>What comes before?</strong> “On the third day” (2:1) follows a run of days in John 1. '
          '“The next day Jesus decided to set out for Galilee” and called Philip (John 1:43). Philip brought Nathanael, and Jesus told him, “You will see greater things than these” (John 1:50). '
          'Nathanael was himself “from Cana in Galilee” (John 21:2). One way to read the link: Cana is the first of those greater things that John records.</p>'
          '<p><strong>What comes after?</strong> “After this, He went down to Capernaum with His mother and brothers and His disciples, and they stayed there a few days” (2:12). '
          'Then the Passover was near, and Jesus went up to Jerusalem (2:13). In the temple courts He drove out the men selling cattle, sheep and doves (2:14–15).</p>'
          '<p><strong>Where it sits in the Bible’s story.</strong> On our <a href="/bible-timeline/wedding-at-cana/">Bible timeline, the wedding at Cana</a> is in era 10, the Life of Jesus Christ, dated about AD 27–29 (approximate). '
          'John’s next scene, in Jerusalem, is <a href="/bible-timeline/cleansing-the-temple/">the cleansing of the temple</a>.</p>'
          '<h2>The second sign at Cana: John 4:46–54</h2>'
          '<p>John numbers one more sign, and it also happens at Cana. Jesus came “once again” to Cana, “where He had turned the water into wine” (John 4:46). '
          'A royal official whose son lay sick at Capernaum begged Him to come and heal the boy (4:47). '
          'Jesus said, “Go,” and then, “Your son will live.” John adds, “The man took Jesus at His word and departed” (4:50). '
          'John ends, “This was now the second sign that Jesus performed after coming from Judea into Galilee” (4:54).</p>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. In John 2:11 the KJV calls it the “beginning of miracles”; the BSB says “the first of His signs”. '
          'The KJV gives the size of each jar in firkins, an old English cask measure, and the BSB gives it in gallons. '
          'The KJV “governor of the feast” is the man the BSB calls “the master of the banquet.”</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about Jesus’ first miracle</h2>'
          '<h3>What was the first miracle Jesus performed?</h3><p>John 2:11 says the first was turning water into wine: “Jesus performed this, the first of His signs, at Cana in Galilee.” '
          'It happened at a wedding that Jesus, His mother and His disciples attended (John 2:1–2). The wine ran out, and Jesus had six stone jars filled with water. '
          'When the water was drawn out, it had become wine (2:9).</p>'
          '<h3>Why did Jesus turn water into wine?</h3><p>John 2:11 gives the result: “He thus revealed His glory, and His disciples believed in Him.” '
          'In the story it also meets a need. His mother had told Him, “They have no more wine” (2:3). '
          'John 20:31 says why the signs were written: “so that you may believe that Jesus is the Christ, the Son of God, and that by believing you may have life in His name.”</p>'
          '<h3>What did Jesus mean by “My hour has not yet come”?</h3><p>When Jesus says “My hour has not yet come” (John 2:4), John’s later verses suggest He means the time of His death and return to the Father. '
          'In John 7:30 no one laid a hand on Him, “because His hour had not yet come.” Before the Passover, “Jesus knew that His hour had come to leave this world and return to the Father” (John 13:1). '
          'Read this way, the hour is the time He leaves this world. At the cross He speaks to her again with the same word, “Woman, here is your son” (John 19:26).</p>'
          '<h3>How much water did Jesus turn into wine?</h3><p>John 2:6–7 says six stone jars, each holding “from twenty to thirty gallons,” were filled “to the brim,” so about 120 to 180 gallons of water. '
          'John does not say whether all of it became wine or only what was drawn out. '
          'The master of the banquet then tasted “the water that had been turned into wine” (2:9).</p>'
          '<h3>Where is Cana in the Bible?</h3><p>John calls it “Cana in Galilee” (John 2:1), and it was Nathanael’s hometown (John 21:2). Jesus came back there for His second sign (John 4:46). '
          'Its exact site is debated. The traditional site is Kafr Kanna, about 3 to 4 miles northeast of Nazareth. Many scholars favor Khirbet Qana, about 8 to 9 miles north of Nazareth '
          '(Encyclopedia of the Bible, “Cana of Galilee,” on Bible Gateway). See <a href="/places-of-the-bible/galilee/">Galilee in the Bible</a>.</p>'
          '<h3>Was Jesus’ first miracle the same in Matthew, Mark and Luke?</h3><p>Only John 2:11 says which sign came first; Matthew, Mark and Luke do not number Jesus’ miracles. '
          'The first miracle Mark describes is in the synagogue at <a href="/places-of-the-bible/capernaum/">Capernaum</a>, where Jesus rebuked an unclean spirit: “Come out of him!” (Mark 1:25). '
          'Mark starts that ministry “After the arrest of John” (Mark 1:14). John 3:24 notes, “For John had not yet been thrown into prison,” which suggests that in John’s order Cana comes before that arrest.</p>'
          '<h2>More of Jesus’ miracles</h2>'
          '<p>Our <a href="/life-of-jesus/miracles/">miracles of Jesus</a> page has the healings, the feeding of the five thousand, the calming of the storm and the raising of Lazarus, each with its passage and audio. '
          'For the verses themselves, see <a href="/verses/bible-verses-about-miracles/">Bible verses about miracles</a>. '
          'For the feast many churches keep on January 6, see <a href="/what-is-epiphany-in-the-bible/">what Epiphany is in the Bible</a>.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/john/2/">Read and listen to John 2</a><a href="/bsb/john/1/">John 1</a><a href="/bsb/john/4/">John 4</a>'
          '<a href="/life-of-jesus/miracles/water-into-wine/">Turning water into wine</a><a href="/bible-timeline/wedding-at-cana/">The wedding at Cana on the Bible timeline</a>'
          '<a href="/life-of-jesus/miracles/">Miracles of Jesus</a><a href="/verses/bible-verses-about-miracles/">Bible verses about miracles</a>'
          '<a href="/people-of-the-bible/mary-mother-of-jesus/">Mary, the mother of Jesus</a><a href="/what-is-epiphany-in-the-bible/">What is Epiphany in the Bible?</a>'
          '<a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

# ---------------- Page 17: What did God create on each day? (daily page, Jan 1 2027) ----------------
# The live box shows when The Bible, Live next reads Genesis 1, Genesis 2 and John 1 (same shared clock and data as the player).
CREATION_LIVE = [("Genesis", 1), ("Genesis", 2), ("John", 1)]
CREATION_DAYS = [   # (anchor, heading, passage, one-line summary)
 ("day-1", "Day 1: light", "Genesis 1:3-5", "God speaks light into being, separates it from the darkness and names them day and night."),
 ("day-2", "Day 2: the sky", "Genesis 1:6-8", "God makes an expanse between the waters, with waters beneath it and above it, and calls the expanse sky."),
 ("day-3", "Day 3: land, seas and plants", "Genesis 1:9-13", "The waters gather so that dry land appears. God names the land earth and the waters seas, and the earth brings forth seed-bearing plants and fruit trees."),
 ("day-4", "Day 4: sun, moon and stars", "Genesis 1:14-19", "God makes lights in the sky to mark seasons, days and years: the greater light to rule the day, the lesser light to rule the night, and the stars."),
 ("day-5", "Day 5: sea creatures and birds", "Genesis 1:20-23", "The waters teem with living creatures, birds fly across the sky, and God blesses them to be fruitful and multiply."),
 ("day-6", "Day 6: land animals, then man and woman", "Genesis 1:24-31", "God makes livestock, crawling creatures and wild animals, then creates man in His own image, male and female, and gives them plants for food."),
 ("day-7", "Day 7: God rests", "Genesis 2:1-3", "The heavens and the earth are completed. God rests from His work, and He blesses the seventh day and sanctifies it."),
]
def page_creation():
    path = "/what-did-god-create-on-each-day/"
    D = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
    def secs(name, c):
        b = D["n"].index(name); return D["d"][sum(D["c"][:b]) + c - 1]
    g1 = secs("Genesis", 1) / 60
    day1 = day_text(plan_days()[0])
    targets = json.dumps([[D["n"].index(n), c] for n, c in CREATION_LIVE])
    title = "What Did God Create on Each Day of Creation? | UpVerse"
    desc = ("Genesis 1:1–2:3, day by day: light, sky, land and plants, sun and stars, sea creatures and birds, animals and people, then rest. BSB with KJV.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "What did God create on each day of creation?", "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Bible timeline", "/bible-timeline/"), ("Creation", "/bible-timeline/creation/"), ("The days of creation", path)])]},
        ensure_ascii=False).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n' + CATCHUP_CSS
             + '<style>.ash-tbl td:last-child,.ash-tbl th:last-child{text-align:left;white-space:normal}</style>') + header(active="explore")
    summary = ""
    for a, h, r, line in CREATION_DAYS:
        summary += f'<tr><td style="white-space:nowrap"><a href="#{a}">{html.escape(h.split(":")[0])}</a></td><td>{html.escape(h.split(": ", 1)[1][0].upper() + h.split(": ", 1)[1][1:])}</td><td style="white-space:nowrap">{r.replace("-", "–")}</td></tr>'
    rows = ""
    for ref, bsb, kjv in [
        ("Genesis 1:2", "“formless and void”", "“without form and void”"),
        ("Genesis 1:6", "“an expanse between the waters”", "“a firmament in the midst of the waters”"),
        ("Genesis 1:8", "“God called the expanse ‘sky.’”", "“God called the firmament Heaven.”"),
        ("Genesis 1:11", "“vegetation: seed-bearing plants”", "“grass, the herb yielding seed”"),
        ("Genesis 1:21", "“the great sea creatures”", "“great whales”"),
        ("Genesis 1:26", "“to rule over”", "“have dominion over”"),
        ("Genesis 1:28", "“fill the earth and subdue it”", "“replenish the earth, and subdue it”"),
        ("Genesis 1:29", "“They will be yours for food.”", "“To you it shall be for meat.”"),
        ("Genesis 2:1", "“in all their vast array”", "“and all the host of them”"),
    ]:
        rows += f'<tr><td style="white-space:nowrap">{ref}</td><td>{bsb}</td><td>{kjv}</td></tr>'
    s += ('<section class="sec cu" style="padding-bottom:8px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/bible-timeline/">Bible timeline</a> › <a href="/bible-timeline/creation/">Creation</a> › The days of creation</p>'
          '<span class="pill">Berean Standard Bible · KJV alongside</span>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">What did God create on each day of creation?</h1>'
          '<p class="lead" style="max-width:none">Genesis 1 gives the order. On day 1 God made light; on day 2 the sky; on day 3 dry land, seas and plants. '
          'On day 4 He made the sun, moon and stars; on day 5 sea creatures and birds; and on day 6 land animals, then man and woman in His image. '
          'On day 7 He rested: “by the seventh day God had finished the work He had been doing; so on that day He rested from all His work” (Genesis 2:2).</p>'
          '<p>Below: each day with its verses, what comes before and after, the BSB and KJV wordings readers ask about, and the questions people ask. '
          f'You can also <a href="/bsb/genesis/1/">read and listen to Genesis 1</a>; the chapter takes about {g1:.0f} minutes in our BSB audio. '
          f'Day 1 of our <a href="/bible-reading-plan/">{PLAN_YEAR} Bible reading plan</a> is {day1}, so if you start the plan today, this is your first reading.</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Day</th><th>What God made</th><th>Verses</th></tr></thead><tbody>{summary}</tbody></table></div>'
          '<h2>In the beginning: Genesis 1:1–2</h2>'
          '<p>Before the first day, Genesis sets the scene. God creates “the heavens and the earth,” and the earth is “formless and void,” dark, with the Spirit of God “hovering over the surface of the waters.”</p>'
          + nquote("Genesis 1:1-2") + '</div></section>')
    s += ('<section style="padding:0"><div class="wrap cu" style="max-width:820px"><div class="cu-live" aria-labelledby="cu-live-h">'
          '<h2 id="cu-live-h">Hear these chapters on The Bible, Live</h2>'
          '<p>The Bible, Live reads the whole BSB aloud around the clock on one shared schedule, so everyone listening hears the same verse. When the schedule loads, it shows what it is reading now '
          'and when it next reaches three chapters. They are Genesis 1, the six days; Genesis 2, the seventh day and the garden; and John 1, which opens “In the beginning was the Word.”</p>'
          '<ul id="cu-live" hidden></ul><a class="btn" href="/the-bible-live/">Open The Bible, Live</a></div></div></section>')
    s += '<section class="sec cu" style="padding-top:8px"><div class="wrap" style="max-width:820px"><h2>The seven days, verse by verse</h2>'
    for a, h, r, line in CREATION_DAYS:
        s += f'<h3 id="{a}">{html.escape(h)} <span style="font-weight:400;color:var(--muted);font-size:17px">({r.replace("-", "–")})</span></h3><p>{html.escape(line)}</p>' + nquote(r)
    s += ('<h2>Genesis 1 in context</h2>'
          '<p><strong>Who speaks, and to whom?</strong> God is the only speaker in Genesis 1. The words “God said” come nine times (Genesis 1:3, 6, 9, 11, 14, 20, 24, 26 and 29), and twice more God blesses and speaks (1:22, 1:28). '
          'Most of them are commands to creation, such as “Let there be light” (1:3). On day 5 He blesses the sea creatures and birds (1:22). '
          'On day 6 He speaks to the people He has made: “God blessed them and said to them, ‘Be fruitful and multiply’” (1:28). '
          'Three refrains repeat through the chapter. “And it was so” comes six times. God sees that what He made is good seven times, the last time “very good” (1:31). '
          'Each of the six days closes with “And there was evening, and there was morning.”</p>'
          '<p><strong>What comes before?</strong> Nothing in the Bible: Genesis 1:1 is its first verse, and it begins with God already there. '
          '<strong>What comes after?</strong> Genesis 2:4 starts a new section: “This is the account of the heavens and the earth when they were created”. '
          'From there the story narrows to one garden and one man formed “from the dust of the ground” (Genesis 2:7), and then the woman (2:22). '
          'Read the next part in <a href="/stories/adam-and-eve/">the story of Adam and Eve</a>.</p>'
          '<p><strong>Other passages that look back on it.</strong> Exodus 20:11 grounds the Sabbath in these days: “For in six days the LORD made the heavens and the earth and the sea and all that is in them, but on the seventh day He rested.” '
          'Psalm 33:9 says, “For He spoke, and it came to be”; John 1:3 says of the Word, “Through Him all things were made.”</p>'
          '<p><strong>Where it sits in the Bible’s story.</strong> On our <a href="/bible-timeline/creation/">Bible timeline, creation</a> is the first event of era 1, Creation and the Beginning, with no date given. '
          'The next event is <a href="/bible-timeline/adam-and-eve/">Adam and Eve</a>. Our <a href="/story-of-eternity/">Story of Eternity</a> starts from the same place.</p>'
          '<p><strong>A pattern many readers notice.</strong> Days 1 to 3 separate and shape: light from darkness, waters above from waters below, sea from land. '
          'Days 4 to 6 fill what was shaped: lights for day and night, creatures for sea and sky, animals and people for the land. '
          'Genesis does not name this pattern, so take it as a way of reading the chapter, not a statement of the text.</p>'
          '<h2>BSB and KJV: wordings readers notice</h2>'
          '<p>Each row is quoted from our own BSB and KJV text. The KJV’s “firmament” is the BSB’s “expanse,” and the KJV calls it “Heaven” where the BSB says “sky.” '
          'In Genesis 1:28 the KJV says “replenish the earth”; the BSB says “fill the earth.” To the sea creatures in Genesis 1:22, both say “fill the waters.” '
          'The KJV “meat” in Genesis 1:29 is the BSB “food.”</p>'
          f'<div class="cu-wrap"><table class="cu-tbl ash-tbl"><thead><tr><th>Verse</th><th>BSB</th><th>KJV</th></tr></thead><tbody>{rows}</tbody></table></div>'
          '<h2>Questions people ask about the days of creation</h2>'
          '<h3>What did God create on the first day?</h3><p>Genesis 1:3 says God created light on the first day: “And God said, ‘Let there be light,’ and there was light.” '
          'He saw that the light was good and separated it from the darkness (1:4). Then “God called the light ‘day,’ and the darkness He called ‘night’” (1:5).</p>'
          '<h3>How could there be light before the sun was made?</h3><p>Genesis 1:3 has light on day 1, and Genesis 1:16 has God making “two great lights” on day 4; Genesis does not say what the light of day 1 was. '
          'The text gives day 4’s lights a job: “to preside over the day and the night, and to separate the light from the darkness” (1:18). '
          'Some readers point to Revelation 21:23, where the city “has no need of sun or moon to shine on it, because the glory of God illuminates the city.” That is a link readers make, not something Genesis states.</p>'
          '<h3>What did God create on the sixth day?</h3><p>Genesis 1:24–27 says that on the sixth day God made the land animals, “livestock, land crawlers, and beasts of the earth,” and then people. '
          '“So God created man in His own image; in the image of God He created him; male and female He created them” (1:27). '
          'He gave them “every seed-bearing plant” and fruit tree for food (1:29). At the end of that day “God looked upon all that He had made, and indeed, it was very good” (1:31).</p>'
          '<h3>What did God do on the seventh day?</h3><p>Genesis 2:2–3 says God rested on the seventh day and “blessed the seventh day and sanctified it, because on that day He rested from all the work of creation that He had accomplished.” '
          'He made nothing new that day. Exodus 20:11 later gives this as the reason for the Sabbath: “Therefore the LORD blessed the Sabbath day and set it apart as holy.”</p>'
          '<h3>Did God rest because He was tired?</h3><p>No. Isaiah 40:28 says of the LORD, “He will not grow tired or weary.” '
          'In Genesis 2:2 the rest follows finished work: “by the seventh day God had finished the work He had been doing.” Jesus later said the Sabbath was made for people: “The Sabbath was made for man, not man for the Sabbath” (Mark 2:27).</p>'
          '<h3>Were the days of creation 24 hours long?</h3><p>Genesis 1 does not give the days a length in hours; it closes each one with “And there was evening, and there was morning” (1:5, 8, 13, 19, 23, 31). '
          'Christians hold several views on how these days relate to the age of the earth, and this page does not take a side. What the text does say is that God made everything, in order, and called it “very good” (1:31).</p>'
          '<h3>Where is the creation story in the Bible?</h3><p>The creation story is Genesis 1:1–2:3, the seven days. Genesis 2:4–25 tells of the garden and the making of the man and the woman in more detail. '
          'Other passages speak of creation too: Psalm 33:6 (“By the word of the LORD the heavens were made”), John 1:1–3 and Colossians 1:16. '
          'For more, see <a href="/verses/bible-verses-about-creation/">Bible verses about creation</a> and <a href="/verses/genesis-1-1/">Genesis 1:1</a>.</p>'
          '<h2>Keep reading</h2><p class="links">'
          '<a href="/bsb/genesis/1/">Read and listen to Genesis 1</a><a href="/bsb/genesis/2/">Genesis 2</a><a href="/bsb/john/1/">John 1</a>'
          '<a href="/bible-timeline/creation/">Creation on the Bible timeline</a><a href="/stories/adam-and-eve/">The story of Adam and Eve</a>'
          '<a href="/verses/bible-verses-about-creation/">Bible verses about creation</a><a href="/verses/genesis-1-1/">Genesis 1:1</a>'
          f'<a href="/bible-reading-plan/">Bible reading plan for {PLAN_YEAR}</a><a href="/where-to-start-reading-the-bible/">Where to start reading the Bible</a>'
          '<a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p></div></section>')
    s += appbox() + ASH_JS.replace("%EPOCH%", "2026-12-01T05:00:00Z").replace("%TARGETS%", targets).replace("var dt=st[j]-now;", "var on=now>=st[j]&&now<st[j]+D.d[j],dt=st[j]-now;").replace("(dt<D.d[j]&&now>=st[j]?", "(on?") + footer(); write(path, s); urls.append(path)

# ---------------- inbound "See also" links ----------------
LINKS = {   # keep in the order the blocks were added, so a fresh build places them as incremental runs did
 "birth-of-jesus-prophecies": ('Prophecies about the birth of Jesus', "/bible-prophecies/birth-of-jesus/",
     ["stories/the-birth-of-jesus", "bible-timeline/birth-of-jesus", "bible-timeline/annunciation", "prophecies-about-jesus", "bible-prophecies",
      "bible-prophecies/born-in-bethlehem", "bible-prophecies/virgin-birth", "bible-prophecies/son-of-david", "bible-prophecies/out-of-egypt", "bible-prophecies/first-gospel", "bible-prophecies/messenger-prepares-the-way"]),
 "christmas-bible-verses": ('Christmas Bible verses (KJV)', "/verses/christmas-bible-verses/",
     ["verses", "stories/the-birth-of-jesus", "bible-timeline/birth-of-jesus", "bible-timeline/shepherds", "bible-timeline/wise-men", "verses/bible-verses-about-hope", "verses/bible-verses-about-peace"]),
 "new-year-bible-verses": ('New Year Bible verses (KJV)', "/verses/new-year-bible-verses/",
     ["verses", "verses/bible-verses-about-hope", "verses/bible-verses-about-peace", "verses/christmas-bible-verses"]),
 "bible-reading-plan": (f'Bible reading plan for {PLAN_YEAR}', "/bible-reading-plan/",
     ["explore-the-bible", "bible", "verse-of-the-day"]),
 "christmas-story": ('The Christmas story (KJV): read and listen', "/christmas/",
     ["stories/the-birth-of-jesus", "verses/christmas-bible-verses", "bible-prophecies/birth-of-jesus", "bible-timeline/birth-of-jesus",
      "bible-timeline/shepherds", "bible-timeline/wise-men", "bible-timeline/annunciation"]),
 "catch-up-reading-plan": ('How to catch up on a Bible reading plan', "/how-to-catch-up-on-a-bible-reading-plan/",
     ["bible-reading-plan", "lent-reading-plan", "verses/new-year-bible-verses", "bible-reading-time-calculator", "how-long-does-it-take-to-read-the-bible"]),
 "where-to-start-reading": ('Where to start reading the Bible', "/where-to-start-reading-the-bible/",
     ["explore-the-bible", "bible-reading-plan", "how-long-does-it-take-to-read-the-bible", "verses/new-year-bible-verses", "how-to-catch-up-on-a-bible-reading-plan", "audio-bible"]), "ash-wednesday": ('Is Ash Wednesday in the Bible?', "/is-ash-wednesday-in-the-bible/",
     ["lent-reading-plan", "verses/bible-verses-about-repentance", "verses/bible-verses-about-fasting", "verses/easter-bible-verses", "bible-timeline/temptation"]),
 "reflect-on-a-verse": ('How to reflect on a Bible verse', "/how-to-reflect-on-a-bible-verse/",
     ["verse-of-the-day", "devotional", "verses/philippians-4-13", "verses/joshua-1-9", "verses/bible-verses-about-the-word-of-god", "where-to-start-reading-the-bible"]),
 "after-goliath": ('What happened after David killed Goliath?', "/what-happened-after-david-killed-goliath/",
     ["stories/david-and-goliath", "bible-timeline/david-and-goliath", "bible-timeline/david-and-jonathan", "people-of-the-bible/david", "people-of-the-bible/saul", "verses/bible-verses-about-jealousy"]),
 "psalm-4": ('Psalm 4: an evening devotional', "/psalm-4-evening-devotional/",
     ["verses/bible-verses-for-night", "verses/bible-verses-about-sleep", "prayers/night-prayer", "bible-timeline/psalms-of-david", "verses/bible-verses-about-anger", "verses/bible-verses-about-peace"]),
 "epiphany": ('What is Epiphany in the Bible?', "/what-is-epiphany-in-the-bible/",
     ["bible-timeline/wise-men", "verses/christmas-bible-verses", "bible-timeline/baptism-of-jesus", "bible-timeline/wedding-at-cana", "bible-prophecies/born-in-bethlehem", "stories/the-baptism-of-jesus"]),
 "listen-read-along": ('How to listen to the Bible while reading along', "/how-to-listen-to-the-bible-while-reading-along/",
     ["audio-bible", "the-bible-live", "free-audio-bible-no-ads", "bible-timeline/ezra", "bible-timeline/nehemiah", "where-to-start-reading-the-bible"]),
 "why-baptized": ('Why was Jesus baptized?', "/why-was-jesus-baptized/",
     ["stories/the-baptism-of-jesus", "bible-timeline/baptism-of-jesus", "people-of-the-bible/john-the-baptist", "places-of-the-bible/jordan-river", "verses/bible-verses-about-baptism", "what-is-epiphany-in-the-bible"]),
 "why-tempted": ('Why was Jesus tempted?', "/why-was-jesus-tempted/",
     ["bible-timeline/temptation", "verses/bible-verses-about-temptation", "verses/bible-verses-about-fasting", "is-ash-wednesday-in-the-bible", "why-was-jesus-baptized", "lent-reading-plan"]),
 "why-herod": ('Why did Herod kill the babies in Bethlehem?', "/why-did-herod-kill-the-babies/",
     ["bible-timeline/flight-into-egypt", "bible-timeline/wise-men", "bible-prophecies/out-of-egypt", "bible-timeline/roman-rule-and-herod", "places-of-the-bible/bethlehem", "what-is-epiphany-in-the-bible"]),
 "temple-at-12": ('Jesus in the temple at twelve: why did He stay behind?', "/jesus-in-the-temple-at-12/",
     ["bible-timeline/jesus-at-twelve", "bible-timeline/presentation-at-temple", "bible-timeline/cleansing-the-temple", "people-of-the-bible/mary-mother-of-jesus", "places-of-the-bible/nazareth", "why-did-herod-kill-the-babies"]),
 "new-year-resolutions": ('What does the Bible say about New Year’s resolutions?', "/new-years-resolutions-in-the-bible/",
     ["verses/new-year-bible-verses", "prayers/new-year-prayer", "verses/bible-verses-about-new-beginnings", "verses/bible-verses-about-the-future", "how-to-catch-up-on-a-bible-reading-plan", "verses/lamentations-3-22-23"]),
 "first-miracle": ('What was Jesus’ first miracle?', "/what-was-jesus-first-miracle/",
     ["life-of-jesus/miracles/water-into-wine", "bible-timeline/wedding-at-cana", "life-of-jesus/miracles", "verses/bible-verses-about-miracles", "places-of-the-bible/galilee", "what-is-epiphany-in-the-bible"]),
 "days-of-creation": ('What did God create on each day of creation?', "/what-did-god-create-on-each-day/",
     ["bible-timeline/creation", "verses/bible-verses-about-creation", "verses/genesis-1-1", "stories/adam-and-eve", "bible-timeline/adam-and-eve", "where-to-start-reading-the-bible"]),
}
def link_blocks(keys=None):
    n = 0
    for key, (label, url, pages) in LINKS.items():
        if keys is not None and key not in keys: continue
        blk = (f'<!--XP:{key}--><section style="padding:6px 0 18px"><div class="wrap" style="max-width:820px"><p style="margin:0"><strong>See also:</strong> '
               f'<a href="{url}">{html.escape(label)}</a></p></div></section><!--/XP:{key}-->')
        for p in pages:
            f = f"{SITE}/{p}/index.html"
            if not os.path.exists(f): print("missing page", p); continue
            t = open(f).read()
            t0 = re.sub(f"<!--XP:{key}-->.*?<!--/XP:{key}-->", "", t, flags=re.S)   # (re)place it every run
            # just before the app box: current markup, then the older one, else before </main>
            i = next((j for j in (t0.find('<section class="sec after"><div class="wrap"><div class="dark">'),
                                  t0.find('<section class="sec"><div class="wrap"><div class="dark">'), t0.find("</main>")) if j >= 0), len(t0))
            t2 = t0[:i] + blk + t0[i:]
            if t2 != t: open(f, "w").write(t2); n += 1
    return n

def load_ld_enrich():
    """Load _tools/ld_enrich.py as a module and return its run() (no source rewriting; fails loudly if run is missing)."""
    import runpy
    return runpy.run_path(os.path.join(T, "ld_enrich.py"), run_name="ld_enrich")["run"]

def run():
    page_birth(); page_xmas(); page_newyear(); page_plan(); page_plan_print(); page_christmas(); page_catchup(); page_start(); page_ash(); page_reflect(); page_david(); page_psalm4(); page_epiphany(); page_listen(); page_baptized(); page_tempted(); page_herod(); page_temple12(); page_resolutions(); page_firstmiracle(); page_creation(); n = link_blocks() + wise_men_qa()
    exec(open(os.path.join(T, "sitemap_dates.py")).read(), globals())
    allu = sitemap_urls(SITE, BASE)
    for u in urls:
        if u not in allu: allu.append(u)
    write_sitemap(SITE, BASE, allu, TODAY)
    # complete Article structured data (publisher, author, image, dates) on the pages this tool rewrote, so a standalone
    # run never strips it. Only these pages: a full build's single site-wide ld_enrich pass (site.py) covers the rest.
    load_ld_enrich()(paths=urls)
    print(f"pages written: {len(urls)}; pages given links: {n}")

if __name__ == "__main__": run()
