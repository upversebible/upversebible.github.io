# ---------- Explore the Bible hub (only sections that exist are linked) ----------
EXPLORE = [("/bible-timeline/", "clock", "The Biblical Timeline", f"{len(ALL_EV)} events in 12 eras, from Creation to Revelation"),
           ("/stories/", "scroll", "Bible Stories", "The best-known stories told simply, with the key verses read aloud"),
           ("/prophecies-about-jesus/", "star", "Prophecies about Jesus", "Old Testament promises side by side with the New Testament")]
EXPLORE += globals().get("EXPLORE_MORE", [])
path = "/explore-the-bible/"
s = head("Explore the Bible: Timeline, Stories, Life of Jesus & Prophecies | UpVerse Bible",
         "Journey through Scripture: the Bible timeline from Creation to Revelation, Bible stories, the life of Jesus and how biblical promises connect across generations.", path,
         extra=tl_css()) + header(active="explore")
_EG = [("Jesus Christ", ["/life-of-jesus/", "/life-of-jesus/miracles/", "/life-of-jesus/parables/", "/prophecies-about-jesus/"]),
       ("The story of Scripture", ["/stories/", "/bible-timeline/", "/bible-prophecies/"]),
       ("People, places and history", ["/people-of-the-bible/", "/places-of-the-bible/", "/biblical-archaeology/", "/biblical-archaeology/noahs-ark-discovery/", "/biblical-archaeology/shroud-of-turin/", "/archaeology-news/"])]
_EX = {u: (u, ic, t, d) for u, ic, t, d in EXPLORE}
s += ('<section class="sec"><div class="wrap"><span class="pill">Explore the Bible</span><h1 class="h1">Discover the greatest story ever told.</h1>'
      '<p class="lead">The people, places and promises of the Bible, from Creation to the empty tomb.</p>')
s += ('<a class="feat" href="/story-of-eternity/"><figure><img src="/img/home/eternity-gold-1100.webp" srcset="/img/home/eternity-gold-700.webp 700w, /img/home/eternity-gold-1100.webp 1100w, /img/home/eternity-gold-1600.webp 1600w" sizes="(max-width:860px) 100vw, 640px" alt="The newly created Earth in space with angels gathered in the light of heaven, painted in oil" width="1100" height="616" loading="lazy"></figure>'
      '<span class="ft"><span class="pill">Featured</span><strong>The Story of Eternity</strong><span>147 events in 12 eras, each with its Scripture, from Creation to Revelation.</span><span class="more">Begin the journey &rarr;</span></span></a>')
_used = {"/story-of-eternity/"}
for _g, _us in _EG:
    _items = [_EX[u] for u in _us if u in _EX]
    if not _items: continue
    _used |= {i[0] for i in _items}
    s += f'<h2>{_g}</h2><div class="tiles">' + "".join(f'<a href="{u}">{icon(ic)}<span>{t}<small>{d}</small></span></a>' for u, ic, t, d in _items) + '</div>'
_left = [e for e in EXPLORE if e[0] not in _used]
if _left: s += '<h2>More to explore</h2><div class="tiles">' + "".join(f'<a href="{u}">{icon(ic)}<span>{t}<small>{d}</small></span></a>' for u, ic, t, d in _left) + '</div>'
_ART = [("noahs-ark", "Noah's Ark"), ("moses-and-the-red-sea", "Moses and the Red Sea"), ("david-and-goliath", "David and Goliath"), ("the-fiery-furnace", "The Fiery Furnace"), ("jonah-and-the-whale", "Jonah")]
s += '<h2>Bible stories</h2><div class="sstrip">' + "".join(f'<a href="/stories/{sl}/"><img src="/img/home/story-{sl}-v2-480.webp" alt="" width="480" height="600" loading="lazy"><span>{t}</span></a>' for sl, t in _ART) + '</div>'
s += '<p style="margin:16px 0 0"><a class="btn2" href="/stories/">All Bible stories &rarr;</a></p></div></section>'
s += appbox() + footer()
write(path, s); urls.append(path)
