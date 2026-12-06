#!/usr/bin/env python3
"""Topic pages: "Bible verses about <topic>" (data in _tools/topics_data.py; release 1 = 12 topics).
  python3 -I _tools/topic_pages.py            # render pages (existing clips reused; otherwise the verse links to its chapter audio), /verses/ index block, sitemap, structured data
  python3 -I _tools/topic_pages.py --audio    # also cut any missing verse clips (/audio/t-<ref>.m4a) from the
                                              # chapter recordings (needs ffmpeg, network and books_audio.json)
Same markup as the original topic pages (site.py "topic pages"): KJV text from search/kjv.json with red letters,
one Listen button per verse, a link to each verse in the chapter reader. Safe to run repeatedly; also run by the full build.
"""
import os, re, sys, json, html, datetime, subprocess
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(SITE, "_tools")
exec(open(os.path.join(T, "theme.py")).read())
KJVQ = json.load(open(os.path.join(SITE, "search", "kjv.json")))
REDQ = json.load(open(os.path.join(T, "red.json")))
exec(open(os.path.join(T, "news_build.py")).read())   # nref, _bslug, BOOKNAMES
exec(open(os.path.join(T, "topics_data.py")).read())  # NEW_TOPICS
TODAY = datetime.date.today().isoformat()
AUDIO_RAW = "https://raw.githubusercontent.com/upversebible/upverse-audio/main/"
TIMINGS = os.environ.get("UPV_BOOKS_AUDIO", "/home/claude/upverse/UpVerse/Resources/Data/books_audio.json")
MARK = ("<!--TP:more-topics-->", "<!--/TP:more-topics-->")

def full_slug(k): return k if "bible-verses" in k else f"bible-verses-about-{k}"
def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def disp(r): return re.sub(r"^Psalms ", "Psalm ", r)          # site style: "Psalm 23:1"
def bdir(b): return "revelation-of-john" if b == 65 else _bslug(b)
def chap_link(r):
    b, c, vs = nref(r); return f"/bible/{bdir(b)}/{c}/#v{vs[0]}"
def count_label(refs):
    """'10 verses' only when every card is a single verse; ranges make it '10 passages'."""
    return f"{len(refs)} {'passages' if any(re.search(r':\d+\s*[-–,]', r) for r in refs) else 'verses'}"
def write(path, s):
    os.makedirs(f"{SITE}{path}", exist_ok=True); open(f"{SITE}{path}index.html", "w").write(s)

def vtext(b, c, v):   # same red-letter markup as site.py vhtml()
    t = KJVQ[b][c-1][v-1]; rd = REDQ.get(f"{b}_{c}_{v}")
    if rd is None: return html.escape(t)
    if rd == 1: return f'<span class="r">{html.escape(t)}</span>'
    return "".join(f'<span class="r">{html.escape(x)}</span>' if red else html.escape(x) for x, red in rd)
def quote(r):
    b, c, vs = nref(r)
    return '<blockquote class="kjv">' + " ".join(f"<sup>{v}</sup><span>{vtext(b, c, v)}</span>" for v in vs) + "</blockquote>"

# ---------- audio: reuse an existing clip, or cut one from the chapter recording ----------
_TIM, _TIMB = None, None
def cut_clip(r, out):
    global _TIM, _TIMB
    if _TIM is None:
        _TIM = json.load(open(TIMINGS)); _TIMB = json.load(open(os.path.join(SITE, "_sitebuild", "kjv3b_timings.json")))
    b, c, vs = nref(r); key = f"{b}_{c}"
    t, src = (_TIMB[key], f"{AUDIO_RAW}kjv3b/b{b}_c{c}.m4a") if key in _TIMB else (_TIM[key], f"{AUDIO_RAW}kjv3/b{b}_c{c}.m4a")
    s = t[vs[0]-1]; cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, s - 0.05)}"]
    if vs[-1] < len(t): cmd += ["-to", f"{t[vs[-1]]}"]          # last verse of the chapter: play to the end
    cmd += ["-i", src, "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", out + ".tmp.m4a"]
    subprocess.run(cmd, check=True); os.rename(out + ".tmp.m4a", out)
def audio_for(r, make=False):
    s = slugify(disp(r))
    for pre in ("t-", "tl-", "lj-", ""):
        if os.path.exists(f"{SITE}/audio/{pre}{s}.m4a"): return f"/audio/{pre}{s}.m4a"
    if make:
        cut_clip(r, f"{SITE}/audio/t-{s}.m4a"); return f"/audio/t-{s}.m4a"
    return None

# ---------- names of the pages a topic can link to ----------
def existing_rows():
    """(slug, label) of the original topic rows and (slug, ref) of the popular verse rows on /verses/."""
    t = open(f"{SITE}/verses/index.html").read()
    t = re.sub(re.escape(MARK[0]) + ".*?" + re.escape(MARK[1]), "", t, flags=re.S)
    a = t.find("What’s on your heart?"); p = t.find("<h2>Popular verses</h2>", a); e = t.find("</ul>", p)
    row = r'<li><a href="/verses/([^/"]+)/"[^>]*><b>([^<]+)</b>'
    return re.findall(row, t[a:p]), re.findall(row, t[p:e])
OLD_TOPICS, POPULAR = existing_rows()
NAME = {s: f"Bible verses about {l[0].lower() + l[1:] if not l.startswith('God') else l}" for s, l in OLD_TOPICS}
NAME.update({"bible-verses-about-trust": "Bible verses about trusting God",
             "christmas-bible-verses": "Christmas Bible verses", "new-year-bible-verses": "New Year Bible verses"})
for k, lab, h1, *_ in NEW_TOPICS: NAME[full_slug(k)] = h1

def titlecase(s):
    small = {"the", "of", "and", "for", "in", "a", "an", "to", "on", "at"}
    return " ".join(w if (i and w in small) else w[0].upper() + w[1:] for i, w in enumerate(s.split()))
def page_title(h1):
    t = f"{titlecase(h1)} (KJV) | UpVerse Bible"
    return t if len(t) <= 60 else f"{titlecase(h1)} | UpVerse Bible"
def mid(h1):
    w = h1.split()[0]
    return h1 if w in ("Bible", "Easter", "Thanksgiving", "Christmas", "New") else h1[0].lower() + h1[1:]
def page_desc(h1, refs):
    n, m = len(refs), mid(h1)
    for d in (f"{n} {m} from the King James Version, including {disp(refs[0])} and {disp(refs[1])}. Read them or listen free.",
              f"{n} {m} from the King James Version, including {disp(refs[0])}. Read them or listen free.",
              f"{n} {m} from the King James Version. Read them or listen free."):
        if len(d) <= 155: return d
    return d[:154] + "…"

def morelinks():
    a = "".join(f'<li><a href="/verses/{s}/">{html.escape(r)}</a></li>' for s, r in POPULAR)
    t = "".join(f'<li><a href="/verses/{s}/">{s.replace("bible-verses-about-", "").replace("-", " ").capitalize()}</a></li>' for s, _ in OLD_TOPICS)
    return ('<section class="sec" style="padding-top:0"><div class="wrap"><div class="more2"><div><h2>Popular verses</h2><ul class="cols">' + a + '</ul></div>'
            '<div><h2>Verses by topic</h2><ul class="cols">' + t + '</ul></div></div><p style="margin:22px 0 0"><a href="/verses/">All Bible verses &rarr;</a></p></div></section>')

def appbox():
    return f"""<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Hear the whole Bible read aloud</h2>
<p style="margin:8px 0 0;max-width:560px">UpVerse is a free KJV Bible app for iPhone: a daily verse, Lock Screen widgets, and every chapter read aloud by Michael, an AI voice, with each verse highlighted. No ads.</p></div>
<a class="btn" href="{APP}">Get UpVerse on the App Store</a></div></div></section>"""

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

def render(entry, make_audio=False):
    k, label, h1, intro, refs, related = entry
    slug = full_slug(k); path = f"/verses/{slug}/"
    title, desc = page_title(h1), page_desc(h1, refs)
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": title.rsplit(" | ", 1)[0], "description": desc, "inLanguage": "en", "mainEntityOfPage": BASE + path},
        crumbs_ld([("Bible verses", "/verses/"), (h1, path)])]}).replace("<", "\\u003c")
    s = head(title, desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="verses")
    s += (f'<section class="sec" style="padding-bottom:20px"><div class="wrap" style="max-width:820px"><span class="pill">King James Version</span>'
          f'<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">{html.escape(h1)}</h1><p class="lead">{html.escape(intro)} Listen to available verse recordings, or open a passage in the chapter reader to hear the chapter. '
          f'You can also <a href="/the-bible-live/">listen to the KJV Bible live, 24/7</a>.</p><div class="vtools">{size_ctl()}<span class="muted">{count_label(refs)} · King James Version</span></div></div></section>')
    s += '<section style="padding:6px 0 30px"><div class="wrap vlist">'
    for r in refs:
        d = disp(r); u = chap_link(r); a = audio_for(r, make_audio); b, c, _ = nref(r)
        listen = (listen_btn(a, d, by=False) if a else
                  f'<a class="lbtn" href="{u}"><span class="pi">{PLAY_SVG}</span><span>Read &amp; listen to {html.escape(disp(f'{BOOKNAMES[b]} {c}'))}</span></a>')
        s += (f'<article class="vcard" id="{slugify(d)}"><div class="vh"><h2><a href="{u}">{html.escape(d)}</a></h2><a class="ctx" href="{u}">Read in context →</a></div>'
              f'<div class="scripture">{quote(r)}</div><div class="vtools">{listen}</div></article>')
    s += '</div></section>'
    rel = "".join(f'<a href="/verses/{full_slug(x)}/">{html.escape(NAME[full_slug(x)])}</a>' for x in related)
    rel += "".join(f'<a href="{u}">{html.escape(n)}</a>' for n, u in globals().get("EXTRA_LINKS", {}).get(k, []))
    s += (f'<section class="sec" style="padding-top:0;padding-bottom:20px"><div class="wrap" style="max-width:820px"><h2>Related topics</h2><p class="links">{rel}'
          '<a href="/the-bible-live/">The Bible, Live: KJV read aloud 24/7</a></p></div></section>')
    s += morelinks() + appbox() + footer()
    write(path, s)
    return path

def index_block():
    rows = sorted(NEW_TOPICS, key=lambda e: e[1].lower())
    li = "".join(f'<li><a href="/verses/{full_slug(k)}/" data-n="{html.escape((lab + " " + h1).lower())}"><b>{html.escape(lab)}</b>'
                 f'<span>{count_label(refs)}, with audio</span></a></li>' for k, lab, h1, _, refs, _ in rows)
    blk = f'{MARK[0]}<h2>More topics, A to Z</h2><ul class="rows tf">{li}</ul>{MARK[1]}'
    f = f"{SITE}/verses/index.html"; t = open(f).read()
    t0 = re.sub(re.escape(MARK[0]) + ".*?" + re.escape(MARK[1]), "", t, flags=re.S)
    i = t0.find("<h2>Popular verses</h2>")
    if i < 0: raise SystemExit("verses index: anchor <h2>Popular verses</h2> not found")
    t2 = t0[:i] + blk + t0[i:]
    if t2 != t: open(f, "w").write(t2)

def update_sitemap(paths):
    """Add/refresh only these paths in sitemap.xml and _news/page_hashes.json (lastmod moves only when a page's
    main content changed), so a standalone run never re-dates unrelated pages. A full build's write_sitemap agrees."""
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

def run(make_audio=False):
    slugs = [full_slug(e[0]) for e in NEW_TOPICS]
    dup = {s for s in slugs if slugs.count(s) > 1} | (set(slugs) & {s for s, _ in OLD_TOPICS})
    if dup: raise SystemExit(f"duplicate topic slugs: {sorted(dup)}")
    urls = [render(e, make_audio) for e in NEW_TOPICS]
    index_block()
    update_sitemap(urls + ["/verses/"])
    import runpy
    runpy.run_path(os.path.join(T, "ld_enrich.py"), run_name="ld_enrich")["run"](paths=urls)
    print(f"topic pages written: {len(urls)}")

if __name__ == "__main__": run("--audio" in sys.argv)
