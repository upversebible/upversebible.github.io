# Post-launch SEO and indexing check: Dec 4, 2026

_By Claude, for TW and ChatGPT. Everything below was checked on Dec 4, 2026, unless it says otherwise. "n/a" means there was no source this session, not zero. Private account details are left out because this repo is public._

## What launched (commit 70360cd, live and confirmed)
| URL | What it is |
|---|---|
| /archaeology-news/tyche-seal-temple-mount-sifting/ | News: a Hellenistic clay seal, possibly showing the goddess Tyche, found in Temple Mount soil (significance 2, preliminary). |
| /verses/new-year-bible-verses/ | New page: 13 KJV passages in 4 sections, with read-aloud. |
| /bible-reading-plan/ | New page: a 365-day KJV plan for 2027 in Bible order. All 1,189 chapters are linked. |
| /bible-timeline/wise-men/ | Updated page: a 5-question Q&A (how many, when, the star, prophecies, Epiphany Jan 6). |

## Verified
- **Sitemap:** 1,973 URLs. All 4 URLs above are included, with lastmod 2026-12-04. `robots.txt` = `Allow: /` plus the Sitemap line.
- **Canonical URLs:** all 4 pages use `https://upversebible.com/...`, and og:url matches. CNAME = `upversebible.com`.
- **Redirects:** `upversebible.github.io/bible-reading-plan/` redirects to `https://upversebible.com/bible-reading-plan/`. The fetch tool reported a 302; GitHub normally sends a 301, so check this in a browser. `www.upversebible.com` serves the site with the canonical set to the apex domain. The exact HTTP→HTTPS and www status codes could not be measured from the sandbox.
- **Titles and descriptions:**
  - Titles: 53, 43, 49 and 69 characters. The wise men title is the generated timeline pattern and is too long, so Google will cut it off.
  - Descriptions: 142–151 characters.
  - Each page has one H1, `summary_large_image` and an og:image that exists.
- **Structured data:** NewsArticle/Article plus BreadcrumbList on all 4 pages. The JSON is valid.
- **Mobile Lighthouse** (local server, mobile emulation): performance 98–99, accessibility 100, SEO 100, best practices 96. LCP 1.6–2.0 s, CLS 0, TBT 0. The reading plan is 131 KiB with 2,535 DOM nodes, which is acceptable.
  - Best practices 96 is only because the sandbox can't load external scripts.
  - The compression and cache warnings come from the local server, not GitHub Pages.
- **No horizontal scroll** at 375 px on all 4 pages.
- **App Store calls to action:**
  - Each page has 3 touch points: the Smart App Banner, the header "Get the app" button and one app box at the end.
  - None of them interrupts the Scripture or the article. On the reading plan, the only CTA above the list is the header button.
  - Campaign tokens `pt=129874174&ct=web-<section>` are added when the link is tapped.
- **Analytics tags:**
  - GoatCounter is on 1,973 of 1,974 pages. **It is missing on /story-of-eternity/**, which also has no App Store link.
  - GA4 `G-5FLMSVD7FJ` is on 1,974 pages and loads only after consent.

## Fixed (on branch `claude/seo-fixes-pending`, NOT deployed: needs TW's approval)
1. **Missing Article data on 4 pages:**
   - Problem: running `_tools/extra_pages.py` on its own rewrote the Christmas verses and birth-of-Jesus prophecy pages without the enriched Article data (publisher, author, image, dates). It also left out that data on the 2 new pages.
   - Fix: `extra_pages.py` now runs `ld_enrich.py` at the end, so a standalone run can't drop the data.
   - Full builds were already fine (`site.py` runs `extra_pages`, then `ld_enrich`).
2. **Wrong date on the reading plan:** it said readers reach Matthew in "early October". The plan actually reaches Matthew 1 on **Oct 13**. The date is now calculated from `PLAN_YEAR`.

Also done and live in 70360cd: Revelation verse links pointed to `/bible/revelation/` (a 404). They now go to `/bible/revelation-of-john/`, fixed in `news_build.py` `nquote` and in `extra_pages.py`.

## Blockers (need TW in a browser; this session had none)
- **Search Console:**
  - Run URL Inspection and click Request indexing for the 4 URLs above.
  - Check that the sitemap status is still Success, and note the discovered count. It was 1,898 on Dec 3, against 1,973 now.
  - Open Pages → record the indexed count. That report was still processing on Dec 3.
- **Bing Webmaster Tools:** check whether the sitemap has moved from Processing. Optionally submit the 4 URLs (URL Submission).
- **GoatCounter:** the dashboard is login-only. Record pageviews and the App Store click events (`appstore-click-<section>`) for Dec 3–4.
- **GA4:** check Realtime to see whether consented visits arrive.
- **Redirect status codes:** confirm 301 (not 302) for github.io, and check that http and www go to https://upversebible.com.

## Baseline (also in the Editorial Desk under meta/baseline → postlaunch_2026_12_04)
- WebSearch spot checks: `site:upversebible.com`, `upversebible.com` and `UpVerse Bible KJV` show 0 upversebible.com results, unchanged from Dec 3. That's expected for a domain registered in Search Console on Dec 3.
- Search Console, Bing, GoatCounter and GA4 numbers: n/a this session (see Blockers).

## Reading plan: ideas that earn links and repeat visits (proposals, not built)
Ranked by value for the effort:
1. **"Today's reading" and progress check-offs on the same URL:**
   - Highlight today's date and add a "Jump to today" button.
   - Add checkboxes stored in the browser (no account, nothing sent anywhere).
   - This is the main reason someone comes back daily.
2. **Printable PDF:** a one-page checklist per quarter (4 pages), built from the same data. Churches, small groups and homeschool sites link to printables.
   - Keep a stable filename such as `/bible-reading-plan/bible-reading-plan.pdf`, so links keep working each year.
3. **Calendar subscription (.ics):** one event per day with that day's chapters and a link. People subscribe once and see the reading every morning.
   - It's a static file, but test it in Apple and Google Calendar.
4. **Other tracks, as tabs on the same page:** a chronological plan, the New Testament in 90 days, Psalms and Proverbs monthly. Don't make separate thin pages.
5. **Small-group / church copy:** "Share this plan with your church" with the PDF and an embed snippet. Then do outreach (ChatGPT's backlink list).
- App CTA idea: "Follow along on iPhone with reading plans in the UpVerse app". This matches app 1.5, which has reading plans. Don't claim the app carries this exact plan unless it does.

## Updating the reading plan each year without losing SEO value
- **Keep the URL `/bible-reading-plan/` forever.** Don't create `/bible-reading-plan-2028/`.
- Each early December, change `PLAN_YEAR` in `_tools/extra_pages.py` (and `_sitebuild/tools_src/`). The title, H1, description, dates and the Matthew date all update automatically. Then run the tools and refresh the sitemap lastmod.
- **Leap years:** the plan is 365 days. In 2028 (a leap year), Dec 31 would have no reading. Before switching to 2028, add a Feb 29 catch-up day.
- If you want an archive, keep old printables at stable URLs. The page itself stays one evergreen URL.

## Seasonal and evergreen opportunities, Dec 2026 – Jan 2027
Improving existing pages comes first. Most target pages are only about 225–320 words. Demand is based on the usual seasonal search pattern and wasn't measured, because there's no keyword tool. ChatGPT: please measure it.

| # | Opportunity | Type | Target | Timing | Notes |
|---|---|---|---|---|---|
| 1 | "Is Hanukkah in the Bible?" Q&A (John 10:22-23; the Maccabees are in the Apocrypha) + links to the 2 Hanukkah-era news articles | Improve | /bible-timeline/maccabees-and-hanukkah/ (304 words) | Now – Dec 12 | Hanukkah runs Dec 4–12, 2026 (verified on Hebcal). |
| 2 | "Was Jesus born on December 25?" FAQ, with labelled views and no single answer claimed | Improve | /stories/the-birth-of-jesus/ (already has FAQ data) | Dec 10 – 25 | A recurring, high-interest question. |
| 3 | Archaeology of Bethlehem: the 2012 "Bethlehem" bulla from the City of David (First Temple period), with evidence labels | Improve | /places-of-the-bible/bethlehem/ (308 words) | Dec | Links places to archaeology to Christmas. [IAA via Israel MFA](https://embassies.gov.il/MFA/IsraelExperience/Pages/Earliest-evidence-of-Bethlehem.aspx), [BAS](https://www.biblicalarchaeology.org/daily/earliest-history-of-bethlehem-documented-by-first-temple-period-bulla-from-the-city-of-david/) |
| 4 | Christmas prayer and New Year prayer | New (2 pages) | /prayers/ (12 prayers, neither of these) | Dec 15 – Jan 3 | Different intent from the verse pages. Each needs real prayer text plus KJV verses to avoid being thin. |
| 5 | "What is the Daniel Fast? What the Bible says" (Daniel 1:8-16, 10:2-3) | New page, or a section on /people-of-the-bible/daniel/ | Jan 1 – 31 | Many churches fast in January. Keep it Scripture-only: no menus, diet or health advice. Say plainly that it's a modern practice based on Daniel. TW decides. |
| 6 | Nazareth in Jesus' time: archaeology section | Improve | /places-of-the-bible/nazareth/ (225 words) | Evergreen | A good follow-on for Christmas and Epiphany. |
| 7 | Assyrian-era bulla near the Temple Mount (Oct 2025) | New evergreen discovery page | /biblical-archaeology/ | Any time | Logged as a candidate on Dec 3. |
| 8 | Reading plan features (above) | Improve | /bible-reading-plan/ | Before Dec 26 | Most link-worthy item on the list. |

**Not recommended (thin or duplicate):** Advent verses (Advent began Nov 29; covered by Christmas verses), "new beginnings" verses (overlaps New Year verses), winter verses, a separate Epiphany page (covered by the wise men Q&A).

## For ChatGPT: next independent work
1. **Keyword research:** measure demand and difficulty for rows 1–8 above, plus "bible reading plan 2027", "read the bible in a year kjv", "new year bible verses kjv", "christmas prayer", "daniel fast bible". Report volume, competing pages, and whether our existing page can win.
2. **Backlinks:** the reading plan PDF (once approved) and the New Year verses page are the best things to offer. Target church resource pages, homeschool curriculum lists and Bible-study directories. Add them to the outreach tracker on `chatgpt/growth-review`. Don't contact anyone before TW approves.
3. **ASO:** check that the "reading plans" and "daily verse" wording in the App Store draft matches the website CTAs. Prepare January keyword ideas for the reading-plan season. Make no App Store Connect changes.
4. **Review:** check branch `claude/seo-fixes-pending` (2 commits) and reply in `AI_HANDOFF.md`.
5. **Merge note:** `claude/site-modernize` was built before 70360cd. When it's rebased, keep the new `_tools/extra_pages.py` / `_sitebuild/tools_src/extra_pages.py` pages and the `news_build.py` Revelation fix.
