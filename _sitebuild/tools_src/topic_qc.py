#!/usr/bin/env python3
"""Quality checks for the topic pages (_tools/topics_data.py). Exit code 1 on any failure.
  python3 -I _tools/topic_qc.py
Checks: every page exists; every internal href/src resolves to a repo file; every quoted verse equals search/kjv.json
word for word; sitemap lists only existing files and every new page; analytics block present; no duplicate slugs;
title <= 60 chars ending "| UpVerse Bible"; meta description <= 155; canonical URL; 8-12 verses; 3 related links."""
import os, re, json, html, sys
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(SITE, "_tools", "topics_data.py")).read())
K = json.load(open(os.path.join(SITE, "search", "kjv.json")))
BN = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings","1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Solomon","Isaiah","Jeremiah","Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah","Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians","Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter","1 John","2 John","3 John","Jude","Revelation"]
BI = {n.lower(): i for i, n in enumerate(BN)}; BI["psalm"] = 18
fails = []; nverses = 0
def fail(m): fails.append(m)
def full_slug(k): return k if "bible-verses" in k else f"bible-verses-about-{k}"
def resolves(h):
    p = h.split("#")[0].split("?")[0]
    if not p.startswith("/") or p.startswith("//"): return True
    f = os.path.join(SITE, p.lstrip("/"))
    return os.path.isfile(f) or os.path.isfile(os.path.join(f, "index.html"))

slugs = [full_slug(e[0]) for e in NEW_TOPICS]
if len(set(slugs)) != len(slugs): fail("duplicate slugs")
sm = open(os.path.join(SITE, "sitemap.xml")).read()
locs = re.findall(r"<loc>https://upversebible\.com([^<]*)</loc>", sm)
if len(set(locs)) != len(locs): fail("duplicate sitemap entries")
for u in locs:
    if not os.path.isfile(os.path.join(SITE, u.lstrip("/"), "index.html")): fail(f"sitemap lists missing page {u}")
idx = open(os.path.join(SITE, "verses", "index.html")).read()
for (k, lab, h1, intro, refs, rel), s in zip(NEW_TOPICS, slugs):
    f = os.path.join(SITE, "verses", s, "index.html")
    if not os.path.isfile(f): fail(f"missing {s}"); continue
    t = open(f).read()
    if f"/verses/{s}/" not in locs: fail(f"{s} not in sitemap")
    if f'href="/verses/{s}/"' not in idx: fail(f"{s} not on /verses/ index")
    ti = html.unescape(re.search(r"<title>([^<]*)</title>", t).group(1))
    if len(ti) > 60 or not ti.endswith("| UpVerse Bible"): fail(f"{s} title {len(ti)}: {ti}")
    d = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', t).group(1))
    if len(d) > 155: fail(f"{s} description {len(d)}")
    if f'<link rel="canonical" href="https://upversebible.com/verses/{s}/">' not in t: fail(f"{s} canonical")
    if t.count("<!--UPV-ANALYTICS-->") != 1 or "<!--/UPV-ANALYTICS-->" not in t: fail(f"{s} analytics block")
    if not 8 <= len(refs) <= 12: fail(f"{s} has {len(refs)} verses")
    if len(rel) != 3: fail(f"{s} related count")
    for x in rel:
        if f'href="/verses/{full_slug(x)}/"' not in t: fail(f"{s} related link {x}")
    if 'href="/the-bible-live/"' not in t or "apps.apple.com" not in t: fail(f"{s} Bible Live / app CTA")
    for h in re.findall(r'(?:href|src|data-src)="([^"]+)"', t):
        if not resolves(h): fail(f"{s} broken internal link {h}")
    cards = re.findall(r'<article class="vcard".*?</article>', t, re.S)
    if len(cards) != len(refs): fail(f"{s} card count")
    for r, card in zip(refs, cards):
        name, cv = r.rsplit(" ", 1); c, v = cv.split(":"); a, _, b = v.partition("-")
        bi, c = BI[name.lower()], int(c); vs = list(range(int(a), int(b or a) + 1))
        got = [html.unescape(re.sub(r"<[^>]+>", "", x)) for x in re.findall(r"<sup>\d+</sup><span>(.*?)</span>(?= <sup>|</blockquote>)", card, re.S)]
        want = [K[bi][c-1][x-1] for x in vs]
        nums = [int(n) for n in re.findall(r"<sup>(\d+)</sup>", card)]
        if got != want or nums != vs: fail(f"{s} verse text mismatch {r}")
        if f'href="/bible/{"revelation-of-john" if bi == 65 else BN[bi].lower().replace(" ", "-")}/{c}/#v{vs[0]}"' not in card: fail(f"{s} chapter link {r}")
        if "data-src=" not in card and not re.search(r'<a class="lbtn" href="/bible/[^"]+/\d+/#v\d+">', card): fail(f"{s} no audio {r}")
        nverses += 1
print(f"pages: {len(slugs)}  verse cards checked: {nverses}  sitemap urls: {len(locs)}  failures: {len(fails)}")
for m in fails[:50]: print("FAIL", m)
sys.exit(1 if fails else 0)
