from stories_data import STORIES
STORY_BY_ANCHOR = {st[6]: st[0] for st in STORIES}
for slug, title, where, (b,c,vs), paras, faqs, anchor in STORIES:
    path = f"/stories/{slug}/"; r = ref(b,c,vs); a = clip(f"st-{slug}", b, c, vs)
    ld = json.dumps({"@context":"https://schema.org","@graph":[
        {"@type":"Article","headline":f"{title}: Bible Story Summary (KJV)","inLanguage":"en","isPartOf":{"@type":"WebSite","name":"UpVerse","url":BASE+"/"}},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":an}} for q,an in faqs]}]})
    s = head(f"{title}: Bible Story Summary (KJV) | UpVerse Bible",
             f"The story of {title} from {where}, told simply, with the key KJV verses read aloud and answers to common questions.", path,
             extra=f'<script type="application/ld+json">{ld}</script>\n') + header()
    s += f'<section class="sec"><div class="wrap" style="max-width:820px"><span class="pill">Bible story · {where}</span><h1 style="font-size:clamp(36px,5vw,52px);margin:16px 0 18px">{html.escape(title)}</h1>'
    s += "".join(f'<p style="font-size:19px">{html.escape(p)}</p>' for p in paras)
    s += f'<h2 style="font-size:26px;margin:34px 0 12px">Key verses: {r}</h2>{quote(b,c,vs)}<div class="player"><strong>Listen to {r}</strong><div class="muted">Read aloud by Michael (AI voice)</div><audio controls preload="none" src="{a}"></audio></div>'
    s += '<h2 style="font-size:26px;margin:40px 0 6px">Common questions</h2>' + "".join(f'<details open><summary>{html.escape(q)}</summary><p>{html.escape(an)}</p></details>' for q,an in faqs)
    s += f'<p class="muted" style="margin-top:26px">See where this story fits on the <a href="/bible-timeline/{EVENT_BY_STORY.get(slug, '')}{'/' if EVENT_BY_STORY.get(slug) else ''}">Bible timeline</a>.</p></div></section>'
    s += appbox()
    s += '<section class="sec" style="padding-top:0"><div class="wrap"><h2 style="font-size:30px;margin:0 0 16px">More Bible stories</h2><p class="links">' + "".join(f'<a href="/stories/{x[0]}/">{html.escape(x[1])}</a>' for x in STORIES if x[0]!=slug) + '</p></div></section>' + footer()
    write(path, s); urls.append(path)
path = "/stories/"
s = head("Bible Stories (KJV): Summaries, Key Verses & Audio | UpVerse Bible",
         "The best-known Bible stories told simply: Adam and Eve, Noah's Ark, Moses and the Red Sea, David and Goliath, Jonah, Daniel, the birth, baptism and resurrection of Jesus.", path) + header()
s += '<section class="sec"><div class="wrap"><h1 style="font-size:clamp(34px,5vw,52px);margin:0">Bible stories</h1><p class="lead">The best-known stories of the Bible in plain words, with the key King James verses read aloud.</p><div class="grid">'
s += "".join(f'<a class="card" href="/stories/{x[0]}/" style="text-decoration:none;color:inherit"><strong style="font-size:20px">{html.escape(x[1])}</strong><p>{x[2]}</p></a>' for x in STORIES)
s += '</div><p style="margin-top:30px"><a class="btn2" href="/bible-timeline/">See them all on the Bible timeline →</a></p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)
