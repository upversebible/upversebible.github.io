# exec'd from site.py (after phase1_build): the Bible timeline hub and one page per event.
CERT = {"unknown": "Date unknown", "traditional": "Traditional dating; scholars debate", "approximate": "Approximate", "historical": "Historically dated"}
TAGS = [("all", "All events"), ("OT", "Old Testament"), ("NT", "New Testament"), ("jesus", "Jesus Christ"),
        ("prophecy", "Prophecies"), ("miracle", "Miracles"), ("figures", "Major figures")]
ALL_EV = [(er, e) for er in ERAS_V2 for e in er["events"]]
EV_BY_SLUG = {e["slug"]: (er, e) for er, e in ALL_EV}

def pr_one(r):
    p = parse_ref(r)
    return p  # (b, c, [v..])

def tl_css():
    return """<style>.eras{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.eras a{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:var(--text);font-weight:600;font-size:16px;background:var(--card)}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}.filters button{min-height:44px;padding:0 14px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--text);font:600 16px Inter,sans-serif;cursor:pointer}
.filters button[aria-pressed=true]{background:var(--btn);color:var(--btnText);border-color:var(--btn)}
.era2{padding:34px 0 10px;scroll-margin-top:10px}.era2 .num{font:700 14px Inter,sans-serif;letter-spacing:.12em;color:var(--gold)}.era2 h2{font-size:clamp(28px,4vw,38px);margin:6px 0 4px}
.era2 .span{color:var(--muted);font-size:16px;margin:0 0 6px}.ev{display:block;position:relative;margin:14px 0 0 12px;padding:18px 22px 18px 26px;border:1px solid var(--line);border-left:4px solid var(--gold);border-radius:16px;background:var(--card);text-decoration:none;color:var(--text)}
.ev:hover{border-color:var(--accent)}.ev h3{font-size:21px;margin:0 0 6px}.ev p{margin:0;color:var(--muted)}.ev .refs{font-size:15px;font-weight:600;color:var(--accentText);margin-top:8px}
.ev[hidden]{display:none}.meta{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:10px 20px;margin:20px 0;padding:18px 20px;border:1px solid var(--line);border-radius:16px;background:var(--bg2)}
.meta div{font-size:16px}.meta b{display:block;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:2px}
.interp{border-left:4px solid var(--gold);padding:2px 0 2px 18px}.lbl{font:700 13px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
:root{--gold:#8A6508}[data-theme=dark]{--gold:#E0B44C}@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--gold:#E0B44C}}</style>"""

def ev_refs(e):
    return ", ".join(e["refs"][:2]) + (f" · read {e['read']}" if e["read"] not in e["refs"] else "")

# ---------- event pages ----------
for i, (er, e) in enumerate(ALL_EV):
    path = f"/bible-timeline/{e['slug']}/"
    kb, kc, kv = pr_one(e["refs"][0]); rb, rc, _ = pr_one(e["read"])
    key_ref = ref(kb, kc, kv)
    a = clip(f"tl-{slugify(key_ref)}", kb, kc, kv)
    prev_ = ALL_EV[i - 1][1] if i else None; next_ = ALL_EV[i + 1][1] if i + 1 < len(ALL_EV) else None
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": e["title"], "inLanguage": "en", "author": {"@type": "Organization", "name": "UpVerse"},
         "about": e["refs"][0], "isPartOf": {"@type": "WebSite", "name": "UpVerse", "url": BASE + "/"}},
        crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Bible timeline", "/bible-timeline/"), (e["title"], path)])]})
    title = f"{e['title']} ({e['refs'][0].rsplit(':',1)[0]}): Bible Timeline | UpVerse Bible"
    if len(title) > 70: title = f"{e['title']}: Bible Timeline | UpVerse Bible"
    s = head(title, f"{e['summary']}", path, extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n') + header(active="explore")
    s += f'<section class="sec"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › <a href="/bible-timeline/">Bible timeline</a> › <a href="/bible-timeline/#{er["key"]}">{html.escape(er["title"])}</a></p>'
    s += f'<span class="pill">Era {er["n"]} · {html.escape(er["title"])}</span><h1 class="h1">{html.escape(e["title"])}</h1>'
    s += f'<p class="lead" style="max-width:none">{html.escape(e["summary"])}</p>'
    s += '<div class="meta">'
    s += f'<div><b>When</b>{html.escape(e["date"])}<br><span class="muted">{CERT[e["cert"]]}</span></div>'
    if e["place"]: s += f'<div><b>Where</b>{html.escape(e["place"])}</div>'
    if e["people"]: s += f'<div><b>People</b>{html.escape(", ".join(e["people"]))}</div>'
    s += f'<div><b>Scripture</b>{html.escape(", ".join(e["refs"]))}</div></div>'
    s += f'<h2>Key verse</h2>{quote(kb, kc, kv)}<div class="player"><strong>Listen to {key_ref}</strong><div class="muted">Read aloud by Michael (AI voice)</div><audio controls preload="none" src="{a}"></audio></div>'
    s += f'<p class="actions"><a class="btn" href="/bible/{bslug(rb)}/{rc}/">{svg("book")} Read the full Scripture: {bname(rb)} {rc}</a>'
    if e.get("story"): s += f'<a class="btn2" href="/stories/{e["story"]}/">Read the full story →</a>'
    s += '</p><h2>What happened</h2>' + "".join(f'<p>{html.escape(p)}</p>' for p in e["detail"])
    if len(e["refs"]) > 1:
        s += '<h2>More Scripture</h2>' + "".join(quote(*pr_one(r)) + f'<p class="muted" style="margin:-6px 0 18px">{html.escape(r)}</p>' for r in e["refs"][1:])
    s += f'<h2>Why this story matters</h2><div class="interp"><p style="font-size:19px">{html.escape(e["why"])}</p><p class="lbl">Reflection by the UpVerse team, not Scripture</p></div>'
    def _score(j_x):
        j, (er2, x) = j_x
        if x["slug"] == e["slug"] or x is prev_ or x is next_: return None
        sp = len(set(x["people"]) & set(e["people"]) - {"God"})
        sc = sp * 10 + (4 if er2 is er else 0) + (2 if (x["tags"] & e["tags"]) - {"OT", "NT"} else 0) - abs(j - i) / 10
        return sc if (sp or er2 is er or abs(j - i) <= 6) else None
    rel = sorted([(sc, x) for sc, x in ((_score(jx), jx[1][1]) for jx in enumerate(ALL_EV)) if sc is not None], key=lambda t: -t[0])
    rel = [x for _, x in rel][:6]
    if rel: s += '<h2>Related events</h2><p class="links">' + "".join(f'<a href="/bible-timeline/{x["slug"]}/">{html.escape(x["title"])}</a>' for x in rel) + '</p>'
    if ARCH_BY_EV.get(e["slug"]): s += '<h2>Archaeology</h2><p class="links">' + "".join(f'<a href="/biblical-archaeology/{a}/">{html.escape(t)}</a>' for a, t in ARCH_BY_EV[e["slug"]]) + '</p>'
    s += '<div class="chnav">' + (f'<a class="btn2" href="/bible-timeline/{prev_["slug"]}/">← {html.escape(prev_["title"])}</a>' if prev_ else '<span></span>')
    s += (f'<a class="btn2" href="/bible-timeline/{next_["slug"]}/">{html.escape(next_["title"])} →</a>' if next_ else '<span></span>') + '</div>'
    s += f'<p class="actions"><button class="btn2" type="button" onclick="var u=location.href.split(\'#\')[0]+\'?utm_source=share&utm_medium=timeline\';if(navigator.share)navigator.share({{title:document.title,url:u}}).catch(function(){{}});else window.open(\'https://www.facebook.com/sharer/sharer.php?u=\'+encodeURIComponent(u),\'_blank\',\'noopener\')">Share this story</button><a class="btn2" href="/bible-timeline/#{e["slug"]}">See it on the timeline</a></p>'
    s += '</div></section>' + appbox() + footer()
    write(path, s); urls.append(path)

# ---------- timeline hub ----------
path = "/bible-timeline/"
ld = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "Article", "headline": "Bible Timeline: From Creation to Eternity", "inLanguage": "en"},
                 crumbs_ld([("Explore the Bible", "/explore-the-bible/"), ("Bible timeline", path)])]})
s = head("Bible Timeline in Chronological Order: Creation to Revelation | UpVerse Bible",
         f"The whole Bible story in order: {len(ALL_EV)} events in 12 eras, from Creation and Adam and Eve to Abraham, Moses, David, the prophets, the life of Jesus, the early church and Revelation.",
         path, extra=f'<script type="application/ld+json">{ld}</script>\n{tl_css()}\n') + header(active="explore")
s += f'<section class="sec" style="padding-bottom:10px"><div class="wrap narrow"><p class="crumbs"><a href="/explore-the-bible/">Explore the Bible</a> › Bible timeline</p><span class="pill">{len(ALL_EV)} events · 12 eras</span><h1 class="h1">From Creation to Eternity</h1>'
s += '<p class="lead" style="max-width:none">The story of the Bible in order. Tap any event to read about it, hear its key verse, and open the full chapter. Dates before about 1000 BC are traditional estimates that scholars debate, and the earliest chapters of Genesis cannot be dated.</p>'
s += '<a href="/story-of-eternity/" style="display:block;margin:18px 0 4px;padding:18px 20px;border-radius:14px;background:#0B0A09;color:#EDE6D8;text-decoration:none"><span style="display:block;font:600 13px Inter,sans-serif;letter-spacing:.12em;color:#E0857C">NEW · ILLUSTRATED EDITION</span><strong style="display:block;font:700 24px/1.2 Georgia,serif;margin-top:4px">The Story of Eternity</strong><span style="display:block;margin-top:4px;color:#ABA395">Walk through all 12 eras with Gustave Doré\'s engravings and follow the Scarlet Thread of promise →</span></a>'
s += '<label class="sr" for="eraj">Jump to an era</label><select id="eraj" class="sbox" style="min-height:52px;width:100%;font:600 18px Inter,sans-serif;padding:0 14px;border:2px solid var(--line);border-radius:14px;background:var(--card);color:var(--text);margin-top:14px" onchange="if(this.value)location.hash=this.value"><option value="">Jump to an era…</option>'
s += "".join(f'<option value="{er["key"]}">{er["n"]}. {html.escape(er["title"])}</option>' for er in ERAS_V2) + '</select>'
s += '<form class="sbox" role="search" onsubmit="return false"><label class="sr" for="tq">Search the timeline</label><input id="tq" type="search" placeholder="Search by person, place, book or word (e.g. Moses, Bethlehem, Daniel)"></form>'
s += '<div class="filters" role="group" aria-label="Filter events">' + "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{lb}</button>' for k, lb in TAGS) + '</div><p id="tcount" class="muted" aria-live="polite"></p></div></section>'
for er in ERAS_V2:
    s += f'<section class="era2" id="{er["key"]}"><div class="wrap narrow"><div class="num">ERA {er["n"]} · {"OLD" if er["test"]=="OT" else "NEW"} TESTAMENT</div><h2>{html.escape(er["title"])}</h2><p class="span">{html.escape(er["span"])}</p><p>{html.escape(er["intro"])}</p>'
    for e in er["events"]:
        hay = " ".join([e["title"], e["summary"], e["place"], " ".join(e["people"]), " ".join(e["refs"]), e["read"]]).lower()
        s += f'<a class="ev" id="{e["slug"]}" href="/bible-timeline/{e["slug"]}/" data-t="{" ".join(sorted(e["tags"]))}" data-h="{html.escape(hay)}"><h3>{html.escape(e["title"])}</h3><p>{html.escape(e["summary"])}</p><div class="refs">{html.escape(e["refs"][0])} · {html.escape(e["date"])}</div></a>'
    s += '</div></section>'
s += '''<script>(function(){var f='all',q=document.getElementById('tq'),bs=document.querySelectorAll('.filters button'),evs=document.querySelectorAll('.ev'),eras=document.querySelectorAll('.era2');
function run(){var t=q.value.trim().toLowerCase(),n=0;evs.forEach(function(e){var ok=(f==='all'||(' '+e.dataset.t+' ').indexOf(' '+f+' ')>=0)&&(!t||e.dataset.h.indexOf(t)>=0);e.hidden=!ok;if(ok)n++});
eras.forEach(function(s){s.hidden=!s.querySelector('.ev:not([hidden])')});document.getElementById('tcount').textContent=(f==='all'&&!t)?'':n+' event'+(n===1?'':'s')+' shown'}
bs.forEach(function(b){b.onclick=function(){f=b.dataset.f;bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});run()}});q.addEventListener('input',run);})();</script>'''
s += '<section class="sec"><div class="wrap narrow"><div class="card"><h2 style="margin:0 0 8px">How the promises were kept</h2><p>See Old Testament prophecies side by side with the moments the New Testament connects to them.</p><p class="actions" style="margin-bottom:0"><a class="btn" href="/prophecies-about-jesus/">Prophecies about Jesus →</a></p></div></div></section>'
s += appbox() + footer()
write(path, s); urls.append(path)

