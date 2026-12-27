# exec'd from site.py: About UpVerse Bible and the app landing page.
ORG_REF = {"@id": BASE + "/#organization"}
path = "/about/"
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "AboutPage", "name": "About UpVerse Bible", "url": BASE + path, "about": ORG_REF},
    {"@type": "Organization", "@id": BASE + "/#organization", "name": "UpVerse Bible", "alternateName": ["UpVerse", "UpVerse Bible App"], "url": BASE + "/",
     "logo": BASE + "/icon-512.png", "email": "upverse.app@gmail.com", "sameAs": [u for _, u in SOCIAL] + [APPSTORE]}]})
s = head("About UpVerse Bible: Our Mission, Sources & Contact | UpVerse Bible",
         "UpVerse Bible helps people read, hear and understand the Bible every day, through upversebible.com and the free UpVerse Bible app for iPhone.", path,
         extra=f'<script type="application/ld+json">{ld}</script>\n') + header()
s += f'''<section class="sec"><div class="wrap narrow"><img src="/icon-192.png" alt="UpVerse Bible logo" width="96" height="96" style="border-radius:22px;border:1px solid var(--line)">
<h1 class="h1">About UpVerse Bible</h1>
<p style="font-size:20px">UpVerse Bible exists to help people grow closer to God every day by reading, hearing and understanding Scripture. We publish this website, upversebible.com, and the free UpVerse Bible app for iPhone.</p>
<h2>What you'll find here</h2><ul style="font-size:18px">
<li>The full Berean Standard Bible and King James Version to read or hear, free and without an account.</li>
<li>A Bible verse of the day with a short devotional and prayer.</li>
<li>Prayers, Bible verses by topic, Bible stories, a Bible timeline, the life of Jesus and prophecy explained.</li></ul>
<h2>Our sources and editorial standards</h2>
<p><strong>Scripture.</strong> We offer the Berean Standard Bible (BSB) and King James Version (KJV). Each chapter identifies its translation. Select the other version to compare wording.</p>
<p><strong>Audio.</strong> Barry Hays narrates the BSB. The English KJV uses Michael, an AI voice from the Kokoro model. <a href="/audio-bible/">Compare the two readings</a>.</p>
<p><strong>Explanations, devotionals and prayers.</strong> These are written by the UpVerse Bible team. We label them as reflection, separate from Scripture. Where Christians interpret a passage differently, or where dates and history are uncertain, we say so instead of presenting one view as settled fact.</p>
<p><strong>Corrections.</strong> If you spot a mistake, please email us and we'll fix it.</p>
<h2>The UpVerse Bible app</h2><p>The iPhone app adds Home and Lock Screen verse widgets, a scrolling feed of verses, quizzes and streaks, and a family-friendly Prayer Wall. The app has no ads. The first five Genesis episodes are free. A monthly or yearly UpVerse Stories subscription unlocks the rest while active. <a href="/app/">Learn about the app →</a></p>
<h2>Follow UpVerse Bible</h2><p class="links">{"".join(f'<a href="{u}" rel="me noopener" target="_blank">{n}</a>' for n, u in SOCIAL)}<a href="{APPSTORE}">App Store</a></p>
<h2 id="contact">Contact</h2><p class="mail" style="font-size:20px;font-weight:700"><a href="mailto:upverse.app@gmail.com">upverse.app@gmail.com</a></p>
<p class="muted">See also our <a href="/privacy/">privacy policy</a>, <a href="/terms/">terms</a> and <a href="/support/">support page</a>.</p>
</div></section>''' + footer()
write(path, s); urls.append(path)

path = "/app/"
faq = [
  [
    "Is the UpVerse Bible app free?",
    "Yes. Reading, chapter audio, daily verses, prayer and standard widgets are free without an UpVerse account. Optional gifts and Stories subscriptions are separate purchases."
  ],
  [
    "Which Bible translations can I hear?",
    "Barry Hays reads the Berean Standard Bible (BSB), the English default. Michael, an AI voice, reads the King James Version (KJV). Change the translation under You → Bible language."
  ],
  [
    "What is included in UpVerse Stories?",
    "The first five Genesis episodes are free. A monthly or yearly UpVerse Stories subscription unlocks the rest while active. These short, narrated animations stream over the internet."
  ],
  [
    "Does UpVerse have ads?",
    "No. You can read and listen without ads, including on The Bible, Live."
  ],
  [
    "Can I use UpVerse on Android?",
    "The app is available for iPhone. On Android, you can read and listen in your browser at upversebible.com."
  ],
  [
    "How do I add a Bible verse widget?",
    "Touch and hold the Home Screen, tap Edit, choose Add Widget and search for UpVerse. For the Lock Screen, touch and hold it, choose Customize and tap the widget area below the clock."
  ]
]
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "MobileApplication", **{"@id":"https://upversebible.com/app/#ios","name":"UpVerse Bible","alternateName":["UpVerse","UpVerse Bible App","UpVerse: Bible, Audio & Verses"],"description":"Read and listen to the BSB and KJV free on iPhone. Get daily verses, prayer and widgets with no ads. Watch five Genesis episodes free in UpVerse Stories.","downloadUrl":"https://apps.apple.com/app/id6839408539","featureList":["BSB and KJV audio","Home and Lock Screen widgets","Daily verse and prayer","Five free Genesis episodes with optional Stories subscription"],"isAccessibleForFree":True}, "operatingSystem": "iOS",
     "applicationCategory": "LifestyleApplication", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
     "url": BASE + path, "publisher": ORG_REF, "image": BASE + "/icon-512.png"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]})
s = head("UpVerse Bible App for iPhone | Free Audio, Widgets &amp; Stories",
         "Read and listen to the BSB and KJV free on iPhone. Get daily verses, prayer and widgets with no ads. Watch five Genesis episodes free in UpVerse Stories.", path,
         extra=f'<script type="application/ld+json">{ld}</script>\n') + header()
s += f'''<div class="wrap"><section class="hero"><div><span class="pill">Free for iPhone · No ads</span><h1>UpVerse Bible for iPhone</h1>
<p class="lead">Read or listen to all 66 books, see a daily verse on your Home or Lock Screen and pray along with a short devotional. The Bible and audio are free and ad-free.</p>
<div class="row"><a class="btn" href="{APPSTORE}">{UI['en']['store']}</a><a class="btn2" href="/bible/">Read the Bible online</a></div>
<div class="ticks"><span>✓ Free</span><span>✓ No ads</span><span>✓ BSB and KJV</span></div></div>
<div class="phones"><img class="shot" src="{SHOTS[0]}" alt="UpVerse Bible app Home Screen widgets" width="250" height="543" style="margin-top:40px"><img class="shot" src="{SHOTS[1]}" alt="UpVerse Bible app reading the KJV Bible" width="250" height="543"></div></section></div>
<section class="band"><div class="wrap"><h2>What's inside</h2><div class="grid"><div class="card"><h3>UpVerse Stories</h3><p>The first five Genesis episodes are free. A monthly or yearly UpVerse Stories subscription unlocks the rest while active.</p><a href="/watch/">Watch the Genesis trailers</a></div>'''
s += "".join(f'<div class="card">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in HOME["en"]["cards"])
s += f'</div><h2>Screenshots</h2>{SHOTHTML}</div></section>'
s += '<section class="sec"><div class="wrap narrow"><h2>Questions</h2><p class="links"><a href="/bible-widgets-iphone/">Set up an iPhone verse widget</a><a href="/audio-bible/">Try both voices</a><a href="/the-bible-live/">Listen live</a><a href="/bible-reading-plan/">Start a reading plan online</a></p>' + "".join(f'<details open><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq) + '</div></section>'
s += f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="dark"><h2>Take God\'s Word with you.</h2><a class="btn" href="{APPSTORE}">{UI["en"]["store"]}</a></div></div></section>' + footer()
write(path, s); urls.append(path)
