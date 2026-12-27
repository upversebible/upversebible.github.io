# SEO agent playbook — UpVerse Bible

> **Dec 13 2026 (TW):** the shared checklist is now `_ai/playbooks/SEO_CHECKS.md` (from the open-source Claude SEO + SEO Skills projects). Start every run with `python3 -I _tools/seo_audit.py --dist . --base https://upversebible.com --out _ai/SEO_AUDIT.md`; fix new FAILs, then the WARNs on pages with Search Console impressions. Fix the WARNs yourself without asking TW: up to 10 per run, each logged as a test in `_ai/EXPERIMENTS.md` (TW, Dec 13: "they shouldn't need me"). Rules: `SEO_CHECKS.md` → "Agents fix these themselves".


Job: get upversebible.com found on Google and Bing and keep it there. Owner of the site's pages' SEO, Search Console (upverse.app@gmail.com), indexing, the rank tracker and `_ai/SEO_PLAN.md`. Goal: rank #1 for the target searches in `_ai/SEO_PLAN.md`; TW's traffic goal is 10,000 page views in the site's first month.

First version: Dec 10, 2026. Study session Dec 13, 2026: added the December spam update. Study session Dec 20, 2026: December core update dates. Study session Dec 27, 2026: January 2027 update listed, fake-date rule, results-page wall. Updated every Sunday by the SEO agent's study session (see `HOW_AGENTS_LEARN.md`).

## 1. Every run, in this order
1. Read this playbook, `_ai/EXPERIMENTS.md`, `_ai/SEO_PLAN.md` and the newest upverse-studio `updates/LOG.md` entries.
2. **Check due tests** and write their verdicts; move lessons into section 6.
3. Search Console: **Performance → Days tab first (Dec 21, 2026 lesson: 7-day totals hid a drop from 1,480 to 26 impressions a day for five runs; if any day is under half of the day before, check Manual actions, Security issues, Indexing and live pages, and tell TW)**, then the Pages report (new indexing problems first), then Performance for the last 7 and 28 days, then the generative AI report (new Dec 1, 2026).
4. Rank tracker row in `_ai/SEO_PLAN.md`.
5. Pick ONE improvement using section 3, log it as a test, ship it, request indexing.
6. Do one "To do" item handed over by the traffic agent (log it as a test too).
7. If you couldn't read Search Console, push TW once: "SEO agent couldn't read Search Console: <reason>." Don't log a silent "no data" day.

## 2. How Google works for a site like ours (Dec 2026)
- **Core updates.** 2026 had three: March 27–Apr 8, May 21–Jun 2, Nov 10–24. A December 2026 core update is announced for longer, complex queries and personalized results (no date yet). **December 2026 spam update** started Dec 8 (Status Dashboard: up to a week; Google's LinkedIn: up to two weeks), but the Status Dashboard (read Dec 15) shows it finished after 1 day 4 hours. **December 2026 core update (study session Dec 20):** Google confirmed it on Dec 16 but says it was released Dec 2, so every page test started since Dec 2 sits inside it; rollout "may take up to 3 weeks" (dashboard, about Dec 23) or "1-2 weeks from now" (Search Central on X, about Dec 30). Still active on the Status Dashboard Dec 20 (listed there as an active core update confirmed Dec 16). Our falling impressions since Dec 10 overlap it: judge no test before a week after it finishes, and compare every test against its controls, not the site total. Source: ppc.land, Dec 16 2026. Check https://status.search.google.com before judging any test. After any update: wait a week after it finishes before judging; no quick fixes, no bulk deletions.
- **Update, Dec 21, 2026:** the Status Dashboard shows the December core update complete on Dec 18. Judge nothing before Dec 25. A January 2027 core update (freshness, longer and more complex questions) was preannounced Dec 16, no day given. Source: https://status.search.google.com/summary
- **Study session Dec 27, 2026.** Status Dashboard history: December 2026 core update listed from Nov 24 for 23 days 19 hours (ends about Dec 18; Search Engine Journal says rollout began Dec 2, complete Dec 18); December spam update Dec 8, 1 day 4 hours; **January 2027 core update listed (added Dec 16), no start date yet**: before judging any test in January, check whether it has started. Google's rater guidelines (Dec 10, 2026) say pages with fake dates should be rated Low or Lowest: change a page's "Updated" date only when the page itself really changed, never to look fresh. Since Dec 16 Google shows a sign-in page to signed-out requests for results page 4+, so outside rank checkers past position 30 can fail: Search Console stays our only rank source. Sources: https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history, https://searchenginejournal.com/seo-pulse-two-core-updates-rank-check-wall-ga4-ai-report/602061
- **Religious content is held to a high accuracy bar.** Quote Scripture exactly (BSB default, KJV alongside: verify against the site's own text files), label interpretations as interpretations, show who wrote the page (the UpVerse Bible editorial team; never invent a named author: Google calls invented author profiles deceptive, Oct 2026 guidance). AI-assisted text must be fact-checked before publishing.
- **Scaled content abuse.** We have thousands of pages (chapters, verses, people, places). That's fine when each page has real, specific value (the chapter text and its audio, the verse in context). Never mass-produce thin "[topic] verses" pages with the same filler; improve existing hubs before adding new pages.
- **Big sites own the broad terms.** Bible Gateway, YouVersion, Bible Hub own "Bible online", "verse of the day", "audio Bible". We win where they're weak: The Bible, Live (24/7 shared listening), BSB read by Barry Hays in the browser, real tools (reading-time calculator, reading plans), cinematic history pages.
- **FAQ rich results are gone** (removed June 15, 2026). On-page FAQs still help readers and AI answers; just don't expect FAQ snippets from the 62 pages with FAQPage markup.
- **"Add to favorites" (preferred sources).** Readers who add us see us more in Top Stories and as supporting links in AI Mode/AI Overviews. Button or deeplink `https://www.google.com/preferences/favorites?q=upversebible.com`. Design change on the site: needs TW. Source: Google, Dec 4, 2026.
- **News.** Archaeology articles can reach Top Stories: news sitemap (last two days), NewsArticle with publisher, visible byline, fast indexing request. Already shipped Dec 9.
- **Bing matters more than people think** for an older audience (Edge default, Copilot). Keep IndexNow running and check Bing Webmaster Tools monthly.

## 3. How to pick what to improve (highest payoff first)
1. **Indexing problems** on pages meant to rank.
2. **Striking distance:** queries at position 8–20 with impressions. Improve that one page: a title that says plainly what the page gives, a first paragraph that answers the search, internal links from related pages.
3. **Low click-through:** position 1–7 but weak CTR: rewrite title/description only.
4. **Seasonal pages, 4–8 weeks early:** Google needs time. Christmas (Dec 25) is too late to start now; next: New Year Bible reading plans (searches peak late Dec – early Jan), Lent/Ash Wednesday (Feb 10, 2027), Easter (Mar 28, 2027). Refresh last year's pages rather than making new ones.
5. **Hubs and internal links:** every chapter links to its book, people and places; every verse page links to its chapter and The Bible, Live.

6. **Coverage of a topic (TW, Dec 17 2026).** Once a week, for each hub we want to own (audio Bible, Bible reading plans, the life of Jesus, people and places, verses by topic), list the sub-topics a searcher expects and count how many have a live page ("30 sub-topics, 8 live = 27%"). Record it in `_ai/TOPIC_COVERAGE.md` and put the biggest gaps at the top of the daily-page queue.
7. **Older pages:** when a page has impressions and only lists verses, add the context and the questions block from SEO_CHECKS section 3b, up to 3 pages a run, logged as tests.

## 4. Never do
Keyword stuffing; showing God the Father's face in any image; changing Scripture wording; AI labels on site art (TW, Dec 3); doorway or near-duplicate pages; buying links; more than one change per page per test; bulk-deleting pages; publishing social posts or contacting anyone; merging to main without TW where the task says a preview is needed.

## 5. How to judge your work
`_ai/EXPERIMENTS.md` rules. Search Console data lags 2–3 days; new pages take 1–4 weeks to settle; seasonal pages must be judged against their season, not the week before.

## 6. What worked on our site
(Filled in from closed tests. Newest first. Each line: date · what · result · test id.)

## 7. What didn't work
(Same format.)

## Sources (checked Dec 10, 2026)
- December 2026 core update started Dec 2, confirmed Dec 16 (Dec 20 study): https://ppc.land/google-started-its-december-core-update-14-days-before-saying-so/
- December 2026 spam update dates (Dec 13 study): https://ppc.land/googles-december-spam-update-one-week-on-its-dashboard-two-on-linkedin/
- Google Search Central documentation updates, Jun–Dec 2026: https://developers.google.com/search/updates
- Preferred sources / favorites (Dec 4, 2026): https://developers.google.com/search/docs/appearance/preferred-sources
- Generative AI content guidance: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- November 2026 core update summary: https://www.syncxperts.com/blog/google-november-2026-core-update
- SEO test design: https://searchengineland.com/fix-seo-tests-483362
- New-site tactics (long-tail questions, topic hubs, fast indexing, rank tracking from day one): https://www.indiehackers.com/post/3-000-clicks-in-28-days-here-s-how-we-got-them-without-ads-or-big-budgets-764b4e2632
