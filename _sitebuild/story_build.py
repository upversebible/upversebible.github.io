from stories_data import STORIES
STORY_BY_ANCHOR = {st[6]: st[0] for st in STORIES}
STORY_ART = {"noahs-ark": "Noah's Ark beneath the storm light, with the dove", "moses-and-the-red-sea": "Moses lifts his hand over the parting Red Sea", "david-and-goliath": "The young David faces the giant Goliath", "the-fiery-furnace": "Three men watch a fourth figure in the fiery furnace", "jonah-and-the-whale": "A ship tossed by the storm under lightning"}
for slug, title, where, (b,c,vs), paras, faqs, anchor in STORIES:
    path = f"/stories/{slug}/"; r = ref(b,c,vs); a = clip(f"st-{slug}", b, c, vs)
    ld = json.dumps({"@context":"https://schema.org","@graph":[
        {"@type":"Article","headline":f"{title}: Bible Story Summary (KJV)","inLanguage":"en","isPartOf":{"@type":"WebSite","name":"UpVerse","url":BASE+"/"}},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":an}} for q,an in faqs]}]})
    s = head(f"{title}: Bible Story Summary (KJV) | UpVerse Bible",
             f"The story of {title} from {where}, told simply, with the key KJV verses read aloud and answers to common questions.", path,
             extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="explore")
    s += f'<section class="sec"><div class="wrap" style="max-width:820px"><p class="crumbs"><a href="/stories/">Bible stories</a> › {html.escape(title)}</p><span class="pill">Bible story · {where}</span><h1 class="h1">{html.escape(title if title.lower().startswith("the ") else "The story of " + title)}</h1>'
    if slug in STORY_ART: s += f'<figure class="sfig"><img src="/img/home/story-{slug}-v2-900.webp" srcset="/img/home/story-{slug}-v2-480.webp 480w, /img/home/story-{slug}-v2-900.webp 900w" sizes="(max-width:820px) 100vw, 760px" alt="{html.escape(STORY_ART[slug])}, painted in oil" width="900" height="1125"></figure>'
    s += "".join(f'<p class="prose">{html.escape(p)}</p>' for p in paras)
    s += f'<h2 style="font-size:26px;margin:34px 0 12px">Key verses: {r}</h2>{scripture(b,c,vs)}<div class="player"><strong>Listen to {r}</strong><div class="muted">Read aloud by Michael (AI voice)</div><audio controls preload="none" src="{a}"></audio></div>'
    s += '<h2 style="font-size:26px;margin:40px 0 6px">Common questions</h2>' + "".join(f'<details open><summary>{html.escape(q)}</summary><p>{html.escape(an)}</p></details>' for q,an in faqs)
    s += f'<p class="muted" style="margin-top:26px">See where this story fits on the <a href="/bible-timeline/{EVENT_BY_STORY.get(slug, '')}{'/' if EVENT_BY_STORY.get(slug) else ''}">Bible timeline</a>.</p></div></section>'
    s += appbox()
    s += '<section class="sec" style="padding-top:0"><div class="wrap"><h2 style="font-size:28px;margin:0 0 6px">More Bible stories</h2><ul class="rows">' + "".join(f'<li><a href="/stories/{x[0]}/"><b>{html.escape(x[1])}</b><span>{x[2]}</span></a></li>' for x in STORIES if x[0]!=slug) + '</ul></div></section>' + footer()
    write(path, s); urls.append(path)
path = "/stories/"
s = head("Bible Stories (KJV): Summaries, Key Verses & Audio | UpVerse Bible",
         "The best-known Bible stories told simply: Adam and Eve, Noah's Ark, Moses and the Red Sea, David and Goliath, Jonah, Daniel, the birth, baptism and resurrection of Jesus.", path) + header(active="explore")
s += '<section class="sec"><div class="wrap"><span class="pill">BSB and KJV</span><h1 class="h1">Bible stories</h1><p class="lead">The best-known stories of the Bible in plain words, with links to read and hear the passages in BSB and KJV.</p><div class="sgrid">'
s += "".join((f'<a class="scard" href="/stories/{x[0]}/"><img src="/img/home/story-{x[0]}-v2-480.webp" srcset="/img/home/story-{x[0]}-v2-480.webp 480w, /img/home/story-{x[0]}-v2-900.webp 900w" sizes="(max-width:600px) 50vw, 280px" alt="" width="480" height="600" loading="lazy"><span><b>{html.escape(x[1])}</b><small>{x[2]}</small></span></a>' if x[0] in STORY_ART else
              f'<a class="scard txt" href="/stories/{x[0]}/"><span><b>{html.escape(x[1])}</b><small>{x[2]}</small></span></a>') for x in STORIES)
s += '</div><p style="margin-top:30px"><a class="btn2" href="/bible-timeline/">See them on the Bible timeline &rarr;</a></p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)
