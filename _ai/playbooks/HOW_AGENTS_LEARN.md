# How every UpVerse agent learns (TW, Dec 10 2026)

TW's concern (Dec 10, 2026): "we're just throwing them into the woods like hey your job is this but they don't know how to do that job." This file fixes that. Every agent has a playbook in `_ai/playbooks/`, named by its job. Every agent works the same way:

1. **Read your playbook first, every run.** It holds how the job is done, what works right now (with sources and dates), what to avoid, and what has worked on *our* site.
2. **Log every change as a test** in `_ai/EXPERIMENTS.md` before you make it: what you changed, which search or traffic source it should move, the pages, the starting numbers, and the date to check it.
3. **Check your due tests.** At the start of each run, look for tests whose check date has passed. Read the real numbers, write the verdict (keep / revert / too little data), and move what you learned into "What worked on our site" or "What didn't work" in your playbook.
4. **Study once a week (Sundays).** Research your own job (newest, best-regarded sources first, including the most-upvoted Reddit threads, per TW's Dec 6 rule), then update your playbook: add what's new, correct what's outdated, delete what's wrong. Every rule needs a source and a date.
5. **Say when you're blocked.** If you couldn't read a data source (most often because TW's computer or Chrome wasn't connected), say so in one push notification. A run that silently collects "no data" teaches nobody anything.

Order of trust when two sources disagree: our own test results > Google's/Pinterest's own documentation > large published studies > experienced practitioners > everything else.

## Playbooks

| Agent | Playbook | Scheduled task |
|---|---|---|
| **Every agent that writes or changes pages** | `_ai/playbooks/SEO_CHECKS.md` (+ run `_tools/seo_audit.py`) | all (TW, Dec 13 2026) |
| SEO agent | `_ai/playbooks/SEO_AGENT.md` | UpVerse SEO agent (daily 6:22 AM ET) |
| Traffic agent | `_ai/playbooks/TRAFFIC_AGENT.md` | UpVerse traffic agent (daily 1:36 PM ET) |
| Pinterest agent | `_ai/PINTEREST_PLAYBOOK.md` | UpVerse Pinterest agent (daily) |

The SEO agent changes the site; the traffic agent finds visitors from outside and hands site work to the SEO agent through "To do" in `_ai/SEO_PLAN.md`. Both log tests in `_ai/EXPERIMENTS.md`. ChatGPT still owns keyword research, backlinks and ASO (Dec 4 split): read its notes, don't duplicate them.
