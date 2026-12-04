import json, os, re, subprocess, html
SITE = "/tmp/claude-0/-home-claude/389105e2-de2a-54d8-9235-216092764ad2/scratchpad/site"
DATA = "/tmp/claude-0/-home-claude/389105e2-de2a-54d8-9235-216092764ad2/scratchpad/app/UpVerse/Resources/Data"
AUD = "/tmp/claude-0/-home-claude/389105e2-de2a-54d8-9235-216092764ad2/scratchpad/no_audio"
BASE = "https://upversebible.com"
APP = "https://apps.apple.com/app/id6839408539"
KJV = json.load(open(f"{DATA}/kjv.json"))["books"]
TIM = json.load(open(f"{DATA}/books_audio.json"))

SHOTS = [
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/61/e9/f2/61e9f2d1-d666-de40-6274-124e195d157e/UpVerse_01.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/a9/01/55/a9015586-edd3-f5ca-1183-ea95a35011b7/UpVerse_02.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/6f/b2/89/6fb289da-37fc-1d18-efab-b3b2d77a6473/UpVerse_03.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/6d/61/da/6d61da16-19a7-c985-6dd8-5d471e011277/UpVerse_04.jpg/392x0w.jpg",
 "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/d8/60/da/d860daf9-54f5-a5d3-cef2-4c9a18083c9e/UpVerse_05.jpg/392x0w.jpg",
]

CSS = """:root{--bg:#f6f5f2;--card:#fff;--text:#141414;--muted:#5d5a54;--gold:#8a6a12;--red:#c62828;--border:#e6e4de}
@media (prefers-color-scheme: dark){:root{--bg:#0d0d0e;--card:#19191b;--text:#f4f2ee;--muted:#a7a39b;--gold:#d4af37;--red:#ff4d4d;--border:#2a2a2d}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:720px;margin:0 auto;padding:40px 22px 80px}
header{display:flex;align-items:center;gap:14px;margin-bottom:24px}header img{width:56px;height:56px;border-radius:14px;border:1px solid var(--border)}
header a{color:inherit;text-decoration:none}h1{font-size:28px;margin:0;letter-spacing:-.02em}.sub{color:var(--muted);margin:2px 0 0;font-size:15px}
section{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:24px 22px;margin-top:22px}
h2{font-size:21px;margin:0 0 8px}p,li{margin:0 0 10px}ul{padding-left:20px}a{color:var(--gold)}.muted{color:var(--muted);font-size:14px}
blockquote{margin:0 0 14px;font:italic 600 24px/1.45 Georgia,"New York",serif}blockquote .r{color:var(--red)}blockquote sup{font:600 12px sans-serif;color:var(--muted);margin-right:4px}
audio{width:100%;margin:6px 0 10px}.btn{display:inline-block;background:var(--gold);color:#fff;font-weight:700;padding:12px 18px;border-radius:12px;text-decoration:none}
.shots{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px}.shots img{height:360px;border-radius:14px;border:1px solid var(--border)}
.links a{display:inline-block;margin:0 14px 8px 0}footer{color:var(--muted);font-size:13px;text-align:center;margin-top:30px}footer a{margin:0 8px}"""

LANGS = [("en", "/"), ("es", "/es/"), ("pt", "/pt/"), ("fr", "/fr/"), ("de", "/de/")]

def head(title, desc, path, lang="en", alternates=None, extra=""):
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">\n' for l, p in alternates)
        alt += f'<link rel="alternate" hreflang="x-default" href="{BASE}/">\n'
    t = html.escape(title); d = html.escape(desc)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{BASE}{path}">
{alt}<meta name="apple-itunes-app" content="app-id=6839408539">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="UpVerse">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{BASE}/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}/og.png">
{extra}<style>{CSS}</style>
</head>
<body><main>
<header><a href="/"><img src="/icon-192.png" alt="UpVerse icon" width="56" height="56"></a><div><a href="/"><h1>UpVerse Bible</h1></a><p class="sub">{{SUB}}</p></div></header>
"""

FOOT = """<footer><a href="/">UpVerse</a><a href="/verses/">Bible verses</a><a href="/#support">Support</a><a href="/#privacy">Privacy</a><a href="/#terms">Terms</a></footer>
</main></body></html>
"""

def clip(slug, b, c, vs):
    out = f"{SITE}/audio/{slug}.m4a"
    if os.path.exists(out): return f"/audio/{slug}.m4a"
    t = TIM[f"{b}_{c}"]; src = f"{AUD}/b{b}_c{c}.m4a"
    dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
    s = t[vs[0]-1]; e = t[vs[-1]] if vs[-1] < len(t) else dur
    os.makedirs(f"{SITE}/audio", exist_ok=True)
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{max(0,s-0.05)}","-to",f"{e}","-i",src,"-c:a","aac","-b:a","96k","-movflags","+faststart",out+".tmp.m4a"],check=True)
    os.rename(out+".tmp.m4a", out)
    return f"/audio/{slug}.m4a"

NAMES = json.load(open(f"{DATA}/kjv.json"))["names"]
def bname(b): return {"Psalms":"Psalm"}.get(NAMES[b], NAMES[b]).replace("I ","1 ",1) if NAMES[b].startswith("I ") else {"Psalms":"Psalm"}.get(NAMES[b], NAMES[b])
def ref(b, c, vs):
    n = bname(b)
    return f"{n} {c}" if vs is None else f"{n} {c}:{vs[0]}" + (f"-{vs[-1]}" if len(vs) > 1 else "")

def vtext(b, c, vs):
    return [(v, KJV[b][c-1][v-1]) for v in vs]

# red letter: these passages are words of Jesus (John 3:16 is red in most red-letter KJVs; Matt 6:34, John 14:27)
RED = {("42",3,16), ("39",6,34), ("42",14,27)}

def quote(b, c, vs):
    out = []
    for v, t in vtext(b, c, vs):
        cls = ' class="r"' if (str(b), c, v) in RED else ""
        out.append(f"<sup>{v}</sup><span{cls}>{html.escape(t)}</span>")
    return "<blockquote>" + " ".join(out) + "</blockquote>"

VERSES = [
 ("john-3-16", 42, 3, [16], "For God So Loved the World",
  "John 3:16 is probably the best-known verse in the Bible. Jesus is speaking to Nicodemus, a Pharisee who came to Him by night, and sums up the whole gospel in one sentence: God's love for the world, the gift of His Son, and everlasting life for whoever believes."),
 ("psalm-23", 18, 23, list(range(1,7)), "The Lord Is My Shepherd",
  "Psalm 23 is a psalm of David and one of the most loved passages of Scripture. It pictures God as a shepherd who provides, restores, guides and protects, even through the valley of the shadow of death. It is often read at funerals and in hard seasons."),
 ("jeremiah-29-11", 23, 29, [11], "I Know the Thoughts That I Think Toward You",
  "Jeremiah 29:11 comes from a letter the prophet Jeremiah sent to the people of Judah living in exile in Babylon. God promises that His thoughts toward them are of peace and not of evil, and that He will give them a future and a hope."),
 ("philippians-4-13", 49, 4, [13], "I Can Do All Things Through Christ",
  "Paul wrote Philippians 4:13 from prison. In context he is talking about contentment: he has learned to be content whether he has plenty or is in need, because Christ gives him the strength for every situation."),
 ("proverbs-3-5-6", 19, 3, [5,6], "Trust in the Lord With All Thine Heart",
  "Proverbs 3:5-6 is a father's counsel to his son: trust the Lord completely rather than leaning on your own understanding, acknowledge Him in everything, and He will direct your paths."),
 ("isaiah-40-31", 22, 40, [31], "They Shall Mount Up With Wings as Eagles",
  "Isaiah 40:31 closes a chapter of comfort for God's weary people. Those who wait on the Lord will renew their strength: they will mount up with wings as eagles, run and not be weary, walk and not faint."),
 ("romans-8-28", 44, 8, [28], "All Things Work Together for Good",
  "In Romans 8:28 Paul assures believers that God works all things together for good for those who love Him and are called according to His purpose. It sits in a chapter about suffering, hope and God's unfailing love."),
 ("joshua-1-9", 5, 1, [9], "Be Strong and of a Good Courage",
  "Joshua 1:9 is God's charge to Joshua as he takes over from Moses and prepares to lead Israel into the promised land: be strong and of good courage, do not be afraid or dismayed, for the Lord your God is with you wherever you go."),
]

ANXIETY = [(49,4,[6,7]),(59,5,[7]),(39,6,[34]),(22,41,[10]),(42,14,[27]),(18,94,[19]),(18,55,[22]),(22,26,[3])]

APPBOX = """<section><h2>Take God's Word with you</h2>
<p>UpVerse is a free KJV Bible app for iPhone with a daily verse and devotion, Home and Lock Screen verse widgets, the whole King James Bible, reading plans and quizzes. No ads, no subscriptions.</p>
<p><a class="btn" href="{APP}">Get UpVerse free on the App Store</a></p></section>""".replace("{APP}", APP)

def write(path, s):
    os.makedirs(os.path.dirname(f"{SITE}{path}index.html"), exist_ok=True)
    open(f"{SITE}{path}index.html", "w").write(s)

def others(cur):
    return '<section><h2>More Bible verses</h2><p class="links">' + "".join(
        f'<a href="/verses/{s}/">{ref(b,c,vs) if len(vs)<6 else ref(b,c,None)}</a>' for s,b,c,vs,_,_ in VERSES if s != cur) + \
        '<a href="/verses/bible-verses-about-anxiety/">Bible verses about anxiety</a></p></section>'

urls = []
for slug, b, c, vs, title, ctx in VERSES:
    r = ref(b, c, vs) if len(vs) < 6 else ref(b, c, None)
    a = clip(slug, b, c, vs)
    first = KJV[b][c-1][vs[0]-1]
    desc = f"{r} (KJV): \"{first[:110]}{'…' if len(first)>110 else ''}\" Read it, listen to it read aloud, and learn what it means."
    path = f"/verses/{slug}/"
    ld = json.dumps({"@context":"https://schema.org","@type":"Article","headline":f"{r} KJV: {title}","inLanguage":"en",
        "isPartOf":{"@type":"WebSite","name":"UpVerse","url":BASE+"/"},"about":{"@type":"CreativeWork","name":f"{r} (King James Version)"}})
    s = head(f"{r} KJV: {title} (Read & Listen) | UpVerse Bible", desc, path, extra=f'<script type="application/ld+json">{ld}</script>\n').replace("{SUB}", "Bible verses · King James Version")
    s += f"""<section><h2>{r} (KJV)</h2>
{quote(b, c, vs)}
<p class="muted">Listen: {r} read aloud by Michael (AI voice)</p>
<audio controls preload="none" src="{a}"></audio>
</section>
<section><h2>What {r} means</h2><p>{html.escape(ctx)}</p></section>
{APPBOX}
{others(slug)}
{FOOT}"""
    write(path, s); urls.append(path)

# anxiety page
path = "/verses/bible-verses-about-anxiety/"
s = head("Bible Verses About Anxiety (KJV, Read & Listen) | UpVerse Bible",
         "Comforting Bible verses about anxiety and worry from the King James Version, including Philippians 4:6-7 and 1 Peter 5:7, each read aloud.", path).replace("{SUB}", "Bible verses · King James Version")
s += "<section><h2>Bible verses about anxiety and worry</h2><p>When worry won't let go, these King James verses point back to God's care, peace and presence. Tap play to hear each one read aloud.</p></section>\n"
for b, c, vs in ANXIETY:
    r = ref(b, c, vs); slug = "anx-" + re.sub(r"[^a-z0-9]+", "-", r.lower()).strip("-")
    a = clip(slug, b, c, vs)
    s += f'<section><h2>{r}</h2>{quote(b,c,vs)}<audio controls preload="none" src="{a}"></audio></section>\n'
s += APPBOX + others("") + FOOT
write(path, s); urls.append(path)

# verses index
path = "/verses/"
s = head("Popular Bible Verses (KJV): Read & Listen | UpVerse Bible",
         "The most-loved Bible verses in the King James Version, from John 3:16 to Psalm 23, each with audio and a short explanation.", path).replace("{SUB}", "Bible verses · King James Version")
s += '<section><h2>Popular Bible verses</h2><ul>' + "".join(
    f'<li><a href="/verses/{sl}/">{(ref(b,c,vs) if len(vs)<6 else ref(b,c,None))}: {t}</a></li>' for sl,b,c,vs,t,_ in VERSES) + \
    '<li><a href="/verses/bible-verses-about-anxiety/">Bible verses about anxiety</a></li></ul></section>' + APPBOX + FOOT
write(path, s); urls.append(path)

# translated landing pages
TR = {
 "es": dict(title="UpVerse: Biblia y Versículo del Día con Widget para iPhone",
   desc="UpVerse es una app de la Biblia gratis y sin anuncios para iPhone: versículo del día, widgets para la pantalla de inicio y de bloqueo, devocional, oración y trivia bíblica.",
   sub="Versículo del día · Los 66 libros · Gratis para siempre",
   h="Una app de la Biblia gratis para iPhone",
   p="UpVerse pone la Palabra de Dios donde ya pasas el tiempo: un <b>versículo del día</b> nuevo, <b>widgets de versículos</b> para tu pantalla de inicio y de <b>bloqueo</b>, y la Biblia completa (Reina-Valera 1909). Gratis para siempre, sin anuncios y sin suscripciones.",
   li=["Versículo del día con devocional y oración","Las palabras de Jesús en rojo y los 66 libros","Trivia bíblica, juegos de memoria, rachas y niveles","Oración rápida, el Padre Nuestro y un Muro de Oración familiar","También en English, Português, Français y Deutsch"],
   btn="Descarga UpVerse gratis en el App Store", more="Soporte, privacidad y términos (en inglés)"),
 "pt": dict(title="UpVerse: Bíblia e Versículo do Dia com Widget para iPhone",
   desc="UpVerse é um app da Bíblia grátis e sem anúncios para iPhone: versículo do dia, widgets para a tela de início e de bloqueio, devocional, oração e quiz bíblico.",
   sub="Versículo do dia · Os 66 livros · Grátis para sempre",
   h="Um app da Bíblia grátis para iPhone",
   p="O UpVerse coloca a Palavra de Deus onde você já passa o tempo: um novo <b>versículo do dia</b>, <b>widgets de versículos</b> para a tela de início e de <b>bloqueio</b>, e a Bíblia completa. Grátis para sempre, sem anúncios e sem assinaturas.",
   li=["Versículo do dia com devocional e oração","As palavras de Jesus em vermelho e os 66 livros","Quiz bíblico, jogos de memória, sequências e níveis","Oração rápida, o Pai Nosso e um Mural de Oração para a família","Também em English, Español, Français e Deutsch"],
   btn="Baixe o UpVerse grátis na App Store", more="Suporte, privacidade e termos (em inglês)"),
 "fr": dict(title="UpVerse : Verset du jour et Bible en widget pour iPhone",
   desc="UpVerse est une app de la Bible gratuite et sans publicité pour iPhone : verset du jour, widgets pour l'écran d'accueil et l'écran verrouillé, méditation, prière et quiz biblique.",
   sub="Verset du jour · Les 66 livres · Gratuit pour toujours",
   h="Une app de la Bible gratuite pour iPhone",
   p="UpVerse met la Parole de Dieu là où vous passez déjà du temps : un nouveau <b>verset du jour</b>, des <b>widgets de versets</b> pour l'écran d'accueil et l'<b>écran verrouillé</b>, et toute la Bible (Darby). Gratuit pour toujours, sans publicité ni abonnement.",
   li=["Verset du jour avec méditation et prière","Les paroles de Jésus en rouge et les 66 livres","Quiz biblique, jeux de mémoire, séries et niveaux","Prière rapide, le Notre Père et un Mur de prière familial","Aussi en English, Español, Português et Deutsch"],
   btn="Téléchargez UpVerse gratuitement sur l'App Store", more="Assistance, confidentialité et conditions (en anglais)"),
 "de": dict(title="UpVerse: Bibelvers des Tages als Widget für iPhone",
   desc="UpVerse ist eine kostenlose Bibel-App ohne Werbung für iPhone: Bibelvers des Tages, Widgets für Home- und Sperrbildschirm, Andacht, Gebet und Bibelquiz.",
   sub="Vers des Tages · Alle 66 Bücher · Für immer kostenlos",
   h="Eine kostenlose Bibel-App für iPhone",
   p="UpVerse bringt Gottes Wort dorthin, wo du ohnehin Zeit verbringst: ein neuer <b>Bibelvers des Tages</b>, <b>Vers-Widgets</b> für Home- und <b>Sperrbildschirm</b> und die ganze Bibel (Elberfelder). Für immer kostenlos, ohne Werbung und ohne Abo.",
   li=["Vers des Tages mit Andacht und Gebet","Jesu Worte in Rot und alle 66 Bücher","Bibelquiz, Gedächtnisspiele, Serien und Level","Schnellgebet, das Vaterunser und eine familienfreundliche Gebetswand","Auch auf English, Español, Português und Français"],
   btn="UpVerse kostenlos im App Store laden", more="Support, Datenschutz und Nutzungsbedingungen (auf Englisch)"),
}
SHOTHTML = '<div class="shots">' + "".join(f'<img src="{u}" alt="UpVerse screenshot {i+1}" loading="lazy" width="196" height="425">' for i,u in enumerate(SHOTS)) + "</div>"
for l, t in TR.items():
    path = f"/{l}/"
    ld = json.dumps({"@context":"https://schema.org","@type":"MobileApplication","name":"UpVerse","operatingSystem":"iOS","applicationCategory":"ReferenceApplication","inLanguage":l,
                     "offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"downloadUrl":APP,"url":BASE+path,"description":t["desc"]}, ensure_ascii=False)
    s = head(t["title"], t["desc"], path, lang=l, alternates=LANGS, extra=f'<script type="application/ld+json">{ld}</script>\n').replace("{SUB}", t["sub"])
    s += f"""<section><h2>{t['h']}</h2><p>{t['p']}</p><ul>{''.join(f'<li>{x}</li>' for x in t['li'])}</ul>
<p><a class="btn" href="{APP}">{t['btn']}</a></p></section>
<section>{SHOTHTML}</section>
<section><p><a href="/#support">{t['more']}</a></p></section>
{FOOT}"""
    write(path, s); urls.append(path)

json.dump({"urls": urls, "shots": SHOTHTML, "langs": LANGS}, open("/tmp/claude-0/-home-claude/389105e2-de2a-54d8-9235-216092764ad2/scratchpad/sb_site/out.json", "w"))
print("\n".join(urls))
