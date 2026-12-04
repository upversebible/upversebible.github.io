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
    return f"""<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Take God's Word with you</h2>
<p style="margin:8px 0 0;max-width:560px">UpVerse is a free KJV Bible app for iPhone: a daily verse and devotion, Home and Lock Screen widgets, reading plans and quizzes. No ads.</p></div>
<a class="btn" href="{APP}">Get UpVerse on the App Store</a></div></div></section>"""
exec(open(os.path.join(T, "news_build.py")).read())   # nref, nquote, _bslug, BOOKNAMES

def rslug(r):
    b, c, vs = nref(r); return f"{_bslug(b)}-{c}-{vs[0]}" + (f"-{vs[-1]}" if len(vs) > 1 else "")
def audio_for(r):
    s = rslug(r).replace("psalms-", "psalm-")
    for pre in ("t-", "tl-", "lj-", ""):
        if os.path.exists(f"{SITE}/audio/{pre}{s}.m4a"): return f"/audio/{pre}{s}.m4a"
    return None
def chap_link(r):
    b, c, vs = nref(r); return f"/bible/{_bslug(b)}/{c}/#v{vs[0]}"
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

# ---------------- inbound "See also" links ----------------
LINKS = {
 "birth-of-jesus-prophecies": ('Prophecies about the birth of Jesus', "/bible-prophecies/birth-of-jesus/",
     ["stories/the-birth-of-jesus", "bible-timeline/birth-of-jesus", "bible-timeline/annunciation", "prophecies-about-jesus", "bible-prophecies",
      "bible-prophecies/born-in-bethlehem", "bible-prophecies/virgin-birth", "bible-prophecies/son-of-david", "bible-prophecies/out-of-egypt", "bible-prophecies/first-gospel", "bible-prophecies/messenger-prepares-the-way"]),
 "christmas-bible-verses": ('Christmas Bible verses (KJV)', "/verses/christmas-bible-verses/",
     ["verses", "stories/the-birth-of-jesus", "bible-timeline/birth-of-jesus", "bible-timeline/shepherds", "bible-timeline/wise-men", "verses/bible-verses-about-hope", "verses/bible-verses-about-peace"]),
}
def link_blocks():
    n = 0
    for key, (label, url, pages) in LINKS.items():
        blk = (f'<!--XP:{key}--><section style="padding:6px 0 18px"><div class="wrap" style="max-width:820px"><p style="margin:0"><strong>See also:</strong> '
               f'<a href="{url}">{html.escape(label)}</a></p></div></section><!--/XP:{key}-->')
        for p in pages:
            f = f"{SITE}/{p}/index.html"
            if not os.path.exists(f): print("missing page", p); continue
            t = open(f).read()
            if f"<!--XP:{key}-->" in t: t2 = re.sub(f"<!--XP:{key}-->.*?<!--/XP:{key}-->", blk, t, flags=re.S)
            else:
                i = t.find('<section class="sec"><div class="wrap"><div class="dark">')   # just before the app box
                if i < 0: i = t.find("</main>")
                t2 = t[:i] + blk + t[i:]
            if t2 != t: open(f, "w").write(t2); n += 1
    return n

def run():
    page_birth(); page_xmas(); n = link_blocks()
    exec(open(os.path.join(T, "sitemap_dates.py")).read(), globals())
    allu = sitemap_urls(SITE, BASE)
    for u in urls:
        if u not in allu: allu.append(u)
    write_sitemap(SITE, BASE, allu, TODAY)
    print(f"pages written: {len(urls)}; pages given links: {n}")

if __name__ == "__main__": run()
