# exec'd from site.py after chapter_build.py. Phase 1 pages: policy pages, daily verse + devotionals,
# audio Bible, saved verses, search, and the new English homepage helpers.
import datetime
SHARED = "/home/claude/upverse/Shared/Data"
DAILY = json.load(open(f"{SHARED}/daily365.json"))
DEVO = json.load(open(f"{DATA}/devotions.json"))

BOOKIDX = {}
for _b in range(66):
    for nm in {bfull(_b), bname(_b), NAMES[_b]}: BOOKIDX[nm.lower()] = _b
BOOKIDX["psalm"] = 18; BOOKIDX["song of songs"] = 21; BOOKIDX["revelation"] = 65

def parse_ref(r):
    m = re.match(r"^(.+?)\s+(\d+)(?::(\d+)(?:[-–](\d+))?)?$", r.strip())
    if not m: return None
    b = BOOKIDX.get(m.group(1).lower())
    if b is None: return None
    c = int(m.group(2)); v1 = int(m.group(3) or 1); v2 = int(m.group(4) or v1)
    return b, c, list(range(v1, v2 + 1))

def seg_html(segs):
    return "".join(f'<span class="r">{html.escape(x)}</span>' if red else html.escape(x) for x, red in segs)

def plain(segs): return "".join(x for x, _ in segs)

def day_index(d):
    day = d.timetuple().tm_yday; y = d.year
    if ((y % 4 == 0 and y % 100 != 0) or y % 400 == 0) and day > 59: day -= 1
    return (day - 1) % 365

# ---------- devotional pages (one per daily verse; the devotions were written for the app) ----------
os.makedirs(f"{SITE}/daily", exist_ok=True)
DEVPAGES = []
seen = set()
for i, dv in enumerate(DAILY):
    r = dv["ref"]; p = parse_ref(r); dev = DEVO.get(r)
    slug = slugify(r)
    chap = f"/bible/{bslug(p[0])}/{p[1]}/#v{p[2][0]}" if p else "/bible/"
    url = f"/devotional/{slug}/"
    json.dump({"ref": r, "segs": dv["segs"], "url": url, "chap": chap,
               "body": dev["b"] if dev else "", "prayer": dev["p"] if dev else ""},
              open(f"{SITE}/daily/{i}.json", "w"), ensure_ascii=False, separators=(",", ":"))
    if slug in seen or not dev: continue
    seen.add(slug); DEVPAGES.append((i, r, slug, dv, dev, chap))

DEVOTIONAL_CONTEXT = {
    "luke-15-10": ("Jesus says there is joy in the presence of God's angels when one sinner repents. This is the conclusion of the parable of the lost coin in ", "/bible/luke/15/#v8", "Luke 15:8–10", "Read Luke 15:10 in the King James Version, see how it concludes the parable of the lost coin, and reflect with a short prayer."),
    "mark-12-30": ("Asked which commandment comes first, Jesus says to love God with all your heart, soul, mind and strength. In the next verse he adds the command to love your neighbour as yourself. Read the exchange in ", "/bible/mark/12/#v28", "Mark 12:28–31", "Read Mark 12:30 in the King James Version, explore Jesus' answer about the greatest commandment, and reflect with a short prayer."),
}

for i, r, slug, dv, dev, chap in DEVPAGES:
    path = f"/devotional/{slug}/"
    txt = plain(dv["segs"])
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": f"{r} Devotional and Prayer",
                     "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse"},
                     "isPartOf": {"@type": "WebSite", "name": "UpVerse", "url": BASE + "/"}})
    page_title = f"{r} Devotional & Prayer (KJV) | UpVerse Bible"
    description = f"A two-minute devotional and prayer on {r}: \"{txt[:62]}{'…' if len(txt) > 62 else ''}\" Reflect on the verse and pray it today."
    context = DEVOTIONAL_CONTEXT.get(slug)
    if context:
        page_title = f"{r} KJV — Verse, Meaning & Prayer | UpVerse Bible"
        description = context[3]
    s = head(page_title, description,
             path, extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="votd")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/verse-of-the-day/">Verse of the Day</a> › Devotionals › {html.escape(r)}</p>'
    s += f'<span class="pill">Daily devotional</span><h1 class="h1">{html.escape(r)}: devotional and prayer</h1>'
    s += f'<figure class="scripture big" style="margin-inline:0"><blockquote class="kjv">{seg_html(dv["segs"])}</blockquote><figcaption class="ref"><a href="{chap}">{html.escape(r)}</a><span class="kv">King James Version</span></figcaption></figure>'
    s += f'<div class="vtools"><a class="lbtn" href="{chap}"><span class="pi">{PLAY_SVG}</span><span>Read &amp; listen to the chapter</span></a>{size_ctl()}</div>'
    s += '<section class="note"><p class="eyebrow">UpVerse devotional</p><h2>Reflection</h2>'
    if context:
        intro, passage_url, passage_label, _ = context
        s += f'<p>{html.escape(intro)}<a href="{passage_url}">{passage_label}</a>.</p>'
    s += "".join(f"<p>{html.escape(x)}</p>" for x in dev["b"].split("\n\n"))
    s += f'<h2>Prayer</h2><p class="prayer">{html.escape(dev["p"])}</p>'
    s += '<p class="small">The reflection and prayer are written by the UpVerse team to help you think about the verse. They are not Scripture.</p></section>'
    s += '<p class="actions">' + (f'<a class="btn2" href="/verses/{slug}/">What {html.escape(r)} means →</a>' if os.path.exists(f"{SITE}/verses/{slug}/index.html") else '') + '<a class="btn2" href="/devotional/">All devotionals →</a><a class="btn2" href="/verse-of-the-day/">Today’s verse →</a></p>'
    s += '</div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

# ---------- verse of the day ----------
TODAY = datetime.date(2026, 12, 3)
ti = day_index(TODAY)
VOTD_JS = """<script>(function(){var d=new Date(),s=new Date(d.getFullYear(),0,0),day=Math.floor((d-s)/864e5),y=d.getFullYear();
if(((y%4===0&&y%100!==0)||y%400===0)&&day>59)day--;var i=(day-1+365)%365;var box=document.getElementById('votd');if(!box||box.dataset.i==String(i))return;
fetch('/daily/'+i+'.json').then(function(r){return r.json()}).then(function(v){function e(t){var x=document.createElement('div');x.textContent=t;return x.innerHTML}
box.querySelector('.vt').innerHTML=v.segs.map(function(s){return s[1]?'<span class="r">'+e(s[0])+'</span>':e(s[0])}).join('');
box.querySelector('.vr').textContent=v.ref;box.querySelectorAll('.vdev').forEach(function(a){a.href=v.url});box.querySelectorAll('.vchap').forEach(function(a){a.href=v.chap});
var b=box.querySelector('.vbody');if(b){b.textContent=(v.body.split('\\n\\n')[0]||'')}var p=box.querySelector('.vpray');if(p){p.textContent=v.prayer}box.dataset.i=i;}).catch(function(){});})();</script>"""

def votd_card(full=False):
    dv = DAILY[ti]; r = dv["ref"]; dev = DEVO.get(r, {"b": "", "p": ""}); p = parse_ref(r)
    chap = f"/bible/{bslug(p[0])}/{p[1]}/#v{p[2][0]}"; durl = f"/devotional/{slugify(r)}/"
    s = f'<div class="votd" id="votd" data-i="{ti}">' + ('<figure class="vfig"><img src="/img/home/votd-jesus-960.webp" srcset="/img/home/votd-jesus-640.webp 640w, /img/home/votd-jesus-960.webp 960w" sizes="(max-width:820px) 100vw, 780px" alt="Portrait of Jesus Christ looking at the viewer in golden evening light" width="960" height="720"></figure>' if full else '') + f'<span class="pill">{svg("sun",16)} Verse of the Day</span>'
    s += f'<figure class="scripture" style="margin:16px 0 0"><blockquote class="kjv vt">{seg_html(dv["segs"])}</blockquote><figcaption class="ref"><a class="vchap vr" href="{chap}">{html.escape(r)}</a><span class="kv">King James Version</span></figcaption></figure>'
    if full:
        s += '''<div class="votd-app" style="margin:20px 0 0"><a class="btn" href="https://apps.apple.com/app/id6839408539" data-goatcounter-click="votd-app-button" data-goatcounter-title="Verse of the Day: app button under the verse">Get a daily verse on iPhone</a><p class="muted" style="margin:8px 0 0;font-size:15px">Free on the App Store. No ads.</p></div><script>if(/Android/i.test(navigator.userAgent))document.querySelector(".votd-app").hidden=true</script>'''   # app button right under the verse (TW, Dec 16 2026); hidden on Android
        s += '<div class="note" style="margin-top:26px"><p class="eyebrow">UpVerse devotional</p><h2>Today\'s devotional</h2>' + f'<p class="vbody">{html.escape(dev["b"].split(chr(10)+chr(10))[0])}</p>'
        s += f'<h2>Today\'s prayer</h2><p class="prayer vpray">{html.escape(dev["p"])}</p></div>'
        s += f'<p class="actions"><a class="btn vdev" href="{durl}">Read the full devotional</a><a class="btn2 vchap" href="{chap}">{svg("head")} Read &amp; listen to the chapter</a></p>'
    else:
        s += f'<p class="vbody muted">{html.escape(dev["b"].split(chr(10)+chr(10))[0])}</p>'
        s += f'<p class="actions"><a class="btn vdev" href="{durl}">Today\'s devotional &amp; prayer</a><a class="btn2 vchap" href="{chap}">{svg("head")} Listen to the chapter</a></p>'
    return s + '</div>'

path = "/verse-of-the-day/"
s = head("Bible Verse of the Day (KJV) with Devotional & Prayer | UpVerse Bible",
         "Today's Bible verse from the King James Version, with a short devotional and a prayer. A new verse every day, free.", path) + header(active="votd")
s += f'<section class="sec"><div class="wrap narrow"><h1 class="h1">Bible verse of the day</h1><p class="lead">A new King James verse every day, with a short reflection and a prayer. It changes at midnight where you are.</p>{votd_card(True)}'
s += '<h2>Recent devotionals</h2><ul class="rows">' + "".join(f'<li><a href="/devotional/{slugify(DAILY[(ti - k) % 365]["ref"])}/"><b>{html.escape(DAILY[(ti - k) % 365]["ref"])}</b><span>{html.escape(plain(DAILY[(ti - k) % 365]["segs"])[:80])}…</span></a></li>' for k in range(1, 15)) + "</ul>"
s += '<p style="margin-top:20px"><a class="btn2" href="/devotional/">All devotionals →</a></p></div></section>' + appbox() + VOTD_JS + footer()
write(path, s); urls.append(path)

path = "/devotional/"
s = head("Daily Devotionals from the Bible (KJV) with Prayers | UpVerse Bible",
         f"{len(DEVPAGES)} short devotionals on well-loved Bible verses, each with a prayer. Read one a day.", path) + header(active="votd")
s += f'<section class="sec"><div class="wrap"><span class="pill">Verse of the Day</span><h1 class="h1">Daily devotionals</h1><p class="lead">{len(DEVPAGES)} short devotionals on well-loved verses, each with a prayer. Start with today’s, pick a favorite below, or open a book to browse by chapter.</p>'
_byb = {}
for _, r, sl, dv, _, _ in DEVPAGES:
    _pr = parse_ref(r); _byb.setdefault(_pr[0] if _pr else 99, []).append((_pr[1] if _pr else 0, _pr[2][0] if _pr else 0, r, sl, dv))
_tr = DAILY[ti]["ref"]
_START = [("Matthew 11:28", "Rest for the weary"), ("John 14:27", "Peace for a troubled heart"), ("John 3:16", "The heart of the gospel"), ("Matthew 6:33", "Seek first the kingdom"), ("John 8:12", "The light of the world"), ("Matthew 5:3", "The Beatitudes begin")]
_have = {r for _, r, *_x in DEVPAGES}
s += '<h2 class="rh" style="margin-top:30px!important">Start here</h2><div class="start">'
s += f'<a class="today vdev" href="/devotional/{slugify(_tr)}/"><em>Today</em><b class="vr">{html.escape(_tr)}</b><span>Today’s verse, reflection and prayer.</span></a>'
s += "".join(f'<a href="/devotional/{slugify(r)}/"><em>Favorite</em><b>{html.escape(r)}</b><span>{html.escape(why)}</span></a>' for r, why in _START if r in _have and r != _tr)
s += '</div>'
s += '<h2 class="rh" style="margin-top:40px!important">Browse by book</h2><nav class="jump" aria-label="Jump to a book">' + "".join(f'<a href="#d{b}">{html.escape(bfull(b))} <span style="color:var(--muted);font-weight:500;margin-left:6px">{len(_byb[b])}</span></a>' for b in sorted(_byb) if b < 99) + '</nav>'
for b in sorted(_byb):
    _ch = {}
    for c_, v_, r, sl, dv in sorted(_byb[b]): _ch.setdefault(c_, []).append((r, sl, dv))
    nm = html.escape(bfull(b)) if b < 99 else "More"
    s += f'<details class="dbook" id="d{b}"><summary>{nm}<small>{len(_byb[b])} devotionals</small></summary><div class="chs">'
    if len(_ch) > 3: s += '<p class="qlab" style="margin:6px 0 6px">Chapter</p><nav class="chjump" aria-label="' + nm + ' chapters">' + "".join(f'<a href="#d{b}c{c_}">{c_}</a>' for c_ in _ch) + '</nav>'
    for c_, L in _ch.items():
        s += f'<h3 id="d{b}c{c_}">{nm} {c_}</h3><ul class="rows">' + "".join(f'<li><a href="/devotional/{sl}/"><b>{html.escape(r)}</b><span>{html.escape(plain(dv["segs"])[:84])}…</span></a></li>' for r, sl, dv in L) + '</ul>'
    s += '</div></details>'
s += """<script>(function(){function op(){var h=location.hash.slice(1);if(!h)return;var el=document.getElementById(h);if(!el)return;var d=el.closest('details');if(d&&!d.open){d.open=true;el.scrollIntoView()}}addEventListener('hashchange',op);op()})();</script>"""
s += '</div></section>' + appbox() + VOTD_JS.replace("var box=document.getElementById('votd');", "var box=document.querySelector('.start');").replace("box.querySelector('.vt').innerHTML=", "void ").replace("var b=box.querySelector('.vbody')", "var b=null") + footer()
write(path, s); urls.append(path)

# ---------- policy pages (the homepage used to hold these; old #anchors redirect here) ----------
for k, title, desc in (("support", "UpVerse Support & Contact", "Get help with the UpVerse Bible app: widgets, language, gifts, Prayer Wall, and how to contact us."),
                       ("privacy", "UpVerse Privacy Policy", "How the UpVerse Bible app handles your information."),
                       ("terms", "UpVerse Terms of Use", "Terms of use for the UpVerse Bible app.")):
    path = f"/{k}/"
    s = head(f"{title} | UpVerse Bible", desc, path) + header()
    s += '<section class="sec"><div class="wrap narrow">' + re.sub(r"<h2>(.*?)</h2>", r'<h1 class="h1">\1</h1>', SEC[k].replace("<section ", '<section class="info" '), count=1).replace("<h3>", '<h2 style="font-size:18px;margin:18px 0 4px">').replace("</h3>", "</h2>") + '</div></section>' + footer()
    write(path, s); urls.append(path)

# ---------- saved verses (local only, never indexed) ----------
path = "/saved/"
s = head("Saved verses | UpVerse Bible", "Verses you saved on this device.", path, extra='<meta name="robots" content="noindex">\n') + header()
s += '''<section class="sec"><div class="wrap narrow"><h1 class="h1">Saved verses</h1><p class="lead">Verses you save are kept on this device only. No account needed.</p>
<div id="cont"></div><div id="saved"></div><p id="none" class="muted" hidden>Nothing saved yet. While reading a chapter, tap a verse and choose <strong>Save</strong>.</p>
<p><a class="btn" href="/bible/">Read the Bible</a></p></div></section>
<script>(function(){var L=[];try{L=JSON.parse(localStorage.getItem('upv_saved')||'[]')}catch(e){}var box=document.getElementById('saved');
function e(t){var x=document.createElement('div');x.textContent=t;return x.innerHTML}
function draw(){if(!L.length){document.getElementById('none').hidden=false;box.innerHTML='';return}
box.innerHTML=L.map(function(v,i){return '<div class="card" style="margin-bottom:14px"><blockquote>'+e(v.t)+'<cite>'+e(v.r)+' (KJV)</cite></blockquote><p class="actions"><a class="btn2" href="'+v.u+'">Open chapter</a><button class="btn2" data-i="'+i+'" type="button">Remove</button></p></div>'}).join('');
box.querySelectorAll('button').forEach(function(b){b.onclick=function(){L.splice(+b.dataset.i,1);try{localStorage.setItem('upv_saved',JSON.stringify(L))}catch(e){}draw()}})}draw();})();</script>''' + footer()
write(path, s)

# ---------- audio Bible landing ----------
POP_CH = [(18,23,"The Lord is my shepherd"),(18,91,"Under the shadow of the Almighty"),(42,3,"For God so loved the world"),(44,8,"Nothing can separate us"),
          (45,13,"The love chapter"),(39,5,"The Sermon on the Mount"),(0,1,"In the beginning"),(22,53,"The suffering servant"),
          (42,14,"Let not your heart be troubled"),(18,121,"My help cometh from the Lord"),(48,6,"The armour of God"),(65,21,"A new heaven and a new earth")]
path = "/audio-bible/"
s = head("Free Audio Bible KJV Online: Listen to Every Chapter | UpVerse Bible",
         "Listen to the whole King James Bible free online. All 1,189 chapters read aloud, with the text on screen so you can follow along.", path) + header(active="audio")
s += '<section class="sec"><div class="wrap"><h1 class="h1">Listen to the Bible</h1><p class="lead">The whole King James Bible read aloud, free. Every chapter plays right on the page, with the words in front of you. Tap any verse number to jump there.</p>'
s += '<h2>Start with a favorite</h2><ul class="rows play">'
s += "".join(f'<li><a href="/bible/{bslug(b)}/{c}/"><i aria-hidden="true">{svg("head",18)}</i><b>{bname(b)} {c}</b><span>{t}</span></a></li>' for b, c, t in POP_CH)
s += '</ul><h2>Every book</h2>'
for label, rng in (("Old Testament", range(0, 39)), ("New Testament", range(39, 66))):
    s += f'<p class="bsec">{label}</p><div class="bgrid">' + "".join(f'<a href="/bible/{bslug(b)}/">{html.escape(bfull(b))}<small>{len(KJV[b])}</small></a>' for b in rng) + '</div>'
s += '<p class="muted" style="margin-top:26px">The default narration is Barry Hays reading the Berean Standard Bible (free, CC0 recording). The King James Version is also available, read by an AI voice ("Michael", from the open Kokoro model) exactly as written.</p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)

# ---------- search ----------
IDX = {"books": [[bfull(b), bslug(b), len(KJV[b])] for b in range(66)],
       "pages": [[f"{ref(b,c,vs)}: {t}", f"/verses/{sl}/", "Verse explained"] for sl, b, c, vs, t, _ in VERSES]
              + [[f"Bible verses about {lab}", f"/verses/{sl}/", "Topic"] for sl, k, lab, _, _ in TOPICS]
              + [[st[1], f"/stories/{st[0]}/", "Bible story"] for st in STORIES]
              + [[f"{r} devotional & prayer", f"/devotional/{sl}/", "Devotional"] for _, r, sl, _, _, _ in DEVPAGES]
              + [["Bible timeline", "/bible-timeline/", "Guide"], ["Prophecies about Jesus", "/prophecies-about-jesus/", "Guide"],
                 ["Verse of the Day", "/verse-of-the-day/", "Daily"], ["Audio Bible", "/audio-bible/", "Listen"]]}
os.makedirs(f"{SITE}/search", exist_ok=True)
json.dump(IDX, open(f"{SITE}/search/index.json", "w"), ensure_ascii=False, separators=(",", ":"))
json.dump(KJV, open(f"{SITE}/search/kjv.json", "w"), ensure_ascii=False, separators=(",", ":"))
path = "/search/"
s = head("Search the Bible (KJV) | UpVerse Bible", "Search the King James Bible by reference, word or topic.", path, extra='<meta name="robots" content="noindex,follow">\n') + header(active="search")
s += '''<section class="sec"><div class="wrap narrow"><h1 class="h1">Search the Bible</h1>
<form class="sbox" role="search" onsubmit="return false"><label class="sr" for="q">Search</label><input id="q" type="search" placeholder="John 3:16 or a word" autocomplete="off"><button class="btn" type="submit">Search</button></form>
<p class="muted">Search by Bible reference, book, topic, story, or any word in the King James Bible.</p><div id="res" aria-live="polite"></div>
<div id="sugg"><p class="qlab">Popular searches</p><nav class="qchips" aria-label="Popular searches"><a href="?q=John+3%3A16">John 3:16</a><a href="?q=Psalm+23">Psalm 23</a><a href="?q=Psalm+91">Psalm 91</a><a href="?q=anxiety">Anxiety</a><a href="?q=peace">Peace</a><a href="?q=strength">Strength</a><a href="?q=love">Love</a></nav>
<p class="qlab">Browse instead</p><nav class="qchips" aria-label="Browse"><a href="/bible/">All 66 books</a><a href="/verses/">Verses by topic</a><a href="/prayers/">Prayers</a><a href="/stories/">Bible stories</a><a href="/devotional/">Devotionals</a></nav></div></div></section>
<script>try{if(new URLSearchParams(location.search).get("q")){document.getElementById("sugg").hidden=true;document.getElementById("res").style.minHeight="150vh"}}catch(e){}</script>
<style>#res .rh{margin-top:30px!important}#res a.card.hit{padding:14px 18px;border-radius:12px;margin-top:8px}#res a.card.hit strong{font:700 16.5px Inter,sans-serif;color:var(--accentText)}#res a.card.hit p{margin-top:2px}#res a.kvh p{font:400 17px/1.6 Literata,Georgia,serif;color:var(--text)}</style>
<script>(function(){var q=document.getElementById('q'),res=document.getElementById('res'),IDX=null,KJV=null;
function e(t){var x=document.createElement('div');x.textContent=t;return x.innerHTML}
var AB={gen:'genesis',ex:'exodus',exo:'exodus',lev:'leviticus',num:'numbers',deut:'deuteronomy',dt:'deuteronomy',josh:'joshua',judg:'judges',ps:'psalms',psa:'psalms',psalm:'psalms',prov:'proverbs',pr:'proverbs',eccl:'ecclesiastes',isa:'isaiah',jer:'jeremiah',ezek:'ezekiel',dan:'daniel',matt:'matthew',mt:'matthew',mk:'mark',lk:'luke',jn:'john',rom:'romans',gal:'galatians',eph:'ephesians',phil:'philippians',col:'colossians',heb:'hebrews',jas:'james',rev:'revelation',song:'song of solomon'};
function norm(s){return s.toLowerCase().replace(/[^a-z0-9 ]/g,' ').replace(/\\s+/g,' ').trim()}
function findBook(n){n=norm(n);n=AB[n]||n;var m=null;IDX.books.forEach(function(b,i){var bn=norm(b[0]);if(bn===n||(!m&&n.length>2&&bn.indexOf(n)===0))m=[i,b]});return m}
function go(){var v=q.value.trim();history.replaceState(null,'','?q='+encodeURIComponent(v));document.getElementById('sugg').hidden=!!v;if(!v){res.innerHTML='';return}
var out=[],m=v.match(/^(.+?)\\s*(\\d+)(?:\\s*[:.]\\s*(\\d+))?\\s*$/);
if(m){var b=findBook(m[1]);if(b){var c=+m[2];if(c>=1&&c<=b[1][2]){var u='/bible/'+b[1][1]+'/'+c+'/'+(m[3]?'#v'+m[3]:'');out.push('<a class="card hit" href="'+u+'"><strong>'+e(b[1][0]+' '+c+(m[3]?':'+m[3]:''))+'</strong><p>Open in the Bible reader</p></a>')}}}
var b2=findBook(v);if(b2&&!m)out.push('<a class="card hit" href="/bible/'+b2[1][1]+'/"><strong>'+e(b2[1][0])+'</strong><p>'+b2[1][2]+' chapters</p></a>');
var n=norm(v);IDX.pages.forEach(function(p){if(norm(p[0]).indexOf(n)>=0)out.push('<a class="card hit" href="'+p[1]+'"><strong>'+e(p[0])+'</strong><p>'+e(p[2])+'</p></a>')});
res.innerHTML=(out.length?'<h2 class="rh">Pages <span>'+Math.min(out.length,30)+(out.length>30?' of '+out.length:'')+'</span></h2>':'')+out.slice(0,30).join('')+'<div id="kw"></div>';
if(m||n.length<3)res.style.minHeight='';if(!m&&n.length>=3){var kw=document.getElementById('kw');kw.innerHTML='<p class="muted">Searching the whole Bible…</p>';
(KJV?Promise.resolve(KJV):fetch('/search/kjv.json').then(function(r){return r.json()})).then(function(K){KJV=K;var hits=[],re=new RegExp('\\\\b'+n.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&'),'i');
for(var bi=0;bi<K.length&&hits.length<50;bi++)for(var ci=0;ci<K[bi].length&&hits.length<50;ci++)for(var vi=0;vi<K[bi][ci].length&&hits.length<50;vi++){if(re.test(K[bi][ci][vi]))hits.push([bi,ci,vi])}
res.style.minHeight='';kw.innerHTML=hits.length?'<h2 class="rh">Verses containing “'+e(v)+'” <span>'+(hits.length>=50?'first 50':hits.length)+'</span></h2>'+hits.map(function(h){var bk=IDX.books[h[0]],r=bk[0]+' '+(h[1]+1)+':'+(h[2]+1);return '<a class="card hit kvh" href="/bible/'+bk[1]+'/'+(h[1]+1)+'/#v'+(h[2]+1)+'"><strong>'+e(r)+'</strong><p>'+e(K[h[0]][h[1]][h[2]]).replace(new RegExp('('+n.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')+')','ig'),'<mark>$1</mark>')+'</p></a>'}).join('')+(hits.length>=50?'<p class="muted">Showing the first 50 verses.</p>':''):'<p class="muted">No verses found with that word.</p>'})}}
var P0=new URLSearchParams(location.search).get('q');if(P0&&P0.trim().length>=3)fetch('/search/kjv.json').then(function(r){return r.json()}).then(function(K){KJV=KJV||K}).catch(function(){});
fetch('/search/index.json').then(function(r){return r.json()}).then(function(d){IDX=d;var p=P0;if(p){q.value=p;go()}else{res.style.minHeight=''}});
var t;q.addEventListener('input',function(){clearTimeout(t);t=setTimeout(function(){if(IDX)go()},350)});q.form.addEventListener('submit',function(){if(IDX)go()});q.focus();})();</script>''' + footer()
write(path, s)
