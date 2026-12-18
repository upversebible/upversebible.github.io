#!/usr/bin/env python3
"""Site map page (/sitemap/) and entity map (/entitymap.json + /entitymap/). TW, Dec 18 2026.
  python3 -I _tools/site_map_page.py
/sitemap/ lists every page in sitemap.xml by section (Bible chapters are listed by book, not chapter by chapter), so
crawlers and readers reach any page in two clicks from the footer. /entitymap.json follows EntityMap v1.0
(entitymap.org/spec/v1.0): what the site covers, each with a line already published on the page it names. The entity
map is an experiment for AI search (unproven, like llms.txt). Safe to run repeatedly; rerun after new pages are added.
"""
import os, re, json, html, datetime
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(SITE, "_tools")
exec(open(os.path.join(T, "theme.py")).read())
TODAY = datetime.date.today().isoformat()
NAME = "UpVerse Bible"

SECTIONS = [("verses", "Bible verses by topic and reference"), ("stories", "Bible stories"), ("prayers", "Prayers"),
            ("bible-timeline", "Bible timeline"), ("life-of-jesus", "Life of Jesus"), ("bible-prophecies", "Bible prophecies"),
            ("people-of-the-bible", "People of the Bible"), ("places-of-the-bible", "Places of the Bible"),
            ("biblical-archaeology", "Biblical archaeology"), ("archaeology-news", "Archaeology news"),
            ("devotional", "Daily devotionals")]
OTHER_LANGS = [("es", "Español"), ("pt", "Português"), ("fr", "Français"), ("de", "Deutsch")]

def page(u):
    try: return open(os.path.join(SITE, u.strip("/"), "index.html"), encoding="utf-8").read()
    except FileNotFoundError: return ""
def clean(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
def title_of(u):
    t = page(u)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S) or re.search(r"<title>(.*?)</title>", t, re.S)
    s = clean(m.group(1)) if m else u
    return re.sub(r"\s*\|\s*UpVerse Bible$", "", s) or u
def tab_title(u):
    m = re.search(r"<title>(.*?)</title>", page(u), re.S)
    s = re.sub(r"\s*\|\s*UpVerse Bible$", "", clean(m.group(1))) if m else ""
    return s or title_of(u)
def desc_of(u):
    m = re.search(r'<meta name="description" content="([^"]*)"', page(u))
    return html.unescape(m.group(1)).strip() if m else ""
def book_name(key, b, has_landing):
    if has_landing: return re.sub(r"^The Book of ", "", title_of(f"/{key}/{b}/"))
    return re.sub(r"\s+1\b.*$", "", title_of(f"/{key}/{b}/1/")) or b.replace("-", " ").title()
def write(path, s):
    os.makedirs(f"{SITE}{path}", exist_ok=True); open(f"{SITE}{path}index.html", "w", encoding="utf-8").write(s)
def ul(items):
    return '<ul class="smap">' + "".join(f'<li><a href="{u}">{html.escape(t)}</a></li>' for u, t in items) + "</ul>"
SMAP_CSS = ('<style>.smap{list-style:none;padding:0;margin:0 0 8px;columns:2;column-gap:36px}.smap li{margin:0 0 8px;break-inside:avoid;line-height:1.4}'
       '.smapw h2{margin:34px 0 12px}@media(max-width:720px){.smap{columns:1}}</style>\n')

def site_map(urls):
    path = "/sitemap/"
    groups = {k: [] for k, _ in SECTIONS}; main = []; books = {"bsb": {}, "bible": {}}; landing = set()
    for u in urls:
        seg = u.strip("/").split("/")
        if seg[0] in books and len(seg) == 3:
            books[seg[0]].setdefault(seg[1], []).append(int(seg[2]) if seg[2].isdigit() else 0)
        elif seg[0] in books and len(seg) == 2: landing.add(u)
        elif seg[0] in groups and len(seg) > 1: groups[seg[0]].append(u)
        elif seg[0] in dict(OTHER_LANGS) or u == path: continue
        else: main.append(u)
    s = head("Site Map | UpVerse Bible", "Every page on UpVerse Bible in one list: the Bible by book, verses by topic, stories, prayers, timelines, people, places and archaeology.", path, extra=SMAP_CSS) + header()
    s += ('<section class="sec"><div class="wrap smapw" style="max-width:980px"><p class="crumbs"><a href="/">Home</a> › Site map</p>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Site map</h1>'
          '<p class="lead" style="max-width:none">Every page on UpVerse Bible, grouped by section. The Bible is listed by book, with the number of chapters in each book.</p>')
    s += "<h2>Main pages</h2>" + ul([(u, tab_title(u)) for u in main])
    for key, label in (("bsb", "The Bible by book (Berean Standard Bible)"), ("bible", "The Bible by book (King James Version)")):
        order = [b for b in (re.findall(r'href="/%s/([a-z0-9-]+)/' % key, page(f"/{key}/"))) if b in books[key]]
        order = list(dict.fromkeys(order)) + sorted(set(books[key]) - set(order))
        if order:
            s += f"<h2>{label}</h2>" + ul([(f"/{key}/{b}/" if f"/{key}/{b}/" in landing else f"/{key}/{b}/1/",
                                            f"{book_name(key, b, f'/{key}/{b}/' in landing)} ({len(books[key][b])} chapters)") for b in order])
    for key, label in SECTIONS:
        if groups[key]:
            s += f'<h2><a href="/{key}/">{html.escape(label)}</a> ({len(groups[key])})</h2>' + ul([(u, title_of(u)) for u in groups[key]])
    s += "<h2>Other languages</h2>" + ul([(f"/{c}/", n) for c, n in OTHER_LANGS])
    s += "</div></section>" + footer()
    write(path, s); return path

def chunk_text(text, limit=600):
    out = ""
    for sent in re.split(r"(?<=[.!?])\s+", (text or "").strip())[:5]:
        if len(out) + len(sent) + 1 > limit: break
        out = (out + " " + sent).strip()
    return out or (text or "")[:limit].rsplit(" ", 1)[0]

def entity_map(urls):
    ents = []
    def add(eid, typ, name, u, desc=None):
        d = desc or desc_of(u)
        if not d or not page(u): return
        ents.append({"entityId": eid, "@type": typ, "name": name, "description": d,
                     "hasChunks": [{"chunkId": "c_" + eid[2:], "text": chunk_text(d), "sourceUrl": BASE + u, "pageTitle": title_of(u),
                                    "publisher": NAME, "retrieved": TODAY}]})
    add("e_publisher", "Organization", NAME, "/about/")
    add("e_app", "SoftwareProduct", "UpVerse: Daily Bible Verse (iPhone app)", "/app/")
    add("e_bible_live", "Service", "The Bible, Live", "/the-bible-live/")
    add("e_audio_bible", "Service", "UpVerse Audio Bible", "/audio-bible/")
    add("e_story_of_eternity", "Concept", "The Story of Eternity (Bible timeline)", "/story-of-eternity/")
    for u in urls:
        seg = u.strip("/").split("/")
        if len(seg) == 2 and seg[0] == "stories": add("e_story_" + seg[1].replace("-", "_"), "Concept", title_of(u), u)
        elif len(seg) == 2 and seg[0] == "verses" and seg[1].startswith("bible-verses-about-"): add("e_topic_" + seg[1][19:].replace("-", "_"), "Concept", title_of(u), u)
        elif len(seg) == 2 and seg[0] == "prayers": add("e_prayer_" + seg[1].replace("-", "_"), "Concept", title_of(u), u)
    data = {"version": "1.0", "schema": "https://entitymap.org/spec/v1.0", "publisher": {"name": NAME, "url": BASE + "/"},
            "generated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "entities": ents[:200]}
    json.dump(data, open(os.path.join(SITE, "entitymap.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    path = "/entitymap/"
    s = head("Entity Map: What UpVerse Bible Covers | UpVerse Bible", "The topics, stories, prayers and services on UpVerse Bible, each with a line from the page it comes from.", path, extra=SMAP_CSS) + header()
    s += ('<section class="sec"><div class="wrap smapw" style="max-width:820px"><p class="crumbs"><a href="/">Home</a> › Entity map</p>'
          '<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Entity map</h1>'
          '<p class="lead" style="max-width:none">What UpVerse Bible covers, each with a line from the page it comes from. The same list is published for software as '
          '<a href="/entitymap.json">entitymap.json</a> (EntityMap v1.0).</p>')
    for e in data["entities"]:
        c = e["hasChunks"][0]
        s += f'<h2 style="font-size:22px;margin:26px 0 6px"><a href="{html.escape(c["sourceUrl"][len(BASE):])}">{html.escape(e["name"])}</a></h2><p style="margin:0">{html.escape(e["description"])}</p>'
    s += "</div></section>" + footer()
    write(path, s); return path, len(ents)

# Verse topics each story shows (Claude's picks, TW Dec 18 2026: "you do it"). Only topics plainly in the story.
STORY_TOPICS = {
    "adam-and-eve": ["creation", "temptation", "sin", "marriage"],
    "noahs-ark": ["obedience", "faith", "gods-promises", "rain"],
    "moses-and-the-red-sea": ["gods-power", "miracles", "freedom", "fear"],
    "david-and-goliath": ["faith", "confidence", "victory", "fear"],
    "jonah-and-the-whale": ["obedience", "repentance", "mercy", "prayer"],
    "the-fiery-furnace": ["faith", "persecution", "gods-presence", "protection"],
    "daniel-in-the-lions-den": ["prayer", "faith", "protection", "integrity"],
    "the-birth-of-jesus": ["jesus", "joy", "gods-promises", "angels"],
    "the-baptism-of-jesus": ["baptism", "the-holy-spirit", "jesus", "obedience"],
    "peter-walks-on-water": ["faith", "fear", "storms", "trust"],
    "the-resurrection-of-jesus": ["resurrection", "hope", "eternal-life", "victory"],
}
TOPIC_LABEL = {"gods-power": "God's power", "gods-promises": "God's promises", "gods-presence": "God's presence",
               "the-holy-spirit": "the Holy Spirit", "eternal-life": "eternal life", "jesus": "Jesus"}
XT = ("<!--XL:topics-->", "<!--/XL:topics-->")
XT_ANCHOR = '<section class="sec" style="padding-top:0"><div class="wrap"><h2 style="font-size:28px;margin:0 0 6px">More Bible stories</h2>'

def story_links():
    """Each story page links to the verse-topic pages for its themes, between XL:topics markers above "More Bible
    stories". cross_links() then adds the link back from those topic pages."""
    changed = []
    for slug, topics in STORY_TOPICS.items():
        f = os.path.join(SITE, "stories", slug, "index.html")
        if not os.path.exists(f): continue
        live = [t for t in topics if os.path.exists(os.path.join(SITE, "verses", "bible-verses-about-" + t, "index.html"))]
        if not live: continue
        links = " · ".join(f'<a href="/verses/bible-verses-about-{t}/">{html.escape(TOPIC_LABEL.get(t, t.replace("-", " ")))}</a>' for t in live)
        block = (f'{XT[0]}<section class="sec" style="padding:0 0 30px"><div class="wrap" style="max-width:820px">'
                 f'<p style="margin:0"><strong>Bible verses about:</strong> {links}</p></div></section>{XT[1]}')
        x = open(f, encoding="utf-8").read()
        if XT[0] in x: y = re.sub(re.escape(XT[0]) + ".*?" + re.escape(XT[1]), lambda m: block, x, flags=re.S)
        elif x.count(XT_ANCHOR) == 1: y = x.replace(XT_ANCHOR, block + XT_ANCHOR)
        else: continue
        if y != x:
            open(f, "w", encoding="utf-8").write(y); changed.append(f"/stories/{slug}/")
    return changed

XL = ("<!--XL:related-->", "<!--/XL:related-->")
XL_ANCHOR = '<section class="sec" style="padding-top:0"><div class="wrap"><div class="more2">'

def cross_links():
    """Internal links (TW, Dec 18 2026): prayer and story pages already link to verse-topic pages; this adds the link
    back, so each "Bible verses about X" page points at the prayers and stories that cite it. Written between XL
    markers just above the "Popular verses" block; rerunning replaces the block, never duplicates it."""
    import glob
    back = {}
    for kind in ("prayers", "stories"):
        for f in sorted(glob.glob(os.path.join(SITE, kind, "*", "index.html"))):
            u = "/" + os.path.relpath(os.path.dirname(f), SITE).replace(os.sep, "/") + "/"
            main_html = re.search(r"<main[^>]*>(.*)</main>", open(f, encoding="utf-8").read(), re.S)
            for t in dict.fromkeys(re.findall(r'href="(/verses/bible-verses-about-[a-z0-9-]+/)"', main_html.group(1) if main_html else "")):
                back.setdefault(t, []).append(u)
    changed = []
    for t, sources in sorted(back.items()):
        f = os.path.join(SITE, t.strip("/"), "index.html")
        if not os.path.exists(f): continue
        x = open(f, encoding="utf-8").read()
        links = " · ".join(f'<a href="{u}">{html.escape(title_of(u))}</a>' for u in sources[:8])
        block = (f'{XL[0]}<section class="sec" style="padding:0 0 30px"><div class="wrap" style="max-width:820px">'
                 f'<p style="margin:0"><strong>Pray and read more:</strong> {links}</p></div></section>{XL[1]}')
        if XL[0] in x: y = re.sub(re.escape(XL[0]) + ".*?" + re.escape(XL[1]), lambda m: block, x, flags=re.S)
        elif x.count(XL_ANCHOR) == 1: y = x.replace(XL_ANCHOR, block + XL_ANCHOR)
        else: continue
        if y != x:
            open(f, "w", encoding="utf-8").write(y); changed.append(t)
    return changed

def update_sitemap(paths):
    exec(open(os.path.join(T, "sitemap_dates.py")).read(), globals())
    hp = os.path.join(SITE, "_news", "page_hashes.json"); store = json.load(open(hp)) if os.path.exists(hp) else {}
    sm_p = os.path.join(SITE, "sitemap.xml"); sm = open(sm_p).read()
    for u in paths:
        h = _main_hash(os.path.join(SITE, u.lstrip("/"), "index.html"))
        prev = store.get(u)
        if not (prev and prev.get("hash") == h): store[u] = {"hash": h, "lastmod": TODAY}
        line = f"  <url><loc>{BASE}{u}</loc><lastmod>{store[u]['lastmod']}</lastmod></url>\n"
        pat = re.compile(r"  <url><loc>" + re.escape(BASE + u) + r"</loc><lastmod>[^<]*</lastmod></url>\n")
        sm = pat.sub(lambda m: line, sm) if pat.search(sm) else sm.replace("</urlset>", line + "</urlset>")
    open(sm_p, "w").write(sm); json.dump(store, open(hp, "w"), indent=0, sort_keys=True)

def run():
    urls = re.findall(r"<loc>" + re.escape(BASE) + r"([^<]*)</loc>", open(os.path.join(SITE, "sitemap.xml")).read())
    em, n = entity_map(urls)
    sm = site_map(urls)
    linked = story_links()
    linked += cross_links()
    update_sitemap([sm, em] + linked)
    print(f"site map: {len(urls)} URLs read; entity map: {n} entities; pages given cross links: {len(linked)}")

if __name__ == "__main__": run()
