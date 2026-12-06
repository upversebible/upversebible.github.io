# Decisions log

_Settled decisions approved by TW. Newest first. Don't reopen these without a strong reason, raised in `AI_HANDOFF.md` for TW to decide._

## December 6, 2026
- **Research method for growth ideas (TW, Dec 6).** For website traffic, SEO, app developer / App Store growth, Pinterest, Facebook, Instagram, TikTok and YouTube ideas, both assistants do deep dives that **include Reddit** (plus official platform guidance and practitioner write-ups), **write down all findings** in the shared notes, and **go by the newest findings and the highest-upvoted advice first**. Note dates and vote counts where available. (Claude's web tools currently can't open reddit.com; ChatGPT, or a Claude session with TW's Chrome, should cover Reddit directly.)
- **Website content goes to Facebook only (TW, Dec 6).** Posts about upversebible.com (archaeology findings, news articles, website pages) go on Facebook, not Instagram, TikTok or YouTube. **Exception, confirmed by TW: Pinterest pins that link to website pages continue**, following `_ai/PINTEREST_PLAYBOOK.md`.
- **Pinterest playbook is the standard (TW, Dec 6):** `_ai/PINTEREST_PLAYBOOK.md`, including TW's per-page method (section 13) and redoing rule-breaking pins as new designs (section 16).

## December 4, 2026
- **Growth work is split (TW, Dec 4).**
  - **Claude owns Phase 3: analytics, tracking and performance measurement.** That covers Google Search Console, Bing Webmaster Tools, GoatCounter, GA4, App Store Connect analytics, Apple Ads results, social campaign performance, UTM attribution and website-to-app conversion tracking, daily/weekly baselines, and the shared performance tracker.
  - **ChatGPT owns Phase 4 (keyword research, backlinks, organic growth) and Phase 5 (App Store Optimization).**
  - Neither duplicates the other's research. Website changes ChatGPT identifies are implemented by Claude.
  - Approval still needed from TW for deploys, publishing, outreach and spending.
- **Performance figures live in private places only:** `_ai/PERFORMANCE_TRACKER.md` on branch `claude/performance-tracker` of the private `upversebible/upverse` repo, and TW's private Growth Calendar. This public repo gets methods and status, never private numbers.

## December 3, 2026
- **Videos:** every cut comes in two versions (no music / with music). TW goes with whatever Claude and ChatGPT agree on for creative choices; posting still needs his OK.
- **Story of Eternity navigation:** horizontal chronological era timeline is the default (picker, arrows, swipe, keyboard, progress); grid view stays available. Approved and live.
- **Story of Eternity:** UpVerse art on 7 era covers (Creation, Noah, Exodus, Kings, Prophets, Exile, Life of Jesus), kept in grayscale. Typography switched to Playfair Display plus Inter, following ChatGPT's recommendation (TW: "whatever ChatGPT says is best"). The timeline stays dark.
- **Videos always follow `VIDEO_BEST_PRACTICES.md`.** IN THE BEGINNING = Genesis 1:1–4, about 32.5 s.
- **AI collaboration:** Claude and ChatGPT share this `_ai/` folder. Neither assistant deploys to production without TW's approval. ChatGPT works through branches/PRs; Claude merges after TW approves.
- **Jesus character:** UV-CHAR-JESUS-001 (Midjourney job 836c965b, image 0) is the only Jesus everywhere, including black and white. Locked as is; no younger or refined version.
- **Verse of the Day art:** the Jesus master portrait, shown every day (the VOTD image area is now 4:3).
- **Homepage story art:** new approved images for Noah's Ark, Moses and the Red Sea, David and Goliath, the Fiery Furnace and Jonah.
- **Story of Eternity homepage art:** the golden "In the beginning God created the heaven and the earth" image (Earth with male angels).
- **No AI labels on website art.** "It's our website." AI labels stay on social posts.
- **Homepage design:** Option 2.1 "Premium Editorial" (palette and fonts in `DESIGN_SYSTEM.md`), headline "The whole story of God, told beautifully."
- **The Story of Eternity** is live as the premium timeline (Doré engravings for now).
- **Approved Photos:** TW keeps only approved, in-use images in `Desktop\UpVerse Content\Approved Photos`.
- **Website direction:** light theme by default with a dark toggle; simple navigation for older readers; ads later as the website's revenue; SEO pages built around popular searches.
- **Domain:** upversebible.com (moved from upversebible.github.io).

## Standing rules
- KJV word for word, always.
- Never build or push the app (TestFlight or App Store) without TW's permission. Always build from the branch of the live version.
- Every video ends with the UpVerse outro, and every post gets a pinned UpVerse comment.
- Angels are male. Jesus is never weak or crying.
- The Midjourney plan is not to be upgraded (use relax mode).
