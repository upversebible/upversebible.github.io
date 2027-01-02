# UpVerse Bible test log

Every change meant to move rankings or traffic is logged here *before* it ships, then judged with real numbers. This is how the agents learn from our own site instead of only from articles. Rules: `_ai/playbooks/HOW_AGENTS_LEARN.md`.

## How to log a test
Copy this block to the top of "Open tests" (newest first):

```
### T-YYYYMMDD-N · <short name> · <agent>
- Change: what exactly changed (commit hash)
- Why: the source or data behind it
- Should move: the search(es) or traffic source, and which metric (impressions, position, clicks, CTR, referral visits)
- Pages: changed pages; control pages left unchanged (similar pages, if any)
- Baseline: the numbers before the change, with the date range (Search Console: last 28 days, or since publish for new pages)
- Check on: +14 days (early look) and +28 days (verdict)
- Result: (fill in at check time)
- Verdict: keep / revert / too little data
- Lesson: one line, copied into the playbook
```

## Judging a test
- Compare the changed pages with the unchanged control pages AND with the whole site over the same dates. If everything rose together, it was Google or the season, not the change.
- Under about 100 impressions on the changed pages = "too little data". Keep it open one more cycle or combine it with similar changes.
- A core update in the window (Google Search Status Dashboard) makes the result unreliable; say so.
- Look at the target searches specifically, not just total traffic.
- Only one kind of change per page at a time, or you can't tell what worked.

## Open tests

### T-20270102-1 · Acts 18 audio: measured length, audio-first title and description, three listen-from-a-verse cues · SEO agent
- Change: added "acts/18" to `GUIDES` in `_sitebuild/audio_guides.py` (the builder ChatGPT made for Psalm 46 and Luke 12) and applied it to /bsb/acts/18/ and /bible/acts/18/. Title "Acts 18 Audio (BSB) — Paul in Corinth | UpVerse" (was "Acts 18 BSB: Read & Listen (Audio Bible) | UpVerse Bible"); description "Listen to Acts 18 (BSB) read by Barry Hays in 4:38. Follow Paul in Corinth or jump to Aquila and Priscilla, the Lord’s vision (v. 9) and Gallio’s court." (was the opening verse). Length shown under the H1 and in AudioObject (BSB 4:38, KJV 5:14, measured with ffprobe from the upverse-audio files). "Listen from a verse" cues at v. 2, 9 and 12 using the reader's own timings, plus a link to /biblical-archaeology/gallio-inscription/ (which already links back to Acts 18:12). Chapter text, player, recording and canonical unchanged. KJV page labels avoid BSB wording.
- Why: Search Console 28 days (read Jan 2; data through Dec 31): "acts 18 audio" 3 impr, 0 clicks, pos 10.3, all on /bsb/acts/18/. Target 2 ("[book] [chapter] BSB audio"). Queries with more impressions and position worse than 10 were skipped because their pages are in open tests or controls: "audio bible online free" 12 @ 13.8 and "free online audio bible" 11 @ 12.9 (T-20261214-1), "noah's ark found 2026" 13 @ 15.7 (T-20261210-1), the KJV devotional queries (T-20261225-1/-26-1/-27-1 and controls), "apostolic letters" 7 @ 11.4 (T-20261228-1), "how long is the bible audiobook" 5 @ 10.6 (T-20261211-1), "psalm 46 audio"/"luke 12 audio"/"what year was david and goliath" (T-20261228-2/3), "matthew 6 7" (T-20270101-1). "bible read aloud free" 3 @ 10.3 is /the-bible-live/ (T-20261211-2); "bible verses on temptation" 3 @ 16.3 is a control.
- Should move: "acts 18 audio" (and any "acts 18 bsb/kjv audio") impressions and position on /bsb/acts/18/ and /bible/acts/18/.
- Pages: /bsb/acts/18/, /bible/acts/18/. Control: /bsb/acts/17/ and /bsb/acts/19/ (unchanged, same template), and the whole site. Title, description and cues changed together (one "audio guide" change, as in T-20261228-2).
- Baseline (28 days to Dec 31): /bsb/acts/18/ 3 impr, 0 clicks, pos 10.3; query "acts 18 audio" 3 @ 10.3. Site 28 days: 75 clicks, 22.3K impr, pos 54.6; 7 days 0 clicks, 464 impr, pos 67.1.
- Check on: Jan 16 (early), Jan 30 2027 (verdict). Check the Status Dashboard for the January 2027 core update first. Tiny sample: likely "too little data".
- Result:
- Verdict:
- Lesson:

### T-20270101-GENESIS · Guided reading and passage links · ChatGPT
- Change 0beab24108 adds a five-evening plan, a group PDF, three entry links and distinct reflection prompts and audio links on four existing pages.
- Hypothesis. Giving families a specific passage to read and a free episode to watch could increase visits to the reader and first-time installs. New Year seasonality and new App Store pages overlap.
- Measure the guide, /verses/new-year-bible-verses/, /verses/psalm-91/ and the anxiety, healing and hope pages. Compare /verses/psalm-23/, /verses/bible-verses-about-peace/ and sitewide search trends. Compare impressions, clicks, CTR, store clicks and eligible campaign installs separately.
- Baseline. Guide is new on January 1. Use December 4–31 for prior Search Console history on existing URLs. Obtain figures from private dashboards. Never publish private counts here.
- Check January 15 and January 29, allowing for reporting delays. Compare established URLs to their own prior windows. Low volume stays inconclusive.
- Outcome pending.

### T-20270101-CALC · Bible reading calculator: daily time and BSB audio · ChatGPT
- Change: /bible-reading-time-calculator/ adds actual BSB audio lengths per book (all 1,189 chapter recordings), explicitly labels silent/aloud reading estimates as KJV, preserves the KJV audio option, provides a crawlable example section for 10, 15, 20 and 30 minutes a day and links existing one-year, 90-day NT and two-year schedules. Metadata description reflects the tool. Preserve title, canonical and URL; updated real sitemap lastmod, also generator.
- Why: January 1 rank tracker shows this page near page one (267 impressions, 1 click, average position 7.8 for the 28-day snapshot); a real working calculator and transparent translation-specific estimates are stronger than generic articles.
- Should move: non-branded impressions and clicks for Bible reading time calculator, minutes a day to read the Bible, Bible listening time, BSB audio durations. Control: /how-long-does-it-take-to-read-the-bible/ unchanged; track sitewide as well.
- Baseline: 28 days through Dec 30, 267 impressions / 1 click / 7.8 position as recorded in SEO_PLAN.md. Check Jan 15 and Jan 29.

### T-20270101-1 · Matthew 6:7: KJV-and-BSB title, "What does Matthew 6:7 mean?" in context, 4 visible questions, new description, 2 links in · SEO agent
- Change: /devotional/matthew-6-7/ title "Matthew 6:7 KJV and BSB: Meaning and Prayer" (was "Matthew 6:7 Devotional & Prayer (BSB)" while the description quoted only the KJV, cut off); H1 "Matthew 6:7: meaning, devotional and prayer"; meta/og description quoting both wordings (152 chars); a "What does Matthew 6:7 mean?" section in context (Matthew 6:5–9, BSB quotes), the "many words don't earn a hearing" reading labelled "many readers"; 4 questions (what comes after: 6:8–9 and the Lord's Prayer; is it wrong to repeat a prayer: Matthew 26:44, labelled; KJV "vain repetitions"; Old Testament: Ecclesiastes 5:2, 1 Kings 18:26); FAQPage data for all 5. Byline, Article dateModified and sitemap lastmod Jan 1. Reflection, prayer and verse box unchanged. Links in: new "More on this chapter" block on /bsb/matthew/6/ (to this page and /prayers/the-lords-prayer/; the chapter linked to no devotional before) and a "Matthew 6:7 →" button on /devotional/matthew-6-6/. Every quote copied from /bsb/matthew/6/, /bible/matthew/6/, /bsb/matthew/26/, /bsb/ecclesiastes/5/, /bsb/1-kings/18/. HTML edit (the devotional generator in `_sitebuild/phase1_build.py` would overwrite it on a full rebuild). ld_enrich side effects on 6 guide pages, llms.txt, news-sitemap.xml and page_dates.json reverted, not shipped. Audit FAIL 0 WARN 0; checked at 375 px and 1280 px (no overflow).
- Why: Search Console 28 days (read Jan 1; 7-day data through Dec 30): "matthew 6 7" 3 impr, 0 clicks, pos 13.0, the striking-distance query (worse than 10) with the most impressions whose page is not in an open test or a control. Higher ones skipped: "audio bible online free" 12 @ 13.8 and "free online audio bible" 11 @ 12.9 (T-20261214-1), "noah's ark found 2026" 13 @ 15.7 (T-20261210-1), the KJV devotional queries (T-20261225-1/-26-1/-27-1, controls), "apostolic letters" 7 @ 11.4 (T-20261228-1), "how long is the bible audiobook" 5 @ 10.6 (T-20261211-1), "psalm 46 audio"/"luke 12 audio"/"what year was david and goliath" (T-20261228-2/3), "bible read aloud free" 3 @ 10.3 (/the-bible-live/, T-20261211-2).
- Should move: "matthew 6 7" and other Matthew 6:7 queries into the top 10; first clicks.
- Pages: /devotional/matthew-6-7/. Control: /devotional/matthew-6-8/ and /devotional/matthew-6-6/ (only a link button added), plus the whole site.
- Baseline (28 days, read Jan 1): page 14 impr, 0 clicks, pos 9.9; "matthew 6 7" 3 @ 13.0. Site: 76 clicks, 22.2K impr, pos 54.5 (post-drop level).
- Check on: Jan 15 (early), Jan 29 2027 (verdict). Check the Status Dashboard for the January 2027 core update first.
- Result:
- Verdict:
- Lesson:

### T-20261231-READER · Find a passage by book or translation · ChatGPT

- Google Search Console on Dec 31 showed 563 URLs discovered but not indexed as of Dec 27. 355 were under /bible/, including 38 in Job, 20 in Genesis, 17 each in Leviticus and Ezekiel, 15 in Isaiah and 13 in Exodus. Compare this group of 120 URLs against Numbers (13), Joshua (8) and 2 Kings (8) and the whole reader. Recheck discovery, impressions and clicks on Jan 14 and Jan 28, 2027. Discovery counts can lag.
- Add a short outline and contextual passage links to the six KJV and BSB book pages, plus useful book navigation in the KJV chapter finder. Preserve all numbered chapters and existing playback controls.
- Separate snippet housekeeping for /chronological-bible-reading-plan/ and /upverse-stories/ (shorter descriptions) and /archaeology-news/jerusalem-drainage-channel/ (shorter search title, article headline preserved). Check CTR on Jan 28 where there is enough data. No claim about ranking changes.
### T-20261231-1 · Burning bush: "in the Bible" title, answer-first lead naming Exodus 3:1–6, the Exodus 3:2 verse, 6 visible questions, 1 link in · SEO agent
- Change: /bible-timeline/burning-bush/ title "Moses and the Burning Bush in the Bible (Exodus 3:1–14)" (was "Moses and the burning bush (Exodus 3): Bible Timeline"); lead now answers "where is the burning bush in the Bible" (Exodus 3:1–6, linked); meta/og description "The burning bush is in Exodus 3:1–6…" (151 chars). New "The burning bush in Scripture" section: Exodus 2:15 setting, Exodus 3:2 in the BSB with the KJV, 3:3–4. "Questions people ask" (visible H3s, no FAQPage markup): Where is the burning bush in the Bible? (Exodus 3:1–6 to 4:17, Acts 7:30–34, Mark 12:26, Luke 20:37); Who spoke to Moses from the bush? (3:2, 3:4, 3:6, Acts 7:31; the angel-of-the-LORD question labelled as readers' discussion); Why did Moses take off his sandals? (3:5–6); What did God tell Moses? (3:7–8, 3:10–12, 3:14); Where was the burning bush? (3:1, Acts 7:30, location debated, link to Mount Sinai); How does the KJV say it? (Exodus 3:5, Mark 12:26). Byline, Article dateModified and sitemap lastmod Dec 31. Link in: new "More on this chapter" block on /bsb/exodus/3/ (no chapter page linked to it before). H1, key verse and "What happened" unchanged. Every quote copied from the site's /bsb/ and /bible/ pages. HTML edit (the timeline generator would overwrite it on a full rebuild). ld_enrich side effects on 6 guide pages, llms.txt, news-sitemap.xml and page_dates.json reverted again, not shipped.
- Why: Search Console 28 days to Dec 29 (read Dec 31): the page has 25 impressions, 0 clicks, pos 38.8; "burning bush bible verse" 3 @ 19.0, plus single impressions at 6–10 for "moses and (the) burning bush bible verse", "the burning bush bible verse", "moses and the burning bush scripture". Every striking-distance query with more impressions sits on a page in an open test or a control (see T-20261229-1's list; "bible verses on temptation" is a control). The page never said which verse the bush is in, nor quoted 3:2.
- Should move: "burning bush bible verse" and the "moses and the burning bush (bible verse / scripture)" family into the top 10; the page's position; first clicks.
- Pages: /bible-timeline/burning-bush/. Control: /bible-timeline/birth-of-moses/ and /bible-timeline/ten-plagues/ (same generator, unchanged). Text, title and link changed together.
- Baseline (28 days to Dec 29): page 25 impr, 0 clicks, pos 38.8. Site: 76 clicks, 22.2K impr, pos 54.5 (post-drop level, 0 clicks since Dec 15).
- Check on: Jan 14 (early), Jan 28 2027 (verdict). Check the Status Dashboard for the January 2027 core update first.
- Result:
- Verdict:
- Lesson:

### T-20261230-1 · Change verses: plain "What does the Bible say about change?" lead, 5 visible questions, description, 2 links in · SEO agent
- Change: /verses/bible-verses-about-change/ lead now answers the search in the BSB (Malachi 3:6 and 2 Corinthians 5:17). New "Questions about change" section (visible H3s): Does God change? (Malachi 3:6 with 3:7 and who it was spoken to, James 1:17, Hebrews 13:8, link to /bsb/malachi/3/); What does the Bible say about change and new beginnings? (Isaiah 43:18–19 spoken to Israel, 2 Corinthians 5:17, links to new beginnings and New Year verses); How does God change a person? (Romans 12:2, 2 Corinthians 3:18, Philippians 1:6, link to /verses/romans-12-2/); Is there a right time for change? (Ecclesiastes 3:1, Daniel 2:19–21 with its setting); How does the KJV say it? (Malachi 3:6, James 1:17, 2 Corinthians 5:17). Meta/og/Article description now opens "What does the Bible say about change?" (156 chars). Byline, dateModified and sitemap lastmod Dec 30. Links in: "Bible verses about change →" buttons on /verses/2-corinthians-5-17/ and /verses/romans-12-2/ (neither linked to it before; only the hub, sitemap and new beginnings did). Title, H1 and the 10 verses unchanged. No FAQPage markup. Every quote copied from the site's /bsb/ and /bible/ pages. Edited in the page HTML. (ld_enrich also rewrote 6 newer guide pages and dropped the "Reading guides" block from llms.txt; those side effects were reverted, not shipped.)
- Why: Search Console 28 days to Dec 28 (read Dec 30): "bible verses about change and new beginnings" 3 @ 16.7, "bible verses about change" 8 @ 75.8, "bible quotes about change" 4 @ 56.2; page 53 impr, 0 clicks, pos 69.0. New Year makes "change / new beginnings" searches seasonal now. Queries with more impressions and position worse than 10 were skipped because their pages are in open tests or are controls: "mark 11:25 kjv" 5 @ 10.4 and "matthew 5 45 kjv" 5 @ 10.6 (controls for T-20261227-1), the audio, Noah's Ark, reading-time, devotional, apostolic letters and ChatGPT audio/David queries.
- Should move: those three queries and the page's position; first clicks; watch early January.
- Pages: /verses/bible-verses-about-change/. Control: /verses/bible-verses-about-temptation/ (48 impr @ 62.1, unchanged), /verses/bible-verses-about-death/ (139 @ 65.5) and /verses/bible-verses-about-evangelism/ (115 @ 67.2). Seasonal: compare with /verses/bible-verses-about-new-beginnings/ (16 @ 61.1) and /verses/new-year-bible-verses/ (4 @ 77.3). Text and links changed together.
- Baseline (28 days to Dec 28): page 53 impr, 0 clicks, pos 69.0; queries above. Site 76 clicks, 22.1K impr, pos 54.4 (post-drop level).
- Check on: Jan 13 (early), Jan 27 2027 (verdict). Check the Status Dashboard for the January 2027 core update first.
- Result:
- Verdict:
- Lesson:

### T-20261229-1 · Self-worth verses: plain "What does the Bible say about self-worth?" lead, 5 visible questions, description, 2 links in · SEO agent
- Change: /verses/bible-verses-about-self-worth/ lead now answers the search in the BSB (Genesis 1:27, Luke 12:7 with who Jesus was speaking to). New "Questions about self-worth" section (visible H3s, answer and verse in the first sentence): What does the Bible say about my worth? (Luke 12:6–7 with 12:1 and 12:4, Matthew 6:26, link to /bsb/luke/12/); What does "fearfully and wonderfully made" mean? (Psalm 139:13–14, "fearfully" as awe labelled "many readers take", links to /verses/psalm-139-14/ and /bsb/psalms/139/); Is self-worth the same as pride? (Romans 12:3, 1 Samuel 16:7 with its setting, link to pride verses); What if I feel worthless? (Psalm 34:18, Romans 5:8, a line to talk to someone they trust); How does the KJV say it? (Luke 12:7, Matthew 6:26, Psalm 139:14). Meta/og/Article description now opens "What does the Bible say about self-worth?" (152 chars). Byline and dateModified Dec 29. Links in: "Bible verses about self-worth →" buttons on /verses/psalm-139-14/ and /devotional/luke-12-7/ (neither linked to it before). Title, H1 and the 10 verses unchanged. No FAQPage markup. Every quote copied from the site's /bsb/ and /bible/ pages. Edited in the page HTML.
- Why: Search Console 28 days to Dec 27 (read Dec 29): the page has 33 impressions, 0 clicks, position 47.1; "scripture for self worth" 4 @ 8.0, "scriptures on self worth" 4 @ 53.5, "bible verses about self worth" 3 @ 13.7. Target-4 (verse topic) page with the most striking-distance impressions not in a test or a control. Higher-impression queries were skipped because their pages are in open tests: "noah's ark found 2026" 13 @ 15.7 (T-20261210-1, verdict Jan 7), "audio bible online free" 12 @ 13.8 and "free online audio bible" 11 @ 12.9 (/audio-bible/, T-20261214-1), "how long is the bible audiobook" 5 @ 10.6 (/how-long-does-it-take-to-read-the-bible/, T-20261211-1), the KJV devotional queries (T-20261225-1, -26-1, -27-1 or controls), "apostolic letters" (T-20261228-1), "psalm 46 audio", "luke 12 audio" and "what year was david and goliath" (ChatGPT, T-20261228-2/3).
- Should move: "bible verses about self worth", "scriptures on self worth", "scripture for self worth" and the page's position; first clicks.
- Pages: /verses/bible-verses-about-self-worth/. Control: /verses/bible-verses-about-death/ (139 @ 65.5) and /verses/bible-verses-about-evangelism/ (115 @ 67.2), unchanged. Text and links changed together.
- Baseline (28 days to Dec 27): page 33 impr, 0 clicks, pos 47.1; queries above. Site: 76 clicks, 22K impr, pos 54.4 (post-drop level, 0 clicks Dec 15–27).
- Check on: Jan 12 (early), Jan 26 2027 (verdict). Check the Status Dashboard for the January 2027 core update first.
- Result:
- Verdict:
- Lesson:

### T-20261228-2 · Find passages by topic and listen from a verse · ChatGPT
- Use edition-specific audio titles, descriptions, measured lengths and three timed links per chapter on Psalm 46 and Luke 12 in both readers. Both book indexes offer topic links and a route to the other edition. Keep the existing player, recording, canonical and chapter text.
- Compare search queries “psalm 46 audio” and “luke 12 audio” on the two chapter pairs, separately by edition. Compare with unchanged Psalm 45 and Luke 11, then the whole site. Check clicks, impressions, position and which edition appeared. Do not interpret a change of edition as a net gain.
- Use the Dec 28 SEO_PLAN snapshot through Dec 26 as baseline. Samples are very small. Review Jan 11 and Jan 25, 2027. Results pending.

### T-20261228-3 · The date of David’s fight with Goliath · ChatGPT
- The event page answers the year question, distinguishes the existing timeline estimate from the text in 1 Samuel and links directly to the evidence. The story page remains a separate narrative.
- Compare “what year was david and goliath” and related date queries on the timeline and story URLs together. Compare impressions, clicks and average position against the Dec 28 SEO_PLAN baseline and other timeline entries. Check Jan 11 and Jan 25, 2027. Results pending.

### T-20261228-1 · Apostolic letters: "in the Bible" title, answer-first lead, all 21 letters listed and linked, 4 visible questions, 2 links in · SEO agent
- Change: /bible-timeline/apostolic-letters/ title "Apostolic Letters in the Bible: All 21 Epistles Listed" (was "The apostolic letters (2 Timothy 3): Bible Timeline"); H1 "The apostolic letters in the Bible"; lead now answers the search ("…also called the epistles, are the 21 letters of the New Testament, from Romans to Jude…"); new description (146 chars) naming the groups; new "All 21 apostolic letters" section (13 bearing Paul's name, Hebrews, 7 general letters, each linked to /bsb/<book>/1/); 4 visible questions (how many, with Revelation 1:4 explained; which Paul wrote, Galatians 6:11 BSB+KJV and Romans 16:22; the general letters, labelled church tradition; read aloud, Colossians 4:16 BSB+KJV and 2 Peter 3:15–16). No FAQPage markup (SEO_CHECKS). Byline and dateModified Dec 28. Links in: "More on this chapter" blocks on /bsb/romans/1/ and /bsb/2-timothy/3/. Quotes copied from the site's /bsb/ and /bible/ pages. HTML edit (the timeline generator `_sitebuild/tl_data_c.py` would overwrite it on a full rebuild).
- Why: Search Console 28 days to Dec 26 (read Dec 28): "apostolic letters in the bible" 7 impr, 0 clicks, pos 11.4: the striking-distance query with the most impressions not already in a test or used as a control (mark 11:25 and matthew 5:45 are controls for T-20261227-1). The page said "Twenty-one letters" but never listed them.
- Should move: "apostolic letters in the bible" into the top 10, first clicks; new impressions for "epistles in the bible", "how many letters in the new testament".
- Pages: /bible-timeline/apostolic-letters/. Control: /bible-timeline/jerusalem-council/ and /bible-timeline/paul-to-rome/ (unchanged) and the whole site.
- Baseline (28 days to Dec 26): query 7 impr, 0 clicks, pos 11.4. Site: 76 clicks, 22K impr, pos 54.3 (post-drop level, 0 clicks Dec 15–26).
- Check on: Jan 11 (early), Jan 25 2027 (verdict). Check the Status Dashboard for the January 2027 core update first.
- Result:
- Verdict:
- Lesson:

### T-20261227-5 · New Testament in 90 days page (/new-testament-reading-plan/ + /print/) · traffic agent (TW approved Dec 27)
- Changed: new page with a start-date picker and a one-page printable; See-also links from /bible-reading-plan/, /explore-the-bible/, /lent-reading-plan/, /life-of-jesus/, /verses/new-year-bible-verses/; sitemap. Branch `claude/new-testament-90-days-v5`.
- Should move: GoatCounter visits to /new-testament-reading-plan/ and /print/; then Search Console impressions for "new testament in 90 days" and "new testament reading plan". Baseline 0 (new URL).
- Check on: Jan 10 (early), Jan 31 2027 (verdict). The January 2027 core update may land inside the window.
### T-20261227-4 · Verse of the Day "Read the whole Bible in 2027" card under the verse · traffic agent (TW approved Dec 27)
- Changed: card right under the verse's buttons, linking /bible-reading-plan/ (`newyear-votd-plan`) and /where-to-start-reading-the-bible/ (`newyear-votd-start`); hides itself from Feb 1, 2027. Branch `claude/new-year-entry-points-v3`. The homepage chip (`home-plan-2027`, #39/#40) is ChatGPT's, not part of this test.
- Should move: those two click events, and /bible-reading-plan/ visits with Verse of the Day as referrer, Dec 28 → Jan 10. Baseline: the old "See also" line far down the page had no click event.
- Check on: Jan 3 (early, peak day), Jan 10 2027 (verdict).
### T-20261227-3 · Homepage daily reading and web referral coverage · ChatGPT
- Change on codex/home-reading-discovery-1227. Link directly from the verse card to the full daily reading and retain the date of the displayed verse on network failure. Normalize verified ChatGPT web sources on home, audio, live, BSB and KJV reader entrances. Keep paid and ordinary tags separate.
- Baseline through Dec. 26. Compare daily page visits from home and App Store link clicks by entrance after 7 and 28 complete days. These five entrances previously missed normalized source labels, so any increase in labeled clicks may reflect coverage alone.
- Check for missing or double-counted clicks, preserve internal exclusions, and compare unrelated referral labels. Direct app-to-store referrals remain separate. These website labels cannot establish ad purchases or downloads.
### T-20261227-2 · Reading plans and iPhone discovery · ChatGPT
- Change in PR #39. Keep the established annual URL. Add useful alternate schedules, situation-based reading guides, app information and contextual links. Preserve the existing Mark 8:36 experiment.
- Compare daily verse and KJV daily as a pair, plus the calculator, plan and app entrances. Use an unchanged set of other devotional pages as a directional reference. Avoid causal claims during ranking volatility.
- Baseline in Search Console through Dec 25. Check after 7 and 28 complete days. Evaluate impressions, clicks, engagement, App Store click by source and Apple first-time downloads separately. Don't add app referrals and web clicks together.
- Result pending.

### T-20261227-1 · Mark 8:36: KJV-and-BSB title, "What does Mark 8:36 mean?" in context, 4 visible questions, new description, 2 links in · SEO agent
- Change: /devotional/mark-8-36/ title "Mark 8:36 KJV and BSB: Meaning and Prayer" (was "Mark 8:36 Devotional & Prayer (BSB)"); H1 "Mark 8:36: meaning, devotional and prayer"; new description quoting the KJV words in full (old one was cut off mid-word); a "What does Mark 8:36 mean?" section in context (Mark 8:31–35, BSB quotes) with the reading labelled "many readers"; 4 questions (8:37 and Psalm 49:8; Matthew 16:26 and Luke 9:25; who He spoke to, 8:32–34; the KJV wording); FAQPage data for all 5. Reflection, prayer and verse box unchanged. Links in: a new "More on this chapter" block on /bsb/mark/8/ (the KJV /bible/mark/8/ already linked) and a "Mark 8:36 →" button on /devotional/mark-8-35/. Every quote checked against /bsb/mark/8/, /bible/mark/8/, /bsb/psalms/49/, /bsb/matthew/16/, /bsb/luke/9/. HTML edit (the devotional generator in `_sitebuild/phase1_build.py` would overwrite it on a full rebuild).
- Why: Search Console 28 days to Dec 24 (read Dec 26): "mark 8:36 kjv" 8 impressions, 0 clicks, pos 10.0: the striking-distance query with the most impressions not already in a test. Search Console could not be read today (TW's Chrome not connected), so this uses the Dec 26 read. Same pattern as T-20261225-1 and T-20261226-1.
- Should move: "mark 8:36 kjv" and other Mark 8:36 queries (into the top 10, first clicks).
- Pages: /devotional/mark-8-36/. Control: /devotional/mark-8-35/ (only a link button added), /devotional/mark-11-25/ and "matthew 5 45 kjv" (/devotional/matthew-5-45/, unchanged), and the whole site.
- Baseline (28 days to Dec 24): "mark 8:36 kjv" 8 impr, 0 clicks, pos 10.0. Page totals not read. Site: 76 clicks, 21.9K impr, pos 54.3 (post-drop level).
- Check on: Jan 10 (early), Jan 24 2027 (verdict). Judge with T-20261225-1 and T-20261226-1 against the controls; the January 2027 core update may land inside the window.
- Result:
- Verdict:
- Lesson:

### T-20261226-1 · Mark 12:30: KJV-and-BSB title, "What does Mark 12:30 mean?" in context, 4 visible questions, new description, 2 links in · SEO agent
- Change: /devotional/mark-12-30/ title "Mark 12:30 KJV and BSB: Meaning and Prayer" (was "Mark 12:30 BSB — Verse, Meaning & Prayer", while the description said King James Version); H1 "Mark 12:30: meaning, devotional and prayer"; new description quoting the KJV words; a "What does Mark 12:30 mean?" section in context (Mark 12:28–31, BSB quotes) with the whole-person reading labelled as "many readers"; 4 questions (Deuteronomy 6:4–5 source; the second command and Leviticus 19:18; the scribe's reply 12:33–34; the KJV wording); FAQPage data for all 5. Reflection, prayer and verse box unchanged. Links in: "More on this chapter" on /bsb/mark/12/ (KJV /bible/mark/12/ already linked) and a "Mark 12:30 →" button on /devotional/mark-12-31/. Quotes checked against /bsb/mark/12/, /bible/mark/12/, /bsb/deuteronomy/6/, /bsb/leviticus/19/. HTML edit (the devotional generator in `_sitebuild/phase1_build.py` would overwrite it on a full rebuild).
- Why: Search Console 28 days to Dec 24 (read Dec 26): "mark 12:30 kjv" 11 impressions, 0 clicks, pos 10.8: the striking-distance query with the most impressions not already in a test (luke 10:20 kjv is T-20261225-1, noah's ark T-20261210-1, the audio queries T-20261214-1). Same pattern as T-20261225-1, so the two can be judged together.
- Should move: "mark 12:30 kjv" and other Mark 12:30 queries (position into the top 10, first clicks).
- Pages: /devotional/mark-12-30/. Control: /devotional/mark-12-31/ (only a link button added; 0 impressions in 28 days), /devotional/luke-10-16/ and the whole site.
- Baseline (28 days to Dec 24): page 17 impr, 0 clicks, pos 13.4; "mark 12:30 kjv" 11 impr, 0 clicks, pos 10.8. Site: 76 clicks, 21.9K impr, pos 54.3 (post-drop level: 7 days 295 impr, 0 clicks).
- Check on: Jan 9 (early), Jan 23 2027 (verdict). Judge with T-20261225-1 against the site total.
- Result:
- Verdict:
- Lesson:

### T-20261225-1 · Luke 10:20: KJV-and-BSB title, "What does Luke 10:20 mean?" in context, 4 visible questions, new description, 2 links in · SEO agent
- Change: /devotional/luke-10-20/ title "Luke 10:20 KJV and BSB: Meaning and Prayer" (was "Luke 10:20 Devotional & Prayer (BSB)"); H1 "Luke 10:20: meaning, devotional and prayer"; new description quoting the verse; a "What does Luke 10:20 mean?" section in context (Luke 10:1, 17–19, 21, BSB quotes) labelled as a common reading; 4 questions (who He spoke to; seventy vs seventy-two; "names written in heaven" with Philippians 4:3 and Revelation 21:27; the KJV wording); FAQPage data for all 5. Existing reflection, prayer and verse box unchanged. Links in: "More on this chapter" on /bsb/luke/10/ (KJV /bible/luke/10/ already linked) and a "Luke 10:20 →" button on /devotional/luke-10-16/. Quotes checked against /bsb/luke/10/, /bible/luke/10/, /bsb/philippians/4/, /bsb/revelation-of-john/21/. HTML edit (the devotional generator in `_sitebuild/phase1_build.py` would overwrite it on a full rebuild).
- Why: Search Console 28 days to Dec 22 (read Dec 24): "luke 10:20 kjv" 17 impressions, 0 clicks, pos 10.1, the striking-distance query with the most impressions not already in a test. The page said "(BSB)" in its title while the search asks for the KJV, and had two sentences of text.
- Should move: "luke 10:20 kjv" and other Luke 10:20 queries (position into the top 10, first clicks).
- Pages: /devotional/luke-10-20/. Control: /devotional/luke-10-16/ (only a link button added; read its impressions too) and the whole site.
- Baseline (28 days to Dec 22): "luke 10:20 kjv" 17 impr, 0 clicks, pos 10.1. Page-level numbers not read (Search Console unavailable Dec 25).
- Check on: Jan 8 (early), Jan 22 2027 (verdict). Judge against the site total (post-drop level).
- Result:
- Verdict:
- Lesson:

### T-20261224-1 · Moses and the Red Sea: answer-first BSB intro, context, 6 questions, new description, 2 links in · SEO agent
- Change: /stories/moses-and-the-red-sea/ opens with a complete short answer (Exodus 14), then what came before (Exodus 13:18, the pillar, Moses' words in 14:13-14) and after (14:19-27, the song in 15:1), quoted from the BSB. Fixes two errors in the old intro: a KJV phrase in the BSB text ("The Lord shall fight for you") and "the rescue Israel remembers at every Passover" (Passover recalls the night of the tenth plague, not the crossing). "Common questions" goes from 2 to 6 (where; did Moses part it himself; how long; what Moses said; Red Sea or Sea of Reeds; BSB vs KJV wording); FAQPage data matches. Meta/og description opens "Where does Moses part the Red Sea in the Bible?" (it said "key KJV verses"). Closing line links /bsb/exodus/14/ and /bsb/exodus/15/. New links in from /people-of-the-bible/moses/ and /places-of-the-bible/red-sea/. Title, H1, key verses and audio unchanged. Quotes checked against /bsb/exodus/13–15/ and /bible/exodus/14–15/. Text also in `_sitebuild/stories_data.py`.
- Why: Search Console Dec 16–22: the page has 44 of the site's 244 impressions (pos 57.6) and "moses and the red sea" (6 @ 59.3) leads a cluster of about 30 Red Sea queries; 28 days: 9 Red Sea queries, 44 impr @ 57.1. Biggest cluster worse than 10 with one clear page not in a test, control or broad term. Same treatment as T-20261221-1.
- Should move: Red Sea queries (moses and the red sea, moses parts the red sea, israel crosses the red sea, bible verse where moses parted the red sea) and the page's position.
- Pages: /stories/moses-and-the-red-sea/. Controls: /stories/jonah-and-the-whale/ (7d 52 @ 69.5) and /stories/the-fiery-furnace/ (7d 20 @ 61.1), unchanged. Text and links changed together.
- Baseline (Dec 16–22): page 44 impr, 0 clicks, pos 57.6; site 244 impr, 0 clicks, pos 64.7.
- Check on: Jan 7 (early), Jan 21 2027 (verdict). Judge against controls.
- Result:
- Verdict:
- Lesson:

### T-20261223-1 · Repentance verses: plain "What does the Bible say about repentance of sin?" lead, 5 visible questions, description, 2 links in · SEO agent
- Change: /verses/bible-verses-about-repentance/ lead now answers the search in the BSB (Acts 3:19 with its setting, 1 John 1:9). New "Questions about repentance" section (visible H3s, answer and verse in the first sentence): What is repentance in the Bible? (Acts 26:20, Matthew 3:8 with who was addressed); Is feeling sorry the same as repenting? (2 Corinthians 7:9–10 in context); What is a prayer of repentance? (Psalm 51 heading and 51:10, 2 Samuel 12:13, link to /bsb/psalms/51/ read by Barry Hays); Will God forgive me if I repent? (1 John 1:9, Proverbs 28:13, Luke 15:20, link to /bsb/luke/15/); How does the KJV say it? (2 Corinthians 7:10 and Proverbs 28:13, checked against /bible/). Meta/og/Article description now opens "What does the Bible say about repentance of sin?". New Related-topics links from /verses/bible-verses-about-grace/ and /verses/bible-verses-about-mercy/. Title, H1 and the 10 verses unchanged. Edited in the page HTML (`topics_data.py` still holds the old lead). Every quote copied from the site's /bsb/ and /bible/ pages.
- Why: Search Console could not be read today (Chrome not connected), so this uses the Dec 22 read (data Dec 14–20): "scripture for repentance of sin" 6 impr @ 53.0, the topic query with the most impressions and position worse than 10 that is not in a test, a control or a broad term. Every target-search page (/the-bible-live/, /bsb/, BSB chapters, /audio-bible/, /bible-reading-plan/) is in an open test or a control. SEO_CHECKS 3b (context, checked comparison, BSB audio, questions).
- Should move: "scripture for repentance of sin" and other repentance queries, and the page's position.
- Pages: /verses/bible-verses-about-repentance/. Control: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/. Text and links changed together.
- Baseline: query 6 impr @ 53.0, 0 clicks (Dec 14–20). Page numbers not read (Search Console unavailable Dec 23): take the page's Dec 14–20 row at the next read as the baseline.
- Check on: Jan 6 (early), Jan 20 2027 (verdict). Judge against controls only (post-core-update drop).
- Result:
- Verdict:
- Lesson:

### T-20261222-1 · God's love: "Bible verses about loving God" section, new description, 3 links in · SEO agent
- Change: /verses/bible-verses-about-gods-love/ gets a section `#loving-god` after the 10 verses: a short answer (1 John 4:19) and Deuteronomy 6:5, Matthew 22:37-38, John 14:15 and 1 John 4:20 in the BSB with the KJV under each, plus links to obedience and love verses. The lead gets one line pointing to the section. Meta/og/Article description: "God's love in 10 Bible verses (BSB, KJV alongside), including John 3:16 and Romans 5:8, plus verses about loving God in return, like Deuteronomy 6:5." New links in to `#loving-god` from /verses/bible-verses-about-love/ (lead), /verses/bible-verses-about-obedience/ and /verses/bible-verses-about-worship/ (Related topics). Title, H1 and the 10 verse cards unchanged. Every quote copied from /bsb/ and /bible/ chapter pages (Deut 6, Matt 22, John 14, 1 John 4). Edited in the page HTML only (`_tools/topics_data.py` still holds the old intro). Byline, sitemap lastmod and page hashes set to Dec 22 for the 4 pages.
- Why: Search Console Dec 14–20: "bible verses loving god" 7 @ 63.7, the query with the most impressions worse than 10 not already in a test, control or broad term. 28 days: every query containing "loving god" (18 impr @ 74.8) lands on this page, which only covered God's love for us, not our love for God.
- Should move: "loving god" queries (bible verses loving god, verses about loving god, love god verse) and the page's position.
- Pages: /verses/bible-verses-about-gods-love/. Control: /verses/bible-verses-about-gods-faithfulness/ (23 @ 71.1) and /verses/bible-verses-about-light/ (20 @ 57.4), unchanged.
- Baseline (Dec 14–20): page 35 impr, 0 clicks, pos 75.1; "bible verses loving god" 7 @ 63.7. Site 11 clicks, 1.89K impr, pos 52.7, with only 12–49 impressions a day since Dec 16: compare with the controls.
- Check on: Jan 5 (early), Jan 19 2027 (verdict).
- Result:
- Verdict:
- Lesson:

### T-20261221-2 · Pinterest pins: App Store footer instead of upversebible.com · traffic agent (logged late; TW's change of Dec 20)
- Change: from pack 4 pin 19 (scheduled Dec 22, 10:00 AM ET) every pin's bottom line reads "Free on the App Store · Search “UpVerse Bible”" (was "upversebible.com"). Links, titles and descriptions unchanged. Not a page change.
- Why: TW's rule, Dec 20. Logged so we know what it does to website visits.
- Should move: App Store search downloads (up); outbound clicks and pack visits may fall, because the footer no longer names the site.
- Compare: pack 4 pins 19–36 (new footer, Dec 22–30) with pack 4 pins 1–18 (old footer; same templates), outbound clicks per impression in Pinterest Analytics, each pin at 28 days old. The topics differ and the later pins run over Christmas, so treat a small gap as noise.
- Baseline: unavailable (no per-pin Pinterest numbers read in this run). Whoever next opens Pinterest Analytics: log impressions, saves and outbound clicks for pins 1–18.
- Check on: Jan 19, 2027 (early; pin 19 reaches 28 days), Jan 27 (verdict; pin 36 reaches 28 days).
- Result:
- Verdict:
- Lesson:

### T-20261221-1 · Peter walks on water: answer-first intro, context, 6 questions, new description, 3 links in · SEO agent
- Change: /stories/peter-walks-on-water/ opens with the reference (Matthew 14:22-33) and a complete short answer, then what came just before and after, quoted from the BSB. "Common questions" goes from 2 to 6 (where the scripture is and what Mark 6 and John 6 leave out; why Peter sank; whether he really walked; what he said; the time of night; BSB vs KJV wording), now BSB-first; the existing FAQPage data matches the visible text. Meta/og description opens "Where does Peter walk on water in the Bible?" (it said "key KJV verses"). New links in from /people-of-the-bible/peter/, /life-of-jesus/miracles/walking-on-water/ and /devotional/matthew-14-27/. Title, H1, verse block and audio unchanged. Every quote checked against /bsb/matthew/14/, /bsb/mark/6/, /bsb/john/6/ and /bible/matthew/14/. Story text also in `_sitebuild/stories_data.py`; the 3 links are in the page HTML only.
- Why: Search Console Dec 13–19: "peter walked on water scripture" 6 @ 41.0 and "peter walks on water verse" 4 @ 66.2, the biggest cluster worse than 10 with one clear page and not in a test, control or broad term. Story pages are also among the few still shown after the Dec 15–16 drop.
- Should move: those two queries and the page.
- Pages: /stories/peter-walks-on-water/. Control: /stories/the-fiery-furnace/ (31 @ 49.4) and /stories/jonah-and-the-whale/ (28 @ 63.1), unchanged. Text and links changed together.
- Baseline (Dec 13–19): page 23 impr, 0 clicks, pos 48.0. Site 15 clicks, 3.71K impr, pos 53.2, **but only 12–49 impressions a day since Dec 16**, so compare with the controls, not the site.
- Check on: Jan 4 (early), Jan 18 2027 (verdict).
- Result:
- Verdict:
- Lesson:

### T-20261220-1 · Psalm 46:10: answer-first commentary, context and 5 visible questions, new description, 2 links in · SEO agent
- Change: /verses/psalm-46-10/ commentary (was 2 sentences) now answers "what does Psalm 46:10 mean" first with Psalm 46:9 quoted in the BSB, then visible H3s: Psalm 46:10 in context (heading, 46:1, 46:2–6, 46:8, refrain 46:7/11), Who is speaking, What does "be still" mean (Hebrew rapha; NASB "Cease striving"), What comes after "Be still and know that I am God" (46:10b, 46:11), How does the KJV say it (heathen/nations, in/over the earth). "Hear Psalm 46" button and a new listen line now go to the BSB chapter read by Barry Hays (/bsb/psalms/46/; was the KJV page). Meta/og description: "What does Psalm 46:10 mean? “Be still and know that I am God” in context: who is speaking, what “be still” means, and the BSB beside the KJV, with audio." New links from the Related topics of /verses/bible-verses-about-rest/ and /verses/bible-verses-about-stress/. Title, H1 and verse block unchanged. Edited in the page HTML (`make_verse_pages.py` still holds the old 2-sentence context). Every quote checked against /bsb/psalms/46/ and the page's KJV block. Sitemap lastmod, page hashes and byline dates set to Dec 20 for the 3 pages only.
- Why: Search Console Dec 12–18: the Psalm 46:10 cluster ("psalms 46 10" 8 @ 39.4, "psalm 46:10" 7 @ 50.9, "psalms 46" 6 @ 40.7) is the biggest verse query group with position worse than 10 not already in a test or control; 28 days: /verses/psalm-46-10/ 39 impr @ 50.7 while the KJV chapter /bible/psalms/46/ outranks it (32 @ 35.4). SEO_CHECKS 3b (context, checked comparison, misreading, questions).
- Should move: the Psalm 46:10 queries and the page's position; ideally the verse page overtakes the chapter page for them.
- Pages: /verses/psalm-46-10/. Control: /verses/matthew-6-33/ and /verses/hebrews-11-1/ (same builder, same 2-sentence commentary, unchanged).
- Baseline: page 28 days (Dec 2–18) 39 impr, 0 clicks, pos 50.7; queries as above (Dec 12–18). Site Dec 12–18: 23 clicks, 5.68K impr, pos 53.0.
- Check on: Jan 3 (early), Jan 17 2027 (verdict). Check the Status Dashboard for the December core update first.
- Result:
- Verdict:
- Lesson:
### T-20261219-1 · Spiritual warfare verses: plain "What does the Bible say about spiritual warfare?" intro, description, 3 links in · SEO agent
- Change: /verses/bible-verses-about-spiritual-warfare/ lead now answers the search in the BSB (it paraphrased the KJV: "wrestle not", "whole armour"): Ephesians 6:12 and 6:11 quoted, the passage's context (end of the letter, Paul "an ambassador in chains", 6:20; armor joined to prayer, 6:18), James 4:7, and a link to the full armor-of-God passage page. Meta/og/Article description now opens "What does the Bible say about spiritual warfare?". New links to it from /verses/bible-verses-about-temptation/ (related topics), /verses/bible-verses-about-protection/ (lead) and /verses/ephesians-6-10-18/ (commentary). Title, H1 and verses unchanged. Edited in the page HTML (as T-20261217-1; `topics_data.py` still holds the old lead).
- Why: Search Console Dec 11–17: "scriptures about spiritual warfare in the bible" 10 impr @ 45.1, the topic-verse query with the most impressions and position worse than 10 that isn't in a test, a control or a broad term (psalm 23, 14 @ 39.7, lands mostly on chapter pages).
- Should move: "scriptures about spiritual warfare in the bible" and the page.
- Pages: /verses/bible-verses-about-spiritual-warfare/. Control: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/. Text and links changed together.
- Baseline (Dec 11–17): page 38 impr, pos 56.8, 0 clicks; query 10 impr @ 45.1, 0 clicks.
- Check on: Jan 2 (early), Jan 16 2027 (verdict).
- Result:
- Verdict:
- Lesson:
### T-20261218-1 · Prayer for forgiveness: answer-first intro (BSB), new description, 4 visible questions · SEO agent
- Change: description now "A short prayer for forgiveness you can pray today, the prayers for mercy the Bible itself records (Psalm 51, Luke 18:13), and BSB verses with the KJV alongside." (was "...with King James verses about God's mercy"). First paragraph says what the page gives, then quotes 1 John 1:9 in the BSB (was the KJV). New visible section "Questions about praying for forgiveness" (no FAQPage markup): Is there a prayer for forgiveness in the Bible? (Psalm 51 with its heading, link to 2 Samuel 12 and the BSB audio), What is the shortest prayer for forgiveness? (Luke 18:13-14), Will God forgive me? (1 John 1:9, Psalm 103:12), Do I have to forgive others to be forgiven? (Matthew 6:14-15 after the Lord's Prayer, link to /prayers/the-lords-prayer/). Every quote checked against the site's own BSB files. Title and H1 unchanged. Builder: `_sitebuild/prayers_data.py` (PRAYER_QUESTIONS) + `prayer_build.py`.
- Why: "prayer for forgiveness" is the target-type query with the most impressions not already under a test (Dec 10–16: 10 impr, pos 47.3; plus "prayer for forgiveness in the bible" 7 / 32.9, "prayer of forgiveness" 5 / 37.2, "prayers for forgiveness" 5 / 40.0, "forgiveness prayer" 3 / 21.7). SEO_CHECKS 3b: information gain (passage context, BSB audio) and the questions behind the search.
- Should move: position and impressions for the forgiveness-prayer queries; page position.
- Pages: /prayers/prayer-for-forgiveness/. Control: /prayers/the-lords-prayer/ (81 impr, pos 64.5, unchanged except it gains no link) and /verses/bible-verses-about-forgiveness/ (24 impr, pos 43.5, unchanged).
- Baseline (Dec 10–16): page 68 impr, 0 clicks, pos 42.1. Site 11.5K impr, pos 53.3.
- Check on: Jan 1 (early), Jan 15 2027 (verdict). Check the Status Dashboard for the December core update before judging.
- Result:
- Verdict:
- Lesson:

### T-20261217-2 · The Bible, Live wording and phone tile (accuracy) · SEO agent
- Change: 25 single-verse pages now say The Bible, Live "plays the whole Berean Standard Bible aloud 24/7, read by Barry Hays" (was the KJV, AI voice). 11 topic intros open "Bible verses…" (was "King James verses…"; the fear page now quotes Isaiah 41:10 in the BSB). The 4 comparison pages list both versions and who reads each. /the-bible-live/ "Reading now" tile wraps long chapter names. Builders updated: `make_verse_pages.py`, `make_compare_pages.py`, `bsb_default.py`, `bible_live_page.py`. Titles, descriptions and H1s unchanged.
- Why: traffic agent's handoff (SEO_PLAN Next #8).
- Should move: nothing expected (accuracy and phone layout). Watch that KJV-worded queries on these pages don't drop.
- Pages: 25 verse, 11 topic, 4 comparison, /the-bible-live/ (layout only, so T-20261211-2 stays valid). Control: the two topic controls.
- Baseline (Dec 9–15): site 14.4K impr, pos 54.5.
- Check on: Dec 31 (early), Jan 14 2027 (verdict).
- Result: early look Dec 31 (28 days to Dec 29): no measurable effect, as expected for an accuracy change. Site 76 clicks, 22.2K impr, pos 54.5, at the post-drop level since Dec 15. KJV-worded queries on these pages not checked one by one today. Verdict at Jan 14.
- Verdict:
- Lesson:

### T-20261217-1 · Gossip verses: plain "What does the Bible say about gossip?" intro, description, 3 links in · SEO agent
- Change: /verses/bible-verses-about-gossip/ lead paragraph now answers the search with four short BSB quotes from the page itself (Proverbs 16:28, 11:13, 26:20; Ephesians 4:29). Meta/og/Article description now opens "What does the Bible say about gossip?". New links to it from the friendship, lying and anger topic pages (only /verses/ and the words page linked to it before). Title, H1 and verses unchanged. Edited in the page HTML.
- Why: Search Console Dec 9–15: "bible verses about gossip" 14 impr @ 40.9, the topic-verse query with the most impressions and position worse than 10 that isn't in a test or a control.
- Should move: "bible verses about gossip", "gossip in the bible kjv" (4 @ 28.8), "bible scriptures about gossip" (3 @ 53.3), and the page.
- Pages: /verses/bible-verses-about-gossip/. Control: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/. Text and links changed together, so a win can't be split between the two.
- Baseline (Dec 9–15): page 49 impr, pos 52.8, 0 clicks; queries above, 0 clicks.
- Check on: Dec 31 (early), Jan 14 2027 (verdict).
- Result: early look Dec 31 (28 days to Dec 29): page 54 impr, 0 clicks, pos 54.5 (baseline 49 / 0 / 52.8). Controls: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/ not re-read today. Flat, inside the Dec 15 site-wide drop: too early. Verdict at Jan 14.
- Verdict:
- Lesson:

### T-20261216-4 · Lent reading plan page · Claude (interactive, TW approved)
- Change: new /lent-reading-plan/ and /lent-reading-plan/print/ (noindex), built by `_tools/lent_page.py`; "See also" links from 7 pages; in the sitemap.
- Why: seasonal searches need a page indexed weeks before Ash Wednesday (Feb 10, 2027).
- Should move: impressions and clicks for "lent reading plan", "lent bible reading plan 2027", "40 day lent reading plan", "lent reading plan printable"; Pinterest visits once Lent pins point here.
- Pages: /lent-reading-plan/. Control: /verses/bible-verses-about-fasting/.
- Baseline: 0 (new page).
- Check on: Feb 3 (early), Mar 3, 2027 (verdict)
- Result:
- Verdict:
- Lesson:

### T-20261216-3 · App button right under the verse on Verse of the Day · Claude (interactive, TW)
- Change: /verse-of-the-day/ gets "Get a daily verse on iPhone" (App Store) directly under the verse, before the devotional; hidden on Android. Builder: `_sitebuild/phase1_build.py`. Title, description, H1 and verse unchanged.
- Why: the page brings 24 of the site's 44 Google clicks (Dec 8-14), and the whole site had 0 App Store clicks in GoatCounter Dec 9-16.
- Should move: GoatCounter events `votd-app-button` and `appstore-click-verse-of-the-day`; App Store Connect campaign `web-verse-of-the-day`.
- Pages: /verse-of-the-day/. Control: /audio-bible/ (button position unchanged).
- Baseline: 0 App Store clicks from this page since tracking began (Nov 27-Dec 16); 26 visits Dec 9-16.
- Check on: Dec 30 (+14), Jan 13 (+28)
- Result: Early look Dec 30 (Search Console only; 28 days to Dec 28): /verse-of-the-day/ 971 impr, 38 clicks, pos 76.8 (Dec 29 read: 955 / 38 / 76.6). No Google clicks since Dec 15 site-wide. GoatCounter events and App Store Connect campaign were not read in this run (unavailable to the SEO task), so the metric the test is about is still unread. Too little data; verdict Jan 13 needs GoatCounter `votd-app-button`.
- Verdict:
- Lesson:

### T-20261216-2 · BSB wording on 130 topic pages (accuracy) · SEO agent
- Change: 130 BSB-first /verses/ topic pages no longer call themselves KJV: list header "N passages · Berean Standard Bible", intro "(KJV)" → "(BSB, with the KJV alongside)", meta/og/Article description "from the King James Version" → "in the BSB with the KJV alongside", related link "The Bible, Live: the BSB read aloud 24/7". Same rule added to `_sitebuild/bsb_default.py`. Titles, H1s, verses and "Updated" dates unchanged.
- Why: traffic agent's handoff (SEO_PLAN Next #5); the pages show the BSB first.
- Should move: nothing expected (accuracy). Watch that KJV-worded queries on these pages don't drop.
- Pages: 130 topic pages. Control: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/ (left as they were).
- Baseline (Dec 8–14): site 16.2K impr, pos 54.9; /verses/bible-verses-about-unity/ 128 @ 72.3, /joy/ 118 @ 68.8, /gods-love/ 178 @ 79.8.
- Check on: Dec 30 (early), Jan 13 2027 (verdict).
- Result: Early look Dec 30 (28 days to Dec 28): /unity/ 129 @ 72.4 (baseline 128 @ 72.3), /joy/ 119 @ 68.6 (118 @ 68.8), /gods-love/ 187 @ 79.8 (178 @ 79.8); controls death 139 @ 65.5, evangelism 115 @ 67.2. No drop on the changed pages relative to the controls. Flat; the window sits inside the Dec 15 site-wide drop. Too early.
- Verdict:
- Lesson:

### T-20261216-1 · Jesus verses: plain "What does the Bible say about Jesus?" intro, BSB description, 3 links in · SEO agent
- Change: /verses/bible-verses-about-jesus/ lead paragraph now answers the search with four short BSB quotes from the page itself (John 1:14, John 14:6, Isaiah 9:6, Hebrews 13:8). Meta/og/Article description now "What does the Bible say about Jesus? 10 verses in the BSB with the KJV alongside…". New links to it from /life-of-jesus/, /prophecies-about-jesus/ and /verses/bible-verses-about-salvation/ (only 5 pages linked to it before). Title, H1 and verses unchanged. Edited in the page HTML.
- Why: Search Console Dec 8–14: "scripture jesus" 20 impr @ 64.0, the target-category query with the most impressions and position worse than 10 that isn't in a test or a control. Same cluster: "jesus verses" 13 @ 48.9, "jesus verses in the bible" 11 @ 33.5, "jesus bible verses" 11 @ 40.8, "scripture about jesus" 11 @ 56.9.
- Should move: position/impressions for those five queries and the page.
- Pages: /verses/bible-verses-about-jesus/. Control: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/. Text and links changed together, so a win can't be split between the two. Christmas can lift searches about Jesus: compare with /prophecies-about-jesus/ and the whole site.
- Baseline (Dec 8–14): page 169 impr, pos 54.1, 0 clicks; queries above, 0 clicks.
- Check on: Dec 30 (early), Jan 13 2027 (verdict).
- Result: Early look Dec 30 (28 days to Dec 28): page 175 impr, 0 clicks, pos 54.1 (baseline Dec 8–14: 169 / 0 / 54.1); "scripture jesus" 21 @ 64.0 (20 @ 64.0). Controls death 139 @ 65.5, evangelism 115 @ 67.2; /prophecies-about-jesus/ 158 @ 77.1. Flat. Too early (post-drop window).
- Verdict:
- Lesson:

### T-20261215-1 · Heart verses: plain "What does the Bible say about the heart?" intro, BSB description, 3 links in · SEO agent
- Change: /verses/bible-verses-about-the-heart/ lead paragraph now answers the search with four short BSB quotes from the page itself (Proverbs 4:23, Jeremiah 17:9, Ezekiel 36:26, 1 Samuel 16:7); it said "(KJV)" although the page is BSB-first. Meta/og/Article description now "What does the Bible say about the heart? 10 verses in the BSB with the KJV alongside…" (was "from the King James Version"); list header says Berean Standard Bible. New links to it from /verses/bible-verses-about-broken-heart/, /verses/bible-verses-about-repentance/ and /verses/psalm-37-4/ (only 5 pages linked to it before). Title, H1 and verses unchanged. Edited in the page HTML.
- Why: Search Console Dec 7–13: "bible verses about the heart" 14 impressions, position 53.6, 0 clicks: the target-category query with the most impressions and position worse than 10 that isn't already in a test ("bible verses about death", 24 impr, is a control page for T-20261213-1 and stays unchanged until Jan 10).
- Should move: position/impressions for "bible verses about the heart", "what does the bible say about the heart".
- Pages: /verses/bible-verses-about-the-heart/. Control: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/. Text and links changed together, so a win can't be split between the two.
- Baseline (Dec 7–13): query 14 impr, pos 53.6, 0 clicks; page 39 impr, pos 58.5, 0 clicks.
- Check on: Dec 29 (early), Jan 12 2027 (verdict).
- Result: Early look Dec 29 (28 days to Dec 27): page 47 impr, 0 clicks, pos 59.2 (baseline Dec 7–13: 39 / 0 / 58.5); "bible verses about the heart" 15 @ 53.0 (was 14 @ 53.6). Controls: death 139 @ 65.5, evangelism 115 @ 67.2. Flat; inside the core update and the Dec 15–16 drop. Too early.
- Verdict:
- Lesson:

### T-20261214-1 · Audio Bible hub: "Free Audio Bible Online" H1 + plain answer first paragraph · SEO agent
- Change: /audio-bible/ opening only: H1 "Listen to the Bible" → "Free Audio Bible Online"; lead paragraph now answers the search ("Listen to the whole Bible free online, all 1,189 chapters, right here in your browser. No app, no account and no ads. Barry Hays reads the Berean Standard Bible (BSB) by default, or you can choose the King James Version (KJV)…"). Title, description and the rest of the page unchanged. Edited in the page HTML (`_sitebuild/phase1_build.py` still has the old KJV-era text; the live page was post-processed since).
- Why: Search Console Dec 6–12: "audio bible online free" 8 impr, pos 15.5, 1 click: the target query (BSB/audio, target 2) with the most impressions and position worse than 10. Same cluster: "free online audio bible" 4 @ 18.2, "free audio bible" 4 @ 28.2, "free audio bible online" 4 @ 7.8. The page (140 impr, pos 23.6) had no "audio Bible" wording in its H1 or first paragraph.
- Should move: position/clicks for "audio bible online free", "free audio bible", "free online audio bible", "free audio bible online"; page /audio-bible/ position and clicks.
- Pages: /audio-bible/. Control: /bible-reading-plan/ (33 impr, pos 26.6, unchanged) and the whole site.
- Baseline (Dec 6–12): query "audio bible online free" 8 impr, pos 15.5, 1 click; page /audio-bible/ 140 impr, pos 23.6, 2 clicks. Site 16.7K impr, pos 54.5.
- Check on: Dec 28 (early), Jan 11 2027 (verdict). December spam update window (Dec 8–22): check the Status Dashboard before judging.
- Result: Early look Dec 29 (due Dec 28; 28 days to Dec 27): /audio-bible/ 259 impr, 4 clicks, pos 27.3 (baseline Dec 6–12: 140 / 2 / 23.6); "audio bible online free" 12 @ 13.8, 1 click (was 8 @ 15.5, 1); "free online audio bible" 11 @ 12.9 (was 4 @ 18.2); "free audio bible online" 4 @ 7.8; "free audio bible" 6 @ 32.0. Control /bible-reading-plan/ 63 @ 23.6, 3 clicks (was 33 @ 26.6). Query positions a little better, page position a little worse, all inside the drop. Too early.
- Verdict:
- Lesson:

### T-20261213-1 · Marriage verses: plain "What does the Bible say about marriage?" intro + BSB description · SEO agent
- Change: /verses/bible-verses-about-marriage/ lead paragraph now answers the search ("What does the Bible say about marriage? It begins in Genesis, where a man and his wife "become one flesh" (Genesis 2:24)… Here are 8 passages in the Berean Standard Bible (BSB), with the King James Version alongside…"; was "King James verses about marriage, love between husband and wife, and keeping a covenant."). Meta/og description now "What does the Bible say about marriage? 8 verses in the BSB with the KJV alongside…" (was "…from the King James Version…", wrong since the page went BSB-first). Title, H1 and verses unchanged. Quotes copied from the page's own BSB text. Edited in the page HTML (the topic generator `_sitebuild/site.py` predates the BSB post-processing; its KJV wording is plan Next #5).
- Why: Search Console Dec 5–11: "bible verses about marriage" 17 impressions, average position 84.6, 0 clicks: the target-category (verse pages) query with the most impressions and position worse than 10 (tied with "prayer for forgiveness", not a target category). 201 site pages already link to it, so internal links were not the gap.
- Should move: position/impressions for "bible verses about marriage", "what does the bible say about marriage".
- Pages: /verses/bible-verses-about-marriage/. Control: /verses/bible-verses-about-death/ and /verses/bible-verses-about-evangelism/ (13 impr each, pos ~73, unchanged).
- Baseline: query 17 impr, pos 84.6, 0 clicks (Dec 5–11).
- Check on: Dec 27 (early), Jan 10 2027 (verdict). December spam update rolling out since Dec 8 and a December core update is preannounced: check the Status Dashboard before judging.
- Result: Early look Dec 29 (due Dec 27; 28 days to Dec 27): page 140 impr, 0 clicks, pos 63.2; "bible verses about marriage" 21 @ 84.9 (baseline 17 @ 84.6). Controls death 139 @ 65.5, evangelism 115 @ 67.2. Flat. Too early.
  - Early look Dec 28 (28 days to Dec 26): page 140 impr, 0 clicks, pos 63.2; "bible verses about marriage" 21 impr, 0 clicks. Whole window sits inside the December core update and the Dec 15 site-wide drop; too little data, judge Jan 10 against the controls.
- Verdict:
- Lesson:

### T-20261212-1 · BSB hub: plain "BSB audio Bible" first paragraph · SEO agent
- Change: /bsb/ lead paragraph now opens "The Berean Standard Bible (BSB) audio Bible, free in your browser: all 66 books and 1,189 chapters, read aloud by Barry Hays, with each word highlighted as he reads…" and links to /the-bible-live/ (was "Choose a book, then a chapter. Every chapter is read aloud by Barry Hays."). Title, H1 and description unchanged. Also in `_tools/bsb_reader.py`.
- Why: SEO_PLAN Next #2. Search Console (Dec 4–10): 67 /bsb/ chapter pages had 118 impressions, 0 clicks, weighted position 31.7; /bsb/ hub itself had no impressions and no BSB/Berean query has shown yet. The hub never said "BSB audio Bible" in its text.
- Should move: impressions/position for "BSB audio Bible", "Berean Standard Bible audio" and impressions for /bsb/.
- Pages: /bsb/. Control: /bible/ (KJV hub, unchanged) and the /bsb/ chapter pages (unchanged).
- Baseline: /bsb/ 0 impressions; BSB/Berean queries 0 impressions; /bsb/ chapter pages 118 impr, 0 clicks, pos 31.7 (Search Console Dec 4–10).
- Check on: Dec 26 (early), Jan 9 2027 (verdict)
- Result:
  - Early look Dec 28 (28 days to Dec 26): /bsb/ 2 impr, pos 25.0, 0 clicks; still no BSB or Berean query with impressions. Too little data (post-drop); judge Jan 9; if still nothing, consider the title (SEO_PLAN Next #2).
- Verdict:
- Lesson:

### T-20261211-2 · The Bible, Live: "24/7 live audio Bible" title + internal links · Claude (interactive, TW)
- Change: /the-bible-live/ title "Listen to the Bible Live, 24/7 | UpVerse" → "24/7 Live Audio Bible, Free Online | The Bible, Live"; meta/og description now opens "A free 24/7 live audio Bible…". New "The Bible, Live (24/7 audio Bible)" links on /bible-reading-plan/, /bible-reading-time-calculator/ and /how-long-does-it-take-to-read-the-bible/ (generators `_tools/extra_pages.py`, `_tools/reading_time_pages.py` updated too). Branch claude/bible-live-seo.
- Why: page sits ~10.1 avg position (13 impressions, 0 clicks, Dec 3–9) with no impressions yet on the target searches; titles that match the query wording and more internal links are the standard first lever. Visible FAQ + FAQPage and app links were already on the page.
- Should move: impressions/position for "24/7 audio Bible", "live audio Bible", "Bible read aloud 24/7", "Bible livestream"; page clicks.
- Pages: /the-bible-live/ (+3 linking pages). Control: /audio-bible/ (unchanged).
- Baseline: /the-bible-live/ pos 10.1, 13 impressions, 0 clicks (Search Console Dec 3–9); target queries 0 impressions.
- Check on: Dec 25 (early), Jan 8 2027 (verdict)
- Result: early look Dec 25 not possible (Search Console unavailable, Chrome not connected). Last read Dec 24 (28 days to Dec 22): page pos 9.3, 38 impr, 0 clicks; target queries still 0 impressions; control /audio-bible/ 23.5, 220 impr, 4 clicks. Read again next run.
- Verdict:
- Lesson:

### T-20261211-1 · Reading-time page: "How long does it take to listen to the whole Bible?" · SEO agent
- Change: added a short visible FAQ (and a second FAQPage question) to /how-long-does-it-take-to-read-the-bible/: about 86 hours for the BSB read by Barry Hays (85 h 35 min; OT 65 h 1 min, NT 20 h 34 min, summed from the 1,189 chapter lengths in the-bible-live/bsb/data.json), 101 h 52 min for the KJV (Michael), ~14 min a day for a year; links to /bsb/genesis/1/ and /the-bible-live/. Also in `_tools/reading_time_pages.py` (listen_faq) so a rebuild keeps it.
- Why: Search Console (data Dec 3–9): the page had 49 impressions, 0 clicks, average position 35.6; listening queries sat low: "how long does it take to listen to the bible" 4 impr pos 50.8, "how long is the bible audiobook" 2 impr pos 11.0. The page only mentioned KJV audio in passing and never answered the listening question directly, nor mentioned the BSB audio.
- Should move: position and impressions for "how long does it take to listen to the bible", "how long is the bible audiobook", "how long will it take to read the bible" (3 impr, pos 66.0) on this page
- Pages: changed /how-long-does-it-take-to-read-the-bible/; control /bible-reading-time-calculator/ (168 impr, pos 7.4), unchanged
- Baseline: page 49 impr, 0 clicks, pos 35.6 (Dec 3–9, all data)
- Check on: Dec 25 (early look) and Jan 8, 2027 (verdict). Seasonal: "read the Bible in a year" searches rise late Dec, so compare against the control page and the whole site.
- Result: early look Dec 25 not possible (Search Console unavailable). Last read Dec 24 (28 days to Dec 22): page 70 impr, 0 clicks, pos 34.1 (baseline 49 / 0 / 35.6); "how long does it take to listen to the bible" 4 @ 50.8 (unchanged), "how long is the bible audiobook" 5 @ 10.6 (was 2 @ 11.0); control calculator 267 @ 7.8 (was 168 @ 7.4). Flat against the control. Read again next run.
- Verdict:
- Lesson:

### T-20261210-1 · Noah's Ark story → investigation: FAQ + internal link · SEO agent
- Change: added the FAQ "Has Noah's Ark been found?" (plain answer: not as of today; Durupınar still studied; lab results expected early 2027) to /stories/noahs-ark/, visible and in its FAQPage data, with a link to /biblical-archaeology/noahs-ark-discovery/ (commit: this one)
- Why: Search Console 28 days (data starts Dec 2): the investigation page had 98 impressions, 1 click, average position 10.4, just off page 1. The story page, which Google already shows for Noah searches, didn't link to it.
- Should move: "noah's ark found" (5 impr, pos 60.8), "did they find noah's ark 2026" (4, 17.5), "noah's ark found 2026" (11, 9.5): position and clicks for /biblical-archaeology/noahs-ark-discovery/; impressions for /stories/noahs-ark/
- Pages: changed /stories/noahs-ark/ (link source) and target /biblical-archaeology/noahs-ark-discovery/ (unchanged itself); control /biblical-archaeology/dead-sea-scrolls/ (12 impr, pos 40.8), unchanged
- Baseline: investigation page 98 impr, 1 click, pos 10.4 (28 days to Dec 10 read, data from Dec 2)
- Check on: Dec 24 (early look) and Jan 7, 2027 (verdict)
- Result: early look Dec 24 (28 days to Dec 22): investigation page 122 impr, 1 click, pos 10.1 (baseline 98 / 1 / 10.4); "noah's ark found 2026" 13 @ 15.7 (was 11 @ 9.5), "noah's ark found" 15 @ 56.5 (was 5 @ 60.8). Control /biblical-archaeology/dead-sea-scrolls/ 16 @ 41.7 (was 12 @ 40.8). Flat, inside the core update and the Dec 15–16 drop; /stories/noahs-ark/ 7d 6 @ 57.7. Too early.
- Verdict:
- Lesson:


## Closed tests
(none yet)

## 2026-12-13 · Claude (TW: "make any fixes needed now") · titles and descriptions Google was cutting
- **Change:** 15 titles shortened so Google shows them in full (≤ 66 characters before " | UpVerse Bible"): 9 prophecy pages ("X: Isaiah 53:12 Prophecy"), 3 archaeology pages, Life of Jesus, Messianic Prophecies, Prophecy of the Future, Galilee. 16 meta descriptions cut to under 155 characters (de/es/fr/pt audio/online/reading-plan pages, Bible Gateway/Dwell alternatives, Water into wine, Story of Eternity). Builders updated so rebuilds keep the new versions.
- **Should move:** CTR on those URLs. **Check:** 2027-01-10. If clicks fall while impressions hold, restore the old title or description from git.
