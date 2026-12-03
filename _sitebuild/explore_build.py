# ---------- Explore the Bible hub (only sections that exist are linked) ----------
EXPLORE = [("/bible-timeline/", "clock", "The Biblical Timeline", f"{len(ALL_EV)} events in 12 eras, from Creation to Revelation"),
           ("/stories/", "scroll", "Bible Stories", "The best-known stories told simply, with the key verses read aloud"),
           ("/prophecies-about-jesus/", "star", "Prophecies about Jesus", "Old Testament promises side by side with the New Testament")]
EXPLORE += globals().get("EXPLORE_MORE", [])
path = "/explore-the-bible/"
s = head("Explore the Bible: Timeline, Stories, Life of Jesus & Prophecies | UpVerse Bible",
         "Journey through Scripture: the Bible timeline from Creation to Revelation, Bible stories, the life of Jesus and how biblical promises connect across generations.", path,
         extra=tl_css()) + header(active="explore")
s += '<section class="sec"><div class="wrap"><span class="pill">Explore the Bible</span><h1 class="h1" style="font-size:clamp(38px,6vw,58px)">Discover the greatest story ever told.</h1>'
s += '<p class="lead" style="max-width:680px">Journey through Scripture, discover the people and events of the Bible, explore the life of Jesus Christ and understand how biblical promises connect across generations.</p><div class="tiles" style="margin-top:30px">'
s += "".join(f'<a href="{u}">{icon(ic)}<span>{t}<small>{d}</small></span></a>' for u, ic, t, d in EXPLORE) + '</div>'
s += '<h2>Start at the beginning</h2><div class="grid">' + "".join(f'<a class="card" href="/bible-timeline/#{er["key"]}"><span class="lbl">Era {er["n"]}</span><strong>{html.escape(er["title"])}</strong><p>{html.escape(er["span"])}</p></a>' for er in ERAS_V2) + '</div></div></section>'
s += appbox() + footer()
write(path, s); urls.append(path)
