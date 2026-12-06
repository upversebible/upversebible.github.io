#!/usr/bin/env python3
"""Completes Article / NewsArticle structured data on every published page, without inventing anything:
  publisher  -> the site's Organization (@id https://upversebible.com/#organization, defined on the homepage)
  author     -> the UpVerse Bible editorial team (Organization) when missing
  image      -> the page's own og:image when missing
  datePublished -> only for pages first seen on or after 2026-12-04 (_news/page_dates.json); older pages get none,
                   because the repo history does not show when they were really first published
  dateModified  -> the page's sitemap <lastmod> (changes only when main content changes)
Fields that already exist are never changed. Run after a full build or the news publisher:
  python3 -I _tools/ld_enrich.py
"""
import os, re, json, glob, datetime
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://upversebible.com"
ORG = {"@id": f"{BASE}/#organization"}
AUTHOR = {"@type": "Organization", "name": "UpVerse Bible Editorial Team", "url": f"{BASE}/about/"}
TYPES = {"Article", "NewsArticle", "BlogPosting"}

def run(paths=None):
    """paths: optional site paths ("/verses/x/") to enrich only those pages; default = every page."""
    today = datetime.date.today().isoformat()
    dp = os.path.join(SITE, "_news", "page_dates.json")
    first = json.load(open(dp)) if os.path.exists(dp) else {}
    sm = open(os.path.join(SITE, "sitemap.xml")).read()
    lastmod = dict(re.findall(r"<loc>" + re.escape(BASE) + r"([^<]*)</loc><lastmod>([^<]*)</lastmod>", sm))
    changed = 0
    files = ([os.path.join(SITE, p.strip("/"), "index.html") for p in paths] if paths is not None
             else glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True))
    for f in files:
        if not os.path.exists(f): raise FileNotFoundError(f"ld_enrich: {f} does not exist")
        rel = "/" + os.path.relpath(os.path.dirname(f), SITE).replace(os.sep, "/") + "/"
        rel = "/" if rel in ("/./", "//") else rel
        if rel.startswith("/_"): continue
        t = open(f, encoding="utf-8").read()
        if '"Article"' not in t and '"NewsArticle"' not in t and '"BlogPosting"' not in t: continue
        first.setdefault(rel, today)
        og = re.search(r'<meta property="og:image" content="([^"]+)"', t)
        def fix(m):
            raw = m.group(2)
            try: data = json.loads(raw.replace("\\u003c", "<"))
            except Exception: return m.group(0)
            nodes = data.get("@graph", [data]) if isinstance(data, dict) else []
            touched = False
            for n in nodes:
                if isinstance(n, dict) and n.get("@type") in TYPES:
                    for k, v in (("publisher", ORG), ("author", AUTHOR), ("datePublished", first[rel] if first[rel] >= "2026-12-04" else None),
                                 ("dateModified", lastmod.get(rel, first[rel])), ("image", [og.group(1)] if og else None)):
                        if v is not None and k not in n: n[k] = v; touched = True
                    if "mainEntityOfPage" not in n: n["mainEntityOfPage"] = BASE + rel; touched = True
            if not touched: return m.group(0)
            return m.group(1) + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + m.group(3)
        t2 = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', fix, t, flags=re.S)
        if t2 != t: open(f, "w", encoding="utf-8").write(t2); changed += 1
    json.dump(first, open(dp, "w"), sort_keys=True, separators=(",", ":"))
    print("pages with completed Article data:", changed)

if __name__ == "__main__": run()
