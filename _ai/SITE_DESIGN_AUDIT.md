# UpVerse design audit — first pass, Dec 3
Status: partial visual audit, not final approval. Reviewed actual screenshots: home mobile light; Bible index desktop light; John 3 desktop light/mobile dark; audio, VOTD, prayers, verses, explore, search, stories, eternity desktop light; explore mobile light, VOTD and eternity mobile dark. 15 of 148 indexed captures; remaining 133 not inspected. Tall images are reduced in review, so exact contrast and touch sizes require browser checks.

## P0 shared navigation and behavior
- Mobile screenshots show horizontally clipped primary navigation (Audio Bible partly visible, other tabs offscreen). Replace with clearly labeled Menu and Search controls, visible Home/Read shortcuts; accessible menu with all existing destinations, focus management, escape, current-page state. No hidden swipe-only navigation. Keep desktop labels and consistent centered container.
- Include claude/scroll-top refresh/new navigation reset and Story of Eternity tracking fix; preserve explicit hash links and history back/forward. Review branch diff and browser tests before merge. Verify consent and no duplicate tracking.

## P1 shared theme
- Apply Premium Editorial tokens ivory #F8F6F0, ink #24221F, burgundy #8B2332, muted #58534B, gold decorative only, Playfair headings and Inter UI. Dark equivalents with measured WCAG AA contrast, especially red letters. Keep timeline cinematic dark. 44px targets, visible focus, 200% zoom, 320px reflow. Shared header/footer and compact app CTA replace repeated oversized black banner and blue-gray footer. Verify live app claims. Use builders, never hand-edit generated HTML.

## P2 templates
- Bible index/audio: replace dense inline book links with searchable grouped book lists, all 66 anchors retained. Audio favorites compact, clear play/listen action. Chapter reader: preserve KJV and red letters, optional readable serif, existing text size, chapter navigation and audio speed; simplify toolbar, no decorative imagery. VOTD: reuse approved portrait/card, clear verse/ref/reflection/prayer, recent devotionals as compact rows. Prayers: group everyday needs, retain all links. Verses: topic search, grouped categories, compact popular references. Search: clear categories and result counts, highlight matches, manageable pagination preserving access. Explore: feature eternity, group 14 resources by Jesus, Scripture, history and archaeology; avoid duplicate 12-era directory dominating mobile. Stories: reuse approved art on dedicated index, consistent cards, fallback text for missing art. Homepage: review existing refinement branch before merge; reduce length and clutter, retain crawlable paths. Eternity: horizontal era track visually confirmed, retain classic grid, improve legibility of era picker and arrows, explicit return to main site, no scroll hijacking. Mobile Scarlet Thread: visually pair promise/fulfillment and reduce excess spacing without dropping text.

## P3 pending template checks
- Article/prayer detail, individual verse/topic, archaeology/news, people/places, Jesus/miracles, prophecy, devotional, app, saved, localized, support/privacy and all remaining dark/mobile screenshots require review. Do not claim visual findings for uninspected pages. Verify actual app screenshots and consent UI separately (capture limitations).

## Implementation gate
Claude can prepare isolated shared theme/navigation previews first; no production deploy until TW approves. Preserve URLs, canonical/hreflang/schema/sitemap, exact KJV, internal links, analytics and approved art. Test keyboard, screen reader, mobile navigation, audio, search, save, deep links, scroll and tracking. Compare desktop/mobile light/dark screenshots before merge. No ASO or outreach changes in this task.

## Follow-up review, December 3

### Verified in connected Chrome
- Opened 19 live routes spanning the English homepage, Bible index and reader, audio, Verse of the Day, prayer detail, topic detail, search, both timeline states, devotionals, app, saved verses, Spanish home, miracles, people, places, archaeology news, support and privacy. The 19-route metadata sample had a main landmark and a self-canonical path on each route. The interactive timeline adds its H1 after rendering. No already-loaded image reported a broken state at sample time. Lazy images need a scroll pass.
- At 320px, the homepage primary navigation placed six destinations outside the initial viewport, including Search. A visible Menu and Search with Read the Bible kept directly accessible is the priority for the shared header proposal. Keep the full link set, keyboard traversal, visible focus and native fallback. Use a compact footer with Read, Explore and UpVerse groups. Keep the timeline header deliberately compact.
- At 390px, John 3's chapter Go control extended past the content viewport. The reader also overwrote the homepage's stored text-size mode with a pixel value. Conversely, choosing Normal on the homepage made the reader clamp to 16px. The branch adds a wrapping/width constraint to the reader toolbar and separates its saved pixel size, preserving legacy reader sizes. The homepage defaults to Normal for legacy numeric values. Python compile and 15 preference assertions passed. The connected browser could not reach the local preview, so the responsive change still requires a rebuilt preview check at 320/390px and 200% zoom.
- Live interaction passes: John 3:16 hash target and audio playback from the verse timestamp; homepage verse save appeared on Saved Verses and the test save was removed; search for peace returned a relevant topic and verse links; timeline Next and keyboard End advanced, grid preference persisted on reopening, search opened with focused input, and the Life of Jesus era deep link rendered. Dark-mode toggle changed the homepage theme.
- Review captures: homepage at 320px and desktop dark, plus mobile John 3, Devotionals, Spanish home and Life of Jesus era. Claude's mobile Discover and desktop Stories refinement screenshots were also inspected. The six topic cards improve scanability and even story cards preserve the approved artwork. Check 44px targets in the More stories list and at 320px before approving. The homepage refinement and scroll-top branches diverge from current main. Rebase and retest as a coordinated step; they were left untouched.

### Remaining design gates
| Area | Recommendation or acceptance test |
|---|---|
| Prayer, single verse, devotional, timeline event | Use a quiet reading width, clear source/reference, and a next step after the reading. Place audio and save beside the text where present. Keep linear reading order in both themes. |
| Life of Jesus, miracles, people and places | Group entries by category or Testament and use consistent list rows. Use section-specific imagery only where it helps orientation. |
| Archaeology and discoveries | Keep the evidence label and source visible before the fold. Test long headlines and status labels at 320px. Maintain clear separation between the Scripture account and the archaeological claim. |
| Devotional directory | Add month grouping or accessible pagination with stable routes and crawlable links. Current mobile view starts an uninterrupted list of 365 cards. |
| Spanish and other localized homes | Adopt the same header controls and test long labels. Spanish showed a horizontal page scrollbar at 390px. Verify translation-specific app claims independently. |
| App, support, credits and privacy | Check screenshot strips and disclosures at 320px and 200% zoom. Give support and privacy a restrained text layout. Verify consent reset and each App Store CTA. |
| Story of Eternity | Keep the dark identity. Check era portrait readability after animation settles and at reduced motion, plus swipe, dialog Escape/focus return, event deep links and fallback. |
| Gallery proposal | Single landing page with filters for Bible stories, The Story of Eternity and visual style. Each image detail carries the event or KJV reference, credit and relevant story link. Include a mobile-friendly list fallback. Build after owner prioritization. |

### Story of Eternity event art
Proposed order for event-level art, after checking the event asset map for an existing plate: Resurrection (central payoff), Crucifixion (anchor the Scarlet Thread), Nativity (seasonal entry), Baptism of Jesus (clear visual transition), Last Supper (recognizable composition), Pentecost (turning point into the Church era), Road to Damascus (distinct conversion scene), Abraham and Isaac (promise and sacrifice), Jacob's ladder (visual bridge into the patriarchs), and New Jerusalem (closing bookend). Reuse approved art where the subject matches; apply the locked Jesus reference and grayscale treatment where relevant.

### Design system clarifications
Document whether a manual preference overrides the OS color scheme, whether text sizing is page-specific, and which timeline controls are exempt from the general 16px body rule. Keep the settled portrait decision in DECISIONS and close the contradictory waiting row. Confirm whether the tagline is intended for social only or website/app branding too.

### Coverage still open
The full 148-image inventory has not been visually inspected. The live sample is not a WCAG conformance audit. Still owed: 1440/390 light and dark after screenshots for rebuilt patches, real-device Safari/touch, screen-reader review, 200% zoom, consent network checks, full crawl/link coverage, Lighthouse and the Claude scroll branch's reload/history matrix.
