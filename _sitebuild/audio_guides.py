"""Reader shortcuts for selected chapters. Reuse the reader's own verse timings and player."""
import html
import json
import re

# Durations measured from the chapter audio, rounded to the nearest second.
GUIDES = {
    "psalms/46": {
        "name": "Psalm 46", "seconds": {"BSB": 93, "KJV": 101},
        "title": "Be Still and Know",
        "description": "Hear all 11 verses or jump to verse 10, “Be still,” and read what it means in context.",
        "verses": [(1, "God is our refuge"), (7, "The Lord is with us"), (10, "Be still")],
        "related": ("/verses/psalm-46-10/", "What does Psalm 46:10 mean?"),
    },
    "luke/12": {
        "name": "Luke 12", "seconds": {"BSB": 547, "KJV": 634},
        "title": "The Rich Fool and Worry",
        "description": "Follow all 59 verses or jump to the parable of the rich fool and Jesus’ words about worry.",
        "verses": [(16, "The rich fool"), (22, "Do not worry"), (32, "Little flock")],
        "related": ("/devotional/luke-12-22/", "Read the devotional on Luke 12:22"),
    },
    "acts/18": {
        "name": "Acts 18", "seconds": {"BSB": 278, "KJV": 314},
        "title": "Paul in Corinth",
        "description": "Follow Paul in Corinth or jump to Aquila and Priscilla, the Lord’s vision (v. 9) and Gallio’s court.",
        "verses": [(2, "Aquila and Priscilla"), (9, "The Lord’s vision"), (12, "Paul before Gallio")],
        "related": ("/biblical-archaeology/gallio-inscription/", "The Gallio inscription and Acts 18"),
    },
}


def clock(seconds):
    return "%d:%02d" % divmod(round(seconds), 60)


def audio_guide(path, page):
    edition, _, ref = path.strip("/").partition("/")
    data = GUIDES.get(ref)
    if not data or edition not in ("bible", "bsb"):
        return page
    version = "BSB" if edition == "bsb" else "KJV"
    seconds = data["seconds"][version]
    name = data["name"]
    title = html.escape(f'{name} Audio ({version}) — {data["title"]} | UpVerse')
    credit = " read by Barry Hays" if version == "BSB" else ""
    desc = html.escape(f'Listen to {name} ({version}){credit} in {clock(seconds)}. {data["description"]}')
    page = re.sub(r'<title>[^<]*</title>', f'<title>{title}</title>', page, count=1)
    for field, value in (("title", title), ("description", desc)):
        page = re.sub(r'(<meta (?:property|name)="(?:og:|twitter:)?' + field + r'" content=")[^"]*',
                      lambda m: m[1] + value, page)

    def duration(match):
        graph = json.loads(match[2])
        for item in graph.get("@graph", []):
            if item.get("@type") == "AudioObject":
                item["duration"] = "PT%dM%dS" % divmod(seconds, 60)
                return match[1] + json.dumps(graph) + match[3]
        return match[0]

    page = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', duration, page, flags=re.S)
    page = re.sub(r'(<p class="rds">[^<]*?)(?: · \d+:\d+)?</p>',
                  lambda m: m[1] + " · " + clock(seconds) + "</p>", page, count=1)
    links = []
    for verse, label in data["verses"]:
        timing = re.search(fr'<p id="v{verse}" data-t="([\d.]+)">', page)
        if not timing:
            raise ValueError(f"Missing timing for {path} verse {verse}")
        start = clock(float(timing[1]))
        links.append(f'<a href="#v{verse}" style="display:inline-flex;align-items:center;min-height:44px" '
                     f'aria-label="Play {name}:{verse} at {start}, {label}">{start} · {label} (v. {verse})</a>')
    url, text = data["related"]
    nav = ('<nav id="chapter-cues" aria-label="Listen by passage" style="margin:10px 0 16px">'
           '<strong>Listen from a verse</strong><div style="display:flex;flex-wrap:wrap;gap:0 18px">'
           + ''.join(links) + f'</div><a href="{url}">{text}</a></nav>')
    # The ordinary fragment links also work with JavaScript disabled. Playback requires a user gesture.
    script = """<script>(function(){
var nav=document.getElementById('chapter-cues');
nav.addEventListener('click',function(e){
  var a=e.target.closest('a[href^="#v"]');
  if(!a||e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
  var control=document.querySelector(a.hash+' a.vn');
  if(!control)return;
  e.preventDefault();
  control.click();
});
})();</script>"""
    block = '<!--chapter-guide-->' + nav + script + '<!--/chapter-guide-->'
    page = re.sub(r'<!--chapter-guide-->.*?<!--/chapter-guide-->', '', page, flags=re.S)
    target = '<p class="rhint">'
    if target not in page:
        raise ValueError("Reader hint missing: " + path)
    return page.replace(target, block + target, 1)


BOOK_INTROS = {
    "genesis": "Genesis opens with the creation of the world. From chapter 12, follow one family through Abraham’s journey, Jacob’s return home and Joseph’s reunion with his brothers in Egypt.",
    "job": "Job’s friends sit with him in silence for seven days. When they begin to speak, they disagree about why he suffers. Read Job’s own words in chapter 3 before turning to the Lord’s reply in chapter 38.",
    "exodus": "Moses first hears God call his name at a burning bush. Later he returns to the mountain with a people who have walked out of Egypt. Follow their journey from slavery to Sinai.",
    "leviticus": "What did worship at the tabernacle involve? Start with the offerings in the opening chapters. Chapter 16 describes the Day of Atonement, and chapter 19 connects holiness with the way neighbors treat one another.",
    "isaiah": "Isaiah sees the Lord in the temple in chapter 6. Listen for how the prophet’s message changes from a warning to Jerusalem to words of comfort for a weary people in chapter 40.",
    "ezekiel": "Ezekiel’s first vision comes beside a river in exile. Later he watches a valley of dry bones come to life. The book closes with a vision of water flowing from the temple and a city with a new name.",
}

BOOK_LINKS = {
    "genesis": ("Genesis", [(1, "Creation"), (6, "Noah and the ark"), (12, "Abram’s call"), (32, "Jacob wrestles"), (45, "Joseph reveals his identity")]),
    "job": ("Job", [(1, "Job loses his children and possessions"), (3, "Job breaks the silence"), (19, "My redeemer lives"), (38, "The Lord answers"), (42, "Job prays for his friends")]),
    "exodus": ("Exodus", [(3, "The burning bush"), (12, "The first Passover"), (14, "Crossing the sea"), (20, "The Ten Commandments"), (40, "The tabernacle")]),
    "leviticus": ("Leviticus", [(1, "Burnt offerings"), (16, "The Day of Atonement"), (19, "Love your neighbor"), (23, "The appointed feasts"), (25, "The year of Jubilee")]),
    "isaiah": ("Isaiah", [(6, "Isaiah’s call"), (9, "A child is born"), (40, "Comfort for God’s people"), (53, "The suffering servant"), (65, "New heavens and a new earth")]),
    "ezekiel": ("Ezekiel", [(1, "The vision by the river"), (34, "Shepherds of Israel"), (36, "A new heart"), (37, "The valley of dry bones"), (47, "Water from the temple")]),
    "psalms": ("Psalm", [(23, "The Lord as shepherd"), (46, "Be still and know"), (91, "Shelter and protection")]),
    "luke": ("Luke", [(10, "The good Samaritan"), (12, "Jesus on worry"), (15, "The lost son")]),
}


def book_guide(path, page):
    edition, _, book = path.strip("/").partition("/")
    if edition not in ("bible", "bsb") or book not in BOOK_LINKS:
        return page
    label, chapters = BOOK_LINKS[book]
    other, other_name = ("bsb", "Berean Standard Bible") if edition == "bible" else ("bible", "King James Version")
    other_url = f'/{other}/{book}/'
    # Keep both editions reachable even if the build starts from the KJV template.
    if f'href="{other_url}"' not in page:
        page = page.replace('</p><div class="chgrid">', f' <a href="{other_url}">{other_name}</a></p><div class="chgrid">', 1)
    page = re.sub(r'<!--book-guide-->.*?<!--/book-guide-->', '', page, flags=re.S)
    items = "".join(f'<a href="{path}{ch}/" style="display:inline-flex;align-items:center;min-height:44px">'
                    f'{label} {ch} · {caption}</a>' for ch, caption in chapters)
    intro = ''
    if book in BOOK_INTROS:
        intro = f'<p>{html.escape(BOOK_INTROS[book])}</p><h2>Where to start in {label}</h2>'
    nav = ('<!--book-guide-->' + intro + '<nav aria-label="Find a passage by topic" '
           'style="display:flex;flex-wrap:wrap;gap:0 20px;margin:10px 0 14px">'
           + items + '</nav><!--/book-guide-->')
    if '<div class="chgrid">' not in page:
        raise ValueError("Missing chapter grid for " + path)
    return page.replace('<div class="chgrid">', nav + '<div class="chgrid">', 1)
