# exec'd from site.py: one page per KJV chapter (/bible/<book>/<chapter>/), one per book, and the /bible/ index.
AUDIO_RAW = "https://raw.githubusercontent.com/upversebible/upverse-audio/main/kjv3/"
# "Jesus" pronunciation fix (Dec 4 2026): these chapters play from kjv3b with their own verse timings
KJV3B = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "/home/claude/site/_sitebuild", "kjv3b_timings.json")))

def bslug(b):
    n = NAMES[b]
    n = re.sub(r"^III ", "3 ", n); n = re.sub(r"^II ", "2 ", n); n = re.sub(r"^I ", "1 ", n)
    return slugify(n)

def bfull(b):  # "Psalms" for book titles, bname() gives "Psalm" for chapter refs
    n = NAMES[b]
    n = re.sub(r"^III ", "3 ", n); n = re.sub(r"^II ", "2 ", n); n = re.sub(r"^I ", "1 ", n)
    return n

VERSE_PAGE = {}
for s_, b_, c_, vs_, t_, _ in VERSES: VERSE_PAGE.setdefault((b_, c_), []).append((s_, ref(b_, c_, vs_), t_))
TOPIC_PAGE = {}
for sl_, k_, lab_, _, it_ in TOPICS:
    for b_, c_, _v in it_: TOPIC_PAGE.setdefault((b_, c_), []).append((f"/verses/{sl_}/", f"Bible verses about {lab_}"))
for p_ in PRAYERS:
    for b_, c_, _v in p_[7]: TOPIC_PAGE.setdefault((b_, c_), []).append((f"/prayers/{p_[0]}/", p_[1]))
STORY_PAGE = {}
for st in STORIES: STORY_PAGE.setdefault((st[3][0], st[3][1]), []).append((st[0], st[1]))

BOOKS_JS = json.dumps([[bfull(b), bslug(b), len(KJV[b])] for b in range(66)], separators=(",", ":"))
CHAPTER_CONTEXT_LINKS = {
    ("john", 2, 11): ("/life-of-jesus/miracles/water-into-wine/", "Jesus turns water into wine: John 2:1–11"),
    ("luke", 15, 10): ("/devotional/luke-15-10/", "Luke 15:10 devotional and prayer"),
    ("mark", 12, 30): ("/devotional/mark-12-30/", "Mark 12:30 devotional and prayer"),
}

CH_JS = """<script>(function(){var a=document.getElementById('chap-audio'),root=document.documentElement,box=document.querySelector('.vs');

var modes=document.querySelector('.chapter-modes'), chapterPlayer=document.querySelector('.player.sticky');
if(modes&&chapterPlayer&&a){
  function showChapterMode(mode){
    chapterPlayer.dataset.chapterView=mode;
    modes.querySelectorAll('button').forEach(function(button){
      button.setAttribute('aria-pressed',String(button.dataset.chapterMode===mode));
    });
  }
  modes.addEventListener('click',function(event){
    var button=event.target.closest('[data-chapter-mode]');
    if(!button)return;
    if(button.dataset.chapterMode==='read')a.pause();
    showChapterMode(button.dataset.chapterMode);
  });
  a.addEventListener('play',function(){showChapterMode('listen')});
  modes.hidden=false;
  showChapterMode(a.paused?'read':'listen');
}
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){}}
var savedSize=+(ls('upv_reader_fs')||ls('upv_fs'));var fs=savedSize>=16&&savedSize<=34?savedSize:21;
function setfs(n){fs=Math.max(16,Math.min(34,n));root.style.setProperty('--fs',fs+'px');ls('upv_reader_fs',fs);document.getElementById('fsv').textContent=fs}setfs(fs);
document.getElementById('fsm').onclick=function(){setfs(fs-2)};document.getElementById('fsp').onclick=function(){setfs(fs+2)};
var sp=document.getElementById('spd');sp.value=ls('upv_rate')||'1';sp.onchange=function(){a.playbackRate=+sp.value;ls('upv_rate',sp.value)};a.addEventListener('play',function(){a.playbackRate=+sp.value});
var B=BOOKS,bs=document.getElementById('pbook'),cs=document.getElementById('pch'),cur=box.dataset;
bs.innerHTML=B.map(function(b,i){return '<option value="'+i+'"'+(b[1]===cur.book?' selected':'')+'>'+b[0]+'</option>'}).join('');
function fillc(){var n=B[+bs.value][2];cs.innerHTML='';for(var i=1;i<=n;i++)cs.add(new Option(i,i));if(B[+bs.value][1]===cur.book)cs.value=cur.ch}fillc();
bs.onchange=fillc;document.getElementById('pgo').onclick=function(){location.href='/bible/'+B[+bs.value][1]+'/'+cs.value+'/'};
function save(v){ls('upv_last',JSON.stringify({u:location.pathname+(v?'#v'+v:''),r:cur.ref+(v?':'+v:''),t:Date.now()}))}save(location.hash.replace('#v',''));
document.querySelectorAll('.vs a.vn').forEach(function(x){x.addEventListener('click',function(e){e.preventDefault();a.currentTime=parseFloat(x.dataset.t||0);a.play();history.replaceState(null,'',x.getAttribute('href'));save(x.textContent)})});
var vs=[].slice.call(document.querySelectorAll('.vs p'));a.addEventListener('timeupdate',function(){var t=a.currentTime,c=null;vs.forEach(function(p){if(parseFloat(p.dataset.t)<=t+0.05)c=p});
vs.forEach(function(p){p.classList.toggle('on',p===c)});if(c&&c.dataset.last!=='1'){vs.forEach(function(p){p.dataset.last=''});c.dataset.last='1';save(c.id.slice(1))}});
var auto=document.getElementById('auto');auto.checked=ls('upv_auto')==='1';auto.onchange=function(){ls('upv_auto',auto.checked?'1':'0')};
a.addEventListener('ended',function(){var n=document.getElementById('nextch');if(auto.checked&&n)location.href=n.href+'?play=1'});
if(/[?&]play=1/.test(location.search)){var p=a.play();if(p&&p.catch)p.catch(function(){})}
var bar=document.getElementById('vbar'),sel=null;function txt(p){return p.querySelector('span').textContent}
box.addEventListener('click',function(e){var p=e.target.closest('p');if(!p||e.target.closest('a'))return;if(sel)sel.classList.remove('sel');if(sel===p){sel=null;bar.hidden=true;return}
sel=p;p.classList.add('sel');bar.hidden=false;document.getElementById('vref').textContent=cur.ref+':'+p.id.slice(1)});
function msg(m){var x=document.getElementById('vmsg');x.textContent=m;setTimeout(function(){x.textContent=''},2500)}
document.getElementById('vcopy').onclick=function(){if(!sel)return;var t='\u201c'+txt(sel)+'\u201d \u2014 '+cur.ref+':'+sel.id.slice(1)+' (KJV)\\n'+location.origin+location.pathname+'#'+sel.id;
(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){msg('Copied')},function(){msg('Press and hold the text to copy it')})};
document.getElementById('vshare').onclick=function(){if(!sel)return;var r=cur.ref+':'+sel.id.slice(1),u=location.origin+location.pathname+'?utm_source=share&utm_medium=verse#'+sel.id;
if(navigator.share)navigator.share({title:r+' (KJV)',text:'\u201c'+txt(sel)+'\u201d \u2014 '+r,url:u}).catch(function(){});else window.open('https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(u),'_blank','noopener')};
document.getElementById('vsave').onclick=function(){if(!sel)return;var L=[];try{L=JSON.parse(ls('upv_saved')||'[]')}catch(e){}var r=cur.ref+':'+sel.id.slice(1);
if(!L.some(function(x){return x.r===r}))L.unshift({r:r,t:txt(sel),u:location.pathname+'#'+sel.id});ls('upv_saved',JSON.stringify(L.slice(0,500)));msg('Saved. See it under Saved verses.')};
document.getElementById('vplay').onclick=function(){if(!sel)return;a.currentTime=parseFloat(sel.dataset.t||0);a.play()};})();</script>"""
CH_CSS = """<style>:root{--fs:21px}
.chapter-modes:not([hidden]){display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.chapter-modes button{min-height:44px;padding:7px 16px;font:600 17px Inter,system-ui,sans-serif;border:1px solid var(--line);border-radius:7px;background:var(--card);color:var(--text);cursor:pointer}.chapter-modes button[aria-pressed="true"]{background:#4a352e;border-color:#4a352e;color:#fff7e9}.chapter-modes button:focus-visible{outline:2px solid var(--accentText);outline-offset:3px}.player[data-chapter-view="read"] .prow,.player[data-chapter-view="read"] .grp:has(#spd),.player[data-chapter-view="read"] .autol{display:none}.player[data-chapter-view="read"]{position:static}.rd .goto{margin-bottom:12px}
.rdtop{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}.pn{display:flex;gap:8px;margin-top:14px}.pn a{display:grid;place-items:center;width:46px;height:46px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--text);text-decoration:none;font:500 26px/1 Inter,sans-serif;padding-bottom:3px}.pn a:hover{border-color:var(--accent);color:var(--accentText)}
.player{padding:14px 16px}.tools{gap:8px 16px;margin-top:10px}.tools select,.tools button{font-size:15px}
.vs a.vn{font:700 12.5px Inter,sans-serif}
.rdh{margin-bottom:2px!important}.rds{margin:0 0 18px;color:var(--muted);font:600 14px Inter,sans-serif;letter-spacing:.06em}
.vs{margin-top:8px}.vs p{margin:0 0 6px;font:400 var(--fs)/1.8 Literata,Georgia,serif;padding:6px 12px;border-radius:10px;cursor:pointer;color:var(--text)}.vs p.on{background:var(--tint)}.vs p.sel{outline:2px solid var(--accent)}
.vs a.vn{display:inline-block;min-width:26px;font:700 13px Inter,sans-serif;color:var(--muted);text-decoration:none;vertical-align:super;margin-right:4px}.vs a.vn:hover{color:var(--accentText)}
.vs .r{color:var(--accentText)}.rhint{font-size:15px;color:var(--muted);margin:14px 0 6px}
.chnav{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:30px 0 8px}.chnav a{min-height:56px}
.chgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(60px,1fr));gap:10px;margin-top:22px}.chgrid a{display:flex;align-items:center;justify-content:center;height:58px;border:1px solid var(--line);border-radius:12px;font-weight:600;font-size:18px;text-decoration:none;color:inherit;background:var(--card)}.chgrid a:hover{border-color:var(--accent);color:var(--accentText)}
.player .prow{display:flex;align-items:center;gap:14px}.player .prow strong{flex:none;color:var(--accentText)}.player audio{margin:0;flex:1;min-width:0}
.tools{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:12px 0 0}.tools select,.tools button{min-height:44px;border:1px solid var(--line);border-radius:999px;background:var(--bg);color:var(--text);font:600 16px Inter,sans-serif;padding:0 14px;cursor:pointer}
.tools .grp{display:flex;align-items:center;gap:8px;flex-wrap:wrap;max-width:100%}.tools #pbook{min-width:0;flex:1 1 170px;max-width:100%}.tools label,.tools .lbl{font-weight:600;font-size:15px;color:var(--muted)}#fsv{min-width:26px;text-align:center;font-weight:600}
.goto{margin:12px 0 0;border:0;padding:4px 0}.goto summary{color:var(--accentText);font-size:16px;min-height:40px;display:flex;align-items:center}.goto .tools{margin-top:6px}
@media(min-width:900px){.player.sticky{position:sticky;top:8px;z-index:5;box-shadow:var(--shadow)}}.autol{display:flex;align-items:center;gap:8px;font-size:15px;color:var(--muted);font-weight:600;min-height:44px;cursor:pointer}.autol input{width:24px;height:24px;accent-color:var(--accent)}
.morech{margin-top:30px;border-top:1px solid var(--line);padding-top:22px}.morech h2{font-size:22px!important;margin:0 0 10px!important}
#vbar{position:fixed;left:50%;transform:translateX(-50%);bottom:14px;z-index:20;background:var(--card);border:1px solid var(--line);border-radius:999px;box-shadow:0 12px 40px rgba(0,0,0,.18);padding:8px 10px;display:flex;flex-wrap:wrap;align-items:center;gap:6px;max-width:calc(100% - 20px)}
#vbar[hidden]{display:none}@media(max-width:640px){#vbar{left:10px;right:10px;transform:none;max-width:none;justify-content:center;border-radius:18px}.player .prow{flex-direction:column;align-items:stretch;gap:6px}.player audio{flex:none;width:100%;height:44px}}#vbar button{min-height:46px;padding:0 16px;border:1px solid var(--line);border-radius:999px;background:var(--bg2);color:var(--text);font:600 16px Inter,sans-serif;cursor:pointer}#vref{font-weight:700;margin:0 6px}#vmsg{font-size:15px;color:var(--muted)}</style>"""


# The preview manifest is the allowlist: never link to a missing or non-pilot edition.
BSB_PILOT_DIR = os.path.join(SITE, "bible", "bsb")
try:
    with open(os.path.join(BSB_PILOT_DIR, "preview-manifest.json"), encoding="utf-8") as manifest_file:
        BSB_PILOT = json.load(manifest_file)
except (OSError, ValueError):
    BSB_PILOT = {}
BSB_PILOT_CHAPTERS = BSB_PILOT.get("chapters", {}) if isinstance(BSB_PILOT, dict) and BSB_PILOT.get("previewOnly") is True else {}
EDITION_PREVIEW_ASSETS = (
    '<link rel="stylesheet" href="/assets/bible-editions/preview.css">'
    '<script defer src="/assets/bible-editions/preview.js"></script>'
)

def chapter_edition_switch(book, chapter):
    slug = bslug(book)
    pilot_key = f"{slug}/{chapter}"
    entry = BSB_PILOT_CHAPTERS.get(pilot_key) if isinstance(BSB_PILOT_CHAPTERS, dict) else None
    if not isinstance(entry, dict) or entry.get("bookIndex") != book or entry.get("chapter") != chapter:
        return ""
    if not os.path.isfile(os.path.join(BSB_PILOT_DIR, slug, str(chapter), "index.html")):
        return ""
    kjv_path = f"/bible/{pilot_key}/"
    bsb_path = f"/bible/bsb/{pilot_key}/"
    return (
        '<nav class="edition-switch" aria-label="Bible translation and narrator">'
        f'<a href="{bsb_path}" data-edition-link data-chapter="{bsb_path}">Berean · Barry Hays</a>'
        f'<a href="{kjv_path}" data-edition-link data-chapter="{kjv_path}" aria-current="page">KJV · Michael</a>'
        '</nav>'
    )

TOTAL = sum(len(KJV[b]) for b in range(66))
flat = [(b, c + 1) for b in range(66) for c in range(len(KJV[b]))]
for i, (b, c) in enumerate(flat):
    verses = KJV[b][c - 1]; n = len(verses)
    r = f"{bname(b)} {c}"; path = f"/bible/{bslug(b)}/{c}/"
    t = KJV3B.get(f"{b}_{c}") or TIM.get(f"{b}_{c}", [0.0] * n)
    au = AUDIO_RAW.replace("/kjv3/", "/kjv3b/") if f"{b}_{c}" in KJV3B else AUDIO_RAW
    first = verses[0]
    lead_ = f"Read and listen to {r} (KJV), all {n} verses read aloud. "
    room_ = 158 - len(lead_)
    desc = lead_ + (f"\"{first[:room_-3]}…\"" if len(first) + 2 > room_ else f"\"{first}\"")
    _kv = [x for x in VERSE_PAGE.get((b, c), []) if ":" in x[1]] or [(None, f"{bname(b)} {c}:{d[2]}", None) for d in DEV_BY_CH.get((b, c), [])[:1]]
    if _kv and not _kv[0][1].endswith(f"{c}:1"):  # name the chapter's best-known verse instead of quoting verse 1
        desc = f"Read and listen to {r} (KJV), all {n} verses read aloud, including {_kv[0][1]}. Full chapter text with audio, verse by verse."
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Bible", "item": BASE + "/bible/"},
            {"@type": "ListItem", "position": 2, "name": bfull(b), "item": f"{BASE}/bible/{bslug(b)}/"},
            {"@type": "ListItem", "position": 3, "name": r, "item": BASE + path}]},
        {"@type": "AudioObject", "name": f"{r} KJV audio", "contentUrl": f"{au}b{b}_c{c}.m4a", "encodingFormat": "audio/mp4", "inLanguage": "en"}]})
    edition_switch = chapter_edition_switch(b, c)
    s = head(f"{r} KJV: Read & Listen (Audio Bible) | UpVerse Bible", desc, path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{CH_CSS}\n' + (EDITION_PREVIEW_ASSETS if edition_switch else "")) + header(active="read")
    s += f'<section class="sec rd" style="padding-bottom:20px"><div class="wrap" style="max-width:760px">'
    s += f'<p class="crumbs"><a href="/bible/">Bible</a> › <a href="/bible/{bslug(b)}/">{html.escape(bfull(b))}</a> › {c}</p>'
    _pv = flat[i - 1] if i else None; _nx = flat[i + 1] if i + 1 < len(flat) else None
    s += '<div class="rdtop"><div><h1 class="h1 rdh">' + r + '</h1><p class="rds">King James Version</p>' + edition_switch + '</div><nav class="pn" aria-label="Chapters">'
    s += (f'<a href="/bible/{bslug(_pv[0])}/{_pv[1]}/" aria-label="Previous chapter: {bname(_pv[0])} {_pv[1]}">‹</a>' if _pv else '')
    s += (f'<a href="/bible/{bslug(_nx[0])}/{_nx[1]}/" aria-label="Next chapter: {bname(_nx[0])} {_nx[1]}">›</a>' if _nx else '') + '</nav></div>'
    s += f'<div class="chapter-modes" role="group" aria-label="Chapter mode" hidden><button type="button" data-chapter-mode="read" aria-pressed="true">Read</button><button type="button" data-chapter-mode="listen" aria-pressed="false">Listen</button></div><div class="player sticky"><div class="prow"><strong>Listen</strong><audio id="chap-audio" controls preload="none" src="{au}b{b}_c{c}.m4a" aria-label="Listen to {r}"></audio></div>'
    s += '<div class="tools"><div class="grp"><label for="spd">Speed</label><select id="spd"><option value="0.75">0.75×</option><option value="1">1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option></select></div>'
    s += '<div class="grp"><span class="lbl" id="tsl">Text size</span><button id="fsm" type="button" aria-label="Smaller text">A−</button><span id="fsv" aria-live="polite">21</span><button id="fsp" type="button" aria-label="Larger text">A+</button></div>'
    s += '<label class="autol"><input type="checkbox" id="auto"> Auto-play next chapter</label></div></div>'
    s += '<details class="goto" open><summary>Go to another chapter</summary><div class="tools"><div class="grp"><label for="pbook">Book</label><select id="pbook"></select><label for="pch">Chapter</label><select id="pch"></select><button id="pgo" type="button">Go</button></div></div></details>'
    s += '<p class="rhint">Tap a verse number to listen from there. Tap a verse to copy, share or save it.</p>'
    s += f'<div class="vs" data-book="{bslug(b)}" data-ch="{c}" data-ref="{r}">'
    for v, txt in enumerate(verses, 1):
        tv = t[v - 1] if v - 1 < len(t) else 0
        s += f'<p id="v{v}" data-t="{tv}"><a class="vn" href="#v{v}" data-t="{tv}">{v}</a><span>{vhtml(b, c, v)}</span></p>'
        related = CHAPTER_CONTEXT_LINKS.get((bslug(b), c, v))
        if related:
            related_url, related_label = related
            s += f'<div class="links"><a href="{related_url}">{related_label}</a></div>'
    s += '</div>'
    extra = [f'<a href="/verses/{sl}/">{html.escape(rr)}: {html.escape(tt)}</a>' for sl, rr, tt in VERSE_PAGE.get((b, c), [])]
    extra += [f'<a href="/stories/{sl}/">The story of {html.escape(tt)}</a>' for sl, tt in STORY_PAGE.get((b, c), [])]
    extra += [f'<a href="/devotional/{sl_}/">{html.escape(rr_)} devotional</a>' for sl_, rr_, _v in DEV_BY_CH.get((b, c), [])]
    extra += [f'<a href="{u_}">{html.escape(t_)}</a>' for u_, t_ in dict(TOPIC_PAGE.get((b, c), [])).items()]
    if extra: s += '<div class="morech"><h2>More on this chapter</h2><p class="links">' + "".join(extra) + '</p></div>'
    prev_ = flat[i - 1] if i else None; next_ = flat[i + 1] if i + 1 < len(flat) else None
    s += '<div class="chnav">'
    s += f'<a class="btn2" href="/bible/{bslug(prev_[0])}/{prev_[1]}/">← {bname(prev_[0])} {prev_[1]}</a>' if prev_ else '<span></span>'
    s += f'<a class="btn2" id="nextch" href="/bible/{bslug(next_[0])}/{next_[1]}/">{bname(next_[0])} {next_[1]} →</a>' if next_ else '<span></span>'
    s += '</div><p class="appmini"><img src="/icon-192.png" alt="" width="44" height="44"><span><b>UpVerse for iPhone:</b> a daily verse on your Home Screen, the full King James Bible and prayers. No ads.</span><a href="' + APP + '">Get the free app</a></p></div></section>' + '<div id="vbar" hidden role="toolbar" aria-label="Verse actions"><span id="vref"></span><button id="vplay" type="button">▶ Play</button><button id="vcopy" type="button">Copy</button><button id="vshare" type="button">Share</button><button id="vsave" type="button">Save</button><span id="vmsg" aria-live="polite"></span></div>' + f'<script>var BOOKS={BOOKS_JS};</script>' + CH_JS + footer()
    write(path, s); urls.append(path)

# book pages
for b in range(66):
    path = f"/bible/{bslug(b)}/"; nc = len(KJV[b])
    s = head(f"{bfull(b)} KJV - Read & Listen to All {nc} Chapters | UpVerse Bible",
             f"The book of {bfull(b)} in the King James Version: all {nc} chapter{'s' if nc > 1 else ''}, each read aloud, free.", path,
             extra=CH_CSS) + header(active="read")
    s += f'<section class="sec"><div class="wrap" style="max-width:860px"><p class="crumbs"><a href="/bible/">Bible</a> › {html.escape(bfull(b))}</p>'
    s += f'<span class="pill">{"Old" if b < 39 else "New"} Testament · King James Version</span><h1 class="h1">The Book of {html.escape(bfull(b))}</h1>'
    s += f'<p class="lead">{nc} chapter{"s" if nc > 1 else ""}. Choose one to read it and hear it read aloud.</p><div class="chgrid">'
    s += "".join(f'<a href="/bible/{bslug(b)}/{c}/" aria-label="{bname(b)} {c}">{c}</a>' for c in range(1, nc + 1))
    s += '</div></div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

# index: grouped, searchable book chooser (all 66 book links kept)
path = "/bible/"
GROUPS = [("Old Testament", [("The Law", range(0, 5)), ("History", range(5, 17)), ("Poetry and Wisdom", range(17, 22)), ("Major Prophets", range(22, 27)), ("Minor Prophets", range(27, 39))]),
          ("New Testament", [("The Gospels", range(39, 43)), ("History", range(43, 44)), ("Letters of Paul", range(44, 57)), ("General Letters", range(57, 65)), ("Prophecy", range(65, 66))])]
s = head("Read the Bible Online Free: KJV Audio Bible, Every Chapter | UpVerse Bible",
         "Read and listen to the whole King James Bible online, free: all 66 books and 1,189 chapters, each read aloud, with Jesus' words in red.", path) + header(active="read")
s += ('<section class="sec"><div class="wrap"><span class="pill">King James Version</span><h1 class="h1">Read &amp; listen to the Bible</h1>'
      '<p class="lead">Choose a book, then a chapter. Every chapter can be read aloud.</p>'
      '<a class="cont" id="cont" href="/bible/" hidden><span><small class="muted" style="display:block">Continue reading</small><strong id="contr"></strong></span><span class="btn2">Continue &rarr;</span></a>'
      '<div class="sbox bfind"><label class="sr" for="bf">Find a book</label><input id="bf" type="search" placeholder="Find a book, e.g. Psalms or John" autocomplete="off"></div>')
for label, groups in GROUPS:
    s += f'<div class="bgrp"><h2>{label}</h2>'
    for gname, rng in groups:
        s += f'<p class="bsec">{gname}</p><div class="bgrid">' + "".join(f'<a href="/bible/{bslug(b)}/" data-n="{html.escape(bfull(b).lower())}">{html.escape(bfull(b))}<small>{len(KJV[b])}</small></a>' for b in rng) + '</div>'
    s += '</div>'
s += '<p id="bnone" class="muted" hidden>No book matches that name.</p>'
s += """</div></section><script>(function(){var i=document.getElementById('bf'),A=[].slice.call(document.querySelectorAll('.bgrid a')),no=document.getElementById('bnone');
i.addEventListener('input',function(){var q=i.value.trim().toLowerCase().replace(/^(1st|first) /,'1 ').replace(/^(2nd|second) /,'2 ');var n=0;A.forEach(function(a){var m=!q||a.dataset.n.indexOf(q)>-1;a.hidden=!m;if(m)n++});
document.querySelectorAll('.bgrid').forEach(function(g){var v=[].some.call(g.children,function(a){return!a.hidden});g.hidden=!v;g.previousElementSibling.hidden=!v});no.hidden=n>0});
try{var L=JSON.parse(localStorage.getItem('upv_last')||'null');if(L&&L.u){document.getElementById('contr').textContent=L.r;var c=document.getElementById('cont');c.href=L.u;c.hidden=false}}catch(e){}})();</script>"""
s += '<style>.bgrid a[hidden],.bgrid[hidden],.bsec[hidden]{display:none}</style>' + appbox() + footer()
write(path, s); urls.append(path)
