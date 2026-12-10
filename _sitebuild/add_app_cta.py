"""Adds two "get the app" prompts. Idempotent. Run from the repo root.

1. Verse of the Day: a card right under today's verse and devotional
   ("Get this verse on your iPhone every morning").
2. Main pages: a slim bottom bar for iPhone visitors who are NOT in Safari
   (Chrome, Instagram, Facebook, TikTok in-app browsers). Safari already shows
   Apple's own Smart App Banner from the apple-itunes-app meta tag, so the bar
   stays hidden there. Dismissible; stays hidden for 7 days after a close.
   Add ?appbar=1 to any page to force the bar on (for previews on desktop).

App Store clicks are counted by the existing UPV-ANALYTICS click handler.
"""
import glob

APP = 'https://apps.apple.com/app/id6839408539'

CARD_MARK = '<!--UPV-APPCARD-->'
CARD = (CARD_MARK +
        '<div class="upv-appcard" style="display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin:24px 0 8px;'
        'padding:18px 20px;border:1px solid var(--line,#e5e5e5);border-radius:16px;background:var(--card,#fff)">'
        '<img src="/apple-touch-icon.png" alt="" width="56" height="56" style="width:56px;height:56px;border-radius:13px;flex:none">'
        '<div style="flex:1 1 220px;min-width:0">'
        '<p style="margin:0 0 4px;font-weight:700;font-size:1.08rem">Get this verse on your iPhone every morning</p>'
        '<p class="muted" style="margin:0;font-size:.95rem">UpVerse puts a new verse from Jesus on your Lock Screen and Home Screen, '
        'with every chapter read aloud. Free, with no ads.</p></div>'
        '<a class="btn" href="' + APP + '" style="flex:none" data-goatcounter-click="appcard-votd" '
        'data-goatcounter-title="Verse of the Day app card">Download free on the App Store</a>'
        '</div><!--/UPV-APPCARD-->')

BAR_MARK = '<!--UPV-APPBAR-->'
BAR = (BAR_MARK +
       '<div id="upv-appbar" role="region" aria-label="Get the UpVerse app" style="position:fixed;left:0;right:0;bottom:0;z-index:9998;'
       'display:none;gap:12px;align-items:center;padding:10px 12px calc(10px + env(safe-area-inset-bottom));'
       'background:var(--card,#fff);color:var(--text,#111);border-top:1px solid var(--line,#ddd);box-shadow:0 -4px 18px rgba(0,0,0,.12);'
       'font:15px/1.35 Inter,system-ui,sans-serif">'
       '<button type="button" class="upv-x" aria-label="Close" style="flex:none;width:32px;height:32px;border:0;background:transparent;'
       'color:inherit;font-size:22px;line-height:1;cursor:pointer">&times;</button>'
       '<img src="/apple-touch-icon.png" alt="" width="40" height="40" style="width:40px;height:40px;border-radius:9px;flex:none">'
       '<span style="flex:1;min-width:0"><b style="display:block">UpVerse Bible</b>'
       '<span style="opacity:.75;font-size:13px">Free daily verse app. No ads.</span></span>'
       '<a href="' + APP + '" style="flex:none;padding:9px 16px;border-radius:999px;background:var(--btn,#111);color:var(--btnText,#fff);'
       'font-weight:700;text-decoration:none" data-goatcounter-click="appbar" data-goatcounter-title="App bar">Get</a></div>'
       '<script>(function(){var b=document.getElementById("upv-appbar");if(!b)return;var K="upv_appbar_x",ua=navigator.userAgent,'
       'force=/[?&]appbar=1/.test(location.search),ios=/iPhone|iPod/.test(ua)||(/iPad/.test(ua)),'
       'safari=ios&&/Safari\\//.test(ua)&&!/CriOS|FxiOS|EdgiOS|OPiOS|GSA\\/|FBAN|FBAV|Instagram|TikTok|musical_ly|Snapchat|Pinterest|LinkedInApp|Twitter/.test(ua);'
       'var t=0;try{t=+localStorage.getItem(K)||0}catch(e){}'
       'if(!force&&(!ios||safari||Date.now()-t<6048e5))return;'
       'b.style.display="flex";document.body.style.paddingBottom=(b.offsetHeight+8)+"px";'
       'b.querySelector(".upv-x").onclick=function(){b.style.display="none";document.body.style.paddingBottom="";'
       'try{localStorage.setItem(K,String(Date.now()))}catch(e){}}})();</script><!--/UPV-APPBAR-->\n')


def add_card():
    p = 'verse-of-the-day/index.html'
    s = open(p).read()
    if CARD_MARK in s:
        return 0
    i = s.find('id="votd"')
    j = s.find('<p class="actions">', i)
    if i < 0 or j < 0:
        print('card: anchor not found')
        return 0
    s = s[:j] + CARD + s[j:]
    open(p, 'w').write(s)
    return 1


def add_bar():
    pages = (['index.html', 'verse-of-the-day/index.html', 'the-bible-live/index.html', 'bible/index.html',
              'bible-reading-plan/index.html', 'audio-bible/index.html', 'free-audio-bible-no-ads/index.html',
              'bible-gateway-alternative/index.html', 'dwell-alternative/index.html', 'youversion-alternative/index.html']
             + sorted(glob.glob('verses/*/index.html')) + sorted(glob.glob('devotional/*/index.html')))
    n = 0
    for p in pages:
        try:
            s = open(p).read()
        except FileNotFoundError:
            continue
        if BAR_MARK in s or s.count('</body>') != 1:
            continue
        s = s.replace('</body>', BAR + '</body>', 1)
        open(p, 'w').write(s)
        n += 1
    return n


if __name__ == '__main__':
    print(add_card(), 'card added;', add_bar(), 'pages got the app bar')
