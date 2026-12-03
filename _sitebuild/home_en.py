# exec'd from site.py: the English homepage (Scripture first, app second).
p = "/"
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": BASE + "/#organization", "name": "UpVerse Bible", "alternateName": ["UpVerse", "UpVerse Bible App"],
     "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/icon-512.png", "width": 512, "height": 512},
     "email": "upverse.app@gmail.com", "sameAs": [u for _, u in SOCIAL] + [APPSTORE]},
    {"@type": "WebSite", "@id": BASE + "/#website", "name": "UpVerse Bible", "alternateName": ["UpVerse", "upversebible.com"], "url": BASE + "/",
     "publisher": {"@id": BASE + "/#organization"}, "inLanguage": "en",
     "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": BASE + "/search/?q={search_term_string}"}, "query-input": "required name=search_term_string"}},
    {"@type": "MobileApplication", "name": "UpVerse: Daily Bible Verse", "alternateName": "UpVerse Bible App", "operatingSystem": "iOS", "applicationCategory": "LifestyleApplication",
     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "downloadUrl": APPSTORE, "url": BASE + "/app/", "publisher": {"@id": BASE + "/#organization"}}]})
s = head("UpVerse Bible: Read & Listen to the KJV, Verse of the Day & Prayers",
         "UpVerse Bible: read and listen to the whole King James Bible free, with a daily Bible verse, devotionals, prayers, Bible stories, and the free UpVerse Bible app for iPhone.",
         p, lang="en", alternates=LANGALT, extra=f'<script type="application/ld+json">{ld}</script>\n'
         '<script>(function(){var h=location.hash;if(h==="#support"||h==="#privacy"||h==="#terms")location.replace("/"+h.slice(1)+"/")})();</script>\n') + header("en", "/", active="home")

s += f"""<section class="sec" style="padding-bottom:10px"><div class="wrap narrow">
<h1 class="h1" style="font-size:clamp(38px,6vw,60px)">Grow closer to God, every day.</h1>
<p class="lead" style="max-width:640px">Read Scripture, listen to the Bible, discover meaningful prayers and find daily encouragement.</p>
<form class="sbox" role="search" action="/search/" method="get"><label class="sr" for="hq">Search the Bible</label><input id="hq" name="q" type="search" placeholder="Search: John 3:16, Psalm 91, peace…"><button class="btn" type="submit">Search</button></form>
<div id="cont" class="cont" hidden><span>{svg("bookmark")} Continue reading <strong id="contr"></strong></span><a class="btn" id="contu" href="/bible/">Continue</a></div>
{votd_card(False)}
</div></section>
<section class="sec" style="padding-top:20px"><div class="wrap"><h2>Start here</h2><div class="tiles">
<a href="/bible/">{icon("book")}<span>Read the Bible<small>All 66 books, King James</small></span></a>
<a href="/audio-bible/">{icon("head")}<span>Listen to the Bible<small>Every chapter read aloud</small></span></a>
<a href="/devotional/">{icon("heart")}<span>Daily devotionals<small>A short reflection and prayer</small></span></a>
<a href="/verses/">{icon("quote")}<span>Bible verses by topic<small>Peace, hope, strength and more</small></span></a>
<a href="/stories/">{icon("scroll")}<span>Bible stories<small>Told simply, with the verses</small></span></a>
<a href="/bible-timeline/">{icon("clock")}<span>Bible timeline<small>From Creation to Christ</small></span></a>
</div></div></section>
<section class="band"><div class="wrap"><h2>Popular chapters</h2><div class="grid">"""
s += "".join(f'<a class="card" href="/bible/{bslug(b)}/{c}/"><span class="pl">{svg("head")}</span><strong>{bname(b)} {c}</strong><p>{t}</p></a>' for b, c, t in POP_CH[:8])
s += '</div><h2>Bible verses people love</h2><p class="links" style="margin-top:18px">'
s += "".join(f'<a href="/verses/{sl}/">{ref(b,c,vs)}</a>' for sl, b, c, vs, _, _ in VERSES)
s += '</p><h2>Find a verse for how you feel</h2><p class="links" style="margin-top:18px">'
s += "".join(f'<a href="/verses/{sl}/">{lab.capitalize()}</a>' for sl, k, lab, _, _ in TOPICS)
s += '</p></div></section>'
s += '<section class="sec"><div class="wrap"><h2>Bible stories</h2><div class="grid">'
s += "".join(f'<a class="card" href="/stories/{st[0]}/"><strong>{html.escape(st[1])}</strong><p>{st[2]}</p></a>' for st in STORIES[:6])
s += '</div><p style="margin-top:22px"><a class="btn2" href="/stories/">All Bible stories →</a> <a class="btn2" href="/prophecies-about-jesus/">Prophecies about Jesus →</a></p></div></section>'
s += home_news_block(NEWS_ARTS)
s += f"""<section class="sec" style="padding-top:0"><div class="wrap"><div class="dark"><div><h2>Take God's Word with you.</h2>
<p style="margin:10px 0 0;max-width:560px;color:#D5D8DD">Enjoy daily Bible verses, Scripture, audio, prayer and encouragement with the free UpVerse app for iPhone, including Home and Lock Screen verse widgets. The app has no ads.</p></div>
<a class="btn" href="{APP}">{UI['en']['store']}</a></div></div></section>
<script>(function(){{try{{var L=JSON.parse(localStorage.getItem('upv_last')||'null');if(L&&L.u){{document.getElementById('contr').textContent=L.r;document.getElementById('contu').href=L.u;document.getElementById('cont').hidden=false}}}}catch(e){{}}}})();</script>
{VOTD_JS}"""
s += footer("en")
write(p, s)
