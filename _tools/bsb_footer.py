#!/usr/bin/env python3
"""Footer credit on BSB pages (TW, Dec 16 2026). Pages that show the Berean Standard Bible first must not say
"Scripture: King James Version ... Audio: AI narration". They get the same wording /the-bible-live/ already uses.
Covers /bsb/** and every page the BSB pass marked (<!--UPV-BSB-DEFAULT-->), plus the /verses/ and /devotional/ hubs.
KJV pages (/bible/**) and other languages keep their own footer. Idempotent. Run from the repo root:
  python3 _tools/bsb_footer.py [paths...]
"""
import glob, sys
OLD = "Scripture: King James Version (public domain in the U.S.) · Audio: AI narration"
NEW = "Scripture: Berean Standard Bible (public domain) and King James Version (public domain in the U.S.) · Audio: Barry Hays (public domain) and AI narration"
MARK = "<!--UPV-BSB-DEFAULT-->"
HUBS = {"verses/index.html", "devotional/index.html"}
SKIP = ("bible/", "es/", "pt/", "fr/", "de/", "_")
def fix(path, s):
    if path.startswith(SKIP) or not (path.startswith("bsb/") or MARK in s or path in HUBS): return s
    return s.replace(OLD, NEW)
def main(paths):
    n = 0
    for p in paths:
        s = open(p, encoding="utf-8").read(); t = fix(p, s)
        if t != s: open(p, "w", encoding="utf-8").write(t); n += 1
    return n
if __name__ == "__main__":
    print("footers updated:", main(sys.argv[1:] or glob.glob("**/index.html", recursive=True)))
