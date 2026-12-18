# exec'd from site.py: prayer pages, The Lord's Prayer, and the /prayers/ index. Prayers are original UpVerse writing.
TOPIC_TITLE = {sl: f"Bible verses about {lab}" for sl, k, lab, _, _ in TOPICS}

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

def verse_cards(refs):
    out = ""
    for b, c, vs in refs:
        r = ref(b, c, vs)
        out += f'<div class="card" style="margin-top:14px">{scripture(b, c, vs)}<p class="actions" style="margin:6px 0 0"><a class="btn2" href="/bible/{bslug(b)}/{c}/#v{vs[0]}">{svg("head")} Read &amp; listen to {bname(b)} {c}</a></p></div>'
    return out

for slug, title, label, desc, intro, prayer, question, verses, related in PRAYERS:
    path = f"/prayers/{slug}/"
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": title, "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse"},
         "isPartOf": {"@type": "WebSite", "name": "UpVerse", "url": BASE + "/"}},
        crumbs_ld([("Prayers", "/prayers/"), (title, path)])]})
    s = head(f"{title}: Prayer & Bible Verses | UpVerse Bible", desc, path,
             extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="prayers")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/prayers/">Prayers</a> › {html.escape(title)}</p>'
    s += f'<span class="pill">{svg("heart",16)} Prayer</span><h1 class="h1">{html.escape(title)}</h1>'
    s += "".join(f'<p style="font-size:19px">{html.escape(x)}</p>' for x in intro)
    s += f'<h2>{html.escape(label[0].upper() + label[1:])}</h2><div class="card prayerbox">' + "".join(f'<p>{html.escape(x)}</p>' for x in prayer) + '</div>'
    s += f'<p class="actions"><button class="btn2" type="button" onclick="var t=[].map.call(document.querySelectorAll(\'.prayerbox p\'),function(p){{return p.textContent}}).join(\'\\n\\n\');(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){{this.textContent=\'Copied\'}}.bind(this),function(){{}})">Copy this prayer</button>'
    s += f'<button class="btn2" type="button" onclick="var u=location.href.split(\'#\')[0]+\'?utm_source=share&utm_medium=prayer\';if(navigator.share)navigator.share({{title:document.title,url:u}}).catch(function(){{}});else window.open(\'https://www.facebook.com/sharer/sharer.php?u=\'+encodeURIComponent(u),\'_blank\',\'noopener\')">Share</button></p>'
    s += '<p class="muted">This prayer was written by the UpVerse team as a guide. Pray it as it is, or in your own words. The Bible verses below are Scripture; the prayer is not.</p>'
    s += f'<h2>Pray with Scripture</h2>{verse_cards(verses)}'
    _qa = globals().get("PRAYER_QUESTIONS", {}).get(slug)
    if _qa:
        s += '<h2>Questions about praying for ' + html.escape(title.split(' for ', 1)[-1].lower()) + '</h2>' + ''.join(f'<h3>{html.escape(q)}</h3><p style="font-size:19px">{a}</p>' for q, a in _qa)
    s += f'<h2>Something to think about</h2><p style="font-size:19px">{html.escape(question)}</p>'
    rel = [f'<a href="/verses/{t}/">{html.escape(TOPIC_TITLE[t])}</a>' for t in related if t in TOPIC_TITLE]
    rel += [f'<a href="/prayers/{p[0]}/">{html.escape(p[1])}</a>' for p in PRAYERS if p[0] != slug][:6]
    s += '<h2>Keep going</h2><p class="links">' + "".join(rel) + '<a href="/prayers/the-lords-prayer/">The Lord\'s Prayer</a></p></div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

# The Lord's Prayer (Matthew 6:9-13), Scripture with short notes
path = "/prayers/the-lords-prayer/"
desc = "The Lord's Prayer in the King James Version (Matthew 6:9-13), with a simple line-by-line explanation of what Jesus taught us to pray."
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": "The Lord's Prayer (KJV) and What It Means", "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse"}},
    crumbs_ld([("Prayers", "/prayers/"), ("The Lord's Prayer", path)])]})
s = head("The Lord's Prayer (KJV): Our Father Which Art in Heaven, Explained | UpVerse Bible", desc, path,
         extra=f'<script type="application/ld+json">{ld}</script>\n') + header(active="prayers")
s += '<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/prayers/">Prayers</a> › The Lord\'s Prayer</p>'
s += f'<span class="pill">{svg("heart",16)} Matthew 6:9-13</span><h1 class="h1">The Lord\'s Prayer</h1>'
s += '<p style="font-size:19px">When His disciples wanted to learn how to pray, Jesus gave them this prayer. These are His own words, shown in red, from the King James Version.</p>'
s += scripture(39, 6, [9, 10, 11, 12, 13])
s += f'<p class="actions"><a class="btn2" href="/bible/matthew/6/#v9">{svg("head")} Listen to Matthew 6</a></p>'
s += '<h2>What each line means</h2>'
for (b, c, vs), note in LORDS_PRAYER_NOTES:
    s += f'<div class="card" style="margin-top:14px">{quote(b, c, vs)}<p>{html.escape(note)}</p></div>'
s += '<p class="muted">The explanations are written by the UpVerse team. Luke 11:2-4 records a shorter form of the same prayer.</p>'
s += '<h2>More prayers</h2><p class="links">' + "".join(f'<a href="/prayers/{p[0]}/">{html.escape(p[1])}</a>' for p in PRAYERS) + '</p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)

# index
path = "/prayers/"
s = head("Prayers for Every Day, with Bible Verses (KJV) | UpVerse Bible",
         "Simple Christian prayers for every part of life: morning and night prayers, prayers for healing, protection, strength, family, anxiety and peace, each with King James verses.", path) + header(active="prayers")
s += '<section class="sec"><div class="wrap"><h1 class="h1">Prayers</h1><p class="lead">Simple prayers for everyday life, each with Bible verses to pray along with. Use the words as they are, or let them help you find your own.</p>'
s += ('<a class="lordp" href="/prayers/the-lords-prayer/"><span class="pill">Matthew 6:9–13</span><strong>The Lord\'s Prayer</strong>'
      '<span>The prayer Jesus taught His disciples, explained line by line.</span><span class="more">Pray the Lord\'s Prayer &rarr;</span></a>')
_PB = {p[0]: p for p in PRAYERS}
for _g, _ks in (("Through the day", ["morning-prayer", "prayer-before-meals", "prayer-of-thanksgiving", "night-prayer"]),
                ("When life is hard", ["prayer-for-anxiety", "prayer-for-peace", "prayer-for-strength", "prayer-for-healing", "prayer-for-protection"]),
                ("For guidance, family and forgiveness", ["prayer-for-guidance", "prayer-for-family", "prayer-for-forgiveness"])):
    s += f'<h2>{_g}</h2><ul class="rows">' + "".join(f'<li><a href="/prayers/{k}/"><b>{html.escape(_PB[k][1])}</b><span>{html.escape(_PB[k][3].split(",")[0].split(":")[0])}</span></a></li>' for k in _ks if k in _PB) + '</ul>'
_rest = [p for p in PRAYERS if p[0] not in sum([["morning-prayer", "prayer-before-meals", "prayer-of-thanksgiving", "night-prayer", "prayer-for-anxiety", "prayer-for-peace", "prayer-for-strength", "prayer-for-healing", "prayer-for-protection", "prayer-for-guidance", "prayer-for-family", "prayer-for-forgiveness"]], [])]
if _rest: s += '<h2>More prayers</h2><ul class="rows">' + "".join(f'<li><a href="/prayers/{p[0]}/"><b>{html.escape(p[1])}</b><span>{html.escape(p[3].split(",")[0].split(":")[0])}</span></a></li>' for p in _rest) + '</ul>'
s += f'<p class="appmini" style="margin-top:34px"><span><b>Today\'s prayer:</b> every day has a new verse, reflection and prayer.</span><a href="/verse-of-the-day/">Open the Verse of the Day &rarr;</a></p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)
