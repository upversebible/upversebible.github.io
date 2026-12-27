// Run with node _tools/check_home_discovery.cjs. No live clicks or analytics calls.
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');
const read = name => fs.readFileSync(path.join(__dirname,'..',name),'utf8');
const scripts = html => [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
const tracking = read('assets/web-source.js');
for (const section of ['','audio-bible','bsb','bible','the-bible-live']) {
  const html = read(section ? section+'/index.html' : 'index.html');
  const handlers = scripts(html).filter(s => s.includes("SK='upv_utm'"));
  assert.equal(handlers.length, 1);
  assert.equal(html.split('src="/assets/web-source.js"').length,2);
  const direct = 'web-'+(section || 'home');
  for (const [suffix,referrer,want] of [
    ['','',direct],
    ['','https://chatgpt.com/','chatgpt-web'],
    ['','https://chat.openai.com/','chatgpt-web'],
    ['','https://chatgpt.com.example.org/',direct],
    ['?utm_source=chatgpt.com','','chatgpt-web'],
    ['?utm_source=chatgpt&utm_medium=cpc','','chatgpt-paid-web'],
    ['?utm_source=facebook&utm_campaign=news','https://chatgpt.com/','fb-news'],
    ['#no-analytics','https://chatgpt.com/',null]
  ]) {
    let click, count=0;
    const anchor = {href:html.match(/href="(https:\/\/apps\.apple\.com[^"]+)"/)[1]};
    const session = new Map();
    const c = {URL, URLSearchParams, location:new URL('https://upversebible.com/'+(section ? section+'/' : '')+suffix),
      localStorage:{getItem:()=>null},sessionStorage:{setItem:(k,v)=>session.set(k,v),getItem:k=>session.get(k)},
      document:{referrer,addEventListener:(event,fn)=>{ if (event==='click') click=fn; }},
      gtag:()=>count++};
    c.window=c;
    vm.runInNewContext(handlers[0],c);
    vm.runInNewContext(tracking,c);
    click({target:{closest:()=>anchor}});
    const url = new URL(anchor.href);
    assert.equal(url.hostname,'apps.apple.com');
    assert.equal(url.searchParams.get('ct'),want);
    assert.equal(count,want ? 1 : 0);
  }
}
console.log('40 referral and click checks passed');

async function daily() {
  const home = read('index.html');
  const data = JSON.parse(read('daily/360.json'));
  const sample = JSON.parse(read('daily/'+home.match(/id="votd" data-i="(\d+)"/)[1]+'.json'));
  assert.ok(home.includes(sample.bsbchap || sample.chap) && home.includes(sample.ref));
  assert.ok(home.includes('id="votd-h" href="/verse-of-the-day/"'));
  assert.ok(!home.includes("var t=document.getElementById('vdate')"));
  const source = scripts(home).find(s=>s.includes("fetch('/daily/"));
  let now='2026-12-26T16:30:00', mode='offline', resolvePending;
  class Clock extends Date {
    constructor(...args) {super(...(args.length ? args : [now]));}
  }
  const nodes = {'#vdate':{dateTime:'2026-12-25'},'.vt':{replaceChildren(...list){this.list=list;}},
    '.vr':{textContent:'Prior verse'},'.vbody':{},'.vchap':{href:'/previous/'},'.vdev':{},
    '.verse-art':{style:{setProperty(){}}}};
  const events={}, calls=[], timers=new Map();
  const on=(key,f)=>events[key]=f;
  const ctx={Date:Clock, AbortController,
    setTimeout(f,n){timers.set(f,n);return f;}, clearTimeout(f){timers.delete(f);},
    window:{addEventListener:on},document:{getElementById:()=>({dataset:{},querySelector:k=>nodes[k]}),
      createElement:()=>({}),addEventListener:on},
    fetch: async url=>{
      calls.push(url);
      if (mode==='offline') throw Error('offline');
      if (mode==='invalid') return {ok:true,json:async()=>({})};
      if (mode==='pending') return new Promise(resolve=>{resolvePending=resolve;});
      return {ok:true,json:async()=> mode==='kjv'? {...data,bsb:[]}:data};
    }};
  vm.runInNewContext(source,ctx);
  await new Promise(setImmediate);
  assert.equal(nodes['#vdate'].dateTime,'2026-12-25');
  assert.equal(nodes['.vr'].textContent,'Prior verse');
  assert.equal([...timers.values()][0],60000);
  mode='invalid';
  await events.online();
  assert.equal(nodes['.vchap'].href,'/previous/');
  assert.equal(nodes['#vdate'].dateTime,'2026-12-25');
  mode='ok';now='2026-12-27T23:59:59';
  await events.online();
  assert.equal(calls.at(-1),'/daily/360.json');
  assert.equal(nodes['.vr'].textContent,data.ref+' (BSB)');
  assert.equal(nodes['.vt'].list[0].textContent,data.bsb[0][0]);
  assert.equal(nodes['.vt'].list[0].className,'r');
  assert.equal(nodes['.vchap'].href,data.bsbchap);
  assert.equal(nodes['.vdev'].href,data.url);
  assert.equal(nodes['#vdate'].dateTime,'2026-12-27');
  assert.equal(timers.size,1);
  assert.equal([...timers.values()][0],1100);
  const n = calls.length;
  events.visibilitychange();
  assert.equal(calls.length,n);
  mode='pending';now='2026-12-28T00:00:01';
  const stale=[...timers.keys()][0]();
  assert.equal(calls.at(-1),'/daily/361.json');
  mode='kjv';now='2027-01-01T10:00:00';
  await events.online();
  assert.equal(calls.at(-1),'/daily/0.json');
  assert.equal(nodes['.vr'].textContent,data.ref+' (KJV)');
  assert.equal(nodes['.vchap'].href,data.chap);
  resolvePending({ok:true,json:async()=>data});
  await stale;
  assert.equal(nodes['#vdate'].dateTime,'2027-01-01');
  assert.equal(nodes['.vchap'].href,data.chap);
  for(const [day,i] of [['2028-02-28',58],['2028-02-29',58],['2028-03-01',59],['2028-12-31',364]]) {
    now=day+'T12:00:00';
    await events.online();
    assert.equal(calls.at(-1),'/daily/'+i+'.json');
    assert.equal(nodes['#vdate'].dateTime,day);
  }
  console.log('Daily reading, retry, rollover, stale response and translation checks passed');
}
daily().catch(e=>{ console.error(e); process.exitCode=1; });
