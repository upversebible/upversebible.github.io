#!/usr/bin/env python3
"""The Bible, Live (/the-bible-live/): the whole KJV audio Bible on one shared clock. Everyone who opens the page
is at the same verse at the same moment. No server: each browser computes the position from a fixed start time.
Data (built from the app's KJV + verse timings + measured chapter lengths): the-bible-live/data.json, the-bible-live/b/<book>.json
  python3 -I _tools/bible_live_page.py
"""
import os, json
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(SITE, "_tools")
exec(open(os.path.join(T, "theme.py")).read())
PATH = "/the-bible-live/"
AUDIO = "https://raw.githubusercontent.com/upversebible/upverse-audio/main/kjv3/"
EPOCH = "2026-12-01T05:00:00Z"   # Genesis 1:1 began at midnight ET, Dec 1 2026; the loop has run ever since

LCSS = """<style>
.lv{position:relative;min-height:calc(100vh - 120px);min-height:calc(100dvh - 120px);overflow:hidden;color:#fff;display:flex;flex-direction:column;justify-content:center;isolation:isolate}
.lv .sky{position:absolute;inset:0;z-index:-3;transition:background 4s ease}
.lv .glow{position:absolute;z-index:-2;width:70vmax;height:70vmax;border-radius:50%;filter:blur(60px);opacity:.55;animation:drift 38s ease-in-out infinite alternate;transition:background 4s}
.lv .g1{left:-20vmax;top:-25vmax}.lv .g2{right:-25vmax;bottom:-30vmax;animation-duration:52s;animation-direction:alternate-reverse}
@keyframes drift{0%{transform:translate(0,0) scale(1)}100%{transform:translate(8vmax,6vmax) scale(1.15)}}
.lv .land{position:absolute;left:0;right:0;bottom:0;height:34%;z-index:-1;transition:opacity 4s}
.lv .land svg{width:100%;display:block!important;height:100%;display:block}
.lv .stars{position:absolute;inset:0;z-index:-2;background-image:radial-gradient(1px 1px at 20% 30%,#fff8,transparent),radial-gradient(1px 1px at 70% 20%,#fff6,transparent),radial-gradient(1.5px 1.5px at 40% 12%,#fff9,transparent),radial-gradient(1px 1px at 85% 45%,#fff5,transparent),radial-gradient(1px 1px at 10% 55%,#fff6,transparent),radial-gradient(1px 1px at 60% 40%,#fff4,transparent);opacity:0;transition:opacity 4s}
.lv .in{max-width:860px;margin:0 auto;padding:48px 22px 120px;text-align:center}
.lv .tag{display:inline-flex;align-items:center;gap:8px;font:700 13px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;background:#0006;border:1px solid #fff3;padding:8px 12px;border-radius:999px;color:#fff}
.lv .dot{width:9px;height:9px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 0 0 #ff3b3b99;animation:pulse 1.8s infinite,rblink 1.2s ease-in-out infinite}@keyframes rblink{50%{opacity:.15}}
@keyframes pulse{70%{box-shadow:0 0 0 10px #ff3b3b00}100%{box-shadow:0 0 0 0 #ff3b3b00}}
.lv h1{font-family:'Playfair Display',Georgia,serif;font-size:clamp(34px,6vw,58px);margin:18px 0 4px;color:#fff;text-shadow:0 2px 20px #0008}
.lv .by{margin:0 0 28px;opacity:.85;font-size:15px}.lv .by a{color:#fff}
.lv p.ref{color:#fff!important;text-align:center!important;width:100%;display:block!important;font:600 clamp(18px,2.6vw,22px)/1.3 Inter,system-ui,sans-serif;letter-spacing:.04em;opacity:.9;margin:0 0 12px}
.lv .vt{font:500 clamp(24px,4.2vw,40px)/1.35 Georgia,'Times New Roman',serif;margin:0 auto;max-width:780px;text-shadow:0 2px 24px #000a;min-height:3.2em;transition:opacity .6s}
.lv .vt.fade{opacity:0}.lv .pv{max-width:720px;margin:0 auto 14px;font:400 clamp(16px,2.6vw,21px)/1.4 Georgia,'Times New Roman',serif;opacity:.55;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.lv .pv:empty{display:none}.lv .pv small{display:block;font:600 12px Inter,system-ui,sans-serif;letter-spacing:.08em;opacity:.8;margin-bottom:2px}.lv .pv .red{color:#e3121b}.lv .pv.up{animation:up .7s cubic-bezier(.2,.7,.2,1)}@keyframes up{from{transform:translateY(90px) scale(1.25);opacity:1}to{transform:none;opacity:.55}}.lv .vt span{display:inline-block;transition:opacity .35s ease,filter .35s ease,transform .35s ease,color .2s,text-shadow .2s}.lv .vt span.red{color:#e3121b;text-shadow:0 1px 2px #0009,0 0 22px #0006}.lv .vt.hl span{opacity:0;filter:blur(6px);transform:translateY(4px)}.lv .vt.hl span.said,.lv .vt.hl span.on{opacity:1;filter:none;transform:none}.lv .vt.hl span.on{color:#ffe39a;text-shadow:0 0 18px #ffd2668c}.lv .vt.hl span.on.red{color:#ff1f2a;text-shadow:0 1px 2px #0009,0 0 16px #ff1a1a99}.lv .air{position:absolute;top:16px;right:16px;display:flex;align-items:center;gap:8px;font:700 12px/1 Inter,system-ui,sans-serif;letter-spacing:.16em;color:#fff;background:#000a;border:1px solid #ff3b3b66;border-radius:8px;padding:8px 11px;z-index:2}.lv .air i{width:10px;height:10px;border-radius:50%;background:#ff3b3b;box-shadow:0 0 10px #ff3b3b}.lv .air i{animation:rblink 1.2s ease-in-out infinite}.lv .air b{font-variant-numeric:tabular-nums;font-weight:600;letter-spacing:.06em}@keyframes blink{to{visibility:hidden}}@media (prefers-reduced-motion:reduce){.lv .glow,.lv .dot,.lv .air i{animation:none!important}}
.lv .ctl{margin:30px 0 0;display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.lv .ctl button{min-height:52px;padding:0 24px;border-radius:999px;border:0;font:700 17px Inter,system-ui,sans-serif;cursor:pointer;background:#fff;color:#111}
.lv .ctl button.ghost{background:#0006;color:#fff;border:1px solid #fff5}
.lv .cd{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;max-width:620px;margin:26px auto 0}.lv .cd div{background:#0006;border:1px solid #fff2;border-radius:14px;padding:10px 8px;display:flex;flex-direction:column;gap:2px}.lv .cd small{font:600 11px Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;opacity:.75}.lv .cd b{font:700 clamp(16px,4vw,22px)/1.2 Inter,system-ui,sans-serif;font-variant-numeric:tabular-nums;white-space:nowrap}.lv .cd span{font-size:12px;opacity:.75}.lv .meta{margin:18px 0 0;font-size:14px;opacity:.8}
.lv .bar{height:4px;background:#fff3;border-radius:4px;max-width:420px;margin:10px auto 0;overflow:hidden}.lv .bar i{display:block;height:100%;background:#fff;width:0}
.lv .tln{margin:22px auto 0;max-width:560px;background:#0007;border:1px solid #fff2;border-radius:16px;padding:14px 18px;text-align:left;backdrop-filter:blur(6px)}.lv .tln h2{font:700 13px Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin:0 0 8px;color:#fff;opacity:.85}.lv .tln ol{list-style:none;margin:0;padding:0 0 0 26px;position:relative}.lv .tln ol::before{content:'';position:absolute;left:8px;top:6px;bottom:6px;width:3px;border-radius:3px;background:#ffffff26}.lv .tln .fill{position:absolute;left:8px;top:6px;width:3px;border-radius:3px;background:linear-gradient(#d6a852,#f6ecd6);box-shadow:0 0 10px #f2c66d88;transition:height .6s}.lv .tln li{position:relative;display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:7px 0;font-size:15px}.lv .tln li::before{content:'';position:absolute;left:-23px;top:12px;width:9px;height:9px;border-radius:50%;background:#1c1c1c;border:2px solid #ffffff55}.lv .tln li.done{opacity:.6}.lv .tln li.done::before{background:#d6a852;border-color:#d6a852}.lv .tln li.now::before{left:-26px;top:9px;width:13px;height:13px;background:#fff1c4;border-color:#fff;box-shadow:0 0 0 4px #f2c66d44,0 0 14px #f2c66d}.lv .tln li.now{font-weight:700}.lv .tln a{color:#fff;text-decoration:none}.lv .tln a:hover{text-decoration:underline}.lv .tln span{white-space:nowrap;opacity:.85;font-variant-numeric:tabular-nums}.lv .tln li.star a::after{content:' ★';color:#f2c66d}.lv .soon{margin:26px auto 0;max-width:560px;background:#0007;border:1px solid #fff2;border-radius:16px;padding:14px 18px;text-align:left;backdrop-filter:blur(6px)}
.lv .soon h2{font:700 13px Inter,system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;margin:0 0 8px;color:#fff;opacity:.85}
.lv .soon li{display:flex;justify-content:space-between;gap:12px;padding:5px 0;border-bottom:1px solid #fff1;font-size:15px}.lv .soon li:last-child{border:0}.lv .soon b{font-weight:600}
.lv .soon ul{list-style:none;margin:0;padding:0}
</style>"""

SCENES = """{law:{sky:'linear-gradient(180deg,#2a1608 0%,#7a3d12 45%,#e0a050 78%,#f3c77a 100%)',g:['#ffb86b','#a0461c'],land:'M0 70 Q 20 52 42 64 T 85 58 T 100 66 V100 H0Z',lc:'#3a1d0b',stars:0,name:'Desert'},
hist:{sky:'linear-gradient(180deg,#14233a 0%,#3d5a6e 45%,#d9a066 85%,#f2c98e 100%)',g:['#ffcf8a','#4f7a6a'],land:'M0 62 Q 18 48 35 58 T 70 50 T 100 60 V100 H0Z',lc:'#1f3524',stars:0,name:'Hills at dawn'},
poet:{sky:'linear-gradient(180deg,#0b1430 0%,#1d2f5e 50%,#4c5f93 80%,#8fa3c9 100%)',g:['#7fa6ff','#2a3c7a'],land:'M0 74 Q 25 70 50 74 T 100 73 V100 H0Z',lc:'#0d1733',stars:1,name:'Still waters'},
proph:{sky:'linear-gradient(180deg,#120b22 0%,#3a2350 45%,#6b3d63 78%,#b0675e 100%)',g:['#c084fc','#7b2d5e'],land:'M0 66 L 15 54 L 28 63 L 44 46 L 58 61 L 74 50 L 100 64 V100 H0Z',lc:'#1a0f24',stars:1,name:'Storm over the mountains'},
gosp:{sky:'linear-gradient(180deg,#0e2a3a 0%,#1f5c6e 45%,#d8a25a 82%,#f6d08c 100%)',g:['#ffd27a','#1f8a8a'],land:'M0 60 Q 20 50 40 58 Q 60 66 100 56 V70 Q 50 76 0 72Z M0 72 Q 50 78 100 70 V100 H0Z',lc:'#14343a',stars:0,name:'Sea of Galilee'},
acts:{sky:'linear-gradient(180deg,#0b2240 0%,#1c4f7a 50%,#5d93b8 82%,#a9cfe0 100%)',g:['#8fd3ff','#1d4f8a'],land:'M0 72 Q 12 66 25 72 T 50 72 T 75 72 T 100 72 V100 H0Z',lc:'#0c2a45',stars:0,name:'Open sea'},
lett:{sky:'linear-gradient(180deg,#140c06 0%,#3b2310 50%,#7a4a22 82%,#c08a4f 100%)',g:['#ffb35c','#5a2e10'],land:'M0 78 H100 V100 H0Z',lc:'#1b0f06',stars:0,name:'Candlelight'},
rev:{sky:'linear-gradient(180deg,#1a1236 0%,#4b3a8a 40%,#e8b860 78%,#fff1c4 100%)',g:['#fff0b3','#8a6cff'],land:'M0 80 Q 50 70 100 80 V100 H0Z',lc:'#2a1f4d',stars:1,name:'Glory'}}"""

JS = """<script>(function(){
var EV=[];var EP=Date.parse('%EPOCH%'),AU='%AUDIO%',D,cum=[],L=0,books={},cur={b:-1,c:-1,v:-1},a=new Audio(),on=false,scene='';
var SC=%SCENES%;
function $(i){return document.getElementById(i)}
function sceneFor(b){return b<5?'law':b<17?'hist':b<22?'poet':b<39?'proph':b<43?'gosp':b<44?'acts':b<65?'lett':'rev'}
function setScene(b){var k=sceneFor(b);if(k===scene)return;scene=k;var s=SC[k];$('sky').style.background=s.sky;$('g1').style.background='radial-gradient(circle,'+s.g[0]+',transparent 65%)';$('g2').style.background='radial-gradient(circle,'+s.g[1]+',transparent 65%)';$('landp').setAttribute('d',s.land);$('landp').setAttribute('fill',s.lc);$('stars').style.opacity=s.stars;$('scn').textContent=s.name}
function loc(sec){var i=0,lo=0,hi=cum.length-1;while(lo<hi){var m=(lo+hi+1)>>1;if(cum[m]<=sec)lo=m;else hi=m-1}i=lo;var b=0,k=i;while(k>=D.c[b]){k-=D.c[b];b++}return{i:i,b:b,c:k+1,off:sec-cum[i]}}
function now(){var s=((Date.now()-EP)/1000)%L;return s<0?s+L:s}
var bk={};function book(b){return books[b]||(books[b]=fetch('b/'+b+'.json').then(function(r){return r.json()}).then(function(j){bk[b]=j;return j}))}
function hm(s){s=Math.max(0,Math.round(s));var d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);return d?d+'d '+h+'h':h?h+'h '+m+'m':m+'m'}
function ms(x){x=Math.max(0,Math.floor(x));var h=Math.floor(x/3600),m=Math.floor(x%3600/60),s=x%60;return(h?h+':'+('0'+m).slice(-2):m)+':'+('0'+s).slice(-2)}
function show(b,c,v,txt,j){var rf=j&&j.r&&j.r[c+':'+v];var r=D.n[b]+' '+c+':'+v;if(cur.b===b&&cur.c===c&&cur.v===v)return;var e=$('vt'),pv=$('pv'),orf=$('ref').textContent;if(cur.v>0&&e.childNodes.length){var h=e.cloneNode(true);[].forEach.call(h.querySelectorAll('span'),function(x){x.classList.remove('said','on')});pv.innerHTML='';var sm=document.createElement('small');sm.textContent=orf;pv.appendChild(sm);while(h.firstChild)pv.appendChild(h.firstChild);pv.classList.remove('up');void pv.offsetWidth;pv.classList.add('up')}cur={b:b,c:c,v:v};e.classList.add('fade');var ws=txt.split(' '),tot=0,cw=[];ws.forEach(function(w){tot+=w.length+1+(/[.?!]$/.test(w)?8:/[,;:]$/.test(w)?4:0);cw.push(tot)});cur.cw=cw.map(function(x){return x/tot});cur.wi=-1;setTimeout(function(){e.innerHTML='';ws.forEach(function(w,k){var sp=document.createElement('span');sp.textContent=w;if(rf&&(rf===1||rf.charAt(k)==='1'))sp.className='red';e.appendChild(sp);if(k<ws.length-1)e.appendChild(document.createTextNode(' '))});e.classList.remove('fade')},350);$('ref').textContent=r;document.title=r+' · The Bible, Live';
 var slug=(b===65?'revelation-of-john':D.n[b].toLowerCase().replace(/ /g,'-'));$('read').href='/bible/'+slug+'/'+c+'/#v'+v}
function verseAt(j,c,t){var ts=j.t[c-1],v=1;for(var k=0;k<ts.length;k++){if(ts[k]<=t)v=k+1}return v}
function tick(){var p=on&&!a.paused&&a.dataset.i?{i:+a.dataset.i,b:+a.dataset.b,c:+a.dataset.c,off:a.currentTime}:loc(now());setScene(p.b);
 book(p.b).then(function(j){var v=verseAt(j,p.c,p.off);show(p.b,p.c,v,j.v[p.c-1][v-1],j)});
 var tot=now();$('bari').style.width=(tot/L*100).toFixed(2)+'%';$('pos').textContent=Math.round(tot/L*100)+'% through this reading · '+D.n[p.b]+' '+p.c;
 var ch=D.d[p.i]-p.off,nx=(p.i+1)%cum.length,nb=0,nk=nx;while(nk>=D.c[nb]){nk-=D.c[nb];nb++}$('cdn').textContent=D.n[p.b]+' '+p.c;$('cds').textContent='started '+new Date(Date.now()-p.off*1000).toLocaleTimeString([],{hour:'numeric',minute:'2-digit'});$('cdc').textContent=ms(ch);$('cdx').textContent=D.n[nb]+' '+(nk+1);$('cdf').textContent=hm(L-tot);var k=0;while(k<EV.length&&EV[k].p<=tot)k++;var h='',rows=[];for(var q=-2;q<6;q++){var x=(k+q+EV.length)%EV.length;rows.push([q,EV[x]])}var cur2=D.n[p.b]+' '+p.c;rows.forEach(function(r){var e=r[1],q=r[0];if(q===0)h+='<li class="now"><b>Now · '+cur2+'</b><span>live</span></li>';var dt=e.p-tot;if(dt<0&&q>=0)dt+=L;var nm=e.u?'<a target="_blank" rel="noopener" href="'+e.u+'">'+e.n+'</a>':'<a>'+e.n+'</a>';h+='<li class="'+(q<0?'done':'')+(e.s?' star':'')+'">'+nm+'<span>'+(q<0?'done':'in '+hm(dt))+'</span></li>'});var ol=$('tl');ol.innerHTML='<i class="fill" id="tlf"></i>'+h;var nw=ol.querySelector('.now');$('tlf').style.height=(nw?nw.offsetTop+10:0)+'px'}
var st=0;function hl(){requestAnimationFrame(hl);var e=$('vt');if(!(on&&!a.paused&&a.dataset.i)){e.classList.remove('hl');return}
 var b=+a.dataset.b,c=+a.dataset.c,j=bk[b];if(!j||cur.b!==b||cur.c!==c||!cur.cw)return;var ts=j.t[c-1],t=a.currentTime,v=cur.v,t0=ts[v-1],t1=v<ts.length?ts[v]:D.d[+a.dataset.i];
 var f=Math.max(0,Math.min(1,(t-t0)/Math.max(.5,t1-t0-.35))),k=0;while(k<cur.cw.length-1&&cur.cw[k]<f)k++;if(k===cur.wi&&e.classList.contains('hl'))return;var sp=e.getElementsByTagName('span');if(sp.length!==cur.cw.length)return;cur.wi=k;e.classList.add('hl');
 for(var n=0;n<sp.length;n++){sp[n].classList.toggle('said',n<k);sp[n].classList.toggle('on',n===k)}}
requestAnimationFrame(hl);
function play(){st=Date.now();var p=loc(now());a.src=AU+'b'+p.b+'_c'+p.c+'.m4a';a.dataset.i=p.i;a.dataset.b=p.b;a.dataset.c=p.c;var go=function(){a.currentTime=Math.min(p.off,(a.duration||p.off+1)-0.5);a.play().catch(function(){})};a.addEventListener('loadedmetadata',go,{once:true});a.load();a.play().catch(function(){})}
a.addEventListener('ended',function(){if(!on)return;var p=loc(now()),i=+a.dataset.i;if(p.i===i){p=loc(cum[(i+1)%cum.length]+0.01)}var n=p.i;a.src=AU+'b'+p.b+'_c'+p.c+'.m4a';a.dataset.i=n;a.dataset.b=p.b;a.dataset.c=p.c;var drift=p.off;a.addEventListener('loadedmetadata',function(){if(drift>20)a.currentTime=drift;a.play()},{once:true});a.load()});
$('join').onclick=function(){if(!on||a.paused){on=true;play();this.textContent='Pause'}else{on=false;a.pause();this.textContent='Listen live'}};function reset(){on=false;try{a.pause()}catch(x){}$('join').textContent='Listen live'}window.addEventListener('pageshow',function(ev){if(ev.persisted)reset()});a.addEventListener('error',function(){if(on)setTimeout(function(){if(on)play()},1500)});
fetch('data.json').then(function(r){return r.json()}).then(function(j){D=j;for(var i=0;i<D.d.length;i++){cum.push(L);L+=D.d[i]}EV=[];var base=function(b,c){var i=0;for(var k=0;k<b;k++)i+=D.c[k];return i+c-1};D.tl.forEach(function(e){EV.push({n:e[0],p:cum[base(e[1],e[2])]+e[4],u:e[5]})});D.f.forEach(function(f){EV.push({n:f[0],p:cum[base(f[1],f[2])]+f[4],s:1})});EV.sort(function(x,y){return x.p-y.p});tick();setInterval(tick,400)})
})();</script>"""

def run():
    title = "The Bible, Live: The Whole King James Bible Playing Right Now | UpVerse Bible"
    desc = ("Join the reading already in progress. The whole King James Bible plays on one shared clock, Genesis to Revelation, around the clock, "
            "so everyone who opens this page hears the same verse at the same moment. Free, no sign-up.")
    ld = json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "name": "The Bible, Live", "description": desc, "url": BASE + PATH, "inLanguage": "en"},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Audio Bible", "item": BASE + "/audio-bible/"}, {"@type": "ListItem", "position": 2, "name": "The Bible, Live", "item": BASE + PATH}]}]}).replace("<", "\\u003c")
    s = head(title, desc, PATH, image=f"{BASE}/img/home/upverse-reading-plan-share.jpg", extra=f'<script type="application/ld+json">{ld}</script>\n' + LCSS) + header(active="audio")
    s += ('<section class="lv" aria-label="The Bible, Live"><div class="sky" id="sky"></div><div class="stars" id="stars"></div>'
          '<div class="glow g1" id="g1"></div><div class="glow g2" id="g2"></div>'
          '<div class="land"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path id="landp" d="M0 80 H100 V100 H0Z" fill="#000"/></svg></div>'
          '<div class="in"><span class="tag"><span class="dot" aria-hidden="true"></span>Live now</span>'
          '<h1>The Bible, Live</h1><p class="by">The whole King James Bible, playing around the clock · by <a href="/app/">UpVerse</a></p>'
          '<div class="pv" id="pv" aria-hidden="true"></div><p class="ref" id="ref" aria-live="polite">Finding the reading…</p><p class="vt" id="vt"></p>'
          '<div class="ctl"><button type="button" id="join">Listen live</button><a class="btn2" id="read" target="_blank" rel="noopener" href="/bible/" style="background:#0006;color:#fff;border:1px solid #fff5;border-radius:999px;min-height:52px;display:inline-flex;align-items:center;padding:0 22px">Read this chapter</a></div>'
          '<div class="cd"><div><small>Reading now</small><b id="cdn"></b><span id="cds"></span></div><div><small>Next chapter</small><b id="cdc"></b><span id="cdx"></span></div><div><small>Bible ends in</small><b id="cdf"></b><span>then restarts</span></div></div>'
          '<p class="meta"><span id="pos"></span> · <span id="scn"></span></p><div class="bar" aria-hidden="true"><i id="bari"></i></div>'
          '<div class="tln"><h2>Bible timeline · live</h2><ol id="tl"><i class="fill" id="tlf"></i></ol></div></div></section>')
    s += ('<section class="sec"><div class="wrap" style="max-width:820px"><h2>How The Bible, Live works</h2>'
          '<p>The whole King James Bible plays from Genesis 1:1 to Revelation 22:21, then starts again, on one clock shared by everyone. '
          'When you open this page you join the reading already in progress, at the same verse as everyone else who is listening right now. '
          'A full reading takes about four and a quarter days, so over a month the whole Bible is read about seven times.</p>'
          '<p>The narration is Michael, an AI voice, reading every chapter of the King James Version. The verse on screen changes as it is read. '
          'Tap <strong>Read this chapter</strong> to follow along, or start from the beginning of any chapter in the <a href="/audio-bible/">Audio Bible</a>.</p>'
          '<p class="links"><a href="/how-long-does-it-take-to-read-the-bible/">How long does it take to read the Bible?</a><a href="/bible-reading-plan/">2027 reading plan</a>'
          '<a href="/audio-bible/">Audio Bible</a><a href="/app/">Get the UpVerse app</a></p></div></section>')
    s += JS.replace("%EPOCH%", EPOCH).replace("%AUDIO%", AUDIO).replace("%SCENES%", SCENES) + footer()
    os.makedirs(f"{SITE}{PATH}", exist_ok=True); open(f"{SITE}{PATH}index.html", "w").write(s)
    print("written", PATH)

if __name__ == "__main__": run()
