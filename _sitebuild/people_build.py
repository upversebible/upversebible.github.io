# exec'd after prophecy_build: People of the Bible and Places of the Bible.
exec(open(f"{SB}/people_data.py").read())
P_BY = {p[0]: p for p in PEOPLE}; PL_BY = {p[0]: p for p in PLACES}
for _p in PEOPLE:
    for _e in _p[5]: assert _e in EV_BY_SLUG, ("bad event", _p[0], _e)
    for _r in _p[6]: assert _r in P_BY, ("bad person", _p[0], _r)
    for _l in _p[7]: assert _l in PL_BY, ("bad place", _p[0], _l)
for _l in PLACES:
    for _e in _l[5]: assert _e in EV_BY_SLUG, ("bad event", _l[0], _e)
    for _r in _l[6]: assert _r in P_BY, ("bad person", _l[0], _r)
PLACE_PEOPLE = {}
for _p in PEOPLE:
    for _l in _p[7]: PLACE_PEOPLE.setdefault(_l, set()).add(_p[0])

def ev_list(slugs):
    return "".join(f'<a class="ev" href="/bible-timeline/{s_}/"><h3>{html.escape(EV_BY_SLUG[s_][1]["title"])}</h3><p>{html.escape(EV_BY_SLUG[s_][1]["summary"])}</p><div class="refs">{html.escape(EV_BY_SLUG[s_][1]["refs"][0])}</div></a>' for s_ in slugs)

for slug, name, short, key, paras, evs, rel, places, test in PEOPLE:
    path = f"/people-of-the-bible/{slug}/"
    b, c, vs = parse_ref(key); a = clip(f"pp-{slug}", b, c, vs)
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"{name} in the Bible", "about": {"@type": "Person", "name": name}, "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse Bible"}},
        crumbs_ld([("People of the Bible", "/people-of-the-bible/"), (name, path)])]})
    s = head(f"{name} in the Bible: Who Was {name.split(' (')[0]}? | UpVerse Bible", f"Who was {name.split(' (')[0]}? {short}. Key events, Bible verses and how {name.split(' (')[0]} fits into the story of Scripture.", path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n') + header(active="explore")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/people-of-the-bible/">People of the Bible</a> › {html.escape(name)}</p>'
    s += f'<span class="pill">{"Old" if test=="OT" else "New"} Testament</span><h1 class="h1">{html.escape(name)}</h1><p class="lead" style="max-width:none">{html.escape(short)}.</p>'
    s += f'<h2>Who {"were" if " and " in name else "was"} {html.escape(name.split(" (")[0])}?</h2>' + "".join(f'<p>{html.escape(x)}</p>' for x in paras)
    s += f'<h2>Key verse</h2>{scripture(b, c, vs)}<div class="player"><strong>Listen to {html.escape(key)}</strong><div class="muted">Read aloud by Michael (AI voice)</div><audio controls preload="none" src="{a}"></audio></div>'
    s += f'<h2>Key events</h2>{ev_list(evs)}'
    if ARCH_BY_P.get(slug): s += '<h2>Archaeology</h2><p class="links">' + "".join(f'<a href="/biblical-archaeology/{a}/">{html.escape(t)}</a>' for a, t in ARCH_BY_P[slug]) + '</p>'
    if places: s += '<h2>Places</h2><p class="links">' + "".join(f'<a href="/places-of-the-bible/{l}/">{html.escape(PL_BY[l][1])}</a>' for l in places) + '</p>'
    if rel: s += '<h2>Related people</h2><p class="links">' + "".join(f'<a href="/people-of-the-bible/{r}/">{html.escape(P_BY[r][1])}</a>' for r in rel) + '</p>'
    s += '</div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

path = "/people-of-the-bible/"
s = head("People of the Bible: Who's Who from Adam to Paul | UpVerse Bible", f"{len(PEOPLE)} major people of the Bible, from Adam and Eve, Noah, Abraham and Moses to David, the prophets, Mary, Jesus, Peter and Paul.", path, extra=tl_css()) + header(active="explore")
s += '<section class="sec"><div class="wrap"><p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › People of the Bible</p><h1 class="h1">People of the Bible</h1><p class="lead">The men and women whose stories make up the Bible, in the order they appear. Each profile links to their key events on the timeline.</p>'
for lab, t in (("Old Testament", "OT"), ("New Testament", "NT")):
    s += f'<h2>{lab}</h2><div class="grid">' + "".join(f'<a class="card" href="/people-of-the-bible/{p[0]}/"><strong>{html.escape(p[1])}</strong><p>{html.escape(p[2])}</p></a>' for p in PEOPLE if p[8] == t) + '</div>'
s += '<p class="muted" style="margin-top:22px">The twelve apostles are listed on the <a href="/life-of-jesus/#the-twelve-disciples">Life of Jesus</a> page.</p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)

for slug, name, status, short, paras, evs, ppl in PLACES:
    path = f"/places-of-the-bible/{slug}/"
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"{name} in the Bible", "about": {"@type": "Place", "name": name}, "inLanguage": "en"},
        crumbs_ld([("Places of the Bible", "/places-of-the-bible/"), (name, path)])]})
    ptl = f"{name} in the Bible: History & Bible Stories"
    if len(ptl) > 66: ptl = f"{name} in the Bible: History & Stories"   # SEO_CHECKS (Dec 13 2026)
    s = head(f"{ptl} | UpVerse Bible", f"{name}: {short}. What happened there in the Bible, with the key stories and people.", path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n{GAL_CSS}\n', image=og_image("place:" + slug)) + header(active="explore")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/places-of-the-bible/">Places of the Bible</a> › {html.escape(name)}</p>'
    s += f'<span class="pill">{STATUS[status]}</span><h1 class="h1">{html.escape(name)}</h1><p class="lead" style="max-width:none">{html.escape(short)}.</p>' + gallery("place:" + slug, eager=True)
    s += "".join(f'<p>{html.escape(x)}</p>' for x in paras)
    s += f'<h2>What happened here</h2>{ev_list(evs)}'
    pp = list(dict.fromkeys(list(ppl) + sorted(PLACE_PEOPLE.get(slug, []))))
    if pp: s += '<h2>People</h2><p class="links">' + "".join(f'<a href="/people-of-the-bible/{r}/">{html.escape(P_BY[r][1])}</a>' for r in pp) + '</p>'
    s += '</div></section>' + (GAL_JS if IMG_BY_SUBJ.get("place:" + slug) else "") + appbox() + footer()
    write(path, s); urls.append(path)

path = "/places-of-the-bible/"
s = head("Places of the Bible: Jerusalem, Bethlehem, Galilee & More | UpVerse Bible", "Key places in the Bible and what happened there: Jerusalem, Bethlehem, Nazareth, Galilee, the Jordan, Egypt, Mount Sinai, Babylon, Nineveh and Rome. Debated locations are labeled.", path, extra=tl_css()) + header(active="explore")
s += '<section class="sec"><div class="wrap"><p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Places of the Bible</p><h1 class="h1">Places of the Bible</h1><p class="lead">Where the Bible\'s stories happened. Places whose exact location is uncertain are clearly labeled.</p><div class="grid">'
s += "".join(f'<a class="card" href="/places-of-the-bible/{p[0]}/"><span class="lbl">{STATUS[p[2]]}</span><strong>{html.escape(p[1])}</strong><p>{html.escape(p[3])}</p></a>' for p in PLACES)
s += '</div></div></section>' + appbox() + footer()
write(path, s); urls.append(path)

EXPLORE_MORE += [("/people-of-the-bible/", "heart", "People of the Bible", f"{len(PEOPLE)} profiles from Adam to Paul"),
                 ("/places-of-the-bible/", "home", "Places of the Bible", f"{len(PLACES)} places and what happened there")]
