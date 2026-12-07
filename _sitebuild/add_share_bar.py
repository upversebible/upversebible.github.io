"""Adds a "Share UpVerse" bar (Facebook share link + native share + copy link) to the main pages,
just above the daily-verse email box (or before </main>). Idempotent: an existing bar is replaced
with the current version. Run from the repo root.

v2 (Dec 6, after ChatGPT's source QA):
- the no-JS Facebook link uses each page's own canonical URL (it always pointed at the home page);
- the JS share/copy URL is built from the page's <link rel=canonical> (falls back to the path without index.html), so preview hosts and /index.html variants are never shared;
- "Share" only appears where the browser has a share sheet; "Copy link" is always offered with JS;
- a cancelled share (AbortError) stays quiet, any other share failure falls back to copying;
- if copying is blocked, a selectable link box is shown instead of failing silently.
"""
import glob, os, re
from urllib.parse import quote

MARK, END = '<!--UPV-SHARE-->', '<!--/UPV-SHARE-->'
SITE = 'https://upversebible.com/'

JS = ('<script>(function(){var s=document.currentScript.parentNode,c=document.querySelector(\'link[rel="canonical"]\'),b=((c&&c.href)||(location.origin+location.pathname.replace(/index\\.html$/,""))).split("#")[0],u=b+(b.indexOf("?")<0?"?":"&")+"utm_source=share&utm_medium=sharebar";'
      's.querySelector(".upv-fb").href="https://www.facebook.com/sharer/sharer.php?u="+encodeURIComponent(u);'
      'var m=s.querySelector(".upv-share-msg"),f=s.querySelector(".upv-share-fallback"),sb=s.querySelector(".upv-share"),cb=s.querySelector(".upv-copy");'
      'function show(){f.value=u;f.hidden=false;f.focus();f.select();m.textContent="Copy this link to share it."}'
      'function copy(){if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(u).then(function(){f.hidden=true;m.textContent="Link copied. Paste it anywhere to share."},show)}else{show()}}'
      'cb.hidden=false;cb.addEventListener("click",copy);'
      'if(navigator.share){sb.hidden=false;sb.addEventListener("click",function(){navigator.share({title:document.title,url:u}).then(function(){m.textContent=""},function(e){if(!e||e.name!=="AbortError"){copy()}})})}'
      '})();</script>')


def bar(page_url):
    fb = 'https://www.facebook.com/sharer/sharer.php?u=' + quote(page_url, safe='')
    return (MARK + '<style>#share-upverse [hidden]{display:none!important}</style><section class="sec" id="share-upverse" style="padding-top:8px;padding-bottom:8px"><div class="wrap" style="max-width:640px;text-align:center">'
            '<h2 style="margin:0 0 6px">Share UpVerse</h2>'
            '<p class="muted" style="margin:0 0 14px">Know someone who would like to read or listen to the Bible? Send them this page.</p>'
            '<p style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:0">'
            f'<a class="btn2 upv-fb" href="{fb}" target="_blank" rel="noopener">Share on Facebook</a>'
            '<button class="btn2 upv-share" type="button" hidden>Share</button>'
            '<button class="btn2 upv-copy" type="button" hidden>Copy link</button></p>'
            '<input class="upv-share-fallback" type="text" readonly hidden aria-label="Link to this page" '
            'style="display:block;width:100%;max-width:520px;margin:10px auto 0;padding:8px;font:inherit;box-sizing:border-box">'
            '<p class="small muted upv-share-msg" style="margin:8px 0 0;min-height:1.2em" aria-live="polite"></p>'
            + JS +
            '</div></section>' + END + '\n')


def page_url(p):
    d = os.path.dirname(p)
    return SITE + (d + '/' if d else '')


pages = ['index.html', 'the-bible-live/index.html', 'verse-of-the-day/index.html',
         'bible-gateway-alternative/index.html', 'dwell-alternative/index.html',
         'free-audio-bible-no-ads/index.html', 'youversion-alternative/index.html'] + sorted(glob.glob('verses/*/index.html'))
old = re.compile(re.escape(MARK) + r'.*?' + re.escape(END) + r'\n?', re.S)
n = 0
for p in pages:
    try:
        s = open(p).read()
    except FileNotFoundError:
        continue
    b = bar(page_url(p))
    if MARK in s:
        s2 = old.sub(lambda _: b, s, count=1)
    elif '<!--UPV-EMAIL-SIGNUP-->' in s:
        s2 = s.replace('<!--UPV-EMAIL-SIGNUP-->', b + '<!--UPV-EMAIL-SIGNUP-->', 1)
    elif s.count('</main>') == 1:
        s2 = s.replace('</main>', b + '</main>', 1)
    else:
        continue
    if s2 != s:
        open(p, 'w').write(s2); n += 1
print(n, 'pages updated')
