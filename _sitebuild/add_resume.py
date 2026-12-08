"""Continue listening (Dec 8 2026): adds /assets/resume.js to every chapter page and a "Continue listening"
card slot to the home, Bible and Audio Bible pages. Idempotent. Run from the repo root.
The page builders (chapter_build.py, home_en.py) include the same pieces, so rebuilds keep them."""
import glob, re

MARK = '<!--UPV-RESUME-->'
TAG = MARK + '<script src="/assets/resume.js?v=1" defer></script>'
SLOT = '<div data-continue-listening hidden></div>'

def patch(path, fn):
    s = open(path, encoding='utf-8').read()
    if MARK in s:
        return 0
    t = fn(s)
    if t is None or t == s:
        return 0
    open(path, 'w', encoding='utf-8').write(t)
    return 1

def add_tag(s):
    return s.replace('</body>', TAG + '</body>', 1) if s.count('</body>') == 1 else None

def add_slot(s):
    m = re.search(r'<a class="(?:ct|cont)" id="cont"[^>]*>.*?</a>', s, re.S)
    if m:                                   # right under "Continue reading"
        s = s[:m.end()] + SLOT + s[m.end():]
    elif '<main id="main">' in s:           # Audio Bible page: top of the main column
        s = s.replace('<main id="main">', '<main id="main"><div class="wrap" style="max-width:760px">' + SLOT + '</div>', 1)
    else:
        return None
    return add_tag(s)

if __name__ == '__main__':
    chapters = sorted(set(glob.glob('bsb/*/*/index.html') + glob.glob('bible/*/*/index.html')))
    chapters = [p for p in chapters if 'id="chap-audio"' in open(p, encoding='utf-8').read()]
    n = sum(patch(p, add_tag) for p in chapters)
    m = sum(patch(p, add_slot) for p in ['index.html', 'bsb/index.html', 'bible/index.html', 'audio-bible/index.html'])
    print(n, 'chapter pages,', m, 'hub pages updated')
