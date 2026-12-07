#!/usr/bin/env python3
"""Add the Berean Standard Bible wording under every KJV quotation on the English site (TW, Dec 7 2026:
BSB is the default edition, and the KJV stays; BSB is added next to it, not swapped in).
For each <blockquote class="kjv"> whose reference links to /bible/<book>/<c>/#v<n>, a <p class="bsbq"> with the same
verses in the BSB (red letters kept) and a link to /bsb/<book>/<c>/ is inserted right after the quote (after the
<figure> when the quote is a figure). Idempotent (skips quotes already followed by .bsbq). Re-run after site builds.
  python3 -I _tools/add_bsb_quotes.py
"""
import os, re, json, html, subprocess
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(SITE, "the-bible-live", "bsb")
D = json.load(open(os.path.join(SRC, "data.json")))
def slugify(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
SLUG = {({65: "revelation-of-john", 21: "song-of-solomon"}.get(b) or slugify(n)): b for b, n in enumerate(D["n"])}
BOOK = {}
def book(b):
    if b not in BOOK: BOOK[b] = json.load(open(os.path.join(SRC, "b", f"{b}.json")))
    return BOOK[b]

CSS = ('<style id="bsbq-css">.bsbq{margin:10px 0 18px;padding:10px 14px;border-left:3px solid #c9a227;background:rgba(201,162,39,.08);'
       'border-radius:8px;font:400 17px/1.65 Literata,Georgia,serif;color:var(--text)}.bsbq .bsbl{font:700 12px Inter,system-ui,sans-serif;'
       'letter-spacing:.08em;color:#8a6d12;margin-right:6px}.bsbq .r{color:var(--accentText)}.bsbq a.bsbr{font:600 14px Inter,system-ui,sans-serif;'
       'margin-left:6px;white-space:nowrap}[data-theme=dark] .bsbq .bsbl{color:#e2b857}</style>')

BQ = re.compile(r'<blockquote class="kjv">(.*?)</blockquote>', re.S)
LINK = re.compile(r'href="/bible/([a-z0-9-]+)/(\d+)/(?:#v(\d+))?"')

def bsb_html(b, c, vs):
    J = book(b); V = J["v"][c - 1]; R = J.get("r") or {}; parts = []
    for v in vs:
        if v < 1 or v > len(V) or not V[v - 1]: continue
        red = R.get(f"{c}:{v}"); ws = V[v - 1].split(" ")
        t = " ".join(f'<span class="r">{html.escape(w)}</span>' if (red == 1 or (isinstance(red, str) and k < len(red) and red[k] == "1")) else html.escape(w)
                     for k, w in enumerate(ws))
        parts.append((f"<sup>{v}</sup> " if len(vs) > 1 else "") + t)
    return " ".join(parts).replace('</span> <span class="r">', ' ')

def patch(s):
    out, pos, n = [], 0, 0
    for m in BQ.finditer(s):
        if m.start() < pos: continue
        inner = m.group(1)
        end = m.end()
        tail = s[end:end + 600]
        lk = LINK.search(inner)
        if not lk:
            fc = re.match(r'\s*<figcaption class="ref"><a [^>]*?href="/bible/([a-z0-9-]+)/(\d+)/(?:#v(\d+))?"', tail)
            if fc:
                lk = fc
                fe = s.find("</figure>", end)
                if fe < 0: continue
                end = fe + len("</figure>")
            else:  # topic cards: <article class="vcard"><div class="vh"><h2><a href="/bible/...">…</a></h2>…<div class="scripture"><blockquote>
                head_ = s[max(0, m.start() - 500):m.start()]
                k = head_.rfind('<article class="vcard"')
                if k < 0: continue
                prev = list(LINK.finditer(head_[k:]))
                if not prev: continue
                lk = prev[0]
        if s[end:end + 40].lstrip().startswith('<p class="bsbq"'): continue
        slug, c = lk.group(1), int(lk.group(2))
        if slug not in SLUG: continue
        b = SLUG[slug]
        if c < 1 or c > D["c"][b]: continue
        vs = [int(x) for x in re.findall(r"<sup>(\d+)</sup>", inner)] or ([int(lk.group(3))] if lk.group(3) else [])
        if not vs: continue
        body = bsb_html(b, c, vs)
        if not body: continue
        anchor = f"/bsb/{slug}/{c}/#v{vs[0]}"
        out.append(s[pos:end]); pos = end; n += 1
        out.append(f'<p class="bsbq"><span class="bsbl">BSB</span>{body}<a class="bsbr" href="{anchor}">Berean Standard Bible →</a></p>')
    out.append(s[pos:])
    s2 = "".join(out)
    if n and 'id="bsbq-css"' not in s2:
        s2 = s2.replace("</head>", CSS + "</head>", 1)
    return s2, n

if __name__ == "__main__":
    os.chdir(SITE)
    files = [f for f in subprocess.check_output(["git", "ls-files", "*.html"]).decode().split()
             if not f.startswith(("_", "bsb/", "bible/", "es/", "pt/", "fr/", "de/", "bsb-hays-preview/"))]
    tf = tq = 0
    for f in files:
        s = open(f).read()
        if '<blockquote class="kjv">' not in s: continue
        s2, n = patch(s)
        if n: open(f, "w").write(s2); tf += 1; tq += n
    print(f"{tq} quotes in {tf} pages")
