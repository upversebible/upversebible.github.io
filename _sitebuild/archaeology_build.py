# exec'd after people_build: Biblical Archaeology section + Noah's Ark investigation.
KJVQ, REDQ = KJV, REDMAP
exec(open(f"{SB}/news_build.py").read())
NEWS_ARTS = build_news()
EV_COL = {"established": "#1F7A4D", "corroboration": "#1F5F99", "investigation": "#8A6508", "debated": "#7A4FA0", "unverified": "#A04A1F", "discredited": "#9B2C2C"}
ARCH_CSS = """<style>.ebadge{display:inline-block;font:700 13px Inter,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#fff;padding:5px 10px;border-radius:6px;margin:0 8px 6px 0}
.claims{list-style:none;padding:0;margin:14px 0}.claims li{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:8px 0;background:var(--card)}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:6px 16px;margin:14px 0;font-size:18px}.facts dt{font-weight:700}.facts dd{margin:0}
.note{border:1px solid var(--line);border-left:5px solid var(--gold);border-radius:10px;padding:12px 16px;background:var(--card);margin:16px 0}
.atl{list-style:none;padding:0;border-left:3px solid var(--line);margin:16px 0 16px 8px}.atl li{padding:0 0 18px 18px;position:relative}.atl li:before{content:"";position:absolute;left:-9px;top:6px;width:14px;height:14px;border-radius:50%;background:var(--gold)}
.atl b{display:block;font-family:Inter,sans-serif}.atl small{display:block;margin-top:4px}
.src li{margin:6px 0}.legend dt{margin-top:10px}.legend dd{margin:2px 0 0}
@media(max-width:600px){.facts{grid-template-columns:1fr}.facts dd{margin-bottom:8px}}</style>"""
for _k in EV_COL: assert _k in EVIDENCE

def ebadge(k): return f'<span class="ebadge" style="background:{EV_COL[k]}">{html.escape(EVIDENCE[k][0])}</span>'
def src_list(srcs):
    return '<ul class="src">' + "".join(f'<li><a href="{html.escape(u)}" rel="noopener" target="_blank">{html.escape(l)}</a></li>' for l, u in srcs) + '</ul>'
def reviewed(): return f'<p class="muted">Last reviewed: {REVIEWED}. Archaeology is an ongoing field; we update pages as new peer-reviewed findings are published. Spotted an error? <a href="/support/">Tell us</a>.</p>'
def verse_ref_link(r):
    b, c, vs = parse_ref(r); return f'<a href="/bible/{bslug(b)}/{c}/#v{vs[0]}">{html.escape(r)}</a>'
ARCH_DISCLAIMER = '<div class="note"><strong>How to read these pages.</strong> Scripture is quoted from the King James Version. Archaeological findings and their interpretation are labeled separately, so you can see what has been firmly established, what is debated and what is still being studied. Archaeology can confirm people, places and events in history; it cannot prove or disprove matters of faith.</div>'

for slug, title, cat, claims, facts, paras, est, notest, refs, evs, ppl, srcs in DISCOVERIES:
    path = f"/biblical-archaeology/{slug}/"
    short = title.split(" (")[0]
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": title, "inLanguage": "en", "dateModified": "2026-12-03", "author": {"@type": "Organization", "name": "UpVerse Bible"},
         "publisher": {"@id": f"{BASE}/#organization"}, "citation": [u for _, u in srcs]},
        crumbs_ld([("Biblical Archaeology", "/biblical-archaeology/"), (short, path)])]})
    TITLE_OVERRIDE = {"tel-dan-stele": "Tel Dan Stele: Evidence of King David (House of David) | UpVerse Bible"}
    atitle = f"{short}: Biblical Archaeology Evidence"
    if len(atitle) > 66: atitle = f"{short}: Bible Archaeology"   # SEO_CHECKS (Dec 13 2026)
    if len(atitle) > 66: atitle = short
    s = head(TITLE_OVERRIDE.get(slug, f"{atitle} | UpVerse Bible"), f"{short}: what it is, when it was found, what it confirms about the Bible and what it does not. Evidence clearly labeled, with sources.", path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n{ARCH_CSS}\n{GAL_CSS}\n', image=og_image(slug)) + header(active="explore")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/biblical-archaeology/">Biblical Archaeology</a> › {html.escape(short)}</p>'
    s += f'<h1 class="h1">{html.escape(title)}</h1>' + gallery(slug, eager=True)
    s += '<h2>Evidence status</h2><ul class="claims">' + "".join(f'<li>{ebadge(k)}<div>{html.escape(t)}</div></li>' for t, k in claims) + '</ul>'
    s += '<dl class="facts">' + "".join(f'<dt>{html.escape(k)}</dt><dd>{html.escape(v)}</dd>' for k, v in facts.items()) + '</dl>'
    s += '<h2>What is it?</h2>' + "".join(f'<p>{html.escape(x)}</p>' for x in paras)
    b, c, vs = parse_ref(refs[0])
    s += f'<h2>What the Bible says</h2>{quote(b, c, vs)}'
    if len(refs) > 1: s += '<p class="links">' + "".join(verse_ref_link(r) for r in refs) + '</p>'
    s += '<h2>What this discovery supports</h2><ul>' + "".join(f'<li>{html.escape(x)}</li>' for x in est) + '</ul>'
    s += '<h2>What it does not prove</h2><ul>' + "".join(f'<li>{html.escape(x)}</li>' for x in notest) + '</ul>'
    if evs: s += '<h2>On the Bible timeline</h2>' + ev_list(evs)
    if ppl: s += '<h2>People</h2><p class="links">' + "".join(f'<a href="/people-of-the-bible/{r}/">{html.escape(P_BY[r][1])}</a>' for r in ppl) + '</p>'
    s += '<h2>Sources</h2>' + src_list(srcs) + reviewed()
    s += '</div></section>' + (GAL_JS if IMG_BY_SUBJ.get(slug) else "") + appbox() + footer()
    write(path, s); urls.append(path)

# Noah's Ark investigation
path = "/biblical-archaeology/noahs-ark-discovery/"
_faq = [("Has Noah's Ark been found?", "No. No discovery of Noah's Ark has been established. The Durupınar formation in eastern Turkey is under investigation, and laboratory results from the 2026 fieldwork are reported to be expected in early 2027."),
        ("Where does the Bible say the ark landed?", "Genesis 8:4 says the ark rested \"upon the mountains of Ararat,\" a region rather than a single named peak."),
        ("What is the Durupınar site?", "A boat-shaped formation about 538 feet long on a mountainside roughly 18 miles south of Mount Ararat, near the village of Üzengili in eastern Turkey. Some researchers propose it is the remains of the ark; most geologists consider it a natural formation.")]
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": "Has Noah's Ark Been Found? The Durupınar Investigation Explained", "inLanguage": "en", "dateModified": "2026-12-03", "author": {"@type": "Organization", "name": "UpVerse Bible"}, "publisher": {"@id": f"{BASE}/#organization"}},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq]},
    crumbs_ld([("Biblical Archaeology", "/biblical-archaeology/"), ("Noah's Ark investigation", path)])]})
s = head("Has Noah's Ark Been Found? The 2026 Durupınar Investigation | UpVerse Bible", "What researchers have found at the Durupınar site in Turkey, what scientists dispute, and what the Bible says. Evidence clearly labeled, with a dated timeline and sources.", path,
         extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n{ARCH_CSS}\n{GAL_CSS}\n', image=og_image("noahs-ark-discovery")) + header(active="explore")
s += '<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/biblical-archaeology/">Biblical Archaeology</a> › Noah\'s Ark investigation</p>'
s += f'<h1 class="h1">Has Noah\'s Ark been found?</h1><p>{ebadge("investigation")}{ebadge("debated")}</p>'
s += '<p class="lead" style="max-width:none">Not as of today. A boat-shaped formation in eastern Turkey, known as the Durupınar site, is being studied by a team of researchers. Some believe it may be the remains of the ark; most geologists who have studied it consider it a natural rock formation. Laboratory results from the 2026 fieldwork are reported to be expected in early 2027.</p>' + gallery("noahs-ark-discovery", eager=True)
s += '<div class="note"><strong>Our approach.</strong> We report what researchers have actually said and published, label every claim, and will update this page when results are released. No discovery of Noah\'s Ark has been established, and we will not say otherwise unless the evidence is published and independently confirmed.</div>'
s += '<h2>What does the Bible say?</h2>'
for r in ("Genesis 6:15", "Genesis 8:4"):
    b, c, vs = parse_ref(r); s += scripture(b, c, vs)
s += '<p>Genesis gives the ark\'s size as 300 by 50 by 30 cubits, roughly 450 by 75 by 45 feet. It says the ark rested on "the mountains of Ararat," the ancient region of Urartu, not necessarily the peak now called Mount Ararat.</p>'
s += '<p class="links"><a href="/bible/genesis/6/">Read Genesis 6</a><a href="/bible/genesis/7/">Genesis 7</a><a href="/bible/genesis/8/">Genesis 8</a><a href="/bible/genesis/9/">Genesis 9</a><a href="/bible-timeline/noahs-ark/">Noah builds the ark</a><a href="/bible-timeline/the-flood/">The Flood</a><a href="/people-of-the-bible/noah/">Noah</a></p>'
s += '<h2>The Durupınar site</h2><dl class="facts"><dt>Location</dt><dd>Near Üzengili, Doğubayazıt district, Ağrı Province, Turkey; about 18 miles (29 km) south of Mount Ararat</dd><dt>Size</dt><dd>About 538 feet (164 m) long</dd><dt>First noticed</dt><dd>Exposed in 1948; seen in aerial photographs in 1959</dd><dt>Current status</dt><dd>Fieldwork carried out in 2026; laboratory analysis pending</dd></dl>'
s += '<h2>Investigation timeline</h2><ol class="atl">' + "".join(f'<li><b>{html.escape(d)}</b>{html.escape(t)}<small class="muted">Source: <a href="{html.escape(u)}" rel="noopener" target="_blank">{html.escape(l)}</a></small></li>' for d, t, l, u in ARK_TIMELINE) + '<!--ARK-UPDATES-->' + ark_updates_html() + '<!--/ARK-UPDATES--></ol>'
s += '<p class="muted">Earlier entries are kept so you can follow the investigation over time. New developments are added after our editors check the original announcement.</p>'
s += '<h2>What has actually been established?</h2><ul class="claims">'
for t, k in [("A large boat-shaped formation exists at Durupınar and has been studied since 1959.", "established"),
             ("Researchers report soil differences inside the formation (more organic matter and potassium) and right-angled features on radar.", "investigation"),
             ("Researchers report finding no bedrock after drilling more than 60 feet; they acknowledge this does not prove bedrock is absent.", "investigation"),
             ("That the formation is the remains of Noah's Ark.", "debated"),
             ("Claims that petrified wood, metal rivets or anchor stones from the ark have been found at the site.", "unverified")]:
    s += f'<li>{ebadge(k)}<div>{html.escape(t)}</div></li>'
s += '</ul>'
s += '<h2>What researchers are saying</h2><p><strong>Those investigating the site</strong> say the soil differences, radar patterns and the depth of the formation are worth serious study, and that the lab results will help answer whether organic material is present.</p>'
s += '<p><strong>Geologists who disagree</strong> point out that the formation\'s shape can be explained by a mudflow flowing around a rock outcrop, and that earlier digging in 1960 found only soil and rock. In 1996 one of the site\'s own early promoters co-authored a study concluding it is natural. Critics also note that radar can show layers and edges, but cannot by itself show that something is man-made.</p>'
s += '<h2>What would change the picture?</h2><p>Published laboratory results showing organic material consistent with ancient wood, reviewed by independent scientists, would be significant. Until results are published and checked, the site remains under investigation.</p>'
s += '<h2>Questions</h2>' + "".join(f'<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>' for q, a in _faq)
s += '<h2>Sources</h2>' + src_list(list(dict.fromkeys((l, u) for _, _, l, u in ARK_TIMELINE))) + reviewed()
s += '</div></section>' + GAL_JS + appbox() + footer()
write(path, s); urls.append(path)

# Shroud of Turin: its own investigation page, built like the Noah's Ark page
path = "/biblical-archaeology/shroud-of-turin/"
_faq = [("Is the Shroud of Turin the burial cloth of Jesus?", "This has not been established. The 1988 radiocarbon tests dated the linen to AD 1260–1390. Some researchers dispute those results and point to other studies, but no test has overturned them, and no new carbon dating has been allowed since."),
        ("What does the Catholic Church say about the Shroud?", "The Catholic Church, which has owned the shroud since 1983, takes no official position on whether it is authentic. Recent popes have called it an icon of Christ's suffering and encouraged people to reflect on it."),
        ("What does the Bible say about Jesus' burial cloths?", "The Gospels say Joseph of Arimathea wrapped Jesus' body in clean linen with spices (Matthew 27:59, John 19:40), and that Peter and John later found the linen cloths lying in the empty tomb (John 20:5–7). The Bible does not say what happened to them afterward."),
        ("How was the image made?", "No one has shown for certain how the image formed. Proposed explanations range from a medieval artistic technique, such as rubbing or scorching cloth over a relief, to unknown natural or miraculous causes. None is accepted by everyone.")]
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "headline": "The Shroud of Turin: What Science and History Say", "inLanguage": "en", "dateModified": "2026-12-03", "author": {"@type": "Organization", "name": "UpVerse Bible"}, "publisher": {"@id": f"{BASE}/#organization"}, "citation": [u for _, _, _, u in SHROUD_TIMELINE]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _faq]},
    crumbs_ld([("Biblical Archaeology", "/biblical-archaeology/"), ("Shroud of Turin", path)])]})
s = head("Is the Shroud of Turin Real? What Science and History Say | UpVerse Bible", "The Shroud of Turin explained: its history, the 1988 carbon dating, newer studies, what the Bible says about Jesus' burial cloths, and what is still debated. Every claim labeled, with sources.", path,
         extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n{ARCH_CSS}\n{GAL_CSS}\n', image=og_image("shroud-of-turin")) + header(active="explore")
s += '<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/biblical-archaeology/">Biblical Archaeology</a> › Shroud of Turin</p>'
s += f'<h1 class="h1">The Shroud of Turin: what science and history say</h1><p>{ebadge("debated")}{ebadge("investigation")}</p>'
s += '<p class="lead" style="max-width:none">The Shroud of Turin is a linen cloth about 14 feet long that carries the faint front and back image of a man who appears to have been scourged and crucified. Many Christians venerate it as the burial cloth of Jesus. Radiocarbon tests in 1988 dated the linen to the Middle Ages, and scientists still debate how the image was made. Its authenticity has not been established.</p>' + gallery("shroud-of-turin", eager=True)
s += '<div class="note"><strong>Our approach.</strong> We report what researchers have published and label every claim. Christian faith in the resurrection rests on the Scriptures and the witness of the apostles, not on any relic. Whatever the shroud turns out to be, it neither proves nor disproves the Gospel.</div>'
s += '<h2>What does the Bible say?</h2>'
for r in ("Matthew 27:59", "John 20:6-7"):
    b, c, vs = parse_ref(r); s += scripture(b, c, vs)
s += '<p>The Gospels describe Jesus\' body being wrapped in linen, "as the manner of the Jews is to bury" (John 19:40), and the grave clothes left behind in the empty tomb on the first Easter morning. They do not say what happened to the cloths afterward.</p>'
s += '<p class="links"><a href="/bible/matthew/27/">Read Matthew 27</a><a href="/bible/john/19/">John 19</a><a href="/bible/john/20/">John 20</a><a href="/bible-timeline/burial/">The burial of Jesus</a><a href="/bible-timeline/resurrection/">The resurrection</a><a href="/life-of-jesus/">Life of Jesus</a></p>'
s += '<h2>The shroud at a glance</h2><dl class="facts"><dt>What it is</dt><dd>A linen cloth woven in a three-to-one herringbone twill, about 14.3 by 3.6 feet (4.4 by 1.1 m)</dd><dt>The image</dt><dd>The faint front and back of a bearded man with wounds matching crucifixion; much clearer in a photographic negative</dd><dt>First certain record</dt><dd>About 1354, Lirey, France</dd><dt>Kept today</dt><dd>Cathedral of St. John the Baptist, Turin, Italy; owned by the Holy See since 1983</dd><dt>Carbon date</dt><dd>AD 1260–1390 (published 1989)</dd></dl>'
s += '<h2>History and research timeline</h2><ol class="atl">' + "".join(f'<li><b>{html.escape(d)}</b>{html.escape(t)}<small class="muted">Source: <a href="{html.escape(u)}" rel="noopener" target="_blank">{html.escape(l)}</a></small></li>' for d, t, l, u in SHROUD_TIMELINE) + '</ol>'
s += '<h2>What has actually been established?</h2><ul class="claims">'
for t, k in [("The shroud is a real linen cloth with a faint image, documented in France from about 1354 and kept in Turin since 1578.", "established"),
             ("Three laboratories radiocarbon-dated samples from one corner to AD 1260–1390 (Nature, 1989).", "established"),
             ("The image is not ordinary paint: studies have found it is a very thin discoloration on the surface fibers, and how it formed is still unexplained.", "investigation"),
             ("Critics of the 1988 test argue the corner sample may have been repaired or contaminated; other researchers have found no evidence of a reweave in the tested area.", "debated"),
             ("Newer dating methods (such as the 2022 X-ray study) suggesting a 1st-century age have not been independently repeated or accepted by radiocarbon specialists.", "debated"),
             ("That the shroud is the burial cloth of Jesus.", "debated")]:
    s += f'<li>{ebadge(k)}<div>{html.escape(t)}</div></li>'
s += '</ul>'
s += '<h2>What researchers are saying</h2><p><strong>Those who think the shroud may be authentic</strong> point to the detailed match between its wounds and the Gospel accounts of Jesus\' scourging, crowning with thorns and crucifixion, to the difficulty of explaining how a medieval artist made a negative image without paint, and to questions about whether the 1988 sample represented the whole cloth.</p>'
s += '<p><strong>Those who think it is medieval</strong> point to the radiocarbon result, which the laboratories still stand behind, to the bishop of Troyes\' 1389 report that an artist had confessed to making it, and to the absence of any certain record of the cloth before the 1350s. A 2025 modeling study argued the image fits a cloth laid over a shallow sculpture.</p>'
s += '<p><strong>The Catholic Church</strong>, which owns the shroud, makes no official claim about its authenticity. Popes have described it as an icon that invites people to reflect on Christ\'s suffering and love.</p>'
s += '<h2>What would change the picture?</h2><p>A new, openly documented radiocarbon test on samples from several parts of the cloth, carried out by independent laboratories, would be the clearest way to test the 1988 result. No new carbon dating has been permitted since 1988. Until then, the shroud\'s origin remains debated.</p>'
s += '<h2>Questions</h2>' + "".join(f'<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>' for q, a in _faq)
s += '<p class="links"><a href="/biblical-archaeology/noahs-ark-discovery/">Has Noah\'s Ark been found?</a><a href="/biblical-archaeology/caiaphas-ossuary/">The Caiaphas ossuary</a><a href="/biblical-archaeology/pontius-pilate-stone/">The Pilate Stone</a><a href="/biblical-archaeology/">All discoveries</a></p>'
s += '<h2>Sources</h2>' + src_list(list(dict.fromkeys((l, u) for _, _, l, u in SHROUD_TIMELINE))) + reviewed()
s += '</div></section>' + (GAL_JS if IMG_BY_SUBJ.get("shroud-of-turin") else "") + appbox() + footer()
write(path, s); urls.append(path)

# Hub
path = "/biblical-archaeology/"
ld = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": "Biblical Archaeology", "inLanguage": "en", "dateModified": TODAY},
    crumbs_ld([("Biblical Archaeology", path)])]})
s = head("Biblical Archaeology: Discoveries That Connect to the Bible | UpVerse Bible", "Real archaeological discoveries connected to the Bible: the Tel Dan Stele, Pilate Stone, Dead Sea Scrolls, Pool of Siloam and more, with each claim's evidence clearly labeled.", path,
         extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n{ARCH_CSS}\n{NEWS_CSS}\n<style>.feat{{display:block;border-left:5px solid var(--gold)}}.dcard img{{width:100%;height:170px;object-fit:cover;border-radius:10px;margin-bottom:10px;background:#222}}.dcard .nmeta{{font-size:14px;color:var(--muted);margin-top:8px}}.dcard[hidden]{{display:none}}</style>\n', image=og_image("dead-sea-scrolls")) + header(active="explore")
s += '<section class="sec"><div class="wrap"><p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Biblical Archaeology</p><h1 class="h1">Biblical Archaeology</h1>'
s += '<p class="lead">Ancient inscriptions, manuscripts and places that connect to the people and events of the Bible. Every claim is labeled so you can see what is established and what is still debated.</p>' + ARCH_DISCLAIMER
s += latest_block(NEWS_ARTS)
_cards = [(d[0], d[1], d[5][0], d[3][min(1, len(d[3]) - 1)][1]) for d in DISCOVERIES] + [("noahs-ark-discovery", "Has Noah's Ark been found?", "The Durupınar site in Turkey: what has been found, what is disputed, and what the 2026 fieldwork may show.", "investigation"), ("shroud-of-turin", "The Shroud of Turin", "The linen cloth many believe wrapped Jesus' body: its history, the 1988 carbon dating and what is still debated.", "debated")]
def _opt(name, lab, vals): return f'<label>{lab}<select data-f="{name}"><option value="">All</option>' + "".join(f'<option>{html.escape(v)}</option>' for v in vals) + '</select></label>'
_cats = sorted({ARCH_META[c[0]][0] for c in _cards}); _eras = list(dict.fromkeys(ARCH_META[c[0]][1] for c in sorted(_cards, key=lambda c: ["Early world (Genesis 1–11)", "Exodus & conquest", "Kings of Israel & Judah", "Exile & return", "Between the Testaments", "Life of Jesus", "Early church"].index(ARCH_META[c[0]][1]))))
s += '<h2 id="all">All discoveries and investigations</h2><div class="flt" role="group" aria-label="Filter discoveries">' + _opt("cat", "Category", _cats) + _opt("era", "Biblical era", _eras) + _opt("ev", "Evidence", [EVIDENCE[k][0] for k in EVIDENCE if any(c[3] == k for c in _cards)]) + '</div><p class="muted" id="fcount" aria-live="polite"></p><div class="grid" id="dgrid">'
for slug, title, para, ev in _cards:
    cat, era = ARCH_META[slug]; pub, upd = ARCH_DATES[slug]; im = IMG_BY_SUBJ.get(slug, [None])[0]
    pic = f'<img src="{im["thumb"].format(w=500)}" alt="{html.escape(im["alt"])}" width="500" height="{round(500*im["height"]/im["width"])}" loading="lazy" decoding="async">' if im else ""
    s += f'<a class="card dcard" href="/biblical-archaeology/{slug}/" data-cat="{html.escape(cat)}" data-era="{html.escape(era)}" data-ev="{html.escape(EVIDENCE[ev][0])}">{pic}<span class="lbl">{html.escape(EVIDENCE[ev][0])}</span><strong>{html.escape(title)}</strong><p>{html.escape(para[:140].rsplit(" ", 1)[0])}…</p><div class="nmeta">{html.escape(cat)} · {html.escape(era)}<br>Published {fdate(pub)} · Updated {fdate(upd)}</div></a>'
s += '</div>'
s += """<script>(function(){var sel=document.querySelectorAll('.flt select'),cards=document.querySelectorAll('#dgrid .dcard'),cnt=document.getElementById('fcount');function go(){var f={};sel.forEach(function(x){f[x.dataset.f]=x.value});var n=0;cards.forEach(function(c){var ok=(!f.cat||c.dataset.cat===f.cat)&&(!f.era||c.dataset.era===f.era)&&(!f.ev||c.dataset.ev===f.ev);c.hidden=!ok;if(ok)n++});cnt.textContent=n+' of '+cards.length+' shown'}sel.forEach(function(x){x.addEventListener('change',go)});go()})();</script>"""
s += '<h2 id="labels">How we label evidence</h2><dl class="legend">' + "".join(f'<dt>{ebadge(k)}</dt><dd>{html.escape(v[1])}</dd>' for k, v in EVIDENCE.items()) + '</dl>' + reviewed()
s += '<p class="muted">Photographs are used under their licenses and credited on each page. See all <a href="/image-credits/">image credits</a>.</p>'
s += '</div></section>' + appbox() + footer()
write(path, s); urls.append(path)

EXPLORE_MORE += [("/biblical-archaeology/", "search", "Biblical Archaeology", f"{len(DISCOVERIES)} discoveries, evidence clearly labeled"),
                 ("/biblical-archaeology/noahs-ark-discovery/", "scroll", "Has Noah's Ark been found?", "The Durupınar investigation, explained"),
                 ("/biblical-archaeology/shroud-of-turin/", "search", "The Shroud of Turin", "What science and history say"),
                 ("/archaeology-news/", "clock", "Archaeology News", "New discoveries, carefully checked")]

# Image credits page (every published image with its full license record)
path = "/image-credits/"
s = head("Image Credits & Licenses | UpVerse Bible", "Credits and license details for every photograph used on UpVerse Bible's archaeology and places pages.", path, extra=GAL_CSS) + header(active="explore")
s += '<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/biblical-archaeology/">Biblical Archaeology</a> › Image credits</p><h1 class="h1">Image credits</h1>'
s += '<p><strong>The Story of Eternity:</strong> all artwork is by Gustave Doré, from <i>La Grande Bible de Tours</i> (1866), in the public domain. The scans are derived from AionianBible.org by Nainoia Inc.</p>'
s += '<p>We only use photographs whose licenses allow commercial use, and we credit every photographer. Images marked CC BY-SA are shared under the same license. If you are a rights holder and see an error, please <a href="/support/">contact us</a>.</p>'
s += '<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:15.5px"><thead><tr><th style="text-align:left;padding:8px;border-bottom:2px solid var(--line)">Image</th><th style="text-align:left;padding:8px;border-bottom:2px solid var(--line)">Creator</th><th style="text-align:left;padding:8px;border-bottom:2px solid var(--line)">License</th><th style="text-align:left;padding:8px;border-bottom:2px solid var(--line)">Used on</th></tr></thead><tbody>'
_use = {k: (f"/places-of-the-bible/{k[6:]}/" if k.startswith("place:") else f"/archaeology-news/{k[5:]}/" if k.startswith("news:") else f"/biblical-archaeology/{k}/") for k in IMG_BY_SUBJ}
for i in IMAGES:
    if i["status"] != "approved": continue
    lic = f'<a href="{i["license_url"]}" rel="license noopener" target="_blank">{i["license"]}</a>'
    s += f'<tr><td style="padding:8px;border-bottom:1px solid var(--line)"><a href="{i["source_url"]}" rel="noopener" target="_blank">{html.escape(i["title"])}</a></td><td style="padding:8px;border-bottom:1px solid var(--line)">{html.escape(i["creator"])}</td><td style="padding:8px;border-bottom:1px solid var(--line)">{lic}</td><td style="padding:8px;border-bottom:1px solid var(--line)"><a href="{_use[i["subject"]]}">View page</a></td></tr>'
s += f'</tbody></table></div><p class="muted">Licenses last verified: {REVIEWED}.</p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)
