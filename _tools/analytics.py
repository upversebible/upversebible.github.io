#!/usr/bin/env python3
"""Privacy-friendly website analytics + App Store click attribution (no cookies, no personal data).
Every page carries one small switch block between <!--UPV-ANALYTICS--> markers. It does nothing until codes are set:
  python3 -I _tools/analytics.py --goatcounter upversebible --apple-pt 123456789
    --goatcounter CODE : the site code you registered at goatcounter.com (loads gc.zgo.at/count.js, cookieless)
    --apple-pt N       : your App Store Connect provider token (App Analytics > Acquisition > Campaigns), adds
                         pt=N&ct=web-<section>&mt=8 to App Store links when tapped, so App Store Connect shows
                         downloads from the website by section. Clicks are also counted as GoatCounter events.
  python3 -I _tools/analytics.py --off      # switch everything off again
Also adds/removes the matching paragraph in the privacy policy. Edits the generator (theme.py) and all HTML.
"""
import os, re, sys, glob, argparse
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!--UPV-ANALYTICS-->", "<!--/UPV-ANALYTICS-->"
PRIV_START, PRIV_END = "<!--UPV-PRIVACY-ANALYTICS-->", "<!--/UPV-PRIVACY-ANALYTICS-->"

def block(gc="", pt=""):
    gc = re.sub(r"[^a-z0-9-]", "", gc.lower()); pt = re.sub(r"[^0-9]", "", pt)
    if not gc and not pt: return START + END
    s = START
    if gc: s += f'<script data-goatcounter="https://{gc}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'
    s += ("<script>(function(){var PT='" + pt + "';document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*=\"apps.apple.com\"]');"
          "if(!a)return;var seg=(location.pathname.split('/')[1]||'home').replace(/[^a-z0-9-]/g,'').slice(0,30)||'home';"
          "if(PT&&a.href.indexOf('pt=')<0){try{var u=new URL(a.href);u.searchParams.set('pt',PT);u.searchParams.set('ct','web-'+seg);u.searchParams.set('mt','8');a.href=u.toString()}catch(x){}}"
          "if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:'appstore-click-'+seg,title:'App Store click',event:true})},true)})();</script>")
    return s + END

PRIV_TEXT = (PRIV_START + '<h2 style="font-size:18px;margin:18px 0 4px">Website analytics</h2><p>To understand which pages help people, upversebible.com counts '
             'page views with GoatCounter, a privacy-friendly service. It uses no cookies, does not store your IP address and does not identify you or follow you '
             'across sites. We see totals only: pages viewed, the website you came from, your country, browser and screen size, and how often the App Store '
             'button is tapped.</p>' + PRIV_END)

def apply(gc, pt):
    new = block(gc, pt); n = 0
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
                if i > 0: t2 = t2[:i] + PRIV_TEXT + t2[i:]
        if t2 != t: open(f, "w", encoding="utf-8").write(t2); n += 1
    th = f"{SITE}/_sitebuild/theme.py"
    for p in (th, f"{SITE}/_tools/theme.py"):
        if not os.path.exists(p): continue
        s = open(p).read()
        s = re.sub(r'^ANALYTICS_BLOCK = .*$', "ANALYTICS_BLOCK = " + repr(new), s, flags=re.M)
        open(p, "w").write(s)
    print(f"pages updated: {n}; goatcounter={'on ('+gc+')' if gc else 'off'}; apple campaign token={'on' if pt else 'off'}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--goatcounter", default=""); ap.add_argument("--apple-pt", default=""); ap.add_argument("--off", action="store_true")
    a = ap.parse_args(); apply("" if a.off else a.goatcounter, "" if a.off else a.apple_pt)
