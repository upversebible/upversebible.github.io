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
<li>The whole King James Bible to read and listen to, chapter by chapter, free and without an account.</li>
<li>A Bible verse of the day with a short devotional and prayer.</li>
<li>Prayers, Bible verses by topic, Bible stories, a Bible timeline, the life of Jesus and prophecy explained.</li></ul>
<h2>Our sources and editorial standards</h2>
<p><strong>Scripture.</strong> English Bible text is the King James Version, which is in the public domain in the United States. We present it as published and never alter its wording. Jesus' words are shown in red.</p>
<p><strong>Audio.</strong> Chapters are read by an AI narrator voice ("Michael," from the open-source Kokoro model). It is not a recording of a real person.</p>
<p><strong>Explanations, devotionals and prayers.</strong> These are written by the UpVerse Bible team. We label them as reflection, separate from Scripture. Where Christians interpret a passage differently, or where dates and history are uncertain, we say so instead of presenting one view as settled fact.</p>
<p><strong>Corrections.</strong> If you spot a mistake, please email us and we'll fix it.</p>
<h2>The UpVerse Bible app</h2><p>The iPhone app adds Home and Lock Screen verse widgets, a scrolling feed of verses, quizzes and streaks, and a family-friendly Prayer Wall. The app has no ads. <a href="/app/">Learn about the app →</a></p>
<h2>Follow UpVerse Bible</h2><p class="links">{"".join(f'<a href="{u}" rel="me noopener" target="_blank">{n}</a>' for n, u in SOCIAL)}<a href="{APPSTORE}">App Store</a></p>
<h2 id="contact">Contact</h2><p class="mail" style="font-size:20px;font-weight:700"><a href="mailto:upverse.app@gmail.com">upverse.app@gmail.com</a></p>
<p class="muted">See also our <a href="/privacy/">privacy policy</a>, <a href="/terms/">terms</a> and <a href="/support/">support page</a>.</p>
</div></section>''' + footer()
write(path, s); urls.append(path)

path = "/app/"
faq = [("Is the UpVerse Bible app free?", "Yes. The Bible, daily verses, audio and widgets are free for everyone. Optional one-time gifts unlock extra themes, icons and badges for a year and never renew."),
       ("Does the app have ads?", "No. The UpVerse Bible app has no ads."),
       ("Which Bible translation does it use?", "English uses the King James Version. The app also includes Spanish (Reina-Valera 1909), Portuguese, French and German Bibles."),
       ("Does it work on iPad or Android?", "UpVerse Bible is made for iPhone and is available on the Apple App Store. There is no Android version yet."),
       ("How do I add the verse widget?", "Touch and hold your Home Screen, tap Edit → Add Widget, search UpVerse and pick a size. For the Lock Screen, touch and hold it, tap Customize, then tap the area under the time.")]
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "MobileApplication", "name": "UpVerse: Bible Verse Widget", "alternateName": ["UpVerse: Daily Bible Verse", "UpVerse Bible App", "UpVerse Bible", "UpVerse"], "operatingSystem": "iOS",
     "applicationCategory": "LifestyleApplication", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "downloadUrl": APPSTORE,
     "url": BASE + path, "publisher": ORG_REF, "image": BASE + "/icon-512.png"},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]})
s = head("Free UpVerse Bible App for iPhone: KJV, Widgets, No Ads",
         "Download the free UpVerse Bible app for iPhone: a daily Bible verse, Home and Lock Screen verse widgets, the KJV read aloud, prayer and quizzes. No ads.", path,
         extra=f'<script type="application/ld+json">{ld}</script>\n') + header()
s += f'''<div class="wrap"><section class="hero"><div><span class="pill">Free for iPhone · No ads</span><h1>The UpVerse Bible app: free, with no ads</h1>
<p class="lead">A daily Bible verse on beautiful photos, verse widgets for your Home and Lock Screen, and the whole King James Bible read aloud, verse by verse.</p>
<div class="row"><a class="btn" href="{APPSTORE}">{UI['en']['store']}</a><a class="btn2" href="/bible/">Read the Bible online</a></div>
<div class="ticks"><span>✓ Free</span><span>✓ No ads</span><span>✓ 5 languages</span></div></div>
<div class="phones"><img class="shot" src="{SHOTS[0]}" alt="UpVerse Bible app Home Screen widgets" width="250" height="543" style="margin-top:40px"><img class="shot" src="{SHOTS[1]}" alt="UpVerse Bible app reading the KJV Bible" width="250" height="543"></div></section></div>
<section class="band"><div class="wrap"><h2>What's inside</h2><div class="grid">'''
s += "".join(f'<div class="card">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in HOME["en"]["cards"])
s += f'</div><h2>Screenshots</h2>{SHOTHTML}</div></section>'
s += '<section class="sec"><div class="wrap narrow"><h2>Questions</h2>' + "".join(f'<details open><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq) + '</div></section>'
s += f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="dark"><h2>Take God\'s Word with you.</h2><a class="btn" href="{APPSTORE}">{UI["en"]["store"]}</a></div></div></section>' + footer()
write(path, s); urls.append(path)
