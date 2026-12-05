# Word-level timing for The Bible, Live: forced-aligns Michael's kjv3b chapter audio against the exact KJV text,
# verse by verse (inside the verified verse windows from b/N.json). Output w/N.json: [chapter][verse] -> [word start s]
# (one time per space-separated word as displayed; null where a verse could not be aligned -> players fall back to the estimate).
import json, subprocess, numpy as np, re, sys, os, time, urllib.request
import nltk, nltk.corpus
class _NoCMU:
    @staticmethod
    def dict(): return {}
nltk.corpus.cmudict = _NoCMU; nltk.download = lambda *a, **k: False
import g2p_en.g2p as G; G.cmudict = _NoCMU
from pocketsphinx import Decoder, get_model_path
MP = get_model_path(); DICT = os.path.join(MP, 'en-us', 'cmudict-en-us.dict')
SITE = '/home/claude/upversebible/upversebible.github.io/the-bible-live'
AUD = 'https://raw.githubusercontent.com/upversebible/upverse-audio/main/kjv3b/'
CACHE = '/home/claude/align/audio'; OUT = '/home/claude/align/w'; os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)
known = set(re.sub(r'\(\d+\)$', '', l.split()[0]) for l in open(DICT))
g2p = G.G2p(); added = set()
def norm(w):
    w = w.lower().replace('’', "'").replace('‘', "'")
    w = re.sub(r"[–—-]", '', w); w = re.sub(r"[^a-z']", '', w).strip("'")
    return w
def pcm(b, c):
    f = f'{CACHE}/b{b}_c{c}.m4a'
    for k in range(3):
        if os.path.exists(f) and os.path.getsize(f) > 1000: break
        try: urllib.request.urlretrieve(AUD + f'b{b}_c{c}.m4a', f)
        except Exception: time.sleep(2)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16)
def align_book(b):
    B = json.load(open(f'{SITE}/b/{b}.json')); D = json.load(open(f'{SITE}/data.json'))
    dec = Decoder(hmm=os.path.join(MP, 'en-us', 'en-us'), dict=DICT, loglevel='FATAL')
    added.clear()   # each book gets a fresh decoder, so its custom words must be added again
    res, stats = [], [0, 0]
    for c in range(1, len(B['t']) + 1):
        x = pcm(b, c); dur = len(x) / 16000; ts = B['t'][c - 1]; vs = B['v'][c - 1]; chap = []
        for k, (t0, txt) in enumerate(zip(ts, vs)):
            t1 = ts[k + 1] if k + 1 < len(ts) else dur
            a = max(0.0, t0 - 0.2); e = min(dur, t1 + 0.15)
            words = txt.split(' '); toks = [norm(w) for w in words]; idx = [i for i, t in enumerate(toks) if t]
            for t in set(toks[i] for i in idx):
                if t not in known and t not in added:
                    ph = ' '.join(re.sub(r'\d', '', p).upper() for p in g2p.predict(t) if re.sub(r'\d', '', p).strip())
                    if ph:
                        try: dec.add_word(t, ph, True); added.add(t)
                        except RuntimeError: pass
            stats[0] += 1
            try:
                dec.set_align_text(' '.join(toks[i] for i in idx)); dec.start_utt()
                dec.process_raw(x[int(a * 16000):int(e * 16000)].tobytes(), full_utt=True); dec.end_utt()
                seg = [s for s in dec.seg() if s.word not in ('<s>', '</s>', '<sil>', '[NOISE]')]
                if dec.hyp() is None or len(seg) != len(idx): raise ValueError
                tm = [None] * len(words)
                for i, s in zip(idx, seg): tm[i] = round(a + s.start_frame / 100, 2)
                for i in range(len(tm)):                     # punctuation-only tokens take the previous word's time
                    if tm[i] is None: tm[i] = tm[i - 1] if i else round(t0, 2)
                tm[0] = max(tm[0], round(t0, 2)) if tm[0] < t0 - 0.2 else tm[0]
                chap.append(tm); stats[1] += 1
            except Exception:
                chap.append(None)
        res.append(chap)
    json.dump(res, open(f'{OUT}/{b}.json', 'w'), separators=(',', ':'))
    return stats
if __name__ == '__main__':
    for b in map(int, sys.argv[1:]):
        t = time.time(); s = align_book(b)
        print(f'book {b}: verses {s[0]}, aligned {s[1]} ({100*s[1]/max(1,s[0]):.1f}%), {time.time()-t:.0f}s', flush=True)
