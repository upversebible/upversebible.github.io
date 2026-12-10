# UpVerse archaeology news: data files

Nothing in this folder is published as a page (folders starting with `_` are skipped by GitHub Pages).

- `articles/<slug>.json`: one news article. Only `"status": "published"` (or `"scheduled"` with `publish_on` on or before today) is rendered.
- `ark_updates.json`: dated entries added to the Noah's Ark investigation timeline. Only `"status": "published"` is shown. Never delete old entries.
- `image_licenses.json`: license record for every image used (written by the site build).

Publish with: `python3 _tools/news_publish.py`, then commit and push.

**Rule:** an item becomes `published` only after the editor approves it in the UpVerse Editorial Dashboard.


**Images are required (TW, Dec 10 2026):** every published article must have an image. Find an openly licensed, commercial-use photo on Wikimedia Commons (CC0, public domain, CC BY, CC BY-SA; check the license via the Commons API `prop=imageinfo&iiprop=url|size|extmetadata` or the file page). A contextual photo of the site, region or a comparable artifact is fine (`contextual: true`). Add the record to `_sitebuild/arch_images.py` (`_img(...)` hotlinks Commons) and to `image_licenses.json`, then set `image.ref`. Never press/agency photos. If no licensed image can be found, the item is not ready to publish.

## Article fields

```json
{
  "slug": "short-url-slug",
  "status": "published",
  "kind": "news",
  "published": "2027-01-15",
  "updated": "2027-01-15",
  "publish_on": "2027-01-15",
  "headline": "Accurate headline",
  "intro": "One or two sentence summary.",
  "evidence": "established | corroboration | investigation | debated | unverified | discredited",
  "verification": "preliminary | official | peer-reviewed | confirmed",
  "sections": [["What researchers discovered", ["paragraph", "paragraph"]], ["Historical context", ["..."]], ["Connection to Scripture", ["..."]]],
  "verses": ["John 9:7"],
  "establishes": ["..."],
  "uncertain": ["..."],
  "timeline": [["event-slug", "Event title"]],
  "people": [["person-slug", "Name"]],
  "prophecies": [["prophecy-slug", "Title"]],
  "discoveries": [["discovery-slug", "Title"]],
  "sources": [{"label": "Institution: title", "url": "https://...", "original": true}],
  "significance": 2,
  "image": {"ref": "Tell es-Sultan, ancient Jericho", "contextual": true, "caption": "Optional caption override"},
  "seo_title": "Under 60 characters | UpVerse Bible",
  "seo_description": "Under 155 characters."
}
```

## Ark update fields

```json
{"date": "2027-02", "label": "February 2027", "added": "2027-02-10", "text": "What changed, in our own words.",
 "source": "Institution or publication", "url": "https://...", "evidence": "investigation", "status": "published"}
```

## Images, significance and the homepage

- `image` is `null` or `{"ref": <exact "title" of an approved, commercial-use record in image_licenses.json>, "contextual": true|false, "caption": optional, "alt": optional}`. The publisher refuses to run if the ref is not an approved commercial-use image. `contextual: true` labels the photo "Contextual photograph — not the newly reported discovery". New images must be added to `_sitebuild/arch_images.py` (license checked on the Commons file page) so a full site build keeps them in image_licenses.json.
- `significance` (1-4, default 2). The homepage "Latest Biblical Discoveries" section (between `<!--HOME-NEWS-->` markers in index.html, rendered by `home_news_block`) shows the 3 newest published articles with significance >= 2 and is empty until one is published.

## Site maintenance tools (in _tools/)

- `app_claims.py current|v16`: switches the website's description of the iPhone app between the live 1.5 wording and the 1.6 wording (chapter audio). Run `v16` only after 1.6 is live on the App Store.
- `analytics.py --goatcounter CODE --apple-pt N` (or `--off`): cookieless GoatCounter analytics and App Store campaign tokens on every page, plus the privacy-policy paragraph. Off until codes are given.
- `sitemap_dates.py`: sitemap `<lastmod>` changes only when a page's main content changes (hashes in `_news/page_hashes.json`). Used by the publisher and the full build.
- `ld_enrich.py`: completes Article structured data (publisher, author, image, dateModified; datePublished only for pages first seen from 2026-12-04). Used by the publisher and the full build.
