# exec'd from site.py: the English homepage (Scripture first, app second).
# Option 2.1 "Premium Editorial" design (approved by TW, Dec 3 2026). Styles are scoped to .h21 so other pages are unchanged.
p = "/"
ld = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": BASE + "/#organization", "name": "UpVerse Bible", "alternateName": ["UpVerse", "UpVerse Bible App"],
     "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/icon-512.png", "width": 512, "height": 512},
     "email": "upverse.app@gmail.com", "sameAs": [u for _, u in SOCIAL] + [APPSTORE]},
    {"@type": "WebSite", "@id": BASE + "/#website", "name": "UpVerse Bible", "alternateName": ["UpVerse", "upversebible.com"], "url": BASE + "/",
     "publisher": {"@id": BASE + "/#organization"}, "inLanguage": "en",
     "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": BASE + "/search/?q={search_term_string}"}, "query-input": "required name=search_term_string"}},
    {"@type": "MobileApplication", "@id": BASE + "/app/#ios", "name": "UpVerse Bible", "alternateName": ["UpVerse: Daily Bible Verse", "UpVerse Bible App"], "operatingSystem": "iOS", "applicationCategory": "LifestyleApplication",
     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "downloadUrl": APPSTORE, "url": BASE + "/app/", "publisher": {"@id": BASE + "/#organization"}}]})

H21_CSS = """<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600&display=swap" rel="stylesheet">
<style>
.h21{--ivory:#F8F6F0;--paper:#FFFFFF;--ink:#24221F;--mut:#58534B;--burg:#8B2332;--burgd:#721C29;--gold:#A18A5D;--hl:#E6E1D6;--night:#1C1A17;--nink:#F3EEE4;--nmut:#C9C0AF;--nlab:#D9BF8C;color:var(--ink);background:var(--paper);font-size:18.5px}
[data-theme=dark] .h21{--ivory:#1E1C19;--paper:#161513;--ink:#F1ECE3;--mut:#BDB5A7;--burg:#E58A97;--burgd:#F0A3AE;--hl:#34312C}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .h21{--ivory:#1E1C19;--paper:#161513;--ink:#F1ECE3;--mut:#BDB5A7;--burg:#E58A97;--burgd:#F0A3AE;--hl:#34312C}}
.h21 *{min-width:0}.h21 a{color:inherit}.h21 img{display:block;max-width:100%}
.h21 .w{max-width:1200px;margin:0 auto;padding:0 32px}
.h21 h1,.h21 h2,.h21 h3,.h21 .pf{font-family:"Playfair Display",Georgia,serif;font-weight:600;letter-spacing:-.005em;color:var(--ink)}
.h21 .lab{display:block;font:600 14px/1.2 Inter,sans-serif;letter-spacing:.06em;color:var(--burg)}
.h21 .pill{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 20px;border-radius:999px;font:600 16px Inter,sans-serif;text-decoration:none;border:1px solid transparent;cursor:pointer}
.h21 .pill.b{background:#8B2332;color:#fff}.h21 .pill.b:hover{background:#721C29}
.h21 .pill.l{border-color:var(--hl);background:var(--paper);color:var(--ink)}.h21 .pill.l:hover{border-color:var(--ink)}
.h21 .tool{display:inline-flex;align-items:center;gap:7px;min-height:46px;padding:0 15px;border:1px solid var(--hl);border-radius:999px;background:var(--paper);font:600 15.5px Inter,sans-serif;color:var(--ink);text-decoration:none;cursor:pointer}
.h21 .tool svg{color:var(--burg)}.h21 .tool:hover{border-color:var(--ink)}
.h21 .more{display:inline-flex;align-items:center;gap:6px;font:600 16px Inter,sans-serif;color:var(--burg);text-decoration:none;min-height:44px;white-space:nowrap}@media(max-width:420px){.h21 .more{white-space:normal;flex-wrap:wrap}}.h21 .more:hover{text-decoration:underline;text-underline-offset:4px}
.h21 .hero{background:var(--ivory);border-bottom:1px solid var(--hl)}
.h21 .hero .w{display:grid;grid-template-columns:1fr 1.02fr;gap:56px;align-items:start;padding-top:56px;padding-bottom:64px}
.h21 .hero h1{font-size:clamp(40px,4.6vw,60px);line-height:1.06;margin:14px 0 18px;text-wrap:balance}
.h21 .lead{font-size:20px;color:var(--mut);margin:0 0 28px;max-width:30em}
.h21 .sx{display:flex;align-items:center;gap:8px;background:var(--paper);border:1.5px solid #CFC8B9;border-radius:16px;padding:6px 6px 6px 16px;max-width:560px}
.h21 .sx:focus-within{border-color:var(--burg)}.h21 .sx svg{color:var(--mut);flex:none}
.h21 .sx input{flex:1;border:0;outline:0;background:transparent;font:18.5px Inter,sans-serif;color:var(--ink);padding:12px 4px;min-height:44px}
.h21 .sx button{border:0;background:#8B2332;color:#fff;font:600 17px Inter,sans-serif;padding:0 24px;height:52px;border-radius:12px;cursor:pointer}
.h21 .quick{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px;align-items:center;font-size:16px;color:var(--mut)}
.h21 .quick a{text-decoration:none;color:var(--ink);background:var(--paper);border:1px solid var(--hl);border-radius:999px;padding:8px 14px;min-height:40px;display:inline-flex;align-items:center}
.h21 .ct{display:flex;align-items:center;gap:14px;margin-top:28px;max-width:560px;background:var(--paper);border:1px solid var(--hl);border-radius:14px;padding:14px 16px;text-decoration:none}
.h21 .ct[hidden]{display:none}.h21 .ct small{display:block;font:600 14px Inter,sans-serif;color:var(--mut)}.h21 .ct svg{color:var(--burg);flex:none}.h21 .ct .go{margin-left:auto}
.h21 .votd{background:var(--paper);border:1px solid var(--hl);border-radius:22px;overflow:hidden;box-shadow:0 18px 40px -28px rgba(36,34,31,.35);padding:0;margin:0}
.h21 .votd figure{margin:0;position:relative;aspect-ratio:4/3;background:var(--night)}.h21 .votd figure img{width:100%;height:100%;object-fit:cover}
.h21 .votd figcaption{position:absolute;right:12px;bottom:10px;font:500 13px Inter,sans-serif;color:#fff;background:rgba(28,26,23,.6);padding:3px 8px;border-radius:6px}
.h21 .votd .in{padding:26px 32px 30px}
.h21 .vh{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;padding-bottom:14px;border-bottom:1px solid var(--hl)}
.h21 .vh time{font:500 15px Inter,sans-serif;color:var(--mut)}
.h21 .votd blockquote{margin:18px 0 12px;padding:0;border:0;font:500 clamp(24px,2.3vw,30px)/1.36 "Playfair Display",Georgia,serif;color:var(--ink)}
.h21 .votd blockquote .r{color:var(--burg)}
.h21 .vr{display:block;font:600 17px Inter,sans-serif;color:var(--burg);font-style:normal}
.h21 .vbody{font-size:17px;color:var(--mut);margin:12px 0 22px}
.h21 .va{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0}
.h21 .ok{font:500 15px Inter,sans-serif;color:var(--mut);min-height:22px;margin:10px 0 0}
.h21 section.s{padding:72px 0}.h21 .alt{background:var(--ivory);border-top:1px solid var(--hl);border-bottom:1px solid var(--hl)}
.h21 .sh{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:28px}
.h21 .sh h2{font-size:clamp(30px,3vw,40px);line-height:1.12;margin:8px 0 0}
.h21 .st{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.h21 .st a{display:flex;gap:16px;align-items:flex-start;padding:22px;border:1px solid var(--hl);border-radius:16px;text-decoration:none;background:var(--paper);transition:border-color .15s,transform .15s}
.h21 .st a:hover{border-color:var(--gold);transform:translateY(-2px)}
.h21 .st .ico{flex:none;display:grid;place-items:center;width:46px;height:46px;border-radius:12px;background:var(--ivory);color:var(--burg)}
.h21 .st b{display:block;font:600 18.5px Inter,sans-serif}.h21 .st small{display:block;font-size:16px;color:var(--mut)}
.h21 .fs{display:flex;align-items:center;gap:6px;font:600 15px Inter,sans-serif;color:var(--mut)}
.h21 .fs button{width:46px;height:46px;border:1px solid var(--hl);border-radius:10px;background:var(--paper);font:600 16px Inter,sans-serif;color:var(--ink);cursor:pointer}
.h21 .fs button[aria-pressed=true]{border-color:var(--burg);color:var(--burg)}
.h21 .sp{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.h21 .pn{background:var(--paper);border:1px solid var(--hl);border-radius:18px;padding:30px}.h21 .pn h3{font-size:27px;margin:8px 0 14px}
.h21 .ch a{display:flex;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid var(--hl);text-decoration:none;min-height:52px;align-items:center}.h21 .ch a:last-child{border:0}
.h21 .ch b{font-weight:600}.h21 .ch span{color:var(--mut);font-size:16px;text-align:right}.h21 .ch a:hover b{color:var(--burg)}
.h21 .fl{display:flex;flex-wrap:wrap;gap:10px}.h21 .fl a{display:inline-flex;align-items:center;min-height:46px;padding:0 16px;border:1px solid var(--hl);border-radius:999px;font:500 16px Inter,sans-serif;text-decoration:none;background:var(--ivory)}
.h21 .fl a:hover{border-color:var(--burg);color:var(--burg)}
.h21 .lov{margin:22px 0 0;font-size:16px;color:var(--mut);line-height:1.9}.h21 .lov a{color:var(--ink);text-underline-offset:3px;margin-right:10px;display:inline-block}
.h21 .sg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}.h21 .sg .col{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.h21 .story{position:relative;display:block;border-radius:18px;overflow:hidden;background:var(--night);text-decoration:none;color:#fff;aspect-ratio:4/5}
.h21 .story.big{aspect-ratio:auto;min-height:100%}.h21 .story img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .4s}
.h21 .story:hover img{transform:scale(1.03)}
.h21 .story .t{position:absolute;left:0;right:0;bottom:0;padding:56px 20px 18px;background:linear-gradient(180deg,rgba(20,18,15,0) 0%,rgba(20,18,15,.72) 45%,rgba(20,18,15,.92) 100%)}
.h21 .story b{display:block;font:600 22px/1.2 "Playfair Display",Georgia,serif;color:#fff;text-shadow:0 1px 8px rgba(0,0,0,.4)}.h21 .story.big b{font-size:36px}
.h21 .story span{display:inline-block;margin-top:6px;font:600 14px Inter,sans-serif;color:#F1E7D6}.h21 .story p{margin:8px 0 0;font-size:17px;color:#E9E1D2;max-width:30em}
.h21 .cap{font-size:14px;color:var(--mut);margin-top:14px}
.h21 .night{background:var(--night);color:var(--nink)}.h21 .night .lab{color:var(--nlab)}.h21 .night h2,.h21 .night h3{color:var(--nink)}
.h21 .et{display:grid;grid-template-columns:1fr 1.1fr;border:1px solid #33302A;border-radius:24px;overflow:hidden;background:#141210}
.h21 .et .in{padding:52px}.h21 .et p{color:var(--nmut);font-size:18px}
.h21 .et figure{margin:0;position:relative;min-height:420px}.h21 .et figure img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.h21 .et figcaption{position:absolute;right:12px;bottom:10px;font-size:13px;color:#e4dccd;background:rgba(0,0,0,.55);padding:3px 8px;border-radius:6px}
.h21 .eras{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 28px}.h21 .eras span{font-size:14.5px;border:1px solid #4A443A;border-radius:999px;padding:6px 12px;color:#E2D8C5}
.h21 .night .pill.l{background:transparent;color:var(--nink);border-color:#5C554A}.h21 .night .pill.l:hover{border-color:var(--nink)}
.h21 .pr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:44px}
.h21 .pr a{display:block;padding:24px;border:1px solid #33302A;border-radius:16px;text-decoration:none;background:#211E1A;color:var(--nink)}.h21 .pr a:hover{border-color:#6B624F}
.h21 .pr b{display:block;font:600 22px "Playfair Display",Georgia,serif;margin-top:8px}.h21 .pr small{display:block;margin-top:10px;font:500 15.5px Inter,sans-serif;color:var(--nmut)}
.h21 .night .more{color:#E6CC9A}
.h21 .ap{display:grid;grid-template-columns:1fr 1.15fr;gap:48px;align-items:center}
.h21 .ap h2{font-size:clamp(32px,3.4vw,46px);line-height:1.1;margin:10px 0 14px}
.h21 .ft{list-style:none;padding:0;margin:24px 0 30px}.h21 .ft li{display:flex;gap:12px;align-items:flex-start;padding:11px 0;border-bottom:1px solid var(--hl)}.h21 .ft li:last-child{border:0}
.h21 .ft svg{color:var(--burg);flex:none;margin-top:4px}.h21 .ft span{color:var(--mut)}
.h21 .buy{display:flex;align-items:center;gap:16px;flex-wrap:wrap}.h21 .buy small{font-size:15px;color:var(--mut)}
.h21 .ph{display:flex;justify-content:center;gap:18px;padding:12px 0}
.h21 .ph div{width:30%;max-width:220px;border-radius:30px;overflow:hidden;border:6px solid #1A1815;box-shadow:0 30px 60px -30px rgba(36,34,31,.55);background:#000}
.h21 .ph div:nth-child(2){transform:translateY(-22px);width:33%}.h21 .ph img{width:100%;height:auto}
.h21 .phc{text-align:center;font-size:14px;color:var(--mut);margin-top:10px}
.h21 .hnw .card{background:var(--paper)}
.h21 .tc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.h21 .tc a{display:flex;align-items:center;gap:16px;padding:22px 22px;border:1px solid var(--hl);border-radius:16px;background:var(--paper);text-decoration:none;min-height:96px;transition:border-color .15s}
.h21 .tc a:hover{border-color:var(--burg)}.h21 .tc .ico{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:var(--ivory);color:var(--burg)}
.h21 .tc b{display:block;font:600 20px/1.2 "Playfair Display",Georgia,serif}.h21 .tc small{display:block;margin-top:4px;font-size:16px;color:var(--mut)}.h21 .tc .go{margin-left:auto;color:var(--burg)}
.h21 .sh2{margin:52px 0 20px}.h21 .sh2 h3{font-size:clamp(24px,2.2vw,30px);margin:8px 0 0}
.h21 .cc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 28px;border-top:1px solid var(--hl)}
.h21 .cc a{display:flex;flex-direction:column;gap:3px;padding:16px 0;border-bottom:1px solid var(--hl);text-decoration:none;min-height:64px}
.h21 .cc b{font:600 18px Inter,sans-serif}.h21 .cc span{color:var(--mut);font-size:16px}.h21 .cc a:hover b{color:var(--burg)}
.h21 .dl{margin:22px 0 0}
.h21 .sg3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.h21 .sx3{border:1px solid var(--hl);border-radius:18px;padding:28px;background:var(--ivory);display:flex;flex-direction:column;aspect-ratio:4/5}
.h21 .sx3 ul{list-style:none;margin:14px 0 auto;padding:0;columns:1}.h21 .sx3 li a{display:flex;align-items:center;min-height:44px;padding:4px 0;font:500 17px Inter,sans-serif;text-decoration:none;color:var(--ink);border-bottom:1px solid var(--hl)}.h21 .sx3 li a:hover{color:var(--burg)}
.h21 .sx3 .more{margin-top:16px}
@media(max-width:980px){.h21 .tc,.h21 .cc,.h21 .sg3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.h21 .tc,.h21 .cc{grid-template-columns:1fr}.h21 .sg3{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.h21 .sg3 .sx3{grid-column:1/-1}.h21 .sg3 .story:first-child{grid-column:1/-1;aspect-ratio:16/10}.h21 .sg3 .story:first-child b{font-size:22px}.h21 .sg3 .story b{font-size:17px}.h21 .sg3 .story .t{padding:40px 12px 12px}.h21 .sg3 .story span{font-size:13px}.h21 .tc a{min-height:84px;padding:18px}.h21 .sx3{aspect-ratio:auto}.h21 .sh2{margin-top:40px}}
@media(prefers-reduced-motion:reduce){.h21 *{transition:none!important}.h21 .story:hover img{transform:none}}
@media(max-width:860px){.h21{font-size:18px}.h21 .w{padding:0 20px}.h21 .hero .w{grid-template-columns:1fr;gap:32px;padding-top:32px;padding-bottom:40px}
.h21 .lead{font-size:18.5px}.h21 .sx button{padding:0 18px}.h21 .votd .in{padding:22px}.h21 section.s{padding:52px 0}
.h21 .sh{flex-direction:column;align-items:flex-start;gap:6px}.h21 .st,.h21 .sp,.h21 .pr,.h21 .et,.h21 .ap{grid-template-columns:1fr}
.h21 .sg{grid-template-columns:1fr}.h21 .sg .col{grid-template-columns:1fr 1fr;gap:14px}.h21 .story.big{aspect-ratio:4/5}.h21 .story.big b{font-size:28px}
.h21 .story b{font-size:19px}.h21 .story .t{padding:44px 14px 14px}.h21 .et .in{padding:28px}.h21 .et figure{min-height:300px;order:-1}.h21 .ph div{border-width:4px;border-radius:22px}}
html.fs1{font-size:112.5%}html.fs1 .h21{font-size:20.5px}html.fs2{font-size:125%}html.fs2 .h21{font-size:22.5px}
</style>
<script>try{var f=localStorage.getItem('upv_fs');if(f==='1'||f==='2')document.documentElement.classList.add('fs'+f)}catch(e){}</script>
"""

def scale_fonts(css):
    """Let the homepage Text size buttons (A / A+ / A++) enlarge every text size, not only inherited ones.
    Each fixed size becomes calc(size * var(--fz)); big headings (over 24px, or clamp()) use the gentler --fzh.
    html.fs1 / html.fs2 (set by the buttons, saved as upv_fs) define the multipliers."""
    import re as _re
    def big(tok):
        if tok.startswith("clamp("): return True
        return float(tok[:-2]) > 24
    def wrap(tok): return f"calc({tok}*var({'--fzh' if big(tok) else '--fz'},1))"
    size = r"(clamp\([^)]*\)|\d+(?:\.\d+)?px)"
    css = _re.sub(r"font-size:" + size, lambda m: "font-size:" + wrap(m.group(1)), css)
    css = _re.sub(r"(font:(?:\d{3} )?)" + size, lambda m: m.group(1) + wrap(m.group(2)), css)
    css = css.replace("html.fs1{font-size:112.5%}html.fs1 .h21{font-size:calc(20.5px*var(--fz,1))}html.fs2{font-size:125%}html.fs2 .h21{font-size:calc(22.5px*var(--fz,1))}",
                      "html.fs1{font-size:112.5%;--fz:1.15;--fzh:1.08}html.fs2{font-size:125%;--fz:1.3;--fzh:1.16}")
    # the A / A+ / A++ control itself stays the same size, so the buttons don't move or clip their labels
    css = css.replace(".h21 .fs{display:flex;align-items:center;gap:6px;font:600 calc(15px*var(--fz,1))", ".h21 .fs{display:flex;align-items:center;gap:6px;font:600 15px")
    css = _re.sub(r"(\.h21 \.fs button\{[^}]*font:600 )calc\(16px\*var\(--fz,1\)\)", r"\g<1>16px", css)
    assert "--fz:1.15" in css, "text-size rule not found"
    return css
H21_CSS = scale_fonts(H21_CSS)


def i21(name, d):
    return f'<svg width="{22 if d!="arrow" else 18}" height="{22 if d!="arrow" else 18}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I = {"wind": '<path d="M3 8h11a3 3 0 1 0-3-3"/><path d="M3 12h16a3 3 0 1 1-3 3"/><path d="M3 16h8"/>', "dove": '<path d="M5 19C5 11 11 5 19 5c0 8-6 14-14 14z"/><path d="M5 19l8-8"/>', "dawn": '<path d="M3 18h18"/><path d="M6 18a6 6 0 0 1 12 0"/><path d="M12 4v3M4.9 8.9l2.1 2.1M19.1 8.9 17 11"/>', "mount": '<path d="M3 20l6-11 4 6 3-4 5 9z"/><path d="M8 11.5l1 1.5 1.5-1"/>', "drop": '<path d="M12 3c3 4.5 6 7.6 6 11a6 6 0 0 1-12 0c0-3.4 3-6.5 6-11z"/>', "heal": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M12 10v5M9.5 12.5h5"/>', 
 "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
 "head": '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "heart": '<path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8" r="1.5"/>',
 "time": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
 "play": '<path d="M7 4.5v15l12-7.5z"/>',
 "save": '<path d="M6 3h12v18l-6-4-6 4z"/>',
 "share": '<path d="M12 3v13"/><path d="m7 8 5-5 5 5"/><path d="M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/>',
 "check": '<path d="m5 12 4 4 10-10"/>',
}
def ic(k, sz=22): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'
ARR = ic("arrow", 18)
AIL = "UpVerse original art · AI-assisted"

def img21(name, sizes, alt, w, h, cls="", lazy=True, s="100vw"):
    srcset = ", ".join(f"/img/home/{name}-{z}.webp {z}w" for z in sizes)
    return (f'<img src="/img/home/{name}-{sizes[-1]}.webp" srcset="{srcset}" sizes="{s}" alt="{alt}" width="{w}" height="{h}"'
            + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"') + (f' class="{cls}"' if cls else "") + '>')

import datetime as _dt
_vd = _dt.date(2026, 12, 3) + _dt.timedelta(days=(ti - day_index(_dt.date(2026, 12, 3))) % 365)
# Verse of the Day (same ids/classes VOTD_JS updates: #votd .vt .vr .vdev .vchap .vbody)
dv = DAILY[ti]; vref = dv["ref"]; vdev = DEVO.get(vref, {"b": "", "p": ""}); vp = parse_ref(vref)
vchap = f"/bible/{bslug(vp[0])}/{vp[1]}/#v{vp[2][0]}"; vdurl = f"/devotional/{slugify(vref)}/"
votd21 = (f'<article class="votd" id="votd" data-i="{ti}" aria-labelledby="votd-h"><figure>'
          + img21("votd-jesus", [640, 960], "Portrait of Jesus Christ with long dark wavy hair and a full beard, looking directly at the viewer in golden evening light", 960, 720, lazy=False, s="(max-width:860px) 100vw, 560px")
          + '</figure><div class="in"><div class="vh"><span class="lab" id="votd-h">Verse of the Day</span>'
          f'<time id="vdate" datetime="{_vd.isoformat()}">{_vd.strftime("%A, %B")} {_vd.day}</time></div>'
          f'<blockquote><span class="vt">{seg_html(dv["segs"])}</span><cite class="vr">{html.escape(vref)} (KJV)</cite></blockquote>'
          f'<p class="vbody">{html.escape(vdev["b"].split(chr(10)+chr(10))[0])}</p>'
          f'<div class="va"><a class="pill b vdev" href="{vdurl}">Read today’s devotional</a><a class="tool vchap" href="{vchap}">{ic("play",16)} Listen</a>'
          f'<button class="tool" type="button" id="vsave">{ic("save",17)} Save</button><button class="tool" type="button" id="vshare">{ic("share",17)} Share</button></div>'
          '<p class="ok" id="vok" role="status" aria-live="polite"></p></div></article>')

s = head("UpVerse Bible: Read and Listen to the Bible Online Free",
         "Read and listen to the King James Bible free online. Explore daily verses, prayers, Bible stories, and reading plans.",
         p, lang="en", alternates=LANGALT, image=f"{BASE}/img/home/upverse-website-share.jpg",
         extra='<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="UpVerse Bible: Your free online King James Bible. Read the Bible, listen to the KJV, or find the verse of the day."><meta name="twitter:image:alt" content="UpVerse Bible: Your free online King James Bible. Read the Bible, listen to the KJV, or find the verse of the day.">\n' + f'<script type="application/ld+json">{ld}</script>\n'
         '<link rel="preload" as="image" href="/img/home/votd-jesus-640.webp" imagesrcset="/img/home/votd-jesus-640.webp 640w, /img/home/votd-jesus-960.webp 960w" imagesizes="(max-width:860px) 100vw, 560px">\n'
         + H21_CSS +
         '<script>(function(){var h=location.hash;if(h==="#support"||h==="#privacy"||h==="#terms")location.replace("/"+h.slice(1)+"/")})();</script>\n') + header("en", "/", active="home")

s += f"""<div class="h21">
<div class="hero"><div class="w"><div>
<span class="lab">The King James Bible</span>
<h1>The whole story of God, told beautifully.</h1>
<p class="lead">Read and listen to all 66 books, pray, and find the right verse for whatever today brings.</p>
<form class="sx" role="search" action="/search/" method="get"><label class="sr" for="hq">Search the Bible</label>{ic("search")}<input id="hq" name="q" type="search" placeholder="Search a verse, book or feeling"><button type="submit">Search</button></form>
<div class="quick">Popular: <a href="/bible/john/3/#v16">John 3:16</a><a href="/bible/psalms/23/">Psalm 23</a><a href="/verses/bible-verses-about-peace/">Peace</a><a href="/verses/bible-verses-about-anxiety/">Anxiety</a></div>
<a class="ct" id="cont" href="/bible/" hidden>{ic("book")}<span><small>Continue reading</small><strong id="contr"></strong></span><span class="go">{ARR}</span></a><div data-continue-listening hidden></div><!--UPV-RESUME--><script src="/assets/resume.js?v=1" defer></script>
</div>
{votd21}
</div></div>
<section class="s"><div class="w"><div class="sh"><div><span class="lab">Start here</span><h2>Everything you need, in one place</h2></div>
<div class="fs" role="group" aria-label="Text size">Text size <button type="button" data-f="0" aria-label="Normal text">A</button><button type="button" data-f="1" aria-label="Larger text">A+</button><button type="button" data-f="2" aria-label="Largest text">A++</button></div></div>
<div class="st">
<a href="/bible/"><span class="ico">{ic("book")}</span><span><b>Read the Bible</b><small>All 66 books, King James</small></span></a>
<a href="/audio-bible/"><span class="ico">{ic("head")}</span><span><b>Listen to the Bible</b><small>Every chapter read aloud</small></span></a>
<a href="/devotional/"><span class="ico">{ic("sun")}</span><span><b>Daily devotionals</b><small>A short reflection and prayer</small></span></a>
<a href="/prayers/"><span class="ico">{ic("heart")}</span><span><b>Prayers</b><small>Prayers for every need</small></span></a>
<a href="/verses/"><span class="ico">{ic("tag")}</span><span><b>Bible verses by topic</b><small>Peace, hope, strength and more</small></span></a>
<a href="/bible-timeline/"><span class="ico">{ic("time")}</span><span><b>Bible timeline</b><small>From Creation to Christ</small></span></a>
</div></div></section>
<section class="s alt" id="discover"><div class="w"><div class="sh"><div><span class="lab">Find a verse</span><h2>What’s on your heart?</h2></div>
<a class="more" href="/verses/">Explore all topics {ARR}</a></div><div class="tc">"""
HEART = [("bible-verses-about-anxiety", "wind", "Anxiety and worry", "When worry won’t let go"),
         ("bible-verses-about-peace", "dove", "Peace", "Rest for a restless heart"),
         ("bible-verses-about-hope", "dawn", "Hope", "For today and for the future"),
         ("bible-verses-about-strength", "mount", "Strength", "When you feel weak"),
         ("bible-verses-about-grief", "drop", "Grief and loss", "Comfort in sorrow"),
         ("bible-verses-about-healing", "heal", "Healing", "For body, mind and spirit")]
s += "".join(f'<a href="/verses/{sl}/"><span class="ico">{ic(k, 26)}</span><span><b>{t}</b><small>{d}</small></span><span class="go">{ARR}</span></a>' for sl, k, t, d in HEART)
s += (f'</div><div class="sh sh2"><div><span class="lab">Well-loved chapters</span><h3>Start with a chapter</h3></div><a class="more" href="/bible/">All 66 books {ARR}</a></div><div class="cc">'
      + "".join(f'<a href="/bible/{bslug(b)}/{c}/"><b>{bname(b)} {c}</b><span>{t}</span></a>' for b, c, t in POP_CH[:6])
      + f'</div><p class="dl"><a class="more" href="/verses/">Popular verses, like John 3:16 and Psalm 23 {ARR}</a></p></div></section>')

ART = {"noahs-ark", "moses-and-the-red-sea", "david-and-goliath", "the-fiery-furnace", "jonah-and-the-whale", "adam-and-eve"}
order = ["noahs-ark", "moses-and-the-red-sea", "david-and-goliath", "the-fiery-furnace", "jonah-and-the-whale"]
sbyslug = {st[0]: st for st in STORIES}
big = sbyslug[order[0]]; rest = [sbyslug[k] for k in order[1:]]
def scard(st, big_=False):
    w, h = (900, 1125) if big_ else (480, 600)
    return (f'<a class="story{" big" if big_ else ""}" href="/stories/{st[0]}/">' + img21("story-" + st[0] + "-v2", [480, 900], "", 960, 1200, s="(max-width:600px) 100vw, (max-width:860px) 50vw, 380px")
            + f'<span class="t"><b>{html.escape(st[1])}</b><span>{html.escape(st[2])}</span></span></a>')
others = [x for x in STORIES if x[0] not in order]
# UpVerse Stories launch block (Dec 23, 2026): trailer + App Store button, above the Bible stories section
HOME_STORIES_APP = '<!--HOME-STORIES-APP--><section class="s night"><div class="w"><style>.hsa{display:grid;grid-template-columns:1.15fr minmax(0,300px);gap:44px;align-items:center}.hsa video{width:100%;height:auto;aspect-ratio:9/16;border-radius:22px;background:#0b1020;display:block}.hsa .acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}@media(max-width:860px){.hsa{grid-template-columns:1fr;gap:26px}.hsa .v{max-width:300px;margin:0 auto}}</style><div class="hsa"><div><span class="lab">New · UpVerse Stories</span><h2 style="font-size:calc(clamp(32px,3.4vw,44px)*var(--fzh,1));margin:10px 0 14px">Read it. Hear it. Now watch it.</h2><p>Short animated Bible stories from Genesis, narrated straight from Scripture, are now in the UpVerse app. Watch the trailer, then start watching free.</p><div class="acts"><a class="pill b" href="https://apps.apple.com/us/app/upverse-daily-bible-verse/id6839408539">Get UpVerse on the App Store</a><a class="pill l" href="/upverse-stories/">About UpVerse Stories</a></div></div><div class="v"><video controls playsinline preload="none" poster="/upverse-stories/poster.jpg" width="720" height="1280"><source src="/upverse-stories/upverse-stories-trailer.mp4" type="video/mp4"></video></div></div></div></section><!--/HOME-STORIES-APP-->'
s += HOME_STORIES_APP
s += ('<section class="s"><div class="w"><div class="sh"><div><span class="lab">Bible stories</span><h2>The great stories, told with the verses</h2></div>'
      f'<a class="more" href="/stories/">All Bible stories {ARR}</a></div><div class="sg3">' + "".join(scard(sbyslug[k]) for k in order)
      + '<div class="sx3"><span class="lab">More stories</span><ul>' + "".join(f'<li><a href="/stories/{x[0]}/">{html.escape(x[1])}</a></li>' for x in others)
      + '</ul></div></div></div></section>')

s += (f'<section class="s night"><div class="w"><div class="et"><div class="in"><span class="lab">The Story of Eternity</span>'
      '<h2 style="font-size:calc(clamp(32px,3.4vw,44px)*var(--fzh,1));margin:10px 0 14px">From Creation to the empty tomb</h2>'
      '<p>147 events across 12 eras, each with its Scripture, its place in history and what archaeology has found.</p>'
      '<div class="eras"><span>Creation</span><span>Patriarchs</span><span>Exodus</span><span>Judges</span><span>Kings</span><span>Prophets</span><span>Exile</span><span>Life of Jesus</span><span>The Church</span></div>'
      f'<a class="pill l" href="/story-of-eternity/">Begin the journey {ARR}</a></div><figure>' + img21("eternity-gold", [700, 1100, 1600], "The newly created Earth in the darkness of space, with angels gathered in the clouds of heaven above it, painted in oil", 1100, 616, s="(max-width:860px) 100vw, 620px")
      + '</figure></div><div class="pr">'
      + "".join(f'<a href="/prophecies-about-jesus/"><span class="lab">Prophecy fulfilled</span><b>{t}</b><small>{a} → {c}</small></a>' for t, a, c in [("Born in Bethlehem", "Micah 5:2", "Matthew 2:1"), ("Wounded for our transgressions", "Isaiah 53:5", "1 Peter 2:24"), ("Not left in the grave", "Psalm 16:10", "Acts 2:31")])
      + f'</div><p style="margin:26px 0 0"><a class="more" href="/prophecies-about-jesus/">All prophecies about Jesus {ARR}</a></p></div></section>')

s += '<div class="hnw">' + home_news_block(NEWS_ARTS) + '</div>'

FEATS = [("Verse widgets", "for your Home and Lock Screen"), ("A new verse every day,", "with Jesus’ words in red"), ("The full King James Bible,", "with bookmarks and audio"),
         ("Prayer Wall and guided prayers", "like the Lord’s Prayer"), ("Reading plans and memory verses,", "with daily streaks"), ("Ask the Bible:", "find verses for what you’re going through"), ("Free.", "No ads. No subscriptions.")]
s += ('<section class="s alt" id="app"><div class="w ap"><div><span class="lab">The UpVerse app for iPhone</span><h2>Your daily walk with Jesus, in your pocket.</h2>'
      '<p class="lead">Everything on this site, plus a verse waiting on your Home Screen every morning.</p><ul class="ft">'
      + "".join(f'<li>{ic("check",20)}<div><b>{a}</b> <span>{b}</span></div></li>' for a, b in FEATS)
      + f'</ul><div class="buy"><a class="pill b" href="{APP}">{UI["en"]["store"]}</a><small>Free on iPhone</small></div></div>'
      '<div><div class="ph"><div>' + img21("app-widgets", [440], "UpVerse verse widgets on an iPhone Home Screen", 440, 947, s="200px")
      + '</div><div>' + img21("app-ask", [440], "Ask the Bible screen in the UpVerse app, with verses for anxiety, grief and temptation", 440, 947, s="220px")
      + '</div><div>' + img21("app-books", [440], "Books screen in the UpVerse app with reading plans and Revelation chapter 1", 440, 947, s="200px")
      + '</div></div><p class="phc">Real screenshots from the current UpVerse app</p></div></div></section></div>')

s += f"""<script>(function(){{try{{var L=JSON.parse(localStorage.getItem('upv_last')||'null');if(L&&L.u){{document.getElementById('contr').textContent=L.r;var c=document.getElementById('cont');c.href=L.u;c.hidden=false}}}}catch(e){{}}
var t=document.getElementById('vdate');if(t){{var d=new Date();t.textContent=d.toLocaleDateString('en-US',{{weekday:'long',month:'long',day:'numeric'}});t.setAttribute('datetime',d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'))}}
var ok=document.getElementById('vok');function say(m){{ok.textContent=m;setTimeout(function(){{ok.textContent=''}},4000)}}
function cur(){{var b=document.getElementById('votd');return{{t:b.querySelector('.vt').textContent.trim(),r:b.querySelector('.vr').textContent.replace(/ \\(KJV\\)$/,''),u:b.querySelector('.vchap').getAttribute('href')}}}}
document.getElementById('vsave').addEventListener('click',function(){{var v=cur(),L=[];try{{L=JSON.parse(localStorage.getItem('upv_saved')||'[]')}}catch(e){{}}L=L.filter(function(x){{return x.r!==v.r}});L.unshift(v);try{{localStorage.setItem('upv_saved',JSON.stringify(L.slice(0,500)));say('Saved. Find it in Saved verses.')}}catch(e){{say('Could not save on this device.')}}}});
document.getElementById('vshare').addEventListener('click',function(){{var v=cur(),txt='“'+v.t+'” '+v.r+' (KJV)',url=location.origin+'/verse-of-the-day/';if(navigator.share){{navigator.share({{title:'Verse of the Day',text:txt,url:url}}).catch(function(){{}})}}else if(navigator.clipboard){{navigator.clipboard.writeText(txt+' '+url).then(function(){{say('Verse copied.')}},function(){{say('Could not copy.')}})}}}});
var fb=document.querySelectorAll('.fs button'),h=document.documentElement;function setf(f){{h.classList.remove('fs1','fs2');if(f!=='0')h.classList.add('fs'+f);fb.forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.f===f)}});try{{localStorage.setItem('upv_fs',f)}}catch(e){{}}}}
var f0='0';try{{var saved=localStorage.getItem('upv_fs');if(saved==='1'||saved==='2')f0=saved}}catch(e){{}}fb.forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.f===f0);b.addEventListener('click',function(){{setf(b.dataset.f)}})}});
}})();</script>
{VOTD_JS}"""
s += footer("en")
write(p, s)
