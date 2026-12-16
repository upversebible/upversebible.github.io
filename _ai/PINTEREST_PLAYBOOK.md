# UpVerse Pinterest playbook

TW asked (Dec 6, 2026) for these rules to be followed every time UpVerse posts to Pinterest, by both assistants. Researched Dec 6, 2026 (sources at the end). Pinterest changes often: recheck these every few months and update this file.

Account: pinterest.com/upversebible (business account, upversebible.com claimed, 13 topic boards). Created Dec 6, 2026.

## 1. How Pinterest works (why the rules below)
- Pinterest is a **visual search engine**, not a social feed. Pins are found through keywords, and they keep getting traffic for months or years (in Tailwind's data, over 60% of recent saves went to pins more than a year old; viral pins often peak 1–2 years after publishing).
- Pinterest says it ranks on **engagement, relevance, uniqueness and quality**. Follower count does not decide reach.
- The signals that matter: **saves** (interest) and **outbound clicks** (usefulness). Impressions show which keywords work.
- Results are very uneven: the top 1% of fresh pins get over half of all impressions. Many good attempts beat a few perfect ones.

## 2. New-account expectations (judge fairly)
- Weeks 1–2: near zero views is normal (new accounts get little reach while Pinterest checks them for spam). Weeks 3–4: first impressions. Months 2–3: meaningful views if keywords are right. Months 4–6: steady website traffic.
- Stats lag 24–48 hours. About 20% of fresh pins get no distribution in their first week; that is indexing, not failure. Don't judge a pin before 2–4 weeks.
- Track our own trend week over week (saves, outbound clicks, clicks to upversebible.com). Don't compare with other accounts.

## 3. Volume and pace
- **New account (first ~90 days): 3–5 fresh pins a day, every day.** Never bursts (e.g. 15 one day, then nothing). Posting more is the worst reaction to early zeros.
- Later, 5–10 a day once we can keep quality up.
- Spread pins over the day; Pinterest's own scheduler holds 10 future pins at a time, up to 30 days ahead.
- Note: Pack 1 was planned at 6 a day. Recommendation (needs TW): 3–4 a day for the first weeks, and no more than 1 pin per link per week (section 13).

## 4. What counts as a fresh pin
- A **fresh pin = a new image**. Same graphic on another board, or with a new description, is not fresh.
- For a page we already pinned, make genuinely different designs over time, not copies. The reported 64% and 11% figures are unverified creator anecdotes, not Pinterest benchmarks.
- **Never edit a live pin's image, link or title** (it can reset its reach). Make a new pin instead.

## 5. Pin design
- **Vertical 2:3, 1000×1500 px** for image pins (square and landscape underperform). Video: vertical 9:16 (1080×1920) or 2:3, 6–15 s, hook in the first 3 s, captions/text so it works with sound off.
- **Image pins first:** 89% of viral pins were image pins. They drive website clicks; video pins help saves and follows. Mix in some video later.
- Big, readable text on the image with the main phrase (e.g. "Bible verses about anxiety"), readable on a phone. Light backgrounds did well in Tailwind's data (87% of viral pins were mostly white/light), but our dark cinematic style is our identity: test both.
- The image must match what the page delivers.
- Keep important content inside Pinterest's safe zones (not under the bottom/side icons).
- KJV text must be word for word (check against `search/kjv.json`). God the Father's face is never shown; Jesus = UV-CHAR-JESUS-001 only.

## 6. Words: keywords, not hashtags
- **Hashtags are not needed** (no ranking boost). Default to none; at most 0–3 at the very end, only for something like a branded campaign. (Hashtags still matter on TikTok/Instagram, not here.)
- **Title (max 100 characters, aim 40–60; first ~30–40 show in the feed):** start with the exact phrase people search, e.g. "Bible Verses About Anxiety (KJV)", "2027 Bible Reading Plan: Read the Bible in a Year".
- **Description (max 500; best ~220–230 characters, 5 keywords or fewer):** open with the main phrase in a natural sentence, add 2–4 related variations ("KJV verses for worry and fear"), end with a short call to action ("Read all 10 verses on UpVerse Bible"). No keyword stuffing.
- **Alt text (max 500, aim 100–200):** describe the image plainly and include the main phrase.
- **Image file name:** keyword-based (e.g. `bible-verses-about-anxiety-kjv.png`).
- Use the phrases people actually search (Pinterest's search suggestions / Pinterest Trends), not phrasing that only sounds right to us.

## 7. Boards
- Niche, specific boards with short keyword names (max 50 characters, aim 20–30), e.g. "Bible Verses About Anxiety".
- Board description (150–200 characters) with matching keywords. Good cover pin; best pins first.
- Aim for 20–100 pins per board over time; use sections when a board grows.
- Pin each new pin to the single most relevant board first.

## 8. Links
- Every pin links to the **one page that delivers the pin's promise** (topic page, reading plan, verse page, story), not the homepage.
- Keep our UTM tags (`utm_source=pinterest&utm_medium=social&utm_campaign=...`, unique `utm_content`). **Never** use URL shorteners or redirect links.
- Landing pages must be fast and easy to read on a phone, with a clear next step (listen, read the chapter, get the app).
- Avoid bursts of many pins to the same domain right at the start: new domains can get flagged as spam. If a link is ever blocked, file a ticket through the Pinterest Help Center (the community forum can't unblock).

## 9. Timing and seasons
- **Pin seasonal content 45–60 days ahead** (Pinterest's own advice). Christmas pins in December are late. Now (Dec 2026): New Year verses, the 2027 reading plan, then Lent (Ash Wednesday Feb 10, 2027), Easter (Mar 28, 2027), Valentine's/love verses.
- Evergreen pins (topic verses, Psalm 23, prayers) any time; they carry most long-term traffic.
- Exact time of day matters little on Pinterest; consistency matters more.

## 10. What works for faith content on Pinterest
- Scripture lists by topic (our 133 "Bible verses about…" pages are a perfect fit), reading plans, prayers, printable/journaling resources, seasonal content (Advent, Lent, Easter, New Year), Bible verse phone wallpapers ("Bible verse aesthetic wallpaper" is a big search theme).
- Specific titles with a clear benefit beat broad ones ("A 365-Day KJV Bible Reading Plan for 2027" beats "Bible encouragement").
- Personal posts, announcements and content that needs people to already know us do poorly.

## 11. AI images
- Pinterest detects AI images (image metadata + classifiers) and shows an **"AI modified"** label; users can choose to see fewer AI pins in some categories. The label itself isn't described as reducing reach.
- Our designed text graphics are not AI-modified: leave the "AI-modified" toggle off for them. For pins built on Midjourney art, be honest if Pinterest labels them; don't strip metadata to hide it.

## 12. Rich pins (to check)
- Article rich pins show the page title and description on the pin. Pinterest reads `og:type` = `article` (plus `og:title`, `og:description`, `og:site_name`) **or** Schema.org markup (`url`, `name`, `description`).
- Our news articles use `og:type="article"`. The topic pages, reading plan and homepage use `og:type="website"` but carry Schema.org Article data, so they should qualify. To do (Claude): confirm with Pinterest's rich pin check after the first pins go live.

## 13. Our method per page (from TW's research, Dec 6: a recipe blogger's strategy that reversed her decline, plus a creator's 6-step list)
For each page we want traffic to (e.g. a topic page or the reading plan):
1. **Keyword research in Pinterest Trends** (free, in the business account menu; easier on desktop). Search the page's main phrase, set the range to 1 year, look at the related terms. Pick **3 keyword sets** people really search (e.g. "bible verses about anxiety", "verses for worry", "christian encouragement"). Prefer steady year-round curves; spiky curves = seasonal.
2. **Boards named exactly after those keyword sets.** Pin to 1 existing board + up to 2 new ones (new boards only when they fit; we already have 13). Each board gets a keyword description (ChatGPT can draft it; check KJV/claims).
3. **Make 2 pins per keyword set = 6 pins for the page**, all linking to the same page. Each has different text overlay with that set's keywords worked in (e.g. "Bible Verses About Anxiety: 10 KJV Promises"), slightly different design. Pins should solve a problem / answer a need, and be eye-catching.
4. **Schedule them one week apart**, rotating boards: week 1 board A, week 2 board B, week 3 board C, week 4 board A, week 5 B, week 6 C. Never post several pins to the same link on the same day. This gives Pinterest time to test each pin and stops our pins competing with each other.
5. Many pages run in parallel, so the daily total stays at **1–5 pins a day, consistently, for months** (different pages on different days).
6. **Mix formats over time:** mostly static image pins, plus some video pins (and multi-image/idea-style pins where Pinterest offers them).
7. Keywords in the pin title and description too (section 6).
8. Be patient: she saw numbers rise week by week after about a month. Pinterest rewards consistency over volume.

## 15. Field reports from people doing it (Dec 6 deep dive; Reddit itself was not reachable from Claude's tools, so these are practitioner write-ups and the Pinterest Business Community)
- **Start slow, then scale:** one new blogger started at 1–2 pins/day to *different* pages for the first 2 weeks, then 3–4/day once pins got traction, generally capped at 5/day. 2–3 pins per article spread over ~10 days (today, +3–5 days, +7–10 days); a page repeated about once a week was not treated as spam. Zero impressions for the first ~10 days; real traffic after 2–3 months.
- **Even old accounts wait:** an 11-year-old account says new pins often take up to a month to pick up. Pinterest staff confirm that zero early reach usually isn't a flag; they advise helpful, actionable pins and consistency. Most traction takes 6–9 months.
- **Spacing:** keep at least 7 days between pins to the same page. Don't post batches of near-identical designs. Pins naturally fade after 30–90 days, so keep making fresh ones. Evenings (about 8–11 PM local) are a commonly cited peak, but consistency matters more than the hour.
- **Native scheduler is fine** (some prefer it over third-party tools). Rotating old pins endlessly or mass repinning is the weakest tactic now.
- **Act like a real user too:** save other people's good pins to our boards (relevant KJV/faith content), not only our own links.
- **Judge by outbound clicks:** the pins that win name a specific need and promise a clear outcome, read in about 2 seconds on a phone, and link to a specific useful page.

## 16. Fixing pins that break the rules (TW, Dec 6: "if it needs to delete the images and re-upload from the best practices we will do that")
- Delete and redo pins that break the playbook: wrong size (not 2:3), wrong or broken link, no UTM, wrong board, KJV or text mistakes, or misleading text.
- **Re-upload as a genuinely new design** (new image layout/background and new text), never the identical image: identical re-uploads offer no fresh creative and may have aggregated metrics; no verified reach percentage is available.
- **Don't delete pins only because they have no views yet.** Pins can take off months or years later; judge after 3–4+ weeks, and even then usually leave them up and make new pins instead.
- Never edit a live pin's image, link or title; delete-and-redo (as a new design) or make a new pin.

## 14. Checklist before scheduling each pin
1. New image (not a copy), 1000×1500, text readable on a phone, KJV checked word for word.
2. Title starts with the searched phrase (40–60 characters).
3. Description ~220 characters, opens with the phrase, 2–4 variations, a call to action, no hashtags (or 0–3 at the end).
4. Alt text filled in; keyword file name.
5. Link = the matching page + UTM tags; no shortener.
6. Most relevant board.
7. Scheduled at the account's approved pace. For Pack 1, use two per ET day.
8. "AI-modified" set honestly.
9. Never edit it after it's live.

## 17. Reddit evidence and Pack 1 audit (Dec 6, 2026)

Search covered r/Pinterest, r/Pinterestmarketing, r/Blogging and r/SocialMediaMarketing. Dates and scores below are from the retrieved Reddit snapshots and may change. These are self-reported anecdotes. Searches for Bible and Christian Pinterest growth did not surface a relevant faith-account case with transparent posting and click data. Treat the faith ideas below as UpVerse tests.

| Thread date | Visible score | What transfers to UpVerse |
|---|---:|---|
| [Dec 6, 2026 discussion](https://www.reddit.com/r/SocialMediaMarketing/comments/1ydo5mi/need_help_boosting_the_clients_instagram_and/) | +1 on the relevant reply | Try descriptive boards and a coherent niche. The reply's theory about how the account is classified is unverified. |
| [Nov 27, 2026, zero impressions](https://www.reddit.com/r/Pinterest/comments/1y73pm7/stuck_at_0_impressions/) | +2 post, +1 reply | A claimed site and fresh pins can still have a quiet launch. Use exact-title search as a diagnostic, with limited evidence about discovery from any one query. |
| [Aug 7, 2026, first impressions](https://www.reddit.com/r/Pinterestmarketing/comments/1vhwt2d/not_a_single_impression/) | +2 post, +1 author update | The author later saw impressions around 48 hours. Other commenters reported longer waits. Ten days and two to three months are planning examples, not thresholds or forecasts. |
| [Sep 5, 2025, 500-click case report](https://www.reddit.com/r/Blogging/comments/1n99okp/what_has_gotten_me_to_500_clicksday_on_pinterest/) | +66 post | The author attributes results to fresh designs, seasonal lead time and 10–20 pins/day. Useful design hypothesis; its volume claim is unproven for a new Bible account. |
| [Jan 7, 2025, seven-month case report](https://www.reddit.com/r/Blogging/comments/1hvuhln/another_day_another_pinterest_post/) | +51 post | An established workflow used 8–13 pins/day, reusable templates and search suggestions. Compare click outcomes over time; do not import that volume into the launch pilot. |
| [Oct 5, 2025, first-month case report](https://www.reddit.com/r/Blogging/comments/1nynwl4/my_pinterest_growth_journey_from_300_to_956_impressions_in_one_month/) | +18 post | Three pins/day increased reported impressions, with one outbound click reported. Reach can rise long before meaningful referral traffic. |

Pinterest's [rate-limit guidance](https://help.pinterest.com/en/article/rate-limit-blocks) flags adding or saving many pins from one website quickly. It gives no universal daily publishing cap or seven-day URL rule. Our frequency and same-page spacing are an operating policy. The [official native scheduler guidance](https://help.pinterest.com/en/business/article/schedule-pins), checked Dec 6, says you can have “up to 10 Pins scheduled for the future,” one at a time, up to 30 days ahead. This matches UpVerse’s observed 10/10 queue and is not a daily posting cap. Pinterest [aggregates Pin metrics](https://help.pinterest.com/en/business/article/pin-stats) for Pins sharing an image and, where applicable, a URL. That supports using genuinely different creative; it does not establish a fixed reach penalty for reusing an image.

### Pack 1 result

- **Original cadence failed the playbook (before Dec 6 correction).** The original repository schedule had 30 pins across five days, exactly six each day. Six exceeds the approximate five-per-day ceiling and the one-to-two-per-day startup guidance. Actual publishing can trail the plan due to the native queue; this is an audit of the schedule and CSV, not a fresh Pinterest account count.
- **Same-page spacing passes for Pack 1.** Compared all 30 CSV destinations after stripping UTMs and normalizing trailing slashes, then checked their canonical tags on website main. All 30 canonical URLs and all 30 `utm_content` values were distinct. Cadence is the issue. Continue enforcing seven days across later packs for repeat canonical targets; UTM variations do not reset spacing.
- **TW approved on Dec 6:** Pack 1 now uses two distinct destinations per ET day. Already-published pins remain in place; only future dates were moved. The [revised schedule](https://github.com/upversebible/upverse-studio/blob/main/promo/pinterest/2026-12-pack-1/schedule.md) is the source for the remaining queue. Reassess before moving to three or four/day.
- **First faith tests:** Compare a clean checklist-led 2027 reading-plan design with a specific KJV verse-list design and a utility-led Bible audio design. Match the pin promise to the exact destination, keep readable type, and compare new creative only after equivalent 7- and 28-day exposure windows. Track Pinterest outbound clicks and attributed site visits separately; use impressions/saves for diagnosis. If all pins stay at zero for a sustained period, check public pin visibility, claimed-domain status, alerts and destination reachability before assuming a platform penalty. Leave published pins with zero early reach alone.

## Sources
- TW's own research (Dec 6, 2026): a recipe blogger's video on her weekly Pinterest method (section 13) and a creator's 6-step list: keyword research, keywords in board titles/descriptions, eye-catching problem-solving pins, mix of static/video/idea pins, keywords in pin titles/descriptions, 1–5 pins a day consistently for months.
- Pinterest fundamentals (official): https://create.pinterest.com/en-us/fundamentals/
- Pinterest Gen AI labels (official, Apr 30, 2025): https://newsroom.pinterest.com/news/introducing-gen-ai-labels
- Article rich pins (Pinterest developers): https://developers.pinterest.com/docs/web-features/article-rich-pins/
- Links blocked for spam (Pinterest Business Community): https://community.pinterest.biz/t/how-to-get-support-for-links-blocked-for-spam/49966
- Tailwind, how Pinterest search ranks pins (1.2M+ pins analysed): https://www.tailwindapp.com/blog/how-pinterest-ranks-pins
- Tailwind, hashtags vs keywords: https://www.tailwindapp.com/blog/pinterest-hashtags-vs-keywords-in-2025-what-actually-drives-discovery-and-when-to-use-each
- Tailwind, video vs static pins: https://www.tailwindapp.com/blog/video-pins-vs-static-pins
- Pingrow, how many pins per day: https://pingrow.co/blog/how-many-pins-per-day
- Stray Curls, Pinterest traffic for a new blog: https://www.straycurls.com/what-does-pinterest-traffic-look-like-for-a-new-blog/
- Pinning Artfully, Pinterest institutional knowledge: https://pinningartfully.substack.com/p/lets-talk-pinterest-institutional
- Pinterest Business Community, 0 impressions on a new account (staff replies): https://community.pinterest.biz/t/getting-0-impressions-on-my-new-account/45961
- Tailwind, why impressions drop while posting: https://www.tailwindapp.com/blog/pinterest-reach-drop-impressions
- SortPin, 0 views on a new account: https://help.sortpin.com/pinterest-growth-and-analytics/pinterest-zero-views-impressions
- SocialRails, Pinterest character limits: https://socialrails.com/blog/pinterest-character-limits-guide
- Believers.site, Pinterest for Christian bloggers: https://believers.site/pinterest-for-christian-bloggers
