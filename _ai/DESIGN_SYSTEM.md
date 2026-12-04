# UpVerse design system

_Last updated: Dec 3, 2026 (Claude). Change this file only after TW approves a design change._

## Brand
- Logo: a red 3D cross with a gold crown of thorns on white.
- Mood: premium, reverent, cinematic, readable. No purple or pink in the brand UI.
- Tagline: "Scroll verses, not reels." CTA: "Search UpVerse Bible on the App Store."

## Website: "Option 2.1 Premium Editorial" (homepage, live since Dec 3, 2026)
The styles are scoped under `.h21` in `_sitebuild/home_en.py`. Other pages still use the earlier "Clean Product" theme (`theme.py`). A site-wide header/footer rollout in the new style is planned (phase 2).

| Token | Light | Use |
|---|---|---|
| `--ivory` | `#F8F6F0` | section backgrounds |
| `--paper` | `#FFFFFF` | cards |
| `--ink` | `#24221F` | text |
| `--mut` | `#58534B` | secondary text |
| `--burg` | `#8B2332` | accent, buttons, labels (hover `#721C29`) |
| `--gold` | `#A18A5D` | thin accents only; fails AA for text on ivory, so never use it for body text |
| `--hl` | `#E6E1D6` | borders |
| `--night` | `#1C1A17` | dark bands (Story of Eternity) |

- Dark theme: an on/off toggle, plus `prefers-color-scheme` (tokens overridden in `home_en.py`). Light is the default.
- Fonts: **Playfair Display** 500/600 for headings and verse quotes; **Inter** for UI and body text.
- Body text is at least 16–17 px, and tap targets are at least 44 px. The audience includes older readers, so keep navigation simple and obvious.
- Contrast: burgundy on ivory 8.15:1, ink on ivory 14.68:1. Keep text at WCAG AA or better.
- Text size controls (A / A+ / A++) are stored in `localStorage` key `upv_fs`.
- **No "AI-generated" or "AI-assisted" captions or labels on website art** (TW's decision). AI labels go on social posts only.

## The Story of Eternity (timeline, `/story-of-eternity/`)
- Dark cinematic book: near-black `#0B0A09`, ink `#EDE6D8`, muted `#C4BCAE`, dim `#9E9789`, scarlet `#B3262D`.
- Type: **Playfair Display** (titles, headings, Scripture, drop caps) plus **Inter 600** for small uppercase labels (since Dec 3, 2026).
- Art is shown in grayscale: Doré engravings (1866, public domain) plus UpVerse art (`UV-*` plates, credited "UpVerse original art"). New UpVerse art is added through `_sitebuild/eternity/art_meta.json` + `map.py`, with files in `story-of-eternity/art/` (480 and 1000 px webp).

## Red letters (Jesus' words)
- App: true Bible red `#D61220`, bold, with a crisp (not blurry) black shadow on photo backgrounds.
- Website: the burgundy accent for quote emphasis. Red-letter text in the reader uses the site's red-letter class.

## Scripture
- **KJV only, word for word.** On screen, use standard KJV capitalization (lowercase after colons, e.g. "and there was light"). The app capitalizes after colons and semicolons; the website and videos follow standard KJV.
- Always show the reference, e.g. "John 12:32 (KJV)".

## Art direction
- Primary art: Midjourney V7. Styles:
  - **A, Cinematic realism**: historical film stills, natural light.
  - **B, Black-and-white cinematic**: charcoal, engraving, chiaroscuro, optional scarlet accent (matches the Cinematic Scripture videos).
  - **C, Baroque sacred fine art**: oil-painting brushwork; charcoal, midnight blue, antique gold, ivory, restrained scarlet.
  - **D, Glorified Christ**: white garments, divine light, heavenly hosts (Resurrection, Ascension, Revelation).
- **Angels are always male.**
- **Jesus is never shown weak or crying.** He is strong, calm and steady.
- Every pick must have visible eyes (no hidden or missing faces), unless the scene is deliberately from behind (the Eli/Joy series).
- Characters must stay identical across every scene of a story. Check each image against the reference before using it.
- No text over faces.

## The UpVerse Jesus: UV-CHAR-JESUS-001 (locked)
- The **only** Jesus for every video (including black and white), website, gallery and promo. Approved and locked by TW on Dec 3, 2026. **Do not introduce a different face or a "refined" version without TW's approval.**
- Master: Midjourney job `836c965b-6af3-4183-b1a8-5fb7a17e4772`, image index 0. URL: `https://cdn.midjourney.com/836c965b-6af3-4183-b1a8-5fb7a17e4772/0_0.png`
- Use it as the Omni Reference: `--oref <master URL> --ow 200–400` (V7). Keep style references (`--sref`) separate from the face reference.
- Permanent identity text, included in every Jesus prompt:
  > Jesus Christ, a first-century Galilean Jewish man about 32 years old, long dark brown naturally wavy hair falling past the shoulders with a natural center part, full dark brown beard with natural variation and a few lighter strands, long narrow elongated face, prominent straight nose with a strong natural bridge, deep-set hazel-brown eyes, olive skin with realistic texture and faint pores, defined cheekbones, subtle natural facial asymmetry, compassionate peaceful and authoritative expression, masculine but gentle, plain undyed rough linen tunic
- Only the scene, pose, expression, clothing, angle, lighting and style change between images.

## Video rules (vertical 1080×1920)
- **Safe zone:** all text, faces and CTAs between y 285 and y 1248, at least 65 px from the left and 192 px from the right.
- Jesus' words in bold red serif with a crisp black shadow.
- Every video ends with the UpVerse outro (CTA, icon, App Store badge, "Search UpVerse Bible") plus the "UpVerse, out now on the App Store" voice.
- Narration voice: "Michael" (male). No female narrators.
- Kling is used only for lip-synced talking shots. Everything else is Midjourney.
