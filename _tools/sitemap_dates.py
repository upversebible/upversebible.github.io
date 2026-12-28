# Honest sitemap <lastmod> dates. Shared by the full site build (_sitebuild/site.py) and the news publisher.
# A page's lastmod changes only when its main content changes (the text inside <main>, ignoring the shared
# header, footer, app box and scripts), so a site-wide template tweak does not mark every page as new.
# Hashes live in _news/page_hashes.json (folders starting with "_" are not published).
import os, re, json, hashlib, datetime
import xml.etree.ElementTree as _sitemap_et
from xml.sax.saxutils import escape as _xml_escape

_SM = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
_VIDEO = "http://www.google.com/schemas/sitemap-video/1.1"

def _previous_sitemap(path, base):
    """Keep the video publisher's metadata attached to the canonical URL, independent of order."""
    dates, videos = {}, {}
    if not os.path.exists(path):
        return dates, videos
    _sitemap_et.register_namespace("video", _VIDEO)
    for row in _sitemap_et.parse(path).getroot().findall(_SM + "url"):
        loc = row.findtext(_SM + "loc") or ""
        if not loc.startswith(base + "/"):
            continue
        key = loc[len(base):]
        stamp = row.findtext(_SM + "lastmod")
        if stamp:
            dates[key] = stamp
        for node in row.findall("{" + _VIDEO + "}video"):
            node.tail = None
            value = _sitemap_et.tostring(node, encoding="unicode")
            videos[key] = videos.get(key, "") + value.replace(f' xmlns:video="{_VIDEO}"', "", 1)
    return dates, videos

def _main_hash(path):
    try: t = open(path, encoding="utf-8").read()
    except FileNotFoundError: return None
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S)
    body = m.group(1) if m else t
    body = re.sub(r'<section class="sec"><div class="wrap"><div class="dark">.*?</section>', "", body, flags=re.S)  # app box
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", body, flags=re.S)
    return hashlib.sha1(re.sub(r"\s+", " ", body).encode()).hexdigest()

def write_sitemap(site, base, urls, today=None, *, refresh=None, include_video_pages=False):
    """Supply all URL paths. Optional refresh limits the pages rehashed by a targeted content build."""
    today = today or datetime.date.today().isoformat()
    hp = os.path.join(site, "_news", "page_hashes.json")
    store = json.load(open(hp)) if os.path.exists(hp) else {}
    sm_p = os.path.join(site, "sitemap.xml")
    old, videos = _previous_sitemap(sm_p, base)
    pages = dict.fromkeys(urls)
    if include_video_pages:
        # The trailer publisher runs separately from the main page generator.
        for u in videos:
            if os.path.isfile(os.path.join(site, u.lstrip("/"), "index.html")):
                pages.setdefault(u)
    if refresh is not None:
        refresh = set(refresh)
        if refresh - pages.keys():
            raise ValueError("Page to refresh missing from sitemap")
    changed, lines = 0, []
    for u in pages:
        loc = _xml_escape(base + u)
        extra = videos.get(u, "")
        if refresh is not None and u not in refresh and u in old:
            lines.append(f"  <url><loc>{loc}</loc><lastmod>{old[u]}</lastmod>{extra}</url>\n")
            continue
        h = _main_hash(os.path.join(site, u.lstrip("/"), "index.html"))
        if h is None and refresh is not None:
            raise FileNotFoundError(u)
        prev = store.get(u)
        if prev and prev.get("hash") == h:
            lm = prev.get("lastmod") or old.get(u) or today
        else:
            lm = today if prev or u not in old else old[u]   # first run: keep the existing date as the baseline
            if prev: changed += 1
        store[u] = {"hash": h, "lastmod": lm}
        lines.append(f"  <url><loc>{loc}</loc><lastmod>{lm}</lastmod>{extra}</url>\n")
    ns = f' xmlns:video="{_VIDEO}"' if videos.keys() & pages.keys() else ""
    open(sm_p, "w", encoding="utf-8").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset{ns} xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(lines) + "</urlset>\n")
    os.makedirs(os.path.dirname(hp), exist_ok=True)
    json.dump(store, open(hp, "w"), indent=0, sort_keys=True)
    return changed

def sitemap_urls(site, base):
    sm_p = os.path.join(site, "sitemap.xml")
    if not os.path.exists(sm_p):
        return []
    return [node.text[len(base):] for node in _sitemap_et.parse(sm_p).iter(_SM + "loc")
            if node.text and node.text.startswith(base + "/")]
