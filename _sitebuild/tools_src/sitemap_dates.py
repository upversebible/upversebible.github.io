# Honest sitemap <lastmod> dates. Shared by the full site build (_sitebuild/site.py) and the news publisher.
# A page's lastmod changes only when its main content changes (the text inside <main>, ignoring the shared
# header, footer, app box and scripts), so a site-wide template tweak does not mark every page as new.
# Hashes live in _news/page_hashes.json (folders starting with "_" are not published).
import os, re, json, hashlib, datetime

def _main_hash(path):
    try: t = open(path, encoding="utf-8").read()
    except FileNotFoundError: return None
    m = re.search(r"<main[^>]*>(.*)</main>", t, re.S)
    body = m.group(1) if m else t
    body = re.sub(r'<section class="sec"><div class="wrap"><div class="dark">.*?</section>', "", body, flags=re.S)  # app box
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", body, flags=re.S)
    return hashlib.sha1(re.sub(r"\s+", " ", body).encode()).hexdigest()

def write_sitemap(site, base, urls, today=None):
    """urls: every URL path that belongs in the sitemap (e.g. '/bible/john/3/'). Returns number of changed pages."""
    today = today or datetime.date.today().isoformat()
    hp = os.path.join(site, "_news", "page_hashes.json")
    store = json.load(open(hp)) if os.path.exists(hp) else {}
    sm_p = os.path.join(site, "sitemap.xml")
    old = dict(re.findall(r"<loc>" + re.escape(base) + r"([^<]*)</loc><lastmod>([^<]*)</lastmod>", open(sm_p).read())) if os.path.exists(sm_p) else {}
    changed, lines = 0, []
    for u in dict.fromkeys(urls):
        h = _main_hash(os.path.join(site, u.lstrip("/"), "index.html"))
        prev = store.get(u)
        if prev and prev.get("hash") == h:
            lm = prev.get("lastmod") or old.get(u) or today
        else:
            lm = today if prev or u not in old else old[u]   # first run: keep the existing date as the baseline
            if prev: changed += 1
        store[u] = {"hash": h, "lastmod": lm}
        lines.append(f"  <url><loc>{base}{u}</loc><lastmod>{lm}</lastmod></url>\n")
    open(sm_p, "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(lines) + "</urlset>\n")
    os.makedirs(os.path.dirname(hp), exist_ok=True)
    json.dump(store, open(hp, "w"), sort_keys=True, separators=(",", ":"))
    return changed

def sitemap_urls(site, base):
    sm_p = os.path.join(site, "sitemap.xml")
    return re.findall(r"<loc>" + re.escape(base) + r"([^<]*)</loc>", open(sm_p).read()) if os.path.exists(sm_p) else []
