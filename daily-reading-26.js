(() => {
  const box = document.getElementById('votd');
  const books = ["genesis","exodus","leviticus","numbers","deuteronomy","joshua","judges","ruth","1-samuel","2-samuel","1-kings","2-kings","1-chronicles","2-chronicles","ezra","nehemiah","esther","job","psalms","proverbs","ecclesiastes","song-of-solomon","isaiah","jeremiah","lamentations","ezekiel","daniel","hosea","joel","amos","obadiah","jonah","micah","nahum","habakkuk","zephaniah","haggai","zechariah","malachi","matthew","mark","luke","john","acts","romans","1-corinthians","2-corinthians","galatians","ephesians","philippians","colossians","1-thessalonians","2-thessalonians","1-timothy","2-timothy","titus","philemon","hebrews","james","1-peter","2-peter","1-john","2-john","3-john","jude","revelation-of-john"];
  const get = s => box.querySelector(s);
  const audio = get('audio');
  const kjv = box.dataset.edition === 'kjv';
  const status = get('.daily-status');
  const dayIndex = d => {
    const y = d.getFullYear();
    const n = (Date.UTC(y,d.getMonth(),d.getDate()) - Date.UTC(y,0,1))/86400000;
    return n - (new Date(y,1,29).getDate() === 29 && n >= 59 ? 1 : 0);
  };
  let current = -1, timer;
  async function read(d) {
    const response = await fetch('/daily/' + dayIndex(d) + '.json');
    if (!response.ok) throw new Error('Daily reading unavailable');
    return response.json();
  }
  function render(v) {
    const bsb = !kjv && v.bsb && v.bsb.length;
    const url = bsb ? v.bsbchap : v.chap;
    const parts = url.split('/');
    const number = books.indexOf(parts[2]);
    const chap = Number(parts[3]);
    const quote = get('.vt');
    quote.replaceChildren();
    (bsb ? v.bsb : v.segs).forEach(([s,red]) => {
      const el = document.createElement('span');
      if (red) el.className = 'r';
      el.textContent = s;
      quote.append(el);
    });
    get('.vr').textContent = v.ref;
    get('.kv').textContent = bsb ? 'Berean Standard Bible' : 'King James Version';
    box.querySelectorAll('.vchap').forEach(a => a.href = url);
    get('.vdev').href = v.url;
    get('.vbody').textContent = v.body.split('\n\n')[0];
    get('.vpray').textContent = v.prayer;
    const label = 'Listen to ' + v.ref.split(':')[0] + (bsb ? ' · BSB, Barry Hays' : ' · KJV, AI narration');
    get('.audio-label').textContent = label;
    audio.setAttribute('aria-label',label);
    audio.hidden = number < 0 || !chap;
    if (!audio.hidden) audio.src = 'https://raw.githubusercontent.com/upversebible/upverse-audio/main/' +
        (bsb ? 'bsb-hays-v1' : 'kjv3b') + '/b' + number + '_c' + chap + '.m4a';
  }
  audio.addEventListener('error',()=>{
    if(kjv && audio.src.includes('/kjv3b/')) {
      audio.src = audio.src.replace('/kjv3b/', '/kjv3/');
      return;
    }
    get('.audio-error').hidden=false;
  });
  async function refresh(){
    const d = new Date(), index = dayIndex(d);
    clearTimeout(timer);
    timer = setTimeout(refresh, new Date(d.getFullYear(),d.getMonth(),d.getDate()+1)-d+250);
    if(current === index) return;
    try{
      const v = await read(d);
      if(dayIndex(new Date())!==index) return;
      get('.audio-error').hidden=true;
      render(v);
      current=index;
      status.textContent = d.toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric'});
    }catch{
      status.textContent='Today’s update is unavailable. Showing a sample reading.';
      clearTimeout(timer);timer=setTimeout(refresh,60000);
      return;
    }
    const days=document.querySelector('.reading-days');
    if (!days) return;
    {
      const readings=await Promise.allSettled(Array.from({length:7},async (_,k)=>{
        const date=new Date(d.getFullYear(),d.getMonth(),d.getDate()-k-1);
        const item=await read(date);
        const li=document.createElement('li'),a=document.createElement('a');
        a.href=kjv?item.chap:item.bsbchap||item.chap;
        a.textContent=date.toLocaleDateString('en-US',{month:'short',day:'numeric'})+' · '+item.ref;
        li.append(a);
        return li;
      }));
      const items=readings.filter(v=>v.status==='fulfilled').map(v=>v.value);
      if (index !== current) return;
      days.replaceChildren(...items);
      days.parentElement.hidden=!items.length;
    }
  }
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)refresh()});
  refresh();
})();