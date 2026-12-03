# Gallery + credits rendering for licensed images (exec'd early in site.py).
exec(open(f"{SB}/arch_images.py").read())
IMG_BY_SUBJ = {}
for _i in IMAGES:
    if _i["status"] == "approved": IMG_BY_SUBJ.setdefault(_i["subject"], []).append(_i)

GAL_CSS = """<style>.gal{display:grid;gap:14px;margin:20px 0}.gal.two{grid-template-columns:1fr 1fr}.gal figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.gal button{display:block;width:100%;padding:0;border:0;background:#111;cursor:zoom-in}.gal img{display:block;width:100%;height:auto;max-height:520px;object-fit:contain}
.gal figcaption{padding:10px 14px;font-size:16px;line-height:1.45}.gal .cr{display:block;font-size:13.5px;color:var(--muted);margin-top:4px}.gal .cr a{color:var(--muted)}
.tag-photo{display:inline-block;font:700 11.5px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:3px}
.tag-art{display:inline-block;font:700 11.5px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:#7A4FA0;padding:3px 8px;border-radius:5px;margin-bottom:4px}
dialog.lb{max-width:96vw;max-height:94vh;padding:0;border:0;border-radius:12px;background:#111}dialog.lb::backdrop{background:rgba(0,0,0,.85)}
dialog.lb img{display:block;max-width:96vw;max-height:80vh;width:auto;height:auto;margin:auto}dialog.lb p{color:#eee;font-size:15px;margin:0;padding:10px 14px}dialog.lb a{color:#fff}
dialog.lb .x{position:absolute;top:8px;right:8px;min-width:48px;min-height:48px;border-radius:24px;border:0;background:rgba(0,0,0,.6);color:#fff;font-size:26px;cursor:pointer}
@media(max-width:700px){.gal.two{grid-template-columns:1fr}}</style>"""
GAL_JS = """<dialog class="lb" id="lb" aria-label="Full-size image"><button class="x" type="button" aria-label="Close" onclick="document.getElementById('lb').close()">×</button><img id="lbi" alt=""><p id="lbc"></p></dialog>
<script>function upvLB(b){var f=b.closest('figure'),d=document.getElementById('lb'),i=document.getElementById('lbi');i.src=b.dataset.full;i.alt=b.querySelector('img').alt;document.getElementById('lbc').innerHTML=f.querySelector('figcaption').innerHTML;d.showModal()}
document.getElementById('lb').addEventListener('click',function(e){if(e.target===this)this.close()});</script>"""

def _srcs(i, ext=""):
    ws = [w for w in (500, 960, 1280) if w < i["width"]] or [i["width"]]
    return ", ".join((i["thumb"].format(w=w) + ext if w < i["width"] else i["file_url"]) + f" {w}w" for w in ws), ws

def credit_html(i):
    lic = f'<a href="{i["license_url"]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] != "Public domain" else "public domain"
    return f' <span class="cr">Photo: {html.escape(i["creator"])}, {lic}, via <a href="{i["source_url"]}" rel="noopener" target="_blank">Wikimedia Commons</a></span>'

def figure(i, eager=False, sizes="(max-width:760px) 100vw, 760px"):
    webp, ws = _srcs(i, ".webp"); jpg, _ = _srcs(i)
    fallback = i["thumb"].format(w=ws[-1]) if ws[-1] < i["width"] else i["file_url"]
    full = i["thumb"].format(w=1280) if i["width"] > 1280 else i["file_url"]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    tag = '<span class="tag-art">Artistic reconstruction — not an archaeological photograph</span>' if i["kind"] == "reconstruction" else '<span class="tag-photo">Photograph</span>'
    return (f'<figure><button type="button" data-full="{full}" onclick="upvLB(this)" aria-label="View larger: {html.escape(i["title"])}">'
            f'<picture><source type="image/webp" srcset="{webp}" sizes="{sizes}"><img src="{fallback}" srcset="{jpg}" sizes="{sizes}" width="{i["width"]}" height="{i["height"]}" alt="{html.escape(i["alt"])}" {load} decoding="async"></picture></button>'
            f'<figcaption>{tag}<br>{html.escape(i["caption"])}{credit_html(i)}</figcaption></figure>')

def gallery(subj, eager=False):
    imgs = IMG_BY_SUBJ.get(subj, [])
    if not imgs: return ""
    if len(imgs) == 1: return f'<div class="gal">{figure(imgs[0], eager)}</div>'
    return f'<div class="gal">{figure(imgs[0], eager)}</div><div class="gal two">' + "".join(figure(x, sizes="(max-width:700px) 100vw, 380px") for x in imgs[1:]) + '</div>'

def og_image(subj):
    imgs = IMG_BY_SUBJ.get(subj, [])
    return imgs[0]["thumb"].format(w=1280) if imgs and imgs[0]["width"] > 1280 else (imgs[0]["file_url"] if imgs else None)
