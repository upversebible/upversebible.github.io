"""BSB page titles (TW, Dec 8 2026: "change to BSB titles").
Verse pages:   "John 3:16 KJV: For God So Loved the World" -> "John 3:16 BSB: <short BSB phrase>" (title, og/twitter, headline, h1)
               and the meta description quotes the BSB text instead of the KJV.
Elsewhere:     "(KJV)" -> "(BSB)" in titles/headlines (devotionals, stories, Christmas, I AM, ...).
Kept as KJV:   the KJV reader (/bible/), the Lord's Prayer page (TW's choice), and pages whose quote stayed KJV
               (verses the BSB leaves out). Run after bsb_default.py, from the repo root."""
import glob, html, re, sys
sys.argv = sys.argv[:1]
exec(open('_sitebuild/bsb_default.py', encoding='utf-8').read().split("if __name__")[0])

KEEP = ('prayers/the-lords-prayer/', 'devotional/matthew-18-11/', 'bible-timeline/philip-and-the-ethiopian/',
        'bible-prophecies/numbered-with-transgressors/')
SMALL = {'a', 'an', 'and', 'as', 'at', 'but', 'by', 'for', 'in', 'nor', 'of', 'on', 'or', 'so', 'the', 'to', 'up', 'yet'}

def phrase(text, max_words=7):
    t = re.sub(r'^[“"‘\'(\s]+', '', text)
    t = re.split(r'[,;:.!?—–)”"]', t)[0].strip()
    words = t.split()
    if len(words) > max_words:
        words = words[:max_words]
    if len(words) < 2:
        return None
    out = []
    for k, w in enumerate(words):
        lw = w.lower()
        out.append(w if (w[:1].isupper() and k) else (lw if (lw in SMALL and k) else w[:1].upper() + w[1:]))
    return ' '.join(out)

def bsb_plain(i, c, a):
    try:
        return book(i)['v'][c - 1][a - 1]
    except IndexError:
        return ''

def verse_page(s):
    m = re.search(r'<title>([^<]+?) KJV: ([^<]+?)( \(Meaning\))? \| UpVerse Bible</title>', s)
    if not m:
        return s, False
    ref, old = m.group(1), m.group(2)
    r = parse_ref(ref)
    if not r:
        return s, False
    i, c, a, e = r
    text = bsb_plain(i, c, a)
    new = phrase(text) or old
    esc_old, esc_new = old, html.escape(new, quote=False)
    s = s.replace(f'{ref} KJV: {esc_old}', f'{ref} BSB: {esc_new}')
    s = s.replace(f'>{ref}: {esc_old}</h1>', f'>{ref}: {esc_new}</h1>')
    snippet = text if len(text) <= 70 else text[:68].rsplit(' ', 1)[0] + '…'
    s = re.sub(r'(<meta name="description" content="What does [^"]+? mean\? )The KJV text &quot;[^"]*?&quot;',
               lambda mm: mm.group(1) + 'The BSB text &quot;' + html.escape(snippet, quote=False) + '&quot;', s, count=1)
    s = re.sub(r'(<meta property="og:description" content="What does [^"]+? mean\? )The KJV text &quot;[^"]*?&quot;',
               lambda mm: mm.group(1) + 'The BSB text &quot;' + html.escape(snippet, quote=False) + '&quot;', s, count=1)
    return s, True

def generic(s):
    t = re.sub(r'(<title>[^<]*?)\(KJV\)', r'\1(BSB)', s)
    t = re.sub(r'(<title>[^<]*?) KJV\)', r'\1 BSB)', t)
    t = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content="[^"]*?)\(KJV\)', r'\1(BSB)', t)
    t = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content="[^"]*?) KJV\)', r'\1 BSB)', t)
    t = re.sub(r'("headline": *"[^"]*?)\(KJV\)', r'\1(BSB)', t)
    return t, t != s

if __name__ == '__main__':
    n_v = n_g = 0
    for p in glob.glob('**/index.html', recursive=True):
        if p.startswith(('bible/', 'bsb/', 'es/', 'fr/', 'de/', 'pt/', '_')) or any(p.startswith(k) for k in KEEP):
            continue
        s = open(p, encoding='utf-8').read()
        if MARK not in s:                     # only pages whose quotes were switched to BSB
            continue
        t, a = verse_page(s)
        t, b = generic(t)
        if t != s:
            open(p, 'w', encoding='utf-8').write(t)
            n_v += a; n_g += b and not a
    print(n_v, 'verse pages retitled,', n_g, 'other pages (KJV)->(BSB)')
