# UpVerse archaeology news: data files

Nothing in this folder is published as a page (folders starting with `_` are skipped by GitHub Pages).

- `articles/<slug>.json`: one news article. Only `"status": "published"` (or `"scheduled"` with `publish_on` on or before today) is rendered.
- `ark_updates.json`: dated entries added to the Noah's Ark investigation timeline. Only `"status": "published"` is shown. Never delete old entries.
- `image_licenses.json`: license record for every image used (written by the site build).

Publish with: `python3 _tools/news_publish.py`, then commit and push.

**Rule:** an item becomes `published` only after the editor approves it in the UpVerse Editorial Dashboard.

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
  "image": null,
  "seo_title": "Under 60 characters | UpVerse Bible",
  "seo_description": "Under 155 characters."
}
```

## Ark update fields

```json
{"date": "2027-02", "label": "February 2027", "added": "2027-02-10", "text": "What changed, in our own words.",
 "source": "Institution or publication", "url": "https://...", "evidence": "investigation", "status": "published"}
```
