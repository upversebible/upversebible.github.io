# ---------- timeline + prophecy ----------
from timeline_data import ERAS, PROPHECIES
path = "/prophecies-about-jesus/"
ld = json.dumps({"@context":"https://schema.org","@type":"Article","headline":"Old Testament Prophecies About Jesus and Their Fulfillment","inLanguage":"en","isPartOf":{"@type":"WebSite","name":"UpVerse","url":BASE+"/"}})
s = head("Prophecies About Jesus and How They Were Fulfilled (KJV) | UpVerse Bible",
         f"{len(PROPHECIES)} Old Testament prophecies about Jesus side by side with their New Testament fulfillment: born in Bethlehem, born of a virgin, riding on a donkey, pierced, raised from the dead.", path,
         extra=f'<script type="application/ld+json">{ld}</script>\n') + header()
s += '<section class="sec" style="padding-bottom:10px"><div class="wrap" style="max-width:900px"><span class="pill">Prophecy and fulfillment</span><h1 style="font-size:clamp(34px,5vw,52px);margin:16px 0 12px">Prophecies about Jesus and how they were fulfilled</h1><p class="lead">Christians read these Old Testament passages, written centuries before His birth, as pointing to Jesus. Here each one is shown next to the moment in the Gospels it is fulfilled, in the King James Version.</p></div></section>'
for i, (name, (b1,c1,v1), (b2,c2,v2)) in enumerate(PROPHECIES, 1):
    s += f'<section style="padding:18px 0"><div class="wrap" style="max-width:900px"><h2 style="font-size:24px;margin:0">{i}. {html.escape(name)}</h2><div class="pair"><div class="card"><div class="tag">PROPHECY · {ref(b1,c1,v1)}</div>{quote(b1,c1,v1)}</div><div class="card"><div class="tag">FULFILLED · {ref(b2,c2,v2)}</div>{quote(b2,c2,v2)}</div></div></div></section>'
s += '<section class="sec" style="padding-top:30px"><div class="wrap" style="max-width:900px"><div class="card"><h2 style="font-size:24px;margin:0 0 8px">A prophecy Jesus made Himself</h2>' + quote(39,24,[2]) + '<p>Jesus said this about the Temple in Jerusalem. In AD 70 the Roman army destroyed the city and the Temple, an event recorded by the Jewish historian Josephus.</p></div><p class="muted" style="margin-top:22px">Follow the whole story in order on the <a href="/bible-timeline/">Bible timeline</a>.</p></div></section>'
s += appbox() + morelinks("") + footer()
write(path, s); urls.append(path)
