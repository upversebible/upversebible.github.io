# KJV source-text discrepancies (for TW's review)

Checked 2026-12-04 by Claude. Nothing was changed. TW decides.

## How it was checked
- UpVerse's KJV source is `upverse/UpVerse/Resources/Data/kjv.json`. It feeds the app, all 1,189 website chapters, and every verse, topic, devotional, Verse of the Day, prayer and story quote.
- It was compared verse by verse (all 31,102 verses) against two independent public KJV texts: scrollmapper `bible_databases` (KJV.json) and thiagobodruk `bible` (en_kjv.json). Both were downloaded from GitHub.
- A word difference is flagged only when UpVerse differs from both references and the two references agree with each other.

## Results
| Check | Result |
|---|---|
| Book / chapter / verse structure | Identical (31,102 verses, 0 mismatches) |
| **Wording** (words and their order, ignoring case and punctuation) | **0 differences.** The KJV wording is word for word. |
| **Capitalization** | **15,018 verses (48%)** capitalize a word that standard KJV printings keep lowercase |
| Website chapters vs the source | 1,189 / 1,189 identical (the site reproduces the source exactly) |
| Website verse quotes vs the source | 693 / 693 linked quotes identical |

### The capitalization pattern
UpVerse's source starts a new capital after every semicolon and colon (and after mid-verse "?" or "!"). Standard printings do not.

| Pattern | Verses |
|---|---|
| after ";" | 6,986 |
| after ":" | 9,102 |
| after "?" or "!" only | 885 |

(A verse can show more than one pattern.)

Well-known examples (UpVerse → standard printing):
- **Genesis 1:3**: "Let there be light: **And** there was light." → "…light: **and** there was light."
- **Psalm 23:4**: "I will fear no evil: **For** thou art with me; **Thy** rod…" → "…evil: **for** thou art with me; **thy** rod…"
- **Proverbs 3:5**: "…with all thine heart; **And** lean not…" → "…heart; **and** lean not…"
- **Isaiah 40:31**: "…renew their strength; **They** shall mount up…; **They** shall run…; **And** they shall walk…"
- **Matthew 6:33**: "…his righteousness; **And** all these things…"
- **Luke 7:50**: "Thy faith hath saved thee; **Go** in peace." This is the verse on the real Lock Screen widget in the showcase video.
- **John 14:6**: "I am the way, the truth, and the life: **No** man cometh…"
- **Joshua 1:9**: "…good courage; **Be** not afraid…: **For** the Lord thy God…"

The full list of every affected verse, with both texts side by side, is in `_ai/KJV_CAPITALIZATION_DIFFS.csv` (15,018 rows).

### Affected pages
- **Website:** every Bible chapter page (`/bible/<book>/<n>/`), and every verse, topic, devotional, Verse of the Day, prayer, story, people, timeline, prophecy and archaeology quote of an affected verse. Site search shows the same text.
- **App:** the same source, so the Today's Verse widgets, Lock Screen widget, reader and Today's Drop are affected.
- **Videos:** any caption copied from the app or site. Check each caption against a standard printing until this is decided.

## Options (TW decides; no change has been made)
1. **Keep as is.** Every word is KJV. The difference is typographic only.
2. **Normalize to standard printing (recommended).** Lowercase the first word after ";" and ":" (and mid-verse "?" or "!") except where it should stay capitalized: "I", "O", "God", "Lord", proper names, and the start of quoted speech. That exception list needs care, so it would be done in the data with a reviewed script and checked against both references, then the site rebuilt. It also needs an **app update**, which needs TW's approval and an App Store submission.
3. **Website now, app later.** Fixes the site immediately, but the app and site would show different text until the next app release.

Claude has not edited `kjv.json`, the site or the app.
