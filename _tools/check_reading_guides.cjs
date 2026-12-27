// Run node _tools/check_reading_guides.cjs from the repository root.
const fs = require("node:fs");
const vm = require("node:vm");
const read = p => fs.readFileSync(p,"utf8");
const run = (source, bindings) => vm.runInNewContext(source,{...bindings,URL,URLSearchParams},{timeout:3000});
function validate(read,runJS){
 const requireIt=(ok,msg)=>{if(!ok)throw Error(msg)};
 const slugs=['bible-reading-plan','chronological-bible-reading-plan','two-year-bible-reading-plan','7-day-bible-reading-plan','bible-stories-for-everyday-life','bible-bedtime-stories','bible-widgets-iphone','app'];
 const sitemap=read('sitemap.xml'),publicMap=read('sitemap/index.html');
 const paths=new Set([...sitemap.matchAll(/<loc>https:\/\/upversebible\.com(.*?)<\/loc>/g)].map(m=>m[1]));
 let ref, totals=[];
 for (const [i,slug] of slugs.entries()) {
  const h=read(slug+'/index.html');
  requireIt(h.includes(`rel="canonical" href="https://upversebible.com/${slug}/"`)&&paths.has('/'+slug+'/'),slug+' canonical or sitemap');
  if(i>0&&i<7)requireIt(publicMap.includes(`href="/${slug}/"`)&&h.includes(`<meta property="og:url" content="https://upversebible.com/${slug}/">`),slug+' links');
  requireIt((h.match(/<h1\b/g)||[]).length===1,slug+' h1');
  const graph=[...h.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map(m=>JSON.parse(m[1]));
  if(slug==='app'){
    const app=graph[0]['@graph'].find(g=>g['@type']==='MobileApplication');
    requireIt(app.downloadUrl.endsWith('6839408539')&&app.name==='UpVerse Bible','app metadata');
    const faqs=graph[0]['@graph'].find(g=>g['@type']==='FAQPage').mainEntity;
    for(const f of faqs)requireIt(h.includes('<summary>'+f.name+'</summary><p>'+f.acceptedAnswer.text+'</p>'),f.name);
  }
  if(i>3)continue;
  const days=[365,365,730,7][i];
  const items=[...h.matchAll(/<li(?: [^>]+)?>(.*?)<\/li>/gs)].filter(m=>m[1].includes('data-plan '));
  const chapters=items.flatMap(m=>[...m[1].matchAll(/<a data-plan href="\/bsb\/([^"]+)"/g)].map(v=>v[1]));
  requireIt(items.length===days&&h.includes('data-days="'+days+'"'),slug+' days '+items.length);
  for(const ch of chapters)for(const v of ['/bsb/','/bible/'])requireIt(paths.has(v+ch),slug+' '+v+ch);
  const signature=chapters.slice().sort().join(',');
  if(!i)ref=signature;
  if(i!==3)requireIt(new Set(chapters).size===1189&&chapters.length===1189&&signature===ref,slug+' coverage');
  if(i===3)requireIt(chapters.length===7,'beginner chapters');
  if(runJS){
   const memory=new Map();
   const boot=(blocked=false)=>{
    const make=()=>({events:{},classList:{add(){}},addEventListener(k,f){this.events[k]=f},setAttribute(){},focus(){this.focused=true}});
    const panel={dataset:{tracker:slug,days:String(days)},hidden:true}, els={};
    const links=chapters.map(ch=>({pathname:'/bsb/'+ch}));
    const rows=items.map(()=>({ ...make(),querySelector(){return true},prepend(box){this.box=box},closest(){return this},scrollIntoView(){this.scrolled=true}}));
    const doc={querySelector:()=>panel,querySelectorAll:q=>q==='main li'?rows:links,getElementById:k=>els[k]??=make(),createElement:make};
    const storage={getItem:k=>memory.get(k)||null,setItem(k,v){if(blocked)throw Error('blocked');memory.set(k,v)}};
    runJS(read('assets/reading-checklist.js'),{document:doc,window:make(),location:{hash:''},localStorage:storage});
    requireIt(!panel.hidden,slug+' tracker hidden');
    return {rows,links,els};
   };
   let v=boot(),box=v.rows[0].box;
   box.checked=true;box.events.change();
   v.els['uv-next'].events.click();requireIt(v.rows[1].open&&v.rows[1].scrolled,slug+' jump');
   v.els['plan-version'].value='bible';v.els['plan-version'].events.change();
   v=boot();requireIt(v.rows[0].box.checked&&v.links.every(a=>a.pathname.startsWith('/bible/')),slug+' persistence');
   box=v.rows[0].box;box.checked=false;box.events.change();requireIt(boot().els['uv-progress'].value===0,slug+' undo');
   requireIt(boot(true).els['uv-storage'].textContent.includes('unavailable'),slug+' no storage');
  }
  totals.push([slug,days,chapters.length]);
 }
 return totals;
}
function checkTracking(read,execute) {
  const raw=read('app/index.html').match(/<script>(\(function\(\)\{var PT=[\s\S]+?)<\/script>/)[1];
  for (const [params,ref,ct] of [['?utm_source=chatgpt.com','','chatgpt-web'],['','https://chatgpt.com/','chatgpt-web'],['?utm_source=youtube&utm_campaign=genesis','https://chatgpt.com/','yt-genesis'],['','https://chatgpt.com.invalid/','web-app'],['?utm_source=chatgpt.com&utm_medium=cpc','','chatgpt-paid-web'],['','','web-app']]){
    let event, gtag=[], goat=[], storage=new Map();
    const vars={window:{gtag:(...e)=>gtag.push(e),goatcounter:{count:e=>goat.push(e)}},document:{referrer:ref,addEventListener:(n,fn)=>{if(n==='click')event=fn}},location:{pathname:'/app/',search:params,hash:''},sessionStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v)},localStorage:{getItem:()=>null}};
    execute(raw,vars);
    execute(read('assets/web-source.js'),vars);
    const a={href:'https://apps.apple.com/app/id6839408539'};
    event({target:{closest:()=>a}});
    if(!a.href.includes('ct='+ct)||gtag.length!==1||gtag[0][2].app_ct!==ct||goat.filter(v=>v.path==='appstore-click-app').length!==1)throw Error(ct+' tracking failed');
  }
}
console.table(validate(read,run));
checkTracking(read,run);
console.log("Channel checks passed");
