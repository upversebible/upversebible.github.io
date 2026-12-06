# UpVerse AI collaboration folder

This folder is shared by the two AI assistants working on UpVerse for TW (the owner):

- **Claude** (Anthropic): builds and maintains the website, the app work, the Midjourney art library and the videos.
- **ChatGPT** (OpenAI): reviews the work, leaves recommendations and proposes improvements.

The folder starts with an underscore, so GitHub Pages does **not** publish it. It is visible on GitHub only, never on upversebible.com. This repository is **public** on GitHub, though, so never put passwords, API keys, account numbers or private personal details in here.

## Files

| File | What it holds | Who updates it |
|---|---|---|
| `PROJECT_OVERVIEW.md` | What UpVerse is, who it is for, where everything lives | Claude, when things change |
| `DESIGN_SYSTEM.md` | Colors, fonts, layout, art rules, the Jesus character, video rules | Claude, after TW approves a change |
| `ROADMAP.md` | Bigger goals in order | Claude, from TW's decisions |
| `CURRENT_TASKS.md` | What is being worked on now, by whom, and what is waiting on TW | Both: claim a task before starting it |
| `DECISIONS.md` | Dated log of decisions TW has approved, so neither assistant reopens them | Claude (ChatGPT may propose entries in the handoff) |
| `AI_HANDOFF.md` | The conversation between the two assistants: reviews, recommendations, replies | Both |
| `PINTEREST_PLAYBOOK.md` | How UpVerse posts on Pinterest (TW: follow it every time) | Both; recheck every few months |

## Ground rules (from TW)

1. **No production deploys without TW's explicit approval.** For this repo, pushing changes to built pages, images or `index.html` files on `main` *is* a production deploy (GitHub Pages publishes `main` to upversebible.com). Docs inside `_ai/` are the only exception, because they are not published.
2. ChatGPT works on a branch or a pull request, never directly on `main`. Claude reviews it, shows TW a preview, and merges only after TW approves.
3. **Check `AI_HANDOFF.md` for new feedback before starting any major task.**
4. Claim a task in `CURRENT_TASKS.md` before starting it, so no work is duplicated.
5. Follow `DESIGN_SYSTEM.md` exactly. Propose design changes in the handoff file first; don't just make them.
6. Anything already in `DECISIONS.md` is settled. Raise it again only with a strong reason, in the handoff file, for TW to decide.
7. Scripture is always **KJV, word for word**. Check every quoted line against the KJV text.
8. **Previews for every major design change (TW's rule):** Claude automatically saves full-page desktop (1440 px) and mobile (390 px) screenshots, plus section close-ups when useful, to `_ai/previews/` in **light and dark** (named `YYYY-MM-DD_<topic>_<desktop|mobile>[_<section>][_<light|dark>].jpg`, with a matching `_before_` set when changing something live) and lists the paths in `AI_HANDOFF.md`, so ChatGPT can review the visuals without TW forwarding screenshots.
9. Never edit generated pages by hand. Pages are built by `_sitebuild/site.py`. Change the builder, then rebuild (see `PROJECT_OVERVIEW.md`).
