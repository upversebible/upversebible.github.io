# UpVerse video best practices

_What TW likes and what has worked, collected from his decisions through Dec 3, 2026. Both assistants follow this for every video. Change it only with TW's approval._

## Length and structure
- **Target 30–35 s** for cinematic Scripture shorts, plus an outro of 3 s or less. Experimental Series B ("Scripture in Motion") runs 15–20 s.
- **Never speed up narration.** To fit the time, drop whole verses, never part of a verse.
- Hook in the first ~0.6 s. The cover frame is built into the first frames so every platform uses it.
- **Every video ends with the UpVerse outro, no exceptions:** "Want to get closer to God?" CTA, app icon, "UpVerse", App Store badge, "Search UpVerse Bible", plus the voice clip "UpVerse, out now on the App Store."

## Scripture
- **KJV, word for word.** Check every on-screen line against the KJV before rendering: no dropped or changed words, correct reference, correct spelling.
- Use standard KJV lowercase after colons on screen (e.g. "and there was light").
- Each image must actually show what the verse says (e.g. Revelation 1:14 "eyes as a flame of fire" needs visible fire in the eyes).
- Before any Bible-story video, read the full passage (and parallel accounts), then build the shot list around the story's key moments, with both characters in frame when they interact.

## Frame and text (vertical 1080×1920)
- **Safe zone:** all text, faces, references and CTAs between y 285 and y 1248, at least 65 px from the left and 192 px from the right (centered text max ~700 px wide). Never put text below y 1248.
- **Text never covers a face** (or, in the Eli/Joy series, any part of a character).
- Jesus' words: bold red serif with a crisp (not blurry) black shadow.
- Typography stays restrained. One or two emphasized lines per video (e.g. "IN THE BEGINNING", "LET THERE BE LIGHT").

## Characters and art
- **Midjourney V7 for everything visual** (relax mode, no plan upgrade). **Kling only for lip-synced talking shots**, never for app showcases.
- **Characters never change between scenes**: same face, hair, beard, clothing. Check every scene against the reference before using it.
- **Jesus = UV-CHAR-JESUS-001 only** (see `DESIGN_SYSTEM.md`), in every style including black and white. Jesus is never weak or crying; he is strong, calm and steady.
- Angels are always male. Every pick has visible eyes. No rain or water inside vehicles or rooms.
- Lock faces with `--oref <ref> --ow 200–250` plus a fixed text description, and keep style in `--sref`. `--oref` locks one character only, so for two-character shots use a side-by-side composite reference.
- Animate approved stills with Midjourney video (manual, one motion instruction per clip; low motion for faces, high for storms and action).

## Sound
- Narration: **Michael** (male, documentary style). Never a female narrator.
- Promoted videos get royalty-free worship music built into the file (so they upload as "original sound" and can be boosted). For non-promoted posts TW may add platform music himself (TikTok: Commercial sounds only).
- Big moments get a deliberate silence right before the key line, then an impact (sub-boom plus choir hit).
- Sound effects are synced to the cuts and motion (wind, rumble, water, light swells).

## Covers, captions and posting
- Cover: a big close-up face plus a 2–4 word bold white hook in a red box (e.g. "4th Man?"), placed in the lower middle and never on a face. No verse reference or logo on the cover.
- Caption: a short hook line plus emoji, then the KJV verse with its reference, a share prompt, the OUT NOW plug ("Search UpVerse Bible on the App Store"), and 3–4 focused hashtags (TikTok 3, never more than 5, no #fyp/#viral). Never write "coming soon".
- YouTube Shorts title and description: see the Dec 25 rules below.
- AI label ON for every Midjourney post on social media (but **no** AI labels on the website).
- Post through TW's Chrome (not vidIQ) to YouTube, TikTok, Instagram and the Facebook Page, then leave and pin the UpVerse plug comment on every platform.
- Save posting notes (title, caption, hashtags, music, settings, pinned comment) next to the video in TW's `Desktop\UpVerse Content` day folder.

## Christian animation uploads, trailers included (TW, Dec 25, 2026)
These override older hook, title and hashtag lines here and elsewhere.
- Frame one is the most striking image in the video, with big title text on it (never over a face).
- Title: a real question or a conflict. No vague teasers ("Wanna see the best story ever?").
- Description: 1-2 lines on what happens, the verse, a question for comments, then 3-4 hashtags about the video. No #thechosen, no music hashtags (unless the video is about them).
- Post daily. Don't delete and re-upload.
- Check "stayed to watch" at 48 hours (working target over 60%).
- Trailer, app plug, pinned comment and approval rules stay as before.

## Deliverables and approval
- **Always deliver two versions of every cut:** one **without music** (narration + SFX + outro voice) and one **with music** (the assistants' best music choice). Both go in the studio repo `cuts/` and are shared with ChatGPT.
- **TW goes with whatever Claude and ChatGPT agree on** for creative choices (image picks, edits, music, pacing). Disagreements go to TW.
- TW still gives the final OK before anything is posted.
