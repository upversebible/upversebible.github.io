#!/usr/bin/env python3
"""BSB reader: /bsb/ (index), /bsb/<book>/ and /bsb/<book>/<chapter>/ for all 1,189 chapters.
Berean Standard Bible v5.24 (public domain) read by Barry Hays (public domain audio), the default edition since TW's Dec 7 2026
decision. The KJV pages at /bible/ stay as they are; every BSB chapter links to its KJV twin and back.
Data: the-bible-live/bsb/{data.json,b/<book>.json (v,t,r,note),w/<book>.json} (built from upverse-studio readalong_hays_v1).
Look and behaviour reuse CH_CSS/CH_JS from _sitebuild/chapter_build.py; words light up as Hays reads them.
  python3 -I _tools/bsb_reader.py
"""
import os, re, json, html
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(SITE, "_tools")
exec(open(os.path.join(T, "theme.py")).read())
SRC = os.path.join(SITE, "the-bible-live", "bsb")
D = json.load(open(os.path.join(SRC, "data.json")))
AUDIO = D["audio"]  # .../bsb-hays-v1/b{b}_c{c}.m4a
NAMES = D["n"]
BOOK = [json.load(open(os.path.join(SRC, "b", f"{b}.json"))) for b in range(66)]

_cb = open(os.path.join(SITE, "_sitebuild", "chapter_build.py")).read()
_g = {}
exec(re.search(r'^CH_JS = """.*?"""$', _cb, re.S | re.M).group(0), _g)
exec(re.search(r'^CH_CSS = """.*?"""$', _cb, re.S | re.M).group(0), _g)
CH_CSS = _g["CH_CSS"].replace("</style>", ".vs .w{border-radius:4px;transition:background .1s}.vs p.on .w.on{background:#e2b85766}"
    ".vnote{display:block;font:500 13px Inter,system-ui,sans-serif;color:var(--muted);margin-top:2px}.vmiss{color:var(--muted);font-style:italic}"
    ".edsw{display:inline-flex;align-items:center;gap:6px;font:600 15px Inter,system-ui,sans-serif;margin:0 0 14px}</style>")
CH_JS = (_g["CH_JS"].replace("+' (KJV)\\n'", "+' (BSB)\\n'").replace("title:r+' (KJV)'", "title:r+' (BSB)'")
         .replace("location.href='/bible/'+B[+bs.value][1]", "location.href='/bsb/'+B[+bs.value][1]"))
assert CH_JS.count("(BSB)") == 2 and "'/bsb/'+B" in CH_JS

def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
def bfull(b): return NAMES[b]
def bname(b): return "Psalm" if NAMES[b] == "Psalms" else NAMES[b]
def bslug(b): return {65: "revelation-of-john", 21: "song-of-solomon"}.get(b) or slugify(NAMES[b])  # same URL slugs as the KJV reader
def write(path, s):
    os.makedirs(f"{SITE}{path}", exist_ok=True); open(f"{SITE}{path}index.html", "w").write(s)

# KJV twin slugs: the KJV reader uses the app's names (e.g. "Revelation of John" -> revelation-of-john); check they exist.
for b in range(66):
    assert os.path.isdir(f"{SITE}/bible/{bslug(b)}"), bslug(b)

BOOKS_JS = json.dumps([[bfull(b), bslug(b), D["c"][b]] for b in range(66)], separators=(",", ":"))
WORD_JS = """<script>(function(){var a=document.getElementById('chap-audio'),box=document.querySelector('.vs');if(!a||!box)return;
var W=null;fetch('/the-bible-live/bsb/w/'+box.dataset.b+'.json').then(function(r){return r.ok?r.json():null}).then(function(j){W=j&&j[+box.dataset.ch-1]}).catch(function(){});
var last=null;function loop(){requestAnimationFrame(loop);if(a.paused||!W)return;var p=box.querySelector('p.on');if(!p){if(last){last.classList.remove('on');last=null}return}
var v=+p.id.slice(1),wt=W[v-1],sp=p.querySelectorAll('.w'),el=null;if(wt&&wt.length===sp.length){var t=a.currentTime,k=-1;for(var q=0;q<wt.length;q++)if(wt[q]<=t+.05)k=q;if(k>=0)el=sp[k]}
if(el!==last){if(last)last.classList.remove('on');if(el)el.classList.add('on');last=el}}requestAnimationFrame(loop);
try{localStorage.setItem('upv_ed','bsb')}catch(e){}})();</script><!--UPV-RESUME--><script src="/assets/resume.js?v=1" defer></script>"""

def verse_html(b, c, v, txt, red):
    ws = txt.split(" ")
    out = []
    for k, w in enumerate(ws):
        r = red == 1 or (isinstance(red, str) and k < len(red) and red[k] == "1")
        out.append(f'<span class="w{" r" if r else ""}">{html.escape(w)}</span>')
    return " ".join(out)

urls = []
import runpy
_reading_guides = runpy.run_path(os.path.join(SITE, "_sitebuild", "audio_guides.py"))
flat = [(b, c + 1) for b in range(66) for c in range(D["c"][b])]
for i, (b, c) in enumerate(flat):
    J = BOOK[b]; verses = J["v"][c - 1]; ts = J["t"][c - 1]; notes = (J.get("note") or {}).get(str(c), {})
    n = len(verses); r = f"{bname(b)} {c}"; path = f"/bsb/{bslug(b)}/{c}/"; kjv = f"/bible/{bslug(b)}/{c}/"
    au = AUDIO.replace("{b}", str(b)).replace("{c}", str(c))
    first = next((x for x in verses if x), "")
    lead_ = f"Read and listen to {r} (BSB), read aloud by Barry Hays. "
    room_ = 158 - len(lead_)
    desc = lead_ + (f"\"{first[:room_-3]}…\"" if len(first) + 2 > room_ else f"\"{first}\"")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Bible (BSB)", "item": BASE + "/bsb/"},
            {"@type": "ListItem", "position": 2, "name": bfull(b), "item": f"{BASE}/bsb/{bslug(b)}/"},
            {"@type": "ListItem", "position": 3, "name": r, "item": BASE + path}]},
        {"@type": "AudioObject", "name": f"{r} BSB audio, read by Barry Hays", "contentUrl": au, "encodingFormat": "audio/mp4", "inLanguage": "en"}]})
    s = head(f"{r} BSB: Read & Listen (Audio Bible) | UpVerse Bible", desc, path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{CH_CSS}\n') + header(active="read")
    s += '<section class="sec rd" style="padding-bottom:20px"><div class="wrap" style="max-width:760px">'
    s += f'<p class="crumbs"><a href="/bsb/">Bible</a> › <a href="/bsb/{bslug(b)}/">{html.escape(bfull(b))}</a> › {c}</p>'
    pv = flat[i - 1] if i else None; nx = flat[i + 1] if i + 1 < len(flat) else None
    s += '<div class="rdtop"><div><h1 class="h1 rdh">' + r + '</h1><p class="rds">Berean Standard Bible · read by Barry Hays</p></div><nav class="pn" aria-label="Chapters">'
    s += (f'<a href="/bsb/{bslug(pv[0])}/{pv[1]}/" aria-label="Previous chapter: {bname(pv[0])} {pv[1]}">‹</a>' if pv else '')
    s += (f'<a href="/bsb/{bslug(nx[0])}/{nx[1]}/" aria-label="Next chapter: {bname(nx[0])} {nx[1]}">›</a>' if nx else '') + '</nav></div>'
    s += f'<a class="edsw" href="{kjv}" onclick="try{{localStorage.setItem(\'upv_ed\',\'kjv\')}}catch(e){{}}">Read {r} in the King James Version →</a>'
    s += (f'<div class="chapter-modes" role="group" aria-label="Chapter mode" hidden><button type="button" data-chapter-mode="read" aria-pressed="true">Read</button>'
          f'<button type="button" data-chapter-mode="listen" aria-pressed="false">Listen</button></div><div class="player sticky"><div class="prow"><strong>Listen</strong>'
          f'<audio id="chap-audio" controls preload="none" src="{au}" aria-label="{r}, read by Barry Hays"></audio></div>')
    s += '<div class="tools"><div class="grp"><label for="spd">Speed</label><select id="spd"><option value="0.75">0.75×</option><option value="1">1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option></select></div>'
    s += '<div class="grp"><span class="lbl" id="tsl">Text size</span><button id="fsm" type="button" aria-label="Smaller text">A−</button><span id="fsv" aria-live="polite">21</span><button id="fsp" type="button" aria-label="Larger text">A+</button></div>'
    s += '<label class="autol"><input type="checkbox" id="auto"> Auto-play next chapter</label></div></div>'
    s += '<details class="goto" open><summary>Go to another chapter</summary><div class="tools"><div class="grp"><label for="pbook">Book</label><select id="pbook"></select><label for="pch">Chapter</label><select id="pch"></select><button id="pgo" type="button">Go</button></div></div></details>'
    s += '<p class="rhint">Tap a verse number to listen from there. Tap a verse to copy, share or save it.</p>'
    s += f'<div class="vs" data-book="{bslug(b)}" data-b="{b}" data-ch="{c}" data-ref="{r}">'
    for v, txt in enumerate(verses, 1):
        tv = ts[v - 1] if v - 1 < len(ts) and ts[v - 1] is not None else 0
        if not txt:
            s += (f'<p id="v{v}" data-t="{tv}"><a class="vn" href="#v{v}" data-t="{tv}">{v}</a><span class="vmiss">The Berean Standard Bible leaves this verse out of its main text. '
                  f'<a href="{kjv}#v{v}">Read it in the KJV</a>.</span></p>')
            continue
        note = notes.get(str(v))
        s += (f'<p id="v{v}" data-t="{tv}"><a class="vn" href="#v{v}" data-t="{tv}">{v}</a><span>{verse_html(b, c, v, txt, (J.get("r") or {}).get(f"{c}:{v}"))}</span>'
              + (f'<small class="vnote">{html.escape(note)}</small>' if note else '') + '</p>')
    s += '</div><div class="chnav">'
    s += f'<a class="btn2" href="/bsb/{bslug(pv[0])}/{pv[1]}/">← {bname(pv[0])} {pv[1]}</a>' if pv else '<span></span>'
    s += f'<a class="btn2" id="nextch" href="/bsb/{bslug(nx[0])}/{nx[1]}/">{bname(nx[0])} {nx[1]} →</a>' if nx else '<span></span>'
    s += ('</div><p class="muted" style="font-size:14px">Scripture: Berean Standard Bible (BSB), public domain. Audio: Barry Hays, public domain. '
          f'Also read <a href="{kjv}">{r} in the King James Version</a>.</p>')
    s += ('<p class="appmini"><img src="/icon-192.png" alt="" width="44" height="44"><span><b>UpVerse for iPhone:</b> a daily verse on your Home Screen, the whole Bible and prayers. No ads.</span>'
          f'<a href="{APP}">Get the free app</a></p></div></section>')
    s += ('<div id="vbar" hidden role="toolbar" aria-label="Verse actions"><span id="vref"></span><button id="vplay" type="button">Play</button><button id="vcopy" type="button">Copy</button>'
          '<button id="vshare" type="button">Share</button><button id="vsave" type="button">Save</button><span id="vmsg" aria-live="polite"></span></div>')
    s += f"<script>var BOOKS={BOOKS_JS};</script>" + CH_JS + WORD_JS + footer()
    write(path, _reading_guides["audio_guide"](path, s)); urls.append(path)

for b in range(66):
    path = f"/bsb/{bslug(b)}/"; nc = D["c"][b]
    s = head(f"{bfull(b)} BSB: Read & Listen to All {nc} Chapters | UpVerse Bible",
             f"The book of {bfull(b)} in the Berean Standard Bible: all {nc} chapter{'s' if nc > 1 else ''}, each read aloud by Barry Hays, free.", path,
             extra=CH_CSS) + header(active="read")
    s += f'<section class="sec"><div class="wrap" style="max-width:860px"><p class="crumbs"><a href="/bsb/">Bible</a> › {html.escape(bfull(b))}</p>'
    s += f'<span class="pill">{"Old" if b < 39 else "New"} Testament · Berean Standard Bible</span><h1 class="h1">The Book of {html.escape(bfull(b))}</h1>'
    s += f'<p class="lead">{nc} chapter{"s" if nc > 1 else ""}. Choose one to read it and hear it read aloud. <a href="/bible/{bslug(b)}/">King James Version</a></p><div class="chgrid">'
    s += "".join(f'<a href="/bsb/{bslug(b)}/{c}/" aria-label="{bname(b)} {c}">{c}</a>' for c in range(1, nc + 1))
    s += '</div></div></section>' + footer()
    write(path, _reading_guides["book_guide"](path, s)); urls.append(path)

GROUPS = [("Old Testament", [("The Law", range(0, 5)), ("History", range(5, 17)), ("Poetry and Wisdom", range(17, 22)), ("Major Prophets", range(22, 27)), ("Minor Prophets", range(27, 39))]),
          ("New Testament", [("The Gospels", range(39, 43)), ("History", range(43, 44)), ("Letters of Paul", range(44, 57)), ("General Letters", range(57, 65)), ("Prophecy", range(65, 66))])]
path = "/bsb/"
s = head("Read the Bible Online Free (BSB Audio Bible, Every Chapter) | UpVerse Bible",
         "Read and listen to the whole Bible online, free: the Berean Standard Bible, all 66 books and 1,189 chapters, read aloud by Barry Hays, with Jesus' words in red.", path) + header(active="read")
s += ('<section class="sec"><div class="wrap"><span class="pill">Berean Standard Bible</span><h1 class="h1">Read &amp; listen to the Bible</h1>'
      '<p class="lead">The Berean Standard Bible (BSB) audio Bible, free in your browser: all 66 books and 1,189 chapters, read aloud by Barry Hays, with each word highlighted as he reads. Choose a book, then a chapter, or listen along around the clock on <a href="/the-bible-live/">The Bible, Live</a>. Prefer the King James Version? <a href="/bible/" onclick="try{localStorage.setItem(\'upv_ed\',\'kjv\')}catch(e){}">Read the KJV</a>.</p>'
      '<div class="sbox bfind"><label class="sr" for="bf">Find a book</label><input id="bf" type="search" placeholder="Find a book, e.g. Psalms or John" autocomplete="off"></div>')
for label, groups in GROUPS:
    s += f'<div class="bgrp"><h2>{label}</h2>'
    for gname, rng in groups:
        s += f'<p class="bsec">{gname}</p><div class="bgrid">' + "".join(f'<a href="/bsb/{bslug(b)}/" data-n="{html.escape(bfull(b).lower())}">{html.escape(bfull(b))}<small>{D["c"][b]}</small></a>' for b in rng) + '</div>'
    s += '</div>'
s += '<p id="bnone" class="muted" hidden>No book matches that name.</p>'
s += """</div></section><script>(function(){var i=document.getElementById('bf'),A=[].slice.call(document.querySelectorAll('.bgrid a')),no=document.getElementById('bnone');
i.addEventListener('input',function(){var q=i.value.trim().toLowerCase().replace(/^(1st|first) /,'1 ').replace(/^(2nd|second) /,'2 ');var n=0;A.forEach(function(a){var m=!q||a.dataset.n.indexOf(q)>-1;a.hidden=!m;if(m)n++});
document.querySelectorAll('.bgrid').forEach(function(g){var v=[].some.call(g.children,function(a){return!a.hidden});g.hidden=!v;g.previousElementSibling.hidden=!v});no.hidden=n>0})})();</script>"""
s += '<style>.bgrid a[hidden],.bgrid[hidden],.bsec[hidden]{display:none}</style>' + footer()
write(path, s); urls.append(path)
json.dump(urls, open(os.path.join(T, "bsb_urls.json"), "w"))
print(len(urls), "pages")
