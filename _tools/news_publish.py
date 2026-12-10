#!/usr/bin/env python3
"""UpVerse archaeology news publisher (runs inside the upversebible.github.io repo, no other files needed).

Usage:  python3 _tools/news_publish.py           # render news pages, Ark updates, hub 'Latest' block, homepage 'Latest Biblical Discoveries', sitemap
Inputs: _news/articles/<slug>.json (status: draft|published|scheduled), _news/ark_updates.json
Only items with status "published" (or "scheduled" with publish_on <= today) are rendered.
Never set an item to published without the editor's approval in the UpVerse editorial dashboard.
"""
import os, re, json, html, datetime
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(SITE, "_tools")
exec(open(os.path.join(T, "theme.py")).read())
exec(open(os.path.join(T, "arch_data.py")).read())
KJVQ = json.load(open(os.path.join(SITE, "search", "kjv.json")))
REDQ = json.load(open(os.path.join(T, "red.json")))
def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}
def appbox():
    return f"""<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Hear the whole Bible read aloud</h2>
<p style="margin:8px 0 0;max-width:560px">UpVerse is a free KJV Bible app for iPhone: a daily verse, Lock Screen widgets, and every chapter read aloud by Michael, with each verse highlighted. No ads.</p></div>
<a class="btn" href="{APP}">Get UpVerse on the App Store</a></div></div></section>"""
def write(path, s):
    os.makedirs(f"{SITE}{path}", exist_ok=True)
    open(f"{SITE}{path}index.html", "w").write(s)
urls = []
exec(open(os.path.join(T, "news_build.py")).read())
arts = build_news()

def patch(rel, start, end, inner):
    p = os.path.join(SITE, rel); s = open(p).read()
    i, j = s.index(start), s.index(end) + len(end)
    open(p, "w").write(s[:i] + start + inner + end + s[j:])
patch("biblical-archaeology/index.html", "<!--LATEST-->", "<!--/LATEST-->", latest_block(arts)[len("<!--LATEST-->"):-len("<!--/LATEST-->")])
patch("index.html", "<!--HOME-NEWS-->", "<!--/HOME-NEWS-->", home_news_block(arts)[len("<!--HOME-NEWS-->"):-len("<!--/HOME-NEWS-->")])
patch("biblical-archaeology/noahs-ark-discovery/index.html", "<!--ARK-UPDATES-->", "<!--/ARK-UPDATES-->", ark_updates_html())

# BSB is the default edition (TW, Dec 7-8 2026): re-apply it to the pages just written, BEFORE the sitemap
# compares page hashes (otherwise every page looks changed and the BSB quotes disappear from news pages).
import subprocess, sys as _sys
subprocess.run([_sys.executable, "-I", os.path.join(T, "add_bsb_quotes.py")], cwd=SITE, check=True, capture_output=True)
subprocess.run([_sys.executable, os.path.join(SITE, "_sitebuild", "bsb_default.py")], cwd=SITE, check=True, capture_output=True)
exec(open(os.path.join(T, "sitemap_dates.py")).read())
_all = sitemap_urls(SITE, BASE)
for u in urls + ["/", "/biblical-archaeology/", "/biblical-archaeology/noahs-ark-discovery/"]:
    if u not in _all: _all.append(u)
_changed = write_sitemap(SITE, BASE, _all, TODAY)
import runpy; runpy.run_path(os.path.join(T, "ld_enrich.py"), run_name="ld_enrich")["run"]()   # complete Article data site-wide
print(f"published articles: {len(arts)}; ark updates: {len(load_ark_updates())}; pages written: {len(urls)}; sitemap pages with changed content: {_changed}")
