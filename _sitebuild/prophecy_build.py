# exec'd from site.py after jesus_build: prophecy hub, prophecy pages, messianic list (keeps /prophecies-about-jesus/), future prophecy.
exec(open(f"{SB}/prophecy_data.py").read())
P_CSS = """<style>.badge{display:inline-flex;align-items:center;gap:6px;font:600 14px Inter,sans-serif;padding:6px 12px;border-radius:999px;margin:0 6px 6px 0;border:1px solid var(--line);background:var(--card)}
.badge i{width:10px;height:10px;border-radius:50%;display:inline-block}.b-explicit i{background:#2E7D32}.b-event i{background:#1565C0}.b-traditional i{background:#8A6508}.b-typology i{background:#6A1B9A}.b-historical i{background:#00838F}.b-debated i{background:#E65100}.b-future i{background:#455A64}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:16px;margin-top:14px}.pair .card blockquote{font-size:20px;font-weight:500}.tag{font:700 13px Inter,sans-serif;letter-spacing:.1em;color:var(--muted);margin-bottom:8px}</style>"""

def badges(cls): return "".join(f'<span class="badge b-{c}" title="{html.escape(CLASSES[c][1])}"><i></i>{CLASSES[c][0]}</span>' for c in cls)
def qrefs(refs):
    out = ""
    for r in refs:
        b, c, vs = parse_ref(r)
        out += scripture(b, c, vs)
    return out

for slug, title, grp, cls, prefs, who, when, frefs, fwhen, ctx, expl, notes, rel in PROPHECIES2:
    path = f"/bible-prophecies/{slug}/"
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f"{title}: prophecy and fulfillment", "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse Bible"}},
        crumbs_ld([("Bible prophecies", "/bible-prophecies/"), (title, path)])]})
    ptitle = f"{title} ({prefs[0]}): Prophecy & Fulfillment"
    if len(ptitle) > 66: ptitle = f"{title}: {prefs[0]} Prophecy"   # SEO_CHECKS (Dec 13 2026): Google cuts titles past ~66 chars
    s = head(f"{ptitle} | UpVerse Bible", f"{prefs[0]} and {frefs[0]} side by side: {expl}", path,
             extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}{P_CSS}\n') + header(active="explore")
    s += f'<section class="sec"><div class="wrap" style="max-width:960px"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/bible-prophecies/">Bible prophecies</a> › {html.escape(title)}</p>'
    s += f'<span class="pill">{"Messianic prophecy" if grp=="messianic" else "Historical prophecy"}</span><h1 class="h1">{html.escape(title)}</h1><div>{badges(cls)}</div>'
    s += '<div class="pair"><div class="card"><div class="tag">THE PROPHECY · ' + html.escape(", ".join(prefs)) + f'</div>{qrefs(prefs)}<p class="muted" style="margin:0">{html.escape(who)} · {html.escape(when)}</p></div>'
    s += '<div class="card"><div class="tag">' + ("FULFILLMENT · " if "explicit" in cls or "event" in cls else "CONNECTED PASSAGE · ") + html.escape(", ".join(frefs)) + f'</div>{qrefs(frefs)}' + (f'<p class="muted" style="margin:0">{html.escape(fwhen)}</p>' if fwhen else '') + '</div></div>'
    s += f'<h2>Original context</h2><p>{html.escape(ctx)}</p><h2>The connection</h2><p>{html.escape(expl)}</p>'
    s += '<h2>Good to know</h2><ul>' + "".join(f'<li style="margin-bottom:8px">{html.escape(n)}</li>' for n in notes) + '</ul>'
    s += '<h2>How we classify this</h2>' + "".join(f'<p><span class="badge b-{c}"><i></i>{CLASSES[c][0]}</span> {html.escape(CLASSES[c][1])}</p>' for c in cls)
    s += '<p class="muted">Explanations are written by the UpVerse team. Christians do not all agree on every interpretation, and where they differ we say so.</p>'
    rl = [EV_BY_SLUG[x][1] for x in rel if x in EV_BY_SLUG]
    if rl: s += '<h2>On the Bible timeline</h2><p class="links">' + "".join(f'<a href="/bible-timeline/{e["slug"]}/">{html.escape(e["title"])}</a>' for e in rl) + '</p>'
    others = [p for p in PROPHECIES2 if p[2] == grp and p[0] != slug][:8]
    s += '<h2>More prophecies</h2><p class="links">' + "".join(f'<a href="/bible-prophecies/{p[0]}/">{html.escape(p[1])}</a>' for p in others) + '</p></div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

def plist(items):
    return '<div class="grid">' + "".join(f'<a class="card" href="/bible-prophecies/{p[0]}/"><strong>{html.escape(p[1])}</strong><p>{html.escape(p[4][0])} → {html.escape(p[7][0])}</p><div style="margin-top:10px">{badges(p[3][:1])}</div></a>' for p in items) + '</div>'
MES = [p for p in PROPHECIES2 if p[2] == "messianic"]; HIS = [p for p in PROPHECIES2 if p[2] == "historical"]
legend = '<div class="card" style="margin-top:22px"><h2 style="margin:0 0 10px;font-size:24px">How to read the labels</h2>' + "".join(f'<p style="margin:8px 0"><span class="badge b-{k}"><i></i>{v[0]}</span> {html.escape(v[1])}</p>' for k, v in CLASSES.items()) + '<p class="muted" style="margin-bottom:0">We do not publish prophecy "statistics," predict dates, or link prophecy to current news events.</p></div>'

path = "/bible-prophecies/"
s = head("Bible Prophecies and Their Fulfillment (KJV) | UpVerse Bible", "Bible prophecies side by side with their fulfillment: prophecies about Jesus, prophecies tied to history like Cyrus and the exile, and future hope, each clearly labeled.", path, extra=tl_css() + P_CSS) + header(active="explore")
s += '<section class="sec"><div class="wrap"><p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Bible prophecies</p><span class="pill">Prophecy &amp; fulfillment</span><h1 class="h1" style="font-size:clamp(38px,6vw,56px)">From Promise to Fulfillment</h1>'
s += '<p class="lead" style="max-width:720px">Discover the prophecies recorded throughout Scripture and explore their connections to biblical history, the life of Jesus Christ and the promises of the future. Each one is labeled so you can see what the Bible states directly and what is interpretation.</p>'
s += f'<h2>Prophecies about the Messiah</h2>{plist(MES)}<h2>Prophecies and history</h2>{plist(HIS)}'
s += '<h2>Prophecies of the future</h2><div class="grid"><a class="card" href="/bible-prophecies/future/"><strong>What the Bible says about the future</strong><p>The second coming, resurrection, judgment and new creation, with the main ways Christians interpret them</p></a></div>' + legend + '</div></section>' + appbox() + footer()
write(path, s); urls.append(path)

path = "/prophecies-about-jesus/"
s = head("Messianic Prophecies: Old Testament Prophecies About Jesus | UpVerse Bible", f"{len(MES)} Old Testament prophecies about Jesus side by side with the New Testament: born in Bethlehem, born of a virgin, riding on a donkey, pierced, raised from the dead.", path, extra=tl_css() + P_CSS) + header(active="explore")
s += '<section class="sec"><div class="wrap"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/bible-prophecies/">Bible prophecies</a> › About Jesus</p><span class="pill">Messianic prophecy</span><h1 class="h1">Messianic prophecies about Jesus</h1>'
s += '<p class="lead" style="max-width:720px">Old Testament passages the New Testament connects to Jesus, written centuries before His birth. Open any one to see the prophecy and its fulfillment side by side, with the original context.</p>'
s += plist(MES) + legend + '</div></section>' + appbox() + footer()
write(path, s); urls.append(path)

path = "/bible-prophecies/future/"
s = head("Bible Prophecy of the Future: Second Coming, Judgment, New Earth | UpVerse Bible", "What the Bible says about the future: Christ's return, the resurrection, the final judgment and the new heaven and earth, with the main Christian views explained simply and no date-setting.", path, extra=tl_css() + P_CSS) + header(active="explore")
s += '<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore</a> › <a href="/bible-prophecies/">Bible prophecies</a> › The future</p><span class="pill">' + badges(["future"]) + '</span><h1 class="h1">What the Bible says about the future</h1>'
s += '<p style="font-size:19px">The Bible looks forward to Christ\'s return and the renewal of all things. Christians agree on that hope while differing on the details and order of events. Jesus said, "But of that day and hour knoweth no man" (Matthew 24:36), so we never set dates or tie prophecy to today\'s headlines.</p>'
for t, refs, note in FUTURE:
    s += f'<div class="card" style="margin-top:18px"><h2 style="margin:0 0 10px;font-size:26px">{html.escape(t)}</h2>{qrefs(refs)}<p style="margin-bottom:0">{html.escape(note)}</p></div>'
s += '<h2>How Christians read Revelation</h2>' + "".join(f'<p><strong>{a}.</strong> {html.escape(d)}</p>' for a, d in APPROACHES)
s += '<h2>The thousand years (Revelation 20)</h2>' + "".join(f'<p><strong>{a}.</strong> {html.escape(d)}</p>' for a, d in MILLENNIUM)
s += '<p class="muted">Many Christians combine elements of these views. All of them affirm that Jesus will return and that God will make all things new.</p>'
s += '<p class="links"><a href="/bible-timeline/#revelation">Revelation on the timeline</a><a href="/bible-timeline/second-coming/">The Second Coming</a><a href="/bible-timeline/new-heaven-new-earth/">The new heaven and new earth</a></p></div></section>' + appbox() + footer()
write(path, s); urls.append(path)

EXPLORE_MORE += [("/bible-prophecies/", "sun", "Bible Prophecies & Fulfillment", f"{len(PROPHECIES2)} prophecies, clearly labeled")]
