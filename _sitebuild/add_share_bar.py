"""Adds a "Share UpVerse" bar (Facebook share link + native share / copy link) to the main pages,
just above the daily-verse email box (or before </main>). Idempotent. Run from the repo root."""
import glob

MARK = '<!--UPV-SHARE-->'
BAR = (MARK + '<section class="sec" id="share-upverse" style="padding-top:8px;padding-bottom:8px"><div class="wrap" style="max-width:640px;text-align:center">'
       '<h2 style="margin:0 0 6px">Share UpVerse</h2>'
       '<p class="muted" style="margin:0 0 14px">Know someone who would like to read or listen to the Bible? Send them this page.</p>'
       '<p style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:0">'
       '<a class="btn2 upv-fb" href="https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fupversebible.com%2F" target="_blank" rel="noopener">Share on Facebook</a>'
       '<button class="btn2 upv-share" type="button">Share or copy link</button></p>'
       '<p class="small muted upv-share-msg" style="margin:8px 0 0;min-height:1.2em" aria-live="polite"></p>'
       '<script>(function(){var s=document.currentScript.parentNode,u=location.origin+location.pathname+"?utm_source=share&utm_medium=sharebar";'
       's.querySelector(".upv-fb").href="https://www.facebook.com/sharer/sharer.php?u="+encodeURIComponent(u);'
       'var m=s.querySelector(".upv-share-msg");s.querySelector(".upv-share").addEventListener("click",function(){'
       'if(navigator.share){navigator.share({title:document.title,url:u}).catch(function(){})}'
       'else if(navigator.clipboard){navigator.clipboard.writeText(u).then(function(){m.textContent="Link copied. Paste it anywhere to share."},function(){m.textContent=u})}'
       'else{m.textContent=u}})})();</script>'
       '</div></section><!--/UPV-SHARE-->\n')

pages = ['index.html', 'the-bible-live/index.html', 'verse-of-the-day/index.html',
         'bible-gateway-alternative/index.html', 'dwell-alternative/index.html',
         'free-audio-bible-no-ads/index.html', 'youversion-alternative/index.html'] + sorted(glob.glob('verses/*/index.html'))
n = 0
for p in pages:
    try:
        s = open(p).read()
    except FileNotFoundError:
        continue
    if MARK in s:
        continue
    if '<!--UPV-EMAIL-SIGNUP-->' in s:
        s = s.replace('<!--UPV-EMAIL-SIGNUP-->', BAR + '<!--UPV-EMAIL-SIGNUP-->', 1)
    elif s.count('</main>') == 1:
        s = s.replace('</main>', BAR + '</main>', 1)
    else:
        continue
    open(p, 'w').write(s); n += 1
print(n, 'pages updated')
