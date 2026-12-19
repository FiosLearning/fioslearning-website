/* FIOS Learning · This Day in Science
   Shared renderer for the homepage banner and the calendar page.
   Data: this-day/days.json (one entry per day of the year, including 29 February).
   No external services: the entry is picked from the visitor's own date. */
(function(){
var CAT={
  physics:["Physics","#1d4e89"],chemistry:["Chemistry","#b5441a"],biology:["Biology","#2e8b57"],
  space:["Space","#3b2f8f"],medicine:["Medicine","#9b1c31"],agri:["Agricultural science","#6b7f1f"],
  environment:["Earth & environment","#0b6e6e"],tech:["Technology & engineering","#8a5a00"]
};
var SUBJ={jc:["JC Science","jc/"],physics:["LC Physics","physics/"],ag:["LC Ag Science","ag/"]};
var MONTHS=["January","February","March","April","May","June","July","August","September","October","November","December"];
var DIM=[31,29,31,30,31,30,31,31,30,31,30,31];
function pad(n){return n<10?"0"+n:""+n}
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
function keyOf(dt){return pad(dt.getMonth()+1)+"-"+pad(dt.getDate())}
function label(key){var m=+key.slice(0,2),d=+key.slice(3);return d+" "+MONTHS[m-1]}
function allKeys(){var a=[];for(var m=1;m<=12;m++)for(var d=1;d<=DIM[m-1];d++)a.push(pad(m)+"-"+pad(d));return a}
var KEYS=allKeys();
function step(key,n){var i=KEYS.indexOf(key);return KEYS[(i+n+KEYS.length)%KEYS.length]}
/* original FIOS illustrations, one per category (no photos, nothing external) */
function art(c){
  var g='<rect width="320" height="220" fill="#173a24"/><circle cx="270" cy="40" r="70" fill="#1f4d2e"/><g fill="#ffd166" opacity=".7"><circle cx="30" cy="30" r="1.6"/><circle cx="90" cy="18" r="1.2"/><circle cx="300" cy="190" r="1.4"/><circle cx="20" cy="180" r="1.2"/></g>';
  var A={
   space:'<circle cx="160" cy="112" r="52" fill="#e9c46a"/><path d="M108 100c20 8 84 8 104 0" stroke="#c99a2e" stroke-width="7" fill="none" opacity=".6"/><ellipse cx="160" cy="112" rx="96" ry="22" fill="none" stroke="#fdf3d7" stroke-width="5" transform="rotate(-14 160 112)"/><circle cx="62" cy="60" r="9" fill="#fdf3d7"/><g fill="#fdf3d7"><circle cx="250" cy="70" r="3"/><circle cx="270" cy="150" r="2.4"/><circle cx="48" cy="150" r="2.4"/><circle cx="120" cy="40" r="2"/></g>',
   physics:'<path d="M20 150c25-60 45-60 70 0s45 60 70 0 45-60 70 0 45 60 70 0" fill="none" stroke="#4fc3c3" stroke-width="6" stroke-linecap="round"/><g fill="none" stroke="#fdf3d7" stroke-width="4"><ellipse cx="160" cy="80" rx="62" ry="22"/><ellipse cx="160" cy="80" rx="62" ry="22" transform="rotate(60 160 80)"/><ellipse cx="160" cy="80" rx="62" ry="22" transform="rotate(-60 160 80)"/></g><circle cx="160" cy="80" r="11" fill="#ffd166"/>',
   chemistry:'<path d="M135 30h50M145 30v55l-48 92c-5 10 2 18 12 18h102c10 0 17-8 12-18l-48-92V30" fill="none" stroke="#fdf3d7" stroke-width="7" stroke-linejoin="round"/><path d="M118 140h84l22 42c3 6-1 10-7 10H103c-6 0-10-4-7-10z" fill="#ffd166"/><g fill="#fdf3d7"><circle cx="150" cy="160" r="6"/><circle cx="175" cy="172" r="4"/><circle cx="168" cy="118" r="5"/><circle cx="182" cy="96" r="3.5"/></g>',
   biology:'<g fill="none" stroke-width="6" stroke-linecap="round"><path d="M110 20c0 45 100 45 100 90s-100 45-100 90" stroke="#9ccc65"/><path d="M210 20c0 45-100 45-100 90s100 45 100 90" stroke="#fdf3d7"/></g><g stroke="#ffd166" stroke-width="4" stroke-linecap="round"><path d="M128 44h64M150 66h20M128 132h64M150 154h20M128 176h64"/></g>',
   medicine:'<path d="M20 120h70l16-40 24 80 22-60 14 20h134" fill="none" stroke="#ffd166" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/><g transform="translate(212 46) rotate(35)"><rect x="0" y="0" width="22" height="80" rx="4" fill="#fdf3d7"/><rect x="0" y="40" width="22" height="40" rx="4" fill="#e07a5f"/><path d="M11 80v26" stroke="#fdf3d7" stroke-width="3"/><rect x="-6" y="-8" width="34" height="8" rx="3" fill="#fdf3d7"/></g>',
   agri:'<path d="M0 170c60-30 120-30 180-8s100 20 140 6v52H0z" fill="#6b8f2a"/><path d="M0 190c70-20 150-20 320 4v26H0z" fill="#4f7d1f"/><g stroke="#ffd166" stroke-width="4" stroke-linecap="round" fill="#ffd166"><path d="M90 170V70"/><ellipse cx="80" cy="90" rx="7" ry="13" transform="rotate(-25 80 90)"/><ellipse cx="100" cy="90" rx="7" ry="13" transform="rotate(25 100 90)"/><ellipse cx="80" cy="115" rx="7" ry="13" transform="rotate(-25 80 115)"/><ellipse cx="100" cy="115" rx="7" ry="13" transform="rotate(25 100 115)"/><ellipse cx="90" cy="66" rx="6" ry="12"/></g><circle cx="240" cy="70" r="26" fill="#ffd166"/>',
   environment:'<circle cx="160" cy="110" r="74" fill="#2a6f97"/><path d="M110 60c20 6 30 20 22 34s-30 10-34 30 18 30 10 46M190 48c-12 18 6 30 24 30s22 24 10 40-30 12-28 34" fill="none" stroke="#9ccc65" stroke-width="16" stroke-linecap="round"/><circle cx="160" cy="110" r="74" fill="none" stroke="#fdf3d7" stroke-width="5"/>',
   tech:'<g transform="translate(110 110)"><circle r="44" fill="none" stroke="#fdf3d7" stroke-width="14" stroke-dasharray="18 12"/><circle r="22" fill="#173a24" stroke="#fdf3d7" stroke-width="6"/></g><path d="M222 54a34 34 0 0 1 20 62v18h-40v-18a34 34 0 0 1 20-62z" fill="#ffd166"/><path d="M204 144h36M208 156h28" stroke="#fdf3d7" stroke-width="6" stroke-linecap="round"/>'
  };
  return '<svg viewBox="0 0 320 220" role="img" aria-label="'+esc((CAT[c]||["Science"])[0])+' illustration" preserveAspectRatio="xMidYMid slice">'+g+(A[c]||A.physics)+'</svg>';
}
function card(e,key,opts){
  opts=opts||{};var root=opts.root||"";var cat=CAT[e.c]||["Science","#173a24"];
  var today=opts.today?'<span class="td-today">Today</span>':'';
  var h='<article class="td-card" style="--tc:'+cat[1]+'">';
  h+='<div class="td-art">'+(e.img?'<img src="'+esc(e.img)+'" alt="'+esc(e.imgAlt||"")+'" loading="lazy">':art(e.c))+'<span class="td-year" aria-label="Year">'+esc(e.y)+'</span></div>';
  h+='<div class="td-body"><div class="td-kick"><span class="td-brand">This Day in Science</span><span class="td-date">'+esc(opts.dateText||label(key))+'</span>'+today+'</div>';
  h+='<div class="td-tags"><span class="td-tag" style="background:'+cat[1]+'">'+esc(cat[0])+'</span>'+(e.ie?'<span class="td-tag td-ie">Irish science</span>':'')+'<span class="td-kind">'+esc(e.k||"")+' '+esc(e.y)+'</span></div>';
  h+='<h3 class="td-h">'+esc(e.h)+'</h3><p class="td-s">'+esc(e.s)+'</p>';
  if(e.n)h+='<p class="td-n"><b>About the date:</b> '+esc(e.n)+'</p>';
  h+='<div class="td-f"><b>Did you know?</b> '+esc(e.f)+'</div>';
  if(e.co&&e.co.length){h+='<div class="td-co"><span>On your course:</span>'+e.co.map(function(x){var s=SUBJ[x[0]];return s?'<a href="'+root+s[1]+'#ch'+pad(x[1])+'">'+esc(s[0])+' · Ch '+x[1]+' '+esc(x[2])+'</a>':''}).join("")+'</div>'}
  h+='<div class="td-foot"><a class="td-more" href="'+esc(e.u)+'" target="_blank" rel="noopener noreferrer">Read more <span aria-hidden="true">↗</span><span class="td-sr"> (opens in a new tab)</span></a><span class="td-src">Source: '+esc(e.src)+'</span></div>';
  if(opts.nav)h+=opts.nav;
  return h+'</div></article>';
}
var CSS='.td-card{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);background:#fbf8ef;color:#14263f;border-radius:22px;overflow:hidden;border:1px solid #e3dfd2;box-shadow:0 18px 44px rgba(0,0,0,.28);text-align:left}'+
'.td-art{position:relative;background:#173a24;min-height:240px}.td-art svg,.td-art img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}'+
'.td-year{position:absolute;left:18px;bottom:14px;font-family:Sora,system-ui,sans-serif;font-weight:800;font-size:clamp(2.4rem,6vw,3.6rem);line-height:1;color:#ffd166;text-shadow:0 3px 14px rgba(0,0,0,.45)}'+
'.td-body{padding:22px 24px 20px;display:flex;flex-direction:column;gap:10px}'+
'.td-kick{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;border-bottom:2px solid #173a24;padding-bottom:8px}'+
'.td-brand{font-family:Sora,system-ui,sans-serif;font-weight:800;letter-spacing:.14em;font-size:.82rem;color:#173a24;text-transform:uppercase}'+
'.td-date{font-weight:700;color:#8a5a00}.td-today{background:#ffd166;color:#14263f;font-weight:800;font-size:.75rem;padding:2px 9px;border-radius:999px;text-transform:uppercase;letter-spacing:.06em}'+
'.td-tags{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.td-tag{color:#fff;font-size:.78rem;font-weight:800;padding:3px 10px;border-radius:999px}.td-ie{background:#0f7a4b}.td-kind{font-size:.85rem;color:#586a80;font-weight:700}'+
'.td-h{font-family:Sora,system-ui,sans-serif;font-size:clamp(1.25rem,2.4vw,1.6rem);line-height:1.25;margin:2px 0 0;color:#14263f}'+
'.td-s{margin:0;font-size:1.02rem;line-height:1.6;color:#22344d}'+
'.td-n{margin:0;font-size:.9rem;color:#586a80;border-left:3px solid #e3dfd2;padding-left:10px}'+
'.td-f{background:#fff4d1;border-left:5px solid #ffd166;border-radius:10px;padding:10px 12px;font-size:.97rem;color:#14263f}.td-f b{color:#8a5a00}'+
'.td-co{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:.85rem}.td-co span{font-weight:700;color:#586a80}.td-co a{color:#173a24;background:#eef3e6;border:1px solid #d6e2c4;border-radius:999px;padding:4px 10px;text-decoration:none;font-weight:700}.td-co a:hover{background:#e0ebd0}'+
'.td-foot{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin-top:2px}'+
'.td-more{display:inline-flex;align-items:center;gap:6px;background:#173a24;color:#fff;font-weight:800;text-decoration:none;padding:11px 18px;border-radius:12px;min-height:44px}.td-more:hover{background:#1f4d2e}.td-more:focus-visible{outline:3px solid #ffd166;outline-offset:2px}'+
'.td-src{font-size:.82rem;color:#586a80}.td-sr{position:absolute;left:-9999px}'+
'.td-nav{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px;padding-top:10px;border-top:1px solid #e3dfd2}.td-nav a,.td-nav button{font:inherit;font-size:.92rem;font-weight:700;color:#173a24;background:#fff;border:1px solid #d9d4c4;border-radius:10px;padding:8px 12px;min-height:40px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}.td-nav a.td-all{margin-left:auto;background:#ffd166;border-color:#ffd166;color:#14263f}'+
'@media(max-width:760px){.td-card{grid-template-columns:minmax(0,1fr)}.td-art{min-height:170px}.td-body{padding:18px 16px}.td-nav a.td-all{margin-left:0}}';
function mini(e,key,opts){
  var root=opts.root||"",cat=CAT[e.c]||["Science","#173a24"],url=root+"this-day/#"+key;
  var h='<article class="tdm" style="--tc:'+cat[1]+'">';
  h+='<div class="tdm-top"><span class="tdm-brand">This Day in Science</span><span class="tdm-date">'+esc(opts.dateText)+'</span></div>';
  h+='<div class="tdm-row"><div class="tdm-art" aria-hidden="true">'+art(e.c)+'</div><div class="tdm-hd"><div class="tdm-meta"><span class="tdm-tag" style="background:'+cat[1]+'">'+esc(cat[0])+'</span>'+(e.ie?'<span class="tdm-tag tdm-ie">Irish</span>':'')+'<span class="tdm-y">'+esc(e.k||"")+' '+esc(e.y)+'</span></div><h2 class="tdm-h"><a href="'+url+'">'+esc(e.h)+'</a></h2></div></div>';
  h+='<p class="tdm-s">'+esc(e.s)+'</p>';
  h+='<div class="tdm-foot"><a class="tdm-go" href="'+url+'">Read the story<span aria-hidden="true" style="margin-left:6px">→</span></a><span class="tdm-nav"><button type="button" data-s="-1" aria-label="Previous day">‹</button>'+(opts.isToday?'':'<button type="button" data-s="0" class="tdm-today">Today</button>')+'<button type="button" data-s="1" aria-label="Next day">›</button></span></div>';
  return h+'</article>';
}
var MCSS='.tdm{background:rgba(10,22,40,.55);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border:1px solid rgba(255,255,255,.16);border-radius:20px;padding:14px 16px 12px;color:#f3f6fb;box-shadow:0 14px 36px rgba(0,0,0,.3)}'+
'.tdm-top{display:flex;justify-content:space-between;align-items:baseline;gap:8px;border-bottom:1px solid rgba(255,255,255,.18);padding-bottom:7px;margin-bottom:10px}'+
'.tdm-brand{font-family:Sora,system-ui,sans-serif;font-weight:800;letter-spacing:.12em;font-size:.78rem;text-transform:uppercase;color:#ffd166}.tdm-date{font-weight:700;font-size:.88rem;color:#dfe7f1}'+
'.tdm-row{display:flex;gap:12px;align-items:flex-start}.tdm-art{flex:none;width:64px;height:64px;border-radius:14px;overflow:hidden;background:#173a24}.tdm-art svg{width:100%;height:100%;display:block}'+
'.tdm-meta{display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin-bottom:4px}.tdm-tag{color:#fff;font-size:.78rem;font-weight:800;padding:2px 8px;border-radius:999px}.tdm-ie{background:#0f7a4b}.tdm-y{font-size:.85rem;font-weight:700;color:#c9d4e2}'+
'.tdm-h{font-family:Sora,system-ui,sans-serif;font-size:1.05rem;line-height:1.3;margin:0}.tdm-h a{color:#fff;text-decoration:none}.tdm-h a:hover{text-decoration:underline}'+
'.tdm-s{margin:10px 0 0;font-size:.95rem;line-height:1.5;color:#dfe7f1;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}'+
'.tdm-foot{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:10px}.tdm-go{color:#ffd166;font-weight:800;text-decoration:none;min-height:40px;display:inline-flex;align-items:center}.tdm-go:hover{text-decoration:underline}'+
'.tdm-nav{display:flex;gap:6px}.tdm-nav button{font:inherit;font-weight:800;min-width:40px;min-height:40px;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);color:#fff;cursor:pointer;padding:0 10px}.tdm-nav button:hover{background:rgba(255,255,255,.18)}'+
'.tdm a:focus-visible,.tdm button:focus-visible{outline:3px solid #ffd166;outline-offset:2px}';
function injectCSS(){if(document.getElementById("td-css"))return;var s=document.createElement("style");s.id="td-css";s.textContent=CSS+MCSS;document.head.appendChild(s)}
/* entries are stored one month per file (data/01.json ... data/12.json) so the homepage only downloads the month it needs */
var CACHE={},DATA={};
function loadMonth(base,mk){if(!CACHE[mk])CACHE[mk]=fetch(base+"data/"+mk+".json").then(function(r){if(!r.ok)throw new Error("month "+mk);return r.json()}).then(function(j){(j.entries||[]).forEach(function(e){DATA[e.d]=e});return DATA}).catch(function(err){delete CACHE[mk];throw err});return CACHE[mk]}
function loadKeys(base,keys){var ms={};keys.forEach(function(k){ms[k.slice(0,2)]=1});return Promise.all(Object.keys(ms).map(function(m){return loadMonth(base,m).catch(function(){return DATA})})).then(function(){return DATA})}
function loadAll(base){var a=[];for(var m=1;m<=12;m++)a.push(pad(m));return Promise.all(a.map(function(m){return loadMonth(base,m).catch(function(){return DATA})})).then(function(){return DATA})}
function nearest(M,key){if(M[key])return key;for(var i=1;i<KEYS.length;i++){var k=step(key,-i);if(M[k])return k}return null}
window.TDIS={CAT:CAT,MONTHS:MONTHS,DIM:DIM,KEYS:KEYS,pad:pad,esc:esc,keyOf:keyOf,label:label,step:step,card:card,art:art,injectCSS:injectCSS,loadMonth:loadMonth,loadKeys:loadKeys,loadAll:loadAll,nearest:nearest};
/* homepage banner: <section id="tdis" data-root=""> */
function home(){
  var box=document.getElementById("tdis");if(!box)return;
  injectCSS();
  var root=box.getAttribute("data-root")||"",now=new Date(),todayKey=keyOf(now),cur=todayKey,M=null;
  function show(){
    var k=nearest(M,cur);if(!k){box.hidden=true;return}
    var isToday=cur===todayKey&&k===cur,dt=isToday?now.toLocaleDateString("en-IE",{weekday:"long",day:"numeric",month:"long"}):label(k);
    var nav='<nav class="td-nav" aria-label="Other days"><button type="button" data-s="-1">‹ Previous day</button><button type="button" data-s="1">Next day ›</button>'+(isToday?'':'<button type="button" data-s="0">Back to today</button>')+'<a class="td-all" href="'+root+'this-day/#'+cur+'">Calendar and archive</a></nav>';
    if(box.getAttribute("data-mode")==="compact"){box.innerHTML=mini(M[k],k,{root:root,isToday:isToday,dateText:isToday?now.toLocaleDateString("en-IE",{weekday:"short",day:"numeric",month:"short"}):label(k)})}
    else box.innerHTML=card(M[k],k,{root:root,today:isToday,dateText:dt,nav:nav});
    box.querySelectorAll(".td-nav button,.tdm-nav button").forEach(function(b){b.onclick=function(){var s=+b.getAttribute("data-s");cur=s?step(cur,s):todayKey;show()}});
  }
  var base=root+"this-day/";
  function need(k){return loadKeys(base,[k,step(k,-1),step(k,1)])}
  need(cur).then(function(m){M=m;if(!nearest(M,cur)){box.hidden=true;return}box.hidden=false;show()});
  box.addEventListener("click",function(ev){var b=ev.target.closest&&ev.target.closest(".td-nav button,.tdm-nav button");if(b)need(cur).then(show)});
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",home);else home();
})();
