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
### T-20261210-1 · Noah's Ark story → investigation: FAQ + internal link · SEO agent
- Change: added the FAQ "Has Noah's Ark been found?" (plain answer: not as of today; Durupınar still studied; lab results expected early 2027) to /stories/noahs-ark/, visible and in its FAQPage data, with a link to /biblical-archaeology/noahs-ark-discovery/ (commit: this one)
- Why: Search Console 28 days (data starts Dec 2): the investigation page had 98 impressions, 1 click, average position 10.4, just off page 1. The story page, which Google already shows for Noah searches, didn't link to it.
- Should move: "noah's ark found" (5 impr, pos 60.8), "did they find noah's ark 2026" (4, 17.5), "noah's ark found 2026" (11, 9.5): position and clicks for /biblical-archaeology/noahs-ark-discovery/; impressions for /stories/noahs-ark/
- Pages: changed /stories/noahs-ark/ (link source) and target /biblical-archaeology/noahs-ark-discovery/ (unchanged itself); control /biblical-archaeology/dead-sea-scrolls/ (12 impr, pos 40.8), unchanged
- Baseline: investigation page 98 impr, 1 click, pos 10.4 (28 days to Dec 10 read, data from Dec 2)
- Check on: Dec 24 (early look) and Jan 7, 2027 (verdict)
- Result:
- Verdict:
- Lesson:


## Closed tests
(none yet)
