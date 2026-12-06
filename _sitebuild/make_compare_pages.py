"""Builds hand-written comparison pages from the /youversion-alternative/ template.
Run from the repo root: python3 _sitebuild/make_compare_pages.py
Competitor facts were checked on Dec 6, 2026 (sources noted on each page)."""
import json, re, html, os

TPL = open('youversion-alternative/index.html').read()
ROW = '<tr style="border-bottom:1px solid var(--line)"><td style="padding:10px 8px"><strong>{}</strong></td><td style="padding:10px 8px">{}</td><td style="padding:10px 8px">{}</td></tr>'
TH = ('<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:16px;margin-top:18px">'
      '<thead><tr style="text-align:left;border-bottom:2px solid var(--line)"><th style="padding:10px 8px"></th>'
      '<th style="padding:10px 8px">UpVerse Bible</th><th style="padding:10px 8px">{}</th></tr></thead><tbody>')
LIVE_P = ('<p><a href="/the-bible-live/">The Bible, Live</a> reads the whole King James Bible aloud, 24 hours a day, on one shared '
          'schedule. Everyone who opens it joins the same point in the reading, like a live broadcast (give or take a moment of loading), '
          'and the current verse is shown on screen as it\'s read. You don\'t pick a chapter or press play on a playlist: you just join '
          'the reading in progress. It\'s free, needs no sign-up, and works in supported modern browsers, including on your phone. The narration uses an AI voice.</p>')
TRY = ('<h2>Try it</h2><p><a href="/the-bible-live/">Listen to The Bible, Live</a> · <a href="/audio-bible/">Audio Bible by chapter</a> · '
       '<a href="/bible/">Read the King James Bible</a> · <a href="/verse-of-the-day/">Today\'s verse and devotional</a> · '
       '<a href="https://apps.apple.com/us/app/id6839408539">Get the free iPhone app</a></p>')


def table(other, rows):
    return TH.format(other) + ''.join(ROW.format(*r) for r in rows).replace(
        ROW.format(*rows[-1]), ROW.format(*rows[-1]).replace(' style="border-bottom:1px solid var(--line)"', '', 1)) + '</tbody></table></div>'


PAGES = [
 dict(slug='bible-gateway-alternative', crumb='Bible Gateway alternative', campaign='biblegateway_alt',
  title='Free, Ad-Free KJV Alternative to Bible Gateway | UpVerse Bible',
  desc='Looking for a Bible Gateway alternative without ads? UpVerse Bible is a free King James Bible with no ads or account, plus The Bible, Live: the whole KJV read aloud 24/7.',
  h1='A free, ad-free KJV alternative to Bible Gateway',
  lead='Bible Gateway is one of the most useful Bible websites there is, with hundreds of translations and deep study tools. If you mostly read the King James Version and want a calm page with no banner ads, here\'s an honest look at UpVerse Bible next to it.',
  other='Bible Gateway',
  rows=[('Price', 'Free on the web, no ads, no paywall', 'Free with banner ads; Bible Gateway Plus removes ads for $6.99 a month or $69.99 a year'),
        ('Bible versions', 'King James Version only (English reading and audio)', '200+ translations'),
        ('Account', 'None needed', 'Free account for notes and plans; required for Plus'),
        ('Audio', 'Every KJV chapter read aloud (AI voice), plus The Bible, Live 24/7', 'Audio Bibles in 15+ languages'),
        ('Live shared reading', 'Yes, The Bible, Live', 'No equivalent continuous shared-schedule stream found in its published features'),
        ('Study tools', 'Verse of the day with devotional and prayer, reading plans, topic pages', 'Commentaries and study Bibles (many with Plus), reading plans, devotionals'),
        ('Where it works', 'Website, plus an iPhone app with Home Screen and Lock Screen verse widgets', 'Website, iPhone and Android apps')],
  source='Bible Gateway details are from <a href="https://www.biblegateway.com/plus/">Bible Gateway Plus</a> and <a href="https://www.biblegateway.com/app/">the Bible Gateway app page</a>, checked December 6, 2026. Prices are standard US rates and can change.',
  verdict='If you compare translations side by side or want commentaries and study Bibles, Bible Gateway is hard to beat. If you want a clean, ad-free King James Bible, and the whole Bible read aloud live around the clock, UpVerse Bible is made for you.',
  faq=[('Is there a Bible website like Bible Gateway without ads?', 'Yes. UpVerse Bible is free on the web with no ads, no paywall and no account, and its English reading and audio use the King James Version. Bible Gateway is free with banner ads, and its paid Plus membership removes them.'),
       ('Can I listen to the KJV online for free?', 'Yes. Every chapter of the King James Bible plays on UpVerse Bible\'s audio Bible pages, and The Bible, Live reads the whole KJV aloud 24/7 on one shared schedule. The narration uses an AI voice.')]),
 dict(slug='free-audio-bible-no-ads', crumb='Free audio Bible with no ads', campaign='audio_no_ads',
  title='Free Audio Bible With No Ads (KJV): Listen Online 24/7 | UpVerse Bible',
  desc='Listen to the King James Bible free, with no ads, no sign-up and no subscription. Play any chapter, or join The Bible, Live: the whole KJV read aloud 24/7.',
  h1='A free audio Bible with no ads',
  lead='Many audio Bibles interrupt you with ads, ask you to sign up, or sit behind a subscription. UpVerse Bible plays the whole King James Bible free in your browser, with nothing in the way.',
  other=None,
  verdict=None, source=None, rows=None,
  body=('<h2>Two ways to listen</h2>'
        '<p><strong>Pick a chapter.</strong> On the <a href="/audio-bible/">audio Bible</a> page, every chapter of all 66 books plays right on the page, with the words in front of you. Tap any verse number to jump there.</p>'
        '<p><strong>Join The Bible, Live.</strong></p>' + LIVE_P +
        '<h2>What "free" means here</h2>'
        '<ul><li>No ads before, during or between chapters</li><li>No account or email needed</li><li>No subscription, trial or paywall</li><li>Works in supported modern browsers on phone or computer</li></ul>'
        '<h2>Good places to start</h2>'
        '<p><a href="/audio-bible/">Psalm 23, Psalm 91, John 3 and more favorites</a> are listed at the top of the audio Bible page. For sleep, you can leave <a href="/the-bible-live/">The Bible, Live</a> playing. Whether it keeps playing with the screen locked or in the background depends on your browser and device.</p>'
        '<h2>About the voice</h2><p>The narration is AI narration of the King James text. If you prefer a human narrator or background music, paid apps such as Dwell offer those; UpVerse keeps it simple and free.</p>'),
  faq=[('Is there a completely free audio Bible with no ads?', 'Yes. UpVerse Bible plays every chapter of the King James Bible free, with no ads, no account and no subscription. The narration uses an AI voice.'),
       ('Can I listen to the Bible all night?', 'Yes. The Bible, Live reads the whole King James Bible aloud around the clock, so you can leave it playing as you fall asleep. Whether it keeps playing with the screen locked or in the background depends on your browser and device.')]),
 dict(slug='dwell-alternative', crumb='Dwell alternative', campaign='dwell_alt',
  title='Free Alternative to Dwell Audio Bible (KJV, No Subscription) | UpVerse Bible',
  desc='Looking for a free Dwell alternative? UpVerse Bible plays the whole King James Bible aloud free, with no ads or subscription, plus The Bible, Live: the KJV read aloud 24/7.',
  h1='A free alternative to the Dwell audio Bible',
  lead='Dwell is a beautifully made audio Bible app with professional narrators and background music, and it\'s a paid subscription. If you\'d like to listen to the King James Bible for free, here\'s an honest look at UpVerse Bible next to it.',
  other='Dwell: Audio Bible',
  rows=[('Price', 'Free on the web, no ads, no paywall', 'Subscription: $9.99 a month or $59.99 a year (US), after a 7-day free trial'),
        ('Bible versions', 'King James Version only (English reading and audio)', 'Several versions to choose from'),
        ('Voices', 'AI narration of the KJV', 'Professional narrators, several voices'),
        ('Background music', 'No', 'Yes, optional'),
        ('Live shared reading', 'Yes, The Bible, Live', 'No equivalent continuous shared-schedule stream found in its published features'),
        ('Plans', 'Bible reading plan and verse of the day', '75+ listening plans and themed playlists'),
        ('Where it works', 'Supported modern browsers, plus a free iPhone app', 'iPhone and Android apps')],
  source='Dwell details are from its <a href="https://apps.apple.com/us/app/dwell-audio-bible/id1343917374">US App Store listing</a>, checked December 6, 2026. Prices can change.',
  verdict='If you want human narrators, background music, many listening plans, a sleep timer and offline listening, Dwell is worth its price. If you want to hear the King James Bible free, with nothing to sign up for, UpVerse Bible is made for you.',
  faq=[('Is there a free app like Dwell?', 'UpVerse Bible plays the whole King James Bible aloud for free, with no ads or subscription, on the web and in its free iPhone app. It uses an AI voice and has no background music.'),
       ('Can I listen to the whole Bible without choosing a chapter?', 'Yes. The Bible, Live reads the whole King James Bible aloud around the clock on one shared schedule, with the current verse on screen. Open it any time to join in.')]),
]


def build(p):
    s = TPL
    url = f'https://upversebible.com/{p["slug"]}/'
    old_title = re.search(r'<title>(.*?)</title>', s).group(1)
    old_desc = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
    s = s.replace(old_title, html.escape(p['title'], quote=False)).replace(old_desc, html.escape(p['desc']))
    s = s.replace('https://upversebible.com/youversion-alternative/', url)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": p['h1'][0].upper() + p['h1'][1:], "url": url, "dateModified": "2026-12-06",
         "isPartOf": {"@type": "WebSite", "name": "UpVerse Bible", "url": "https://upversebible.com/"},
         "publisher": {"@id": "https://upversebible.com/#organization"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    m = ['<main id="main">', '<section class="sec"><div class="wrap narrow">',
         f'<p class="crumbs"><a href="/">Home</a> › {p["crumb"]}</p>', f'<h1 class="h1">{p["h1"]}</h1>', f'<p class="lead">{p["lead"]}</p>',
         f'<div class="row"><a class="btn" href="/the-bible-live/">Listen to The Bible, Live</a><a class="btn2" href="/audio-bible/">Listen by chapter</a></div>']
    if p.get('rows'):
        m += ['<h2>What makes UpVerse different: The Bible, Live</h2>', LIVE_P,
              f'<h2>UpVerse Bible and {p["other"]} side by side</h2>', table(p['other'], p['rows']),
              f'<p class="muted" style="font-size:15px">{p["source"]}</p>', '<h2>Which one is right for you?</h2>', f'<p>{p["verdict"]}</p>']
    else:
        m.append(p['body'])
    m.append(TRY)
    m.append('<h2>Questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in p['faq']))
    m.append('<p class="muted" style="font-size:15px">More comparisons: ' + ' · '.join(
        f'<a href="/{x["slug"]}/">{x["crumb"]}</a>' for x in PAGES + [dict(slug='youversion-alternative', crumb='YouVersion alternative')] if x['slug'] != p['slug']) + '</p>')
    m.append('</div></section></main>')
    s = re.sub(r'<main id="main">.*?</main>', lambda _: '\n'.join(m), s, count=1, flags=re.S)
    os.makedirs(p['slug'], exist_ok=True)
    open(f'{p["slug"]}/index.html', 'w').write(s)
    return url


urls = [build(p) for p in PAGES]
sm = open('sitemap.xml').read()
anchor = '<url><loc>https://upversebible.com/youversion-alternative/</loc><lastmod>2026-12-06</lastmod></url>'
for u in urls:
    if u not in sm:
        sm = sm.replace(anchor, anchor + f'\n<url><loc>{u}</loc><lastmod>2026-12-06</lastmod></url>')
open('sitemap.xml', 'w').write(sm)
print('\n'.join(urls))
