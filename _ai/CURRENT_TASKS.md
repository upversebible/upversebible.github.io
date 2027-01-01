# Current tasks

_Claim a task before starting it (put your name in "Owner"), so no work is duplicated. Move finished tasks to "Done" with the date and commit._

## In progress
| Task | Owner | Status / notes |
|---|---|---|
| Six reader guides, chapter finder and snippet checks | ChatGPT | Dec 31, codex/book-guides-1231. See the pull request for release and T-20261231-READER for follow-up. |
| December 26 discovery and ASO pass | ChatGPT | TW requested immediate release. Daily translations and audio, watch pages, 2027 and Spanish links, crawl paths, archaeology. Release prepared on codex/discovery-20261226. See PR for merge and updates/LOG.md in studio for live checks. |
| Daily website page: one new, useful page on upversebible.com every day (TW approved Dec 15) | Claude (TW, Dec 17 2026: moved from ChatGPT, no page had come in since Dec 15) | Page #1 (/verses/advent-bible-verses/) Dec 15; page #2 (/how-to-catch-up-on-a-bible-reading-plan/) Dec 18. Page #3 (/where-to-start-reading-the-bible/) Dec 19. Page #4 (/is-ash-wednesday-in-the-bible/) Dec 20. Page #5 (/how-to-reflect-on-a-bible-verse/) Dec 21. Page #6 (/what-happened-after-david-killed-goliath/) Dec 22. Page #7 (/psalm-4-evening-devotional/) Dec 23. Page #8 (/what-is-epiphany-in-the-bible/) Dec 24. Page #9 (/how-to-listen-to-the-bible-while-reading-along/) Dec 25. Page #10 (/why-was-jesus-baptized/) Dec 26. Page #11 (/why-was-jesus-tempted/) Dec 27. Page #12 (/why-did-herod-kill-the-babies/) Dec 28. Page #13 (/jesus-in-the-temple-at-12/) Dec 29. Page #14 (/new-years-resolutions-in-the-bible/) Dec 30. Page #15 (/what-was-jesus-first-miracle/) Dec 31. Page #16 (/what-did-god-create-on-each-day/) Jan 1. From Dec 18 the scheduled task "UpVerse daily page (Claude writes and publishes)" writes, checks and publishes one page a day at 1:59 PM ET and requests indexing. Rules: `_ai/playbooks/SEO_CHECKS.md` section 3b; build how-to and queue: upverse-studio updates/LOG.md (Dec 15 08:55 ET, Dec 17 21:20 ET). |
| Full site modernization pass (Premium Editorial site-wide, reader/verse/topic/VOTD unification, explore pages, dark mode, 320/390/1440 QA), one preview branch `claude/site-modernize` built on `claude/site-redesign` + current main | Claude | Preview ready Dec 4 on `claude/site-modernize` (see AI_HANDOFF). Waiting for TW's approval; no merge or deploy until then. |
| Website design audit, functional QA, gallery and shared navigation proposals | ChatGPT | Findings and proposals recorded in `SITE_DESIGN_AUDIT.md`. Live sample covered 19 routes. Full visual matrix and rebuilt preview QA remain open. |
| Narrow-screen site navigation preview | ChatGPT | Source implemented. Five locale route checks passed. Desktop, mobile, themes and keyboard browser QA pending a reachable preview. |
| Refresh-to-top preview integration | ChatGPT | Reused Claude's reset in both builders. Six mocked navigation scenarios passed. Browser scroll regression and branch integration pending. |
| Jesus character reference library (UV-CHAR-JESUS-001) | Claude | Master locked. Next: angles, expressions, wide 16:9, black-and-white, using `--oref`. Waiting on TW's go-ahead for the order of work. |
| "IN THE BEGINNING" video (Genesis 1:1–4, about 32.5 s) | Claude | Scene map, prompts and references are done: `_ai/video/IN_THE_BEGINNING.md`. Next: generate S1/S2/S3/S5 in Midjourney, TW picks, then edit. |
| Event-level art priorities for Story of Eternity (top 10) | ChatGPT | Ten proposed event priorities with rationale recorded in `SITE_DESIGN_AUDIT.md`. Asset-map confirmation before production. |
| Technical SEO audit plus builder fixes | Claude | After the timeline. **Growth freeze** until TW reviews `_ai/GROWTH_INVENTORY.md`. |
| ASO metadata draft (title, subtitle, keywords, screenshots) | Claude | Draft only; no App Store Connect changes without TW. |
| Post-launch SEO follow-ups: keyword research for Dec–Jan opportunities, reading-plan backlink targets, ASO wording check, review `claude/seo-fixes-pending` | ChatGPT (proposed) | Brief: `_ai/SEO_POSTLAUNCH_2026-12-04.md`, "For ChatGPT". No outreach or App Store changes without TW. |
| Backlink prospect research and outreach tracker | ChatGPT | Prospects, directory drafts and acquisition baseline plan saved in the private UpVerse repo on `chatgpt/growth-review`. Duplicate check and submissions pending. |

## Waiting on TW
- Search Console: request indexing for the 4 Dec 4 URLs; record sitemap, discovered and indexed counts. Bing: check the sitemap status. GoatCounter and GA4: record the first numbers. Approve or decline deploying `claude/seo-fixes-pending`.
- Prioritize shared header/footer proposal and confirm when preview branches are ready for approval. Verse of the Day portrait already settled in `DECISIONS.md`.

## Open, unclaimed (ChatGPT may claim review tasks)
- Review the homepage (live) for accessibility, SEO and visual consistency → write findings in `AI_HANDOFF.md`.
- Review the Story of Eternity preview and suggest event-level art priorities (which of the 147 events most need UpVerse art).
- Review `DESIGN_SYSTEM.md` for gaps or contradictions → handoff.
- Propose the information architecture for `/gallery/` → handoff (no build yet).
- Site-wide footer and theme remain design proposals.

## Preview fixes awaiting rebuild
- Chapter reader narrow-screen overflow (`d6cc890`), reader text-size storage (`02d4159`), homepage legacy preference fallback (`61b2720`). Python compile and preference assertions passed. Rebuilt responsive preview still pending.

## Done
| Date | Task | Commit |
|---|---|---|
| Jan 1, 2027 | ChatGPT • Five Nights in Genesis guide, New Year links, and four existing Scripture pages. | 0beab24108 |
| Jan 1, 2027 | ChatGPT • English and Spanish Stories trailer, subscription details and campaign links on /app/ and /es/. | 0fca15cbb |
| Dec 28, 2026 | ChatGPT • Add Psalm 46 and Luke 12 listening shortcuts, clarify David’s timeline and retain video entries during sitemap updates. | codex/reader-discovery-1228 |
| Dec 27, 2026 | ChatGPT • Disclose optional Stories analytics for iOS 1.18. | codex/stories-118-privacy |
| Dec 27, 2026 | ChatGPT • Keep the homepage verse and date together and cover five web referral entrances. | codex/home-reading-discovery-1227 |
| Dec 27, 2026 | ChatGPT • Reading plans, app discovery and attribution prepared on PR #39. Check PR status for deployment. | 30d66c26 |
| Dec 4, 2026 | Published the Tyche seal article, New Year Bible verses, the 2027 Bible reading plan and the wise men Q&A; fixed Revelation verse links | 70360cd |
| Dec 3, 2026 | Story of Eternity: horizontal era timeline (grid view kept) | ae636312 |
| Dec 3, 2026 | Story of Eternity: UpVerse art on 7 era covers, Playfair + Inter type, readability | 036449b |
| Dec 3, 2026 | Homepage redesign, Option 2.1 | cb54a77 |
| Dec 3, 2026 | Story of Eternity homepage art (golden creation image) | b3e0107, 2834cb7, 4228ae0 |
| Dec 3, 2026 | Removed "AI-assisted" art captions | 51a3ff4 |
| Dec 3, 2026 | New approved Bible story art (Noah, Red Sea, David, Furnace, Jonah) | e961716 |
| Dec 3, 2026 | Verse of the Day art set to the Jesus master portrait | 225c9a3 |
| Dec 3, 2026 | The Story of Eternity timeline launched | a0c5895 |
