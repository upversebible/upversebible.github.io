#!/usr/bin/env python3
"""Make The Bible, Live default to the Berean Standard Bible read by Barry Hays, with the KJV (Michael) as a switch.
TW decision, Dec 7 2026: BSB/Hays is the default everywhere; KJV stays available.
Patches the live the-bible-live/index.html in place (the older generator, bible_live_page.py, is behind the live page).
Edition data: the-bible-live/bsb/{data.json,b/,w/} (Hays) next to the KJV files in the-bible-live/{data.json,b/,w/}.
Choice: ?ed=kjv|bsb, remembered in localStorage 'upv_live_ed'; anyone who never chose gets BSB.
  python3 -I _tools/bible_live_bsb.py
"""
import os
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(SITE, "the-bible-live", "index.html")
s = open(P).read()
if "upv_live_ed" in s:
    raise SystemExit("already patched")

KJV_AU = "AU='https://raw.githubusercontent.com/upversebible/upverse-audio/main/kjv3b/'"
ED_JS = ("ED=(function(){var q=null;try{q=new URLSearchParams(location.search).get('ed')}catch(e){}"
         "if(q==='kjv'||q==='bsb'){try{localStorage.setItem('upv_live_ed',q)}catch(e){}return q}"
         "try{return localStorage.getItem('upv_live_ed')==='kjv'?'kjv':'bsb'}catch(e){return'bsb'}})(),"
         "PFX=ED==='bsb'?'bsb/':'',"
         "AU=ED==='bsb'?'https://raw.githubusercontent.com/upversebible/upverse-audio/main/bsb-hays-v1/':'https://raw.githubusercontent.com/upversebible/upverse-audio/main/kjv3b/'")

DESC_OLD = "Listen to the whole King James Bible on a shared 24/7 schedule."
DESC_NEW = "Listen to the whole Bible on a shared 24/7 schedule, read by Barry Hays (Berean Standard Bible), or switch to the King James Version."
TR_OLD = "The King James Version (KJV), read by Michael, an AI narrator voice. Jesus{q} words are shown in red on screen, like a red-letter Bible."
TR_NEW = ("The Berean Standard Bible (BSB), a modern, public-domain translation, read by Barry Hays. "
          "You can switch to the King James Version (KJV), read by Michael, an AI narrator voice. "
          "In both, Jesus{q} words are shown in red on screen, like a red-letter Bible.")

R = [
    (KJV_AU, ED_JS, 1),
    ("fetch('w/'+b+'.json')", "fetch(PFX+'w/'+b+'.json')", 1),
    ("fetch('b/'+b+'.json')", "fetch(PFX+'b/'+b+'.json')", 1),
    ("fetch('data.json',", "fetch(PFX+'data.json',", 1),
    ("$('read').href='/bible/'+slug", "$('read').href=(ED==='bsb'?'/bsb/':'/bible/')+slug", 1),
    (DESC_OLD, DESC_NEW, None),
    ("The King James Bible, read aloud 24/7.", "The whole Bible, read aloud 24/7.", None),
    ("Yes. The King James Bible is read aloud around the clock", "Yes. The Bible is read aloud around the clock", None),
    (TR_OLD.format(q="\\u2019"), TR_NEW.format(q="\\u2019"), None),
    (TR_OLD.format(q="’"), TR_NEW.format(q="’"), None),
    ('<p class="by">Listen to the KJV on one shared reading schedule. · by <a href="/app/">UpVerse</a></p>',
     '<p class="by"><span id="edl">Berean Standard Bible, read by Barry Hays</span>, on one shared reading schedule. · by <a href="/app/">UpVerse</a></p>'
     '<p class="ed" style="margin:-18px 0 22px"><a id="edsw" href="?ed=kjv" style="color:#fff;font:600 14px Inter,system-ui,sans-serif;opacity:.85">Switch to the King James Version</a></p>', 1),
    ("The whole King James Bible plays from Genesis 1:1", "The whole Bible plays from Genesis 1:1", 1),
    # BSB audio is 85 h 35 min (sum of the-bible-live/bsb/data.json "d"); the KJV is just over 100 hours (Dec 16 2026)
    ("A full reading takes about four and a quarter days, so over a month the whole Bible is read about seven times.",
     'A full reading takes a little over three and a half days, so over a month the whole Bible is read about eight times.', 1),
    ('About 102 hours, a little over four days of nonstop listening. That means the whole Bible is read aloud about seven times every month on The Bible, Live.',
     'About 86 hours, a little over three and a half days of nonstop listening, in the Berean Standard Bible read by Barry Hays. That means the whole Bible is read aloud about eight times every month on The Bible, Live. The King James Version takes a little longer: just over 100 hours, or about seven times a month.', None),
    ("The narration is Michael, an AI voice, reading every chapter of the King James Version.",
     "By default it is the Berean Standard Bible, read by Barry Hays. You can switch to the King James Version, read by Michael, an AI voice.", 1),
    ("Scripture: King James Version (public domain in the U.S.) · Audio: AI narration",
     "Scripture: Berean Standard Bible (public domain) and King James Version (public domain in the U.S.) · Audio: Barry Hays (public domain) and AI narration", 1),
]
for old, new, n in R:
    c = s.count(old)
    if c == 0 or (n is not None and c != n):
        raise SystemExit(f"expected {n} of {old[:70]!r}, found {c}")
    s = s.replace(old, new)

# label + switch link follow the chosen edition
SW = ("<script>(function(){var k=window.ED==='kjv'||(function(){try{return localStorage.getItem('upv_live_ed')==='kjv'}catch(e){return false}})();"
      "try{var q=new URLSearchParams(location.search).get('ed');if(q)k=q==='kjv'}catch(e){}"
      "var l=document.getElementById('edl'),w=document.getElementById('edsw');if(!l||!w)return;"
      "if(k){l.textContent='King James Version, read by Michael (AI voice)';w.textContent='Switch to the Berean Standard Bible (Barry Hays)';w.href='?ed=bsb'}"
      "})();</script>")
i = s.find('<p class="ed"')
j = s.find("</p>", i) + 4
s = s[:j] + SW + s[j:]
open(P, "w").write(s)
print("patched", P)
