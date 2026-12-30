#!/usr/bin/env python3
"""/lent-reading-plan/ + /lent-reading-plan/print/ (spec: upverse-studio promo/seasonal/2027-lent-reading-plan, v2).
Readings, listening/reading minutes and verse ranges come from _tools/lent/readings-2027.csv (computed from the site's BSB data).
Header, footer and scripts are taken from the live /bible-reading-plan/ pages, so this page always matches the site.
Also puts a "See also" link on related pages and the page in the sitemap. Safe to re-run from the repo root:
  python3 _tools/lent_page.py
The URL has no year on purpose: for 2028, add a new CSV and change YEAR/ASH/EASTER.
"""
import csv, datetime as dt, html, json, os, re, sys
YEAR, ASH, EASTER = 2027, dt.date(2027, 2, 10), dt.date(2027, 3, 28)
B = "https://upversebible.com"; PATH = "/lent-reading-plan/"; E = html.escape
SHARE = "/img/home/lent-reading-plan-share.jpg"  # own share card (Dec 30, 2026), not the New Year one
SHARE_ALT = "UpVerse Bible: Lent Bible reading plan 2027, 40 days from Ash Wednesday, February 10. One reading a day, every reading can be heard, printable checklist."
def own_share(s): return s.replace("/img/home/upverse-reading-plan-share.jpg", SHARE).replace("UpVerse Bible: A daily rhythm with Scripture. Daily Bible verse, audio Bible, and reading plans.", SHARE_ALT)
TITLE = f"Lent Bible Reading Plan {YEAR}: 40 Days, Printable | UpVerse"
DESC = f"A free 40-day Lent Bible reading plan for {YEAR}, from Ash Wednesday, February 10. The penitential psalms, Matthew and Holy Week, to read, hear or print."
PTITLE = f"Printable Lent Reading Plan {YEAR}: 40-Day Checklist | UpVerse"
PDESC = f"Print the free {YEAR} Lent Bible reading plan on one page: 40 readings from Ash Wednesday to Holy Saturday, with Easter Sunday."

def easter(y):   # Gregorian computus, so a wrong date can't slip in
    a, b, c = y % 19, y // 100, y % 100; d, e = divmod(b, 4); g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 19 * l) // 433; n = (h + l - 7 * m + 90) // 25
    return dt.date(y, n, (h + l - 7 * m + 33 * n + 19) % 32)
assert easter(YEAR) == EASTER and EASTER - dt.timedelta(days=46) == ASH
ROWS = list(csv.DictReader(open("_tools/lent/readings-2027.csv", encoding="utf-8")))
assert [int(r["day"]) for r in ROWS if r["day"]] == list(range(1, 41))
for i, r in enumerate(ROWS):
    d = dt.date.fromisoformat(r["date"]); assert d == ASH + dt.timedelta(days=i) and d.strftime("%a") == r["weekday"], r
    for u in r["links"].split():
        p, _, a = u.partition("#"); t = open(p.strip("/") + "/index.html", encoding="utf-8").read(); assert not a or f'id="{a}"' in t, u
BSB = {"joel": 28, "matthew": 39}
def v(book, c, n): return json.load(open(f"the-bible-live/bsb/b/{BSB[book]}.json", encoding="utf-8"))["v"][c - 1][n - 1]
KJV = json.load(open("search/kjv.json", encoding="utf-8"))

LABELS = {6: ["Psalm 130", "Psalm 143"], 33: ["Isaiah 52:13–15", "Isaiah 53"]}
def links(r):
    us = r["links"].split(); names = LABELS.get(int(r["day"])) if r["day"] else None
    name = re.sub(r"^(Easter Sunday|Palm Sunday \(optional\)): ", "", r["reading"])
    return " and ".join(f'<a data-plan href="{u}">{E(n)}</a>' for u, n in zip(us, names or [name]))
def mins(x): return max(1, round(float(x)))
def note(r):
    m = re.search(r"verses (\S+) run from about (\S+) to (\S+)", r["audio_note"] or "")
    return f' · <span class="ln">full-chapter audio: verses {m[1]} run {m[2]}–{m[3]}</span>' if m else ""
def row(r):
    d = dt.date.fromisoformat(r["date"]); when = f'{d:%a}, {d:%b} {d.day}'
    if not r["links"]: return f'<li class="sun"><span class="ld"><b>{when}</b></span><span class="lr">Rest or catch up</span></li>'
    lab = f'Day {r["day"]}' if r["day"] else ("Easter Sunday" if d == EASTER else "Palm Sunday, optional")
    if d == ASH: lab += " · Ash Wednesday"
    if d == EASTER - dt.timedelta(days=2): lab += " · Good Friday"
    if d == EASTER - dt.timedelta(days=1): lab += " · Holy Saturday"
    return (f'<li{"" if r["day"] else " class=sun"}><span class="ld"><b>{when}</b><small>{lab}</small></span><span class="lr">{links(r)}'
            f'<small><span class="lt">{mins(r["read_min"])} min read · {mins(r["listen_min"])} min listen{note(r)}</span></small></span></li>')
PARTS = [("Days 1–6: The penitential psalms", "Seven psalms the church has long prayed in Lent, honest prayers of sorrow and trust.", dt.date(2027, 2, 10), dt.date(2027, 2, 16)),
         ("Days 7–31: The Gospel of Matthew", "A chapter a day, from the birth of Jesus to His last teaching before the cross.", dt.date(2027, 2, 17), dt.date(2027, 3, 17)),
         ("Days 32–34: The Servant foretold", 'Isaiah’s suffering Servant and Psalm 22, passages Christians read as pointing to the cross. See <a href="/prophecies-about-jesus/">prophecies about Jesus</a>.', dt.date(2027, 3, 18), dt.date(2027, 3, 20)),
         ("Days 35–40: Holy Week and Easter", "Matthew’s account of the last days, one scene at a time, then the empty tomb.", dt.date(2027, 3, 21), EASTER)]
MAXR = max(ROWS, key=lambda r: float(r["listen_min"] or 0)); assert MAXR["reading"] == "Matthew 13"
FAQ = [(f"When does Lent start in {YEAR}?", "Ash Wednesday is February 10, 2027, and Easter Sunday is March 28 (Western calendar)."),
       ("Why does Lent have 40 days when there are 46 days before Easter?", "Sundays are not counted in the forty, because each Sunday remembers the resurrection. This plan has a reading every Monday to Saturday and leaves Sundays free to rest or catch up."),
       ("How long does each reading take?", "Most days take 2 to 5 minutes to read, or about 5 minutes to listen. The longest, Matthew 13, is about 9 minutes of audio."),
       ("Can I listen instead of reading?", "Yes. Every reading links to its chapter in the Berean Standard Bible, read aloud by Barry Hays. On days with part of a chapter, the audio plays the whole chapter, and the plan shows where your verses start and end."),
       ("Is there a printable version?", "Yes. The free Lenten Bible reading plan prints on one page, with a box to tick for each day."),
       ("What if I start late or miss a day?", "Pick up with today’s reading. The goal is time with God, not a perfect record. Use a Sunday to catch up if you would like to.")]
CSS = ("<style>.lent{list-style:none;margin:12px 0 0;padding:0}.lent li{display:flex;gap:16px;padding:10px 0;border-top:1px solid var(--line)}"
       ".lent .ld{flex:0 0 132px;font-weight:600}.lent .ld b{font-weight:inherit;white-space:nowrap}.lent .lr{flex:1;min-width:0}.lent .lr a{font-weight:600}.lent small{display:block;font-weight:400;font-size:15px;line-height:1.45;color:var(--muted)}"
       ".lent .sun{color:var(--muted)}.lent .sun .ld{font-weight:500}@media(max-width:560px){.lent li{gap:12px}.lent .ld{flex-basis:110px;font-size:17px}}</style>")
def shell(src, title, desc, path, main, extra=""):
    """Live page as the frame: swap title, description, URLs and structured data, then the whole <main>."""
    s = open(src, encoding="utf-8").read(); h, rest = s.split('<main id="main">', 1); tail = rest[rest.rindex("</main>"):]
    old_t = re.search(r"<title>(.*?)</title>", h)[1]; old_d = re.search(r'<meta name="description" content="(.*?)">', h)[1]; old_u = re.search(r'<link rel="canonical" href="(.*?)">', h)[1]
    h = h.replace(old_t, E(title)).replace(old_d, E(desc)).replace(f'"{old_u}"', f'"{B}{path}"')
    h = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", h, flags=re.S)
    h = h.replace("Daily Bible verse, KJV audio Bible, and reading plans.", "Daily Bible verse, audio Bible, and reading plans.")
    h = re.sub(r'<link rel="alternate" hreflang=.*?>\n?', "", h)
    return h.replace("</head>", extra + "</head>", 1) + '<main id="main">\n' + main + tail
def W(inner, pad="10px 0"): return f'<section style="padding:{pad}"><div class="wrap" style="max-width:820px">{inner}</div></section>'
def page():
    today = dt.date.today(); pub = {}
    if os.path.exists("lent-reading-plan/index.html"): pub = dict(re.findall(r'"(datePublished)": "([^"]+)"', open("lent-reading-plan/index.html").read()))
    org = {"@type": "Organization", "name": "UpVerse Bible Editorial Team", "url": B + "/about/"}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"Lent Bible Reading Plan {YEAR}", "description": DESC, "inLanguage": "en", "mainEntityOfPage": B + PATH, "publisher": {"@id": B + "/#organization"}, "author": org,
         "datePublished": pub.get("datePublished", today.isoformat()), "dateModified": today.isoformat(), "image": [B + SHARE]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Explore the Bible", "item": B + "/explore-the-bible/"}, {"@type": "ListItem", "position": 2, "name": "Lent reading plan", "item": B + PATH}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    joel = (f'<blockquote class="kjv bsb"><sup>12</sup><span>{E(v("joel", 2, 12))}</span> <sup>13</sup><span>{E(v("joel", 2, 13))}</span><cite><a href="/bsb/joel/2/#v12">Joel 2:12–13 (BSB)</a></cite></blockquote>'
            f'<p class="bsbq kjvq"><span class="bsbl">KJV</span><sup>12</sup> <span>{E(KJV[28][1][11])}</span> <sup>13</sup> <span>{E(KJV[28][1][12])}</span><a class="bsbr" href="/bible/joel/2/#v12">King James Version →</a></p>')
    m = W(f'<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Lent reading plan</p><span class="pill">Berean Standard Bible</span>'
          f'<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Lent Bible reading plan {YEAR}</h1>'
          f'<p class="uv-byline" style="font-size:15px;color:var(--muted);margin:6px 0 14px">By <a href="/about/" style="color:inherit">the UpVerse Bible editorial team</a> · Updated <time datetime="{today}">{today:%B} {today.day}, {today.year}</time></p>'
          '<p class="lead" style="max-width:none">Forty days with Jesus on the road to the cross. This free 40-day Lent reading plan runs from Ash Wednesday, February 10, to Holy Saturday, March 27, 2027, '
          'with Easter Sunday, March 28, as a bonus reading. There is one reading a day, Monday to Saturday, and every one can be heard aloud. Most days take 2–5 minutes to read, or about 5 minutes to listen.</p>'
          '<p style="margin:18px 0 0"><a class="btn" href="/lent-reading-plan/print/">Print the one-page checklist</a></p>'
          '<p><label>Chapter links <select id="plan-version" style="font:inherit;padding:6px"><option value="bsb">Berean Standard Bible</option><option value="bible">King James Version</option></select></label></p>'
          '<script>document.getElementById("plan-version").onchange=function(){var k=this.value==="bible";for(const a of document.querySelectorAll("a[data-plan]"))a.pathname=a.pathname.replace(/^\\/(bsb|bible)\\//,"/"+this.value+"/");'
          'for(const x of document.querySelectorAll(".lent .lt"))x.hidden=k}</script>', "40px 0 10px")
    m += W(f'<div class="card"><h2 style="font-size:24px;margin:0 0 12px">A verse for Ash Wednesday</h2>{joel}</div>')
    m += W(f'<h2>Why forty days?</h2><p>Lent follows the forty days Jesus spent in the wilderness. “{E(v("matthew", 4, 1))} {E(v("matthew", 4, 2))}” (<a href="/bsb/matthew/4/">Matthew 4:1–2</a>, BSB). '
           'You will read that chapter on Day 10.</p>')
    for h, intro, a, z in PARTS:
        rs = [r for r in ROWS if a <= dt.date.fromisoformat(r["date"]) <= z]
        m += W(f'<div class="card"><h2 style="font-size:24px;margin:0 0 6px">{h}</h2><p style="margin:0">{intro}</p><ul class="lent">{"".join(map(row, rs))}</ul></div>')
    m += W("<h2>Questions about the plan</h2>" + "".join(f"<h3>{E(q)}</h3><p>{E(x)}</p>" for q, x in FAQ) +
           '<h2>Keep reading</h2><p class="links"><a href="/verses/bible-verses-about-fasting/">Bible verses about fasting</a><a href="/verses/bible-verses-about-repentance/">Bible verses about repentance</a>'
           '<a href="/verses/bible-verses-about-the-cross/">Bible verses about the cross</a><a href="/verses/bible-verses-about-resurrection/">Bible verses about resurrection</a><a href="/verses/easter-bible-verses/">Easter Bible verses</a>'
           '<a href="/life-of-jesus/">The life of Jesus</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a><a href="/bible-reading-plan/">Read the whole Bible in 2027</a></p>', "20px 0")
    m += ('<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Hear the whole Bible read aloud</h2><p style="margin:8px 0 0;max-width:560px">UpVerse is a free Bible app for iPhone: a daily verse, Lock Screen widgets, '
          'and the Berean Standard Bible read aloud by Barry Hays, with each verse highlighted. No ads.</p></div><a class="btn" href="https://apps.apple.com/app/id6839408539">Get UpVerse on the App Store</a></div></div></section>')
    return shell("bible-reading-plan/index.html", TITLE, DESC, PATH, m, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script>\n' + CSS)
def printable():
    out = []
    for r in ROWS:
        d = dt.date.fromisoformat(r["date"])
        if not r["links"]: continue
        t = {"Easter Sunday: Matthew 28": "Matthew 28 (Easter Sunday)", "Palm Sunday (optional): Matthew 21:1–11": "Matthew 21:1–11 (Palm Sunday, optional)"}.get(r["reading"], r["reading"])
        if d == ASH: t += " (Ash Wednesday)"
        if d == EASTER - dt.timedelta(days=2): t += " (Good Friday)"
        out.append(f'<div class="qrow"><span class="qbox" aria-hidden="true"></span><span class="qdate">{d:%b} {d.day}</span><span class="qread">{E(t)}</span></div>')
    m = ('<div class="pq"><header class="noprint"><p class="crumbs"><a href="/lent-reading-plan/">Lent reading plan</a> › Printable checklist</p>'
         f'<h1>Printable Lent reading plan {YEAR}</h1><p class="lead" style="max-width:none">All 40 readings on one page, with a box to tick for each day. Use it with any Bible. Print it on letter or A4 paper.</p>'
         '<div class="ptools"><button class="btn" type="button" onclick="window.print()">Print the checklist (1 page)</button><a class="btn2" href="/lent-reading-plan/">Back to the online plan</a></div></header>'
         f'<section class="qpage" aria-label="Lent {YEAR}"><h2>Lent Bible reading plan {YEAR}</h2><p class="qsub">Ash Wednesday, February 10, to Easter Sunday, March 28 · 40 days, Monday to Saturday · Sundays to rest or catch up</p>'
         f'<div class="qcols">{"".join(out)}</div><p class="qfoot">Missed a day? Just pick up with today’s reading. Read and listen free at upversebible.com/lent-reading-plan</p></section></div>')
    big = "<style>@media print{.qpage h2{font-size:20pt!important}.qpage .qsub{font-size:11pt!important;margin:4pt 0 12pt!important}.qrow{font-size:13pt!important;padding:5.5pt 0!important}.qbox{width:11pt!important;height:11pt!important}.qdate{width:0.72in!important}.qfoot{font-size:11pt!important;margin-top:14pt!important}}</style>"
    return shell("bible-reading-plan/print/index.html", PTITLE, PDESC, PATH + "print/", m, big)
SEE = ["verses/bible-verses-about-fasting", "verses/bible-verses-about-repentance", "verses/bible-verses-about-the-cross", "verses/bible-verses-about-resurrection", "verses/easter-bible-verses", "bible-reading-plan", "explore-the-bible"]
def main():
    os.makedirs("lent-reading-plan/print", exist_ok=True)
    a, p = page(), printable()      # both frames are read before the "See also" link is added
    strip = lambda s: re.sub(r"<!--XP:lent-reading-plan-->.*?<!--/XP:lent-reading-plan-->", "", s, flags=re.S)
    a, p = own_share(a), own_share(p)
    open("lent-reading-plan/index.html", "w", encoding="utf-8").write(a); open("lent-reading-plan/print/index.html", "w", encoding="utf-8").write(p)
    blk = (f'<!--XP:lent-reading-plan--><section style="padding:6px 0 18px"><div class="wrap" style="max-width:820px"><p style="margin:0"><strong>See also:</strong> <a href="{PATH}">Lent Bible reading plan {YEAR}</a></p></div></section><!--/XP:lent-reading-plan-->')
    for q in SEE:
        f = q + "/index.html"; s = strip(open(f, encoding="utf-8").read()); i = s.find('<section class="sec after"><div class="wrap"><div class="dark">')
        if i < 0: i = s.rindex("</main>")
        open(f, "w", encoding="utf-8").write(s[:i] + blk + s[i:])
    s = open("sitemap.xml", encoding="utf-8").read()
    if f"<loc>{B}{PATH}</loc>" not in s:
        open("sitemap.xml", "w", encoding="utf-8").write(s.replace("</urlset>", f"  <url><loc>{B}{PATH}</loc><lastmod>{dt.date.today()}</lastmod></url>\n</urlset>"))
    print("title", len(TITLE), "desc", len(DESC), "print title", len(PTITLE))
if __name__ == "__main__": main()
