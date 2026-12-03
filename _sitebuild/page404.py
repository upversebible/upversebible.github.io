# exec'd from site.py: the 404 page (noindex, no canonical). GitHub Pages serves /404.html for missing URLs.
import re as _re
_s = head("Page not found | UpVerse Bible", "This page could not be found. Read the Bible, find a verse or explore UpVerse Bible.", "/404.html", extra='<meta name="robots" content="noindex">\n') + header(active="home")
_s += """<section class="sec"><div class="wrap narrow"><h1 class="h1">We couldn't find that page</h1>
<p class="lead">The link may be old or mistyped. "Thy word is a lamp unto my feet, and a light unto my path." (Psalm 119:105)</p>
<form class="sbox" role="search" action="/search/" method="get"><label class="sr" for="q404">Search the Bible</label><input id="q404" name="q" type="search" placeholder="Search: John 3:16, Psalm 91, peace…"><button class="btn" type="submit">Search</button></form>
<p class="links" style="margin-top:22px"><a href="/">Home</a><a href="/bible/">Read the Bible</a><a href="/verse-of-the-day/">Verse of the Day</a><a href="/prayers/">Prayers</a><a href="/verses/">Bible verses by topic</a><a href="/stories/">Bible stories</a><a href="/biblical-archaeology/">Biblical archaeology</a></p>
</div></section>""" + footer()
_s = _re.sub(r'<link rel="canonical"[^>]*>\n?', '', _s); _s = _re.sub(r'<meta property="og:url"[^>]*>', '', _s)
open(f"{SITE}/404.html", "w").write(_s)
