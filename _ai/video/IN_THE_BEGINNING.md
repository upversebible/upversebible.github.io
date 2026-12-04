# IN THE BEGINNING: image references and scene map

_Video for Dec 4, 2026. Genesis 1:1–4 (KJV). 9:16, 1080×1920, about 32 s. Owner: Claude. Last updated: Dec 3, 2026._

## Length decision
Michael's narration of Genesis 1:1–5 runs about 38.9 s, which is over the 30–35 s target. Narration is never sped up, and verses are never cut mid-sentence. **Plan: Genesis 1:1–4 (29.4 s) plus the outro (about 3 s), about 32.5 s total.** Verse 5 ("And God called the light Day…") is dropped as a whole verse. If TW wants verse 5, the video becomes about 42 s. That decision needs TW.

Narration source: `upversebible/upverse-audio` → `kjv3/b0_c1.m4a` (Genesis 1). Verse starts: v1 0.00, v2 4.49, v3 16.81, v4 21.85, v5 29.38 s. Pauses detected at 0.95, 3.85, 5.85, 7.2, 11.25, 16.45, 18.05, 19.3, 21.45, 23.5, 24.75, 26.4, 29.0 s.

## Approved images (locked)
| ID | File (TW Desktop) | Source | Use |
|---|---|---|---|
| UV-EVT-B-201 | `Approved Photos\06 In the beginning God created the heaven and the earth - Genesis 1-1.png` (golden upscale, 1676×938) | Midjourney job `beea55b4-ad1b-47c1-a578-27518e64f989`, image index 1 → `https://cdn.midjourney.com/beea55b4-ad1b-47c1-a578-27518e64f989/0_1.png` | Scene 6 climax: the Earth and heaven reveal (16:9 image, slow vertical pan across it in the 9:16 frame) |

Optional alternates (in `UpVerse Creative Library\02_Biblical_Events\Creation…`, not yet approved for this video): `UV-EVT-B-206/207_creation-light-alt-*`.

## Style lock for the new images
- Style C, Baroque sacred fine art: charcoal, midnight blue, antique gold, ivory. Starts in darkness and builds toward light.
- Style reference for every new image: `--sref https://cdn.midjourney.com/beea55b4-ad1b-47c1-a578-27518e64f989/0_1.png --sw 200`
- Common suffix: `--ar 9:16 --style raw --stylize 250 --v 7 --no text, watermark, people, buildings, planets in frame, spacecraft`
- No figures in scenes 1–5. God is shown only through light. Angels in scene 6 are male (already true in the approved image).

## Scene map
| # | Time (s) | Narration (KJV, word for word) | Image | Motion | Sound | On-screen text (safe zone y 285–1248) |
|---|---|---|---|---|---|---|
| 1 | 0.0–4.5 | "In the beginning God created the heaven and the earth." | NEW S1, primordial darkness | very slow push-in, drifting particles | low drone, distant wind, soft choir breath | **IN THE BEGINNING** (large, spaced serif, ivory, center ~y 760), fades in at 0.4 s |
| 2 | 4.5–11.2 | "And the earth was without form, and void; and darkness was upon the face of the deep." | NEW S2, the formless deep | slow downward tilt, mist parallax layer | deep rumble, water swell | small ivory caption: "without form, and void" (~y 1100) |
| 3 | 11.2–16.8 | "And the Spirit of God moved upon the face of the waters." | NEW S3, the Spirit over the waters | lateral drift, light ripple across water | rising wind, strings begin | "the Spirit of God moved upon the face of the waters" (~y 1100) |
| 4 | 16.8–18.0 | "And God said," | S3 holds, darkens to near-black | stop all motion | **all music and SFX cut to silence just before "Let"** | none |
| 5 | 18.0–21.9 | "Let there be light: and there was light." | NEW S5, light bursting through the darkness | impact: white flash to full frame, camera shake 2 frames | sub-boom plus choir hit on "light" (~19.0 s) | **LET THERE BE LIGHT** (large, gold/ivory, center ~y 700) |
| 6 | 21.9–29.4 | "And God saw the light, that it was good: and God divided the light from the darkness." | UV-EVT-B-201 (approved Earth and angels) | slow vertical pan from the light at the top down to the Earth, god rays, light particles | full choir and orchestra builds to the peak at ~27 s | "and God saw the light, that it was good" (~y 1150) |
| 7 | 29.4–32.5 | (outro voice) "UpVerse, out now on the App Store." | UpVerse outro card | fade from Earth glow | choir resolves, soft | "Experience His Word." + UpVerse logo + App Store badge + "Search UpVerse Bible" |

Reference line under the title in scene 1 or 6: "Genesis 1:1–4 (KJV)".

## Midjourney prompts for the 4 missing images
Generate in relax mode. TW picks one of the 4 images from each job.

**S1, primordial darkness**
```
Monumental Baroque oil painting of the primordial void before creation, endless deep darkness of charcoal and midnight blue, the faintest distant glow of antique gold far above, subtle drifting cosmic dust, vast sacred silence, visible refined brushwork, antique canvas texture, chiaroscuro, museum-quality biblical masterpiece --ar 9:16 --style raw --stylize 250 --v 7 --sref https://cdn.midjourney.com/beea55b4-ad1b-47c1-a578-27518e64f989/0_1.png --sw 200 --no text, watermark, people, buildings, planets, stars field, spacecraft
```

**S2, the formless deep**
```
Monumental Baroque oil painting of the formless deep, a dark endless primeval ocean under total darkness, heavy black waves and swirling mist, charcoal and midnight blue, faint ivory highlights on the water surface, no land, no horizon line, overwhelming scale, visible refined brushwork, antique canvas texture, chiaroscuro --ar 9:16 --style raw --stylize 250 --v 7 --sref https://cdn.midjourney.com/beea55b4-ad1b-47c1-a578-27518e64f989/0_1.png --sw 200 --no text, watermark, people, boats, land, buildings, moon, sun
```

**S3, the Spirit over the waters**
```
Monumental Baroque oil painting of the Spirit of God moving upon the face of the dark waters, a soft sweeping breath of pale golden light and wind gliding low over a vast black primeval ocean, mist lifting in spirals, charcoal, midnight blue and antique gold, reverent and mysterious, visible refined brushwork, antique canvas texture, chiaroscuro --ar 9:16 --style raw --stylize 250 --v 7 --sref https://cdn.midjourney.com/beea55b4-ad1b-47c1-a578-27518e64f989/0_1.png --sw 200 --no text, watermark, people, dove, bird, boats, land, buildings
```

**S5, let there be light**
```
Monumental Baroque oil painting of the first light of creation bursting through absolute darkness, a blinding radiant column of ivory and antique gold light tearing open black clouds above a dark primeval ocean, god rays exploding outward, the light reflected across the waters, overwhelming divine power, visible refined brushwork, antique canvas texture, dramatic chiaroscuro --ar 9:16 --style raw --stylize 300 --v 7 --sref https://cdn.midjourney.com/beea55b4-ad1b-47c1-a578-27518e64f989/0_1.png --sw 200 --no text, watermark, people, sun disk, planets, buildings
```

**Backup, a 9:16 version of the approved Earth image** (only if the pan across the 16:9 image looks weak)
```
https://cdn.midjourney.com/beea55b4-ad1b-47c1-a578-27518e64f989/0_1.png Monumental Baroque oil painting, the newly created Earth suspended in space seen from above, male angels with great wings standing on the curve of the planet, countless heavenly hosts in golden clouds, divine light pouring from the top, antique gold, ivory, midnight blue, visible brushwork --ar 9:16 --iw 0.8 --style raw --stylize 300 --v 7 --no text, watermark, city lights, buildings, spacecraft, ground
```

## Library filenames (when approved)
- `UV-EVT-B-210_in-the-beginning-void.png` (S1)
- `UV-EVT-B-211_formless-deep.png` (S2)
- `UV-EVT-B-212_spirit-over-waters.png` (S3)
- `UV-EVT-B-213_let-there-be-light.png` (S5)

Category: "In the beginning God created the heaven and the earth" (Genesis 1). Approved picks go to `Approved Photos` and the gallery.

## Checks before render
- Every on-screen line is checked word for word against the KJV. Use standard KJV lowercase after colons ("and there was light").
- Text stays inside the safe zone and never sits over a face (scene 6 angels).
- The video ends with the UpVerse outro plus the "UpVerse, out now on the App Store" voice.
