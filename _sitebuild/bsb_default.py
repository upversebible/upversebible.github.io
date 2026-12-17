"""BSB as the default everywhere (TW, Dec 8 2026).

Pages that quoted the KJV first (with a small BSB box underneath) now lead with the Berean Standard Bible:
  * the main quote is the BSB (Jesus' words in red, from the read-along red-letter map);
  * the KJV moves into the small secondary box ("KJV ... King James Version ->");
  * "Listen" plays Barry Hays reading that exact verse range: a slice of his BSB chapter recording
    (start/end from the verified read-along timings), instead of Michael's per-verse KJV file;
  * the shared listen-button player understands data-start / data-end, so the slice starts and stops cleanly.
The KJV reader (/bible/...) and the KJV chapter audio stay exactly as they are.
Idempotent (pages carry <!--UPV-BSB-DEFAULT-->). Run from the repo root:  python3 _sitebuild/bsb_default.py [paths...]
"""
import glob, html, json, os, re, sys

MARK = '<!--UPV-BSB-DEFAULT-->'
AUDIO = 'https://raw.githubusercontent.com/upversebible/upverse-audio/main/bsb-hays-v1/b{b}_c{c}.m4a'
DATA = 'the-bible-live/bsb'

NAMES = json.load(open(f'{DATA}/data.json'))['n']
ALIAS = {'Revelation of John': 'Revelation', 'Psalm': 'Psalms', 'Song of Solomon': 'Song of Songs', 'Canticles': 'Song of Songs'}
BOOKS = {}
def book(i):
    if i not in BOOKS:
        BOOKS[i] = json.load(open(f'{DATA}/b/{i}.json'))
    return BOOKS[i]
SLUG = {}   # slug -> 0-based book index, from the BSB reader pages
for d in glob.glob('bsb/*/1/index.html'):
    m = re.search(r'data-b="(\d+)"', open(d, encoding='utf-8').read())
    if m:
        SLUG[d.split('/')[1]] = int(m.group(1))
NAME_IDX = {n: i for i, n in enumerate(NAMES)}
SLUG_OF = {i: s for s, i in SLUG.items()}

REF_RE = re.compile(r'^\s*((?:[1-3] )?[A-Z][A-Za-z ]+?) (\d+)(?::(\d+)(?:[-–](\d+))?)?\s*$')
def parse_ref(text):
    m = REF_RE.match(html.unescape(text))
    if not m:
        return None
    name = ALIAS.get(m.group(1).strip(), m.group(1).strip())
    if name not in NAME_IDX:
        return None
    i, c = NAME_IDX[name], int(m.group(2))
    if m.group(3) is None:                  # whole chapter ("Psalm 23")
        try:
            return i, c, 1, len(book(i)['v'][c - 1])
        except IndexError:
            return None
    s = int(m.group(3))
    e = int(m.group(4) or s)
    return i, c, s, e

def verse_html(i, c, v):
    """One BSB verse as HTML, with Jesus' words wrapped in <span class="r"> from the red-letter map."""
    b = book(i)
    try:
        text = b['v'][c - 1][v - 1]
    except IndexError:
        return None
    if not text:
        return ''
    words = text.split(' ')
    mask = (b.get('r') or {}).get(f'{c}:{v}')
    if mask == 1 or mask is True:          # whole verse is Jesus speaking
        return f'<span class="r">{html.escape(text)}</span>'
    if not isinstance(mask, str) or len(mask) != len(words) or '1' not in mask:
        return html.escape(text)
    out, run, red = [], [], None
    for w, bit in zip(words, mask):
        r = bit == '1'
        if red is None or r == red:
            run.append(w)
        else:
            out.append((red, run)); run = [w]
        red = r
    out.append((red, run))
    return ' '.join(f'<span class="r">{html.escape(" ".join(ws))}</span>' if r else html.escape(' '.join(ws)) for r, ws in out)

def bsb_quote(i, c, s, e):
    parts = []
    for v in range(s, e + 1):
        h = verse_html(i, c, v)
        if h is None:
            return None
        if h:
            parts.append(f'<sup>{v}</sup><span>{h}</span>')
    return ' '.join(parts) if parts else None

def times(i, c, s, e):
    t = book(i)['t'][c - 1]
    start = t[s - 1] if s - 1 < len(t) else None
    end = None
    for k in range(e, len(t)):              # first later verse that has a start time
        if t[k] is not None:
            end = t[k]; break
    return start, end

def hays(i, c):
    return AUDIO.format(b=i, c=c)   # Hays files are numbered from 0 (John 3 = b42_c3)

def frag(start, end):
    if start is None:
        return ''
    return f'#t={start:.2f}' + (f',{max(start + 0.5, end - 0.12):.2f}' if end else '')

# -------- shared listen-button player: plays data-start..data-end slices, shows slice time --------
OLD_PLAYER = ("(function(){var A=null,cur=null;function fmt(s){s=Math.max(0,Math.round(s||0));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}"
              "function st(b,on){b.setAttribute('aria-pressed',on?'true':'false');var l=b.querySelector('.lt');if(l)l.textContent=on?'Pause':'Listen'}"
              "document.addEventListener('click',function(e){var b=e.target.closest('.lbtn[data-src]');if(!b)return;if(!A){A=new Audio();A.preload='none';"
              "A.addEventListener('timeupdate',function(){if(cur){var m=cur.querySelector('.tm');if(m)m.textContent=fmt(A.currentTime)+' / '+fmt(A.duration)}});"
              "A.addEventListener('ended',function(){if(cur)st(cur,false)});A.addEventListener('pause',function(){if(cur)st(cur,false)});"
              "A.addEventListener('play',function(){if(cur)st(cur,true)})}if(cur===b&&!A.paused){A.pause();return}"
              "if(cur!==b){if(cur)st(cur,false);cur=b;A.src=b.dataset.src}A.play().catch(function(){st(b,false)})});")
NEW_PLAYER = ("(function(){var A=null,cur=null,S=0,E=0;function fmt(s){s=Math.max(0,Math.round(s||0));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}"
              "function st(b,on){b.setAttribute('aria-pressed',on?'true':'false');var l=b.querySelector('.lt');if(l)l.textContent=on?'Pause':'Listen'}"
              "document.addEventListener('click',function(e){var b=e.target.closest('.lbtn[data-src]');if(!b)return;if(!A){A=new Audio();A.preload='none';"
              "A.addEventListener('timeupdate',function(){if(!cur)return;var t=A.currentTime;if(E&&t>=E){A.pause();A.currentTime=S;t=E}"
              "var m=cur.querySelector('.tm');if(m&&(E||A.duration))m.textContent=fmt(t-S)+' / '+fmt((E||A.duration)-S)});"
              "A.addEventListener('ended',function(){if(cur)st(cur,false)});A.addEventListener('pause',function(){if(cur)st(cur,false)});"
              "A.addEventListener('play',function(){if(cur)st(cur,true)})}if(cur===b&&!A.paused){A.pause();return}"
              "if(cur!==b){if(cur)st(cur,false);cur=b;S=parseFloat(b.dataset.start||0);E=parseFloat(b.dataset.end||0);A.src=b.dataset.src.split('#')[0];"
              "if(S){A.preload='auto';A.addEventListener('loadedmetadata',function f(){A.removeEventListener('loadedmetadata',f);if(A.currentTime<S)A.currentTime=S})}}"
              "else if(E&&A.currentTime>=E-0.3)A.currentTime=S;A.play().catch(function(){st(b,false)})});"
              # built-in <audio data-start data-end> players (timeline, people, stories): keep them inside the verse slice
              "document.addEventListener('play',function(e){var a=e.target;if(!a.dataset||!a.dataset.start)return;var s=+a.dataset.start,x=+a.dataset.end||0;"
              "if(a.currentTime<s-0.5||(x&&a.currentTime>=x-0.3))a.currentTime=s;if(!a._upv){a._upv=1;a.addEventListener('timeupdate',function(){var x2=+a.dataset.end||0;"
              "if(x2&&a.currentTime>=x2){a.pause();a.currentTime=+a.dataset.start}})}},true);")

FIG_RE = re.compile(
    r'<figure class="scripture(?P<fcls>[^"]*)"(?P<fattr>[^>]*)><blockquote class="kjv">(?P<kjv>.*?)</blockquote>'
    r'<figcaption class="ref"><a href="/bible/(?P<slug>[a-z0-9-]+)/(?P<ch>\d+)/#v(?P<v>\d+)">(?P<ref>[^<]+)</a>'
    r'<span class="kv">King James Version</span></figcaption></figure>'
    r'(?P<box><p class="bsbq">.*?</p>)?', re.S)
LONE_RE = re.compile(  # Life of Jesus pages: a KJV blockquote right before "Listen to <ref>"
    r'<blockquote class="kjv">(?P<kjv>(?:(?!</blockquote>).)*)</blockquote>(?P<pl><div class="player"><strong>Listen to (?P<ref>[^<]+)</strong>)', re.S)
PLAYER_RE = re.compile(
    r'<div class="player"><strong>Listen to (?P<ref>[^<]+)</strong><div class="muted">Read aloud by Michael \(AI voice\)</div>'
    r'<audio controls preload="none" src="[^"]*"')
LBTN_RE = re.compile(r'<button class="lbtn" type="button" data-src="/audio/[^"]*"(?P<mid> aria-pressed="false" aria-label="Listen to (?P<ref>[^"]+)")>(?P<body>(?:(?!</button>).)*)</button>(?:<noscript><audio controls preload="none" src="[^"]*"></audio></noscript>)?', re.S)
CITE_RE = re.compile(  # Christmas-style: the reference sits in a <cite> inside the KJV quote
    r'<blockquote class="kjv">(?P<kjv>(?:(?!</blockquote>).)*?)<cite><a href="/bible/(?P<slug>[a-z0-9-]+)/(?P<ch>\d+)/#v(?P<v>\d+)">(?P<ref>[^<]+?) \(KJV\)</a></cite></blockquote>'
    r'(?P<box><p class="bsbq">(?:(?!</p>).)*</p>)?', re.S)

def kjv_box(kjv_inner, slug, ch, v):
    kjv_inner = re.sub(r'</sup>(?! )', '</sup> ', kjv_inner)
    return (f'<p class="bsbq kjvq"><span class="bsbl">KJV</span>{kjv_inner}'
            f'<a class="bsbr" href="/bible/{slug}/{ch}/#v{v}">King James Version →</a></p>')

def convert(s, stats):
    def fig(m):
        r = parse_ref(m.group('ref'))
        if not r:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        q = bsb_quote(i, c, a, e)
        if not q:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        slug = SLUG_OF.get(i, m.group('slug'))
        stats['quotes'] += 1
        return (f'<figure class="scripture{m.group("fcls")}"{m.group("fattr")}><blockquote class="kjv bsb">{q}</blockquote>'
                f'<figcaption class="ref"><a href="/bsb/{slug}/{c}/#v{a}">{m.group("ref")}</a><span class="kv">Berean Standard Bible</span></figcaption></figure>'
                + kjv_box(m.group('kjv'), m.group('slug'), m.group('ch'), m.group('v')))
    s = FIG_RE.sub(fig, s)

    def lone(m):
        r = parse_ref(m.group('ref'))
        if not r:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        q = bsb_quote(i, c, a, e)
        if not q:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        slug = SLUG_OF[i]
        stats['quotes'] += 1
        return (f'<blockquote class="kjv bsb">{q}</blockquote>'
                f'<p class="ref" style="margin:6px 0 0"><a href="/bsb/{slug}/{c}/#v{a}">{html.escape(m.group("ref"))}</a> · Berean Standard Bible</p>'
                + kjv_box(m.group('kjv'), slug, c, a) + m.group('pl'))
    s = LONE_RE.sub(lone, s)

    def cite(m):
        r = parse_ref(m.group('ref'))
        if not r:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        q = bsb_quote(i, c, a, e)
        if not q:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        stats['quotes'] += 1
        return (f'<blockquote class="kjv bsb">{q}<cite><a href="/bsb/{SLUG_OF[i]}/{c}/#v{a}">{m.group("ref")} (BSB)</a></cite></blockquote>'
                + kjv_box(m.group('kjv'), m.group('slug'), m.group('ch'), m.group('v')))
    s = CITE_RE.sub(cite, s)

    # Archaeology pages: quote followed by a row of reference links (first link = the quoted verse)
    def arch(m):
        r = parse_ref(m.group('ref'))
        q = r and bsb_quote(*r)
        if not q:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        stats['quotes'] += 1
        links = re.sub(r'href="/bible/', 'href="/bsb/', m.group('links'))
        return (f'<blockquote class="kjv bsb">{q}</blockquote>' + kjv_box(m.group('kjv'), m.group('slug'), m.group('ch'), m.group('v'))
                + f'<p class="links">{links}</p>')
    s = re.sub(r'<blockquote class="kjv">(?P<kjv>(?:(?!</blockquote>).)*)</blockquote><p class="links">(?P<links><a href="/bible/(?P<slug>[a-z0-9-]+)/(?P<ch>\d+)/#v(?P<v>\d+)">(?P<ref>[^<]+)</a>(?:(?!</p>).)*)</p>',
               arch, s, flags=re.S)

    # "I AM" sayings: label "N of 7 · John 6:35", quote, then Michael's clip in an <audio>
    def iam(m):
        r = parse_ref(m.group('ref'))
        q = r and bsb_quote(*r)
        if not q:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        st, en = times(i, c, a, e)
        stats['quotes'] += 1; stats['audio'] += 1
        de = f' data-end="{en:.2f}"' if en else ''
        return (m.group('head') + f'<blockquote class="kjv bsb">{q}</blockquote>'
                + kjv_box(m.group('kjv'), SLUG_OF[i], c, a).replace('/bsb/', '/bible/')
                + f'<audio controls preload="none" data-start="{st:.2f}"{de} src="{hays(i, c)}{frag(st, en)}" style="width:100%" aria-label="Listen to {m.group("ref")}, read by Barry Hays"></audio>')
    s = re.sub(r'(?P<head><span class="lbl">[^<]*· (?P<ref>[^<]+)</span><h2[^>]*>[^<]*</h2>)<blockquote class="kjv">(?P<kjv>(?:(?!</blockquote>).)*)</blockquote>'
               r'<audio controls preload="none" src="/audio/[^"]*" style="width:100%"></audio>', iam, s, flags=re.S)

    # Topic pages ("Bible verses about ..."): heading link + "Read in context" + quote + BSB box, per verse
    def topic(m):
        r = parse_ref(m.group('ref'))
        if not r:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        q = bsb_quote(i, c, a, e)
        if not q:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        slug = SLUG_OF[i]
        u = f'/bsb/{slug}/{c}/#v{a}'
        stats['quotes'] += 1
        return (f'<h2><a href="{u}">{m.group("ref")}</a></h2><a class="ctx" href="{u}">Read in context →</a></div>'
                f'<div class="scripture"><blockquote class="kjv bsb">{q}</blockquote>'
                + kjv_box(m.group('kjv'), m.group('slug'), m.group('ch'), m.group('v')) + '</div>')
    s = re.sub(r'<h2><a href="/bible/(?P<slug>[a-z0-9-]+)/(?P<ch>\d+)/#v(?P<v>\d+)">(?P<ref>[^<]+)</a></h2><a class="ctx" href="/bible/[^"]+">Read in context →</a></div>'
               r'<div class="scripture"><blockquote class="kjv">(?P<kjv>(?:(?!</blockquote>).)*)</blockquote>(?:<p class="bsbq">(?:(?!</p>).)*</p>)?</div>', topic, s, flags=re.S)

    # Christmas-style passage readers: <blockquote class="kjv xtext" data-passage="B_C_S_E"> + .xplay button
    def passage(m):
        i, c, a, e = map(int, m.group('p').split('_'))
        pre = re.search(r'id="([a-z0-9-]+)-\d+"', m.group('body'))
        pre = pre.group(1) if pre else f'p{i}-{c}'
        t = book(i)['t'][c - 1]
        spans = []
        for v in range(a, e + 1):
            h = verse_html(i, c, v)
            if h is None or t[v - 1] is None:
                stats['skipped'].append(f'passage {m.group("p")}'); return m.group(0)
            if h:
                spans.append(f'<span class="cv" id="{pre}-{v}" data-t="{t[v - 1]:.2f}"><sup>{v}</sup>{h}</span>')
        stats['quotes'] += 1
        return f'<blockquote class="kjv bsb xtext" data-passage="{m.group("p")}">' + ' '.join(spans) + '</blockquote>'
    s = re.sub(r'<blockquote class="kjv xtext" data-passage="(?P<p>\d+_\d+_\d+_\d+)">(?P<body>(?:(?!</blockquote>).)*)</blockquote>', passage, s, flags=re.S)

    def xplay(m):
        ref = m.group('ref'); r = parse_ref(ref)
        if not r:
            stats['skipped'].append(ref); return m.group(0)
        i, c, a, e = r
        st, en = times(i, c, a, e)
        stats['audio'] += 1
        de = f' data-end="{en:.2f}"' if en else ''
        return f'<button class="lbtn xplay" type="button" data-psrc="{hays(i, c)}" data-start="{st:.2f}"{de} data-for="{m.group("for")}"{m.group("rest")}'
    s = re.sub(r'<button class="lbtn xplay" type="button" data-psrc="[^"]*kjv3b[^"]*" data-start="[^"]*" data-end="[^"]*" data-for="(?P<for>[^"]+)"(?P<rest> aria-pressed="false" aria-label="Listen to (?P<ref>[^"]+)")',
               xplay, s)
    s = re.sub(r'(· [1-3]?\s?[A-Z][a-z]+ \d+:\d+(?:-\d+)?), Michael \(AI voice\)', r'\1, Barry Hays', s)
    s = re.sub(r'(<p class="eyebrow">[^<]*?) · King James Version</p>', r'\1 · Berean Standard Bible</p>', s)

    def player(m):
        r = parse_ref(m.group('ref'))
        if not r:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        st, en = times(i, c, a, e)
        if st is None:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        stats['audio'] += 1
        de = f' data-end="{en:.2f}"' if en else ''
        return (f'<div class="player"><strong>Listen to {m.group("ref")}</strong><div class="muted">Read aloud by Barry Hays · Berean Standard Bible</div>'
                f'<audio controls preload="none" data-start="{st:.2f}"{de} src="{hays(i, c)}{frag(st, en)}"')
    s = PLAYER_RE.sub(player, s)

    def lbtn(m):
        r = parse_ref(m.group('ref'))
        if not r:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        i, c, a, e = r
        st, en = times(i, c, a, e)
        if st is None:
            stats['skipped'].append(m.group('ref')); return m.group(0)
        stats['audio'] += 1
        url = hays(i, c)
        de = f' data-end="{en:.2f}"' if en else ''
        body = re.sub(r', Michael \(AI voice\)', ', Barry Hays', m.group('body')).replace('· Michael (AI voice)', '· Barry Hays')
        return (f'<button class="lbtn" type="button" data-src="{url}" data-start="{st:.2f}"{de}{m.group("mid")}>{body}</button>'
                f'<noscript><audio controls preload="none" src="{url}{frag(st, en)}"></audio></noscript>')
    s = LBTN_RE.sub(lbtn, s)

    s = s.replace('<span class="pill">King James Version</span>', '<span class="pill">Berean Standard Bible</span>')
    # topic pages (/verses/): the header, intro, description and live link name the BSB too (Dec 16, 2026)
    if re.search(r'<span class="muted">\d+ passages · King James Version</span>', s):
        s = re.sub(r'(<span class="muted">\d+ passages · )King James Version(</span>)', r'\1Berean Standard Bible\2', s)
        s = re.sub(r'<p class="lead">.*?</p>', lambda m: re.sub(r' in the King James Version (are|tell)\b', r', in the BSB with the KJV alongside, \1',
                   m.group(0).replace('(KJV)', '(BSB, with the KJV alongside)')), s, count=1, flags=re.S)
        s = re.sub(r'(\d+ [^"<]{0,70}?) from the King James Version, including', r'\1 in the BSB with the KJV alongside, including', s)
        s = s.replace('The Bible, Live: KJV read aloud 24/7', 'The Bible, Live: the BSB read aloud 24/7')
    # older topic intros said "King James verses" (Dec 17, 2026)
    s = s.replace('<p class="lead">King James verses', '<p class="lead">Bible verses', 1)
    s = s.replace('"Fear thou not; For I am with thee" Tap', '"Do not fear, for I am with you" (Isaiah 41:10). Tap', 1)
    return s

def main(paths):
    stats = {'pages': 0, 'quotes': 0, 'audio': 0, 'player_js': 0, 'skipped': []}
    for p in paths:
        s = open(p, encoding='utf-8').read()
        t = s
        if OLD_PLAYER in t:
            t = t.replace(OLD_PLAYER, NEW_PLAYER); stats['player_js'] += 1
        if 'class="kjv' in t or 'Michael (AI voice)' in t:
            t2 = convert(t, stats)
            if t2 != t:
                t = t2 if MARK in t2 else t2.replace('</body>', MARK + '</body>', 1)
        if MARK in t:                           # footer credit names the BSB + Barry Hays (same text as _tools/bsb_footer.py)
            t = t.replace('Scripture: King James Version (public domain in the U.S.) · Audio: AI narration',
                          'Scripture: Berean Standard Bible (public domain) and King James Version (public domain in the U.S.) · Audio: Barry Hays (public domain) and AI narration')
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); stats['pages'] += 1
    return stats

if __name__ == '__main__':
    paths = sys.argv[1:] or [p for p in glob.glob('**/index.html', recursive=True)
                             if not p.startswith(('bible/', 'bsb/', 'es/', 'fr/', 'de/', 'pt/', '_'))]
    st = main(paths)
    sk = st.pop('skipped')
    print(st, 'skipped refs:', len(sk), sorted(set(sk))[:40])
