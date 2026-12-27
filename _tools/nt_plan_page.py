#!/usr/bin/env python3
"""/new-testament-reading-plan/ + print/ : the New Testament in 90 days (traffic agent draft, Dec 17 2026).
Days are split from the site's own BSB audio lengths so every day is close to the same length; chapters are never cut.
Uses the same frame as the Lent plan (_tools/lent_page.py). No year in the URL. Run from the repo root: python3 _tools/nt_plan_page.py
For 2028 change START. The page also re-dates itself to any start day the reader picks."""
import datetime as dt, html, json, os, re
from lent_page import shell, W, B, KJV
START = dt.date(2027, 1, 1); DAYS = 90; PATH = "/new-testament-reading-plan/"; E = html.escape; Y = START.year
END = START + dt.timedelta(days=DAYS - 1); L = lambda d: f"{d:%B} {d.day}"
TITLE = f"New Testament in 90 Days: {Y} Reading Plan | UpVerse"
DESC = f"Read the New Testament in 90 days: all 260 chapters, about 14 minutes a day to listen. Start January 1, {Y}, or any day. Free, with a printable checklist."
PTITLE = "Printable New Testament in 90 Days Checklist | UpVerse"
PDESC = "Print the New Testament in 90 days checklist on one page: all 260 chapters, Matthew to Revelation, with a box to tick for each day."
D = json.load(open("the-bible-live/bsb/data.json", encoding="utf-8")); CH = []; i = sum(D["c"][:39])
for b in range(39, 66):
    txt = json.load(open(f"the-bible-live/bsb/b/{b}.json", encoding="utf-8"))["v"]; slug = D["n"][b].lower().replace(" ", "-").replace("revelation", "revelation-of-john")
    for c in range(1, D["c"][b] + 1):
        for v in ("bsb", "bible"): assert os.path.exists(f"{v}/{slug}/{c}/index.html"), (v, slug, c)
        CH.append((D["n"][b], slug, c, D["d"][i], sum(len(x.split()) for x in txt[c - 1]))); i += 1
assert len(CH) == 260 and CH[0][0] == "Matthew" and CH[-1][:3] == ("Revelation", "revelation-of-john", 22)
# split into 90 days with the least uneven listening time (dynamic programming, least squares)
P = [0]
for x in CH: P.append(P[-1] + x[3])
N = len(CH); INF = 1e18; best = [[INF] * (N + 1) for _ in range(DAYS + 1)]; cut = [[0] * (N + 1) for _ in range(DAYS + 1)]; best[0][0] = 0
for k in range(1, DAYS + 1):
    for j in range(k, N + 1):
        for a in range(max(k - 1, j - 9), j):
            s = best[k - 1][a] + (P[j] - P[a]) ** 2
            if s < best[k][j]: best[k][j], cut[k][j] = s, a
PLAN = []; j = N
for k in range(DAYS, 0, -1): a = cut[k][j]; PLAN.append(CH[a:j]); j = a
PLAN.reverse(); assert len(PLAN) == DAYS and [c for d in PLAN for c in d] == CH
LM = [sum(c[3] for c in d) / 60 for d in PLAN]; RM = [sum(c[4] for c in d) / 238 for d in PLAN]   # 238 words a minute: Brysbaert 2019
TOT_H = sum(LM) / 60; R = lambda x: max(1, round(x))
LMED, RMED = R(sum(LM) / DAYS), R(sum(RM) / DAYS); LMAX = max(LM); DMAX = LM.index(LMAX); GOSP = next(n for n, d in enumerate(PLAN, 1) if any(c[0] == "Acts" for c in d))
def ref(d):
    out = []
    for n, s, c, *_ in d:
        if out and out[-1][0] == n: out[-1][2] = c
        else: out.append([n, c, c])
    one = {n for n, k in zip(D["n"], D["c"]) if k == 1}
    return "; ".join(n if n in one else f"{n} {a}" + (f"–{z}" if z != a else "") for n, a, z in out)
def links(d):
    out = []; last = None
    for n, s, c, *_ in d: out.append(("; " if last and last != n else ", " if last else "") + f'<a data-plan href="/bsb/{s}/{c}/">{n + " " if n != last else ""}{c}</a>'); last = n
    return "".join(out)
first = lambda name: next(n for n, d in enumerate(PLAN, 1) if any(c[0] == name for c in d))
# the four parts follow whole days; a day that crosses two parts sits in the earlier one
cuts = [1, first("Acts"), first("Romans"), first("Hebrews"), DAYS + 1]
for n, nm in ((1, "Acts"), (2, "Romans"), (3, "Hebrews")):
    if PLAN[cuts[n] - 1][0][0] != nm: cuts[n] += 1
PARTS = [("The four Gospels", "The life, death and resurrection of Jesus, told four times. See <a href=\"/life-of-jesus/\">the life of Jesus</a> in order."),
         ("Acts", "The Holy Spirit comes, and the good news travels from Jerusalem to Rome."),
         ("Paul’s letters", "Romans to Philemon: letters to young churches and to friends."),
         ("Hebrews to Revelation", "Letters to believers under pressure, then John’s vision of all things made new.")]
def row(n):
    d = START + dt.timedelta(days=n - 1)
    return (f'<li><span class="ld"><b>Day {n}</b><small data-n="{n - 1}">{d:%a}, {d:%b} {d.day}</small></span><span class="lr">{links(PLAN[n - 1])}'
            f'<small><span class="lt">{R(RM[n - 1])} min read · {R(LM[n - 1])} min listen</span></small></span></li>')
CSS = ("<style>.lent{list-style:none;margin:12px 0 0;padding:0}.lent li{display:flex;gap:16px;padding:10px 0;border-top:1px solid var(--line)}.lent .ld{flex:0 0 112px;font-weight:600}.lent .lr{flex:1;min-width:0}"
       ".lent .lr a{font-weight:600;display:inline-block;padding:2px 0}.lent small{display:block;font-weight:400;font-size:15px;line-height:1.45;color:var(--muted)}.popt{display:flex;flex-wrap:wrap;gap:10px 22px;margin:18px 0 0}.popt select,.popt input{font:inherit;padding:6px;max-width:100%}"
       "@media(max-width:560px){.lent li{gap:12px}.lent .ld{flex-basis:96px;font-size:17px}}</style>")
FAQ = [("How many chapters a day is the New Testament in 90 days?", "About three. The New Testament has 260 chapters, so this plan gives you two to five a day, with fewer on days when the chapters are long."),
       ("How long does it take each day?", f"About {RMED} minutes to read at an average pace, or about {LMED} minutes to listen. The longest day is Day {DMAX + 1} ({ref(PLAN[DMAX])}), about {R(LMAX)} minutes of audio. The whole New Testament is about {TOT_H:.1f} hours of audio in the Berean Standard Bible."),
       ("When will I finish?", f"Start on January 1, {Y}, and you finish Revelation on {L(END)}. Starting another day? Choose it at the top of the plan and every date changes to match."),
       ("Can I listen instead of reading?", "Yes. Every chapter links to a page where you can hear it read aloud: the Berean Standard Bible by Barry Hays, or the King James Version in an AI voice."),
       ("What order does the plan follow?", "The order in your Bible, Matthew to Revelation, so it works with any printed copy."),
       ("What if I miss a day?", "Pick up with the next reading. You can also choose a later start date so the dates fit you again.")]
n_ch = [len(d) for d in PLAN]; FAQ[0] = (FAQ[0][0], FAQ[0][1].replace("two to five", f"{['zero','one','two','three','four','five','six','seven','eight','nine'][min(n_ch)]} to {['zero','one','two','three','four','five','six','seven','eight','nine'][max(n_ch)]}"))
def page():
    today = dt.date.today(); f = PATH.strip("/") + "/index.html"; pub = re.search(r'"datePublished": "([^"]+)"', open(f, encoding="utf-8").read())[1] if os.path.exists(f) else today.isoformat()
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"New Testament in 90 days: {Y} reading plan", "description": DESC, "inLanguage": "en", "mainEntityOfPage": B + PATH, "publisher": {"@id": B + "/#organization"},
         "author": {"@type": "Organization", "name": "UpVerse Bible Editorial Team", "url": B + "/about/"}, "datePublished": pub, "dateModified": today.isoformat(), "image": [B + "/img/home/upverse-reading-plan-share.jpg"]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Explore the Bible", "item": B + "/explore-the-bible/"}, {"@type": "ListItem", "position": 2, "name": "New Testament in 90 days", "item": B + PATH}]}]}
    jn = json.load(open("the-bible-live/bsb/b/42.json", encoding="utf-8"))["v"][19][30]
    m = W(f'<p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › New Testament in 90 days</p><span class="pill">Berean Standard Bible</span>'
          f'<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Read the New Testament in 90 days</h1>'
          f'<p class="uv-byline" style="font-size:15px;color:var(--muted);margin:6px 0 14px">By <a href="/about/" style="color:inherit">the UpVerse Bible editorial team</a> · Updated <time datetime="{today}">{L(today)}, {today.year}</time></p>'
          f'<p class="lead" style="max-width:none">This free plan takes you through all 260 chapters of the New Testament in 90 days, about three chapters a day. That is about {RMED} minutes of reading or {LMED} minutes of listening. '
          f'Start on January 1, {Y}, and you finish on {L(END)}. You can also start today: choose your date and the plan changes to match.</p>'
          f'<p style="margin:18px 0 0"><a class="btn" href="{PATH}print/">Print the one-page checklist</a></p>'
          f'<p class="popt"><label>Start date <input type="date" id="nt-start" value="{START}"></label><label>Chapter links <select id="plan-version"><option value="bsb">Berean Standard Bible</option><option value="bible">King James Version</option></select></label></p>'
          f'<p id="nt-end" aria-live="polite" style="margin:8px 0 0"><strong>You finish on {END:%A}, {L(END)}, {END.year}.</strong></p>'
          '<script>document.getElementById("plan-version").onchange=function(){var k=this.value==="bible";for(const a of document.querySelectorAll("a[data-plan]"))a.pathname=a.pathname.replace(/^\\/(bsb|bible)\\//,"/"+this.value+"/");'
          'for(const x of document.querySelectorAll(".lent .lt"))x.hidden=k};'
          '(function(){var i=document.getElementById("nt-start"),K="upv-nt90-start";function at(n){var p=i.value.split("-");return new Date(+p[0],p[1]-1,+p[2]+n)}'
          'function go(){if(!/^\\d{4}-\\d\\d-\\d\\d$/.test(i.value)||+i.value.slice(0,4)<2000)return;for(const s of document.querySelectorAll("[data-n]"))s.textContent=at(+s.dataset.n).toLocaleDateString("en-US",{weekday:"short",month:"short",day:"numeric"});'
          'document.querySelector("#nt-end strong").textContent="You finish on "+at(89).toLocaleDateString("en-US",{weekday:"long",month:"long",day:"numeric",year:"numeric"})+"."}'
          'i.onchange=function(){go();try{localStorage.setItem(K,i.value)}catch(e){}};document.addEventListener("DOMContentLoaded",function(){try{var v=localStorage.getItem(K);if(v){i.value=v;go()}}catch(e){}})})()</script>', "40px 0 10px")
    m += W(f'<div class="card"><h2 style="font-size:24px;margin:0 0 12px">Why read it through?</h2><blockquote class="kjv bsb"><sup>31</sup><span>{E(jn)}</span><cite><a href="/bsb/john/20/#v31">John 20:31 (BSB)</a></cite></blockquote>'
           f'<p class="bsbq kjvq"><span class="bsbl">KJV</span><sup>31</sup> <span>{E(KJV[42][19][30])}</span><a class="bsbr" href="/bible/john/20/#v31">King James Version →</a></p></div>')
    for k, (h, intro) in enumerate(PARTS):
        a, z = cuts[k], cuts[k + 1] - 1
        m += W(f'<div class="card"><h2 style="font-size:24px;margin:0 0 6px">Days {a}–{z}: {h}</h2><p style="margin:0">{intro}</p><ul class="lent">{"".join(row(n) for n in range(a, z + 1))}</ul></div>')
    m += W("<h2>Questions about the plan</h2>" + "".join(f"<h3>{E(q)}</h3><p>{E(x)}</p>" for q, x in FAQ) +
           '<p><small>Listening times are the real length of our Berean Standard Bible audio. Reading times use 238 words a minute, an average silent reading speed.</small></p>'
           f'<h2>Keep reading</h2><p class="links"><a href="/bible-reading-plan/">Read the whole Bible in {Y}</a><a href="/lent-reading-plan/">Lent reading plan</a><a href="/bible-reading-time-calculator/">Bible reading time calculator</a>'
           '<a href="/verses/new-year-bible-verses/">New Year Bible verses</a><a href="/life-of-jesus/">The life of Jesus</a><a href="/the-bible-live/">The Bible, Live (24/7 audio Bible)</a></p>', "20px 0")
    m += ('<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Hear the whole Bible read aloud</h2><p style="margin:8px 0 0;max-width:560px">UpVerse is a free Bible app for iPhone: a daily verse, Lock Screen widgets, '
          'and the Berean Standard Bible read aloud by Barry Hays, with each verse highlighted. No ads.</p></div><a class="btn" href="https://apps.apple.com/app/id6839408539">Get UpVerse on the App Store</a></div></div></section>')
    return shell("bible-reading-plan/index.html", TITLE, DESC, PATH, m, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script>\n' + CSS)
def printable():
    rows = "".join(f'<div class="qrow"><span class="qbox" aria-hidden="true"></span><span class="qdate">Day {n}</span><span class="qread">{E(ref(d))}</span></div>' for n, d in enumerate(PLAN, 1))
    m = (f'<div class="pq"><header class="noprint"><p class="crumbs"><a href="{PATH}">New Testament in 90 days</a> › Printable checklist</p><h1>Printable New Testament in 90 days checklist</h1>'
         '<p class="lead" style="max-width:none">All 260 chapters on one page, with a box to tick for each day. It uses day numbers, so you can start any day, with any Bible. Print it on letter or A4 paper.</p>'
         f'<div class="ptools"><button class="btn" type="button" onclick="window.print()">Print the checklist (1 page)</button><a class="btn2" href="{PATH}">Back to the online plan</a></div></header>'
         f'<section class="qpage" aria-label="New Testament in 90 days"><h2>The New Testament in 90 days</h2><p class="qsub">Matthew to Revelation · about three chapters a day · My start date: ____________________</p>'
         f'<div class="qcols">{rows}</div><p class="qfoot">Missed a day? Pick up with the next reading. Read and listen free at upversebible.com/new-testament-reading-plan</p></section></div>')
    return shell("bible-reading-plan/print/index.html", PTITLE, PDESC, PATH + "print/", m)
SEE = ["bible-reading-plan", "verses/new-year-bible-verses", "explore-the-bible", "lent-reading-plan", "life-of-jesus"]
def main():
    os.makedirs(PATH.strip("/") + "/print", exist_ok=True); a, p = page(), printable()
    open(PATH.strip("/") + "/index.html", "w", encoding="utf-8").write(a); open(PATH.strip("/") + "/print/index.html", "w", encoding="utf-8").write(p)
    k = "new-testament-reading-plan"
    blk = f'<!--XP:{k}--><section style="padding:6px 0 18px"><div class="wrap" style="max-width:820px"><p style="margin:0"><strong>See also:</strong> <a href="{PATH}">Read the New Testament in 90 days</a></p></div></section><!--/XP:{k}-->'
    for q in SEE:
        f = q + "/index.html"; s = re.sub(rf"<!--XP:{k}-->.*?<!--/XP:{k}-->", "", open(f, encoding="utf-8").read(), flags=re.S)
        i = s.find('<section class="sec after"><div class="wrap"><div class="dark">'); i = s.rindex("</main>") if i < 0 else i
        open(f, "w", encoding="utf-8").write(s[:i] + blk + s[i:])
    s = open("sitemap.xml", encoding="utf-8").read()
    if f"<loc>{B}{PATH}</loc>" not in s: open("sitemap.xml", "w", encoding="utf-8").write(s.replace("</urlset>", f"  <url><loc>{B}{PATH}</loc><lastmod>{dt.date.today()}</lastmod></url>\n</urlset>"))
    print("title", len(TITLE), "desc", len(DESC), "chapters/day", min(n_ch), max(n_ch), "listen", round(min(LM), 1), round(LMAX, 1), LMED, "read", round(min(RM), 1), round(max(RM), 1), RMED, f"{TOT_H:.2f} h", "parts", cuts)
    for q, x in FAQ: print("-", x)
    for n in (1, 2, cuts[1] - 1, cuts[1], cuts[2] - 1, cuts[2], cuts[3] - 1, cuts[3], 85, 90): print(n, ref(PLAN[n - 1]), round(LM[n - 1], 1))
if __name__ == "__main__": main()
