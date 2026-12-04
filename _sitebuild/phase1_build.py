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

for i, r, slug, dv, dev, chap in DEVPAGES:
    path = f"/devotional/{slug}/"
    txt = plain(dv["segs"])
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": f"{r} Devotional and Prayer",
                     "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse"},
                     "isPartOf": {"@type": "WebSite", "name": "UpVerse", "url": BASE + "/"}})
    s = head(f"{r} Devotional & Prayer (KJV) | UpVerse Bible", f"{r} (KJV): \"{txt[:120]}{'…' if len(txt) > 120 else ''}\" A short devotional on this verse and a prayer you can pray today.",
             path, extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="votd")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/verse-of-the-day/">Verse of the Day</a> › Devotionals › {html.escape(r)}</p>'
    s += f'<span class="pill">Daily devotional</span><h1 class="h1">{html.escape(r)}: devotional and prayer</h1>'
    s += f'<blockquote>{seg_html(dv["segs"])}<cite>{html.escape(r)} (KJV)</cite></blockquote>'
    s += f'<p class="actions"><a class="btn2" href="{chap}">{svg("book")} Read the chapter</a><a class="btn2" href="{chap}">{svg("head")} Listen</a></p>'
    s += '<h2>Reflection</h2>' + "".join(f"<p>{html.escape(x)}</p>" for x in dev["b"].split("\n\n"))
    s += f'<h2>Prayer</h2><p class="prayer">{html.escape(dev["p"])}</p>'
    s += '<p class="muted">The reflection and prayer are written by the UpVerse team to help you think about the verse. They are not Scripture.</p>'
    s += '</div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

# ---------- verse of the day ----------
TODAY = datetime.date(2026, 12, 3)
ti = day_index(TODAY)
VOTD_JS = """<script>(function(){var d=new Date(),s=new Date(d.getFullYear(),0,0),day=Math.floor((d-s)/864e5),y=d.getFullYear();
if(((y%4===0&&y%100!==0)||y%400===0)&&day>59)day--;var i=(day-1+365)%365;var box=document.getElementById('votd');if(!box||box.dataset.i==String(i))return;
fetch('/daily/'+i+'.json').then(function(r){return r.json()}).then(function(v){function e(t){var x=document.createElement('div');x.textContent=t;return x.innerHTML}
box.querySelector('.vt').innerHTML=v.segs.map(function(s){return s[1]?'<span class="r">'+e(s[0])+'</span>':e(s[0])}).join('');
box.querySelector('.vr').textContent=v.ref+' (KJV)';box.querySelectorAll('.vdev').forEach(function(a){a.href=v.url});box.querySelectorAll('.vchap').forEach(function(a){a.href=v.chap});
var b=box.querySelector('.vbody');if(b){b.textContent=(v.body.split('\\n\\n')[0]||'')}var p=box.querySelector('.vpray');if(p){p.textContent=v.prayer}box.dataset.i=i;}).catch(function(){});})();</script>"""

def votd_card(full=False):
    dv = DAILY[ti]; r = dv["ref"]; dev = DEVO.get(r, {"b": "", "p": ""}); p = parse_ref(r)
    chap = f"/bible/{bslug(p[0])}/{p[1]}/#v{p[2][0]}"; durl = f"/devotional/{slugify(r)}/"
    s = f'<div class="votd" id="votd" data-i="{ti}">' + ('<figure class="vfig"><img src="/img/home/votd-jesus-960.webp" srcset="/img/home/votd-jesus-640.webp 640w, /img/home/votd-jesus-960.webp 960w" sizes="(max-width:820px) 100vw, 780px" alt="Portrait of Jesus Christ looking at the viewer in golden evening light" width="960" height="720"></figure>' if full else '') + f'<span class="pill">{svg("sun",16)} Verse of the Day</span>'
    s += f'<blockquote><span class="vt">{seg_html(dv["segs"])}</span><cite class="vr">{html.escape(r)} (KJV)</cite></blockquote>'
    if full:
        s += '<h2>Today\'s devotional</h2>' + f'<p class="vbody">{html.escape(dev["b"].split(chr(10)+chr(10))[0])}</p>'
        s += f'<h2>Today\'s prayer</h2><p class="prayer vpray">{html.escape(dev["p"])}</p>'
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
s += f'<section class="sec"><div class="wrap"><span class="pill">Verse of the Day</span><h1 class="h1">Daily devotionals</h1><p class="lead">{len(DEVPAGES)} short devotionals on well-loved verses, each with a prayer. They are listed in Bible order, so you can find a verse quickly.</p>'
_byb = {}
for _, r, sl, dv, _, _ in DEVPAGES:
    _pr = parse_ref(r); _byb.setdefault(_pr[0] if _pr else 99, []).append((_pr[1] if _pr else 0, _pr[2][0] if _pr else 0, r, sl, dv))
s += '<nav class="jump" aria-label="Jump to a book">' + "".join(f'<a href="#d{b}">{html.escape(bfull(b))}</a>' for b in sorted(_byb) if b < 99) + '</nav>'
for b in sorted(_byb):
    s += f'<div class="dgrp" id="d{b}"><h2>{html.escape(bfull(b)) if b < 99 else "More"}</h2><ul class="rows">' + "".join(f'<li><a href="/devotional/{sl}/"><b>{html.escape(r)}</b><span>{html.escape(plain(dv["segs"])[:84])}…</span></a></li>' for _c, _v, r, sl, dv in sorted(_byb[b])) + '</ul></div>'
s += '</div></section>' + appbox() + footer()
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
s += '<p class="muted" style="margin-top:26px">The narration is an AI voice ("Michael", from the open Kokoro model), reading the King James text exactly as written.</p></div></section>' + appbox() + footer()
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
<form class="sbox" role="search" onsubmit="return false"><label class="sr" for="q">Search</label><input id="q" type="search" placeholder="Try John 3:16, Psalm 91, anxiety, or a word" autocomplete="off"><button class="btn" type="submit">Search</button></form>
<p class="muted">Search by Bible reference, book, topic, story, or any word in the King James Bible.</p><div id="res" aria-live="polite"></div></div></section>
<script>(function(){var q=document.getElementById('q'),res=document.getElementById('res'),IDX=null,KJV=null;
function e(t){var x=document.createElement('div');x.textContent=t;return x.innerHTML}
var AB={gen:'genesis',ex:'exodus',exo:'exodus',lev:'leviticus',num:'numbers',deut:'deuteronomy',dt:'deuteronomy',josh:'joshua',judg:'judges',ps:'psalms',psa:'psalms',psalm:'psalms',prov:'proverbs',pr:'proverbs',eccl:'ecclesiastes',isa:'isaiah',jer:'jeremiah',ezek:'ezekiel',dan:'daniel',matt:'matthew',mt:'matthew',mk:'mark',lk:'luke',jn:'john',rom:'romans',gal:'galatians',eph:'ephesians',phil:'philippians',col:'colossians',heb:'hebrews',jas:'james',rev:'revelation',song:'song of solomon'};
function norm(s){return s.toLowerCase().replace(/[^a-z0-9 ]/g,' ').replace(/\\s+/g,' ').trim()}
function findBook(n){n=norm(n);n=AB[n]||n;var m=null;IDX.books.forEach(function(b,i){var bn=norm(b[0]);if(bn===n||(!m&&n.length>2&&bn.indexOf(n)===0))m=[i,b]});return m}
function go(){var v=q.value.trim();history.replaceState(null,'','?q='+encodeURIComponent(v));if(!v){res.innerHTML='';return}
var out=[],m=v.match(/^(.+?)\\s*(\\d+)(?:\\s*[:.]\\s*(\\d+))?\\s*$/);
if(m){var b=findBook(m[1]);if(b){var c=+m[2];if(c>=1&&c<=b[1][2]){var u='/bible/'+b[1][1]+'/'+c+'/'+(m[3]?'#v'+m[3]:'');out.push('<a class="card hit" href="'+u+'"><strong>'+e(b[1][0]+' '+c+(m[3]?':'+m[3]:''))+'</strong><p>Open in the Bible reader</p></a>')}}}
var b2=findBook(v);if(b2&&!m)out.push('<a class="card hit" href="/bible/'+b2[1][1]+'/"><strong>'+e(b2[1][0])+'</strong><p>'+b2[1][2]+' chapters</p></a>');
var n=norm(v);IDX.pages.forEach(function(p){if(norm(p[0]).indexOf(n)>=0)out.push('<a class="card hit" href="'+p[1]+'"><strong>'+e(p[0])+'</strong><p>'+e(p[2])+'</p></a>')});
res.innerHTML=(out.length?'<h2 class="rh">Pages <span>'+Math.min(out.length,30)+(out.length>30?' of '+out.length:'')+'</span></h2>':'')+out.slice(0,30).join('')+'<div id="kw"></div>';
if(!m&&n.length>=3){var kw=document.getElementById('kw');kw.innerHTML='<p class="muted">Searching the whole Bible…</p>';
(KJV?Promise.resolve(KJV):fetch('/search/kjv.json').then(function(r){return r.json()})).then(function(K){KJV=K;var hits=[],re=new RegExp('\\\\b'+n.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&'),'i');
for(var bi=0;bi<K.length&&hits.length<50;bi++)for(var ci=0;ci<K[bi].length&&hits.length<50;ci++)for(var vi=0;vi<K[bi][ci].length&&hits.length<50;vi++){if(re.test(K[bi][ci][vi]))hits.push([bi,ci,vi])}
kw.innerHTML=hits.length?'<h2 class="rh">Verses containing “'+e(v)+'” <span>'+(hits.length>=50?'first 50':hits.length)+'</span></h2>'+hits.map(function(h){var bk=IDX.books[h[0]],r=bk[0]+' '+(h[1]+1)+':'+(h[2]+1);return '<a class="card hit" href="/bible/'+bk[1]+'/'+(h[1]+1)+'/#v'+(h[2]+1)+'"><strong>'+e(r)+'</strong><p>'+e(K[h[0]][h[1]][h[2]]).replace(new RegExp('('+n.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')+')','ig'),'<mark>$1</mark>')+'</p></a>'}).join('')+(hits.length>=50?'<p class="muted">Showing the first 50 verses.</p>':''):'<p class="muted">No verses found with that word.</p>'})}}
fetch('/search/index.json').then(function(r){return r.json()}).then(function(d){IDX=d;var p=new URLSearchParams(location.search).get('q');if(p){q.value=p;go()}});
var t;q.addEventListener('input',function(){clearTimeout(t);t=setTimeout(function(){if(IDX)go()},350)});q.form.addEventListener('submit',function(){if(IDX)go()});q.focus();})();</script>''' + footer()
write(path, s)
