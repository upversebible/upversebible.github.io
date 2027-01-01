// Run from the site root: node _tools/check_reading_calculator.cjs
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const page=fs.readFileSync('bible-reading-time-calculator/index.html','utf8');
const source=page.match(/<script>(\(function\(\)\{var D=[\s\S]*?)<\/script>/)[1];
const d=JSON.parse(source.match(/var D=([\s\S]*?),SR=238/)[1]);
const bsb=JSON.parse(fs.readFileSync('the-bible-live/bsb/data.json','utf8'));
assert.equal(d.r.length,66);
assert.deepEqual(d.r.map(r=>r[0]),bsb.c);
assert.equal(d.r.reduce((a,r)=>a+r[0],0),1189);
let offset=0;
for(const r of d.r){assert.ok(Math.abs(r[4]-bsb.d.slice(offset,offset+r[0]).reduce((a,v)=>a+v,0))<0.011);offset+=r[0];}
const e={};for(const id of ['what','how','mins','start','end','m1','m2','res','w1','w2'])e[id]={value:'',setAttribute(){},addEventListener(name,f){this.change=f}};
e.what.value='all';e.what.selectedOptions=[{text:'The whole Bible'}];e.how.value='s';e.mins.value='15';
vm.runInNewContext(source,{document:{getElementById:id=>e[id]}});
assert.ok(e.res.innerHTML.includes('222 days'));
e.how.value='b';e.how.change();assert.ok(e.res.innerHTML.includes('85 h 35 min')&&e.res.innerHTML.includes('343 days'));
e.how.value='l';e.how.change();assert.ok(e.res.innerHTML.includes('101 h 52 min')&&e.res.innerHTML.includes('408 days'));
e.what.value='nt';e.what.selectedOptions=[{text:'New Testament'}];e.how.value='b';e.how.change();assert.ok(e.res.innerHTML.includes('20 h 34 min'));
e.what.value='all';e.what.selectedOptions=[{text:'The whole Bible'}];e.start.value='2027-01-01';e.end.value='2027-12-31';e.m2.onclick();assert.ok(e.res.innerHTML.includes('15 minutes a day'));
for(const path of ['bible-reading-plan','new-testament-reading-plan','two-year-bible-reading-plan'])assert.ok(page.includes('href="/'+path+'/"'));
console.log('Reading calculator checks passed');
