# Current tasks

_Claim a task before starting it (put your name in "Owner"), so no work is duplicated. Move finished tasks to "Done" with the date and commit._

## In progress
| Task | Owner | Status / notes |
|---|---|---|
| Full site modernization pass (Premium Editorial site-wide, reader/verse/topic/VOTD unification, explore pages, dark mode, 320/390/1440 QA), one preview branch `claude/site-modernize` built on `claude/site-redesign` + current main | Claude | Preview ready Dec 4 on `claude/site-modernize` (see AI_HANDOFF). Waiting for TW's approval; no merge or deploy until then. |
| Website design audit, functional QA, gallery and shared navigation proposals | ChatGPT | Findings and proposals recorded in `SITE_DESIGN_AUDIT.md`. Live sample covered 19 routes. Full visual matrix and rebuilt preview QA remain open. |
| Narrow-screen site navigation preview | ChatGPT | Source implemented. Five locale route checks passed. Desktop, mobile, themes and keyboard browser QA pending a reachable preview. |
| Refresh-to-top preview integration | ChatGPT | Reused Claude's reset in both builders. Six mocked navigation scenarios passed. Browser scroll regression and branch integration pending. |
| Jesus character reference library (UV-CHAR-JESUS-001) | Claude | Master locked. Next: angles, expressions, wide 16:9, black-and-white, using `--oref`. Waiting on TW's go-ahead for the order of work. |
| "IN THE BEGINNING" video (Genesis 1:1–4, about 32.5 s) | Claude | Scene map, prompts and references are done: `_ai/video/IN_THE_BEGINNING.md`. Next: generate S1/S2/S3/S5 in Midjourney, TW picks, then edit. |
| Event-level art priorities for Story of Eternity (top 10) | ChatGPT | Ten proposed event priorities with rationale recorded in `SITE_DESIGN_AUDIT.md`. Asset-map confirmation before production. |
| Technical SEO audit plus builder fixes | Claude | After the timeline. **Growth freeze** until TW reviews `_ai/GROWTH_INVENTORY.md`. |
| January App Store metadata review | ChatGPT | US English and Spanish (Mexico) drafts prepared. Target-device storefront and gallery verification and TW approval pending. See AI_HANDOFF. |
| Post-launch SEO follow-ups | Claude | Implementation and Phase 3 measurement stay with Claude. Phase 4 research is recorded under Done. |
| Editorial outreach approval | TW | Three new qualified prospects and drafts are in the private growth tracker. Earlier outreach statuses are preserved. |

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
| Dec 4, 2026 | Phase 4 keyword, competitor, backlink and bilingual opportunity research plus Phase 5 public listing audit and January draft | c4ba11a |
| Dec 4, 2026 | Published the Tyche seal article, New Year Bible verses, the 2027 Bible reading plan and the wise men Q&A; fixed Revelation verse links | 70360cd |
| Dec 3, 2026 | Story of Eternity: horizontal era timeline (grid view kept) | ae636312 |
| Dec 3, 2026 | Story of Eternity: UpVerse art on 7 era covers, Playfair + Inter type, readability | 036449b |
| Dec 3, 2026 | Homepage redesign, Option 2.1 | cb54a77 |
| Dec 3, 2026 | Story of Eternity homepage art (golden creation image) | b3e0107, 2834cb7, 4228ae0 |
| Dec 3, 2026 | Removed "AI-assisted" art captions | 51a3ff4 |
| Dec 3, 2026 | New approved Bible story art (Noah, Red Sea, David, Furnace, Jonah) | e961716 |
| Dec 3, 2026 | Verse of the Day art set to the Jesus master portrait | 225c9a3 |
| Dec 3, 2026 | The Story of Eternity timeline launched | a0c5895 |
