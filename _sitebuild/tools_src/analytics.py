#!/usr/bin/env python3
"""Privacy-friendly website analytics + App Store click attribution (no cookies, no personal data).
Every page carries one small switch block between <!--UPV-ANALYTICS--> markers. It does nothing until codes are set:
  python3 -I _tools/analytics.py --goatcounter upversebible --apple-pt 123456789
    --goatcounter CODE : the site code you registered at goatcounter.com (loads gc.zgo.at/count.js, cookieless)
    --apple-pt N       : your App Store Connect provider token (App Analytics > Acquisition > Campaigns), adds
                         pt=N&ct=web-<section>&mt=8 to App Store links when tapped, so App Store Connect shows
                         downloads from the website by section. Clicks are also counted as GoatCounter events.
    --ga G-XXXX        : Google Analytics 4, loaded only after the visitor taps OK in a small bottom notice
  python3 -I _tools/analytics.py --off      # switch everything off again
Also adds/removes the matching paragraph in the privacy policy. Edits the generator (theme.py) and all HTML.
"""
import os, re, sys, glob, argparse
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!--UPV-ANALYTICS-->", "<!--/UPV-ANALYTICS-->"
PRIV_START, PRIV_END = "<!--UPV-PRIVACY-ANALYTICS-->", "<!--/UPV-PRIVACY-ANALYTICS-->"

def block(gc="", pt="", ga=""):
    gc = re.sub(r"[^a-z0-9-]", "", gc.lower()); pt = re.sub(r"[^0-9]", "", pt); ga = re.sub(r"[^A-Z0-9-]", "", ga.upper())
    if not gc and not pt and not ga: return START + END
    s = START
    if gc: s += f'<script data-goatcounter="https://{gc}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'
    s += "<script defer src=\"/assets/web-source.js\"></script><script>(function(){var PT='UPV_PROVIDER',SK='upv_utm',AB={facebook:'fb',instagram:'ig',tiktok:'tt',youtube:'yt',google:'gg',bing:'bg'};function cl(v,n){return String(v||'').toLowerCase().replace(/[^a-z0-9_-]/g,'').slice(0,n)}try{var q=new URLSearchParams(location.search),qs=q.get('utm_source');if(qs)sessionStorage.setItem(SK,JSON.stringify({s:qs,c:q.get('utm_campaign')||''}))}catch(x){}document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*=\"apps.apple.com\"]');if(!a)return;/*upv_skip_click*/try{if(localStorage.getItem('upv_internal')==='1'||location.hash==='#no-analytics')return}catch(_){}var seg=cl(location.pathname.split('/')[1]||'home',30)||'home',t=null;try{t=JSON.parse(sessionStorage.getItem(SK)||'null')}catch(x){}var ct='web-'+seg;if(t&&t.s){ct=((AB[cl(t.s,20)]||cl(t.s,8))+'-'+cl(t.c,30)).replace(/-$/,'').slice(0,40)}if(PT&&(a.href.indexOf('pt=')<0||(t&&t.s))){try{var u=new URL(a.href);u.searchParams.set('pt',PT);u.searchParams.set('ct',ct);u.searchParams.set('mt','8');a.href=u.toString()}catch(x){}}if(window.goatcounter&&window.goatcounter.count){window.goatcounter.count({path:'appstore-click-'+seg,title:'App Store click',event:true});if(t&&t.s)window.goatcounter.count({path:'appstore-campaign-'+ct,title:'App Store click from campaign',event:true})}if(window.gtag)window.gtag('event','appstore_click',{section:seg,app_ct:ct,source_page:location.pathname,transport_type:'beacon'})},true)})();</script>".replace("UPV_PROVIDER", pt)
    if ga: s += GA_BLOCK.replace("GAID", ga)
    return s + END

# Google Analytics 4 (TW, Dec 4 2026): loads by default outside Europe/UK/Switzerland (by time zone); in Europe (or unknown time zone) only after "OK". "No thanks", #no-analytics or the privacy-page link = never loads in that browser.
GA_BLOCK = ("<style>#upv-cb{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:640px;margin:0 auto;background:var(--card,#fff);color:var(--text,#111);"
            "border:1px solid var(--line,#ddd);border-radius:14px;box-shadow:0 6px 24px rgba(0,0,0,.18);padding:14px 16px;font:16px/1.45 Inter,system-ui,sans-serif}"
            "#upv-cb p{margin:0 0 10px}#upv-cb .r{display:flex;gap:10px;flex-wrap:wrap}#upv-cb button{min-height:44px;padding:0 18px;border-radius:10px;font:600 16px Inter,system-ui,sans-serif;cursor:pointer}"
            "#upv-cb .y{background:var(--btn,#111);color:var(--btnText,#fff);border:0}#upv-cb .n{background:transparent;color:var(--text,#111);border:1px solid var(--line,#ccc)}</style>"
            "<script>(function(){var GA='GAID',K='upv_consent';function load(){if(window.__upvga)return;window.__upvga=1;var s=document.createElement('script');s.async=1;"
            "s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};"
            "gtag('js',new Date());gtag('config',GA)}var c=null;try{c=localStorage.getItem(K)}catch(e){}if(/no-analytics/.test(location.hash)){c='no';try{localStorage.setItem(K,'no')}catch(e){}}if(c==='yes'){load();return}if(c==='no')return;var z='';try{z=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}if(z&&!/^(Europe\\/|Arctic\\/|Atlantic\\/(Canary|Madeira|Azores|Reykjavik|Faroe))/.test(z)){load();return}"
            "function show(){var b=document.createElement('div');b.id='upv-cb';b.setAttribute('role','region');b.setAttribute('aria-label','Analytics choice');"
            "b.innerHTML='<p>May we count your visit with Google Analytics? It uses cookies and helps us see which pages help people. <a href=\\\"/privacy/\\\">Privacy</a></p>"
            "<div class=\\\"r\\\"><button class=\\\"y\\\" type=\\\"button\\\">OK</button><button class=\\\"n\\\" type=\\\"button\\\">No thanks</button></div>';"
            "function set(v){try{localStorage.setItem(K,v)}catch(e){}b.remove();if(v==='yes')load()}b.querySelector('.y').onclick=function(){set('yes')};"
            "b.querySelector('.n').onclick=function(){set('no')};document.body.appendChild(b)}"
            "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',show);else show()})();</script>")

PRIV_TEXT = (PRIV_START + '<h2 style="font-size:18px;margin:18px 0 4px">Website analytics</h2><p>To understand which pages help people, upversebible.com counts '
             'page views with GoatCounter, a privacy-friendly service. It uses no cookies, does not give you a unique identifier and does not follow you '
             'across sites. We see totals only: pages viewed, the website you came from, your country, browser and screen size, and how often the App Store '
             'button is tapped.</p>' + PRIV_END)
PRIV_GA = ('<p>If you tap <strong>OK</strong> on the small analytics notice, we also use Google Analytics, which sets cookies to count returning visits and '
           'shows us approximate location (country, region, city), device type and how pages are used. If you tap <strong>No thanks</strong>, Google Analytics never loads. '
           'Google processes this data under its own privacy policy. <a href="#" onclick="try{localStorage.removeItem(\'upv_consent\')}catch(e){};location.reload();return false">Change your choice</a>.</p>')

def apply(gc, pt, ga=""):
    new = block(gc, pt, ga); n = 0
    files = [f for f in glob.glob(f"{SITE}/**/*.html", recursive=True) if "/_" not in f[len(SITE):]]
    for f in files:
        t = open(f, encoding="utf-8").read()
        if START in t: t2 = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: new, t, flags=re.S)
        elif "</body>" in t: t2 = t.replace("</body>", new + "\n</body>", 1)
        else: continue
        if f.endswith("/privacy/index.html") or f.endswith("/privacy.html"):
            t2 = re.sub(re.escape(PRIV_START) + ".*?" + re.escape(PRIV_END), "", t2, flags=re.S)
            if gc: t2 = t2.replace("</main>", "", 0)  # no-op guard
            if gc:
                i = t2.rfind("</section>", 0, t2.find("</main>")) if "</main>" in t2 else -1
                if i > 0: t2 = t2[:i] + (PRIV_TEXT.replace(PRIV_END, PRIV_GA + PRIV_END) if ga else PRIV_TEXT) + t2[i:]
        if t2 != t: open(f, "w", encoding="utf-8").write(t2); n += 1
    th = f"{SITE}/_sitebuild/theme.py"
    for p in (th, f"{SITE}/_tools/theme.py"):
        if not os.path.exists(p): continue
        s = open(p).read()
        s = re.sub(r'^ANALYTICS_BLOCK = .*$', "ANALYTICS_BLOCK = " + repr(new), s, flags=re.M)
        open(p, "w").write(s)
    print(f"pages updated: {n}; goatcounter={'on ('+gc+')' if gc else 'off'}; apple campaign token={'on' if pt else 'off'}; google analytics={'on ('+ga+', after consent)' if ga else 'off'}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--goatcounter", default=""); ap.add_argument("--apple-pt", default=""); ap.add_argument("--ga", default=""); ap.add_argument("--off", action="store_true")
    a = ap.parse_args(); apply("" if a.off else a.goatcounter, "" if a.off else a.apple_pt, "" if a.off else a.ga)
