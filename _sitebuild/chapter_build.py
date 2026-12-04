# exec'd from site.py: one page per KJV chapter (/bible/<book>/<chapter>/), one per book, and the /bible/ index.
AUDIO_RAW = "https://raw.githubusercontent.com/upversebible/upverse-audio/main/kjv3/"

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
CH_JS = """<script>(function(){var a=document.getElementById('chap-audio'),root=document.documentElement,box=document.querySelector('.vs');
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
CH_CSS = """<style>:root{--fs:21px}.vs p{margin:0 0 12px;font-size:var(--fs);line-height:1.75;padding:6px 10px;border-radius:10px;cursor:pointer}.vs p.on{background:var(--tint)}.vs p.sel{outline:2px solid var(--accent)}
.vs a.vn{display:inline-block;min-width:28px;font-size:14px;font-weight:700;color:var(--accentText);text-decoration:none;vertical-align:super;margin-right:4px}
.vs .r{color:var(--accentText)}.chnav{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:26px 0}.chnav a{min-height:56px;display:inline-flex;align-items:center}
.chgrid{display:flex;flex-wrap:wrap;gap:10px}.chgrid a{display:inline-flex;align-items:center;justify-content:center;min-width:56px;height:56px;border:1px solid var(--line);border-radius:12px;font-weight:600;font-size:18px;text-decoration:none;color:inherit;background:var(--card)}
.tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0}.tools select,.tools button{min-height:48px;border:1px solid var(--line);border-radius:12px;background:var(--card);color:var(--text);font:600 17px Inter,sans-serif;padding:0 12px;cursor:pointer}
.tools .grp{display:flex;align-items:center;gap:6px;max-width:100%}
.tools #pbook{min-width:0;flex:0 1 auto}
@media(max-width:360px){.tools .grp:has(#pbook){flex-wrap:wrap}}.tools label{font-weight:600;font-size:16px;color:var(--muted)}#fsv{min-width:28px;text-align:center;font-weight:600}
@media(min-width:900px){.player.sticky{position:sticky;top:8px;z-index:5;box-shadow:0 8px 24px rgba(0,0,0,.06)}}.autol{display:flex;align-items:center;gap:8px;margin-top:10px;font-size:16px}.autol input{width:22px;height:22px}
#vbar{position:fixed;left:50%;transform:translateX(-50%);bottom:14px;z-index:20;background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:0 12px 40px rgba(0,0,0,.18);padding:10px 12px;display:flex;flex-wrap:wrap;align-items:center;gap:8px;max-width:calc(100% - 20px)}
#vbar[hidden]{display:none}@media(max-width:640px){#vbar{left:10px;right:10px;transform:none;max-width:none;justify-content:center}}#vbar button{min-height:48px;padding:0 14px;border:1px solid var(--line);border-radius:12px;background:var(--bg2);color:var(--text);font:600 16px Inter,sans-serif;cursor:pointer}#vref{font-weight:700;margin:0 6px}#vmsg{font-size:15px;color:var(--muted)}</style>"""

TOTAL = sum(len(KJV[b]) for b in range(66))
flat = [(b, c + 1) for b in range(66) for c in range(len(KJV[b]))]
for i, (b, c) in enumerate(flat):
    verses = KJV[b][c - 1]; n = len(verses)
    r = f"{bname(b)} {c}"; path = f"/bible/{bslug(b)}/{c}/"
    t = TIM.get(f"{b}_{c}", [0.0] * n)
    first = verses[0]
    lead_ = f"Read and listen to {r} (KJV), all {n} verses read aloud. "
    room_ = 158 - len(lead_)
    desc = lead_ + (f"\"{first[:room_-3]}…\"" if len(first) + 2 > room_ else f"\"{first}\"")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Bible", "item": BASE + "/bible/"},
            {"@type": "ListItem", "position": 2, "name": bfull(b), "item": f"{BASE}/bible/{bslug(b)}/"},
            {"@type": "ListItem", "position": 3, "name": r, "item": BASE + path}]},
        {"@type": "AudioObject", "name": f"{r} KJV audio", "contentUrl": f"{AUDIO_RAW}b{b}_c{c}.m4a", "encodingFormat": "audio/mp4", "inLanguage": "en"}]})
    s = head(f"{r} KJV: Read & Listen (Audio Bible) | UpVerse Bible", desc, path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{CH_CSS}\n') + header(active="read")
    s += f'<section class="sec" style="padding-bottom:20px"><div class="wrap" style="max-width:820px">'
    s += f'<p class="muted" style="margin:0 0 10px"><a href="/bible/">Bible</a> › <a href="/bible/{bslug(b)}/">{html.escape(bfull(b))}</a> › {c}</p>'
    s += f'<span class="pill">King James Version</span><h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 18px">{r}</h1>'
    s += f'<div class="player sticky"><strong>Listen to {r}</strong><div class="muted">Read aloud by Michael (AI voice). Tap a verse number to play from there, or tap a verse to copy, share or save it.</div><audio id="chap-audio" controls preload="none" src="{AUDIO_RAW}b{b}_c{c}.m4a"></audio><label class="autol"><input type="checkbox" id="auto"> Keep playing the next chapter</label></div>'
    s += f'<div class="tools"><div class="grp"><label for="pbook">Go to</label><select id="pbook" aria-label="Book"></select><select id="pch" aria-label="Chapter"></select><button id="pgo" type="button">Go</button></div>'
    s += '<div class="grp"><label>Text size</label><button id="fsm" type="button" aria-label="Smaller text">A−</button><span id="fsv">21</span><button id="fsp" type="button" aria-label="Larger text">A+</button></div>'
    s += '<div class="grp"><label for="spd">Speed</label><select id="spd"><option value="0.75">0.75×</option><option value="1">1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option></select></div></div>'
    s += f'<div class="vs" style="margin-top:10px" data-book="{bslug(b)}" data-ch="{c}" data-ref="{r}">'
    for v, txt in enumerate(verses, 1):
        tv = t[v - 1] if v - 1 < len(t) else 0
        s += f'<p id="v{v}" data-t="{tv}"><a class="vn" href="#v{v}" data-t="{tv}">{v}</a><span>{vhtml(b, c, v)}</span></p>'
    s += '</div>'
    extra = [f'<a href="/verses/{sl}/">{html.escape(rr)}: {html.escape(tt)}</a>' for sl, rr, tt in VERSE_PAGE.get((b, c), [])]
    extra += [f'<a href="/stories/{sl}/">The story of {html.escape(tt)}</a>' for sl, tt in STORY_PAGE.get((b, c), [])]
    extra += [f'<a href="{u_}">{html.escape(t_)}</a>' for u_, t_ in dict(TOPIC_PAGE.get((b, c), [])).items()]
    if extra: s += '<h2 style="font-size:24px;margin:30px 0 10px">More on this chapter</h2><p class="links">' + "".join(extra) + '</p>'
    prev_ = flat[i - 1] if i else None; next_ = flat[i + 1] if i + 1 < len(flat) else None
    s += '<div class="chnav">'
    s += f'<a class="btn2" href="/bible/{bslug(prev_[0])}/{prev_[1]}/">← {bname(prev_[0])} {prev_[1]}</a>' if prev_ else '<span></span>'
    s += f'<a class="btn2" id="nextch" href="/bible/{bslug(next_[0])}/{next_[1]}/">{bname(next_[0])} {next_[1]} →</a>' if next_ else '<span></span>'
    s += '</div></div></section>' + appbox() + '<div id="vbar" hidden role="toolbar" aria-label="Verse actions"><span id="vref"></span><button id="vplay" type="button">▶ Play</button><button id="vcopy" type="button">Copy</button><button id="vshare" type="button">Share</button><button id="vsave" type="button">Save</button><span id="vmsg" aria-live="polite"></span></div>' + f'<script>var BOOKS={BOOKS_JS};</script>' + CH_JS + footer()
    write(path, s); urls.append(path)

# book pages
for b in range(66):
    path = f"/bible/{bslug(b)}/"; nc = len(KJV[b])
    s = head(f"{bfull(b)} KJV - Read & Listen to All {nc} Chapters | UpVerse Bible",
             f"The book of {bfull(b)} in the King James Version: all {nc} chapter{'s' if nc > 1 else ''}, each read aloud, free.", path,
             extra=CH_CSS) + header()
    s += f'<section class="sec"><div class="wrap" style="max-width:820px"><p class="muted" style="margin:0 0 10px"><a href="/bible/">Bible</a> › {html.escape(bfull(b))}</p>'
    s += f'<span class="pill">{"Old" if b < 39 else "New"} Testament · KJV</span><h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">{html.escape(bfull(b))}</h1>'
    s += f'<p class="lead">Choose a chapter to read it and hear it read aloud.</p><div class="chgrid">'
    s += "".join(f'<a href="/bible/{bslug(b)}/{c}/" aria-label="{bname(b)} {c}">{c}</a>' for c in range(1, nc + 1))
    s += '</div></div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

# index
path = "/bible/"
s = head("Read the Bible Online Free: KJV Audio Bible, Every Chapter | UpVerse Bible",
         "Read and listen to the whole King James Bible online, free: all 66 books and 1,189 chapters, each read aloud, with Jesus' words in red.", path) + header()
s += '<section class="sec"><div class="wrap"><span class="pill">King James Version</span><h1 style="font-size:clamp(34px,5vw,52px);margin:16px 0 0">Read &amp; listen to the Bible</h1><p class="lead">All 66 books of the King James Bible. Pick a book, then a chapter, and press play to hear it read aloud.</p>'
for label, rng in (("Old Testament", range(0, 39)), ("New Testament", range(39, 66))):
    s += f'<h2 style="margin:40px 0 14px">{label}</h2><p class="links">' + "".join(f'<a href="/bible/{bslug(b)}/">{html.escape(bfull(b))}</a>' for b in rng) + '</p>'
s += '</div></section>' + appbox() + footer()
write(path, s); urls.append(path)
