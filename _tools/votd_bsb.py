#!/usr/bin/env python3
"""Verse of the Day shows the BSB by default (TW, Dec 7 2026). daily/<i>.json carries 'bsb' segments and 'bsbchap'
(the KJV 'segs'/'chap' are kept). This patches the client script on the homepage, /verse-of-the-day/ and /devotional/.
Idempotent. Re-run after site builds.  python3 -I _tools/votd_bsb.py"""
import os
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in ("index.html", "verse-of-the-day/index.html", "devotional/index.html"):
    p = os.path.join(SITE, f); s = open(p).read()
    if "v.bsbchap" in s: continue
    s = s.replace("v.segs.map(", "(v.bsb||v.segs).map(", 1)
    s = s.replace("box.querySelectorAll('.vchap').forEach(function(a){a.href=v.chap});",
                  "box.querySelectorAll('.vchap').forEach(function(a){a.href=v.bsbchap||v.chap});"
                  "box.querySelectorAll('.kv').forEach(function(k){k.textContent=v.bsb?'Berean Standard Bible':'King James Version'});", 1)
    s = s.replace("box.querySelector('.vr').textContent=v.ref;",
                  "box.querySelector('.vr').textContent=v.ref+(box.querySelector('.vr').tagName==='CITE'?(v.bsb?' (BSB)':' (KJV)'):'');", 1)
    assert "v.bsbchap" in s, f
    open(p, "w").write(s); print("patched", f)
