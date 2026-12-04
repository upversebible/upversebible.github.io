# Builds data.json for The Story of Eternity prototype from the site's real data (no invented events, dates or counts).
import json, re, html, os, sys
SB = os.path.dirname(os.path.abspath(__file__))
DATA = "/home/claude/upverse/UpVerse/Resources/Data"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/upversebible.github.io/story-of-eternity"
exec(open(f"{SB}/eternity/map.py").read()); ART_META = json.load(open(f"{SB}/eternity/art_meta.json"))
def plate(c): return dict(id=c, title=ART_META[c]["title"], ratio=ART_META[c]["ratio"]) if c else None
KJ = json.load(open(f"{DATA}/kjv.json")); KJV, NAMES = KJ["books"], KJ["names"]
RED = json.load(open(f"{SB}/red.json"))
for f in ("tl_data_a.py", "tl_data_b.py", "tl_data_c.py", "prophecy_data.py"): exec(open(f"{SB}/{f}").read())
_src = open(f"{SB}/arch_data.py").read(); exec(_src)

def bname(b):
    n = NAMES[b]; n = re.sub(r"^III ", "3 ", n); n = re.sub(r"^II ", "2 ", n); n = re.sub(r"^I ", "1 ", n); return n
IDX = {}
for b in range(66):
    for nm in {NAMES[b], bname(b)}: IDX[nm.lower()] = b
IDX.update({"psalm": 18, "psalms": 18, "song of songs": 21, "revelation": 65, "song of solomon": 21})
def bslug(b): return re.sub(r"[^a-z0-9]+", "-", bname(b).lower()).strip("-")
def parse(r):
    m = re.match(r"^(.+?)\s+(\d+)(?::(\d+)(?:[-–](\d+))?)?$", r.strip())
    if not m or m.group(1).lower() not in IDX: return None
    b = IDX[m.group(1).lower()]; c = int(m.group(2)); v1 = int(m.group(3) or 1); v2 = int(m.group(4) or v1)
    return b, c, list(range(v1, v2 + 1))
def vhtml(b, c, v):
    t = KJV[b][c-1][v-1]; r = RED.get(f"{b}_{c}_{v}")
    if r is None: return html.escape(t)
    if r == 1: return f'<span class="r">{html.escape(t)}</span>'
    return "".join(f'<span class="r">{html.escape(x)}</span>' if red else html.escape(x) for x, red in r)
def verse(r):
    p = parse(r)
    if not p: return {"ref": r, "html": "", "url": ""}
    b, c, vs = p
    vs = [v for v in vs if v <= len(KJV[b][c-1])]
    return {"ref": r, "html": " ".join(vhtml(b, c, v) for v in vs), "url": f"https://upversebible.com/bible/{bslug(b)}/{c}/#v{vs[0]}", "red": any(RED.get(f"{b}_{c}_{v}") for v in vs)}
def chapter_url(r):
    p = parse(r); return f"https://upversebible.com/bible/{bslug(p[0])}/{p[1]}/" if p else ""

CERT = {"unknown": "Date unknown", "traditional": "Traditional dating", "approximate": "Approximate date", "historical": "Historically dated"}
# Art direction: one consistent style for all 12 eras (final artwork to be commissioned or generated, then licensed and credited)
ART = {
 "creation": ("light", "First light breaking over an untouched landscape of water and hills"),
 "noah": ("storm", "A storm over dark water; one vessel on the horizon; clouds beginning to part"),
 "patriarchs": ("stars", "Desert tents under a vast sky of stars"),
 "exodus": ("egypt", "Egyptian monuments behind, wilderness mountains ahead at dawn"),
 "promised-land": ("hills", "Green hills of Canaan and a river in early morning light"),
 "kings": ("walls", "The walls and towers of ancient Jerusalem at sunset"),
 "prophets": ("moon", "A city gate at dusk under a low moon"),
 "exile": ("ziggurat", "A Babylonian ziggurat beside a slow river at dusk"),
 "awaiting": ("judea", "Quiet Judean hills before dawn"),
 "jesus": ("bethlehem", "Bethlehem on its hill at night, under the stars"),
 "early-church": ("sea", "A Mediterranean harbor at sunrise with a sailing ship leaving"),
 "revelation": ("dawn", "A symbolic new dawn over a shining city on the horizon"),
}
FEATURED = {"creation": "Genesis 1:1", "noah": "Genesis 9:13", "patriarchs": "Genesis 12:3", "exodus": "Exodus 14:13", "promised-land": "Joshua 1:9",
 "kings": "2 Samuel 7:16", "prophets": "Isaiah 9:6", "exile": "Jeremiah 29:11", "awaiting": "Malachi 3:1", "jesus": "Luke 2:11",
 "early-church": "Acts 1:8", "revelation": "Revelation 21:5"}
JOURNEY = set("""creation the-fall noahs-ark the-flood call-of-abraham abraham-and-isaac joseph-in-egypt burning-bush first-passover red-sea ten-commandments
battle-of-jericho ruth-and-boaz david-and-goliath davidic-covenant first-temple elijah-on-mount-carmel isaiah fall-of-jerusalem daniel-lions-den
cyrus-and-the-return messianic-hope birth-of-jesus baptism-of-jesus sermon-on-the-mount last-supper crucifixion resurrection ascension
pentecost conversion-of-saul pauls-journeys john-on-patmos new-heaven-new-earth""".split())
CHAPTERS = [("Prophecies and anticipation", "john-the-baptist-announced annunciation mary-visits-elisabeth"),
 ("Birth and childhood", "birth-of-john birth-of-jesus shepherds presentation-at-temple wise-men flight-into-egypt jesus-at-twelve"),
 ("John the Baptist", "john-prepares-the-way"), ("Baptism and temptation", "baptism-of-jesus temptation"),
 ("Calling the disciples", "calling-the-disciples"), ("Public ministry", "wedding-at-cana nicodemus samaritan-woman transfiguration"),
 ("Miracles", "calming-the-storm feeding-five-thousand walking-on-water miracles-and-healings raising-lazarus"),
 ("Parables and teachings", "sermon-on-the-mount parables"), ("The final week", "triumphal-entry cleansing-the-temple"),
 ("The Last Supper", "last-supper washing-feet"), ("Gethsemane", "gethsemane betrayal peters-denial"),
 ("Trial and crucifixion", "trial-of-jesus crucifixion seven-sayings"), ("Burial", "burial"), ("Resurrection", "resurrection"),
 ("Appearances", "road-to-emmaus appearances great-commission"), ("Ascension", "ascension")]

# Scarlet Thread: the site's messianic prophecies, plus covenant and typology links named in the brief (classified, with NT citations)
THREAD = [(p[0], p[1], p[3], p[4], p[5], p[6], p[7], p[8], p[9], p[10], p[11], p[12], f"https://upversebible.com/bible-prophecies/{p[0]}/") for p in PROPHECIES2 if p[2] == "messianic"]
THREAD += [
 ("covenant-with-abraham-blessing", "All nations blessed through Abraham", ["explicit"], ["Genesis 12:3"], "Moses (Genesis)", "Abraham, traditionally c. 2100–1800 BC", ["Galatians 3:8"], "1st century AD",
  "God calls Abraham to leave his country and promises to make him a great nation and a blessing to all the families of the earth.",
  "Paul writes that Scripture \"preached before the gospel unto Abraham\" in this promise, and sees it fulfilled as people of every nation are made right with God through faith in Christ.",
  ["Paul's reading in Galatians 3 is the New Testament's own interpretation of the promise."], ["call-of-abraham", "covenant-with-abraham", "spread-of-christianity"], ""),
 ("god-will-provide-a-lamb", "God will provide a lamb", ["typology"], ["Genesis 22:8"], "Moses (Genesis)", "Abraham, traditionally c. 2100–1800 BC", ["John 1:29", "Hebrews 11:19"], "c. AD 26–33",
  "God tests Abraham by asking him to offer his son Isaac. On the mountain God stops him and provides a ram in Isaac's place.",
  "John the Baptist calls Jesus \"the Lamb of God,\" and Hebrews says Abraham received Isaac back \"in a figure.\" Christians have long seen the father, the only son and the provided lamb as a picture of the cross.",
  ["The New Testament does not quote Genesis 22 as a prophecy; the connection is typological."], ["abraham-and-isaac", "crucifixion"], ""),
 ("the-passover-lamb", "The Passover lamb", ["typology"], ["Exodus 12:13"], "Moses", "c. 1446 BC or c. 1260 BC (debated)", ["1 Corinthians 5:7", "John 1:29"], "AD 30 or 33",
  "On the night of the Exodus, the blood of a lamb on the doorposts marks the homes the destroying plague passes over.",
  "Paul writes \"Christ our passover is sacrificed for us,\" and the Gospels place Jesus' death at Passover time.",
  ["Paul names the connection directly, but as a pattern rather than a prediction, so we label it typology."], ["first-passover", "last-supper", "crucifixion"], ""),
 ("the-bronze-serpent", "The bronze serpent lifted up", ["typology"], ["Numbers 21:8"], "Moses", "During the wilderness years", ["John 3:14", "John 3:15"], "c. AD 27–30",
  "When the people are bitten by serpents in the wilderness, God tells Moses to set a bronze serpent on a pole; whoever looks at it lives.",
  "Jesus Himself tells Nicodemus that as Moses lifted up the serpent, \"even so must the Son of man be lifted up.\"",
  ["Jesus uses the event as a picture of His crucifixion and of salvation through faith."], ["bronze-serpent", "nicodemus", "crucifixion"], ""),
 ("christ-will-return", "The promise of Christ's return", ["future"], ["Acts 1:11"], "Luke (Acts)", "c. AD 30 or 33", ["Revelation 22:20", "John 14:3"], "Still to come",
  "As Jesus ascends, two men in white tell the disciples He will come again in the same way.",
  "The New Testament closes with the promise \"Surely I come quickly.\" Christians hold this as a future hope; no one knows the day (Matthew 24:36).",
  ["Christians agree on the promise of His return and differ on the order of end-time events."], ["ascension", "second-coming", "new-heaven-new-earth"], ""),
]
def first_pos(refs):
    ps = [parse(r) for r in refs]; ps = [p for p in ps if p]
    return min((p[0], p[1]) for p in ps) if ps else (99, 0)
thread = []
for (tid, title, classes, prom, author, period, ful, fperiod, ctx, expl, notes, rel, url) in THREAD:
    future = "future" in classes and tid == "christ-will-return"
    thread.append(dict(id=tid, title=title, classes=classes, promise=[verse(r) for r in prom], author=author, period=period,
        fulfil=[verse(r) for r in ful], fperiod=fperiod, context=ctx, explanation=expl, notes=notes, events=rel, url=url, pos=(99, 0) if future else first_pos(prom)))
thread.sort(key=lambda t: t["pos"])
for t in thread: del t["pos"]
historical = [dict(id=p[0], title=p[1], classes=p[3], url=f"https://upversebible.com/bible-prophecies/{p[0]}/", events=p[12]) for p in PROPHECIES2 if p[2] != "messianic"]

arch = []
for slug, title, cat, claims, facts, paras, est, notest, refs, evs, ppl, srcs in DISCOVERIES:
    arch.append(dict(id=slug, title=title, label=claims[min(1, len(claims) - 1)][1], status=claims[0][1], summary=paras[0], supports=est[0], notproved=notest[0],
        events=evs, url=f"https://upversebible.com/biblical-archaeology/{slug}/"))
arch.append(dict(id="noahs-ark-discovery", title="The Durupınar site (Noah's Ark investigation)", label="investigation", status="investigation",
    summary="A boat-shaped formation in eastern Turkey is being studied; most geologists consider it natural. Laboratory results from the 2026 fieldwork are expected in early 2027.",
    supports="A large boat-shaped formation exists and has been studied since 1959.", notproved="That the formation is the remains of Noah's Ark.",
    events=["noahs-ark", "the-flood"], url="https://upversebible.com/biblical-archaeology/noahs-ark-discovery/"))
arch.append(dict(id="shroud-of-turin", title="The Shroud of Turin", label="debated", status="debated",
    summary="A linen cloth with the faint image of a crucified man, documented from about 1354. Radiocarbon tests in 1988 dated it to AD 1260–1390; its origin is still debated.",
    supports="It is a real cloth, kept in Turin since 1578.", notproved="That it is the burial cloth of Jesus.",
    events=["burial"], url="https://upversebible.com/biblical-archaeology/shroud-of-turin/"))
EVLAB = {k: v[0] for k, v in EVIDENCE.items()}

chap_of = {s: name for name, ss in CHAPTERS for s in ss.split()}
eras, events = [], []
for e in ERAS_V2:
    motif, brief = ART[e["key"]]
    eras.append(dict(key=e["key"], n=e["n"], title=e["title"], span=e["span"], intro=e["intro"], test=e["test"], count=len(e["events"]),
        motif=motif, art=brief, plate=plate(ERA[e["key"]]), featured=verse(FEATURED[e["key"]]), url=f"https://upversebible.com/bible-timeline/#{e['key']}"))
    for ev in e["events"]:
        s = ev["slug"]
        events.append(dict(slug=s, title=ev["title"], era=e["key"], refs=[verse(r) for r in ev["refs"]], read=ev["read"], readUrl=chapter_url(ev["read"]),
            date=ev["date"], cert=CERT.get(ev["cert"], ""), place=ev["place"], people=ev["people"], summary=ev["summary"], detail=ev["detail"], why=ev["why"],
            major=s in JOURNEY, chapter=chap_of.get(s, ""), thread=[t["id"] for t in thread if s in t["events"]],
            arch=[a["id"] for a in arch if s in a["events"]], hist=[h["id"] for h in historical if s in h["events"]],
            url=f"https://upversebible.com/bible-timeline/{s}/", plate=plate(EVENT.get(s))))
assert len(events) == 147 and len(eras) == 12, (len(events), len(eras))
assert not (JOURNEY - {e["slug"] for e in events}), JOURNEY - {e["slug"] for e in events}
assert sum(len(ss.split()) for _, ss in CHAPTERS) == 41 and all(chap_of.get(x["slug"]) for x in events if x["era"] == "jesus")
missing = {s for t in thread for s in t["events"]} - {e["slug"] for e in events}
assert not missing, missing
APP = "https://apps.apple.com/app/id6839408539?pt=129874174&mt=8&ct="
os.makedirs(OUT, exist_ok=True)
json.dump(dict(eras=eras, events=events, thread=thread, historical=historical, arch=arch, evlab=EVLAB, classes={k: v[0] for k, v in CLASSES.items()},
    chapters=[n for n, _ in CHAPTERS], app=APP, home=[plate(c) for c in HOME]), open(f"{OUT}/data.json", "w"), ensure_ascii=False, separators=(",", ":"))
nos = ['<noscript><div class="wrap" style="padding:40px 0"><h2>The twelve eras and 147 events</h2>']
for er in eras:
    nos.append(f'<h3>{er["n"]}. {html.escape(er["title"])} <small>({html.escape(er["span"])})</small></h3><ul>')
    nos += [f'<li><a href="/bible-timeline/{ev["slug"]}/">{html.escape(ev["title"])}</a> ({html.escape(ev["date"])})</li>' for ev in events if ev["era"] == er["key"]]
    nos.append('</ul>')
nos.append('</div></noscript>')
tpl = open(f"{SB}/eternity/index.tpl.html").read().replace("<!--NOSCRIPT-->", "".join(nos))
sys.path.insert(0, SB)
from theme import ANALYTICS_BLOCK  # GoatCounter + App Store click tracking, same block as every other page
if "UPV-ANALYTICS" not in tpl: tpl = tpl.replace("</body>", ANALYTICS_BLOCK + "\n</body>", 1)
open(f"{OUT}/index.html", "w").write(tpl)
print("events", len(events), "eras", len(eras), "thread", len(thread), "arch", len(arch), "bytes", os.path.getsize(f"{OUT}/data.json"))
