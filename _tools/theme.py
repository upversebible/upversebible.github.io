"""Clean Product design: shared head, header and footer for upversebible.com."""
import html as H

BASE = "https://upversebible.com"
APP = "https://apps.apple.com/app/id6839408539"
LANGS = [("en", "/", "English"), ("es", "/es/", "Español"), ("pt", "/pt/", "Português"), ("fr", "/fr/", "Français"), ("de", "/de/", "Deutsch")]

UI = {
 "en": dict(bible="Read the Bible", features="Features", verses="Bible verses", support="Support", download="Download free", language="Language",
            light="Light mode", dark="Dark mode", privacy="Privacy", terms="Terms", free="Free forever", noads="No ads or tracking", langs5="5 languages",
            store="Download on the App Store"),
 "es": dict(bible="Biblia", features="Funciones", verses="Versículos", support="Ayuda", download="Descargar gratis", language="Idioma",
            light="Modo claro", dark="Modo oscuro", privacy="Privacidad", terms="Términos", free="Gratis para siempre", noads="Sin anuncios ni rastreo", langs5="5 idiomas",
            store="Descargar en el App Store"),
 "pt": dict(bible="Bíblia", features="Recursos", verses="Versículos", support="Ajuda", download="Baixar grátis", language="Idioma",
            light="Modo claro", dark="Modo escuro", privacy="Privacidade", terms="Termos", free="Grátis para sempre", noads="Sem anúncios nem rastreamento", langs5="5 idiomas",
            store="Baixar na App Store"),
 "fr": dict(bible="Bible", features="Fonctions", verses="Versets", support="Aide", download="Télécharger", language="Langue",
            light="Mode clair", dark="Mode sombre", privacy="Confidentialité", terms="Conditions", free="Gratuit pour toujours", noads="Sans publicité ni pistage", langs5="5 langues",
            store="Télécharger sur l'App Store"),
 "de": dict(bible="Bibel", features="Funktionen", verses="Bibelverse", support="Hilfe", download="Kostenlos laden", language="Sprache",
            light="Heller Modus", dark="Dunkler Modus", privacy="Datenschutz", terms="Bedingungen", free="Für immer kostenlos", noads="Keine Werbung, kein Tracking", langs5="5 Sprachen",
            store="Im App Store laden"),
}

CSS = """:root{--bg:#fff;--bg2:#F7F8FA;--card:#fff;--text:#0F1115;--muted:#4B515B;--line:#EBEDF0;--accent:#C62828;--accentText:#B71C1C;--tint:#FDECEC;--btn:#0F1115;--btnText:#fff}
[data-theme=dark]{--bg:#0E0F12;--bg2:#15171B;--card:#1A1C21;--text:#F2F3F5;--muted:#AEB4BD;--line:#2A2D33;--accent:#E5484D;--accentText:#FF8A8A;--tint:#3A1C1E;--btn:#F2F3F5;--btnText:#0F1115}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0E0F12;--bg2:#15171B;--card:#1A1C21;--text:#F2F3F5;--muted:#AEB4BD;--line:#2A2D33;--accent:#E5484D;--accentText:#FF8A8A;--tint:#3A1C1E;--btn:#F2F3F5;--btnText:#0F1115}:root:not([data-theme=light]) .theme .moon{display:none}:root:not([data-theme=light]) .theme .sun{display:block}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:18px/1.6 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
a{color:var(--accentText)}h1,h2,h3{font-family:"Space Grotesk",Inter,sans-serif;letter-spacing:-.02em;line-height:1.1}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.top{border-bottom:1px solid var(--line);background:var(--bg)}
.top .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;padding-top:14px;padding-bottom:14px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--text);margin-right:auto}
.brand img{width:40px;height:40px;border-radius:10px;border:1px solid var(--line)}.brand span{font:700 22px "Space Grotesk",Inter,sans-serif}
.top .bar{gap:12px}.nav{border-top:1px solid var(--line)}.nav .wrap{display:flex;flex-wrap:nowrap;gap:4px;overflow-x:auto;padding-top:6px;padding-bottom:6px;scrollbar-width:none}
.nav a{display:flex;align-items:center;gap:7px;min-height:48px;padding:0 11px;border-radius:12px;color:var(--text);text-decoration:none;font-weight:600;font-size:16.5px;white-space:nowrap}
.nav a:hover{background:var(--bg2)}.nav a[aria-current=page]{background:var(--tint);color:var(--accentText)}
.nav .nav-mobile{display:none}
@media(max-width:1120px){
  .nav .nav-desktop{display:none}
  .nav .nav-mobile{display:grid;position:relative;overflow:visible;grid-template-columns:minmax(0,1fr) auto auto;gap:4px;padding:6px 12px}
  .nav-mobile > a,.nav-mobile summary{min-height:48px;padding:0 8px;font-size:16px;white-space:normal}
  .nav-mobile > a{min-width:0;overflow-wrap:anywhere}
  .nav-mobile > a svg,.nav-mobile summary svg{flex:none}
  .nav-mobile summary{display:flex;align-items:center;gap:5px;border-radius:12px;font-weight:600;list-style:none;cursor:pointer}
  .nav-mobile summary::-webkit-details-marker{display:none}
  .nav-mobile summary:hover,.nav-mobile details[open] summary{background:var(--bg2)}
  .nav-mobile :is(a,summary):focus-visible{outline:2px solid var(--accentText);outline-offset:-2px}
  .nav-mobile .nav-panel{position:absolute;inset:100% 0 auto;z-index:10;max-height:65vh;overflow:auto;padding:6px 12px 10px;background:var(--bg);border-bottom:1px solid var(--line);box-shadow:0 8px 16px #0002}
  .nav-mobile .nav-panel a{white-space:normal;overflow-wrap:anywhere}
}
@media(max-width:380px){
  .nav-mobile > a svg,.nav-mobile summary svg{display:none}
}
.skip{position:absolute;left:-999px;top:8px;background:var(--btn);color:var(--btnText);padding:12px 16px;border-radius:10px;z-index:50}.skip:focus{left:12px}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.lang{display:flex;align-items:center;gap:6px;height:44px;padding:0 10px;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--text)}
.lang select{border:0;background:transparent;color:inherit;font:600 16px Inter,sans-serif;cursor:pointer}
.theme{width:44px;height:44px;border-radius:10px;border:1px solid var(--line);background:var(--card);display:flex;align-items:center;justify-content:center;cursor:pointer;color:var(--text)}
.theme .moon{display:block}.theme .sun{display:none}[data-theme=dark] .theme .moon{display:none}[data-theme=dark] .theme .sun{display:block}
.cta{display:inline-flex;align-items:center;min-height:44px;border:1px solid var(--line);color:var(--text);text-decoration:none;padding:0 16px;border-radius:10px;font-weight:600;background:var(--card)}
.btn{display:inline-block;background:var(--btn);color:var(--btnText);text-decoration:none;padding:16px 26px;border-radius:12px;font-weight:600;font-size:18px}
.btn2{display:inline-block;border:1px solid var(--line);color:var(--text);text-decoration:none;padding:15px 24px;border-radius:12px;font-weight:600;font-size:18px}
.pill{display:inline-block;background:var(--tint);color:var(--accentText);font-size:15px;font-weight:600;padding:7px 12px;border-radius:999px}
.hero{display:flex;flex-wrap:wrap;align-items:center;gap:48px;padding:64px 0 56px}.hero>div:first-child{flex:1 1 480px;min-width:0}
.hero h1{font-size:clamp(40px,6vw,64px);margin:18px 0 0}.lead{font-size:20px;color:var(--muted);max-width:540px;margin:20px 0 0}
.row{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}.ticks{display:flex;flex-wrap:wrap;gap:20px;margin-top:26px;color:var(--muted);font-size:16px}
.phones{flex:0 1 540px;display:flex;gap:18px;justify-content:center}.phones .shot{width:min(250px,44vw);height:auto;border-radius:22px;box-shadow:0 20px 50px rgba(0,0,0,.18)}
.phone{width:min(240px,44vw);aspect-ratio:240/500;border-radius:36px;border:8px solid #0F1115;background-size:cover;background-position:center;position:relative;overflow:hidden}
.phone>div{position:absolute;inset:0;display:flex;align-items:center;padding:22px}.phone p{margin:0;font:600 20px/1.35 "Space Grotesk",sans-serif;color:#fff}
.phone small{display:block;margin-top:8px;font:600 11px Inter,sans-serif;letter-spacing:.14em;color:#fff;opacity:.85}
.band{background:var(--bg2);padding:64px 0}.band h2,.sec h2{font-size:clamp(30px,4vw,40px);margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin-top:30px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px}.card h3{font-size:20px;margin:16px 0 6px}.card p{margin:0;color:var(--muted)}
.ico{width:46px;height:46px;border-radius:12px;background:var(--tint);display:flex;align-items:center;justify-content:center;color:var(--accent)}
.sec{padding:64px 0}.player{border:1px solid var(--line);border-radius:20px;padding:22px;background:var(--card)}
.player audio{width:100%;margin-top:10px}.dark{background:#0F1115;color:#fff;border-radius:28px;padding:48px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between}
.dark h2{color:#fff;max-width:620px}.dark .btn{background:#fff;color:#0F1115}
.shots{display:flex;gap:12px;overflow-x:auto;padding:4px 0 8px;margin-top:26px}.shots img{height:380px;border-radius:16px;border:1px solid var(--line)}
.info{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:28px;margin-top:22px;scroll-margin-top:16px}.info h2{font-size:26px;margin:0 0 8px}.info h3{font-size:18px;margin:18px 0 4px}
.info .muted,.muted{color:var(--muted);font-size:16px}.info .mail{font-size:20px;font-weight:700}
details{border-top:1px solid var(--line);padding:12px 0}details:first-of-type{border-top:0}summary{cursor:pointer;font-weight:600}
blockquote{margin:0 0 14px;font:600 26px/1.45 "Space Grotesk",sans-serif}blockquote .r{color:var(--accentText)}blockquote sup{font:600 13px Inter,sans-serif;color:var(--muted);margin-right:4px}
.links a{display:inline-block;margin:0 16px 10px 0;font-weight:600}
.foot{border-top:1px solid var(--line);padding:40px 0 28px;color:var(--muted);font-size:17px;background:var(--bg2)}.fcols{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:24px}.fcols div{display:flex;flex-direction:column;gap:6px}.fcols strong{color:var(--text);margin-bottom:4px}.foot a{color:var(--text);text-decoration:none;padding:6px 0}.foot a:hover{text-decoration:underline}.copy{margin:12px 0 0;font-size:15px}.social{display:flex;flex-wrap:wrap;gap:8px 20px;margin:28px 0 0}.social a{font-weight:600}
.era{margin-top:48px}.era h2{font-size:30px;margin:0}.era .when{color:var(--muted);font-size:16px;margin:4px 0 0}
.tl{border-left:3px solid var(--line);margin:22px 0 0 10px;padding-left:28px}.stop{position:relative;padding:0 0 30px}.stop:before{content:"";position:absolute;left:-38px;top:6px;width:14px;height:14px;border-radius:50%;background:var(--accent);border:3px solid var(--bg)}
.stop h3{font-size:22px;margin:0 0 6px}.stop p{margin:0 0 10px}.stop blockquote{font-size:20px;font-weight:500}.stop audio{width:100%;max-width:520px}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;margin-top:12px}.pair .card blockquote{font-size:19px;font-weight:500}.tag{font-size:13px;font-weight:700;letter-spacing:.1em;color:var(--muted)}
.narrow{max-width:820px}.h1{font-size:clamp(34px,5vw,50px);margin:14px 0 14px}.crumbs{margin:0 0 12px;color:var(--muted);font-size:16px}.crumbs a{color:var(--accentText)}
.sec h2,.band h2{margin-top:40px}.sec .wrap>h2:first-child,.band .wrap>h2:first-child{margin-top:0}.sec h3{font-size:22px;margin:26px 0 8px}
a.card{display:block;text-decoration:none;color:inherit;transition:border-color .15s}a.card:hover{border-color:var(--accent)}a.card strong{font-size:20px;display:block}a.card p{margin:6px 0 0}
blockquote cite{display:block;margin-top:12px;font:600 16px Inter,sans-serif;font-style:normal;color:var(--muted)}blockquote .r,.r{color:var(--accentText)}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0}.actions .btn,.actions .btn2{display:inline-flex;align-items:center;gap:8px;min-height:52px}
button.btn2{background:var(--card);font:inherit;font-weight:600;cursor:pointer}
.prayer{font-style:italic;border-left:4px solid var(--accent);padding:4px 0 4px 18px}
.votd{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:30px;margin-top:22px}.votd blockquote{margin-top:16px}.votd h2{font-size:24px;margin:26px 0 8px}
.pill svg{vertical-align:-3px;margin-right:4px}
.sbox{display:flex;gap:10px;margin:10px 0}.sbox input{flex:1;min-width:0;min-height:56px;font:18px Inter,sans-serif;padding:0 18px;border:2px solid var(--line);border-radius:14px;background:var(--card);color:var(--text)}.sbox input:focus{border-color:var(--accent);outline:none}
.hit{margin-top:12px}.pl{float:right;color:var(--accent)}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:22px}.tiles a{display:flex;gap:14px;align-items:center;min-height:84px;padding:18px 20px;border:1px solid var(--line);border-radius:18px;background:var(--card);text-decoration:none;color:var(--text);font-weight:600;font-size:19px}.tiles a:hover{border-color:var(--accent)}.tiles .ico{flex:none}
.tiles small{display:block;font-weight:400;font-size:16px;color:var(--muted)}
.cont[hidden]{display:none}.cont{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;background:var(--tint);border-radius:18px;padding:18px 22px;margin-top:18px}.cont strong{font-size:19px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media(max-width:640px){blockquote{font-size:21px;font-weight:500}.cta{display:none}.lang svg{display:none}.brand img{width:34px;height:34px}.brand{gap:8px}.lang select{font-size:15px}.lang{padding:0 6px}.top .bar{gap:8px}.brand span{font-size:18px}.nav a{font-size:16px}.hero{padding-top:36px}.dark{padding:32px}}"""

ICON = {
 "cal": '<rect x="3" y="4" width="18" height="17" rx="3"/><path d="M3 9h18M8 2v4M16 2v4"/>',
 "phone": '<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M9 7h6M9 11h6"/>',
 "head": '<path d="M3 14v-2a9 9 0 0 1 18 0v2"/><rect x="3" y="14" width="5" height="7" rx="2"/><rect x="16" y="14" width="5" height="7" rx="2"/>',
 "star": '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>',
 "heart": '<path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/>',
 "chat": '<path d="M4 5h16v12H8l-4 4z"/>',
 "home": '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 "book": '<path d="M4 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H4z"/><path d="M20 4h-5a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h6z"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1L7 17M17 7l2.1-2.1"/>',
 "quote": '<path d="M7 7h4v6H5V9a2 2 0 0 1 2-2zM15 7h4v6h-6V9a2 2 0 0 1 2-2zM5 13c0 3 1 4 3 5M13 13c0 3 1 4 3 5"/>',
 "scroll": '<path d="M6 3h11a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H8a3 3 0 0 1-3-3V6"/><path d="M9 8h7M9 12h7M9 16h4"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "bookmark": '<path d="M6 3h12v18l-6-4-6 4z"/>',
 "pray": '<path d="M12 3v7M9 21l3-8 3 8M7 11l5-1 5 1"/>',
}
def svg(n, s=20):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'
def icon(n):
    return f'<div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">{ICON[n]}</svg></div>'

SOCIAL = [("Facebook", "https://www.facebook.com/profile.php?id=61596883869525"), ("Instagram", "https://www.instagram.com/upversebible/"),
          ("TikTok", "https://www.tiktok.com/@upverse.bible"), ("YouTube", "https://www.youtube.com/@upversebible")]
APPSTORE = "https://apps.apple.com/us/app/upverse-daily-bible-verse/id6839408539"
NAV = {'en': {'explore': 'Explore', 'prayers': 'Prayers', 'home': 'Home', 'read': 'Read the Bible', 'audio': 'Audio Bible', 'votd': 'Verse of the Day', 'bverses': 'Bible Verses', 'stories': 'Bible Stories', 'search': 'Search', 'getapp': 'Get the app', 'menu': 'Menu'}, 'es': {'explore': 'Explorar', 'prayers': 'Oraciones', 'home': 'Inicio', 'read': 'Leer la Biblia', 'audio': 'Biblia en audio', 'votd': 'Versículo del día', 'bverses': 'Versículos', 'stories': 'Historias', 'search': 'Buscar', 'getapp': 'Obtener la app', 'menu': 'Menú'}, 'pt': {'explore': 'Explorar', 'prayers': 'Orações', 'home': 'Início', 'read': 'Ler a Bíblia', 'audio': 'Bíblia em áudio', 'votd': 'Versículo do dia', 'bverses': 'Versículos', 'stories': 'Histórias', 'search': 'Buscar', 'getapp': 'Baixar o app', 'menu': 'Menu'}, 'fr': {'explore': 'Explorer', 'prayers': 'Prières', 'home': 'Accueil', 'read': 'Lire la Bible', 'audio': 'Bible audio', 'votd': 'Verset du jour', 'bverses': 'Versets', 'stories': 'Histoires', 'search': 'Rechercher', 'getapp': "Obtenir l'app", 'menu': 'Menu'}, 'de': {'explore': 'Entdecken', 'prayers': 'Gebete', 'home': 'Start', 'read': 'Bibel lesen', 'audio': 'Hörbibel', 'votd': 'Vers des Tages', 'bverses': 'Bibelverse', 'stories': 'Geschichten', 'search': 'Suchen', 'getapp': 'App laden', 'menu': 'Menü'}}

def head(title, desc, path, lang="en", alternates=None, extra="", image=None, ogtype="website"):
    ogimg = H.escape(image) if image else f"{BASE}/og.png"
    ogdim = "" if image else '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
    if len(desc) > 160:
        desc = desc[:157].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    t, d = H.escape(title), H.escape(desc)
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">\n' for l, p in alternates)
        alt += f'<link rel="alternate" hreflang="x-default" href="{BASE}/">\n'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{BASE}{path}">
{alt}<meta name="apple-itunes-app" content="app-id=6839408539">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="UpVerse Bible"><meta name="application-name" content="UpVerse Bible"><meta name="apple-mobile-web-app-title" content="UpVerse Bible">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}">
<meta property="og:url" content="{BASE}{path}"><meta property="og:image" content="{ogimg}">
{ogdim}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{ogimg}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{extra}<style>{CSS}</style>
</head>
<body>
"""

def header(lang="en", home_path="/", active=""):
    u = UI[lang]; n = NAV[lang]
    opts = "".join(f'<option value="{p}"{" selected" if l==lang else ""}>{nm}</option>' for l, p, nm in LANGS)
    items = [("home", home_path, n["home"], "home"), ("read", "/bible/", n["read"], "book"), ("audio", "/audio-bible/", n["audio"], "head"),
             ("votd", "/verse-of-the-day/", n["votd"], "sun"), ("prayers", "/prayers/", n["prayers"], "heart"), ("verses", "/verses/", n["bverses"], "quote"),
             ("explore", "/explore-the-bible/", n["explore"], "clock"), ("search", "/search/", n["search"], "search")]
    def nav_link(item):
        key, href, label, glyph = item
        current = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{current}>{svg(glyph)}<span>{label}</span></a>'

    nav = "".join(nav_link(item) for item in items)
    shortcuts = "".join(nav_link(item) for item in items if item[0] in ("read", "search"))
    menu_links = "".join(nav_link(item) for item in items if item[0] not in ("read", "search"))
    menu_icon = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="{home_path}"><img src="/icon-192.png" alt="" width="40" height="40"><span>UpVerse Bible</span></a>
<label class="lang"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg><span class="sr">{u['language']}</span>
<select onchange="location.href=this.value" aria-label="{u['language']}">{opts}</select></label>
<button class="theme" type="button" aria-label="{u['dark']} / {u['light']}" onclick="upvTheme()">
<svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
<svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
<a class="cta" href="{APP}">{n['getapp']}</a>
</div><nav class="nav" aria-label="Main"><div class="wrap nav-desktop">{nav}</div>
<div class="wrap nav-mobile">{shortcuts}
<details onkeydown="if(event.key==='Escape' &amp;&amp; this.open){{event.preventDefault();this.open=false;this.querySelector('summary').focus()}}">
<summary>{menu_icon}<span>{n['menu']}</span></summary><div class="nav-panel">{menu_links}</div>
</details></div></nav></header>
<main id="main">
"""

SCROLL_TOP = '<script>(function(){try{var n=performance.getEntriesByType("navigation")[0];if(n&&n.type==="reload"&&!location.hash&&"scrollRestoration" in history){history.scrollRestoration="manual";scrollTo(0,0);addEventListener("load",function(){scrollTo(0,0)});addEventListener("pagehide",function(){history.scrollRestoration="auto"})}}catch(e){}})();</script>'

ANALYTICS_BLOCK = '<!--UPV-ANALYTICS--><script data-goatcounter="https://upversebible.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script><script>(function(){var PT=\'129874174\';document.addEventListener(\'click\',function(e){var a=e.target.closest&&e.target.closest(\'a[href*="apps.apple.com"]\');if(!a)return;var seg=(location.pathname.split(\'/\')[1]||\'home\').replace(/[^a-z0-9-]/g,\'\').slice(0,30)||\'home\';if(PT&&a.href.indexOf(\'pt=\')<0){try{var u=new URL(a.href);u.searchParams.set(\'pt\',PT);u.searchParams.set(\'ct\',\'web-\'+seg);u.searchParams.set(\'mt\',\'8\');a.href=u.toString()}catch(x){}}if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:\'appstore-click-\'+seg,title:\'App Store click\',event:true});if(window.gtag)window.gtag(\'event\',\'appstore_click\',{section:seg})},true)})();</script><style>#upv-cb{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:640px;margin:0 auto;background:var(--card,#fff);color:var(--text,#111);border:1px solid var(--line,#ddd);border-radius:14px;box-shadow:0 6px 24px rgba(0,0,0,.18);padding:14px 16px;font:16px/1.45 Inter,system-ui,sans-serif}#upv-cb p{margin:0 0 10px}#upv-cb .r{display:flex;gap:10px;flex-wrap:wrap}#upv-cb button{min-height:44px;padding:0 18px;border-radius:10px;font:600 16px Inter,system-ui,sans-serif;cursor:pointer}#upv-cb .y{background:var(--btn,#111);color:var(--btnText,#fff);border:0}#upv-cb .n{background:transparent;color:var(--text,#111);border:1px solid var(--line,#ccc)}</style><script>(function(){var GA=\'G-5FLMSVD7FJ\',K=\'upv_consent\';function load(){if(window.__upvga)return;window.__upvga=1;var s=document.createElement(\'script\');s.async=1;s.src=\'https://www.googletagmanager.com/gtag/js?id=\'+GA;document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag(\'js\',new Date());gtag(\'config\',GA)}var c=null;try{c=localStorage.getItem(K)}catch(e){}if(c===\'yes\'){load();return}if(c===\'no\')return;function show(){var b=document.createElement(\'div\');b.id=\'upv-cb\';b.setAttribute(\'role\',\'region\');b.setAttribute(\'aria-label\',\'Analytics choice\');b.innerHTML=\'<p>May we count your visit with Google Analytics? It uses cookies and helps us see which pages help people. <a href=\"/privacy/\">Privacy</a></p><div class=\"r\"><button class=\"y\" type=\"button\">OK</button><button class=\"n\" type=\"button\">No thanks</button></div>\';function set(v){try{localStorage.setItem(K,v)}catch(e){}b.remove();if(v===\'yes\')load()}b.querySelector(\'.y\').onclick=function(){set(\'yes\')};b.querySelector(\'.n\').onclick=function(){set(\'no\')};document.body.appendChild(b)}if(document.readyState===\'loading\')document.addEventListener(\'DOMContentLoaded\',show);else show()})();</script><!--/UPV-ANALYTICS-->'
def footer(lang="en"):
    u = UI[lang]; n = NAV[lang]
    return f"""</main>
<footer class="foot"><div class="wrap">
<div class="fcols"><div><strong>Read</strong><a href="/bible/">{n['read']}</a><a href="/audio-bible/">{n['audio']}</a><a href="/verse-of-the-day/">{n['votd']}</a><a href="/prayers/">{n['prayers']}</a><a href="/saved/">Saved verses</a></div>
<div><strong>Explore</strong><a href="/explore-the-bible/">Explore the Bible</a><a href="/verses/">{n['bverses']}</a><a href="/stories/">{n['stories']}</a><a href="/bible-timeline/">Bible timeline</a><a href="/prophecies-about-jesus/">Prophecies about Jesus</a></div>
<div><strong>UpVerse Bible</strong><a href="/about/">About UpVerse Bible</a><a href="/app/">UpVerse Bible app for iPhone</a><a href="/support/">{u['support']}</a><a href="/privacy/">{u['privacy']}</a><a href="/terms/">{u['terms']}</a></div></div>
<p class="langs">Read UpVerse Bible in: <a href="/" hreflang="en" lang="en">English</a> · <a href="/es/" hreflang="es" lang="es">Español</a> · <a href="/pt/" hreflang="pt" lang="pt">Português</a> · <a href="/fr/" hreflang="fr" lang="fr">Français</a> · <a href="/de/" hreflang="de" lang="de">Deutsch</a></p><p class="social">{"".join(f'<a href="{u}" rel="me noopener" target="_blank">{n}</a>' for n, u in SOCIAL)}</p><p class="copy">© 2026 UpVerse Bible · Scripture: King James Version (public domain in the U.S.) · Audio: AI narration</p></div></footer>
<script>function upvTheme(){{var d=document.documentElement,cur=d.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'),n=cur==='dark'?'light':'dark';d.dataset.theme=n;try{{localStorage.setItem('theme',n)}}catch(e){{}}}}</script>
{SCROLL_TOP}{ANALYTICS_BLOCK}
</body></html>
"""
