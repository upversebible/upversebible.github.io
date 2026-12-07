"""Premium Editorial design (Dec 2026): shared head, header and footer for upversebible.com."""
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

CSS = """:root{--bg:#FBFAF6;--bg2:#F4F1EA;--card:#FFFFFF;--text:#24221F;--muted:#58534B;--line:#E6E1D6;--accent:#8B2332;--accentText:#8B2332;--tint:#F5EAE8;--btn:#8B2332;--btnText:#fff;--gold:#A18A5D;--goldText:#6E5A2E;--ink2:#3A3631;--shadow:0 18px 40px -30px rgba(36,34,31,.45)}
[data-theme=dark]{--bg:#161513;--bg2:#1D1B18;--card:#211F1C;--text:#F1ECE3;--muted:#C2BAAC;--line:#36322C;--accent:#E58A97;--accentText:#F0A3AE;--tint:#3A2427;--btn:#E58A97;--btnText:#1A1816;--gold:#CDB27F;--goldText:#D6BE8E;--ink2:#E4DDD1;--shadow:0 18px 40px -30px rgba(0,0,0,.8)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#161513;--bg2:#1D1B18;--card:#211F1C;--text:#F1ECE3;--muted:#C2BAAC;--line:#36322C;--accent:#E58A97;--accentText:#F0A3AE;--tint:#3A2427;--btn:#E58A97;--btnText:#1A1816;--gold:#CDB27F;--goldText:#D6BE8E;--ink2:#E4DDD1;--shadow:0 18px 40px -30px rgba(0,0,0,.8)}:root:not([data-theme=light]) .theme .moon{display:none}:root:not([data-theme=light]) .theme .sun{display:block}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:18px/1.65 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
a{color:var(--accentText);text-underline-offset:3px}h1,h2,h3{font-family:"Playfair Display",Georgia,serif;font-weight:600;letter-spacing:-.005em;line-height:1.15;color:var(--text)}
img{max-width:100%}
.wrap{max-width:1180px;margin:0 auto;padding:0 28px}
/* header */
.top{background:var(--bg);border-bottom:1px solid var(--line);position:relative;z-index:30}
.top .bar{display:flex;align-items:center;gap:12px;padding-top:12px;padding-bottom:12px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--text);margin-right:auto;min-height:44px}
.brand img{width:38px;height:38px;border-radius:10px;border:1px solid var(--line)}.brand span{font:600 22px "Playfair Display",Georgia,serif;letter-spacing:-.01em}
.nav{border-top:1px solid var(--line)}.nav .wrap{display:flex;justify-content:center;flex-wrap:wrap;gap:2px;padding-top:4px;padding-bottom:4px}
.nav a{display:flex;align-items:center;gap:7px;min-height:46px;padding:0 13px;border-radius:999px;color:var(--ink2);text-decoration:none;font-weight:600;font-size:16px;white-space:nowrap}
.nav a svg{color:var(--accent);opacity:.9}.nav a:hover{background:var(--bg2);color:var(--text)}.nav a[aria-current=page]{background:var(--tint);color:var(--accentText)}
.ibtn,.theme{width:46px;height:46px;border-radius:999px;border:1px solid var(--line);background:var(--card);display:inline-flex;align-items:center;justify-content:center;cursor:pointer;color:var(--text);text-decoration:none;flex:none}
.ibtn:hover,.theme:hover{border-color:var(--text)}
.theme .moon{display:block}.theme .sun{display:none}[data-theme=dark] .theme .moon{display:none}[data-theme=dark] .theme .sun{display:block}
.lang{display:flex;align-items:center;gap:6px;height:46px;padding:0 12px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--text)}
.lang select{border:0;background:transparent;color:inherit;font:600 16px Inter,sans-serif;cursor:pointer;max-width:9.5em;min-height:44px}
.cta{display:inline-flex;align-items:center;min-height:46px;border:1px solid var(--accent);color:var(--accentText);text-decoration:none;padding:0 18px;border-radius:999px;font-weight:600;background:transparent;white-space:nowrap}
.cta:hover{background:var(--tint)}
.msearch{display:none}.mbtn{display:none;align-items:center;gap:8px;min-height:46px;padding:0 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--text);font:600 16px Inter,sans-serif;cursor:pointer}
.qnav{display:none}
.mpanel{display:none}
@media(max-width:980px){.nav,.top .bar>.lang,.top .bar>.theme,.top .bar>.cta{display:none}.mbtn{display:inline-flex}
 .qnav{display:flex;justify-content:center;gap:6px;border-top:1px solid var(--line);padding:6px 12px}.qnav a{flex:1 1 auto;max-width:200px;padding:0 8px;white-space:nowrap;display:flex;align-items:center;justify-content:center;gap:6px;min-height:44px;border-radius:999px;font:600 15px Inter,sans-serif;color:var(--ink2);text-decoration:none}
 .qnav a svg{color:var(--accent)}.qnav a[aria-current=page]{background:var(--tint);color:var(--accentText)}
 .mpanel.open{display:block;position:absolute;left:0;right:0;top:100%;background:var(--bg);border-bottom:1px solid var(--line);box-shadow:0 24px 40px -20px rgba(0,0,0,.35);max-height:calc(100vh - 140px);max-height:calc(100dvh - 140px);overflow:auto;overscroll-behavior:contain}
 .mpanel nav a{display:flex;align-items:center;gap:14px;min-height:56px;padding:0 28px;border-bottom:1px solid var(--line);color:var(--text);text-decoration:none;font:600 18px Inter,sans-serif}
 .mpanel nav a svg{color:var(--accent)}.mpanel nav a[aria-current=page]{color:var(--accentText);background:var(--tint)}
 .mpanel .mrow{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:18px 28px 24px}.mpanel .lang,.mpanel .theme,.mpanel .cta{display:inline-flex}}
@media(max-width:420px){.brand span{font-size:19px}.wrap{padding:0 18px}.mbtn{padding:0 14px}}@media(max-width:369px){.qnav .xl{display:none}.qnav{gap:2px;padding:6px 8px}.brand img{width:34px;height:34px}}
.skip{position:absolute;left:-999px;top:8px;background:var(--btn);color:var(--btnText);padding:12px 16px;border-radius:10px;z-index:50}.skip:focus{left:12px}
a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible,summary:focus-visible,[tabindex]:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
/* buttons, labels */
.btn{display:inline-flex;align-items:center;gap:8px;min-height:50px;background:var(--btn);color:var(--btnText);text-decoration:none;padding:0 24px;border-radius:999px;font-weight:600;font-size:17px;border:0;cursor:pointer}
.btn:hover{filter:brightness(.92)}
.btn2{display:inline-flex;align-items:center;gap:8px;min-height:50px;border:1px solid var(--line);color:var(--text);background:var(--card);text-decoration:none;padding:0 22px;border-radius:999px;font-weight:600;font-size:17px}
.btn2:hover{border-color:var(--text)}
.pill{display:inline-block;color:var(--accentText);font:600 14px Inter,sans-serif;letter-spacing:.06em;padding:0;background:none;border-radius:0}
/* page structure */
.sec{padding:56px 0}.band{background:var(--bg2);padding:56px 0;border-block:1px solid var(--line)}
.band h2,.sec h2{font-size:clamp(28px,3.2vw,38px);margin:0}
.h1{font-size:clamp(36px,4.6vw,54px);margin:10px 0 14px;text-wrap:balance}
.lead{font-size:19px;color:var(--muted);max-width:640px;margin:14px 0 0}
.narrow{max-width:780px}.crumbs{margin:0 0 10px;color:var(--muted);font-size:15px}.crumbs a{color:var(--muted)}
.sec h2,.band h2{margin-top:44px}.sec .wrap>h2:first-child,.band .wrap>h2:first-child{margin-top:0}.sec h3{font-size:23px;margin:28px 0 8px}
.hero{display:flex;flex-wrap:wrap;align-items:center;gap:48px;padding:56px 0}.hero>div:first-child{flex:1 1 480px;min-width:0}
.hero h1{font-size:clamp(38px,5vw,58px);margin:14px 0 0}
.row{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}.ticks{display:flex;flex-wrap:wrap;gap:20px;margin-top:24px;color:var(--muted);font-size:16px}
.phones{flex:0 1 540px;display:flex;gap:18px;justify-content:center}.phones .shot{width:min(250px,44vw);height:auto;border-radius:24px;box-shadow:var(--shadow)}
.phone{width:min(240px,44vw);aspect-ratio:240/500;border-radius:36px;border:8px solid #24221F;background-size:cover;background-position:center;position:relative;overflow:hidden}
.phone>div{position:absolute;inset:0;display:flex;align-items:center;padding:22px}.phone p{margin:0;font:600 20px/1.35 "Playfair Display",serif;color:#fff}
.phone small{display:block;margin-top:8px;font:600 11px Inter,sans-serif;letter-spacing:.14em;color:#fff;opacity:.85}
/* cards and grids */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(250px,100%),1fr));gap:16px;margin-top:26px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px}.card h3{font-size:21px;margin:12px 0 6px}.card p{margin:0;color:var(--muted)}
a.card{display:block;text-decoration:none;color:inherit;transition:border-color .15s,transform .15s}a.card:hover{border-color:var(--accent)}a.card strong{font:600 20px/1.25 "Playfair Display",Georgia,serif;display:block;color:var(--text)}a.card p{margin:6px 0 0;font-size:16px}
.ico{width:48px;height:48px;border-radius:14px;background:var(--bg2);display:flex;align-items:center;justify-content:center;color:var(--accent);flex:none}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:14px;margin-top:22px}
.tiles a{display:flex;gap:14px;align-items:center;min-height:84px;padding:18px 20px;border:1px solid var(--line);border-radius:16px;background:var(--card);text-decoration:none;color:var(--text);font:600 19px/1.25 "Playfair Display",Georgia,serif}
.tiles a:hover{border-color:var(--accent)}.tiles small{display:block;font:400 16px/1.4 Inter,sans-serif;color:var(--muted);margin-top:3px}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:14px;margin-top:12px}.pair .card blockquote{font-size:19px;font-weight:400}.tag{font-size:13px;font-weight:700;letter-spacing:.1em;color:var(--muted)}
/* scripture */
blockquote{margin:0 0 14px;font:400 24px/1.55 Literata,Georgia,serif;color:var(--text)}blockquote .r,.r{color:var(--accentText)}blockquote sup{font:600 13px Inter,sans-serif;color:var(--muted);margin-right:4px}
blockquote cite{display:block;margin-top:12px;font:600 16px Inter,sans-serif;font-style:normal;color:var(--accentText)}
.prayer{font:italic 400 20px/1.6 Literata,Georgia,serif;border-left:3px solid var(--gold);padding:4px 0 4px 20px;color:var(--ink2)}
.votd{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:32px;margin-top:22px;box-shadow:var(--shadow)}.votd blockquote{margin-top:16px}.votd h2{font-size:24px;margin:26px 0 8px}
/* links lists: tidy, readable */
.links{line-height:2.1}.links a{display:inline-block;margin:0 18px 6px 0;font-weight:500;color:var(--text);text-decoration:underline;text-decoration-color:var(--line);text-decoration-thickness:1px}.links a:hover{color:var(--accentText);text-decoration-color:currentColor}
/* player */
.player{border:1px solid var(--line);border-radius:16px;padding:16px 18px;background:var(--card)}.player audio{width:100%;margin-top:8px;height:44px}.player strong{font:600 17px Inter,sans-serif}
/* app promo: quiet card */
.dark{background:var(--bg2);color:var(--text);border:1px solid var(--line);border-radius:18px;padding:18px 22px 18px 84px;display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center;justify-content:space-between;position:relative;max-width:900px;margin:0 auto}
.dark::before{content:"";position:absolute;left:22px;top:50%;margin-top:-22px;width:44px;height:44px;border-radius:11px;background:url(/icon-192.png) center/cover;border:1px solid var(--line)}
.dark>div{flex:1 1 360px;min-width:0}.dark h2{color:var(--text);font-size:19px!important;margin:0!important;max-width:620px;font-family:Inter,sans-serif;font-weight:700;letter-spacing:0}.dark p{color:var(--muted)!important;font-size:15.5px;line-height:1.5;margin:4px 0 0!important}
.dark .btn{background:var(--btn);color:var(--btnText);min-height:44px;font-size:15.5px;padding:0 18px}
.appmini{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px;border-top:1px solid var(--line);padding:22px 0 0;margin:8px 0 0;color:var(--muted);font-size:16px}.appmini img{width:44px;height:44px;border-radius:11px;border:1px solid var(--line)}.appmini b{color:var(--text)}.appmini a{font-weight:600;display:inline-flex;align-items:center;min-height:44px}
.shots{display:flex;gap:12px;overflow-x:auto;padding:4px 0 8px;margin-top:26px}.shots img{height:380px;border-radius:16px;border:1px solid var(--line)}
.info{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:28px;margin-top:22px;scroll-margin-top:16px}.info h2{font-size:26px;margin:0 0 8px}.info h3{font-size:19px;margin:18px 0 4px}
.info .muted,.muted{color:var(--muted);font-size:16px}.info .mail{font-size:20px;font-weight:700}
details{border-top:1px solid var(--line);padding:14px 0}details:first-of-type{border-top:0}summary{cursor:pointer;font-weight:600;min-height:32px}
/* footer */
/* Follow UpVerse: shared, local SVGs, no third-party requests */
.foot .follow-social{margin:24px 0 0;text-align:center}.foot .follow-label{margin:0 0 10px;font-weight:600;color:var(--text);font-size:17px}.foot-stone .follow-label{color:#302e2a}.foot .follow-links{display:flex;flex-wrap:wrap;align-items:flex-start;justify-content:center;gap:8px 10px}.foot .follow-links a{display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:4px;min-width:54px;min-height:44px;padding:0 3px 5px;color:inherit;font-size:14px;text-decoration:none;line-height:1.3}.foot .follow-links a:hover{text-decoration:underline;text-underline-offset:3px}.foot .follow-icon{display:flex;align-items:center;justify-content:center;width:44px;height:44px;border:1px solid var(--line);border-radius:50%;box-sizing:border-box}.foot-stone .follow-icon{border-color:#a69d8e}.foot .follow-icon svg{width:20px;height:20px;fill:currentColor}.foot .follow-links a:focus-visible{outline:2px solid currentColor;outline-offset:3px;border-radius:6px}

.foot.foot-stone{background:#e5e1d8;color:#302e2a;border-top:1px solid #b7afa0;font-size:18px;line-height:1.55}.foot-stone .wrap{max-width:1080px}.foot-stone .foot-identity{display:grid;justify-items:center;gap:14px;padding-bottom:24px;margin-bottom:24px;border-bottom:1px solid #b7afa0}.foot-stone .foot-brand{font:600 clamp(34px,5vw,56px)/1.1 Georgia,serif;text-decoration:none}.foot-stone a,.foot-stone .fcols strong{color:#302e2a}.foot-stone .foot-live{display:inline-flex;align-items:center;gap:10px;min-height:48px;background:#f1ede4;border:1px solid #918675;border-radius:7px;padding:8px 16px;font-weight:700;text-decoration:none}.foot-stone .foot-live span{color:#e3121b;animation:upvLiveBlink 1.6s ease-in-out infinite}@keyframes upvLiveBlink{0%,100%{opacity:1}50%{opacity:.25}}@media (prefers-reduced-motion:reduce){.foot-stone .foot-live span{animation:none}}.foot-stone .fcols{text-align:center}.foot-stone .fcols strong{font-size:22px}.foot-stone .fcols a,.foot-stone .social a{display:inline-flex;min-height:44px;align-items:center;font-size:18px;text-decoration:underline;text-underline-offset:4px}.foot-stone .fcols a{display:flex;width:fit-content;margin-inline:auto}.foot-stone .foot-language,.foot-stone .social,.foot-stone .copy{text-align:center}.foot-stone .foot-language{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px;margin:18px 0}.foot-stone .foot-language select{font:inherit;min-height:48px;min-width:152px;padding:0 10px;color:#302e2a;background:#f1ede4;border:1px solid #807669;border-radius:6px;color-scheme:light}.foot-stone .copy{font-size:15px;color:#46413a;border-top:1px solid #b7afa0;padding-top:14px}.foot-stone :focus-visible{outline:2px solid #655438;outline-offset:4px}@media(max-width:550px){.foot-stone .fcols{text-align:left;grid-template-columns:1fr}.foot-stone .fcols a{margin-inline:0}}
.foot{border-top:1px solid var(--line);padding:48px 0 30px;color:var(--muted);font-size:16px;background:var(--bg2);margin-top:24px}
.fcols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:26px}.fcols div{display:flex;flex-direction:column;gap:2px}.fcols strong{color:var(--text);margin-bottom:6px;font:600 18px "Playfair Display",Georgia,serif}
.foot a{color:var(--ink2);text-decoration:none;padding:7px 0;min-height:40px}.foot a:hover{color:var(--accentText);text-decoration:underline}
.foot .langs,.foot .social{margin:26px 0 0}.foot .langs a,.foot .social a{display:inline-block;margin-right:14px}.foot .copy{margin:18px 0 0;font-size:14px}
/* timeline (classic) */
.era{margin-top:48px}.era h2{font-size:30px;margin:0}.era .when{color:var(--muted);font-size:16px;margin:4px 0 0}
.tl{border-left:2px solid var(--line);margin:22px 0 0 10px;padding-left:28px}.stop{position:relative;padding:0 0 30px}.stop:before{content:"";position:absolute;left:-37px;top:8px;width:14px;height:14px;border-radius:50%;background:var(--accent);border:3px solid var(--bg)}
.stop h3{font-size:22px;margin:0 0 6px}.stop p{margin:0 0 10px}.stop blockquote{font-size:20px}.stop audio{width:100%;max-width:520px}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0}.actions .btn,.actions .btn2{min-height:52px}
button.btn2{font:inherit;font-weight:600;cursor:pointer}
.pill svg{vertical-align:-3px;margin-right:4px}
.sbox{display:flex;gap:10px;margin:10px 0}.sbox input{flex:1;min-width:0;min-height:58px;font:18px Inter,sans-serif;padding:0 20px;border:1.5px solid var(--line);border-radius:16px;background:var(--card);color:var(--text)}.sbox input:focus{border-color:var(--accent);outline:none}
.sbox button{min-height:58px;padding:0 24px;border-radius:16px;border:0;background:var(--btn);color:var(--btnText);font:600 17px Inter,sans-serif;cursor:pointer}
.hit{margin-top:12px}.pl{float:right;color:var(--accent)}
.cont[hidden]{display:none}.cont{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin-top:18px}.cont strong{font-size:19px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.more2{display:grid;grid-template-columns:1fr 1fr;gap:28px;border-top:1px solid var(--line);padding-top:30px}.more2 h2{font-size:24px!important;margin:0 0 12px!important}
.cols{list-style:none;margin:0;padding:0;columns:2;column-gap:24px}.cols li{break-inside:avoid}.cols a{display:block;padding:7px 0;color:var(--text);text-decoration:none;border-bottom:1px solid var(--line);font-size:16.5px}.cols a:hover{color:var(--accentText)}
@media(max-width:760px){.more2{grid-template-columns:1fr}}
.rows{list-style:none;margin:14px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr));gap:0 28px;border-top:1px solid var(--line)}
.rows a{display:flex;flex-direction:column;gap:2px;padding:14px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--text);min-height:60px;justify-content:center}
.rows b{font:600 17px Inter,sans-serif}.rows span{color:var(--muted);font-size:15.5px;line-height:1.45}.rows a:hover b{color:var(--accentText)}
.rows.play a{flex-direction:row;align-items:center;justify-content:flex-start;gap:12px;flex-wrap:wrap}.rows.play i{display:grid;place-items:center;width:40px;height:40px;border-radius:999px;background:var(--tint);color:var(--accentText);flex:none}.rows.play span{flex-basis:100%;margin-left:52px;margin-top:-8px}
.vfig{margin:-32px -32px 22px;border-radius:22px 22px 0 0;overflow:hidden;aspect-ratio:4/3;background:#1C1A17}.vfig img{display:block;width:100%;height:100%;object-fit:cover}
@media(max-width:640px){.vfig{margin:-24px -24px 18px}.votd{padding:24px}}
.jump{display:flex;flex-wrap:wrap;gap:6px;margin:22px 0 8px}.jump a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--text);text-decoration:none;font-size:15px;font-weight:600}.jump a:hover{border-color:var(--accent)}
.dgrp{margin-top:34px;scroll-margin-top:16px}.dgrp h2{font-size:26px!important;margin:0!important}
mark{background:var(--tint);color:inherit;padding:0 2px;border-radius:3px}.rh{font-size:22px!important;margin:26px 0 10px!important}.rh span{font:600 14px Inter,sans-serif;color:var(--muted);margin-left:8px}
.hit{margin-top:10px}a.card.hit strong{font-size:18px}
.lordp{display:grid;gap:6px;margin:26px 0 8px;padding:28px 30px;border:1px solid var(--line);border-radius:20px;background:var(--card);text-decoration:none;color:var(--text);box-shadow:var(--shadow)}
.lordp strong{font:600 clamp(26px,3vw,34px)/1.15 "Playfair Display",Georgia,serif}.lordp span{color:var(--muted)}.lordp .more{color:var(--accentText);font-weight:600;margin-top:6px}.lordp:hover{border-color:var(--accent)}
.feat{display:grid;grid-template-columns:1.15fr 1fr;margin:28px 0 8px;border-radius:22px;overflow:hidden;background:#1C1A17;color:#F3EEE4;text-decoration:none;box-shadow:var(--shadow)}
.feat figure{margin:0;min-height:300px}.feat img{display:block;width:100%;height:100%;object-fit:cover}.feat .ft{display:flex;flex-direction:column;justify-content:center;gap:10px;padding:34px}
.feat .pill{color:#D9BF8C}.feat strong{font:600 clamp(28px,3vw,38px)/1.1 "Playfair Display",Georgia,serif;color:#fff}.feat .ft>span:not(.pill):not(.more){color:#D7CFC1}.feat .more{color:#F3D9A4;font-weight:600}
@media(max-width:860px){.feat{grid-template-columns:1fr}.feat figure{min-height:0;aspect-ratio:16/9}.feat .ft{padding:24px}}
.sstrip{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:18px}.sstrip a{position:relative;display:block;border-radius:16px;overflow:hidden;aspect-ratio:4/5;background:#1C1A17;text-decoration:none}
.sstrip img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.sstrip span{position:absolute;left:0;right:0;bottom:0;padding:40px 14px 14px;background:linear-gradient(transparent,rgba(20,18,15,.9));color:#fff;font:600 17px/1.2 "Playfair Display",Georgia,serif}
@media(max-width:860px){.sstrip{grid-template-columns:repeat(2,minmax(0,1fr))}}
.prose{font-size:19px;line-height:1.75}
.sfig{margin:6px 0 26px;border-radius:20px;overflow:hidden;background:#1C1A17;aspect-ratio:4/3}.sfig img{display:block;width:100%;height:100%;object-fit:cover}
.sgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(230px,100%),1fr));gap:16px;margin-top:26px}
.scard{position:relative;display:flex;align-items:flex-end;aspect-ratio:4/5;border-radius:18px;overflow:hidden;background:#1C1A17;text-decoration:none;color:#fff}
.scard img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.scard>span{position:relative;display:block;width:100%;padding:56px 18px 18px;background:linear-gradient(transparent,rgba(20,18,15,.92))}
.scard b{display:block;font:600 21px/1.2 "Playfair Display",Georgia,serif}.scard small{display:block;margin-top:4px;font:600 14px Inter,sans-serif;color:#E8DCC6}
.scard.txt{background:var(--bg2);border:1px solid var(--line);color:var(--text);align-items:flex-end}.scard.txt>span{background:none;padding:22px}.scard.txt b{font-size:23px}.scard.txt small{color:var(--muted)}
.scard.txt::before{content:"";position:absolute;top:22px;left:22px;width:34px;height:2px;background:var(--gold)}
@media(max-width:600px){.sgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.scard b{font-size:17px}.scard.txt b{font-size:18px}.scard>span{padding:40px 12px 12px}.scard.txt>span{padding:14px}}
/* book chooser */
.bfind{max-width:520px;margin:22px 0 8px}.bgrp{margin-top:34px}.bgrp h2{font-size:26px!important;margin:0 0 12px!important}
.bgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(196px,100%),1fr));gap:8px 10px}
.bgrid a{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:52px;padding:0 16px;border:1px solid var(--line);border-radius:12px;background:var(--card);text-decoration:none;color:var(--text);font-weight:600;font-size:17px}
.bgrid a small{color:var(--muted);font-weight:500;font-size:14px}.bgrid a:hover{border-color:var(--accent);color:var(--accentText)}
.bsec{font:600 13px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:22px 0 10px}
@media(max-width:640px){blockquote{font-size:21px}.sec{padding:40px 0}.band{padding:40px 0}.hero{padding-top:32px}.dark{padding:16px 16px 16px 74px}.dark::before{left:16px;top:18px;margin-top:0}.dark .btn{width:100%;justify-content:center}.bgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.bgrid a{font-size:16px;padding:0 12px}.card{padding:20px}}
/* ---- one reading experience: Scripture, references, commentary (Dec 2026) ---- */
:root{--fs:21px}
.kjv{margin:0;font:400 calc(var(--fs) * 1.08)/1.7 Literata,Georgia,serif;color:var(--text)}
.kjv .r,.vs .r{color:var(--accentText)}.kjv cite{display:block;margin-top:6px;font:600 15px Inter,sans-serif;font-style:normal}.kjv cite a{color:var(--accentText);text-decoration:none;display:inline-flex;align-items:center;min-height:44px}
.kjv sup,blockquote sup,.vn{font:700 12.5px/1 Inter,sans-serif!important;color:var(--muted);vertical-align:super;margin-right:5px;letter-spacing:0}
.kjv sup:not(:first-child){margin-left:6px}
.scripture{margin:0 0 6px;padding:4px 0 4px 22px;border-left:3px solid var(--accent)}
.scripture.big .kjv{font-size:calc(var(--fs) * 1.2)}
.ref{display:flex;flex-wrap:wrap;align-items:center;gap:0 10px;margin:4px 0 0;font:600 15px Inter,sans-serif;color:var(--muted)}
.ref a{color:var(--accentText);font-weight:700;text-decoration:none;display:inline-flex;align-items:center;min-height:44px}.ref a:hover{text-decoration:underline}.ref .kv{font-weight:500;letter-spacing:.02em}
.vtools{display:flex;flex-wrap:wrap;align-items:center;gap:10px 12px;margin:18px 0 0}
.lbtn{display:inline-flex;align-items:center;gap:10px;min-height:46px;padding:0 18px 0 7px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--text);font:600 15.5px Inter,sans-serif;cursor:pointer}
.lbtn .pi{width:32px;height:32px;border-radius:50%;background:var(--btn);color:var(--btnText);display:grid;place-items:center;flex:none}
.lbtn .pi svg{float:none;color:inherit;margin-left:1px}.lbtn .pi .pa{display:none}.lbtn[aria-pressed=true] .pi .pl{display:none}.lbtn[aria-pressed=true] .pi .pa{display:block}.lbtn[aria-pressed=true]{border-color:var(--accent)}
.lbtn:hover{border-color:var(--accent)}.lbtn .tm{color:var(--muted);font-weight:500;font-variant-numeric:tabular-nums;font-size:14px}
.lbtn .by{color:var(--muted);font-weight:500;font-size:14px}
.fsc{display:inline-flex;align-items:center;gap:2px;border:1px solid var(--line);border-radius:999px;background:var(--card);padding:0 2px}
.fsc button{min-width:44px;min-height:44px;border:0;background:none;color:var(--text);font:600 15px Inter,sans-serif;cursor:pointer;border-radius:999px}.fsc button:hover{background:var(--bg2)}
.fsc .fl{font:600 13px Inter,sans-serif;color:var(--muted);padding:0 4px}
.note{margin:34px 0 0;padding:22px 24px 10px;border-radius:16px;background:var(--bg2);border:1px solid var(--line)}
.eyebrow{display:flex;align-items:center;gap:8px;margin:0;font:700 12.5px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--goldText)}
.eyebrow::before{content:"";width:18px;height:2px;background:var(--gold)}
.note h2{font-size:clamp(22px,2.6vw,27px)!important;margin:8px 0 8px!important}.note p{font:400 17.5px/1.7 Inter,sans-serif;color:var(--ink2);margin:0 0 14px}
.note .small{font-size:14px;color:var(--muted)}
.vcard{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px 26px 22px;margin:0 0 16px}
.vcard .vh{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:0 14px;margin:-8px 0 6px}
.vcard h2{font-size:22px!important;margin:0!important}.vcard h2 a{color:var(--text);text-decoration:none;display:inline-block;padding:9px 0}.vcard h2 a:hover{color:var(--accentText)}
.vcard .ctx{font:600 14.5px Inter,sans-serif;color:var(--accentText);text-decoration:none;min-height:44px;display:inline-flex;align-items:center}.vcard .ctx:hover{text-decoration:underline}
.vcard .scripture{border-left-width:2px;padding-left:18px}.vcard .vtools{margin-top:14px}
.vlist{counter-reset:v;max-width:820px}
.after{padding-top:8px}
.sec.tight{padding-bottom:16px}
@media(max-width:640px){.vcard{padding:20px 18px 18px}.scripture{padding-left:16px}.note{padding:18px 18px 6px}.lbtn .by{display:none}}
/* homepage-style section labels used on inner pages */
.kick{display:block;font:700 12.5px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--accentText);margin:0 0 6px}
/* devotional index */
.start{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(250px,100%),1fr));gap:12px;margin:18px 0 6px}
.start a{display:flex;flex-direction:column;gap:6px;padding:18px 20px;border:1px solid var(--line);border-radius:16px;background:var(--card);text-decoration:none;color:var(--text);min-height:120px}
.start a:hover{border-color:var(--accent)}.start b{font:600 19px/1.25 "Playfair Display",Georgia,serif}.start span{font-size:15px;color:var(--muted);line-height:1.5}.start em{font:700 12px Inter,sans-serif;font-style:normal;letter-spacing:.1em;text-transform:uppercase;color:var(--accentText)}
.start a.today{background:var(--tint);border-color:transparent}
.dbook{border:1px solid var(--line);border-radius:16px;background:var(--card);padding:0;margin:12px 0 0;scroll-margin-top:16px}
.dbook>summary{list-style:none;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:64px;padding:0 22px;font:600 22px "Playfair Display",Georgia,serif}
.dbook>summary::-webkit-details-marker{display:none}.dbook>summary small{font:500 15px Inter,sans-serif;color:var(--muted);margin-left:auto}
.dbook>summary::after{content:"";width:10px;height:10px;border-right:2px solid var(--muted);border-bottom:2px solid var(--muted);transform:rotate(45deg);margin:-4px 4px 0 6px;transition:transform .2s}.dbook[open]>summary::after{transform:rotate(-135deg);margin-top:4px}
.dbook .chs{padding:0 22px 18px}.dbook h3{font:700 13px Inter,sans-serif!important;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:18px 0 4px!important}
.dbook .rows{grid-template-columns:repeat(auto-fill,minmax(min(280px,100%),1fr));margin-top:4px}
.chjump{display:flex;flex-wrap:wrap;gap:6px;padding:4px 0 2px}.chjump a{display:inline-grid;place-items:center;min-width:44px;min-height:44px;border-radius:12px;border:1px solid var(--line);font:600 15px Inter,sans-serif;color:var(--text);text-decoration:none}.chjump a:hover{border-color:var(--accent);color:var(--accentText)}
@media(max-width:640px){.start{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.start a{min-height:0;padding:14px 14px}.start a.today{grid-column:1/-1}.start b{font-size:17px}.start span{font-size:14px}.dbook>summary{padding:0 16px;font-size:20px}.dbook .chs{padding:0 16px 14px}}
/* search helpers */
.qchips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0}.qchips a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--text);text-decoration:none;font:600 15px Inter,sans-serif}.qchips a:hover{border-color:var(--accent);color:var(--accentText)}
.qlab{font:700 12.5px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:28px 0 0}
/* stories without artwork: same dark card family as illustrated ones */
.scard.txt{background:radial-gradient(120% 90% at 50% 0%,#3A332A 0%,#1C1A17 70%);border:0;color:#fff}.scard.txt::before{display:none}
.scard.txt::after{content:"";position:absolute;left:50%;top:38%;width:44px;height:44px;margin:-22px 0 0 -22px;opacity:.55;background:no-repeat center/contain url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23CDB27F' stroke-width='1.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z'/%3E%3Cpath d='M4 19V5'/%3E%3Cpath d='M12 7v6M9.5 9.5h5'/%3E%3C/svg%3E")}
.scard.txt>span{background:linear-gradient(transparent,rgba(20,18,15,.6));padding:56px 18px 18px}.scard.txt b{font-size:21px}.scard.txt small{color:#E8DCC6}
@media(max-width:600px){.scard.txt b{font-size:17px}.scard.txt>span{padding:40px 12px 12px}}
/* tap targets in lists and footers */
.cols a{min-height:44px;display:flex;align-items:center}.foot a{min-height:44px;display:inline-flex;align-items:center}.fcols div a{display:flex}
.crumbs a{display:inline-block;padding:10px 0}
"""

ICON = {
 "live": '<circle cx="12" cy="12" r="3" fill="currentColor" stroke="none"/><path d="M6.4 6.4a8 8 0 0 0 0 11.2m11.2-11.2a8 8 0 0 1 0 11.2"/>',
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
          ("TikTok", "https://www.tiktok.com/@upverse.bible"), ("YouTube", "https://www.youtube.com/@upversebible"), ("Pinterest", "https://www.pinterest.com/upversebible/")]
# Local brand SVG paths from Simple Icons (CC0; marks belong to their respective owners).
SOCIAL_ICONS = {"Facebook":"M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z","Instagram":"M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077","TikTok":"M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z","YouTube":"M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z","Pinterest":"M12.017 0C5.396 0 .029 5.367.029 11.987c0 5.079 3.158 9.417 7.618 11.162-.105-.949-.199-2.403.041-3.439.219-.937 1.406-5.957 1.406-5.957s-.359-.72-.359-1.781c0-1.663.967-2.911 2.168-2.911 1.024 0 1.518.769 1.518 1.688 0 1.029-.653 2.567-.992 3.992-.285 1.193.6 2.165 1.775 2.165 2.128 0 3.768-2.245 3.768-5.487 0-2.861-2.063-4.869-5.008-4.869-3.41 0-5.409 2.562-5.409 5.199 0 1.033.394 2.143.889 2.741.099.12.112.225.085.345-.09.375-.293 1.199-.334 1.363-.053.225-.172.271-.401.165-1.495-.69-2.433-2.878-2.433-4.646 0-3.776 2.748-7.252 7.92-7.252 4.158 0 7.392 2.967 7.392 6.923 0 4.135-2.607 7.462-6.233 7.462-1.214 0-2.354-.629-2.758-1.379l-.749 2.848c-.269 1.045-1.004 2.352-1.498 3.146 1.123.345 2.306.535 3.55.535 6.607 0 11.985-5.365 11.985-11.987C23.97 5.39 18.592.026 11.985.026L12.017 0z"}
SOCIAL_LABELS = {"en":"Follow UpVerse","es":"Sigue a UpVerse","pt":"Siga a UpVerse","fr":"Suivez UpVerse","de":"Folge UpVerse"}
def social_footer(lang="en"):
    label = SOCIAL_LABELS.get(lang, SOCIAL_LABELS["en"])
    links = "".join(f'<a href="{url}" rel="me noopener" target="_blank"><span class="follow-icon" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false" aria-hidden="true"><path d="{SOCIAL_ICONS[name]}"/></svg></span><span>{name}</span></a>' for name, url in SOCIAL)
    return f'<nav class="follow-social" aria-label="{label}"><p class="follow-label">{label}</p><div class="follow-links">{links}</div></nav>'

APPSTORE = "https://apps.apple.com/us/app/upverse-bible-verse-widget/id6839408539"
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
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t;var f=+localStorage.getItem("upv_reader_fs");if(f>=16&&f<=34)document.documentElement.style.setProperty("--fs",f+"px")}}catch(e){{}}</script>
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
    cur = lambda k: ' aria-current="page"' if k == active else ''
    quick_items = (items[1], items[7], items[3])
    if lang == "en" and active == "home":
        items.insert(3, ("live", "/the-bible-live/", "The Bible, Live", "live"))
    nav = "".join(f'<a href="{h}"{cur(k)}>{svg(ic)}<span>{lb}</span></a>' for k, h, lb, ic in items)
    QS = {"en": ('<span class="xl">Read the </span>Bible', "Search", "Daily Verse"), "es": ('<span class="xl">Leer la </span>Biblia', "Buscar", "Versículo"), "pt": ('<span class="xl">Ler a </span>Bíblia', "Buscar", "Versículo"),
          "fr": ('<span class="xl">Lire la </span>Bible', "Rechercher", "Verset"), "de": ("Bibel", "Suchen", "Tagesvers")}.get(lang, ("Bible", "Search", "Verse"))
    quick = "".join(f'<a href="{h}"{cur(k)}>{svg(ic,18)}<span>{lb}</span></a>' for (k, h, _l, ic), lb in zip(quick_items, QS))
    menu_lbl = n.get("menu", "Menu")
    langsel = f'''<label class="lang"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg><span class="sr">{u['language']}</span>
<select onchange="location.href=this.value" aria-label="{u['language']}">{opts}</select></label>'''
    themebtn = f'''<button class="theme" type="button" aria-label="{u['dark']} / {u['light']}" onclick="upvTheme()">
<svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
<svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>'''
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="{home_path}"><img src="/icon-192.png" alt="" width="38" height="38"><span>UpVerse Bible</span></a>
{langsel}{themebtn}<a class="cta" href="{APP}">{n['getapp']}</a>
<a class="ibtn msearch" href="/search/" aria-label="{n['search']}">{svg("search")}</a>
<button class="mbtn" type="button" aria-expanded="false" aria-controls="mpanel" onclick="upvMenu(this)"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>{menu_lbl}</span></button>
</div><nav class="nav" aria-label="Main"><div class="wrap">{nav}</div></nav>
<nav class="qnav" aria-label="Shortcuts">{quick}</nav>
<div class="mpanel" id="mpanel"><nav aria-label="Menu">{nav}</nav><div class="mrow">{langsel}{themebtn}<a class="cta" href="{APP}">{n['getapp']}</a></div></div></header>
<main id="main">
"""

SCROLL_TOP = '<script>(function(){try{var n=performance.getEntriesByType("navigation")[0];if(n&&n.type==="reload"&&!location.hash&&"scrollRestoration" in history){history.scrollRestoration="manual";scrollTo(0,0);addEventListener("load",function(){scrollTo(0,0)});addEventListener("pagehide",function(){history.scrollRestoration="auto"})}}catch(e){}})();</script>'
ANALYTICS_BLOCK = '<!--UPV-ANALYTICS--><script data-goatcounter="https://upversebible.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script><script>(function(){var PT=\'129874174\',SK=\'upv_utm\',AB={facebook:\'fb\',instagram:\'ig\',tiktok:\'tt\',youtube:\'yt\',google:\'gg\',bing:\'bg\'};function cl(v,n){return String(v||\'\').toLowerCase().replace(/[^a-z0-9_-]/g,\'\').slice(0,n)}try{var q=new URLSearchParams(location.search),qs=q.get(\'utm_source\');if(qs)sessionStorage.setItem(SK,JSON.stringify({s:qs,c:q.get(\'utm_campaign\')||\'\'}))}catch(x){}document.addEventListener(\'click\',function(e){var a=e.target.closest&&e.target.closest(\'a[href*="apps.apple.com"]\');if(!a)return;var seg=cl(location.pathname.split(\'/\')[1]||\'home\',30)||\'home\',t=null;try{t=JSON.parse(sessionStorage.getItem(SK)||\'null\')}catch(x){}var ct=\'web-\'+seg;if(t&&t.s){ct=((AB[cl(t.s,20)]||cl(t.s,8))+\'-\'+cl(t.c,30)).replace(/-$/,\'\').slice(0,40)}if(PT&&(a.href.indexOf(\'pt=\')<0||(t&&t.s))){try{var u=new URL(a.href);u.searchParams.set(\'pt\',PT);u.searchParams.set(\'ct\',ct);u.searchParams.set(\'mt\',\'8\');a.href=u.toString()}catch(x){}}if(window.goatcounter&&window.goatcounter.count){window.goatcounter.count({path:\'appstore-click-\'+seg,title:\'App Store click\',event:true});if(t&&t.s)window.goatcounter.count({path:\'appstore-campaign-\'+ct,title:\'App Store click from campaign\',event:true})}if(window.gtag)window.gtag(\'event\',\'appstore_click\',{section:seg,app_ct:ct})},true)})();</script><style>#upv-cb{position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:640px;margin:0 auto;background:var(--card,#fff);color:var(--text,#111);border:1px solid var(--line,#ddd);border-radius:14px;box-shadow:0 6px 24px rgba(0,0,0,.18);padding:14px 16px;font:16px/1.45 Inter,system-ui,sans-serif}#upv-cb p{margin:0 0 10px}#upv-cb .r{display:flex;gap:10px;flex-wrap:wrap}#upv-cb button{min-height:44px;padding:0 18px;border-radius:10px;font:600 16px Inter,system-ui,sans-serif;cursor:pointer}#upv-cb .y{background:var(--btn,#111);color:var(--btnText,#fff);border:0}#upv-cb .n{background:transparent;color:var(--text,#111);border:1px solid var(--line,#ccc)}</style><script>(function(){var GA=\'G-5FLMSVD7FJ\',K=\'upv_consent\';function load(){if(window.__upvga)return;window.__upvga=1;var s=document.createElement(\'script\');s.async=1;s.src=\'https://www.googletagmanager.com/gtag/js?id=\'+GA;document.head.appendChild(s);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag(\'js\',new Date());gtag(\'config\',GA)}var c=null;try{c=localStorage.getItem(K)}catch(e){}if(/no-analytics/.test(location.hash)){c=\'no\';try{localStorage.setItem(K,\'no\')}catch(e){}}if(c===\'yes\'){load();return}if(c===\'no\')return;var z=\'\';try{z=Intl.DateTimeFormat().resolvedOptions().timeZone||\'\'}catch(e){}if(z&&!/^(Europe\\/|Arctic\\/|Atlantic\\/(Canary|Madeira|Azores|Reykjavik|Faroe))/.test(z)){load();return}function show(){var b=document.createElement(\'div\');b.id=\'upv-cb\';b.setAttribute(\'role\',\'region\');b.setAttribute(\'aria-label\',\'Analytics choice\');b.innerHTML=\'<p>May we count your visit with Google Analytics? It uses cookies and helps us see which pages help people. <a href="/privacy/">Privacy</a></p><div class="r"><button class="y" type="button">OK</button><button class="n" type="button">No thanks</button></div>\';function set(v){try{localStorage.setItem(K,v)}catch(e){}b.remove();if(v===\'yes\')load()}b.querySelector(\'.y\').onclick=function(){set(\'yes\')};b.querySelector(\'.n\').onclick=function(){set(\'no\')};document.body.appendChild(b)}if(document.readyState===\'loading\')document.addEventListener(\'DOMContentLoaded\',show);else show()})();</script><!--/UPV-ANALYTICS-->'

def footer(lang="en"):
    u = UI[lang]; n = NAV[lang]
    language_label = {"en":"Languages","es":"Idiomas","pt":"Idiomas","fr":"Langues","de":"Sprachen"}[lang]
    footer_options = "".join(f'<option value="{p}"{" selected" if l == lang else ""}>{nm}</option>' for l, p, nm in LANGS)
    return f"""</main>
<footer class="foot foot-stone"><div class="wrap">
<div class="foot-identity"><a class="foot-brand" href="/">UpVerse Bible</a><a class="foot-live" href="/the-bible-live/" lang="en"><span aria-hidden="true">●</span>The Bible, Live</a></div>
<div class="fcols"><div><strong>Read</strong><a href="/bible/">{n['read']}</a><a href="/audio-bible/">{n['audio']}</a><a href="/verse-of-the-day/">{n['votd']}</a><a href="/prayers/">{n['prayers']}</a><a href="/saved/">Saved verses</a></div>
<div><strong>Explore</strong><a href="/explore-the-bible/">Explore the Bible</a><a href="/verses/">{n['bverses']}</a><a href="/stories/">{n['stories']}</a><a href="/bible-timeline/">Bible timeline</a><a href="/prophecies-about-jesus/">Prophecies about Jesus</a></div>
<div><strong>UpVerse Bible</strong><a href="/about/">About UpVerse Bible</a><a href="/app/">UpVerse Bible app for iPhone</a><a href="/support/">{u['support']}</a><a href="/privacy/">{u['privacy']}</a><a href="/terms/">{u['terms']}</a></div></div>
<div class="foot-language"><label for="foot-language">{language_label}</label><select id="foot-language" onchange="window.location.assign(this.value)">{footer_options}</select></div><noscript><p class="langs">Read UpVerse Bible in: <a href="/" hreflang="en" lang="en">English</a> · <a href="/es/" hreflang="es" lang="es">Español</a> · <a href="/pt/" hreflang="pt" lang="pt">Português</a> · <a href="/fr/" hreflang="fr" lang="fr">Français</a> · <a href="/de/" hreflang="de" lang="de">Deutsch</a></p></noscript>{social_footer(lang)}<p class="copy">© 2026 UpVerse Bible · Scripture: King James Version (public domain in the U.S.) · Audio: AI narration</p></div></footer>
<script>function upvMenu(b){{var p=document.getElementById('mpanel'),o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);p.classList.toggle('open',o);if(o){{var f=p.querySelector('a');f&&f.focus()}}}}document.addEventListener('keydown',function(e){{if(e.key==='Escape'){{var b=document.querySelector('.mbtn[aria-expanded=true]');if(b){{upvMenu(b);b.focus()}}}}}});document.addEventListener('click',function(e){{var b=document.querySelector('.mbtn[aria-expanded=true]');if(b&&!e.target.closest('#mpanel')&&!e.target.closest('.mbtn'))upvMenu(b)}});(function(){{var A=null,cur=null;function fmt(s){{s=Math.max(0,Math.round(s||0));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}}function st(b,on){{b.setAttribute('aria-pressed',on?'true':'false');var l=b.querySelector('.lt');if(l)l.textContent=on?'Pause':'Listen'}}document.addEventListener('click',function(e){{var b=e.target.closest('.lbtn[data-src]');if(!b)return;if(!A){{A=new Audio();A.preload='none';A.addEventListener('timeupdate',function(){{if(cur){{var m=cur.querySelector('.tm');if(m)m.textContent=fmt(A.currentTime)+' / '+fmt(A.duration)}}}});A.addEventListener('ended',function(){{if(cur)st(cur,false)}});A.addEventListener('pause',function(){{if(cur)st(cur,false)}});A.addEventListener('play',function(){{if(cur)st(cur,true)}})}}if(cur===b&&!A.paused){{A.pause();return}}if(cur!==b){{if(cur)st(cur,false);cur=b;A.src=b.dataset.src}}A.play().catch(function(){{st(b,false)}})}});var R=document.documentElement;function gs(){{return parseInt(getComputedStyle(R).getPropertyValue('--fs'))||21}}document.addEventListener('click',function(e){{var b=e.target.closest('.fsc button[data-d]');if(!b)return;var n=Math.max(16,Math.min(34,gs()+(+b.dataset.d)));R.style.setProperty('--fs',n+'px');try{{localStorage.setItem('upv_reader_fs',n)}}catch(x){{}}}})}})();function upvTheme(){{var d=document.documentElement,cur=d.dataset.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'),n=cur==='dark'?'light':'dark';d.dataset.theme=n;try{{localStorage.setItem('theme',n)}}catch(e){{}}}}</script>
{SCROLL_TOP}{ANALYTICS_BLOCK}
</body></html>
"""


PLAY_SVG = '<svg class="pl" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg><svg class="pa" width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>'

def listen_btn(src, label, by=True):
    """Compact listen button (shared player in footer JS); <noscript> keeps a native player."""
    return (f'<button class="lbtn" type="button" data-src="{src}" aria-pressed="false" aria-label="Listen to {H.escape(label)}">'
            f'<span class="pi">{PLAY_SVG}</span><span class="lt">Listen</span><span class="tm"></span>'
            + ('<span class="by">· Michael (AI voice)</span>' if by else '') + f'</button><noscript><audio controls preload="none" src="{src}"></audio></noscript>')

def size_ctl():
    return '<span class="fsc" role="group" aria-label="Text size"><button type="button" data-d="-2" aria-label="Smaller text">A−</button><span class="fl" aria-hidden="true">Text</span><button type="button" data-d="2" aria-label="Larger text">A+</button></span>'