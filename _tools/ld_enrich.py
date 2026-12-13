#!/usr/bin/env python3
"""Completes Article / NewsArticle structured data on every published page, without inventing anything:
  publisher  -> the site's Organization (@id https://upversebible.com/#organization, defined on the homepage)
  author     -> the UpVerse Bible editorial team (Organization) when missing
  image      -> the page's own og:image when missing
  datePublished -> only for pages first seen on or after 2026-12-04 (_news/page_dates.json); older pages get none,
                   because the repo history does not show when they were really first published
  dateModified  -> the page's sitemap <lastmod> (changes only when main content changes)
SEO standard (TW, Dec 9 2026, same as Americas BodyCam):
  author     -> a bare {"name": "UpVerse"} author is upgraded to the editorial team with its /about/ url
  byline     -> a visible "By the UpVerse Bible editorial team · Updated <date>" line under the H1 of every
                Article page that doesn't already show one (news pages already do)
  hubs       -> CollectionPage + ItemList + BreadcrumbList on the section hub pages that had no structured data
  news sitemap -> /news-sitemap.xml with archaeology news from the last two days, listed in robots.txt
Other fields that already exist are never changed. Run after a full build or the news publisher:
  python3 -I _tools/ld_enrich.py
"""
import os, re, json, glob, datetime, html
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://upversebible.com"
ORG = {"@id": f"{BASE}/#organization"}
AUTHOR = {"@type": "Organization", "name": "UpVerse Bible Editorial Team", "url": f"{BASE}/about/"}
TYPES = {"Article", "NewsArticle", "BlogPosting"}

def run(paths=None):
    """paths: optional site paths ("/verses/x/") to enrich only those pages; default = every page."""
    today = datetime.date.today().isoformat()
    dp = os.path.join(SITE, "_news", "page_dates.json")
    first = json.load(open(dp)) if os.path.exists(dp) else {}
    sm = open(os.path.join(SITE, "sitemap.xml")).read()
    lastmod = dict(re.findall(r"<loc>" + re.escape(BASE) + r"([^<]*)</loc><lastmod>([^<]*)</lastmod>", sm))
    changed = 0
    files = ([os.path.join(SITE, p.strip("/"), "index.html") for p in paths] if paths is not None
             else glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True))
    for f in files:
        if not os.path.exists(f): raise FileNotFoundError(f"ld_enrich: {f} does not exist")
        rel = "/" + os.path.relpath(os.path.dirname(f), SITE).replace(os.sep, "/") + "/"
        rel = "/" if rel in ("/./", "//") else rel
        if rel.startswith("/_"): continue
        t = open(f, encoding="utf-8").read()
        if '"Article"' not in t and '"NewsArticle"' not in t and '"BlogPosting"' not in t: continue
        if rel not in first:   # a page's own datePublished wins over "first seen today" (news published by another tool)
            dpm = re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})', t)
            first[rel] = dpm.group(1) if dpm else today
        og = re.search(r'<meta property="og:image" content="([^"]+)"', t)
        def fix(m):
            raw = m.group(2)
            try: data = json.loads(raw.replace("\\u003c", "<"))
            except Exception: return m.group(0)
            nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
            touched = False
            for n in nodes:
                if isinstance(n, dict) and n.get("@type") in TYPES:
                    for k, v in (("publisher", ORG), ("author", AUTHOR), ("datePublished", first[rel] if first[rel] >= "2026-12-04" else None),
                                 ("dateModified", lastmod.get(rel, first[rel])), ("image", [og.group(1)] if og else None)):
                        if v is not None and k not in n: n[k] = v; touched = True
                    if "mainEntityOfPage" not in n: n["mainEntityOfPage"] = BASE + rel; touched = True
                    a = n.get("author")
                    if isinstance(a, dict) and a.get("name") == "UpVerse" and not a.get("url"):
                        n["author"] = AUTHOR; touched = True
            if not touched: return m.group(0)
            return m.group(1) + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + m.group(3)
        t2 = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix, t, flags=re.S)
        t2 = add_byline(t2, lastmod.get(rel))
        if t2 != t: open(f, "w", encoding="utf-8").write(t2); changed += 1
    json.dump(first, open(dp, "w"), indent=0, sort_keys=True)
    print("pages with completed Article data:", changed)
    if paths is None:
        print("hub pages given list markup:", enrich_hubs())
    print("news sitemap URLs:", write_news_sitemap(first))
    print("llms.txt sections:", write_llms_txt())

# llms.txt (TW, Dec 13 2026, from the Claude SEO checklist; see _ai/playbooks/SEO_CHECKS.md): a plain map of the site
# for AI assistants. Optional and unproven for ranking, but free. Lists only pages that exist.
LLMS_SECTIONS = [
    ("The Bible, Live", "the-bible-live", "24/7 shared-clock audio Bible: everyone hears the same verse at the same moment"),
    ("Read the Bible", "bible", "every chapter online, Berean Standard Bible (default) and King James Version"),
    ("Audio Bible", "audio-bible", "free audio Bible, no ads"),
    ("Verse of the Day", "verse-of-the-day", "a daily verse with art"),
    ("The Story of Eternity", "story-of-eternity", "interactive Bible timeline: 147 events in 12 eras"),
    ("Bible timeline", "bible-timeline", "the Bible in chronological order"),
    ("Life of Jesus", "life-of-jesus", "the events of Jesus's life in order"),
    ("Prophecies about Jesus", "prophecies-about-jesus", "Old Testament prophecies and their fulfillment"),
    ("Bible prophecies", "bible-prophecies", "prophecies and fulfillments"),
    ("People of the Bible", "people-of-the-bible", "who's who in Scripture"),
    ("Places of the Bible", "places-of-the-bible", "biblical places"),
    ("Biblical archaeology", "biblical-archaeology", "finds that touch the biblical text"),
    ("Archaeology news", "archaeology-news", "new biblical archaeology discoveries"),
    ("Bible reading plan", "bible-reading-plan", "read the Bible in a year"),
    ("Prayers", "prayers", "prayers from Scripture"),
    ("Stories", "stories", "Bible stories"),
    ("Verses by topic", "verses", "Bible verses by topic"),
    ("The UpVerse app", "app", "free iPhone app: scroll Bible verses instead of reels"),
    ("About", "about", "who makes UpVerse"),
]
def write_llms_txt():
    rows = [f"- [{name}]({BASE}/{slug}/): {what}" for name, slug, what in LLMS_SECTIONS
            if os.path.exists(os.path.join(SITE, slug, "index.html"))]
    body = ("# UpVerse Bible\n\n> Read and listen to the Bible free online, with no ads: the full Berean Standard Bible and King James "
            "Version, a 24/7 live audio Bible (The Bible, Live), daily verses, timelines, prophecies, archaeology and the "
            "UpVerse iPhone app.\n\n## Sections\n\n" + "\n".join(rows) + "\n")
    open(os.path.join(SITE, "llms.txt"), "w", encoding="utf-8").write(body)
    return len(rows)

MONTHS = ["January","February","March","April","May","June","July","August","September","October","November","December"]
def nice(d):
    try: y, m, dd = (int(x) for x in d[:10].split("-")); return f"{MONTHS[m-1]} {dd}, {y}"
    except Exception: return ""

def add_byline(t, modified):
    """Visible byline under the first H1 (Google: show who wrote it and when). Skips pages that already credit the team."""
    if "uv-byline" in t or re.search(r"By the UpVerse Bible editorial team", t, re.I): return t
    upd = f' · Updated <time datetime="{modified}">{nice(modified)}</time>' if modified and nice(modified) else ""
    line = (f'<p class="uv-byline" style="font-size:15px;color:var(--muted);margin:6px 0 14px">By '
            f'<a href="/about/" style="color:inherit">the UpVerse Bible editorial team</a>{upd}</p>')
    return re.sub(r"(<h1[^>]*>.*?</h1>)", lambda m: m.group(1) + line, t, count=1, flags=re.S)

HUBS = {"/devotional/": "Daily Bible devotionals", "/verses/": "Popular Bible verses", "/archaeology-news/": "Biblical archaeology news",
        "/bible-timeline/": "Bible timeline", "/people-of-the-bible/": "People of the Bible", "/places-of-the-bible/": "Places of the Bible",
        "/bible-prophecies/": "Bible prophecies", "/life-of-jesus/": "Life of Jesus", "/prayers/": "Prayers from the Bible",
        "/stories/": "Bible stories", "/biblical-archaeology/": "Biblical archaeology"}
def enrich_hubs():
    n = 0
    for hub, name in HUBS.items():
        f = os.path.join(SITE, hub.strip("/"), "index.html")
        if not os.path.exists(f): continue
        t = open(f, encoding="utf-8").read()
        if '"ItemList"' in t or "</head>" not in t: continue
        body = t.split("<body", 1)[-1]
        seen, items = set(), []
        for href in re.findall(r'href="(' + re.escape(hub) + r'[a-z0-9-]+/)"', body):
            if href not in seen: seen.add(href); items.append(href)
        if not items: continue
        title = re.search(r"<title>(.*?)</title>", t, re.S)
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": (title.group(1).split(" | ")[0] if title else name),
               "url": BASE + hub, "isPartOf": {"@id": f"{BASE}/#website"}, "publisher": ORG,
               "mainEntity": {"@type": "ItemList", "numberOfItems": len(items),
                              "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": BASE + u} for i, u in enumerate(items[:100])]}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                  {"@type": "ListItem", "position": 2, "name": name, "item": BASE + hub}]}]
        tag = "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("<", "\\u003c") + "</script>" for x in ld)
        open(f, "w", encoding="utf-8").write(t.replace("</head>", tag + "</head>", 1)); n += 1
    return n

def write_news_sitemap(first):
    """Google News sitemap: archaeology news articles first published in the last two days (Google's rule)."""
    cut = (datetime.date.today() - datetime.timedelta(days=2)).isoformat()
    rows = []
    news = [(rel, d) for rel, d in sorted(first.items(), key=lambda kv: kv[1], reverse=True)
            if rel.startswith("/archaeology-news/") and rel != "/archaeology-news/"
            and os.path.exists(os.path.join(SITE, rel.strip("/"), "index.html"))]
    recent = [x for x in news if x[1] >= cut]
    # Google rejects an empty news sitemap ("Missing XML tag"), so with nothing new it lists the latest
    # article; Google simply ignores news entries older than two days.
    for rel, d in (recent or news[:1]):
        f = os.path.join(SITE, rel.strip("/"), "index.html")
        t = open(f, encoding="utf-8").read()
        h = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
        title = html.unescape(re.sub(r"<[^>]+>", "", h.group(1))).strip() if h else rel   # unescape first, or &#x27; is escaped twice
        esc = lambda x: x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        rows.append(f"<url><loc>{BASE}{rel}</loc><news:news><news:publication><news:name>UpVerse Bible</news:name>"
                    f"<news:language>en</news:language></news:publication><news:publication_date>{d}</news:publication_date>"
                    f"<news:title>{esc(title)}</news:title></news:news></url>")
    open(os.path.join(SITE, "news-sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n' + "\n".join(rows) + ("\n" if rows else "") + "</urlset>\n")
    rb = os.path.join(SITE, "robots.txt")
    r = open(rb).read()
    if "news-sitemap.xml" not in r:
        open(rb, "w").write(r.rstrip("\n") + f"\nSitemap: {BASE}/news-sitemap.xml\n")
    return len(recent)

if __name__ == "__main__": run()
