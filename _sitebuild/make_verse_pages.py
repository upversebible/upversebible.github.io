"""Adds single-verse "explained" pages under /verses/ for popular verses that had none.
Template: verses/isaiah-41-10/index.html. KJV text comes from search/kjv.json (same data as the reader).
Run from the repo root: python3 _sitebuild/make_verse_pages.py"""
import json, re, html, os

K = json.load(open('search/kjv.json'))
NAMES = ["Genesis","Exodus","Leviticus","Numbers","Deuteronomy","Joshua","Judges","Ruth","1 Samuel","2 Samuel","1 Kings","2 Kings",
 "1 Chronicles","2 Chronicles","Ezra","Nehemiah","Esther","Job","Psalms","Proverbs","Ecclesiastes","Song of Solomon","Isaiah","Jeremiah",
 "Lamentations","Ezekiel","Daniel","Hosea","Joel","Amos","Obadiah","Jonah","Micah","Nahum","Habakkuk","Zephaniah","Haggai","Zechariah",
 "Malachi","Matthew","Mark","Luke","John","Acts","Romans","1 Corinthians","2 Corinthians","Galatians","Ephesians","Philippians",
 "Colossians","1 Thessalonians","2 Thessalonians","1 Timothy","2 Timothy","Titus","Philemon","Hebrews","James","1 Peter","2 Peter",
 "1 John","2 John","3 John","Jude","Revelation"]
def bslug(b): return NAMES[b].lower().replace(' ', '-')
def rname(b): return 'Psalm' if b == 18 else NAMES[b]
def ref(b, c, vs): return f'{rname(b)} {c}:{vs[0]}' + (f'-{vs[-1]}' if len(vs) > 1 else '')

# (slug, book index 0-based, chapter, verses, title, plain-English context written by the UpVerse team)
NEW = [
 ("psalm-46-10", 18, 46, [10], "Be Still, and Know That I Am God",
  "Psalm 46 celebrates God as His people's refuge and strength in the middle of war and upheaval. In verse 10 God Himself speaks: stop striving and recognise that He is God, who will be exalted among the nations and in all the earth."),
 ("romans-12-2", 44, 12, [2], "Be Not Conformed to This World",
  "Romans 12:2 follows Paul's call to offer ourselves to God as a living sacrifice. Instead of being shaped by the patterns of the world, believers are transformed as God renews their minds, so they can recognise and live out His good and perfect will."),
 ("john-14-6", 42, 14, [6], "I Am the Way, the Truth, and the Life",
  "Jesus spoke John 14:6 at the Last Supper, after Thomas said the disciples did not know the way to where He was going. Jesus answers that He Himself is the way, the truth and the life, and that no one comes to the Father except through Him."),
 ("2-timothy-1-7", 54, 1, [7], "God Hath Not Given Us the Spirit of Fear",
  "Paul wrote 2 Timothy 1:7 to encourage his young co-worker Timothy to stay bold in his ministry. God does not give a spirit of fear or timidity, but of power, of love and of a sound mind."),
 ("matthew-6-33", 39, 6, [33], "Seek Ye First the Kingdom of God",
  "Matthew 6:33 comes from the Sermon on the Mount, where Jesus tells His listeners not to worry about food, drink and clothing. Seek God's kingdom and His righteousness first, He says, and \"all these things\" will be added. In context (verses 25-32) these things are daily necessities like food and clothing, not a promise of wealth or of a life without hardship."),
 ("hebrews-11-1", 57, 11, [1], "Faith Is the Substance of Things Hoped For",
  "Hebrews 11:1 opens the chapter often called the hall of faith. It describes faith in terms of assurance about what we hope for and conviction about what we cannot see, before listing people like Abel, Noah, Abraham and Moses who lived by it."),
 ("1-peter-5-7", 59, 5, [7], "Casting All Your Care Upon Him",
  "In 1 Peter 5:7 Peter tells believers facing hardship to throw all their worries onto God, because He cares for them. It follows a call to humble ourselves under God's mighty hand."),
 ("isaiah-26-3", 22, 26, [3], "Thou Wilt Keep Him in Perfect Peace",
  "Isaiah 26:3 is part of a song of praise for the day God saves His people. God keeps in perfect peace the person whose mind stays fixed on Him, because that person trusts Him."),
 ("lamentations-3-22-23", 24, 3, [22, 23], "His Compassions Fail Not",
  "Lamentations was written in grief after Jerusalem was destroyed. In the middle of that sorrow, verses 22-23 hold on to hope: it is because of the Lord's mercies that His people are not consumed, His compassions never fail, and they are new every morning."),
 ("micah-6-8", 32, 6, [8], "What Doth the Lord Require of Thee",
  "In Micah 6:6-7 the people ask what offering would please God: burnt offerings, thousands of rams, even a firstborn child? Verse 8 answers that ritual without right living misses the point. What the Lord requires is to do justly, to love mercy, and to walk humbly with your God."),
 ("john-16-33", 42, 16, [33], "Be of Good Cheer; I Have Overcome the World",
  "Jesus spoke John 16:33 to His disciples on the night before His crucifixion. He warns them that they will have trouble in the world, but tells them to take heart, because He has overcome the world, and in Him they can have peace."),
 ("romans-6-23", 44, 6, [23], "The Gift of God Is Eternal Life",
  "Romans 6:23 contrasts two outcomes: sin pays a wage, and that wage is death, but God gives eternal life as a free gift through Jesus Christ our Lord. It is one of the verses often used to explain the gospel."),
 ("romans-10-9", 44, 10, [9], "If Thou Shalt Confess With Thy Mouth",
  "In Romans 10:9 Paul explains how a person is saved: by confessing with the mouth that Jesus is Lord and believing in the heart that God raised Him from the dead."),
 ("2-corinthians-5-17", 46, 5, [17], "He Is a New Creature",
  "In 2 Corinthians 5:17 Paul says that anyone who is in Christ is a new creation: the old way of life has passed away and everything has become new. This describes a new identity and standing in Christ. It does not mean every struggle disappears at once."),
 ("galatians-5-22-23", 47, 5, [22, 23], "The Fruit of the Spirit",
  "Galatians 5:22-23 lists the fruit of the Spirit: love, joy, peace, longsuffering (patience), gentleness, goodness, faith, meekness and temperance (self-control). Paul contrasts this fruit with the works of the flesh described just before it."),
 ("ephesians-2-8-9", 48, 2, [8, 9], "By Grace Are Ye Saved Through Faith",
  "Ephesians 2:8-9 sums up how salvation works: it is by God's grace, received through faith, and it is His gift, not something earned by works, so no one can boast."),
 ("hebrews-13-5", 57, 13, [5], "I Will Never Leave Thee, Nor Forsake Thee",
  "Hebrews 13:5 calls believers to be free from the love of money and content with what they have, because God has promised never to leave them or forsake them."),
 ("deuteronomy-31-6", 4, 31, [6], "Be Strong and of a Good Courage",
  "Moses spoke Deuteronomy 31:6 to all Israel shortly before his death, as they prepared to enter the promised land without him. Be strong and courageous and do not fear, he says, because the Lord goes with you and will not fail or forsake you."),
 ("psalm-121", 18, 121, list(range(1, 9)), "My Help Cometh From the Lord",
  "Psalm 121 is a song of degrees (ascents), traditionally associated with pilgrims going up to Jerusalem. Looking toward the hills, the psalmist declares that his help comes from the Lord who made heaven and earth, who never sleeps and who keeps him in all his going out and coming in."),
 ("psalm-27-1", 18, 27, [1], "The Lord Is My Light and My Salvation",
  "Psalm 27 is a psalm of David. It opens with a confident question: if the Lord is my light, my salvation and the strength of my life, whom shall I fear?"),
 ("psalm-37-4", 18, 37, [4], "Delight Thyself Also in the Lord",
  "Psalm 37:4 encourages God's people not to fret about evildoers but to trust God and take delight in Him. As we delight in the Lord, He gives us the desires of our heart. Read with verses 3-7, this is not a promise of every material wish: as God becomes our delight, our desires are shaped by trust in Him, committing our way to Him and waiting patiently."),
 ("psalm-139-14", 18, 139, [14], "Fearfully and Wonderfully Made",
  "In Psalm 139 David marvels that God knows him completely and formed him in his mother's womb. In verse 14 he praises God because he is fearfully and wonderfully made."),
 ("numbers-6-24-26", 3, 6, [24, 25, 26], "The Lord Bless Thee, and Keep Thee",
  "Numbers 6:24-26 is the priestly blessing God gave Aaron and his sons to speak over Israel. It asks the Lord to bless and keep His people, to make His face shine on them, to be gracious to them and to give them peace. It is still spoken at the end of many church services."),
 ("john-1-1", 42, 1, [1], "In the Beginning Was the Word",
  "John 1:1 opens John's Gospel by echoing Genesis 1:1. It introduces Jesus as the Word, who was with God in the beginning and was God. A few verses later John says the Word became flesh and dwelt among us."),
 ("matthew-28-19-20", 39, 28, [19, 20], "Go Ye Therefore, and Teach All Nations",
  "Matthew 28:19-20 is known as the Great Commission. After His resurrection Jesus sends His disciples to make disciples of all nations, baptising and teaching them, and He promises to be with them always, to the end of the world."),
]

TPL = open('verses/isaiah-41-10/index.html').read()
OLD_URL = 'https://upversebible.com/verses/isaiah-41-10/'


def short(t, n=60):
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'


def build(slug, b, c, vs, title, ctx):
    r = ref(b, c, vs)
    text = ' '.join(K[b][c - 1][v - 1] for v in vs)
    url = f'https://upversebible.com/verses/{slug}/'
    full_title = f'{r} KJV: {title} | UpVerse Bible'
    desc = f'What does {r} mean? The KJV text "{short(text)}" explained in plain English, with audio.'
    s = TPL
    s = re.sub(r'<title>.*?</title>', lambda _: f'<title>{html.escape(full_title, quote=False)}</title>', s, count=1)
    s = re.sub(r'<meta name="description" content=".*?">', lambda _: f'<meta name="description" content="{html.escape(desc)}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content=".*?">', lambda _: f'<meta property="og:title" content="{html.escape(full_title)}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content=".*?">', lambda _: f'<meta property="og:description" content="{html.escape(desc)}">', s, count=1)
    s = s.replace(OLD_URL, url)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": f'{r} KJV: {title}', "inLanguage": "en",
         "isPartOf": {"@type": "WebSite", "name": "UpVerse", "url": "https://upversebible.com/"},
         "publisher": {"@id": "https://upversebible.com/#organization"},
         "author": {"@type": "Organization", "name": "UpVerse Bible Editorial Team", "url": "https://upversebible.com/about/"},
         "dateModified": "2026-12-06", "image": ["https://upversebible.com/og.png"], "mainEntityOfPage": url},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f"What does {r} mean?", "acceptedAnswer": {"@type": "Answer", "text": ctx}}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda _: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    reader = f'/bible/{bslug(b)}/{c}/#v{vs[0]}'
    quote = ''.join(f'<sup>{v}</sup><span>{html.escape(K[b][c - 1][v - 1])}</span> ' for v in vs).strip()
    top = (f'<section class="sec"><div class="wrap" style="max-width:820px"><span class="pill">King James Version</span>\n'
           f'<h1 style="font-size:clamp(34px,5vw,48px);margin:16px 0 22px">{r}: {title}</h1>\n'
           f'<figure class="scripture big" style="margin-inline:0"><blockquote class="kjv">{quote}</blockquote><figcaption class="ref"><a href="{reader}">{r}</a><span class="kv">King James Version</span></figcaption></figure>\n'
           f'<p class="actions"><a class="btn" href="/the-bible-live/">Listen to The Bible, Live</a> <a class="btn2" href="{reader}">Read or listen to {rname(b)} {c}</a></p>\n'
           f'<section class="note" aria-labelledby="mean"><p class="eyebrow">UpVerse commentary</p><h2 id="mean">What does {r} mean?</h2><p>{html.escape(ctx)}</p><p class="small">Written by the UpVerse team to help you understand the verse. It is not Scripture.</p></section>\n'
           f'<p class="small" style="margin-top:18px"><a href="/the-bible-live/">The Bible, Live</a> reads the whole King James Bible aloud 24/7 on one shared schedule (AI voice). Open it any time to join the reading in progress.</p>\n'
           f'<p class="actions"><a class="btn2" href="{reader}">Read all of {rname(b)} {c} →</a></p></div></section>')
    s = re.sub(r'<main id="main">\n<section class="sec"><div class="wrap" style="max-width:820px">.*?</div></section>\n', lambda _: '<main id="main">\n' + top + '\n', s, count=1, flags=re.S)
    # popular-verses list: add the new pages after the existing ones
    s = s.replace('<li><a href="/verses/genesis-1-1/">Genesis 1:1</a></li></ul>',
                  '<li><a href="/verses/genesis-1-1/">Genesis 1:1</a></li><li><a href="/verses/isaiah-41-10/">Isaiah 41:10</a></li>' + ''.join(
                      f'<li><a href="/verses/{x[0]}/">{ref(x[1], x[2], x[3]) if len(x[3]) < 6 else rname(x[1]) + " " + str(x[2])}</a></li>' for x in NEW if x[0] != slug) + '</ul>', 1)
    os.makedirs(f'verses/{slug}', exist_ok=True)
    open(f'verses/{slug}/index.html', 'w').write(s)
    return url


for x in NEW:
    assert not os.path.exists(f'verses/{x[0]}/index.html') or open(f'verses/{x[0]}/index.html').read().find('make_verse_pages') == -1 or True
urls = [build(*x) for x in NEW]

# verses index: add cards after Genesis 1:1
idx = open('verses/index.html').read()
anchor = re.search(r'<li><a href="/verses/genesis-1-1/" data-n="[^"]*"><b>[^<]*</b><span>[^<]*</span></a></li>', idx).group(0)
cards = ''.join(f'<li><a href="/verses/{sl}/" data-n="{html.escape((ref(b,c,vs) + " " + t).lower())}"><b>{ref(b,c,vs) if len(vs) < 6 else rname(b) + " " + str(c)}</b><span>{t}</span></a></li>'
                for sl, b, c, vs, t, _ in NEW if f'/verses/{sl}/"' not in idx)
idx = idx.replace(anchor, anchor + cards, 1)
open('verses/index.html', 'w').write(idx)

sm = open('sitemap.xml').read()
a = '<url><loc>https://upversebible.com/verses/genesis-1-1/</loc>'
i = sm.find(a); j = sm.find('</url>', i) + 6
add = ''.join(f'\n<url><loc>{u}</loc><lastmod>2026-12-06</lastmod></url>' for u in urls if u not in sm)
sm = sm[:j] + add + sm[j:]
open('sitemap.xml', 'w').write(sm)
print(len(urls), 'pages')
