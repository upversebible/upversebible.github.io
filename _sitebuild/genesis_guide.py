"""Build the five-night reading guide and refresh only its related pages."""
import re, sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from theme import head, header, footer, APP, BASE
from tools_src.sitemap_dates import write_sitemap, sitemap_urls

GUIDE = "/five-nights-in-genesis/"
NIGHTS = [
    ("In the Beginning", "1", "1", "Before you read, name one thing you saw outside today. Where does it appear in the order of creation?", "Which part of the created world would you like to pay closer attention to tomorrow?"),
    ("The Seventh Day", "2:1–3", "1", "Read these three verses slowly. Notice what God finishes and what He blesses.", "What could you set down for a little while to make room for rest?"),
    ("The Breath of Life", "2:4–7", "4", "Look for the two things that come together when God forms the man in verse 7.", "How does the image of dust and breath change the way you think about being alive?"),
    ("The Garden of Eden", "2:8–17", "8", "Name the gifts in the garden before you read the instruction in verse 17. Notice the work the man is given in verse 15.", "What has been placed in your care this week?"),
    ("The First Couple", "2:18–25", "18", "Read verse 18, then go back to Genesis 1:31. Compare what God sees in those two moments.", "Who might appreciate your company this week? Choose a time to reach out."),
]
TOPICS = {
    "psalm-91": ("Read Psalm 91 when you feel afraid", "Read verses 1–2 in your own voice. In verses 3–13, listen for the words spoken to someone else. Then notice who speaks in the final three verses. How does the promise of company in trouble change the way you hear the opening lines?", "psalms/91/#v14", "Read Psalm 91:14–16", "Listen to the Psalms on iPhone"),
    "bible-verses-about-anxiety": ("A short reading for a busy mind", "Read Matthew 6:25–34 and pause when Jesus mentions the birds and the flowers. Which detail can you picture most clearly? Name one concern you can bring to God today and one thing that can wait until tomorrow.", "matthew/6/#v25", "Read Matthew 6:25–34", "Listen to Matthew on iPhone"),
    "bible-verses-about-healing": ("What to read with someone who is hurting", "Ask your friend if they would like you to read Psalm 147:1–5 aloud. Pause after verse 3. The next verse turns from a wounded heart to the stars. What do those two pictures tell you about the care of God?", "psalms/147/#v1", "Read Psalm 147:1–5", "Listen to Psalm 147 on iPhone"),
    "bible-verses-about-hope": ("Where to find hope while you wait", "Read Romans 8:22–27. Notice how often Paul speaks about waiting, then look for the help he describes when words fail. If you are reading with a friend, take a moment to pray for each other.", "romans/8/#v22", "Read Romans 8:22–27", "Listen to Romans on iPhone"),
}
def store_url(tag):
    return f"{APP}?pt=129874174&amp;ct={tag}&amp;mt=8"

STYLE = """<style>
.uvfive{max-width:800px;padding-top:clamp(28px,5vw,62px);padding-bottom:54px}
.uvfive h1{font-size:clamp(36px,5vw,58px);line-height:1.12;margin:14px 0}
.uvfive h2{font-size:clamp(25px,3.6vw,34px);line-height:1.16;margin:6px 0 14px}
.uvfive .over{font-size:14px;letter-spacing:.08em;text-transform:uppercase;color:var(--accentText);font-weight:600}
.uvfive a:not(.btn){color:var(--accentText);text-underline-offset:.2em;text-decoration:underline}
.uvfive section{padding:28px 0;border-top:1px solid var(--line);scroll-margin-top:110px}
.uvfive .night{display:grid;grid-template-columns:clamp(96px,19vw,156px) 1fr;gap:clamp(18px,4vw,36px)}
.uvfive .night img{display:block;width:100%;height:auto;aspect-ratio:9/14;object-fit:cover;border-radius:12px}
.uvfive .links{display:flex;flex-wrap:wrap;gap:10px 20px;font-weight:600}
.uvfive p{margin:10px 0 16px;line-height:1.6}
.uvfive .panel{padding:20px;background:var(--bg2);border-radius:14px;margin:22px 0}
.uvfive label{align-items:center;min-height:44px;gap:10px;font-size:16px;cursor:pointer}
.uvfive label:not([hidden]){display:inline-flex}
.uvfive input{width:21px;height:21px;accent-color:var(--btn)}
@media(max-width:570px){.uvfive .night{display:block}.uvfive .night img{float:right;width:76px;margin:0 0 10px 12px}.uvfive .night h2{min-height:74px}.uvfive .links{clear:both}.uvfive .btn{padding:12px;text-align:center;white-space:normal}}
</style>"""
PROGRESS = """<script>
(function(){
 const out=document.querySelector('#five-count'), boxes=Array.from(document.querySelectorAll('.uvfive input[type=checkbox]'));
 let stored=true;
 function count(){out.textContent=boxes.filter(b=>b.checked).length+' of 5 nights complete. '+(stored?'Progress stays in this browser.':'Progress lasts until you close this page.');}
 boxes.forEach(function(b){
   const key='uv-five-genesis-'+b.value;
   try{b.checked=localStorage.getItem(key)==='1'}catch(e){stored=false}
   b.parentElement.hidden=false;
   b.addEventListener('change',function(){try{localStorage.setItem(key,b.checked?'1':'0')}catch(e){stored=false}count()});
 });
 count();
})();
</script>"""

def guide():
    title = "Five Nights in Genesis | Free 5-Day Bible Reading Plan"
    desc = "Read Genesis 1 and 2 in five evenings. Follow each passage with an animated trailer and a question for your family, church group or quiet time."
    data = {"@context":"https://schema.org","@type":"ItemList","name":"Five Nights in Genesis","itemListElement":[]}
    nights = []
    for i, (name, ref, v, read, question) in enumerate(NIGHTS,1):
        slug = name.lower().replace(" ", "-")
        url = f"/watch/{i:02d}-{slug}/"
        link = f"/bsb/genesis/{ref[0]}/#v{v}"
        data["itemListElement"].append({"@type":"ListItem","position":i,"name":name,"url":BASE+GUIDE+f"#night-{i}"})
        nights.append(f"""<section id="night-{i}" class="night" aria-labelledby="night-title-{i}">
<img src="/watch/media/{i:02d}.jpg" width="156" height="243" alt="" loading="lazy">
<div><span class="over">Night {i} of 5</span><h2 id="night-title-{i}">{name}</h2>
<div class="links"><a href="{link}">Read Genesis {ref}</a><a href="{url}">Watch trailer {i}</a></div>
<p>{read}</p><p><strong>Reflect together.</strong> {question}</p>
<label hidden><input type="checkbox" value="{i}">Mark night {i} complete</label></div></section>""")
    extra = STYLE + '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False)+'</script>'
    return head(title,desc,GUIDE,extra=extra) + header() + f"""
<article class="wrap uvfive"><span class="over">UpVerse &nbsp; / &nbsp; 5-day Bible reading plan</span>
<h1>Five Nights in Genesis</h1>
<p class="lead">Begin the year with the first two chapters of the Bible. Take one passage each evening, on your own or with someone you love. Start any night.</p>
<p class="links"><a href="#night-1">Begin with Genesis 1</a><a href="/five-nights-in-genesis/UpVerse-Genesis-Guide.pdf">Print the group guide (PDF)</a></p>
<div class="panel"><h2>Watch, read and talk together</h2>
<p>Read or listen here and watch a short trailer each night. For the full animated episodes, open UpVerse on iPhone, tap Stories and choose that night’s episode. Episodes 1–5 are free. Later episodes require a subscription.</p>
<a class="btn" href="{store_url('web-five-nights')}">Get UpVerse for iPhone</a></div>
<p id="five-count" role="status"></p>
{''.join(nights)}
<section><h2>After the fifth night</h2><p>Which question stayed with you? Revisit it with your group. Then <a href="/bsb/genesis/3/">continue with Genesis 3</a> or choose a pace with the <a href="/bible-reading-plan/">Bible reading plan for 2027</a>.</p>
<p>For another evening together, explore <a href="/verses/psalm-91/">Psalm 91</a> or readings about <a href="/verses/bible-verses-about-anxiety/">anxiety</a>, <a href="/verses/bible-verses-about-hope/">hope</a> and <a href="/verses/bible-verses-about-healing/">healing</a>.</p></section></article>
""" + PROGRESS + footer().replace("© 2026 UpVerse Bible · Scripture: King James Version (public domain in the U.S.) · Audio: AI narration", "© 2027 UpVerse Bible")

def add(s, marker, body, before=True):
    s = re.sub(r"<!--five:begin-->.*?<!--five:end-->", "", s, flags=re.S)
    if s.count(marker)!=1:
        raise ValueError("Expected one reading-guide location: "+marker)
    block = "<!--five:begin-->"+body+"<!--five:end-->"
    return s.replace(marker, block+marker if before else marker+block)

def build(root, today=None):
    root = Path(root)
    pages = {}
    def load(path):
        return (root / path.strip("/") / "index.html").read_text(encoding="utf-8")
    for slug,(heading,para,target,read,action) in TOPICS.items():
        path = "/verses/"+slug+"/"
        block = f'<section class="sec" style="padding:0 0 32px"><div class="wrap" style="max-width:820px"><h2>{heading}</h2><p>{para}</p><p><a href="/bsb/{target}">{read}</a></p><p><a href="{store_url("web-scripture-audio")}">{action}</a></p></div></section>'
        pages[path]=add(load(path),'<section class="sec" style="padding-top:0"><div class="wrap"><div class="more2">',block)
    link = f'<a href="{GUIDE}">Five Nights in Genesis</a>'
    path="/verses/new-year-bible-verses/"
    pages[path]=add(load(path),'<h2>Start the year in the Word</h2>',f'<p>Start with {link}. Read the first two chapters, watch a short trailer and share one question each evening.</p>',False)
    path="/bible-reading-plan/"
    pages[path]=add(load(path),'How to keep going</h2>',f'<p>Want a shorter start? Try {link} with a friend or your family.</p>',False)
    path="/watch/"
    if (root / "watch/index.html").exists():
        pages[path]=add(load(path),'<h2>Series trailer</h2>',f'<p>Pair the first five episodes with {link}, a free reading guide for families and small groups.</p>')
    pages["/"]=add(load("/"),'<a class="pill l" href="/upverse-stories/">About UpVerse Stories</a>',f'<a class="pill l" href="{GUIDE}">Start the 5-day reading plan</a>')
    pages[GUIDE]=guide()
    for path,content in pages.items():
        dest = root / path.strip("/") / "index.html"
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(content,encoding="utf-8",newline="\n")
    urls = list(dict.fromkeys(sitemap_urls(str(root),BASE)+list(pages)))
    write_sitemap(str(root),BASE,urls,today=today,refresh=pages)
    return list(pages)

if __name__=="__main__":
    print(build(HERE.parent))
