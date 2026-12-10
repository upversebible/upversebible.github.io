"""Adds a slim "Get the app" bar pinned to the bottom of the screen on phones and tablets
(the header "Get the app" button is hidden in the menu below 980px, and Apple's Smart App Banner
does not show inside the Facebook, Instagram or Pinterest browsers, where most phone visitors arrive).

- Shown only below 980px wide, never on Android, never on The Bible, Live (player controls) or the 404 page.
- Waits until the visitor scrolls a little, stays out of the way of the analytics choice box (#upv-cb),
  and can be closed (stays closed for 7 days).
- Links straight to the App Store; the existing site-wide click script adds the pt/ct campaign tokens
  and the GoatCounter "appstore-click-*" event, so these taps are counted like every other App Store link.

Idempotent: re-running replaces the block. Run from the repo root."""
import glob, re

MARK, END = '<!--UPV-APPBAR-->', '<!--/UPV-APPBAR-->'
SKIP = ('the-bible-live/', '404.html', 'bsb-hays-preview/', '_')

TEXT = {
    'en': ('UpVerse Bible app', 'Free on the App Store', 'Get', 'Close'),
    'es': ('App UpVerse Biblia', 'Gratis en el App Store', 'Obtener', 'Cerrar'),
    'pt': ('App UpVerse Bíblia', 'Grátis na App Store', 'Obter', 'Fechar'),
    'fr': ('App UpVerse Bible', 'Gratuite sur l’App Store', 'Obtenir', 'Fermer'),
    'de': ('UpVerse Bibel-App', 'Kostenlos im App Store', 'Laden', 'Schließen'),
}

CSS = ('#upv-appbar{position:fixed;left:10px;right:10px;bottom:10px;z-index:9990;display:none;align-items:center;gap:12px;'
       'max-width:560px;margin:0 auto;padding:10px 10px 10px 12px;background:var(--card,#fff);color:var(--text,#24221F);'
       'border:1px solid var(--line,#E6E1D6);border-radius:16px;box-shadow:0 8px 28px rgba(0,0,0,.18);'
       'transform:translateY(140%);transition:transform .35s ease;padding-bottom:calc(10px + env(safe-area-inset-bottom,0px))}'
       '#upv-appbar.on{transform:none}'
       '#upv-appbar img{width:44px;height:44px;border-radius:10px;flex:none}'
       '#upv-appbar .t{flex:1;min-width:0;line-height:1.25}'
       '#upv-appbar .t b{display:block;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'
       '#upv-appbar .t span{font-size:13px;opacity:.75}'
       '#upv-appbar .g{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:999px;'
       'background:#8B2332;color:#fff;font-weight:700;font-size:16px;text-decoration:none;flex:none}'
       '#upv-appbar .x{flex:none;width:32px;height:44px;border:0;background:none;color:inherit;opacity:.55;font-size:22px;line-height:1;cursor:pointer;padding:0}'
       'body.upv-appbar-pad{padding-bottom:84px}'
       '@media(min-width:980px){#upv-appbar{display:none!important}body.upv-appbar-pad{padding-bottom:0}}'
       '@media(prefers-reduced-motion:reduce){#upv-appbar{transition:none}}')

JS = ('(function(){var b=document.getElementById("upv-appbar"),K="upv_appbar_closed",W=7*864e5;'
      'if(!b||/Android/i.test(navigator.userAgent)||matchMedia("(min-width:980px)").matches)return;'
      'try{var c=+localStorage.getItem(K);if(c&&Date.now()-c<W)return}catch(e){}'
      'b.style.display="flex";document.body.classList.add("upv-appbar-pad");'
      'function cb(){var x=document.getElementById("upv-cb");return x&&x.offsetParent!==null}'
      'function up(){if(cb()){b.classList.remove("on");return}if(scrollY>120)b.classList.add("on")}'
      'addEventListener("scroll",up,{passive:true});setInterval(up,1500);setTimeout(function(){if(!cb())b.classList.add("on")},6000);'
      'b.querySelector(".x").addEventListener("click",function(){b.classList.remove("on");document.body.classList.remove("upv-appbar-pad");'
      'try{localStorage.setItem(K,Date.now())}catch(e){}'
      'if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:"appbar-closed",title:"App bar closed",event:true})})})();')


def block(lang):
    name, sub, get, close = TEXT[lang]
    return (MARK + '<style>' + CSS + '</style>'
            '<div id="upv-appbar" role="region" aria-label="' + name + '">'
            '<img src="/icon-192.png" alt="" width="44" height="44">'
            '<div class="t"><b>' + name + '</b><span>' + sub + '</span></div>'
            '<a class="g" href="https://apps.apple.com/app/id6839408539">' + get + '</a>'
            '<button class="x" type="button" aria-label="' + close + '">&times;</button></div>'
            '<script>' + JS + '</script>' + END + '\n')


n = 0
for p in sorted(glob.glob('**/*.html', recursive=True)):
    if p.startswith(SKIP) or '/_' in p or p.startswith('bsb-hays-preview'):
        continue
    s = open(p, encoding='utf-8').read()
    if 'apple-itunes-app' not in s or s.count('</body>') != 1:
        continue
    m = re.search(r'<html[^>]*\blang="([a-z]{2})', s)
    lang = m.group(1) if m and m.group(1) in TEXT else 'en'
    s = re.sub(re.escape(MARK) + r'.*?' + re.escape(END) + r'\n?', '', s, flags=re.S)
    s = s.replace('</body>', block(lang) + '</body>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    n += 1
print(n, 'pages updated')
