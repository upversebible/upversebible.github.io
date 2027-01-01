#!/usr/bin/env python3
"""Reading-time cluster (Dec 2026, TW approved "be the source" work):
  /how-long-does-it-take-to-read-the-bible/  stat page, answer first, per-book table from UpVerse's own KJV data
  /bible-reading-time-calculator/            calculator: book or whole Bible + minutes a day -> finish date
Data: _tools/kjv_reading_stats.json ([chapters, verses, words, UpVerse audio seconds] per book).
Rates: Brysbaert (2019) meta-analysis: adults read English non-fiction silently at 238 wpm and aloud at 183 wpm.
  python3 -I _tools/reading_time_pages.py
Adds both pages to the sitemap and a "See also" link on related pages (between <!--XP:rt--> markers). Safe to rerun.
"""
import os, re, json, html, datetime
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(SITE, "_tools")
exec(open(os.path.join(T, "theme.py")).read())
exec(open(os.path.join(T, "news_build.py")).read())   # BOOKNAMES, _bslug
TODAY = datetime.date.today().isoformat()
D = json.load(open(os.path.join(T, "kjv_reading_stats.json")))["rows"]
SILENT, ALOUD = 238, 183
STAT, CALC = "/how-long-does-it-take-to-read-the-bible/", "/bible-reading-time-calculator/"
SRC = "https://doi.org/10.1016/j.jml.2019.104047"
urls = []

def write(path, s):
    os.makedirs(f"{SITE}{path}", exist_ok=True); open(f"{SITE}{path}index.html", "w").write(s)
def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}
def hm(minutes):
    m = int(round(minutes)); h, mm = divmod(m, 60)
    return f"{h} h {mm} min" if h else f"{mm} min"
def bdir(b): return "revelation-of-john" if b == 65 else _bslug(b)
def appbox():
    return f"""<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Listen to the whole Bible, free</h2>
<p style="margin:8px 0 0;max-width:560px">Listen to the BSB or KJV on iPhone with each verse highlighted. Add a free daily verse to your Lock Screen. No ads.</p></div>
<a class="btn" href="{APP}">Get UpVerse on the App Store</a></div></div></section>"""

W = sum(r[2] for r in D); OTW = sum(r[2] for r in D[:39]); NTW = W - OTW
AUD = sum(r[3] for r in D) / 60; OTA = sum(r[3] for r in D[:39]) / 60; NTA = AUD - OTA
SIL, ALD = W / SILENT, W / ALOUD
def ph(minutes): return f"{minutes / 60:.0f}"   # whole hours for prose
# BSB (Barry Hays) chapter lengths in seconds, from The Bible, Live schedule data
_B = json.load(open(os.path.join(SITE, "the-bible-live", "bsb", "data.json")))
BSBA = sum(_B["d"]) / 60; _ot = sum(_B["c"][:39]); BOTA = sum(_B["d"][:_ot]) / 60; BNTA = BSBA - BOTA

LISTEN_Q = "How long does it take to listen to the whole Bible?"
def listen_faq():
    """Short FAQ (SEO test T-20261211-1): answers "how long does it take to listen to the Bible"."""
    ans = (f"About {ph(BSBA)} hours. The Berean Standard Bible read by Barry Hays, the default audio on UpVerse, runs {hm(BSBA)} "
           f"from Genesis to Revelation ({hm(BOTA)} for the Old Testament, {hm(BNTA)} for the New Testament). "
           f"The King James Version read by Michael, an AI voice, runs {hm(AUD)}. "
           f"Listening to the BSB in one year takes about {BSBA / 365:.0f} minutes a day.")
    h = ('<section style="padding:6px 0"><div class="wrap" style="max-width:820px"><div class="card">'
         f'<h2 style="font-size:24px;margin:0 0 10px">{LISTEN_Q}</h2>'
         f'<p style="margin:0 0 8px">{html.escape(ans)}</p>'
         '<p style="margin:0">Every chapter plays free in your browser: start with <a href="/bsb/genesis/1/">Genesis 1 (BSB audio)</a>, '
         'or join <a href="/the-bible-live/">The Bible, Live</a>, which plays the whole Bible aloud around the clock.</p></div></div></section>')
    return h, {"@type": "Question", "name": LISTEN_Q, "acceptedAnswer": {"@type": "Answer", "text": ans}}

def page_stat():
    path = STAT
    title = "How Long Does It Take to Read the Bible? (KJV, Book by Book) | UpVerse Bible"
    desc = (f"About {ph(SIL)} hours reading silently, {ph(ALD)} hours aloud, or {ph(AUD)} hours of audio. "
            f"Reading times for the whole King James Bible and every book, from {W:,} words of KJV text.")
    q = "How long does it take to read the whole Bible?"
    ans = (f"Reading at the average adult pace of {SILENT} words per minute, the King James Bible ({W:,} words) takes about "
           f"{hm(SIL)} to read silently. Read aloud at {ALOUD} words per minute it takes about {hm(ALD)}. "
           f"UpVerse's free audio Bible takes {hm(AUD)} to listen to from Genesis to Revelation.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": "How long does it take to read the Bible?", "description": desc, "inLanguage": "en",
         "mainEntityOfPage": BASE + path, "citation": SRC},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}}, listen_faq()[1]]},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("How long to read the Bible", path)])]}).replace("<", "\\u003c")
    s = head(title, desc, path, image=f"{BASE}/img/home/upverse-reading-plan-share.jpg",
             extra=f'<script type="application/ld+json">{ld}</script>\n'
                   '<style>.rt th,.rt td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}'
                   '.rt th:first-child,.rt td:first-child{text-align:left;white-space:normal}.rt{width:100%;border-collapse:collapse;font-size:15px}'
                   '.rt thead th{font-size:13px;color:var(--muted);font-weight:600}.rt tr.sub td{font-weight:700;background:var(--card)}'
                   '.tbl{overflow-x:auto;-webkit-overflow-scrolling:touch}.big{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:18px 0 0}'
                   '.big .card{padding:16px}.big b{display:block;font-size:clamp(20px,5.5vw,26px);line-height:1.15;white-space:nowrap}.big span{display:block;margin-top:4px;color:var(--muted);font-size:14px;line-height:1.35}</style>\n') + header(active="explore")
    s += ('<section class="sec" style="padding-bottom:16px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › How long to read the Bible</p><span class="pill">King James Version</span>'
          '<h1 style="font-size:clamp(32px,5vw,46px);margin:16px 0 12px">How long does it take to read the Bible?</h1>'
          f'<p class="lead" style="max-width:none"><strong>About {ph(SIL)} hours</strong> if you read it silently at an average pace, '
          f'<strong>about {ph(ALD)} hours</strong> read aloud, and <strong>{ph(AUD)} hours</strong> to listen to UpVerse’s audio Bible. '
          f'Spread over a year, that is about <strong>{SIL / 365:.0f} minutes a day</strong> of reading.</p>'
          '<div class="big">'
          f'<div class="card"><b>{hm(SIL)}</b><span>Reading silently ({SILENT} words a minute)</span></div>'
          f'<div class="card"><b>{hm(ALD)}</b><span>Reading aloud ({ALOUD} words a minute)</span></div>'
          f'<div class="card"><b>{hm(AUD)}</b><span>Listening to UpVerse’s audio Bible</span></div>'
          f'<div class="card"><b>{SIL / 365:.0f}–{ALD / 365:.0f} min</b><span>A day to finish in one year</span></div></div>'
          f'<p style="margin:18px 0 0"><a class="btn" href="{CALC}">Work out your own finish date</a> '
          '<a class="btn2" href="/bible-reading-plan/">Start the 2027 reading plan</a></p></div></section>')
    s += ('<section style="padding:6px 0"><div class="wrap" style="max-width:820px"><div class="card">'
          '<h2 style="font-size:24px;margin:0 0 10px">Old Testament and New Testament</h2>'
          f'<p style="margin:0 0 8px">The Old Testament is {OTW:,} words: about {hm(OTW / SILENT)} of silent reading, or {hm(OTA)} of audio. '
          f'The New Testament is {NTW:,} words: about {hm(NTW / SILENT)} silently, or {hm(NTA)} of audio. '
          '</p>'
          f'<p style="margin:0">The longest book is Psalms ({D[18][2]:,} words, about {hm(D[18][2] / SILENT)} silently). '
          f'The shortest is 3 John ({D[63][2]:,} words): under two minutes.</p></div></div></section>')
    rows = []
    def tr(name, r, cls=""):
        return (f'<tr{cls}><td>{name}</td><td>{r[0]:,}</td><td>{r[2]:,}</td><td>{hm(r[2] / SILENT)}</td><td>{hm(r[2] / ALOUD)}</td><td>{hm(r[3] / 60)}</td></tr>')
    def tot(a, z):
        return [sum(r[0] for r in D[a:z]), sum(r[1] for r in D[a:z]), sum(r[2] for r in D[a:z]), sum(r[3] for r in D[a:z])]
    rows.append(tr("Whole Bible", tot(0, 66), ' class="sub"'))
    rows.append(tr("Old Testament", tot(0, 39), ' class="sub"'))
    for i in range(39): rows.append(tr(f'<a href="/bible/{bdir(i)}/1/">{html.escape(BOOKNAMES[i])}</a>', D[i]))
    rows.append(tr("New Testament", tot(39, 66), ' class="sub"'))
    for i in range(39, 66): rows.append(tr(f'<a href="/bible/{bdir(i)}/1/">{html.escape(BOOKNAMES[i])}</a>', D[i]))
    s += ('<section style="padding:6px 0"><div class="wrap" style="max-width:820px"><div class="card">'
          '<h2 style="font-size:24px;margin:0 0 6px">Reading time for every book of the Bible</h2>'
          '<p class="muted" style="margin:0 0 12px">King James Version. Tap a book to start reading or listening.</p>'
          '<div class="tbl"><table class="rt"><thead><tr><th>Book</th><th>Chapters</th><th>Words</th><th>Silent</th><th>Aloud</th><th>UpVerse audio</th></tr></thead>'
          f'<tbody>{"".join(rows)}</tbody></table></div></div></div></section>')
    s += listen_faq()[0]
    s += ('<section style="padding:6px 0"><div class="wrap" style="max-width:820px"><div class="card">'
          '<h2 style="font-size:24px;margin:0 0 10px">How we worked this out</h2>'
          f'<p style="margin:0 0 8px"><strong>Words.</strong> We counted every word of the King James text used on this site and in the UpVerse app: {W:,} words in '
          '66 books, 1,189 chapters and 31,102 verses. Published word counts for the KJV differ slightly (783,137 is often quoted) because editions and '
          'counting rules differ, for example on hyphenated names and the notes at the end of some letters. The difference changes reading times by only a few minutes.</p>'
          f'<p style="margin:0 0 8px"><strong>Reading speed.</strong> A review of 190 studies found that adults read English non-fiction silently at about {SILENT} words a minute '
          f'and read aloud at about {ALOUD} words a minute (<a href="{SRC}" rel="noopener">Brysbaert, 2019, Journal of Memory and Language</a>). '
          'Most adults fall somewhere between 175 and 300 words a minute, so your own time may be shorter or longer.</p>'
          f'<p style="margin:0"><strong>Audio.</strong> The listening times are the actual lengths of the UpVerse audio Bible, measured from all 1,189 chapter recordings. '
          'The narration is Michael, an AI voice, reading at a calm pace with a pause between verses, so it runs longer than a fast reader would.</p></div></div></section>')
    s += ('<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:820px"><h2>Keep going</h2><p class="links">'
          f'<a href="{CALC}">Bible reading time calculator</a><a href="/bible-reading-plan/">2027 Bible reading plan</a>'
          '<a href="/bible-reading-plan/print/">Printable checklist</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a><a href="/audio-bible/">Audio Bible</a><a href="/bible/">Read the Bible</a></p></div></section>')
    s += appbox() + footer(); write(path, s); urls.append(path)

def calc_examples():
    from math import ceil
    rows = ''.join(f'<li><strong>{m} minutes a day:</strong> {ceil(SIL/m)} days reading, '
                   f'{ceil(BSBA/m)} days BSB audio, {ceil(AUD/m)} days KJV audio.</li>'
                   for m in (10, 15, 20, 30))
    return ('<section class="sec" style="padding-top:12px"><div class="wrap" style="max-width:820px"><div class="card">'
            '<h2 style="font-size:24px;margin:0 0 10px">How many minutes a day to read the whole Bible?</h2>'
            f'<p>To finish in one year, plan for about {ceil(SIL/365)} minutes a day of silent KJV reading at {SILENT} words per minute, '
            f'{ceil(BSBA/365)} minutes of BSB audio, or {ceil(AUD/365)} minutes of KJV audio. These round up to a whole minute; personal reading pace varies.</p>'
            '<p>Starting from Genesis and reading or listening every day, the calculator estimates:</p><ul>' + rows + '</ul>'
            '<p>Want a chapter schedule instead? Follow the <a href="/bible-reading-plan/">one-year Bible reading plan</a>, '
            'the <a href="/new-testament-reading-plan/">90-day New Testament plan</a> or the <a href="/two-year-bible-reading-plan/">two-year Bible reading plan</a>.</p></div></div></section>')

def page_calc():
    path = CALC
    title = "Bible Reading Time Calculator | How Many Minutes a Day?"
    desc = "Calculate how many minutes a day to read the Bible, or find your finish date. Choose any book, the whole Bible, KJV reading or BSB and KJV audio."
    if len(_B["d"]) != sum(_B["c"]) or _B["c"] != [r[0] for r in D]:
        raise ValueError("BSB schedule chapter counts do not match KJV book inventory")
    offset = 0
    rows = []
    for r in D:
        seconds = round(sum(_B["d"][offset:offset + r[0]]), 2)
        rows.append(r + [seconds])
        offset += r[0]
    data = json.dumps({"n": BOOKNAMES, "r": rows})
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": "Bible reading time calculator", "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "url": BASE + path, "description": desc},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Bible reading time calculator", path)])]}).replace("<", "\\u003c")
    css = ('<style>.calc label{display:block;font-weight:600;margin:0 0 6px}.calc select,.calc input{width:100%;min-height:48px;font:16px Inter,system-ui,sans-serif;'
           'padding:0 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg,#fff);color:var(--text)}'
           '.calc .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}.seg{display:flex;flex-wrap:wrap;gap:8px}'
           '.seg button{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--text);font:600 15px Inter,system-ui,sans-serif;cursor:pointer}'
           '.seg button[aria-pressed=true]{background:var(--btn,#111);color:var(--btnText,#fff);border-color:transparent}'
           '#res{margin:20px 0 0;padding:18px;border-radius:14px;background:var(--card);border:1px solid var(--line)}#res .k{font-size:clamp(26px,5vw,34px);font-weight:700;line-height:1.15;margin:0 0 6px}'
           '#res p{margin:6px 0 0}</style>\n')
    s = head(title, desc, path, image=f"{BASE}/img/home/upverse-reading-plan-share.jpg",
             extra=f'<script type="application/ld+json">{ld}</script>\n' + css) + header(active="explore")
    opts = ('<option value="all">The whole Bible</option><option value="ot">Old Testament</option><option value="nt">New Testament</option>'
            '<option value="gos">The four Gospels</option><optgroup label="One book">' +
            "".join(f'<option value="{i}">{html.escape(n)}</option>' for i, n in enumerate(BOOKNAMES)) + '</optgroup>')
    s += ('<section class="sec" style="padding-bottom:16px"><div class="wrap" style="max-width:820px">'
          '<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Reading time calculator</p><span class="pill">King James Version</span>'
          '<h1 style="font-size:clamp(32px,5vw,46px);margin:16px 0 12px">Bible reading time calculator</h1>'
          '<p class="lead" style="max-width:none">Choose what you want to read and how much time you have each day. '
          'The calculator shows when you will finish, or how many minutes a day you need to finish by a date you choose.</p>'
          '<div class="card calc" style="margin-top:18px"><div class="g">'
          f'<div><label for="what">What to read</label><select id="what">{opts}</select></div>'
          '<div><label for="how">How</label><select id="how"><option value="s">Read KJV silently (238 words a minute)</option>'
          '<option value="a">Read KJV aloud (183 words a minute)</option><option value="b">Listen to BSB (Barry Hays)</option><option value="l">Listen to KJV (Michael)</option></select></div></div>'
          '<div style="margin:16px 0 8px"><span style="font-weight:600">I want to…</span><div class="seg" role="group" aria-label="Calculator mode" style="margin-top:6px">'
          '<button type="button" id="m1" aria-pressed="true">Read a set time each day</button><button type="button" id="m2" aria-pressed="false">Finish by a date</button></div></div>'
          '<div class="g"><div id="w1"><label for="mins">Minutes a day</label><input id="mins" type="number" inputmode="numeric" min="1" max="600" value="15"></div>'
          '<div id="w2" hidden><label for="end">Finish by</label><input id="end" type="date"></div>'
          '<div><label for="start">Start on</label><input id="start" type="date"></div></div>'
          '<div id="res" aria-live="polite"></div></div>'
          f'<p class="muted" style="margin:14px 0 0;font-size:14px">Times use the average adult reading speeds from a review of 190 studies '
          f'(<a href="{SRC}" rel="noopener">Brysbaert, 2019</a>) and the measured length of UpVerse’s audio Bible. '
          f'<a href="{STAT}">See the full table for every book</a>.</p></div></section>')
    s += ('<script>(function(){var D=' + data + ',SR=238,AR=183;'
          'function $(i){return document.getElementById(i)}'
          'function rng(v){if(v==="all")return[0,66];if(v==="ot")return[0,39];if(v==="nt")return[39,66];if(v==="gos")return[39,43];var i=+v;return[i,i+1]}'
          'function sum(a,z,k){var t=0;for(var i=a;i<z;i++)t+=D.r[i][k];return t}'
          'function d0(s){var p=s.split("-");return new Date(+p[0],+p[1]-1,+p[2])}'
          'function iso(d){return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")}'
          'function fmt(d){return d.toLocaleDateString(undefined,{weekday:"long",year:"numeric",month:"long",day:"numeric"})}'
          'function hm(m){m=Math.round(m);var h=Math.floor(m/60),r=m%60;return h?h+" h "+r+" min":r+" min"}'
          'var mode=1,t=new Date();$("start").value=iso(t);var e=new Date(t.getFullYear(),11,31);if(e-t<30*864e5)e=new Date(t.getFullYear()+1,11,31);$("end").value=iso(e);'
          'function setm(m){mode=m;$("m1").setAttribute("aria-pressed",m===1);$("m2").setAttribute("aria-pressed",m===2);$("w1").hidden=m!==1;$("w2").hidden=m!==2;go()}'
          '$("m1").onclick=function(){setm(1)};$("m2").onclick=function(){setm(2)};'
          'function go(){var r=rng($("what").value),a=r[0],z=r[1],how=$("how").value,ch=sum(a,z,0),w=sum(a,z,2);'
          'var tot=how==="b"?sum(a,z,4)/60:how==="l"?sum(a,z,3)/60:w/(how==="a"?AR:SR);var name=$("what").selectedOptions[0].text;var st=d0($("start").value||iso(new Date())),out="";'
          'if(mode===1){var m=Math.max(1,+$("mins").value||15),days=Math.ceil(tot/m),end=new Date(st);end.setDate(end.getDate()+days-1);'
          'out="<div class=\\"k\\">"+fmt(end)+"</div><p>"+name+" takes about <strong>"+hm(tot)+"</strong> in total. At "+m+" minutes a day that is <strong>"+days+" day"+(days>1?"s":"")+"</strong>, about "+(ch/days).toFixed(ch/days<10?1:0)+" chapters a day.</p>"}'
          'else{var en=d0($("end").value),days=Math.round((en-st)/864e5)+1;if(!(days>0)){$("res").innerHTML="<p>Choose a finish date after your start date.</p>";return}'
          'var mpd=tot/days;out="<div class=\\"k\\">"+Math.ceil(mpd)+" minutes a day</div><p>"+name+" takes about <strong>"+hm(tot)+"</strong> in total. To finish in "+days+" days, plan on about "+Math.ceil(mpd)+" minutes a day, about "+(ch/days).toFixed(ch/days<10?1:0)+" chapters a day.</p>"}'
          'if($("what").value==="all")out+="<p>Want it laid out day by day? The <a href=\\"/bible-reading-plan/\\">free 2027 reading plan</a> takes you from Genesis to Revelation in 365 days, with a <a href=\\"/bible-reading-plan/print/\\">printable checklist</a>.</p>";'
          'if(how==="l"||how==="b")out+="<p>Listen free in the <a href=\\"/audio-bible/\\">Audio Bible</a> or the UpVerse app.</p>";'
          '$("res").innerHTML=out}'
          '["what","how","mins","start","end"].forEach(function(i){$(i).addEventListener("input",go)});go()})();</script>')
    s += calc_examples()
    s += ('<section class="sec" style="padding-top:20px"><div class="wrap" style="max-width:820px"><h2>Keep going</h2><p class="links">'
          f'<a href="{STAT}">How long does it take to read the Bible?</a><a href="/bible-reading-plan/">2027 Bible reading plan</a>'
          '<a href="/bible-reading-plan/print/">Printable checklist</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a><a href="/audio-bible/">Audio Bible</a><a href="/bible/">Read the Bible</a></p></div></section>')
    s += appbox() + footer(); write(path, s); urls.append(path)

LINKS = {"rt": (["bible-reading-plan", "audio-bible", "bible", "explore-the-bible", "app"],
                f'<a href="{STAT}">How long does it take to read the Bible?</a> · <a href="{CALC}">Bible reading time calculator</a>')}
def link_blocks():
    n = 0
    for key, (pages, links) in LINKS.items():
        blk = (f'<!--XP:{key}--><section style="padding:6px 0 18px"><div class="wrap" style="max-width:820px"><p style="margin:0"><strong>See also:</strong> '
               f'{links}</p></div></section><!--/XP:{key}-->')
        for p in pages:
            f = f"{SITE}/{p}/index.html"
            if not os.path.exists(f): print("missing page", p); continue
            t = open(f).read(); t0 = re.sub(f"<!--XP:{key}-->.*?<!--/XP:{key}-->", "", t, flags=re.S)
            i = next((j for j in (t0.find('<section class="sec after"><div class="wrap"><div class="dark">'),
                                  t0.find('<section class="sec"><div class="wrap"><div class="dark">'), t0.find("</main>")) if j >= 0), len(t0))
            t2 = t0[:i] + blk + t0[i:]
            if t2 != t: open(f, "w").write(t2); n += 1
    return n

def run():
    page_stat(); page_calc(); n = link_blocks()
    exec(open(os.path.join(T, "sitemap_dates.py")).read(), globals())
    allu = sitemap_urls(SITE, BASE)
    for u in urls:
        if u not in allu: allu.append(u)
    write_sitemap(SITE, BASE, allu, TODAY)
    import runpy; runpy.run_path(os.path.join(T, "ld_enrich.py"), run_name="ld_enrich")["run"](paths=urls)
    print(f"pages written: {len(urls)}; pages given links: {n}")

if __name__ == "__main__": run()
