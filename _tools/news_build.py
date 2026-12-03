# Archaeology news + Noah's Ark updates. Shared by sitebuild (site.py) and the standalone
# publisher (_tools/news_publish.py in the site repo). Needs: SITE, BASE, html, json, os, head, header,
# footer, appbox, crumbs_ld, write, urls, KJVQ (66 books of verses), REDQ (red-letter map), EVIDENCE.
import glob as _glob, datetime as _dt
NEWS = f"{SITE}/_news"
TODAY = _dt.date.today().isoformat()
BOOKNAMES = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Solomon","Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians","Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter","1 John","2 John","3 John","Jude","Revelation"]
_BN = {n.lower(): i for i, n in enumerate(BOOKNAMES)}; _BN["psalm"] = 18; _BN["song of songs"] = 21
def _bslug(i): return BOOKNAMES[i].lower().replace(" ", "-")
def nref(r):
    """'John 9:7' or 'Genesis 6:14-16' -> (book index, chapter, [verses])"""
    name, cv = r.rsplit(" ", 1); c, v = cv.split(":")
    a, _, b = v.partition("-"); return _BN[name.lower()], int(c), list(range(int(a), int(b or a) + 1))
def nquote(r):
    b, c, vs = nref(r); out = []
    for v in vs:
        t = KJVQ[b][c-1][v-1]; rd = REDQ.get(f"{b}_{c}_{v}")
        if rd is None: t = html.escape(t)
        elif rd == 1: t = f'<span class="r">{html.escape(t)}</span>'
        else: t = "".join(f'<span class="r">{html.escape(x)}</span>' if red else html.escape(x) for x, red in rd)
        out.append(f"<sup>{v}</sup><span>{t}</span>")
    return f'<blockquote>{" ".join(out)}<cite><a href="/bible/{_bslug(b)}/{c}/#v{vs[0]}">{html.escape(r)} (KJV)</a></cite></blockquote>'

NEWS_EV_COL = {"established": "#1F7A4D", "corroboration": "#1F5F99", "investigation": "#8A6508", "debated": "#7A4FA0", "unverified": "#A04A1F", "discredited": "#9B2C2C"}
VERIFY = {"preliminary": "Preliminary report — not yet peer reviewed", "official": "Official institutional announcement", "peer-reviewed": "Published in a peer-reviewed journal", "confirmed": "Independently confirmed by other researchers"}
NEWS_CSS = """<style>.ebadge{display:inline-block;font:700 13px Inter,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#fff;padding:5px 10px;border-radius:6px;margin:0 8px 6px 0}
.vbadge{display:inline-block;font:600 14px Inter,sans-serif;border:1.5px solid var(--line);padding:5px 10px;border-radius:6px;margin:0 8px 6px 0}
.dates{font-size:15.5px;color:var(--muted);margin:8px 0 14px}.note{border:1px solid var(--line);border-left:5px solid var(--gold);border-radius:10px;padding:12px 16px;background:var(--card);margin:16px 0}
.src li{margin:6px 0}.adslot{display:none}.ncard .nmeta,.feat .nmeta{font-size:14px;color:var(--muted);margin-top:8px}
.flt{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 6px}.flt label{display:flex;flex-direction:column;font:600 14px Inter,sans-serif;gap:4px}
.flt select{min-height:48px;font-size:17px;padding:0 10px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--text)}</style>"""
def nbadge(k): return f'<span class="ebadge" style="background:{NEWS_EV_COL[k]}">{html.escape(EVIDENCE[k][0])}</span>'
def fdate(d): return _dt.date.fromisoformat(d).strftime("%B %-d, %Y")
# Ad placeholder: renders nothing visible and loads no ad code until ads are approved and switched on.
ADS_ON = False
def adslot(name): return f'<div class="adslot" data-ad-slot="{name}" aria-hidden="true"></div>' if not ADS_ON else ""

def load_articles():
    arts = []
    for f in sorted(_glob.glob(f"{NEWS}/articles/*.json")):
        a = json.load(open(f))
        live = a.get("status") == "published" or (a.get("status") == "scheduled" and a.get("publish_on", "9999") <= TODAY)
        if live: arts.append(a)
    return sorted(arts, key=lambda a: a["published"], reverse=True)
def load_ark_updates():
    p = f"{NEWS}/ark_updates.json"
    return [u for u in (json.load(open(p)) if os.path.exists(p) else []) if u.get("status") == "published"]

def article_page(a):
    path = f"/archaeology-news/{a['slug']}/"
    typ = "NewsArticle" if a.get("kind", "news") == "news" else "Article"
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": typ, "headline": a["headline"][:110], "description": a["seo_description"], "datePublished": a["published"], "dateModified": a.get("updated", a["published"]),
         "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse Bible Editorial Team", "url": f"{BASE}/about/"},
         "publisher": {"@id": f"{BASE}/#organization"}, "mainEntityOfPage": f"{BASE}{path}", "citation": [s["url"] for s in a["sources"]],
         **({"image": [a["image"]]} if a.get("image") else {})},
        crumbs_ld([("Biblical Archaeology", "/biblical-archaeology/"), ("Archaeology News", "/archaeology-news/"), (a["headline"][:60], path)])]}).replace("<", "\\u003c")
    s = head(a["seo_title"], a["seo_description"], path, extra=f'<script type="application/ld+json">{ld}</script>\n{NEWS_CSS}\n', image=a.get("image"), ogtype="article") + header(active="explore")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/biblical-archaeology/">Biblical Archaeology</a> › <a href="/archaeology-news/">News</a></p>'
    s += f'<h1 class="h1">{html.escape(a["headline"])}</h1>'
    upd = f' · Updated {fdate(a["updated"])}' if a.get("updated") and a["updated"] != a["published"] else ""
    s += f'<p class="dates">Published {fdate(a["published"])}{upd} · By the UpVerse Bible editorial team</p>'
    s += f'<p>{nbadge(a["evidence"])}<span class="vbadge">{html.escape(VERIFY[a["verification"]])}</span></p>'
    s += f'<p class="lead" style="max-width:none">{html.escape(a["intro"])}</p>'
    if a.get("verification") == "preliminary":
        s += '<div class="note"><strong>Preliminary findings.</strong> This report describes results that have not yet been published in a peer-reviewed journal or independently confirmed. Conclusions may change.</div>'
    for h, paras in a["sections"]:
        s += f'<h2>{html.escape(h)}</h2>' + "".join(f'<p>{html.escape(p)}</p>' for p in paras)
        if h.lower().startswith("what researchers"): s += adslot("article-mid")
    if a.get("verses"):
        s += '<h2>Relevant Bible passages</h2>' + "".join(nquote(r) for r in a["verses"])
    s += '<h2>What the evidence establishes</h2><ul>' + "".join(f'<li>{html.escape(x)}</li>' for x in a["establishes"]) + '</ul>'
    s += '<h2>What remains uncertain</h2><ul>' + "".join(f'<li>{html.escape(x)}</li>' for x in a["uncertain"]) + '</ul>'
    rel = [(f"/bible-timeline/{x}/", t) for x, t in a.get("timeline", [])] + [(f"/people-of-the-bible/{x}/", t) for x, t in a.get("people", [])] + \
          [(f"/bible-prophecies/{x}/", t) for x, t in a.get("prophecies", [])] + [(f"/biblical-archaeology/{x}/", t) for x, t in a.get("discoveries", [])]
    if rel: s += '<h2>Related on UpVerse</h2><p class="links">' + "".join(f'<a href="{u}">{html.escape(t)}</a>' for u, t in rel) + '</p>'
    s += '<h2>Sources</h2><ul class="src">' + "".join(f'<li><a href="{html.escape(x["url"])}" rel="noopener" target="_blank">{html.escape(x["label"])}</a>{" (original announcement or research)" if x.get("original") else ""}</li>' for x in a["sources"]) + '</ul>'
    s += f'<p class="muted">UpVerse Bible reports archaeology news in our own words and links to the original sources. Evidence labels are explained on our <a href="/biblical-archaeology/#labels">Biblical Archaeology</a> page. Spotted an error? <a href="/support/">Tell us</a>.</p>'
    s += adslot("article-end") + '</div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

def news_hub(arts):
    path = "/archaeology-news/"
    s = head("Biblical Archaeology News: Latest Discoveries | UpVerse Bible", "The latest biblical archaeology discoveries and research, reported carefully with sources and clear labels for what is confirmed and what is preliminary.", path, extra=NEWS_CSS) + header(active="explore")
    s += '<section class="sec"><div class="wrap"><p class="crumbs"><a href="/biblical-archaeology/">Biblical Archaeology</a> › News</p><h1 class="h1">Biblical Archaeology News</h1>'
    s += '<p class="lead">New discoveries and research connected to the Bible. Every story is checked against the original announcement or study and labeled by how strong the evidence is.</p>'
    if arts:
        s += '<div class="grid">' + "".join(f'<a class="card ncard" href="/archaeology-news/{a["slug"]}/"><span class="lbl">{html.escape(EVIDENCE[a["evidence"]][0])}</span><strong>{html.escape(a["headline"])}</strong><p>{html.escape(a["intro"][:160].rsplit(" ",1)[0])}…</p><div class="nmeta">{fdate(a["published"])}</div></a>' for a in arts) + '</div>'
    else:
        s += '<p>No news stories have been published yet. We publish only after a story has been checked against its original sources, so updates may be infrequent. Meanwhile, explore <a href="/biblical-archaeology/">established discoveries</a> or follow the <a href="/biblical-archaeology/noahs-ark-discovery/">Noah\'s Ark investigation</a>.</p>'
    s += '</div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

def ark_updates_html():
    ups = sorted(load_ark_updates(), key=lambda u: u["date"])
    if not ups: return ""
    return "".join(f'<li><b>{html.escape(u["label"])}</b>{html.escape(u["text"])}<small class="muted">Added {fdate(u["added"])} · Source: <a href="{html.escape(u["url"])}" rel="noopener" target="_blank">{html.escape(u["source"])}</a></small></li>' for u in ups)

def build_news():
    arts = load_articles()
    for a in arts: article_page(a)
    news_hub(arts)
    return arts

def latest_block(arts):
    """Featured + latest news/updates for the archaeology hub (between LATEST markers)."""
    ups = sorted(load_ark_updates(), key=lambda u: u["added"], reverse=True)
    items = [(a["published"], f'/archaeology-news/{a["slug"]}/', a["headline"], a["evidence"], "News") for a in arts] + \
            [(u["added"], "/biblical-archaeology/noahs-ark-discovery/", "Noah's Ark investigation: " + u["label"], u.get("evidence", "investigation"), "Investigation update") for u in ups]
    items.sort(key=lambda t: t[0], reverse=True)
    s = '<!--LATEST--><h2>Latest discoveries &amp; updates</h2>'
    if items:
        d, u, t, ev, kind = items[0]
        s += f'<a class="card feat" href="{u}"><span class="lbl">Featured · {kind}</span><strong style="font-size:24px">{html.escape(t)}</strong><div class="nmeta">{nbadge(ev)} {fdate(d)}</div></a>'
        if len(items) > 1:
            s += '<div class="grid" style="margin-top:14px">' + "".join(f'<a class="card ncard" href="{u}"><span class="lbl">{kind}</span><strong>{html.escape(t)}</strong><div class="nmeta">{html.escape(EVIDENCE[ev][0])} · {fdate(d)}</div></a>' for d, u, t, ev, kind in items[1:7]) + '</div>'
    else:
        s += ('<a class="card feat" href="/biblical-archaeology/noahs-ark-discovery/"><span class="lbl">Featured · Under investigation</span><strong style="font-size:24px">Has Noah\'s Ark been found?</strong>'
              '<p>The Durupınar site in Turkey: what researchers have found, what scientists dispute, and what to watch for when laboratory results are released.</p></a>')
    s += '<p style="margin-top:12px"><a href="/archaeology-news/">All archaeology news →</a></p><!--/LATEST-->'
    return s
