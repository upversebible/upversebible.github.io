# exec'd from site.py after timeline2_build: Life of Jesus hub, miracles, parables, I AM statements, twelve apostles.
exec(open(f"{SB}/jesus_data.py").read())

def passage_links(ps):
    out = []
    for p_ in ps:
        b, c, vs = parse_ref(p_)
        out.append(f'<a href="/bible/{bslug(b)}/{c}/#v{vs[0]}">{html.escape(p_)}</a>')
    return '<p class="links">' + "".join(out) + '</p>'

def item_page(kind, base, crumb, slug, title, key, ps, summary, detail, meaning, siblings):
    path = f"/life-of-jesus/{base}/{slug}/"
    b, c, vs = parse_ref(key)
    a = clip(f"lj-{slugify(key)}", b, c, vs)
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"{title}: {kind}", "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse"}},
        crumbs_ld([("Life of Jesus", "/life-of-jesus/"), (crumb, f"/life-of-jesus/{base}/"), (title, path)])]})
    page_title = f"{title} ({ps[0].split(':')[0]}): {kind} of Jesus | UpVerse Bible"
    if base == "miracles" and slug == "water-into-wine":
        page_title = "Where Jesus Turned Water Into Wine (John 2:1–11 KJV) | UpVerse Bible"
        summary = "The story of Jesus turning water into wine is in John 2:1–11. At a wedding in Cana, Jesus told the servants to fill six stone jars with water. John 2:11 calls this the beginning of his miracles."
    s = head(page_title, summary, path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n') + header(active="explore")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/life-of-jesus/">Life of Jesus</a> › <a href="/life-of-jesus/{base}/">{crumb}</a></p>'
    s += f'<span class="pill">{kind} of Jesus</span><h1 class="h1">{html.escape(title)}</h1><p class="lead" style="max-width:none">{html.escape(summary)}</p>'
    s += f'<div class="meta"><div><b>Found in</b>{html.escape(", ".join(ps))}</div></div>'
    s += f'<h2>Key verse</h2>{quote(b, c, vs)}<div class="player"><strong>Listen to {html.escape(key)}</strong><div class="muted">Read aloud by Michael (AI voice)</div><audio controls preload="none" src="{a}"></audio></div>'
    pb, pc, pv = parse_ref(ps[0])
    s += f'<p class="actions"><a class="btn" href="/bible/{bslug(pb)}/{pc}/#v{pv[0]}">{svg("book")} Read the full account: {html.escape(ps[0])}</a></p>'
    s += '<h2>What happens</h2>' + "".join(f'<p>{html.escape(x)}</p>' for x in detail)
    if len(ps) > 1: s += '<h2>Read it in each Gospel</h2>' + passage_links(ps)
    s += f'<h2>What it means</h2><div class="interp"><p style="font-size:19px">{html.escape(meaning)}</p><p class="lbl">Reflection by the UpVerse team, not Scripture</p></div>'
    s += f'<h2>More {crumb.lower()}</h2><p class="links">' + "".join(f'<a href="/life-of-jesus/{base}/{x[0]}/">{html.escape(x[1])}</a>' for x in siblings if x[0] != slug) + '</p>'
    s += '</div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

for m in MIRACLES: item_page("Miracle", "miracles", "Miracles", *m, MIRACLES)
for m in PARABLES: item_page("Parable", "parables", "Parables", *m, PARABLES)

def list_page(base, title, h1, lead, items, kind):
    path = f"/life-of-jesus/{base}/"
    s = head(title, lead, path, extra=tl_css()) + header(active="explore")
    s += f'<section class="sec"><div class="wrap"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/life-of-jesus/">Life of Jesus</a> › {h1}</p><h1 class="h1">{h1}</h1><p class="lead">{lead}</p><div class="grid">'
    s += "".join(f'<a class="card" href="/life-of-jesus/{base}/{x[0]}/"><strong>{html.escape(x[1])}</strong><p>{html.escape(x[2])}</p></a>' for x in items)
    s += '</div></div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

list_page("miracles", "Miracles of Jesus (KJV): List with Bible Verses | UpVerse Bible", "Miracles of Jesus",
          "The miracles of Jesus recorded in the Gospels: turning water into wine, calming the storm, feeding the five thousand, healing the blind and raising the dead.", MIRACLES, "Miracle")
list_page("parables", "Parables of Jesus (KJV): Meanings & Bible Verses | UpVerse Bible", "Parables of Jesus",
          "The best-known parables of Jesus explained simply: the sower, the good Samaritan, the lost sheep, the prodigal son, the talents and more.", PARABLES, "Parable")

# I AM statements
path = "/life-of-jesus/i-am-statements/"
ld = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "Article", "headline": "The Seven I AM Statements of Jesus", "inLanguage": "en"},
                 crumbs_ld([("Life of Jesus", "/life-of-jesus/"), ("The seven I AM statements", path)])]})
s = head("The 7 I AM Statements of Jesus in John (KJV), Explained | UpVerse Bible",
         "The seven \"I am\" sayings of Jesus in John's Gospel: the bread of life, the light of the world, the door, the good shepherd, the resurrection and the life, the way, and the true vine.",
         path, extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n') + header(active="explore")
s += '<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/life-of-jesus/">Life of Jesus</a> › I AM statements</p>'
s += '<span class="pill">Gospel of John</span><h1 class="h1">The seven I AM statements of Jesus</h1>'
s += '<p style="font-size:19px">In John\'s Gospel Jesus describes Himself with seven pictures, each beginning \"I am.\" They echo the name God revealed to Moses at the burning bush, "I AM THAT I AM" (Exodus 3:14), and Jesus also says plainly, "Before Abraham was, I am" (John 8:58).</p>'
for i, (slug, t, key, chap, ctx, links, why) in enumerate(I_AM, 1):
    b, c, vs = parse_ref(key); a = clip(f"iam-{slug}", b, c, vs)
    s += f'<div class="card" id="{slug}" style="margin-top:20px"><span class="lbl">{i} of 7 · {key}</span><h2 style="margin:6px 0 12px">{html.escape(t)}</h2>{quote(b, c, vs)}<audio controls preload="none" src="{a}" style="width:100%"></audio>'
    s += f'<p><strong>Context.</strong> {html.escape(ctx)}</p><p><strong>Connected Scripture:</strong> ' + ", ".join(f'<a href="/bible/{bslug(parse_ref(r)[0])}/{parse_ref(r)[1]}/#v{parse_ref(r)[2][0]}">{r}</a>' for r in links) + '</p>'
    s += f'<div class="interp"><p>{html.escape(why)}</p><p class="lbl">Reflection, not Scripture</p></div><p class="actions" style="margin-bottom:0"><a class="btn2" href="/bible/john/{chap.split()[1]}/#v{vs[0]}">Read {chap}</a></p></div>'
s += '</div></section>' + appbox() + footer()
write(path, s); urls.append(path)

# Life of Jesus hub
path = "/life-of-jesus/"
ld = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "Article", "headline": "The Life of Jesus Christ: Timeline, Miracles and Teachings", "inLanguage": "en"},
                 crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Life of Jesus", path)])]})
s = head("Life of Jesus Timeline: Birth, Ministry, Miracles, Death & Resurrection | UpVerse Bible",
         "The life of Jesus Christ in order: His birth in Bethlehem, baptism, disciples, teachings, parables and miracles, the final week, crucifixion, resurrection and ascension.",
         path, extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n') + header(active="explore")
s += '<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Life of Jesus</p><span class="pill">The Gospels</span>'
s += '<h1 class="h1" style="font-size:clamp(38px,6vw,56px)">Discover the life that changed the world.</h1>'
s += f'<p class="lead" style="max-width:none">From the promises of the prophets to the empty tomb. {html.escape(JESUS_NOTE)}</p>'
s += '<div class="tiles"><a href="/life-of-jesus/miracles/">' + icon("star") + '<span>Miracles<small>' + str(len(MIRACLES)) + ' miracles explained</small></span></a><a href="/life-of-jesus/parables/">' + icon("scroll") + '<span>Parables<small>' + str(len(PARABLES)) + ' parables and their meaning</small></span></a><a href="/life-of-jesus/i-am-statements/">' + icon("sun") + '<span>The I AM statements<small>Seven sayings in John</small></span></a><a href="/prophecies-about-jesus/">' + icon("clock") + '<span>Prophecies about Jesus<small>Promise and fulfillment</small></span></a></div>'
for sec, slugs in JESUS_SECTIONS:
    s += f'<h2 id="{slugify(sec)}">{sec}</h2>'
    for sl in slugs:
        er, e = EV_BY_SLUG[sl]
        s += f'<a class="ev" href="/bible-timeline/{sl}/"><h3>{html.escape(e["title"])}</h3><p>{html.escape(e["summary"])}</p><div class="refs">{html.escape(e["refs"][0])}</div></a>'
    if sec == "The Twelve Disciples":
        s += '<div class="card" style="margin-top:14px"><h3 style="margin:0 0 10px">The twelve apostles</h3><ul style="margin:0;padding-left:20px">' + "".join(f'<li style="margin-bottom:6px"><strong>{html.escape(n)}</strong>: {html.escape(d)}</li>' for n, d in APOSTLES) + '</ul><p class="muted" style="margin-bottom:0">Lists of the twelve: Matthew 10:2-4, Mark 3:16-19, Luke 6:14-16, Acts 1:13.</p></div>'
    if sec == "Teachings and Parables":
        s += '<p class="links" style="margin-top:12px"><a href="/life-of-jesus/parables/">All parables →</a><a href="/life-of-jesus/i-am-statements/">The I AM statements →</a><a href="/prayers/the-lords-prayer/">The Lord\'s Prayer →</a></p>'
    if sec == "Miracles and Healings":
        s += '<p class="links" style="margin-top:12px"><a href="/life-of-jesus/miracles/">All miracles →</a></p>'
s += '</div></section>' + appbox() + footer()
write(path, s); urls.append(path)

EXPLORE_MORE = [("/life-of-jesus/", "heart", "The Life of Jesus", "Birth, ministry, miracles, death and resurrection"),
                ("/life-of-jesus/miracles/", "star", "Miracles of Jesus", f"{len(MIRACLES)} miracles explained"),
                ("/life-of-jesus/parables/", "scroll", "Parables of Jesus", f"{len(PARABLES)} parables and what they mean")]
