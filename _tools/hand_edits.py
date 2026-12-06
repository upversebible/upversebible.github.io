#!/usr/bin/env python3
"""Hand edits made straight to published HTML (reviewed PRs that changed a page but not its generator).
Run LAST in the rebuild (site.py) so a full rebuild reproduces what is live instead of silently undoing them.
  PINNED : pages maintained by hand as whole files. The rebuild restores them from _sitebuild/pinned/.
           Update the pinned copy whenever one of these pages is edited (cp <page> _sitebuild/pinned/<page>).
  PATCHES: exact (page, find, replace) edits re-applied to generated pages. Each find must match exactly once,
           or the build stops, so a drifted patch is noticed instead of skipped.
Prefer moving an edit into its real generator; this file is the safety net, not the place for new features.
  python3 -I _tools/hand_edits.py
"""
import os, shutil, sys
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIN = os.path.join(SITE, "_sitebuild", "pinned")

PINNED = [
    "index.html", "es/index.html", "pt/index.html", "fr/index.html", "de/index.html",  # homepages: live band, intent-led title, footer (#4 #7 #9 #15, ca617ba), Pinterest p:domain_verify
    "the-bible-live/index.html",                                                       # The Bible, Live: footer, live dot, embed analytics (#7 #15 #19)
]

PATCHES = [
 # audio-bible: "Lead with reader intent" (ead99a0)
 ("audio-bible/index.html",
  '<title>Free Audio Bible KJV Online: Listen to Every Chapter | UpVerse Bible</title>',
  '<title>Free Audio Bible Online — Listen to Every Chapter | UpVerse</title>'),
 ("audio-bible/index.html",
  '<meta property="og:title" content="Free Audio Bible KJV Online: Listen to Every Chapter | UpVerse Bible">',
  '<meta property="og:title" content="Free Audio Bible Online — Listen to Every Chapter | UpVerse">'),
 ("audio-bible/index.html",
  'Tap any verse number to jump there.</p>',
  'Tap any verse number to jump there.</p><p><a href="/the-bible-live/">Listen to the KJV Bible live, 24/7</a>. Join the shared reading in progress.</p>'),
 # privacy: "This website" heading styling
 ("privacy/index.html",
  '\n<h3 id="website">',
  '\n<h2 id="website" style="font-size:18px;margin:18px 0 4px">'),
 # verse of the day: link to Bible Live (b286274)
 ("verse-of-the-day/index.html",
  '<p class="actions"><a class="btn vdev" href="/devotional/john-12-32/">',
  '<p class="actions"><a class="btn2" href="/the-bible-live/" data-goatcounter-click="verse-of-the-day-bible-live" data-goatcounter-title="Verse of the Day to Bible Live">Listen to the KJV Bible live, 24/7</a> <a class="btn vdev" href="/devotional/john-12-32/">'),
 # anxiety: search preview + Bible Live link (2f22ac1)
 ("verses/bible-verses-about-anxiety/index.html",
  '<title>Bible Verses About Anxiety And Worry (KJV) | UpVerse Bible</title>\n<meta name="description" content="Bible verses about anxiety and worry from the King James Version, including Philippians 4:6-7, 1 Peter 5:7, each read aloud.">',
  '<title>8 Bible Verses for Anxiety and Worry (KJV) | UpVerse</title>\n<meta name="description" content="Read or listen to 8 King James Bible verses for anxiety and worry, including Philippians 4:6–7 and 1 Peter 5:7.">'),
 ("verses/bible-verses-about-anxiety/index.html",
  '<meta property="og:title" content="Bible Verses About Anxiety And Worry (KJV) | UpVerse Bible"><meta property="og:description" content="Bible verses about anxiety and worry from the King James Version, including Philippians 4:6-7, 1 Peter 5:7, each read aloud.">',
  '<meta property="og:title" content="8 Bible Verses for Anxiety and Worry (KJV) | UpVerse"><meta property="og:description" content="Read or listen to 8 King James Bible verses for anxiety and worry, including Philippians 4:6–7 and 1 Peter 5:7.">'),
 ("verses/bible-verses-about-anxiety/index.html",
  'margin:16px 0 12px">Bible verses about anxiety and worry</h1>',
  'margin:16px 0 12px">8 Bible verses for anxiety and worry</h1>'),
 ("verses/bible-verses-about-anxiety/index.html",
  "presence. Tap Listen to hear each one read aloud.</p>",
  'presence. Tap Listen to hear each one read aloud, or <a href="/the-bible-live/">listen to the KJV Bible live, 24/7</a>.</p>'),
 # /verses/ app promo: Michael is an AI voice (topic release QA)
 ("verses/index.html",
  "every chapter read aloud by Michael, with each verse highlighted. No ads.</p>",
  "every chapter read aloud by Michael, an AI voice, with each verse highlighted. No ads.</p>"),
]

def main():
    bad = []
    for p in PINNED:
        src = os.path.join(PIN, p)
        if not os.path.exists(src): bad.append(f"pinned copy missing: {p}"); continue
        shutil.copyfile(src, os.path.join(SITE, p))
    for p, old, new in PATCHES:
        f = os.path.join(SITE, p); t = open(f, encoding="utf-8").read()
        if new in t and old not in t: continue  # already applied
        n = t.count(old)
        if n != 1: bad.append(f"{p}: patch matched {n} times: {old[:70]!r}"); continue
        open(f, "w", encoding="utf-8").write(t.replace(old, new))
    # pinned pages are written by hand, so make sure each is in the sitemap (lastmod follows its content hash)
    T = os.path.dirname(os.path.abspath(__file__)); g = {}
    exec(open(os.path.join(T, "sitemap_dates.py")).read(), g)
    base = "https://upversebible.com"; allu = g["sitemap_urls"](SITE, base)
    want = ["/" + os.path.dirname(p).replace(os.sep, "/") + "/" if os.path.dirname(p) else "/" for p in PINNED]
    missing = [u for u in want if u not in allu]
    if missing: allu.extend(missing); g["write_sitemap"](SITE, base, allu)
    if bad: sys.exit("hand_edits FAILED:\n  " + "\n  ".join(bad))
    print(f"hand edits: {len(PINNED)} pinned pages restored, {len(PATCHES)} patches applied, sitemap entries added: {missing or 0}")

if __name__ == "__main__": main()
