// Run from repository root after regenerating the annual BSB schedule and app page.
const fs = require("node:fs");
const read = p => fs.readFileSync(p,"utf8");
function buildPlans(chapters){
  const bookNames = Object.fromEntries(chapters.filter(r=>r[1]===1).map(([b,c,name])=>[b,name.replace(/ 1$/,'')]));
  const ids = chapters.map(([b,c])=>b+'/'+c);
  if(ids.length!==1189 || new Set(ids).size!==1189 || Object.keys(bookNames).length!==66) throw Error('Check the annual plan');
  const sequence = `genesis job exodus leviticus numbers deuteronomy joshua judges ruth
    1-samuel 2-samuel 1-chronicles psalms 1-kings:1-11 2-chronicles:1-9 proverbs song-of-solomon ecclesiastes
    1-kings:12-22 2-chronicles:10-20 2-kings:1-14 2-chronicles:21-25 jonah amos hosea
    2-kings:15-20 2-chronicles:26-32 isaiah micah 2-kings:21-23 2-chronicles:33-35 nahum zephaniah habakkuk
    jeremiah 2-kings:24-25 2-chronicles:36 lamentations obadiah ezekiel daniel
    ezra:1-6 haggai zechariah esther ezra:7-10 nehemiah joel malachi
    matthew mark luke john acts:1-14 james galatians acts:15-18 1-thessalonians 2-thessalonians acts:19
    1-corinthians acts:20 2-corinthians romans acts:21-28 ephesians philippians colossians philemon
    1-timothy titus 2-timothy hebrews 1-peter 2-peter jude 1-john 2-john 3-john revelation-of-john`;
  function expand(s){
    return s.trim().split(/\s+/).flatMap(part=>{
      const [book,range]=part.split(':');
      const [start,end]=range?range.split('-').map(Number):[1,200];
      const res=chapters.filter(([b,c])=>b===book && c>=start && c<=(end||start));
      if(!res.length||range&&res.length!==(end||start)-start+1)throw Error(part);
      return res;
    });
  }
  function divide(all,n) {
    if(all.length!==ids.length || all.map(([b,c])=>b+'/'+c).sort().join()!==ids.slice().sort().join())throw Error('Every chapter must appear once');
    return Array.from({length:n},(_,i)=>all.slice(Math.floor(i*all.length/n),Math.floor((i+1)*all.length/n)));
  }
  const beginner = [
    ['mark:1','A beginning','Notice what Jesus does before the crowds arrive and what He asks the fishermen to do.'],
    ['luke:15','Being found','Compare the celebrations in the three stories. Who is still outside at the end?'],
    ['psalms:23','A prayer for a hard day','Read slowly. What changes in the way the psalmist addresses the shepherd in the valley?'],
    ['john:3','An honest question','Follow the questions Nicodemus brings to Jesus. Read the verses on both sides of John 3:16.'],
    ['matthew:6','Prayer in private','Look at the requests in the prayer Jesus teaches. Choose one to pray about today.'],
    ['luke:24','The road to Emmaus','What do the two travelers notice before they recognize Jesus, and what do they do afterward?'],
    ['acts:2','A community takes shape','Notice how the new believers spend their time in verses 42–47. Choose one practice to revisit.']
  ];
  const track=(id,count)=>`<div class="uv-track" data-tracker="${id}" data-days="${count}" hidden>
<strong id="uv-count" aria-live="polite"></strong><progress id="uv-progress" max="${count}" value="0" aria-label="Reading progress"></progress>
<button id="uv-next" class="btn" type="button">Continue</button><p class="muted" id="uv-storage"></p></div>
<script defer src="/assets/reading-checklist.js"></script>`;
  const selector='<p><label>Chapter links <select id="plan-version"><option value="bsb">Berean Standard Bible</option><option value="bible">King James Version</option></select></label></p>';
  const links=[
    ['bible-reading-plan','Bible in a year'],
    ['chronological-bible-reading-plan','Chronological plan'],
    ['two-year-bible-reading-plan','Two-year plan'],
    ['7-day-bible-reading-plan','Seven days for beginners']
  ];
  const nav=except=>`<nav class="uv-guide-links" aria-label="Other reading plans">${links.filter(([slug])=>slug!==except).map(([slug,label])=>`<a href="/${slug}/">${label}</a>`).join('')}</nav>`;
  function list(days,id){
    let html=selector+track(id,days.length), step=days.length===7?7:30;
    for(let i=0;i<days.length;i+=step){
      const slice=days.slice(i,i+step);
      const names=slice.flat().map(([book])=>bookNames[book]);
      if(days.length>7)html+=`<details${i===0?' open':''}><summary>Days ${i+1}–${i+slice.length} · ${names[0]}${names.at(-1)!==names[0]?' to '+names.at(-1):''}</summary>`;
      html+='<ul class="uv-days">';
      slice.forEach((day,k)=>{
        const note=days.length===7?beginner[i+k]:null;
        html+=`<li><strong>Day ${i+k+1}${note?' · '+note[1]:''}</strong> &nbsp; `+day.map(([book,c],j)=>{
          const label=bookNames[book]+' '+c;
          return `<a data-plan href="/bsb/${book}/${c}/" aria-label="${label}">${j&&day[j-1][0]===book?c:label}</a>`;
        }).join(', ')+(note?`<p>${note[2]}</p>`:'')+'</li>\n';
      });
      html+='</ul>'+(days.length>7?'</details>':'');
    }
    return html;
  }
  const plans=[
    ['chronological-bible-reading-plan','Chronological Bible Reading Plan in 365 Days','Read all 1,189 chapters in a year, grouped by biblical era. Read the prophets alongside Israel’s history and follow the early church through Acts and the letters.','Follow the story from creation to the early church. Read three or four chapters a day. Start on any date and open each chapter to read or listen.',
    `<h2>How this order works</h2><p>Read the return from exile in Ezra 1–6, then hear Haggai and Zechariah address the people rebuilding the temple. Later, pause in Acts to read letters to churches you have met along the way.</p><p>This guide uses broad historical periods. We keep the Gospels whole and group parallel accounts together. Job follows Genesis as a reading choice. The dates of Job, Joel and several letters are debated. See the <a href="/bible-timeline/">Bible timeline</a> for context.</p>`,
    divide(expand(sequence),365),'era1'],
    ['two-year-bible-reading-plan','Two-Year Bible Reading Plan','Read the Bible in two years at one or two chapters a day. Follow all 66 books in order with free BSB and KJV audio and a checklist saved in your browser.','One or two chapters a day takes you from Genesis to Revelation in 730 readings. Start with Genesis 1 today. A check beside a reading marks the day complete.',
    '<h2>A pace that leaves room to reflect</h2><p>Read one chapter before breakfast. On two-chapter days, try the second after dinner. If you miss a week, pick up with your next unchecked day. Day 366 begins the second half. In a leap year, use the extra day to revisit a favorite passage.</p><p>Prefer to set your own pace? Try the <a href="/bible-reading-time-calculator/">Bible reading time calculator</a>.</p>',divide(chapters,730),'two1'],
    ['7-day-bible-reading-plan','7-Day Bible Reading Plan for Beginners','Start with one chapter a day for seven days. Read or listen to Jesus’ teaching, a psalm, the resurrection and the first Christian community in BSB or KJV.','Start with one chapter today. Read it or play the audio, then take a minute with the question underneath. These prompts are reflections. Each link opens the full Bible text.',
    '<p>At the end of the week, return to <a href="/bsb/mark/2/">Mark 2</a> and keep reading one chapter a day, or <a href="/where-to-start-reading-the-bible/">choose another book to begin</a>.</p>',beginner.map(x=>expand(x[0])),'start1']
  ];
  return {plans:plans.map(([slug,h,d,intro,guide,days,id])=>[slug,h,d,`<p class="lead">${intro}</p>${guide}${nav(slug)}${list(days,id)}<p><a href="/how-to-catch-up-on-a-bible-reading-plan/">What if I miss a day?</a> · <a href="/audio-bible/">Listen to the Bible</a></p>`]),track,nav};
}
const guides = [
  [
    "bible-widgets-iphone",
    "How to Add a Bible Verse Widget on iPhone",
    "Put a free daily Bible verse on your iPhone Home Screen or Lock Screen with UpVerse. Set your translation, choose the size and fix a missing widget.",
    "<p class=\"lead\">Keep a verse where you already look. The standard UpVerse daily verse widget is free. Open <a href=\"https://apps.apple.com/app/id6839408539\">UpVerse on your iPhone</a> once after installing it, then choose a screen.</p>\n<h2>Home Screen</h2><ol><li>Touch and hold an empty spot until the apps move. Tap <strong>Edit</strong>, then <strong>Add Widget</strong>. On some iOS versions you’ll see a plus sign.</li><li>Search for <strong>UpVerse</strong>. Swipe through the sizes. Choose a larger one if you prefer more room for the text.</li><li>Tap <strong>Add Widget</strong>, place it where you want it and tap <strong>Done</strong>.</li></ol>\n<h2>Lock Screen</h2><ol><li>Wake and unlock your iPhone. Touch and hold the Lock Screen, choose <strong>Customize</strong> and select <strong>Lock Screen</strong>.</li><li>Tap the widget area below the clock. Choose UpVerse. If there is no space, remove another widget from that area first.</li><li>Close the picker and tap <strong>Done</strong>. Check the verse against your wallpaper for contrast.</li></ol>\n<h2>Change the translation or color</h2><p>In UpVerse, go to <strong>You → Bible language</strong> to choose the Berean Standard Bible or King James Version. For the Home Screen widget, touch and hold it, choose <strong>Edit Widget</strong> and set Color to <strong>Match the app</strong> if you want it to follow the app theme.</p>\n<h2>Can’t find UpVerse in the list?</h2><p>Make sure the app is installed on this iPhone and open it once. Close the picker and try again. If yesterday’s verse is still showing, open UpVerse and give iOS time to refresh. For help, <a href=\"/support/\">contact UpVerse support</a>.</p><p><a href=\"/verse-of-the-day/\">Read today’s verse and prayer</a></p>"
  ],
  [
    "bible-stories-for-everyday-life",
    "Bible Stories for Everyday Life",
    "Find a Bible story for fear, forgiveness, worry or gratitude. Read the passage, listen to the chapter or try one question at home.",
    "<p class=\"lead\">Pick the situation that feels familiar. Read the passage first, then use the question for reflection or a conversation at home.</p>\n<h2>When you’re in a hurry</h2><p>In <a href=\"/life-of-jesus/parables/the-good-samaritan/\">the Good Samaritan</a>, the traveler who stops also makes plans for tomorrow. Read <a href=\"/bsb/luke/10/#v25\">Luke 10:25–37</a>. Who might need a second check-in after the first offer of help?</p>\n<h2>When you’re afraid to take the next step</h2><p>In <a href=\"/stories/moses-and-the-red-sea/\">Exodus 14</a>, the people see an army behind them and the sea ahead. Compare <a href=\"/bsb/exodus/14/#v13\">verses 13–16</a>. What were they asked to wait for, and when were they asked to move?</p>\n<h2>When you resent someone else’s second chance</h2><p><a href=\"/stories/jonah-and-the-whale/\">Jonah’s story</a> carries on after the fish. Read <a href=\"/bsb/jonah/4/\">Jonah 4</a> and notice what Jonah cares about losing. What would it mean to want mercy for someone who disappointed you?</p>\n<h2>When worry keeps you awake</h2><p>In <a href=\"/bsb/mark/4/#v35\">Mark 4:35–41</a>, the disciples wake Jesus in the storm. What question do they ask Him? Try putting your own concern into a <a href=\"/prayers/night-prayer/\">short night prayer</a>.</p>\n<h2>When it’s easy to forget to say thanks</h2><p>One man turns back after <a href=\"/life-of-jesus/miracles/ten-lepers/\">Jesus heals ten men</a>. Read <a href=\"/bsb/luke/17/#v11\">Luke 17:11–19</a>. Who made a difference for you this week? Name one specific thing you appreciated when you thank them.</p>\n<p>For a week of reflection, read one story each weekday. Over the weekend, revisit one passage in the other translation and talk about what you noticed.</p><nav class=\"uv-guide-links\"><a href=\"/stories/\">All Bible stories</a><a href=\"/verses/bible-verses-about-thankfulness/\">Verses on thankfulness</a><a href=\"/watch/\">Animated Genesis previews</a></nav>"
  ],
  [
    "bible-bedtime-stories",
    "Bible Bedtime Stories and Prayers for Families",
    "Choose a short bedtime Bible story, read or listen to the full chapter, then close with a simple prayer. Three readings for families, with BSB and KJV audio.",
    "<p class=\"lead\">Choose one passage for tonight. The numbered verses give you a short reading. To listen, open the chapter and use its audio player. Each suggested prayer is an original family prayer.</p>\n<h2>Night one · A shepherd who stays close</h2><p>Read <a href=\"/bsb/psalms/23/\">Psalm 23</a> · <a href=\"/bible/psalms/23/\">KJV</a>. Follow the shepherd from the water through the valley and on to the table. Which place would you most like to stop and rest?</p><p><strong>Prayer.</strong> Lord, thank You for walking with us today. Help us rest tonight and trust You in the morning. Amen.</p>\n<h2>Night two · A boat in the wind</h2><p>Read <a href=\"/bsb/mark/4/#v35\">Mark 4:35–41</a> · <a href=\"/bible/mark/4/#v35\">KJV</a>. Imagine the sound of water hitting the boat, then the stillness. What would you have wanted to ask Jesus?</p><p><strong>Prayer.</strong> Jesus, You know what makes us afraid. Help us bring our worries to You and be kind to each other. Amen.</p>\n<h2>Night three · A child in a manger</h2><p>Read <a href=\"/bsb/luke/2/#v8\">Luke 2:8–20</a> · <a href=\"/bible/luke/2/#v8\">KJV</a>. The shepherds spend the night outside with their flock. What sign helps them know which child to look for?</p><p><strong>Prayer.</strong> Father, thank You for the gift of Jesus. Give our family a reason to share good news tomorrow. Amen.</p>\n<nav class=\"uv-guide-links\"><a href=\"/audio-bible/for-sleep/\">Listen to a single psalm before sleep</a><a href=\"/prayers/night-prayer/\">Night prayer</a><a href=\"/stories/the-birth-of-jesus/\">The birth of Jesus</a></nav>"
  ]
];
function createPage(template,slug,h,d,copy){
  const url='https://upversebible.com/'+slug+'/';
  const title=h+' | UpVerse';
  const article={'@context':'https://schema.org','@type':'Article',headline:h,description:d,mainEntityOfPage:url,inLanguage:'en',author:{'@type':'Organization',name:'UpVerse Bible Editorial Team',url:'https://upversebible.com/about/'},publisher:{'@id':'https://upversebible.com/#organization'},image:'https://upversebible.com/og.png'};
  const content=`<main id="main"><article class="sec"><div class="wrap uv-guides">
<p class="crumbs"><a href="/">Home</a> › <a href="/explore-the-bible/">Explore the Bible</a></p>
<h1>${h}</h1>
${copy}
<p class="muted">By the <a href="/about/">UpVerse Bible editorial team</a></p>
<aside class="uv-track"><strong>Take the Bible with you</strong><p>Open UpVerse for free chapter audio, daily verses and iPhone widgets. The first five Genesis episodes are free. Additional episodes require a Stories subscription.</p><div class="row"><a class="btn" href="https://apps.apple.com/app/id6839408539">Get UpVerse for iPhone</a><a class="btn2" href="/app/">Explore the app</a></div></aside>
</div></article></main>`;
  return template.replace(/<main id="main">[\s\S]*?<\/main>/,()=>content)
   .replace(/<title>.*?<\/title>/,`<title>${title}</title>`)
   .replace(/<meta name="description" content="[^"]*">/,`<meta name="description" content="${d}">`)
   .replace(/<link rel="canonical" href="[^"]*">/,`<link rel="canonical" href="${url}">`)
   .replace(/<meta property="og:(title|url|description)" content="[^"]*">/g,(_,k)=>`<meta property="og:${k}" content="${({title,url,description:d})[k]}">`)
   .replace(/<script type="application\/ld\+json">[\s\S]*?<\/script>/,()=>`<script type="application/ld+json">${JSON.stringify(article)}</script>`)
   .replace('</head>','<link rel="stylesheet" href="/assets/reading-guides.css">\n</head>');
}
const template=read('app/index.html');
const annual=read('bible-reading-plan/index.html');
const chapters=[...annual.matchAll(/<a data-plan href="\/bsb\/([^/]+)\/(\d+)\/">([^<]+)<\/a>/g)].map(([,b,n,label])=>[b,+n,label]);
const {plans,track,nav}=buildPlans(chapters);
const one=(s,a,b)=>{if(!s.includes(a)) throw Error('Expected '+a);return s.replace(a,b)};
const change=(slug,fn)=>fs.writeFileSync(slug+'/index.html',fn(annual));
change('bible-reading-plan',s=>{
   if(s.includes('data-tracker="canonical1"'))return s;
   const title='2027 Bible Reading Plan | Read the Bible in a Year | UpVerse';
   return one(s,'</head>','<link rel="stylesheet" href="/assets/reading-guides.css">\n</head>')
    .replaceAll('2027 Bible Reading Plan | Free Printable Checklist | UpVerse',title)
    .replaceAll('Read all 1,189 chapters in 365 days with a free 2027 Bible reading plan. Choose BSB or KJV, listen chapter by chapter, or print the four-page checklist.','Read or listen to the Bible in a year. Track all 365 days on this device, switch between BSB and KJV, or print the free 2027 checklist.')
    .replace('Bible Reading Plan for 2027 (BSB)','2027 Bible Reading Plan')
    .replace('Start the 2027 challenge','Read the Bible in a year')
    .replace('Read Genesis 1–3, then put a check beside the first reading on the printable plan.','Begin with <a href="/bsb/genesis/1/" data-start-chapter>Genesis 1</a> through chapter 3. Check off each day on this device or use the printable plan.')
    .replace('>Berean Standard Bible</span><h1','>BSB and KJV</span><h1')
    .replace('<p><a href="/prayers/new-year-prayer/">',track('canonical1',365)+nav('bible-reading-plan')+'<p><a href="/prayers/new-year-prayer/">')
    .replace(/<script>document.getElementById\("plan-version"\)\.onchange=[\s\S]+?<\/script>/,'');
 });
for(const [slug,title,description,copy] of plans.concat(guides)){
  const html=createPage(template,slug,title,description,copy);
  fs.mkdirSync(slug,{recursive:true});
  fs.writeFileSync(slug+'/index.html',html);
}
