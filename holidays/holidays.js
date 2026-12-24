/* Holiday science: pick a year (and a subject for 5th and 6th year), then a holiday, then a quiz or a sheet.
   Addresses: #1st-easter, #5th-physics-christmas, and #1st-easter/quiz-1 for one resource.
   The words and drawings for each set are in sets/<year>-<holiday>.json. Teacher answers for the sheets are not on the site. */
(function(){
"use strict";
const YEARS={'1st':'1st year','2nd':'2nd year','3rd':'3rd year',ty:'TY','5th':'5th year','6th':'6th year'};
const SENIOR=['5th','6th'];
const SUBJ={biology:['Biology','Cells, bodies, plants and ecology'],chemistry:['Chemistry','Atoms, reactions and materials'],physics:['Physics','Forces, light, electricity and space'],ag:['Ag Science','Soil, crops, animals and the farm year']};
const HOL={halloween:['Halloween','#2b1a45'],christmas:['Christmas','#0f3a4a'],easter:['Easter','#2f5d22'],summer:['Summer','#0e5a80']};
/* [address, icon, name, card text] */
const RES=[
['quiz-1','quiz','Quiz 1: team quiz',m=>'Five rounds of six questions, with the answers after each round.'],
['quiz-2','board','Quiz 2: points board',m=>`“${m.quiz2.title}”. Teams pick a topic and play for points.`],
['word-search','word','Word search',()=>'The spare letters spell a secret message.'],
['cryptic-sheet','cryptic','Cryptic sheet',()=>'Twelve cryptic clues. Every answer is a science word.'],
['crossword','cross','Crossword',()=>'Key words from the topics in the quizzes.'],
['code-breaker','code','Code breaker',()=>'Answer the questions to crack the secret message.'],
['who-am-i','who','Who am I?',()=>'Eight mystery people and things. Fewer clues, more points.'],
['bingo','bingo','Science bingo',()=>'Call the definition, and they find the word. 32 different cards.'],
['science-behind-it','read','Science behind it',m=>`“${m.read}” One page to read, then questions.`],
['class-challenge','task','Class challenge',m=>`${m.challenge[0]}. ${m.challenge[1]}`],
['design-and-draw','design','Design and draw',m=>`${m.design[0]}. ${m.design[1]}`],
['fact-or-fib','fib','Fact or fib?',()=>'Stand up for fact, sit down for fib. Sixteen surprising sentences on the big screen.',1],
['board-game','game','Board game',m=>`“${m.board}”. Snakes and ladders, with 24 question cards to cut out.`,1],
['dont-say-it','say','Don’t say it!',()=>'Describe the science word without the banned words. 24 cards to cut out.',1],
['colour-by-answer','colour','Colour by answer',()=>'Get the science right to reveal a hidden picture.',1],
['spot-the-mistakes','spot','Spot the mistakes',m=>`“${m.spot}”. Ten science and safety mistakes to find.`,1]];
const THEME={halloween:{d:'#2b1a45',t:'#f2edfa',a:'#c2500f',g:'#ffd166',bye:'Happy Halloween!'},christmas:{d:'#0f3a4a',t:'#eaf4f7',a:'#b3262f',g:'#ffd166',bye:'Happy Christmas!'},easter:{d:'#2f5d22',t:'#f0f7e6',a:'#b23a63',g:'#ffe27a',bye:'Happy Easter!'},summer:{d:'#0e5a80',t:'#e6f4fa',a:'#b8430f',g:'#ffd94d',bye:'Have a great summer!'}};
const sky=(id,a,b)=>`<defs><linearGradient id="${id}" x2="0" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="400" height="300" fill="url(#${id})"/>`;
const dots=(n,r,c,o=.85)=>Array.from({length:n},(_,i)=>`<circle cx="${(i*i*47+i*131+31)%400}" cy="${(i*i*29+i*71+17)%240}" r="${r*(.6+i%3*.35)}" fill="${c}" opacity="${o}"/>`).join('');
const bat=(x,y,s)=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 0q-6-9-9-1-14-14-31-3 13 1 14 12 9-6 16 2 5-3 10 9 5-12 10-9 7-8 16-2 1-11 14-12-17-11-31 3-3-8-9 1z" fill="#150b26"/>`;
const tree=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-7 0h14v18h-14z" fill="#5a3b22"/><path d="M0-130l32 46h-16l28 42h-18l30 42h-112l30-42h-18l28-42h-16z" fill="#1f6b4a"/><path d="M0-130l32 46q-14-10-22 0-10-9-20 0-10-8-22 0z" fill="#fff"/></g>`;
const egg=(x,y,c,d)=>`<g transform="translate(${x} ${y})"><path d="M0-46c20 0 32 30 32 48a32 32 0 0 1-64 0c0-18 12-48 32-48z" fill="${c}"/><path d="M-31-4l10-9 10 9 11-9 11 9 10-9 10 9" fill="none" stroke="${d}" stroke-width="6" stroke-linejoin="round"/></g>`;
const daff=(x,y)=>`<g transform="translate(${x} ${y})"><path d="M0 0v70" stroke="#2f6b1a" stroke-width="5"/>${[0,60,120,180,240,300].map(a=>`<ellipse cy="-13" rx="7" ry="13" fill="#ffe27a" transform="rotate(${a})"/>`).join('')}<circle r="8" fill="#f29a2e"/></g>`;
let uid=0;
const scene=h=>{const g='s'+(uid++);return `<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${{
halloween:()=>sky(g,'#24143f','#7a3b6b')+dots(26,1.6,'#fff')+`<circle cx="285" cy="95" r="54" fill="#ffe9b0"/><circle cx="268" cy="84" r="9" fill="#ecd08a"/><circle cx="302" cy="112" r="13" fill="#ecd08a"/>`+bat(150,80,1.1)+bat(222,126,.7)+bat(80,130,.6)+`<path d="M0 236q110-46 220-14t180-12v90H0z" fill="#1c1030"/><g transform="translate(128 226)"><path d="M-3-44q-2-16 12-22" stroke="#4d7a2a" stroke-width="9" fill="none" stroke-linecap="round"/><ellipse cx="-30" rx="30" ry="42" fill="#d9661a"/><ellipse cx="30" rx="30" ry="42" fill="#d9661a"/><ellipse rx="34" ry="46" fill="#f2832b"/><path d="M-32-10l12-16 12 16zM8-10l12-16 12 16zM-34 10q34 34 68 0l-12 4-8-6-14 8-14-8-8 6z" fill="#ffe27a"/></g><g transform="translate(282 200)"><path d="M-13-52h26M-9-50v34l-28 60q-6 14 9 14h56q15 0 9-14l-28-60v-34" fill="#cfeeee" fill-opacity=".25" stroke="#dff7f7" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><path d="M-24 18h48l12 26q5 11-7 11h-58q-12 0-7-11z" fill="#9be15d"/><circle cx="-4" cy="4" r="5" fill="#9be15d"/><circle cx="6" cy="-14" r="4" fill="#9be15d"/><circle cx="2" cy="-68" r="6" fill="#9be15d"/></g>`,
christmas:()=>sky(g,'#0b2440','#2f7f8f')+`<path d="M0 80q90-60 190-20t210-30v46q-110-10-210 26t-190 12z" fill="#7df0b5" opacity=".35"/>`+dots(34,2.4,'#fff')+`<path d="M0 232q100-40 210-14t190-16v98H0z" fill="#e9f5f8"/>`+tree(92,246,1.15)+tree(170,234,.7)+`<g fill="#ffd166"><circle cx="78" cy="206" r="6"/><circle cx="110" cy="222" r="6"/><circle cx="96" cy="168" r="6"/></g><path d="M92 82l5 11 12 1-9 8 3 12-11-6-11 6 3-12-9-8 12-1z" fill="#ffd166"/><g transform="translate(292 132)" stroke="#fff" stroke-width="7" stroke-linecap="round">${[0,60,120,180,240,300].map(a=>`<path transform="rotate(${a})" d="M0 0V-62M0-40l-14-14M0-40l14-14" fill="none"/>`).join('')}</g><path d="M0 270q140-34 400-6v36H0z" fill="#fff"/>`,
easter:()=>sky(g,'#8fcdf0','#e8f6dc')+`<g fill="#fff"><ellipse cx="90" cy="62" rx="44" ry="15"/><ellipse cx="112" cy="50" rx="26" ry="17"/><ellipse cx="318" cy="84" rx="38" ry="12"/></g><path d="M0 206q130-54 230-16t170-20v130H0z" fill="#8dbb4a"/><path d="M0 250q160-40 400-8v58H0z" fill="#5f9430"/>`+daff(52,196)+daff(90,214)+daff(352,200)+egg(256,230,'#e26d8f','#fff')+egg(312,240,'#4f9fd0','#ffe27a')+`<g transform="translate(168 214)"><circle cy="-34" r="32" fill="#ffd94d"/><circle cx="-10" cy="-40" r="4" fill="#2b2118"/><circle cx="12" cy="-40" r="4" fill="#2b2118"/><path d="M-6-30h14l-7 9z" fill="#ef7f24"/><path d="M-42-14l13 12 14-14 15 14 14-14 14 14 14-12q4 52-42 52t-42-52z" fill="#fffaf0" stroke="#d8cbb0" stroke-width="2"/></g>`,
summer:()=>sky(g,'#2ea3d8','#bfeaf5')+`<g transform="translate(300 78)"><g stroke="#ffd94d" stroke-width="8" stroke-linecap="round">${[0,45,90,135,180,225,270,315].map(a=>`<path transform="rotate(${a})" d="M0-54v-16"/>`).join('')}</g><circle r="42" fill="#ffd94d"/></g><path d="M0 160h400v80H0z" fill="#1277a8"/><g fill="none" stroke="#8fdcf0" stroke-width="5" stroke-linecap="round"><path d="M20 184q15-14 30 0t30 0 30 0 30 0"/><path d="M230 200q15-14 30 0t30 0 30 0 30 0"/></g><path d="M196 154h-68q8 24 30 24h16q20 0 22-24z" fill="#fff"/><path d="M160 146V70l40 76z" fill="#e8543f"/><path d="M154 146V88l-28 58z" fill="#fff"/><path d="M0 244q120-34 240-14t160-12v82H0z" fill="#f3d592"/><path transform="translate(300 258)" d="M0-28l8 18 20 2-15 13 5 20-18-11-18 11 5-20-15-13 20-2z" fill="#f0743c"/><g transform="translate(96 262)"><path d="M0-26c22 0 34 20 34 40h-68c0-20 12-40 34-40z" fill="#e9a3a8"/><path d="M0-24v36M-14-18l-8 30M14-18l8 30" stroke="#b9666e" stroke-width="3"/></g>`
}[h]()}</svg>`};
const I={fib:'<path d="M6 26l8 9L27 14M31 16l12 16M43 16L31 32"/>',game:'<path d="M6 6h36v36H6zM18 6v36M30 6v36M6 18h36M6 30h36" opacity=".45"/><path d="M12 38l6-12M18 40l6-12M14 34l6 3M34 10q-10 4-4 10t-2 10"/>',say:'<path d="M6 8h36v24H24l-10 9v-9H6z"/><path d="M17 14l14 12M31 14L17 26"/>',colour:'<path d="M8 40l3-11L31 9l8 8-20 20zM27 13l8 8"/><path d="M26 41h16"/>',spot:'<circle cx="20" cy="20" r="13"/><path d="M30 30l12 12M20 13v9M20 27v.2"/>',fib:'<path d="M6 26l8 9L27 14M31 16l12 16M43 16L31 32"/>',game:'<path d="M6 6h36v36H6zM18 6v36M30 6v36M6 18h36M6 30h36" opacity=".45"/><path d="M12 38l6-12M18 40l6-12M14 34l6 3M34 10q-10 4-4 10t-2 10"/>',say:'<path d="M6 8h36v24H24l-10 9v-9H6z"/><path d="M17 14l14 12M31 14L17 26"/>',colour:'<path d="M8 40l3-11L31 9l8 8-20 20zM27 13l8 8"/><path d="M26 41h16"/>',spot:'<circle cx="20" cy="20" r="13"/><path d="M30 30l12 12M20 13v9M20 27v.2"/>',quiz:'<path d="M5 8h38v26H5zM24 34v8M15 43h18"/><path d="M19 17q1-5 6-4t4 6q-1 3-5 4v2M24 29v.2"/>',word:'<path d="M6 6h36v36H6zM18 6v36M30 6v36M6 18h36M6 30h36"/><path d="M10 10l28 28" stroke-width="8" opacity=".35"/>',cryptic:'<circle cx="16" cy="18" r="10"/><path d="M23 25l18 17M33 35l5-5M37 39l4-4"/>',cross:'<path d="M18 5h12v38H18zM5 17h38v12H5zM18 17h12M18 29h12"/>',task:'<path d="M18 6h12M20 6v13L8 38q-2 5 4 5h24q6 0 4-5L28 19V6M14 31h20"/>',board:'<path d="M5 7h38v34H5zM5 17h38M5 29h38M18 7v34M31 7v34"/>',code:'<rect x="8" y="21" width="32" height="22" rx="3"/><path d="M14 21v-6q0-10 10-10t10 10v6M24 29v7"/>',who:'<circle cx="24" cy="16" r="10"/><path d="M6 43q2-14 18-14t18 14z"/><path d="M21 14q1-4 4-3t2 4q-2 1-3 3"/>',bingo:'<rect x="6" y="6" width="36" height="36" rx="3"/><path d="M18 6v36M30 6v36M6 18h36M6 30h36"/><circle cx="24" cy="24" r="3" fill="currentColor"/>',read:'<path d="M24 12q-8-6-19-4v30q11-2 19 4 8-6 19-4V8q-11-2-19 4zM24 12v30"/>',design:'<path d="M8 40l3-11L33 7l8 8-22 22zM28 12l8 8M8 40l11-3"/>',answers:'<path d="M9 5h30v38H9zM16 15l3 3 5-6M16 28l3 3 5-6M29 17h4M29 30h4"/>'};
const icon=k=>`<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[k]}</svg>`;
const SI={biology:'<path d="M14 5c0 18 20 20 20 38M34 5c0 18-20 20-20 38M17 13h14M17 35h14M20 20h8M20 28h8"/>',chemistry:I.task,physics:'<ellipse cx="24" cy="24" rx="20" ry="8"/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(60 24 24)"/><ellipse cx="24" cy="24" rx="20" ry="8" transform="rotate(120 24 24)"/><circle cx="24" cy="24" r="2"/>',ag:'<path d="M24 44V14M24 14q-7-5 0-11 7 6 0 11M24 24q-11 0-12-11 11 0 12 11M24 24q11 0 12-11-11 0-12 11M24 35q-11 0-12-11 11 0 12 11M24 35q11 0 12-11-11 0-12 11"/>'};
const SC={biology:'#8f2f5f',chemistry:'#a3470f',physics:'#17406b',ag:'#2c5a1f'};
const $=i=>document.getElementById(i),app=$('app');
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const sup=s=>esc(s).replace(/\^\{([^}]+)\}/g,'<sup>$1</sup>').replace(/_\{([^}]+)\}/g,'<sub>$1</sub>');
let SETS=null;const cache={};
const getJSON=u=>fetch(u).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()});
const getSet=id=>cache[id]||(cache[id]=getJSON(`sets/${id}.json`).catch(e=>{delete cache[id];throw e}));
const who=(y,s)=>YEARS[y]+' '+(s?SUBJ[s][0]:y==='ty'?'general science':'science');

/* ---------- choosing ---------- */
function trail(y,s,h){
  const out=[];let now=false;
  const add=(val,name,back)=>{
    if(val)out.push(`<li><a href="#${back}">${val}<small>Change</small></a></li>`);
    else if(!now){now=true;out.push(`<li><span class="now" aria-current="step">Pick ${name}</span></li>`)}
    else out.push(`<li><span class="later">${name[0].toUpperCase()+name.slice(1)}</span></li>`)};
  add(YEARS[y],'year group','start');
  if(SENIOR.includes(y))add(s&&SUBJ[s][0],'subject',y);
  add(h&&HOL[h][0],'holiday',s?y+'-'+s:y);
  return `<ol class="trail" aria-label="Your choices">${out.join('')}</ol>`;
}
function start(){
  const card=k=>`<a class="pick" href="#${k}"><b>${k==='ty'?'TY':k}</b><span>${k==='ty'?'General science':k<'4'?'Junior science':'4 subjects'}</span></a>`;
  return `<header class="hh"><div class="tx"><h1 tabindex="-1">Holiday science</h1><p>Quizzes, puzzles and challenges for the last class before the break. All science, all themed.</p></div><div class="strip">${Object.keys(HOL).map(scene).join('')}</div></header>
  <h2 class="q">Which year group?</h2><div class="two"><section><h3>Junior Cycle</h3><p>Pick a year, then a holiday.</p><div class="yrs">${['1st','2nd','3rd'].map(card).join('')}</div></section><section><h3>Senior Cycle</h3><p>5th and 6th year pick a subject too.</p><div class="yrs">${['ty','5th','6th'].map(card).join('')}</div></section></div>`}
const subjects=y=>trail(y)+`<h1 class="q" tabindex="-1">Which subject?</h1><div class="four">${Object.keys(SUBJ).map(s=>`<a class="pick" href="#${y}-${s}"><svg viewBox="-20 -9 88 66" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="background:${SC[s]}" aria-hidden="true">${SI[s]}</svg><span class="txt"><b>${SUBJ[s][0]}</b><span>${SUBJ[s][1]}</span></span></a>`).join('')}</div>`;
const holidays=(y,s)=>{const k=s?y+'-'+s:y;return trail(y,s)+`<h1 class="q" tabindex="-1">Which holiday?</h1><div class="four">${Object.keys(HOL).map(h=>`<a class="pick" href="#${k}-${h}">${scene(h)}<span class="txt"><b>${HOL[h][0]}</b><span>${esc(SETS[k+'-'+h].title)}</span></span></a>`).join('')}</div>`};
const PLAY=['quiz-1','quiz-2','fact-or-fib'],has=(m,r)=>!r[4]||!!m.board;
const ppt=(id,slug,name)=>`<a class="btn" href="files/${id}-${slug}.pptx" download aria-label="Download ${name} as a PowerPoint">Download PowerPoint</a>`;
function results(y,s,h){
  const k=s?y+'-'+s:y,id=k+'-'+h,m=SETS[id],list=a=>`<ol>${a.map(x=>`<li>${sup(x)}</li>`).join('')}</ol>`;
  return trail(y,s,h)+`<section class="ban" style="background:${HOL[h][1]}"><div><p>${who(y,s)}, ${HOL[h][0]}</p><h1 tabindex="-1">${esc(m.title)}</h1><p>${m.board?'Three games for the big screen, and thirteen activities to print.':'Two quizzes for the whole class, and nine activities to print.'}</p></div>${scene(h)}</section>
  <div class="swh" role="group" aria-label="Switch holiday">${Object.keys(HOL).map(x=>`<a href="#${k}-${x}"${x===h?' aria-current="page"':''}>${HOL[x][0]}</a>`).join('')}</div>
  <div class="res">${RES.filter(r=>has(m,r)).map(([slug,ic,name,text])=>PLAY.includes(slug)?`<article class="r${slug==='fact-or-fib'?'':' big'}">${icon(ic)}<h2>${name}</h2><p>${sup(text(m))}</p>${slug==='quiz-1'?list(m.rounds):slug==='quiz-2'?list(m.quiz2.topics):''}<div class="go2"><a class="btn gold" href="#${id}/${slug}" aria-label="Play ${name}">Play here</a>${ppt(id,slug,name)}</div></article>`:`<a class="r" href="#${id}/${slug}">${icon(ic)}<h2>${name}</h2><p>${sup(text(m))}</p><span class="st">Open and print</span></a>`).join('')}</div>`}

/* ---------- one resource ---------- */
let stop=()=>{};
function frame(id,h,slug,D,inner,extra){
  const L=RES.filter(r=>has(SETS[id],r)),i=L.findIndex(r=>r[0]===slug),p=L[i-1],n=L[i+1],me=L[i];
  app.innerHTML=`<div class="bar"><a class="btn" href="#${id}"><span aria-hidden="true">←</span> All resources</a><div class="bt"><h1 tabindex="-1">${me[2]}</h1><p>${esc(D.who)}, ${HOL[h][0]}: ${esc(D.title)}</p></div><div class="acts">${extra}</div></div>${inner}
  <nav class="pn" aria-label="More from this set">${p?`<a class="btn" href="#${id}/${p[0]}"><span aria-hidden="true">←</span> ${p[2]}</a>`:'<span></span>'}${n?`<a class="btn" href="#${id}/${n[0]}">${n[2]} <span aria-hidden="true">→</span></a>`:''}</nav>`;
}
/* sheets: A4 pages, kept apart from the site's own styles in a shadow root so they print exactly as designed */
function sheet(id,h,slug,D){
  frame(id,h,slug,D,'<div class="scr" tabindex="0" role="region" aria-label="The printable pages"><div id="sheets"></div></div>','<button class="btn" type="button" id="big">Bigger</button><button class="btn gold" type="button" id="print">Print</button>');
  const host=$('sheets'),root=host.attachShadow({mode:'open'}),scr=host.parentNode;let big=false;
  host.style.setProperty('--t',THEME[h].t);
  root.innerHTML=`<link rel="stylesheet" href="sheet.css"><style>.pg{zoom:var(--z,1);background:#fff;margin:0 auto 18px;box-shadow:0 2px 14px rgba(20,30,25,.2)}@media print{.pg{zoom:1;margin:0;box-shadow:none}.pg:last-child{break-after:auto}}</style><div class="doc">${D.sheets[slug].replace(/@@(\d+)@@/g,(_,n)=>D.art[n])}</div>`;
  const fit=()=>{const w=scr.clientWidth-4,z=Math.min(1.15,w/794);host.style.setProperty('--z',big?Math.max(1,z*1.6):z);$('big').textContent=big?'Fit to screen':'Bigger'};
  $('big').onclick=()=>{big=!big;fit()};$('print').onclick=()=>window.print();
  addEventListener('resize',fit);fit();stop=()=>removeEventListener('resize',fit);
}
/* quizzes: a 16:9 stage on a computer or projector, a plain scrolling card on a phone */
const FS=()=>document.fullscreenElement||document.webkitFullscreenElement;
function player(id,h,slug,D,make){
  const T=THEME[h];
  frame(id,h,slug,D,`<div class="play" id="play" style="--d:${T.d};--t:${T.t};--a:${T.a};--g:${T.g}"><div class="stage" id="stage"></div><div class="ctl" id="ctl"></div></div>`,ppt(id,slug,RES.find(r=>r[0]===slug)[2])+'<button class="btn gold" type="button" id="full">Full screen</button>');
  const play=$('play'),stage=$('stage'),ctl=$('ctl'),svg=n=>`<svg viewBox="0 0 200 200" aria-hidden="true">${D.art[n]}</svg>`;
  const canFull=!!(play.requestFullscreen||play.webkitRequestFullscreen);
  /* a long answer shrinks a little rather than spilling out of its box */
  const fitText=()=>{const u=parseFloat(stage.style.getPropertyValue('--u')),wide=play.classList.contains('wide');
    stage.querySelectorAll('.answers li,.qx').forEach(e=>{e.style.removeProperty('--u');for(let k=.95;wide&&k>.65&&e.scrollHeight>e.clientHeight+1;k-=.05)e.style.setProperty('--u',u*k+'px')})};
  const size=()=>{const full=!!FS(),w=play.clientWidth,wide=w>=700;play.classList.toggle('wide',wide);
    if(wide){const hh=innerHeight-(full?ctl.offsetHeight+4:ctl.offsetHeight+Math.min(190,play.getBoundingClientRect().top+scrollY+8)),sw=Math.min(w,Math.max(560,hh*16/9));stage.style.width=sw+'px';stage.style.setProperty('--u',sw/100+'px')}else{stage.style.width='';stage.style.setProperty('--u','4px')}
    if(canFull)$('full').hidden=!wide;fitText()};
  const fsBtn=()=>{if(FS())(document.exitFullscreen||document.webkitExitFullscreen).call(document);else{const f=play.requestFullscreen||play.webkitRequestFullscreen;if(f){const p=f.call(play);if(p&&p.catch)p.catch(()=>{})}}};
  if(!canFull)$('full').hidden=true;
  $('full').onclick=()=>{fsBtn();const b=ctl.querySelector('button:not(:disabled)');if(b)b.focus()};
  const key=make({stage,ctl,svg,size,D,h,T});
  const onKey=e=>{if(e.ctrlKey||e.metaKey||e.altKey||/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName))return;
    if((e.key===' '||e.key==='Enter')&&e.target.closest('a,button'))return;
    if(key(e.key))e.preventDefault()};
  addEventListener('resize',size);addEventListener('keydown',onKey);document.addEventListener('fullscreenchange',size);document.addEventListener('webkitfullscreenchange',size);
  size();
  stop=()=>{removeEventListener('resize',size);removeEventListener('keydown',onKey);document.removeEventListener('fullscreenchange',size);document.removeEventListener('webkitfullscreenchange',size)};
}
const long=s=>{const n=s.replace(/<[^>]+>/g,'').length;return n>150?' l3':n>105?' l2':''};
const cover=(x,t,b)=>`<div class="sl cover"><div class="cx"><h2 class="${t.length>28?'l2':''}">${t}</h2><p>${b}</p></div><div class="cs">${scene(x.h)}</div></div>`;
const rules=(x,t,r)=>`<div class="sl list"><h2>${t}</h2><ul class="rules">${r.map((s,i)=>`<li><span class="ci">${x.svg(x.D.m[i])}</span><span>${s}</span></li>`).join('')}</ul></div>`;
const ask=(x,head,q,o={})=>`<div class="sl ques${o.ans?' ans':''}"><div class="qx"><p class="kick">${head}</p><h2 class="qt${long(o.ans?q.a:q.q)}">${o.ans?q.a:q.q}</h2>${o.ans&&q.why?`<p class="why">${q.why}</p>`:''}${!o.ans&&q.opts?`<ol class="opts">${q.opts.map((s,i)=>`<li><b>${'ABCD'[i]}</b><span>${s}</span></li>`).join('')}</ol>`:''}</div><div class="ci pic${o.ans&&!q.pale?' gold':''}">${x.svg(q.art)}</div></div>`;

function quiz1(x){
  const Q=x.D.quiz1,S=[];
  S.push(cover(x,Q.title,`${esc(x.D.who)}, ${HOL[x.h][0]}<br>Team quiz`));
  S.push(rules(x,'How it works',['Teams of three or four. One answer page, one pen, no phones.','Five rounds, six questions in each. One mark for every correct answer.','Swap pages with another team when the answers come up.','The tie-break decides it if two teams finish level.']));
  const round=(n,t,art)=>{S.push(`<div class="sl round" data-r="${n}"><div class="cx"><p>Round ${n}${n===5?': picture round':''}</p><h2>${t}</h2></div><div class="ci pic">${x.svg(art)}</div></div>`)};
  Q.rounds.forEach((r,i)=>{round(i+1,r.title,r.qs[0].art===x.D.m[i]?r.qs[1].art:x.D.m[i]);
    r.qs.forEach((q,j)=>S.push(ask(x,`Round ${i+1}, question ${j+1} of 6`,q)));
    S.push(`<div class="sl list"><h2>Round ${i+1} answers</h2><ol class="answers">${r.qs.map((q,j)=>`<li><i>${j+1}</i><span>${q.q}</span><b>${q.a}</b></li>`).join('')}</ol></div>`)});
  round(5,Q.picture.title,x.D.m[4]);
  [0,1].forEach(a=>S.push(`<div class="sl list"><h2>${a?'Picture round answers':Q.picture.ask}</h2><ol class="pics">${Q.picture.items.map((p,j)=>`<li><i>${j+1}</i>${x.svg(p.art)}${a?`<b>${p.a}</b>`:''}</li>`).join('')}</ol></div>`));
  S.push(ask(x,'Tie-break: closest answer wins',Q.tie),ask(x,'Tie-break answer',Q.tie,{ans:1}),cover(x,THEME[x.h].bye,'Add up the scores. Well played, everyone.'));
  const jumps=[[0,'Start']];S.forEach((s,i)=>{const m=/data-r="(\d)"/.exec(s);if(m)jumps.push([i,'Round '+m[1]])});jumps.push([S.length-3,'Tie-break']);
  return deck(x,S,jumps);
}
/* slides with back, next, a jump list and the keyboard */
function deck(x,S,jumps){
  let i=0;
  x.ctl.innerHTML=`<button class="btn" type="button" data-p><span aria-hidden="true">←</span> Back</button><label>Go to <select>${jumps.map(j=>`<option value="${j[0]}">${j[1]}</option>`).join('')}</select></label><span class="cnt" role="status"></span><button class="btn gold" type="button" data-n>Next <span aria-hidden="true">→</span></button>`;
  const pb=x.ctl.querySelector('[data-p]'),nb=x.ctl.querySelector('[data-n]'),sel=x.ctl.querySelector('select');
  const go=n=>{i=Math.max(0,Math.min(S.length-1,n));x.stage.innerHTML=S[i];pb.disabled=!i;nb.disabled=i===S.length-1;x.ctl.querySelector('.cnt').textContent=`${i+1} of ${S.length}`;sel.value=jumps.filter(j=>j[0]<=i).pop()[0];x.size()};
  pb.onclick=()=>go(i-1);nb.onclick=()=>go(i+1);sel.onchange=()=>{go(+sel.value);nb.focus()};go(0);
  return k=>{if(['ArrowRight','PageDown',' ','Enter'].includes(k))go(i+1);else if(['ArrowLeft','PageUp'].includes(k))go(i-1);else if(k==='Home')go(0);else if(k==='End')go(S.length-1);else return false;return true};
}
function fib(x){
  const F=x.D.fib,S=[cover(x,'Fact or fib?',`${esc(x.D.who)}, ${HOL[x.h][0]}<br>Stand up for fact, sit down for fib`),
    rules(x,'How to play',['Everyone starts standing. Read the sentence on the screen.','Fact? Stay standing. Fib? Sit down. Decide before the count of three.','If you are wrong, you are out. If you are right, stand up again for the next one.','Last one in wins. If everyone goes out together, you all come back in.'])];
  const jumps=[[0,'Start']];
  F.forEach((f,i)=>{const art=x.D.m[i%6];if(i%4===0)jumps.push([S.length,`${i+1} to ${i+4}`]);
    S.push(ask(x,`Fact or fib? ${i+1} of ${F.length}`,{q:f[0],art}),`<div class="sl round fof"><div class="cx"><p>${f[1]?'Stand up!':'Sit down!'}</p><h2>${f[1]?'Fact':'Fib'}</h2><p class="fw">${f[2]}</p></div><div class="ci pic">${x.svg(art)}</div></div>`)});
  S.push(cover(x,THEME[x.h].bye,'Well played, everyone.'));
  return deck(x,S,jumps);
}
const boards={}; /* used questions, kept while the page is open */
function quiz2(x){
  const Q=x.D.quiz2,used=boards[x.id=x.D.who+x.h]||(boards[x.id]=new Set());let at='rules',last='';
  const btn=(t,act,gold)=>`<button class="btn${gold?' gold':''}" type="button" data-go="${act}">${t}</button>`;
  const show=v=>{at=v;const [a,c,j]=v.split('.');let s,b;
    if(a==='rules'){s=cover(x,Q.title,`${esc(x.D.who)}, ${HOL[x.h][0]}<br>Pick a question from the board`);b=btn('How to play','how')+btn('Go to the board','board',1)}
    else if(a==='how'){s=rules(x,'How to play',['Teams take turns. Pick a topic and a number of points.','Click the points to open the question. Bigger numbers are harder.','Right answer: take the points. Wrong answer: any other team can steal them.','Click “Back to the board” after each answer. Used numbers turn grey.']);b=btn('Go to the board','board',1)}
    else if(a==='board'){s=`<div class="sl board">${Q.cats.map((k,ci)=>`<section><h3>${x.svg(k.art)}<span class="${k.name.length>15?'sm':''}">${k.name}</span></h3><div>${k.qs.map((_,qi)=>{const id=ci+'.'+qi;return `<button type="button" data-go="q.${id}" class="${used.has(id)?'used':''}" aria-label="${k.name}, ${(qi+1)*10} points${used.has(id)?', used':''}">${(qi+1)*10}</button>`}).join('')}</div></section>`).join('')}</div>`;b=btn('Clear the board','clear')+btn('Final question','final',1)}
    else if(a==='q'||a==='a'){const k=Q.cats[c],hd=`${k.name}, ${(+j+1)*10} points`,id=c+'.'+j;last=id;if(a==='a')used.add(id);s=ask(x,hd+(a==='a'?': answer':''),k.qs[j],{ans:a==='a'});b=a==='q'?btn('Back to the board','board')+btn('Show the answer','a.'+id,1):btn('See the question again','q.'+id)+btn('Back to the board','board',1)}
    else{s=ask(x,a==='final'?'Final question: bet up to all of your points':'Final answer',Q.final,{ans:a!=='final'});b=btn('Back to the board','board')+(a==='final'?btn('Show the answer','finala',1):'')}
    x.stage.innerHTML=s;x.ctl.innerHTML=b;x.size();
    const f=a==='board'&&last?x.stage.querySelector(`[data-go="q.${last}"]`):x.ctl.querySelector('.gold')||x.ctl.querySelector('button');if(f&&ready)f.focus({preventScroll:true})};
  let ready=false;
  const act=e=>{const b=e.target.closest('[data-go]');if(!b)return;const g=b.dataset.go;if(g==='clear'){used.clear();last='';show('board')}else show(g)};
  x.stage.onclick=act;x.ctl.onclick=act;show('rules');ready=true;
  return k=>{if(k!=='ArrowRight'&&k!=='PageDown'&&k!==' '&&k!=='ArrowLeft'&&k!=='PageUp')return false;
    if(k==='ArrowLeft'||k==='PageUp'){if(at!=='board'&&at!=='rules')show(at==='how'?'rules':at[0]==='a'?'q'+at.slice(1):at==='finala'?'final':'board');return true}
    if(at!=='board'){const g=x.ctl.querySelector('.gold');if(g)g.click()}return true};
}

/* ---------- addresses ---------- */
let turn=0;
async function route(first){
  const me=++turn;stop();stop=()=>{};
  if(FS()&&document.exitFullscreen)document.exitFullscreen().catch(()=>{});
  const [pick,slug]=location.hash.slice(1).split('/'),parts=pick.split('-');let y=parts.shift(),s,h;
  if(!YEARS[y])y='';
  else{if(SENIOR.includes(y)&&SUBJ[parts[0]])s=parts.shift();if(HOL[parts[0]]&&(s||!SENIOR.includes(y)))h=parts[0]}
  const id=[y,s,h].filter(Boolean).join('-'),R=h&&RES.find(r=>r[0]===slug);let D;
  try{SETS=SETS||await getJSON('sets/index.json');if(R){D=await getSet(id);if(!has(SETS[id],R)){location.hash=id;return}}}
  catch(e){if(me===turn){app.innerHTML='<div class="oops"><h1 tabindex="-1">That did not load</h1><p>Check your connection, then try again.</p><button class="btn gold" type="button">Try again</button></div>';app.querySelector('button').onclick=()=>route()}return}
  if(me!==turn)return;
  document.title=(R?R[2]+', '+D.title+' · ':h?SETS[id].title+' · ':'')+'Holiday science · FIOS Learning';
  if(R){if(slug==='fact-or-fib')player(id,h,slug,D,fib);else if(slug==='quiz-1')player(id,h,slug,D,quiz1);else if(slug==='quiz-2')player(id,h,slug,D,quiz2);else sheet(id,h,slug,D)}
  else app.innerHTML=!y?start():h?results(y,s,h):SENIOR.includes(y)&&!s?subjects(y):holidays(y,s);
  if(first!==true){scrollTo(0,0);const t=app.querySelector('h1');if(t)t.focus({preventScroll:true})}
}
addEventListener('hashchange',()=>{if(location.hash!=='#main')route()});route(true);
})();
