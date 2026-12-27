#!/usr/bin/env python3
"""SEO audit of the built site (TW, Dec 13 2026). Free, offline, no API keys: run it on dist/ after a build.

Checks distilled from two MIT-licensed open-source projects TW pointed us to:
  - Claude SEO (github.com/AgriciDaniel/claude-seo): technical, indexability, schema, sitemap, AI-crawler access, llms.txt
  - SEO Skills (github.com/Illyism/seo-skills): on-page (title -> H1 -> lead), internal linking, title length, "unslop" writing
Full rules and the why behind each check: _ai/playbooks/SEO_CHECKS.md. Claude (cloud) and Bionic (TW's PC) both run this.

Usage:  python3 tools/build.py && python3 tools/seo_audit.py [--dist dist] [--out _ai/data/SEO_AUDIT.md]
Exit code is 0 even with findings; the report is the output. Use --strict to exit 1 on any FAIL (for CI).
"""
import argparse, collections, html, json, os, posixpath, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse

AI_SEARCH_BOTS = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Claude-SearchBot", "Claude-User", "Applebot"]
# unslop-seo (Illyism/seo-skills): words that read as machine-written. Kept short on purpose; see the playbook.
SLOP_WORDS = ["delve", "pivotal", "tapestry", "testament", "underscore", "foster", "garner", "interplay", "intricate",
              "vibrant", "showcase", "seamless", "groundbreaking", "game-changing", "cutting-edge", "utilize", "leverage",
              "in order to", "it's worth noting", "in today's", "let's dive", "unfold", "shocking turn", "chilling"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self._in = None; self.h1 = []; self.h2 = []; self.meta = {}; self.canonical = None
        self.links = []; self.imgs_no_alt = 0; self.ld = []; self._buf = []; self.main_text = []; self._depth_main = 0
        self.in_nav = 0

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ("title", "h1", "h2", "script") and (tag != "script" or a.get("type") == "application/ld+json"):
            self._in = tag; self._buf = []
        if tag == "meta" and a.get("name"):
            self.meta[a["name"].lower()] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag in ("nav", "header", "footer"):
            self.in_nav += 1
        if tag == "a" and a.get("href"):
            self.links.append((a["href"], self.in_nav > 0))
        if tag == "img" and a.get("alt") is None:
            self.imgs_no_alt += 1
        if tag == "main":
            self._depth_main += 1

    def handle_endtag(self, tag):
        if tag in ("nav", "header", "footer") and self.in_nav:
            self.in_nav -= 1
        if tag == "main" and self._depth_main:
            self._depth_main -= 1
        if self._in == tag:
            txt = "".join(self._buf).strip()
            if tag == "title": self.title = txt
            elif tag == "h1": self.h1.append(txt)
            elif tag == "h2": self.h2.append(txt)
            elif tag == "script": self.ld.append(txt)
            self._in = None

    def handle_data(self, d):
        if self._in: self._buf.append(d)
        if self._depth_main and self._in != "script": self.main_text.append(d)


def load_pages(dist):
    pages = {}
    for root, _, files in os.walk(dist):
        if "index.html" in files:
            if "/." in root or "/_" in root.replace(dist, "", 1): continue   # skip .git, _ai, _tools etc. (UpVerse builds in place)
            path = os.path.relpath(root, dist).replace(os.sep, "/")
            path = "" if path == "." else path
            raw = open(os.path.join(root, "index.html"), encoding="utf-8").read()
            p = Page(); p.feed(raw); p.size = len(raw.encode()); p.raw = raw
            pages[path] = p
    return pages


def robots_allows(robots, bot):
    """Very small robots.txt reader: is `/` allowed for this bot? (groups, Disallow: / only)."""
    groups, cur, agents = {}, None, []
    for line in robots.splitlines():
        line = line.split("#")[0].strip()
        if not line or ":" not in line: continue
        k, v = [x.strip() for x in line.split(":", 1)]
        if k.lower() == "user-agent":
            if cur is not None: agents, cur = [], None
            agents.append(v.lower())
        elif k.lower() in ("allow", "disallow"):
            cur = cur or []
            for ag in agents: groups.setdefault(ag, []).append((k.lower(), v))
    rules = groups.get(bot.lower(), groups.get("*", []))
    return not any(k == "disallow" and v == "/" for k, v in rules)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default="dist"); ap.add_argument("--out", default="_ai/data/SEO_AUDIT.md")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--base", help="site URL, e.g. https://upversebible.com (default: content/site.json)")
    ap.add_argument("--name", help="brand suffix used in titles (default: content/site.json)")
    a = ap.parse_args()
    site = json.load(open("content/site.json", encoding="utf-8")) if os.path.exists("content/site.json") else {}
    if a.base: site["base_url"] = a.base
    if a.name: site["name"] = a.name
    base = (site.get("base_url") or "").rstrip("/")
    pages = load_pages(a.dist)
    sitemap = open(os.path.join(a.dist, "sitemap.xml"), encoding="utf-8").read() if os.path.exists(os.path.join(a.dist, "sitemap.xml")) else ""
    in_sitemap = {u.replace(base, "").strip("/") for u in re.findall(r"<loc>([^<]+)</loc>", sitemap)}
    robots = open(os.path.join(a.dist, "robots.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(a.dist, "robots.txt")) else ""
    F = collections.defaultdict(list)   # severity -> findings
    def add(sev, check, msg): F[sev].append((check, msg))

    # --- Site-wide: crawler access, llms.txt, sitemap coverage (Claude SEO: seo-technical, seo-geo, seo-sitemap)
    for bot in AI_SEARCH_BOTS:
        if not robots_allows(robots, bot):
            add("FAIL", "AI crawler access", f"robots.txt blocks {bot}; it decides citations in its search product")
    if not os.path.exists(os.path.join(a.dist, "llms.txt")):
        add("INFO", "llms.txt", "no /llms.txt (optional; no proven ranking effect, cheap to add)")
    titles = collections.defaultdict(list); descs = collections.defaultdict(list)
    inbound = collections.Counter(); inbound_ctx = collections.Counter()
    indexable = set()
    for path, p in pages.items():
        robots_meta = p.meta.get("robots", "")
        noindex = "noindex" in robots_meta
        if not noindex and path not in ("404",): indexable.add(path)
        for href, nav in p.links:
            u = urlparse(href)
            if u.scheme in ("http", "https") and not href.startswith(base): continue
            if href.startswith(("mailto:", "tel:", "#", "javascript:")): continue
            tgt = posixpath.normpath(posixpath.join("/" + path, u.path if not href.startswith(base) else urlparse(href).path)).strip("/")
            tgt = "" if tgt == "." else tgt
            if tgt != path:
                inbound[tgt] += 1
                if not nav: inbound_ctx[tgt] += 1
    for path, p in sorted(pages.items()):
        if path not in indexable:
            if path in in_sitemap: add("FAIL", "Sitemap", f"/{path}/ is noindex but listed in sitemap.xml")
            continue
        url = f"/{path}/" if path else "/"
        t = html.unescape(p.title); titles[t].append(url)
        d = p.meta.get("description", ""); descs[d].append(url)
        core = re.sub(r"\s*\|\s*[^|]{2,25}$", "", t)   # drop the brand suffix (" | Americas BodyCam", " | UpVerse Bible")
        if not t: add("FAIL", "Title", f"{url} has no <title>")
        # The brand suffix may be cut by Google (it shows the site name separately); what matters is the part before it.
        elif len(core) > 66: add("WARN", "Title length", f"{url} title (before the brand) is {len(core)} chars; Google cuts it. Keep the query in the first ~55: {core[:75]}")
        elif len(core) < 25 and path.startswith("case/"): add("WARN", "Title length", f"{url} title is only {len(core)} chars: {core}")
        if len(p.h1) != 1: add("FAIL", "H1", f"{url} has {len(p.h1)} <h1> (want exactly 1)")
        if not d: add("FAIL", "Meta description", f"{url} has no meta description")
        elif len(d) > 160: add("WARN", "Meta description", f"{url} description is {len(d)} chars (>160 gets cut)")
        want = f"{base}{url}"
        if p.canonical and p.canonical.rstrip("/") != want.rstrip("/"):
            add("FAIL", "Canonical", f"{url} canonical points to {p.canonical}")
        elif not p.canonical: add("WARN", "Canonical", f"{url} has no canonical tag")
        if path not in in_sitemap: add("WARN", "Sitemap", f"{url} is indexable but missing from sitemap.xml")
        if len(url) > 100: add("WARN", "URL length", f"{url} is {len(url)} chars (>100)")
        if p.size > 2_000_000: add("FAIL", "HTML size", f"{url} HTML is {p.size//1024} KB (Googlebot reads the first 2 MB)")
        if p.imgs_no_alt: add("WARN", "Image alt", f"{url} has {p.imgs_no_alt} <img> without alt")
        for blob in p.ld:
            try: json.loads(blob)
            except Exception: add("FAIL", "Structured data", f"{url} has a JSON-LD block that doesn't parse")
        # Case pages: on-page + writing checks (SEO Skills: on-page, unslop-seo, internal-linking)
        if path.startswith("case/"):
            body = re.sub(r"\s+", " ", " ".join(p.main_text)).strip()
            words = len(body.split())
            if words < 300: add("WARN", "Thin content", f"{url} main text is {words} words (<300)")
            low = body.lower()
            hits = [w for w in SLOP_WORDS if re.search(r"\b" + re.escape(w) + r"\b", low)]
            if hits: add("WARN", "Writing (unslop)", f"{url} uses {', '.join(hits)}")
            dashes = body.count("\u2014")
            if dashes > 3: add("WARN", "Writing (unslop)", f"{url} has {dashes} em dashes in the body (house rule: periods/commas instead; fix when the newsroom next touches it)")
            if inbound_ctx[path] < 2: add("WARN", "Internal links", f"{url} has {inbound_ctx[path]} contextual inbound links (want 2+ from other cases/hubs, not just nav)")
    for t, urls in titles.items():
        if t and len(urls) > 1: add("FAIL", "Duplicate titles", f"{len(urls)} pages share the title '{t[:60]}': {', '.join(urls[:4])}")
    for d, urls in descs.items():
        if d and len(urls) > 1: add("WARN", "Duplicate descriptions", f"{len(urls)} pages share a description: {', '.join(urls[:4])}")
    orphans = [p for p in indexable if p and inbound[p] == 0]
    for p in orphans: add("FAIL", "Orphan page", f"/{p}/ has no internal links pointing to it")

    # --- Report
    n_fail, n_warn = len(F["FAIL"]), len(F["WARN"])
    score = max(0, 100 - 5 * n_fail - round(0.5 * n_warn))
    lines = [f"# SEO audit: {base or a.dist}", "",
             f"Pages checked: {len(pages)} ({len(indexable)} indexable). FAIL {n_fail} · WARN {n_warn} · INFO {len(F['INFO'])}. Score {score}/100 (rough; trend matters more than the number).",
             "", "Rules and sources: `_ai/playbooks/SEO_CHECKS.md`. Fix FAILs first; WARNs by impact (case pages with search impressions first).", ""]
    for sev in ("FAIL", "WARN", "INFO"):
        if not F[sev]: continue
        lines.append(f"## {sev}")
        by = collections.defaultdict(list)
        for c, m in F[sev]: by[c].append(m)
        for c, ms in sorted(by.items(), key=lambda x: -len(x[1])):
            lines.append(f"### {c} ({len(ms)})")
            lines += [f"- {m}" for m in ms[:25]] + ([f"- ...and {len(ms) - 25} more"] if len(ms) > 25 else []) + [""]
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"SEO audit: FAIL {n_fail}, WARN {n_warn}, score {score}/100 -> {a.out}")
    return 1 if (a.strict and n_fail) else 0


if __name__ == "__main__":
    sys.exit(main())
