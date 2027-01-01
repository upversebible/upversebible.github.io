import json, os, re, subprocess, html
from theme import head, header, footer, icon, svg, NAV, SOCIAL, APPSTORE, BASE, APP, LANGS, UI, listen_btn, size_ctl, PLAY_SVG

SITE = "/home/claude/upversebible.github.io"
DATA = "/home/claude/upverse/UpVerse/Resources/Data"
AUD = "/home/claude/upverse-audio/kjv3"
KJ = json.load(open(f"{DATA}/kjv.json"))
KJV, NAMES = KJ["books"], KJ["names"]
TIM = json.load(open(f"{DATA}/books_audio.json"))
SB = "/home/claude/sitebuild"
LANGALT = [(l, p) for l, p, _ in LANGS]

SHOTS = [
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/61/e9/f2/61e9f2d1-d666-de40-6274-124e195d157e/UpVerse_01.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/a9/01/55/a9015586-edd3-f5ca-1183-ea95a35011b7/UpVerse_02.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/6f/b2/89/6fb289da-37fc-1d18-efab-b3b2d77a6473/UpVerse_03.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/6d/61/da/6d61da16-19a7-c985-6dd8-5d471e011277/UpVerse_04.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/d8/60/da/d860daf9-54f5-a5d3-cef2-4c9a18083c9e/UpVerse_05.jpg/392x0w.jpg",
]
SHOT_ALT = {"en": ("App screenshots", "UpVerse app screenshot", "UpVerse Home Screen widgets", "UpVerse Books, the whole Bible"),
            "es": ("Capturas de la app", "Captura de UpVerse", "Widgets de UpVerse en la pantalla de inicio", "Libros de UpVerse, la Biblia completa"),
            "pt": ("Capturas do app", "Captura do UpVerse", "Widgets do UpVerse na tela de início", "Livros do UpVerse, a Bíblia completa"),
            "fr": ("Captures de l'app", "Capture d'UpVerse", "Widgets UpVerse sur l'écran d'accueil", "Livres d'UpVerse, toute la Bible"),
            "de": ("App-Screenshots", "UpVerse-Screenshot", "UpVerse-Widgets auf dem Home-Bildschirm", "UpVerse-Bücher, die ganze Bibel")}
def shothtml(l="en"):
    a = SHOT_ALT.get(l, SHOT_ALT["en"])
    return f'<div class="shots" tabindex="0" role="region" aria-label="{a[0]}">' + "".join(f'<img src="{u}" alt="{a[1]} {i+1}" loading="lazy" width="175" height="380">' for i, u in enumerate(SHOTS)) + "</div>"
SHOTHTML = shothtml("en")

def bname(b):
    n = NAMES[b]
    n = {"Psalms": "Psalm"}.get(n, n)
    n = re.sub(r"^III ", "3 ", n); n = re.sub(r"^II ", "2 ", n); n = re.sub(r"^I ", "1 ", n)
    return n

def ref(b, c, vs):
    n = bname(b)
    if vs is None or len(vs) == len(KJV[b][c-1]): return f"{n} {c}"
    return f"{n} {c}:{vs[0]}" + (f"-{vs[-1]}" if len(vs) > 1 else "")

def bslug(b):
    n = NAMES[b]
    n = re.sub(r"^III ", "3 ", n); n = re.sub(r"^II ", "2 ", n); n = re.sub(r"^I ", "1 ", n)
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")

def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def clip(slug, b, c, vs):
    out = f"{SITE}/audio/{slug}.m4a"
    if not os.path.exists(out):
        t = TIM[f"{b}_{c}"]; src = f"{AUD}/b{b}_c{c}.m4a"
        dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
        s = t[vs[0]-1]; e = t[vs[-1]] if vs[-1] < len(t) else dur
        os.makedirs(f"{SITE}/audio", exist_ok=True)
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{max(0,s-0.05)}","-to",f"{e}","-i",src,"-c:a","aac","-b:a","96k","-movflags","+faststart",out+".tmp.m4a"],check=True)
        os.rename(out+".tmp.m4a", out)
    return f"/audio/{slug}.m4a"

# words of Jesus (red letter), mapped from the public-domain Crosswire KJV (OSIS) onto our KJV text
REDMAP = json.load(open(f"{SB}/red.json"))
def vhtml(b, c, v):
    t = KJV[b][c-1][v-1]; r = REDMAP.get(f"{b}_{c}_{v}")
    if r is None: return html.escape(t)
    if r == 1: return f'<span class="r">{html.escape(t)}</span>'
    return "".join(f'<span class="r">{html.escape(x)}</span>' if red else html.escape(x) for x, red in r)
RED = {tuple(map(int, k.split("_"))) for k in REDMAP}

def quote(b, c, vs):
    return '<blockquote class="kjv">' + " ".join(f"<sup>{v}</sup><span>{vhtml(b, c, v)}</span>" for v in vs) + "</blockquote>"

def scripture(b, c, vs, big=False):
    """KJV passage + its reference, which opens the exact verse in the chapter reader."""
    r = ref(b, c, vs); u = f"/bible/{bslug(b)}/{c}/#v{vs[0]}"
    return (f'<figure class="scripture{" big" if big else ""}" style="margin-inline:0">{quote(b, c, vs)}'
            f'<figcaption class="ref"><a href="{u}">{r}</a><span class="kv">King James Version</span></figcaption></figure>')

VERSES = [
 ("john-3-16", 42, 3, [16], "For God So Loved the World",
  "John 3:16 is probably the best-known verse in the Bible. Jesus is speaking to Nicodemus, a Pharisee who came to Him by night, and sums up the whole gospel in one sentence: God's love for the world, the gift of His Son, and everlasting life for whoever believes."),
 ("psalm-23", 18, 23, list(range(1,7)), "The Lord Is My Shepherd",
  "Psalm 23 is a psalm of David and one of the most loved passages of Scripture. It pictures God as a shepherd who provides, restores, guides and protects, even through the valley of the shadow of death. It is often read at funerals and in hard seasons."),
 ("psalm-91", 18, 91, list(range(1,17)), "He That Dwelleth in the Secret Place",
  "Psalm 91 is a psalm of protection and trust. It begins with the one who dwells in the secret place of the Most High and abides under the shadow of the Almighty, and it ends with God's promise to deliver, honour and satisfy those who love Him. Many people pray it in times of danger or fear."),
 ("jeremiah-29-11", 23, 29, [11], "I Know the Thoughts That I Think Toward You",
  "Jeremiah 29:11 comes from a letter the prophet Jeremiah sent to the people of Judah living in exile in Babylon. God promises that His thoughts toward them are of peace and not of evil, and that He will give them a future and a hope."),
 ("proverbs-3-5-6", 19, 3, [5,6], "Trust in the Lord With All Thine Heart",
  "Proverbs 3:5-6 is a father's counsel to his son: trust the Lord completely rather than leaning on your own understanding, acknowledge Him in everything, and He will direct your paths."),
 ("philippians-4-13", 49, 4, [13], "I Can Do All Things Through Christ",
  "Paul wrote Philippians 4:13 from prison. In context he is talking about contentment: he has learned to be content whether he has plenty or is in need, because Christ gives him the strength for every situation."),
 ("philippians-4-6-7", 49, 4, [6,7], "Be Careful for Nothing",
  "In Philippians 4:6-7 Paul tells believers not to be anxious (\"careful\" in the KJV means full of care) but to bring everything to God in prayer with thanksgiving. The promise is the peace of God, which passes all understanding, guarding the heart and mind."),
 ("romans-8-28", 44, 8, [28], "All Things Work Together for Good",
  "In Romans 8:28 Paul assures believers that God works all things together for good for those who love Him and are called according to His purpose. It sits in a chapter about suffering, hope and God's unfailing love."),
 ("isaiah-40-31", 22, 40, [31], "They Shall Mount Up With Wings as Eagles",
  "Isaiah 40:31 closes a chapter of comfort for God's weary people. Those who wait on the Lord will renew their strength: they will mount up with wings as eagles, run and not be weary, walk and not faint."),
 ("isaiah-41-10", 22, 41, [10], "Fear Thou Not; For I Am With Thee",
  "Isaiah 41:10 is God speaking to His people Israel: do not fear, because He is with them and He is their God. He promises to strengthen, help and uphold them with the right hand of His righteousness."),
 ("joshua-1-9", 5, 1, [9], "Be Strong and of a Good Courage",
  "Joshua 1:9 is God's charge to Joshua as he takes over from Moses and prepares to lead Israel into the promised land: be strong and of good courage, do not be afraid or dismayed, for the Lord your God is with you wherever you go."),
 ("ephesians-6-10-18", 48, 6, list(range(10,19)), "The Whole Armour of God",
  "In Ephesians 6:10-18 Paul tells believers to be strong in the Lord and put on the whole armour of God: the belt of truth, the breastplate of righteousness, the gospel of peace, the shield of faith, the helmet of salvation and the sword of the Spirit, which is the word of God, all joined with prayer."),
 ("1-corinthians-13-4-7", 45, 13, [4,5,6,7], "Charity Suffereth Long",
  "1 Corinthians 13 is often called the love chapter and is read at many weddings. The King James Version uses the word charity for love. Verses 4-7 describe what love does: it is patient and kind, not proud or selfish, and it bears, believes, hopes and endures all things."),
 ("matthew-11-28", 39, 11, [28], "Come Unto Me",
  "In Matthew 11:28 Jesus invites everyone who is tired and weighed down to come to Him, and He promises to give them rest. The next verses speak of His yoke being easy and His burden light."),
 ("galatians-6-7", 47, 6, [7], "Whatsoever a Man Soweth, That Shall He Also Reap",
  "Galatians 6:7 is where the saying \"you reap what you sow\" comes from. Paul warns that God is not mocked: the choices a person makes, like seeds that are planted, bring a harvest that matches them."),
 ("genesis-1-1", 0, 1, [1], "In the Beginning God Created the Heaven and the Earth",
  "Genesis 1:1 is the first verse of the Bible. It introduces God as the Creator of everything, before the account of the six days of creation that follows in Genesis 1."),
]

TOPICS = [
 ("bible-verses-about-anxiety", "anxiety", "anxiety and worry",
  "When worry won't let go, these Bible verses point back to God's care, peace and presence.",
  [(49,4,[6,7]),(59,5,[7]),(39,6,[34]),(22,41,[10]),(42,14,[27]),(18,94,[19]),(18,55,[22]),(22,26,[3])]),
 ("bible-verses-about-love", "love", "love",
  "What the Bible says about God's love for us and how we are called to love one another.",
  [(61,4,[8]),(45,13,[4,5,6,7]),(42,15,[13]),(44,8,[38,39]),(42,13,[34]),(59,4,[8])]),
 ("bible-verses-about-peace", "peace", "peace",
  "King James verses about the peace God gives, even when life is not peaceful.",
  [(42,14,[27]),(49,4,[7]),(22,26,[3]),(42,16,[33]),(3,6,[24,25,26]),(50,3,[15])]),
 ("bible-verses-about-hope", "hope", "hope",
  "Verses to hold on to when you need hope for today and for the future.",
  [(23,29,[11]),(44,15,[13]),(22,40,[31]),(18,42,[11]),(57,11,[1]),(24,3,[22,23])]),
 ("bible-verses-about-strength", "strength", "strength",
  "Scripture for the days when you feel weak and need God's strength.",
  [(49,4,[13]),(22,41,[10]),(5,1,[9]),(18,46,[1]),(15,8,[10]),(46,12,[9])]),
 ("bible-verses-about-healing", "healing", "healing",
  "King James verses about healing, comfort and God's care for the sick and broken-hearted.",
  [(23,17,[14]),(18,147,[3]),(22,53,[5]),(58,5,[15]),(1,15,[26]),(63,1,[2])]),
 ("bible-verses-about-grief", "grief", "grief and loss",
  "Comforting Bible verses for when you have lost someone you love.",
  [(39,5,[4]),(18,34,[18]),(65,21,[4]),(42,11,[25]),(51,4,[13,14]),(18,23,[4])]),
 ("bible-verses-about-forgiveness", "forgiveness", "forgiveness",
  "What the Bible says about being forgiven by God and forgiving others.",
  [(61,1,[9]),(48,4,[32]),(39,6,[14,15]),(50,3,[13]),(18,103,[12]),(22,1,[18])]),
 ("bible-verses-about-prayer", "prayer", "prayer",
  "King James verses that teach and encourage prayer.",
  [(39,7,[7]),(49,4,[6]),(51,5,[16,17,18]),(58,5,[16]),(23,33,[3]),(40,11,[24])]),
]

exec(open(f"{SB}/prayers_data.py").read())
TOPICS = TOPICS + MORE_TOPICS

def appbox():
    return f"""<section class="sec after"><div class="wrap"><div class="dark"><div><h2>Hear the whole Bible read aloud</h2>
<p style="margin:8px 0 0;max-width:560px">Get free daily verses and Lock Screen widgets on iPhone. Listen to the BSB with Barry Hays or the KJV with Michael, an AI voice. No ads.</p></div>
<a class="btn" href="{APP}">Get UpVerse on the App Store</a></div></div></section>"""

def morelinks(cur):
    a = "".join(f'<li><a href="/verses/{s}/">{ref(b,c,vs)}</a></li>' for s,b,c,vs,_,_ in VERSES if s != cur)
    t = "".join(f'<li><a href="/verses/{s}/">{k[0].upper() + k[1:]}</a></li>' for s,k,_,_,_ in TOPICS if s != cur)
    return ('<section class="sec" style="padding-top:0"><div class="wrap"><div class="more2"><div><h2>Popular verses</h2><ul class="cols">' + a + '</ul></div>'
            '<div><h2>Verses by topic</h2><ul class="cols">' + t + '</ul></div></div><p style="margin:22px 0 0"><a href="/verses/">All Bible verses &rarr;</a></p></div></section>')

def write(path, s):
    os.makedirs(f"{SITE}{path}", exist_ok=True)
    open(f"{SITE}{path}index.html", "w").write(s)

# devotional lookup (devotional pages are written later by phase1_build; same data + slug rule)
_DEVREF = json.load(open("/home/claude/upverse/Shared/Data/daily365.json"))
_DEVTXT = json.load(open(f"{DATA}/devotions.json"))
_BIDX = {}
for _b in range(66):
    _n = re.sub(r"^III ", "3 ", NAMES[_b]); _n = re.sub(r"^II ", "2 ", _n); _n = re.sub(r"^I ", "1 ", _n)
    for _nm in {NAMES[_b], _n}: _BIDX[_nm.lower()] = _b
_BIDX["psalm"] = 18; _BIDX["psalms"] = 18; _BIDX["song of songs"] = 21; _BIDX["song of solomon"] = 21; _BIDX["revelation"] = 65
DEV_BY_CH, DEV_SLUGS = {}, set()
for _dv in _DEVREF:
    _r = _dv["ref"]; _m = re.match(r"^(.+?)\s+(\d+)(?::(\d+))?", _r.strip())
    if not _m or _r not in _DEVTXT or _m.group(1).lower() not in _BIDX: continue
    _sl = slugify(_r)
    if _sl in DEV_SLUGS: continue
    DEV_SLUGS.add(_sl); DEV_BY_CH.setdefault((_BIDX[_m.group(1).lower()], int(_m.group(2))), []).append((_sl, _r, int(_m.group(3) or 1)))
for _k in DEV_BY_CH: DEV_BY_CH[_k].sort(key=lambda x: x[2])

urls = ["/"]
# ---------- verse pages ----------
for slug, b, c, vs, title, ctx in VERSES:
    r = ref(b, c, vs); a = clip(slug, b, c, vs); path = f"/verses/{slug}/"
    first = KJV[b][c-1][vs[0]-1]
    desc = f"What does {r} mean? The KJV text \"{first[:62]}{'…' if len(first)>62 else ''}\" explained in plain English, with audio."
    ld = json.dumps({"@context":"https://schema.org","@graph":[
        {"@type":"Article","headline":f"{r} KJV: {title}","inLanguage":"en","isPartOf":{"@type":"WebSite","name":"UpVerse","url":BASE+"/"}},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":f"What does {r} mean?","acceptedAnswer":{"@type":"Answer","text":ctx}}]}]})
    s = head((f"{r} KJV: {title} (Meaning)" if len(f"{r} KJV: {title} (Meaning)") <= 58 else f"{r} KJV: {title}") + " | UpVerse Bible", desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n') + header()
    s += f"""<section class="sec"><div class="wrap" style="max-width:820px"><span class="pill">King James Version</span>
<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 22px">{r}: {title}</h1>
{scripture(b, c, vs, big=len(vs) == 1)}
<div class="vtools">{listen_btn(a, r)}{size_ctl()}</div>
<section class="note" aria-labelledby="mean"><p class="eyebrow">UpVerse commentary</p><h2 id="mean">What does {r} mean?</h2><p>{html.escape(ctx)}</p><p class="small">Written by the UpVerse team to help you understand the verse. It is not Scripture.</p></section>
<p class="actions"><a class="btn2" href="/bible/{bslug(b)}/{c}/#v{vs[0]}">Read all of {bname(b)} {c} →</a>{(f'<a class="btn2" href="/devotional/{slug}/">{r} devotional and prayer →</a>' if slug in DEV_SLUGS else '')}</p></div></section>
{morelinks(slug)}{appbox()}{footer()}"""
    write(path, s); urls.append(path)

# ---------- topic pages ----------
for slug, key, label, intro, items in TOPICS:
    path = f"/verses/{slug}/"
    first = ", ".join(ref(b,c,vs) for b,c,vs in items[:2])
    s = head(f"Bible Verses About {label.title()} (KJV) | UpVerse Bible",
             f"Bible verses about {label} from the King James Version, including {first}, each read aloud.", path) + header()
    s += f'<section class="sec" style="padding-bottom:20px"><div class="wrap" style="max-width:820px"><span class="pill">King James Version</span><h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 12px">Bible verses about {label}</h1><p class="lead">{intro} Tap Listen to hear each one read aloud.</p><div class="vtools">{size_ctl()}<span class="muted">{len(items)} verses · Berean Standard Bible</span></div></div></section>'
    s += '<section style="padding:6px 0 30px"><div class="wrap vlist">'
    for b, c, vs in items:
        r = ref(b, c, vs); a = clip(f"t-{slugify(r)}", b, c, vs); u = f"/bible/{bslug(b)}/{c}/#v{vs[0]}"
        s += (f'<article class="vcard" id="{slugify(r)}"><div class="vh"><h2><a href="{u}">{r}</a></h2><a class="ctx" href="{u}">Read in context →</a></div>'
              f'<div class="scripture">{quote(b,c,vs)}</div><div class="vtools">{listen_btn(a, r, by=False)}</div></article>')
    s += '</div></section>' + morelinks(slug) + appbox() + footer()
    write(path, s); urls.append(path)

# ---------- verses index ----------
path = "/verses/"
s = head("Popular Bible Verses (KJV): Read, Listen & Meaning | UpVerse Bible",
         "The most-loved Bible verses in the King James Version, from John 3:16 to Psalm 91, plus Bible verses by topic, each with audio.", path) + header(active="verses")
s += ('<section class="sec"><div class="wrap"><span class="pill">King James Version</span><h1 class="h1">Bible verses</h1><p class="lead">Find a verse for what you are going through, or read the verses people love most. Every verse can be read aloud.</p>'
      '<div class="sbox bfind"><label class="sr" for="tf">Find a topic or verse</label><input id="tf" type="search" placeholder="Find a topic or verse, e.g. peace or John 3:16" autocomplete="off"></div>'
      '<h2 style="margin-top:34px">What’s on your heart?</h2><ul class="rows tf">')
s += "".join(f'<li><a href="/verses/{sl}/" data-n="{html.escape(lab.lower())}"><b>{lab[0].upper() + lab[1:]}</b><span>{len(it)} verses, read aloud</span></a></li>' for sl,k,lab,_,it in TOPICS)
s += '</ul><h2>Popular verses</h2><ul class="rows tf">'
s += "".join(f'<li><a href="/verses/{sl}/" data-n="{html.escape((ref(b,c,vs)+" "+t).lower())}"><b>{ref(b,c,vs)}</b><span>{t}</span></a></li>' for sl,b,c,vs,t,_ in VERSES)
s += '</ul><p id="tnone" class="muted" hidden>Nothing matches. Try <a href="/search/">searching the whole Bible</a>.</p>'
s += '<h2>Explore the story</h2><ul class="rows"><li><a href="/bible-timeline/"><b>Bible timeline</b><span>From Creation to Christ, in order</span></a></li><li><a href="/prophecies-about-jesus/"><b>Prophecies about Jesus</b><span>Promise and fulfillment side by side</span></a></li></ul></div></section>'
s += """<script>(function(){var i=document.getElementById('tf'),A=[].slice.call(document.querySelectorAll('.tf a')),no=document.getElementById('tnone');i.addEventListener('input',function(){var q=i.value.trim().toLowerCase(),n=0;A.forEach(function(a){var m=!q||a.dataset.n.indexOf(q)>-1;a.parentNode.hidden=!m;if(m)n++});no.hidden=n>0})})();</script><style>.rows li[hidden]{display:none}</style>""" + appbox() + footer()
write(path, s); urls.append(path)

for _f in ("tl_data_a.py", "tl_data_b.py", "tl_data_c.py"): exec(open(f"{SB}/{_f}").read())
EVENT_BY_STORY = {e["story"]: e["slug"] for er in ERAS_V2 for e in er["events"] if e.get("story")}
exec(open(f"{SB}/story_build.py").read())
exec(open(f"{SB}/chapter_build.py").read())

# ---------- homepages ----------
HOME = {
 "en": dict(title="UpVerse: KJV Bible Verse Widget & Audio Bible for iPhone",
   desc="UpVerse is a free, ad-free KJV Bible app for iPhone: a daily Bible verse, Bible verse widgets for your Home and Lock Screen, the whole King James Bible read aloud, quizzes and prayer.",
   pill="New in 1.6 · The whole KJV read aloud", h1="The Bible app built like your feed.",
   lead="Swipe through verses on beautiful photos, pin Scripture to your Lock Screen, and listen to every chapter of the King James Bible. Free, with no ads.",
   see="See features", feat="Everything in one free app",
   cards=[("cal","Daily verse & devotional","A new verse each day with a short reflection and prayer."),
          ("phone","Lock Screen widgets","Home and Lock Screen widgets that change with the day."),
          ("head","Audio Bible","Barry Hays reads the BSB. Michael, an AI voice, reads the KJV. Follow the highlighted verses."),
          ("star","Quizzes & streaks","Bible trivia, memory games, levels and daily streaks."),
          ("heart","Prayer Wall","Share a request and pray for others, kept family-friendly."),
          ("chat","Jesus' words in red","Jesus&#x27; words in red on daily and featured verses, easy to read on any photo.")],
   shots="See it in action", listen="Press play on any chapter",
   listen_p="Michael reads the King James Bible verse by verse, so you can follow along or just listen.",
   cta="Put God's Word where you already scroll."),
}
TRX = {
 "es": dict(title="UpVerse: Biblia y Versículo del Día con Widget para iPhone",
   desc="Lee la Biblia en español con UpVerse para iPhone. Añade el versículo del día a tu pantalla y mira gratis los cinco primeros episodios animados de Génesis.",
   pill="Gratis · Sin anuncios", h1="Biblia, audio y versículo del día para iPhone",
   lead="Lee los 66 libros de la Biblia en español, pon el versículo del día en tu pantalla de bloqueo y acompáñalo con una breve oración. Gratis y sin anuncios.",
   see="Ver funciones", feat="Más funciones gratuitas",
   cards=[("cal","Versículo del día","Un versículo nuevo cada día con devocional y oración."),
          ("phone","Widgets de pantalla de bloqueo","Widgets para la pantalla de inicio y de bloqueo."),
          ("chat","Palabras de Jesús en rojo","En el versículo del día y los versículos destacados."),
          ("star","Trivia y rachas","Trivia bíblica, juegos de memoria, niveles y rachas."),
          ("heart","Muro de Oración","Comparte una petición y ora por otros, apto para la familia."),
          ("head","Audio en inglés","Escucha la Biblia en inglés y sigue los versículos resaltados. Elige la versión BSB o KJV.")],
   shots="Mírala en acción", cta="Pon la Palabra de Dios donde ya pasas el tiempo."),
 "pt": dict(title="UpVerse: Bíblia e Versículo do Dia com Widget para iPhone",
   desc="UpVerse é um app da Bíblia grátis e sem anúncios para iPhone: versículo do dia, widgets para a tela de início e de bloqueio, devocional, oração e quiz bíblico.",
   pill="Grátis · Sem anúncios", h1="O app da Bíblia feito como o seu feed.",
   lead="Deslize por versículos em fotos lindas, coloque a Escritura na tela de bloqueio e leia a Bíblia completa. Grátis e sem anúncios.",
   see="Ver recursos", feat="Tudo em um app grátis",
   cards=[("cal","Versículo do dia","Um novo versículo por dia com devocional e oração."),
          ("phone","Widgets da tela de bloqueio","Widgets para a tela de início e de bloqueio."),
          ("chat","Palavras de Jesus em vermelho","No versículo do dia e nos versículos em destaque."),
          ("star","Quiz e sequências","Quiz bíblico, jogos de memória, níveis e sequências."),
          ("heart","Mural de Oração","Compartilhe um pedido e ore pelos outros."),
          ("head","Áudio em inglês","A Bíblia King James completa lida por Michael.")],
   shots="Veja em ação", cta="Coloque a Palavra de Deus onde você já passa o tempo."),
 "fr": dict(title="UpVerse : Verset du jour et Bible en widget pour iPhone",
   desc="UpVerse est une app de la Bible gratuite et sans publicité pour iPhone : verset du jour, widgets pour l'écran d'accueil et l'écran verrouillé, méditation, prière et quiz biblique.",
   pill="Gratuit · Sans publicité", h1="L'app de la Bible pensée comme votre fil.",
   lead="Faites défiler des versets sur de belles photos, placez l'Écriture sur votre écran verrouillé et lisez toute la Bible (Darby). Gratuit et sans publicité.",
   see="Voir les fonctions", feat="Tout dans une app gratuite",
   cards=[("cal","Verset du jour","Un nouveau verset chaque jour avec méditation et prière."),
          ("phone","Widgets d'écran verrouillé","Widgets pour l'écran d'accueil et l'écran verrouillé."),
          ("chat","Paroles de Jésus en rouge","Dans le verset du jour et les versets à la une."),
          ("star","Quiz et séries","Quiz biblique, jeux de mémoire, niveaux et séries."),
          ("heart","Mur de prière","Partagez une demande et priez pour les autres."),
          ("head","Audio en anglais","Toute la Bible King James lue par Michael.")],
   shots="Voir l'app", cta="Mettez la Parole de Dieu là où vous passez déjà du temps."),
 "de": dict(title="UpVerse: Bibelvers des Tages als Widget für iPhone",
   desc="UpVerse ist eine kostenlose Bibel-App ohne Werbung für iPhone: Bibelvers des Tages, Widgets für Home- und Sperrbildschirm, Andacht, Gebet und Bibelquiz.",
   pill="Kostenlos · Ohne Werbung", h1="Die Bibel-App, gebaut wie dein Feed.",
   lead="Wische durch Verse auf schönen Fotos, hol dir Gottes Wort auf den Sperrbildschirm und lies die ganze Bibel (Elberfelder). Kostenlos und ohne Werbung.",
   see="Funktionen ansehen", feat="Alles in einer kostenlosen App",
   cards=[("cal","Vers des Tages","Jeden Tag ein neuer Vers mit Andacht und Gebet."),
          ("phone","Sperrbildschirm-Widgets","Widgets für Home- und Sperrbildschirm."),
          ("chat","Jesu Worte in Rot","Im Vers des Tages und in ausgewählten Versen."),
          ("star","Quiz und Serien","Bibelquiz, Gedächtnisspiele, Level und Serien."),
          ("heart","Gebetswand","Teile ein Anliegen und bete für andere."),
          ("head","Audio auf Englisch","Die ganze King-James-Bibel, gelesen von Michael.")],
   shots="So sieht es aus", cta="Hol dir Gottes Wort dorthin, wo du ohnehin Zeit verbringst."),
}
HOME.update(TRX)

def stories_promo(lang):
    """The public trailer only. Keep full episodes and access checks in the app."""
    title, lead, terms, action, more, label, fallback = {
        "en": (
            "Watch Genesis come to life",
            "From the first light to the Garden of Eden, watch the first five animated episodes free in UpVerse. Open the passage after each story to read it for yourself.",
            "A monthly or yearly Stories subscription unlocks the remaining episodes while active.",
            "Get UpVerse for iPhone", "Explore the episode trailers",
            "UpVerse Stories trailer in English, 32 seconds", "Watch the trailer",
        ),
        "es": (
            "El Génesis en historias animadas",
            "Desde la primera luz hasta el jardín del Edén, disfruta gratis de los cinco primeros episodios en UpVerse. La narración es en inglés. Puedes leer el pasaje en español después de cada historia.",
            "Una suscripción mensual o anual a Stories te da acceso a los demás episodios mientras esté activa.",
            "Descargar UpVerse para iPhone", "Ver más tráileres en inglés",
            "Tráiler de UpVerse Stories en inglés, 32 segundos", "Ver el tráiler",
        ),
    }[lang]
    # The existing attribution script gives an incoming campaign precedence.
    store_link = f"https://apps.apple.com/app/id6839408539?pt=129874174&amp;ct=web-stories-{lang}&amp;mt=8"
    return """<style>
#stories{scroll-margin-top:108px;padding:clamp(28px,5vw,56px) 0;border-top:1px solid var(--line)}
#stories .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(200px,250px);gap:clamp(30px,6vw,82px);max-width:1000px;align-items:center}
#stories h2{margin:12px 0;font-size:clamp(30px,4vw,46px);line-height:1.13;text-wrap:balance}
#stories p{margin:12px 0;line-height:1.55}
#stories .terms{font-size:15px;color:var(--muted)}
#stories .row{margin-top:22px;align-items:center;gap:16px}
#stories .more{color:var(--accentText);font-weight:600;text-underline-offset:4px}
#stories video{display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:18px;background:#12131a;box-shadow:var(--shadow)}
@media(max-width:700px){#stories .wrap{grid-template-columns:100%;gap:22px}#stories video{width:min(100%,228px);justify-self:center}#stories .row{justify-content:center}#stories .btn{white-space:normal;text-align:center;padding:10px 15px}}
</style>""" + f"""
<section id="stories" aria-labelledby="stories-heading"><div class="wrap">
<div><span class="pill" lang="en">UpVerse Stories</span><h2 id="stories-heading">{title}</h2>
<p class="lead">{lead}</p><p class="terms">{terms}</p>
<div class="row"><a class="btn" href="{store_link}">{action}</a><a class="more" href="/watch/" hreflang="en">{more}</a></div></div>
<video controls playsinline preload="none" poster="/upverse-stories/poster.jpg" width="720" height="1280" aria-label="{label}"><source src="/upverse-stories/upverse-stories-trailer.mp4" type="video/mp4"><a href="/upverse-stories/">{fallback}</a></video>
</div></section>"""


PH1 = ("/img/feed_purpose2.jpg", "I can do all things through Christ which strengtheneth me.", "PHILIPPIANS 4:13", "#fff")
PH2 = ("/img/feed_m_strength1.jpg", "Let not your heart be troubled: ye believe in God, believe also in me.", "JOHN 14:1", "#FF4D4D")

def phone(p, mt=0, dim=0.3):
    img, txt, rf, col = p
    return f'<div class="phone" style="background-image:url({img});margin-top:{mt}px"><div style="background:rgba(0,0,0,{dim})"><p style="color:{col}">{html.escape(txt)}<small>{rf}</small></p></div></div>'

SEC = {k: open(f"{SB}/sec_{k}.html").read() for k in ("support","privacy","terms")}
exec(open(f"{SB}/phase1_build.py").read())
exec(open(f"{SB}/prayer_build.py").read())
exec(open(f"{SB}/arch_data.py").read())
exec(open(f"{SB}/arch_gallery.py").read())
ARCH_BY_EV, ARCH_BY_P = {}, {}
for _d in DISCOVERIES:
    for _e in _d[9]: ARCH_BY_EV.setdefault(_e, []).append((_d[0], _d[1]))
    for _p in _d[10]: ARCH_BY_P.setdefault(_p, []).append((_d[0], _d[1]))
for _e in ("noahs-ark", "the-flood"): ARCH_BY_EV.setdefault(_e, []).append(("noahs-ark-discovery", "The Noah's Ark investigation (Durupınar)"))
ARCH_BY_P.setdefault("noah", []).append(("noahs-ark-discovery", "The Noah's Ark investigation (Durupınar)"))
exec(open(f"{SB}/timeline2_build.py").read())
exec(open(f"{SB}/jesus_build.py").read())
exec(open(f"{SB}/prophecy_build.py").read())
exec(open(f"{SB}/people_build.py").read())
exec(open(f"{SB}/archaeology_build.py").read())
exec(open(f"{SB}/eternity_build.py").read())
exec(open(f"{SB}/explore_build.py").read())
exec(open(f"{SB}/home_en.py").read())
exec(open(f"{SB}/brand_build.py").read())
exec(open(f"{SB}/page404.py").read())
for l, p, _ in LANGS:
    if l == "en": continue
    h = HOME[l]; u = UI[l]
    if l == "es":
        u = dict(u, free="Biblia gratis", noads="Sin anuncios")
    ld = json.dumps({"@context":"https://schema.org","@type":"MobileApplication","name":"UpVerse Bible","alternateName":"UpVerse: Daily Bible Verse","operatingSystem":"iOS","applicationCategory":"ReferenceApplication",
        "inLanguage":l,"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"downloadUrl":APP,"url":BASE+p,"description":h["desc"]}, ensure_ascii=False)
    s = head(h["title"], h["desc"], p, lang=l, alternates=LANGALT, extra=f'<script type="application/ld+json">{ld}</script>\n') + header(l, p, active="home")
    s += f"""<div class="wrap"><section class="hero"><div><span class="pill">{h['pill']}</span><h1>{h['h1']}</h1><p class="lead">{h['lead']}</p>
<div class="row"><a class="btn" href="{APP}">{u['store']}</a><a class="btn2" href="#{'stories' if l == 'es' else 'features'}">{'Ver tráiler de Génesis' if l == 'es' else h['see']}</a></div>
<div class="ticks"><span>✓ {u['free']}</span><span>✓ {u['noads']}</span><span>✓ {u['langs5']}</span></div></div>
<div class="phones"><img class="shot" src="{SHOTS[0]}" alt="{SHOT_ALT.get(l, SHOT_ALT['en'])[2]}" width="250" height="543" style="margin-top:40px"><img class="shot" src="{SHOTS[1]}" alt="{SHOT_ALT.get(l, SHOT_ALT['en'])[3]}" width="250" height="543"></div></section></div>
{stories_promo('es') if l == 'es' else ''}
<section class="band" id="features"><div class="wrap"><h2>{h['feat']}</h2><div class="grid">"""
    s += "".join(f'<div class="card">{icon(i)}<h3>{t}</h3><p>{d}</p></div>' for i,t,d in h["cards"])
    s += f'</div></div></section><section class="sec"><div class="wrap"><h2>{h["shots"]}</h2>{shothtml(l)}</div></section>'
    if l == "en":
        s += f"""<section class="sec" style="padding-top:0"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:32px;align-items:center">
<div style="flex:1 1 420px;min-width:0"><h2>{h['listen']}</h2><p class="lead">{h['listen_p']}</p></div>
<div class="player" style="flex:1 1 440px;min-width:0"><strong>Psalm 23 · KJV</strong><div class="muted">Read by Michael (AI voice)</div><audio controls preload="none" src="/audio/psalm-23.m4a"></audio></div></div></section>
<section class="sec" style="padding-top:0" id="verses"><div class="wrap"><h2>Popular Bible verses, read aloud</h2><p class="links" style="margin-top:18px">"""
        s += "".join(f'<a href="/verses/{sl}/">{ref(b,c,vs)}</a>' for sl,b,c,vs,_,_ in VERSES[:8])
        s += "".join(f'<a href="/verses/{sl}/">Verses about {k}</a>' for sl,k,_,_,_ in TOPICS[:4])
        s += '<a href="/bible-timeline/">Bible timeline</a><a href="/stories/">Bible stories</a><a href="/prophecies-about-jesus/">Prophecies about Jesus</a><a href="/verses/">All verses →</a></p></div></section>'
    s += f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="dark"><h2>{h["cta"]}</h2><a class="btn" href="{APP}">{u["store"]}</a></div></div></section>'
    if l == "en":
        s += '<div class="wrap" style="padding-bottom:40px">' + "".join(SEC[k].replace("<section ", '<section class="info" ') for k in ("support","privacy","terms")) + "</div>"
    s += footer(l)
    write(p, s)
    if p != "/": urls.append(p)

import shutil as _sh, datetime as _dtm
os.makedirs(f"{SITE}/_tools", exist_ok=True); os.makedirs(f"{SITE}/_news/articles", exist_ok=True)
for _f in ("theme.py", "news_build.py", "arch_data.py", "red.json"): _sh.copy(f"{SB}/{_f}", f"{SITE}/_tools/{_f}")
_sh.copy(f"{SB}/tools_src/news_publish.py", f"{SITE}/_tools/news_publish.py")
_sh.copy(f"{SB}/tools_src/app_claims.py", f"{SITE}/_tools/app_claims.py")
_sh.copy(f"{SB}/tools_src/sitemap_dates.py", f"{SITE}/_tools/sitemap_dates.py")
_sh.copy(f"{SB}/tools_src/analytics.py", f"{SITE}/_tools/analytics.py")
if not os.path.exists(f"{SITE}/_news/ark_updates.json"): open(f"{SITE}/_news/ark_updates.json", "w").write("[]\n")
json.dump({"verified": "2026-12-03", "images": IMAGES, "rejected": REJECTED_IMAGES}, open(f"{SITE}/_news/image_licenses.json", "w"), indent=1, ensure_ascii=False)
import subprocess as _sp
_sp.run(f"rm -rf {SITE}/_sitebuild && mkdir -p {SITE}/_sitebuild && cd {SB} && tar cf - --exclude='*.png' --exclude='__pycache__' --exclude='theme_backup.py' . | tar xf - -C {SITE}/_sitebuild", shell=True, check=True)
open(f"{SITE}/_news/README.md", "w").write(open(f"{SB}/tools_src/NEWS_README.md").read())
exec(open(f"{SB}/tools_src/sitemap_dates.py").read())
write_sitemap(SITE, BASE, urls, include_video_pages=True)  # keep separately published trailers
_sh.copy(f"{SB}/tools_src/ld_enrich.py", f"{SITE}/_tools/ld_enrich.py")
_sh.copy(f"{SB}/tools_src/extra_pages.py", f"{SITE}/_tools/extra_pages.py")
_sp.run(["python3", "-I", f"{SITE}/_tools/extra_pages.py"], check=True)  # editor-approved seasonal pages + their links
for _f in ("topic_pages.py", "topic_qc.py", "topics_data.py"):
    _sh.copy(f"{SB}/tools_src/{_f}", f"{SITE}/_tools/{_f}")
_sp.run(["python3", "-I", f"{SITE}/_tools/topic_pages.py"], check=True)
_sp.run(["python3", "-I", f"{SITE}/_tools/ld_enrich.py"], check=True)  # complete Article structured data
from genesis_guide import build as build_genesis_guide
build_genesis_guide(SITE)
print(len(urls), "pages")
