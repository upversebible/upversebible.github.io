#!/usr/bin/env python3
"""App claims on the website, kept in step with the LIVE App Store version.

The website's own audio Bible is real and is not touched here. These pairs only describe the iPhone app.
  python3 -I _tools/app_claims.py current   # wording for app 1.5 (live Dec 2026): no full-Bible audio claim
  python3 -I _tools/app_claims.py v16       # run ONLY after 1.6 (chapter audio) is live on the App Store
Red letters: in every app version only the daily, feed and widget verses show Jesus' words in red,
so the red-letter wording is the same in both modes.
Edits both the generator sources (_sitebuild, _tools) and the published HTML, then prints counts.
"""
import os, sys, glob, html
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (v16 wording, current wording)  -- v16 is what the site said before Dec 3, 2026
PAIRS = [
    ("<h2>Hear the whole Bible read aloud</h2>", "<h2>Take God's Word with you</h2>"),
    ("UpVerse is a free KJV Bible app for iPhone: a daily verse, Lock Screen widgets, and every chapter read aloud by Michael, with each verse highlighted. No ads.",
     "UpVerse is a free KJV Bible app for iPhone: a daily verse and devotion, Home and Lock Screen widgets, reading plans and quizzes. No ads."),
    ("UpVerse is a free KJV Bible app for iPhone with a daily verse, Lock Screen verse widgets, and every chapter of the King James Bible read aloud by Michael, with each verse highlighted as it's read. No ads, no subscriptions.",
     "UpVerse is a free KJV Bible app for iPhone with a daily verse and devotion, Home and Lock Screen verse widgets, the whole King James Bible, reading plans and quizzes. No ads, no subscriptions."),
    ("a daily Bible verse, Home and Lock Screen verse widgets, the KJV read aloud, prayer and quizzes. No ads.",
     "a daily Bible verse, Home and Lock Screen verse widgets, the full KJV, prayer and quizzes. No ads."),
    ("and the whole King James Bible read aloud, verse by verse.",
     "and the whole King James Bible with reading plans and quizzes."),
    ('("head","Audio Bible","All 66 books read by Michael, with each verse highlighted.")',
     '("head","Listen to the daily verse","Today\'s verse and featured verses read aloud by Michael.")'),
    ("<h3>Audio Bible</h3><p>All 66 books read by Michael, with each verse highlighted.</p>",
     "<h3>Listen to the daily verse</h3><p>Today's verse and featured verses read aloud by Michael.</p>"),
    ("La Biblia King James completa leída por Michael.", "El versículo del día y versículos destacados, leídos por Michael."),
    ("A Bíblia King James completa lida por Michael.", "O versículo do dia e versículos em destaque, lidos por Michael."),
    ("Toute la Bible King James lue par Michael.", "Le verset du jour et des versets à la une, lus par Michael."),
    ("Die ganze King-James-Bibel, gelesen von Michael.", "Der Vers des Tages und ausgewählte Verse, gelesen von Michael."),
]
# Accurate in every version (red letters only on curated verses): applied in both modes, never reverted.
FIXED = [
    ("Red-letter KJV across all 66 books, easy to read on any photo.", "Jesus' words in red on daily and featured verses, easy to read on any photo."),
    ("Los 66 libros, fáciles de leer sobre cualquier foto.", "En el versículo del día y los versículos destacados."),
    ("Os 66 livros, fáceis de ler em qualquer foto.", "No versículo do dia e nos versículos em destaque."),
    ("Les 66 livres, lisibles sur n'importe quelle photo.", "Dans le verset du jour et les versets à la une."),
    ("Alle 66 Bücher, gut lesbar auf jedem Foto.", "Im Vers des Tages und in ausgewählten Versen."),
]

def forms(s):
    out = {s, html.escape(s), html.escape(s, quote=False), s.replace("'", "&#x27;"), s.replace("'", "&#39;")}
    return [f for f in out if f]

def run(mode):
    reps = [(a, b) for a, b in PAIRS] if mode == "current" else [(b, a) for a, b in PAIRS]
    reps += FIXED
    files = [f for f in glob.glob(f"{SITE}/**/*.html", recursive=True) if "/_" not in f[len(SITE):]]
    files += glob.glob(f"{SITE}/_sitebuild/*.py") + glob.glob(f"{SITE}/_sitebuild/tools_src/*.py") + glob.glob(f"{SITE}/_tools/*.py")
    files = [f for f in files if not f.endswith("app_claims.py")]
    counts = {}
    for f in files:
        t = open(f, encoding="utf-8").read(); t0 = t
        for old, new in reps:
            for fo in forms(old):
                n = t.count(fo)
                if n:
                    esc = fo != old
                    nn = html.escape(new) if fo == html.escape(old) else (new.replace("'", "&#x27;") if "&#x27;" in fo else new.replace("'", "&#39;") if "&#39;" in fo else new)
                    t = t.replace(fo, nn); counts[old[:50]] = counts.get(old[:50], 0) + n
        if t != t0: open(f, "w", encoding="utf-8").write(t)
    for k, v in counts.items(): print(f"{v:5d}  {k}")
    print("mode:", mode, "| replacements:", sum(counts.values()))

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("current", "v16"): sys.exit(__doc__)
    run(sys.argv[1])
