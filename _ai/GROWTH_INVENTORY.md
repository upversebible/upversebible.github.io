# Growth inventory: SEO, ASO, backlinks, analytics

_Compiled by Claude, Dec 3, 2026, from the repo history (`git log`), the live site and App Store page, and Claude's work sessions with TW. Private details (personal accounts, emails, correspondence) are deliberately left out because this repo is public. Status key: **DONE** (live) · **PENDING** (submitted or waiting on something) · **PROPOSED** (not done) · **REJECTED** (TW said no) · **VERIFY** (records disagree, check before acting)._

---

## 1. Website SEO (upversebible.com)

### Foundations: all DONE
| Date | Item | Reference |
|---|---|---|
| Dec 2 | Keyword title/description, Open Graph tags, Smart App Banner (`apple-itunes-app` app-id=6839408539), MobileApplication JSON-LD, robots.txt (`Allow: /` + sitemap), sitemap.xml | 221108e7 |
| Dec 3 | Custom domain upversebible.com (CNAME); canonical, og and sitemap URLs moved to the domain; https enforced | b36bbf83 |
| Dec 3 | Multilingual: es / pt / fr / de pages with hreflang (en, es, pt, fr, de, x-default) on every page; crawlable language links in the footer | c610a5d1, 98327ff4 |
| Dec 3 | Brand entity "UpVerse Bible" (alternates: UpVerse, UpVerse Bible App): Organization + WebSite (with SearchAction → /search/) + MobileApplication JSON-LD, `sameAs` = verified YouTube, Instagram, TikTok, Facebook and App Store URLs; About and /app/ pages; footer social links; favicons in Google-required sizes | 2b64759b |
| Dec 3 | 404 page set to noindex; alt text on archaeology hub images | 98327ff4 |
| Dec 3 | Search-focused titles (e.g. evening prayer, Tel Dan evidence of King David, messianic prophecies); app claims corrected to match the live app version | b0a5df0b |
| Dec 3 | FAQ structured data on the Bible story pages; Article data on devotionals and archaeology pages | 2ac44994 and later |

### Content built for search demand: all DONE
- Full KJV: /bible/ index, 66 book pages, 1,189 chapter pages with Michael audio and verse anchors (1004cc56).
- Popular verse pages plus topical pages (anxiety, peace, …) with audio (c610a5d1, 1f5fff0b); 10 more topics (63d8fdee).
- 365 devotional pages (one per daily verse), Verse of the Day, audio Bible page, search, saved verses (9c45f266).
- Red letters for all of Jesus' words (2,065 verses), 12 prayer pages plus the Lord's Prayer (63d8fdee).
- Bible timeline (12 eras, 147 event pages) plus Explore hub (088e5827); The Story of Eternity interactive timeline (a0c58958, 036449b0).
- Life of Jesus: 12 miracles, 10 parables, I AM statements, the twelve apostles (c0bb2e0a).
- Prophecy section, 24 pages with fulfillment labels (2b64759b); Prophecies About the Birth of Jesus and Christmas Bible Verses, with see-also links from 18 pages (b0a0317e).
- People of the Bible (30) and Places of the Bible (15) (cc0b7b80).
- Biblical archaeology: 13 discoveries, the Noah's Ark investigation, the Shroud of Turin, licensed photos, a news system (6ea56e01, 2c61d986, c7536844, d35ccfc0).
- 11 Bible story pages with FAQ and audio (2ac44994).
- Sitemap: about **1,970 URLs** (`sitemap.xml`).

### Search engines
| Item | Status |
|---|---|
| Google Search Console: domain property `upversebible.com` (DNS-verified at Porkbun; keep that TXT record), sitemap submitted | **DONE** (Dec 3). The sitemap showed "Couldn't fetch" right after submission, a common temporary label. **Recheck.** |
| Indexing requests: /, /app/, /biblical-archaeology/, /bible-timeline/, /prophecies-about-jesus/ | **PENDING**. As of Dec 3 only the homepage was "on Google". |
| Indexing requests for the Dec 4 launches (/archaeology-news/tyche-seal-temple-mount-sifting/, /verses/new-year-bible-verses/, /bible-reading-plan/, /bible-timeline/wise-men/) | **PENDING (needs TW in Search Console)**. All 4 are in the sitemap. See `SEO_POSTLAUNCH_2026-12-04.md`. |
| Bing Webmaster Tools: site imported from Search Console; sitemap.xml submitted | **PENDING** ("Processing", 0 errors, Dec 3) |
| IndexNow | **PROPOSED** (not set up) |
| Baseline metrics (impressions, clicks, indexed pages) | **Not captured yet.** Search Console had no data on Dec 3. The first baseline should be taken about a week after indexing starts. |

### Not done yet (open for the audit)
- Core Web Vitals / Lighthouse pass across page types. (Dec 4: the 4 new or updated pages scored 98–99 for mobile performance, 100 for accessibility and 100 for SEO in a local Lighthouse run; other page types still to do.)
- Internal-link audit on the new pages (Story of Eternity ↔ timeline event pages ↔ chapters).
- Image sitemap; `BreadcrumbList` schema; review of duplicate titles across the 1,189 chapter pages.

---

## 2. Analytics: all DONE

| Item | Detail | Reference |
|---|---|---|
| GoatCounter (cookieless) | Site code `upversebible`, on every page, plus click events on App Store links | 06ffeb64 |
| Google Analytics 4 | `G-5FLMSVD7FJ`, loads **only after consent** (small bottom notice, OK / No thanks, remembered); App Store taps sent as a GA event; the privacy policy explains it and offers "Change your choice" | 9ce1390a |
| App Store campaign links | Apple provider token `pt=129874174`, `ct=web-<section>` on the site's App Store buttons, so App Analytics shows which section drove downloads | 06ffeb64 |
| App Store Connect analytics | TW wants first-time downloads, impressions, page views, conversion and proceeds tracked daily in a **calendar view** (never a spreadsheet). Calendar: "UpVerse Growth Calendar" | ongoing |

---

## 3. ASO (App Store)

**What is live on the US store page right now (checked Dec 3):** title "UpVerse: Daily Bible Verse", subtitle "Scroll verses, not feeds", **version 1.5**, category Reference, 3 ratings (5.0).

| Item | Status |
|---|---|
| Keyword/competitor research (US, MX, BR, FR, DE) from real App Store search results and top-10 rating counts. Apple publishes no search volume, so none is claimed. Report: `upversebible/upverse` → `tools/aso_proposal_1.6.html` | **DONE** (Dec 2–3) |
| New name, subtitle and keywords in **8 localizations** (en-US, en-GB, es-MX, es-ES, pt-BR, pt-PT, fr-FR, de-DE), each with its own name; no duplicate words across locales the US store indexes (en-US + es-MX + pt-BR + fr-FR). Entered in App Store Connect with **version 1.6**, so they go live when 1.6 is released. | **PENDING** (1.6 in review) |
| Exact en-US wording | **VERIFY.** Records disagree: the session report says name "UpVerse: Bible Verse Widget" + subtitle "KJV Daily Devotional & Prayer"; the repo snapshot `tools/listing.json` says name "UpVerse: Daily Bible Verse" + subtitle "KJV Widget, Prayer, Devotional", keywords `scripture,lock,screen,jesus,god,christian,faith,holy,king,james,audio,quiz,plan,psalms,gospel,amen`. Claude will read App Store Connect before anyone changes it. |
| App localization folders (en, es, pt, fr, de) added to the build so the store lists all 5 languages (it showed English only because the app had no language folders) | **PENDING** (in 1.6) |
| Marketing and Support URLs in all 8 store languages point to upversebible.com (each language to its own page) | **DONE** |
| Promotional text ("NEW: Listen to the whole King James Bible…") | **PROPOSED**; it doesn't affect ranking and can change any time |
| Categories: Reference + Books (kept; matches 56 of 89 competing Bible apps) | **DONE** (decision: keep) |
| Screenshots: premium redesign done for 1.1/1.3; adding a "Listen" screenshot was proposed | **PROPOSED** |
| Apple Ads Basic (pay per install, US only) | Account created; business details + payment still needed from TW. **PENDING (TW)** |
| EU availability: DSA status "In Review", so the 27 EU countries + China show "Not Available" | **PENDING (Apple)** |

---

## 4. Backlinks and listings

| Item | Status |
|---|---|
| Official profiles linking to upversebible.com: YouTube (description + link + 11 keywords), Facebook Page (bio + website link), Instagram bio, TikTok bio | **DONE**. The Instagram link field can only be set from TW's phone, so **verify**. TikTok display-name change reverted (7-day limit), so **retry**. |
| App Store listing → website (Marketing URL) | **DONE** |
| Product Hunt | **LIVE** (launched ~Dec 3, 2026): https://www.producthunt.com/products/upverse-bible. Don't relaunch; it would be a duplicate. |
| SaaSHub, AlternativeTo, ChristianPicks | Handled by ChatGPT Dec 5–6 (see studio `updates/LOG.md`). SaaSHub accepted, AlternativeTo in review, ChristianPicks live. |
| Christian / Bible resource directories, church tech blogs, app review sites | **None contacted.** No outreach has been sent by Claude. |
| Paid links / link schemes | **REJECTED** (never) |

### Directory submissions: batch of Dec 6, 2026 (Claude, TW-approved, free path only)
Before each one, Claude searched the platform for UpVerse, upversebible.com and 6839408539 and checked this tracker, the studio log and UpVerse Gmail. Tracking links use `utm_source=<platform>&utm_medium=referral`. **Review referred sessions and pageviews 28 days after each listing goes live.**

| Platform | Submitted URL | Date | Status | Public listing URL | Blocker / flag |
|---|---|---|---|---|---|
| Curlie | https://upversebible.com/ (Society › Religion & Spirituality › Christianity › Bible › Online) | Dec 6, 2026 | **SUBMITTED**, "suggestion received" (editor review; can take months) | — | **Republishing:** Curlie data is redistributed to partner sites under its data license, and the submission terms must be accepted. TW said to always accept site terms (Dec 6); Claude filled in the form and TW did the reCAPTCHA. Plain URL, since Curlie editors prefer canonical URLs. |
| SeekFind (Got Questions Ministries) | — | — | **NOT SUBMITTED** | — | No submission form. It's a hand-picked index, and suggestions go by email to comments@seekfind.org. Email draft is waiting on TW's OK. Criteria: agrees with their Statement of Faith, ministry focus, not product-selling. Not yet listed (searched all 3 terms). |
| Bonpounou Christian Web Directory | — | — | **NOT SUBMITTED** | — | **Reciprocal link required** (the form has a required "URL of reciprocal link in your website" field). Also asks for a contact's first and last name. Waiting on TW. |
| AppDirectory.org | https://upversebible.com/?utm_source=appdirectory&utm_medium=referral | Dec 6, 2026 | **SUBMITTED**, in review ("may take months") | — (check later) | Free, with no reciprocal link. Tags: Free Resources, Search, Streaming, Miscellaneous. TW answered the human-check sum and submitted. The directory is mostly developer/SaaS, so acceptance is uncertain. |
| Hype Star (hypestar.org) | — | — | **NOT SUBMITTED** | — | **Badge required:** new free listings must show a Hype Star badge on a public page of our site (reciprocal). Paid listings skip that but aren't on sale. No account needed. Waiting on TW. Not yet listed. |
| Product Hunt | — | — | **SKIPPED (duplicate)** | https://www.producthunt.com/products/upverse-bible | Already launched ~Dec 3. |

### Directory submissions: batch 2 of Dec 6, 2026 (ChatGPT's list #16–54; Claude, free path only)
TW's standing rule (Dec 6): always accept a site's terms. Claude never types passwords or solves CAPTCHAs; TW finishes those. Accounts are created through Google sign-in on upverse.app.

| Platform | Submitted URL | Date | Status | Public listing URL | Blocker / flag |
|---|---|---|---|---|---|
| LinkCentre | https://upversebible.com/?utm_source=linkcentre&utm_medium=referral | Dec 6 | **SUBMITTED**, pending review, #1758211 (~3 days) | (pending) linkcentre.com/profile/upversebible/ | Free, one listing per domain. $39 Fast Track declined. Category: Religion & Spirituality › Bible Resources. |
| BestSitesIndex | https://upversebible.com/?utm_source=bestsitesindex&utm_medium=referral | Dec 6 | **SUBMITTED**, awaiting approval | — | Free "Regular Link", no reciprocal link. Society › Religion and Spirituality. TW did the CAPTCHA. Low-quality general directory. |
| SiteLike | https://upversebible.com/ | Dec 6 | **LIVE** | https://www.sitelike.org/similar/upversebible.com/ | Free, auto-approved. |
| ExactSeek | https://upversebible.com/ | Dec 6 | **SUBMITTED + email verified** | — | Free. Its terms include a SiteProNews newsletter subscription. |
| Phyco | https://upversebible.com/?utm_source=phyco&utm_medium=referral | Dec 6 | **SUBMITTED + email confirmed**, in review (~2 days) | — | Free. Education & Learning. Screenshots taken from the live site. |
| Indie App Catalog | https://apps.apple.com/us/app/id6839408539 | Dec 6 | **SUBMITTED** for verification | — | Free, no account needed. |
| FeedSpot | — | — | **BLOCKED** | — | Needs an RSS feed; upversebible.com has none. Adding one is a website change that needs TW's OK. |
| Blogarama | — | — | **BLOCKED** | — | Needs an RSS/blog feed (same as FeedSpot). |
| Tipo Directory | — | — | **NEEDS TW** | — | Free, but needs an email + password account (Claude can't set passwords). |
| Gimpsy | — | — | **FLAG: payment** | — | Free route closed since Sep 28 (14-month backlog). Paid only, $9–$49. |
| Skaffe | — | — | **SKIPPED** | — | Site shows a browser certificate/security error. |
| AppSafari | — | — | **SKIPPED (inactive)** | — | No working submit form; newest apps are from ~2014. |
| Startup Collections | — | — | **SKIPPED (no fit)** | — | Only founder/business-tool categories. |
| LaunchPedia | — | — | **SKIPPED** | — | Only paid promotion; it's a guide to launch tools. |
| Fazier | — | — | **FLAG: reciprocal** | — | Free plan requires a backlink badge on our homepage or footer. |
| LaunchIgniter | — | — | **FLAG: badge** | — | Free launch requires badge verification. Paid $12+. |
| OpenHunts | — | — | **FLAG: badge or payment** | — | Account created (Google, upverse.app). Free has no badge but every free week through Jan 2028 is full. Badge skips the queue; Premium $9.90. Not submitted. |
| TinyLaunch | — | — | **PAUSED** | — | Free Standard Launch, no badge. Google sign-in skipped the account chooser, so Claude couldn't confirm the account was upverse.app (no welcome email there). TW to confirm before submitting. |
| Product Hunt, Uneed, Launching Next | — | — | **ALREADY DONE** | — | PH live; Uneed draft saved (free queue paused until Jan 1); Launching Next queued Dec 5. |
| Still to check | — | — | **PENDING** | — | Peerlist, StartupBase, MicroLaunch, PitchWall, PeerPush, Submit Your Startup, SideProjectors, Startups.fyi, Startup Stash, Findly, Indie Apps, AppRaven. Drafts for TW's OK: Show HN, Indie Hackers, Startup88, 148Apps, AppAdvice. |

---

## 5. Ownership proposal (to avoid duplicate work)

**Freeze:** neither assistant changes live growth settings (Search Console, Bing, App Store Connect metadata, analytics tags, site titles/schema) until TW has seen this inventory and the split below.

| Area | Owner | ChatGPT's role | Notes |
|---|---|---|---|
| Website build and on-page SEO (titles, schema, sitemap, hreflang, internal links, Core Web Vitals) | **Claude** | Reviews, then proposes in the handoff | Claude owns `_sitebuild/` and deploys after TW approves |
| Search Console / Bing checks, indexing requests, baseline metrics | **Claude** | Reviews the numbers | Done through TW's signed-in Chrome |
| Analytics (GoatCounter, GA4, campaign links) | **Claude** | Proposes reports or dashboards | No new tags without TW |
| ASO metadata (all locales) | **Claude** (has the research and App Store Connect access) | Independent review of the wording; competitor ideas | No App Store Connect changes without TW. 1.6 metadata is pending, so don't change it now |
| Backlink prospect research and outreach drafts | **ChatGPT** | Owner | Tracker stays **private** (not in this repo); only non-personal fields here. No sends without TW. |
| Product Hunt / SaaSHub / AlternativeTo listing copy | **ChatGPT** drafts | Owner | Claude checks the facts against the live app; TW approves |
| Keyword and content-gap research for new pages | **ChatGPT** researches → **Claude** builds | Shared | Keep to KJV-first, real search demand, no keyword stuffing |

---

## Next checks (Claude)
1. Read the live App Store Connect metadata for 1.6 and fix the **VERIFY** row above.
2. About a week after indexing starts: Search Console and Bing baseline (indexed pages, impressions, top queries) recorded here with the date.
3. After 1.6 is released, record the before/after ASO baseline (impressions, page views, conversion) in the Growth Calendar.
