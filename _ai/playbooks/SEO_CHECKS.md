# SEO checks for every agent (TW, Dec 13 2026)

TW: "add all the GitHub recommendations and teach all the agents, Bionic included." These rules come from free, MIT-licensed projects TW sent us. Claude (cloud) and Bionic (TW's PC) both follow them, for americasbodycam.com and upversebible.com alike.

| Source (MIT license) | What we took |
|---|---|
| Claude SEO, github.com/AgriciDaniel/claude-seo (updated Dec 13 2026) | Technical, indexability, schema, sitemap, AI-crawler and llms.txt checks |
| SEO Skills, github.com/Illyism/seo-skills (Dec 3 2026): `on-page`, `seo-title-optimization`, `internal-linking`, `unslop-seo`, `youtube-seo` | Title → H1 → lead order, title length, internal-link rules, writing that doesn't read as AI |
| Search Console MCP, github.com/AminForou/mcp-gsc (Dec 9 2026) | How to pull Search Console data. We use our own `search-report.yml` job instead (needs TW's `GOOGLE_SA_JSON` key) |
| Not adopted | GEO-SEO Claude (duplicates Claude SEO, not updated since Oct, installs with a piped script); Chrome DevTools MCP (we already drive TW's Chrome); the paid-tool skills (Ahrefs, DataForSEO, LinkDR); `reddit-serp` (TW ruled out Reddit posting) |

## The tool: run it after every build that changes pages

UpVerse builds straight into the repo, so the audit runs on the repo root:
```
python3 -I _tools/seo_audit.py --dist . --base https://upversebible.com --out _ai/SEO_AUDIT.md
```
(Americas BodyCam: `python3 tools/build.py && python3 tools/seo_audit.py`.) It writes the report: FAIL / WARN / INFO plus a rough score. It's free, offline and needs no keys, so Bionic runs it the same way. FAILs block a push. Fix WARNs by impact: pages with Search Console impressions first.

Baseline, Dec 13 2026, upversebible.com: 1 FAIL (Story of Eternity had no H1 in its first HTML; fixed the same day), 43 WARN (27 prophecy titles a bit long, 16 meta descriptions over 160 chars, mostly the de/es/fr/pt pages), 3,400+ pages. americasbodycam.com: 0 FAIL, 59 WARN, 70/100. The WARNs: 57 case titles over 62 characters before " | Americas BodyCam", 2 articles heavy with em dashes, and no llms.txt (added the same day).


## Agents fix these themselves (TW, Dec 13 2026: "they should be able to fix themselves, they shouldn't need me")
No approval from TW is needed for anything in the audit report. Every SEO agent run (cloud or Bionic):
1. Run the audit and fix every FAIL in the same run.
2. Then fix up to **10 WARNs per run**, highest impact first (pages with Search Console impressions, then the newest pages):
   - **Long titles:** rewrite to about 40–60 characters before the brand. Keep the place, "bodycam" (or the verse/topic for UpVerse) and the event at the front; never drop the words people search for.
   - **Long descriptions:** rewrite to under 155 characters with the same facts.
   - **Em dashes and AI words:** rewrite the sentences (section 5).
   - **Thin pages and weak internal links:** add facts and links (section 4).
   - **Never change a URL or slug.** Never remove a section, heading or link.
3. Log each change as one line in `_ai/EXPERIMENTS.md` (page, before → after, check date 28 days later). If a test shows a page lost clicks, put the old version back. That's the "makes it better" proof TW's Dec 12 rule asks for, so no need to ask first.
4. Build, run the tests and the audit, push. Report to TW only in the weekly scoreboard, not per fix.
Only these still go to TW: anything that costs money, new accounts, or deleting or unpublishing a page.

## 1. Technical (Claude SEO: seo-technical, seo-sitemap)
- One self-referencing canonical per page. No accidental `noindex`. A noindex page never goes in sitemap.xml, and every indexable page does.
- Redirects: one hop at most, 301 for permanent moves.
- URLs: lowercase and hyphenated, under 100 characters, consistent trailing slash. Never change a live slug without a 301.
- HTML under 2 MB. Googlebot only reads the first 2 MB, so no inline base64 images.
- Main content, H1, H2s and links must be in the server HTML, never added by JavaScript only. Our static build already does this; keep it that way.
- Every important page within 3 clicks of the homepage. No orphans: every indexable page needs at least one internal link to it.
- Core Web Vitals targets: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. Thumbnails need set width and height or aspect-ratio so nothing jumps.
- IndexNow for Bing/Yandex: already on (`tools/indexnow_changed.py`).

## 2. AI search access (Claude SEO: seo-geo)
- **Different bots do different jobs.** The crawler that decides citations is the one to allow:
  - Google Search and AI Overviews: `Googlebot`. `Google-Extended` only covers Gemini training and grounding.
  - ChatGPT Search: `OAI-SearchBot`. `GPTBot` is training only.
  - Claude search: `Claude-SearchBot`. `ClaudeBot` is training only.
  - Perplexity: `PerplexityBot`.
  - Copilot and ChatGPT web results: `Bingbot`.
- Never block any of those. `seo_audit.py` fails the build if robots.txt does.
- **Cloudflare can block bots even when robots.txt allows them.** Checked Dec 13 2026: americasbodycam.com → Security → Settings → "AI Crawler and Agent access policies" is set to Allow for Search, Training and Agents; Bot Fight Mode and AI Labyrinth are off. Recheck after any Cloudflare move. Never turn on "Block AI bots" or AI Labyrinth.
- `/llms.txt` is built automatically (UpVerse: by `_tools/ld_enrich.py`; Americas BodyCam: by `tools/build.py`). It's optional with no proven ranking effect, but it's free.
- AI assistants quote self-contained passages. Every case page (UpVerse: every story, prophecy and archaeology page) should have one paragraph that answers "what happened" on its own: who, where, when, what, outcome, in about 40–80 words.
- Brand mentions on YouTube and Wikipedia correlate with AI citations far more than backlinks (Claude SEO's data: about 0.74 for YouTube mentions vs. about 0.27 for domain rating). Our YouTube pinned comments and descriptions that link case pages are the right lever.

## 3. On-page order: title → H1 → lead (SEO Skills: on-page, seo-title-optimization)
- **Title:** put the searched words first (place + "bodycam" + what happened). Keep the part before " | Americas BodyCam" to about 40–60 characters. Google cuts around 600 px, and the brand is what gets cut. Every title is unique.
- **H1:** exactly one, on the same topic as the title. It can be longer than the title.
- **Lead:** the first 40–80 words answer the search: what happened, where, which agency, the outcome. Backstory comes after.
- **Meta description:** under 155 characters, unique, contains a plain fact (not a teaser).
- Structural changes move clicks; cosmetic ones don't. Only change a page when it fails a check here. No tiny wording tweaks just to touch a file.
- Don't add FAQPage markup everywhere. Visible Q&A text is enough for AI extraction.
- Titles are SEO. Agents retitle on their own (see "Agents fix these themselves" above), each change logged as a test in `_ai/EXPERIMENTS.md`. Pages with Search Console impressions and a low click rate come first.

## 3b. Add what only we have, and answer the whole question (TW, Dec 17 2026)
Applies to every new upversebible.com page (the daily page, verse and topic pages, archaeology news) and to americasbodycam.com (its own version is style guide B9 and B10 in that repo).
- **Information gain.** For any Bible topic Google already holds thousands of pages that list the same ten verses. A page earns its place by what it adds. Every new page names at least **two** of these, noted in its PR or log entry:
  1. **Something only UpVerse has:** The Bible, Live (what is being read right now, when this passage comes up next), the Story of Eternity timeline placement, our BSB audio read by Barry Hays, the archaeology pages.
  2. **The passage in context:** who is speaking, to whom, when, and what comes just before and after, with the reference. Most verse lists skip this.
  3. **A comparison we checked:** BSB next to KJV wording where they differ in a way readers ask about, quoted exactly from our own text files.
  4. **A specific, sourced fact:** a date, place, find or measurement with its source (archaeology and timeline pages).
  5. **A plain answer to a common misreading**, with the verse that settles it. No doctrine disputes between churches; say what the text says.
  - Does not count: more verses, more words, more headings, a generic devotional paragraph.
- **Answer the questions behind the search.** Before writing, list the 4 to 6 questions someone searching the topic also asks (Search Console queries for the page or its neighbours first, then Google's "People also ask", then what ChatGPT says it would look up). The page answers each one under a heading in the reader's words, with the answer in the first sentence and the verse reference in it. One page per topic; link the cluster (verse → chapter → topic hub → The Bible, Live) so every page is within 3 clicks of its hub.
- Visible questions and answers only. Still no FAQPage markup (section 3).
- Source: Lawrence Hitches' "information gain" and "query fan-out" explainers (sent by TW, Dec 17 2026); Google Search Central, "Creating helpful, reliable, people-first content".

## 4. Internal links (SEO Skills: internal-linking)
- Every case page gets at least 2 contextual links from other pages: hubs, same-agency or same-state cases, "Watch next". Links in the nav and footer don't count.
- Put at least one link in the top 40% of the article body. That's where readers and crawlers find it first.
- Anchors are 3–7 descriptive words ("more Clayton County pursuit videos"), never "click here". Vary the anchors: no exact anchor more than 3 times sitewide.
- Never `nofollow` an internal link. Never link to a page whose topic the article doesn't cover.
- Edit as little as possible. Wrap an existing phrase in the link, or add one useful sentence.

## 5. Writing that doesn't read as AI (SEO Skills: unslop-seo, adapted for news)
Boss and writers apply these to every new article. The daily newsroom pass fixes live articles when it next touches them.
1. Answer first (see the lead rule above).
2. Swap feelings for facts. "A tense standoff" → "a 40-minute standoff". The number or the detail goes there.
3. Name the source or drop the claim. No "experts say" or "reports suggest".
4. Em dashes: at most 2 in an article body. Use a period, comma or colon instead.
5. Cut AI words: delve, pivotal, testament, underscore, foster, garner, intricate, vibrant, showcase, seamless, groundbreaking, utilize, leverage, "in order to", "it's worth noting", "in today's", "unfold", "shocking turn", "chilling".
6. No "It's not X, it's Y" frames. No trailing "-ing" clauses ("..., highlighting the danger"). Make that a new sentence or cut it.
7. Active voice that names who did it: "the deputy stopped the car", not "the car was stopped".
8. One name per thing. Don't rotate "the driver / the motorist / the suspect / the man" for one person.
9. Split any sentence over 30 words. Mix short and medium sentences.
10. No chatbot phrases ("In this article", "Let's dive in"). Sentence case in headings.

`seo_audit.py` flags rules 4 and 5 on case pages.

## 6. YouTube (SEO Skills: youtube-seo), for TW's channel edits
- Titles state the place and the event. No emojis on long-form titles (TW's rule).
- Descriptions repeat the video's title in the first lines (TW's rule), give chapters from the transcript, and link the case page.

## Search Console data
**Status Dec 13 2026:** everything for the daily `search-report.yml` job is in place except one step Google won't allow. Done: Cloud project "Americas BodyCam" with the Search Console API on, robot `search-report@americas-bodycam.iam.gserviceaccount.com` with a key, and the `GOOGLE_SA_JSON` secret in GitHub. Blocked: adding the robot as a user in Search Console. Google answers "Failed to add user: email not found", a known Google bug for service accounts created since late April 2026, still unfixed (piunikaweb.com, May 1 2026). The job therefore gets a 403.
**Until Google fixes it:** read Search Console in TW's Chrome. Both sites' properties are signed in: americasbodycam@gmail.com for `sc-domain:americasbodycam.com`, upverse.app@gmail.com for upversebible.com. Use Performance → Search results, last 28 days, Queries and Pages tabs. Save the numbers to `_ai/data/` with the pull date. Once a month, retry adding the robot (Settings → Users and permissions → Add user → Restricted). When it works, the daily job runs by itself. Never use a hosted third-party Search Console connector: it would hand TW's data to an outside company.
