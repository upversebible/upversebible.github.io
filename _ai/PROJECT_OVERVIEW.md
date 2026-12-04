# UpVerse: project overview

_Last updated: Dec 3, 2026 (Claude)_

## Mission
Share the Gospel with everyone. UpVerse is a free, Jesus-centered King James Bible experience: an iPhone app plus the website upversebible.com. Tagline: **"Scroll verses, not reels."**

## Products

### iPhone app: "UpVerse: Daily Bible Verse"
- Live on the App Store: https://apps.apple.com/us/app/upverse-daily-bible-verse/id6839408539
- A TikTok-style verse feed, a daily verse (Jesus' words, never repeating within 365 days), red-letter Jesus' words, Home and Lock Screen widgets, Books (the full KJV) with Michael narration, streaks/XP, Prayer Wall, verse search.
- Free forever, no ads, no subscriptions. Optional one-time yearly supporter gifts (Seed / Sower / Harvest).
- Code: private repo `upversebible/upverse`. **Each release lives on its own branch (v1.1, v1.2, …); `main` may be behind.** Always build from the branch of the version that is live. Cloud builds run on Codemagic. Nothing is built or sent to TestFlight/App Store without TW's approval.
- Audio: public repo `upversebible/upverse-audio` (Michael narration, KJV).

### Website: upversebible.com
- This repo (`upversebible/upversebible.github.io`), served by GitHub Pages from `main`, with a custom domain (CNAME).
- Static site, about 2,000 pages: KJV reader (`/bible/`), audio Bible, Verse of the Day, devotionals, prayers, topical verse pages, Bible stories, people/places, prophecies, biblical archaeology and news, The Story of Eternity (an interactive timeline, `/story-of-eternity/`), and translations (es, fr, de, …).
- Goals: be the go-to KJV site for popular searches (SEO), grow app downloads, and later earn from ads.
- Analytics: GoatCounter (cookieless) on every page; GA4 only after consent; Google Search Console and Bing Webmaster Tools.

## How the website is built
- **Never hand-edit generated HTML.** The source is `_sitebuild/`.
- `python3 _sitebuild/site.py` writes every page into the repo root. The homepage comes from `_sitebuild/home_en.py`, the timeline from `eternity_build.py`, and so on.
- After a build, many unrelated files can differ by trivial escaping. Commit only the files your change was meant to touch, and revert the rest.
- Homepage images live in `img/home/` as `name-<width>.webp` and are referenced through `img21()` in `home_en.py`. **When you replace an image, give it a new filename**, because browsers cache old images (this already happened once).
- Preview locally with `python3 -m http.server` in the repo root before showing TW.

## Social
- YouTube Shorts @upversebible, Instagram @upversebible, TikTok @upverse.bible, Facebook Page "UpVerse Daily Bible Verses".
- Social accounts are not monetized. Every post ends with the UpVerse outro ("UpVerse, out now on the App Store" / "Search UpVerse Bible on the App Store"), with a pinned UpVerse comment on every platform.

## Art and video library
- Midjourney V7 (relax mode). Approved, in-use images are kept in TW's `Desktop\UpVerse Content\Approved Photos`.
- One permanent Jesus character, UV-CHAR-JESUS-001 (see `DESIGN_SYSTEM.md`).
- Video series: Cinematic Scripture (black-and-gray engraving style), Scripture in Motion (Baroque oil), Original Films, and an animated series (Eli, Joy and Grace).

## Contact
Public support email: upverse.app@gmail.com
