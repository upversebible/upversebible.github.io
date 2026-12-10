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
(none yet)

## Closed tests
(none yet)
