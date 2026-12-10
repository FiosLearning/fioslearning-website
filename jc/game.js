/* FIOS Learning · Junior Cycle Science: games, XP, levels, streaks and badges */
(function(){
var hnb=false,J=window.JCG={},D,H,KW=[],QS=[],S,GT=null,KEYH=null,SC="",app;
var STR=["Biological World","Chemical World","Physical World","Earth and Space"];
var SEMO={"Biological World":"🌱","Chemical World":"⚗️","Physical World":"⚡","Earth and Space":"🌍"};
var TITLES=["Lab Assistant","Curious Cadet","Bunsen Beginner","Experiment Explorer","Microscope Master","Reaction Ranger","Science Specialist","Lab Legend","Professor","Nobel Contender"];
var BOSS={"Biological World":["🦠","Captain Contagion"],"Chemical World":["🧪","Doctor Reaction"],"Physical World":["⚡","Baron Voltage"],"Earth and Space":["🌋","Lord Magma"]};
var GAMES=[
 ["memory","🃏","Memory Match","Flip cards and match each keyword with its meaning. Fewest moves wins.","#5B3E96"],
 ["speed","⚡","Speed Round","60 seconds. Answer as many as you can and build a streak for bonus points.","#B5441A"],
 ["hangman","🔤","Word Rescue","Guess the hidden science word one letter at a time before you run out of lives.","#0B6E6E"],
 ["match","🔗","Keyword Match","Pair each keyword with its meaning, against the clock.","#1D4E89"],
 ["ladder","🪜","Science Ladder","Climb 10 rungs. One wrong answer and you slide off. Use 50:50 and Skip wisely.","#9B1C31"],
 ["boss","👾","Boss Battle","Pick a world and defeat the boss. Right answers hurt it, wrong answers cost you a heart.","#7a2e8e"],
 ["wordle","🟩","Keyword Wordle","Guess the science keyword in 6 tries. Green is right, yellow is in the wrong place.","#1b6b3a"],
 ["unscramble","🔀","Unscramble","Unjumble the keyword using the clue.","#c0701a"]];
var BADGES=[
 ["first","🎯","First quiz","Finish a quiz",function(s){return s.qz>=1}],
 ["perfect","💯","Perfect score","Get 10 out of 10 in a quiz",function(s){return s.perf>=1}],
 ["streak3","🔥","On fire","Study 3 days in a row",function(s){return s.best>=3}],
 ["streak7","🌋","Unstoppable","Study 7 days in a row",function(s){return s.best>=7}],
 ["q100","🧠","Big brain","Answer 100 questions correctly",function(s){return s.qc>=100}],
 ["ch5","✅","Chapter champion","Finish 5 chapters",function(s){return Object.keys(s.cd).length>=5}],
 ["games8","🎮","Player one","Try all 8 games",function(s){return Object.keys(s.g).length>=8}],
 ["boss1","👾","Boss slayer","Beat a boss",function(s){return Object.keys(s.boss).length>=1}],
 ["boss4","🏆","World saver","Beat the boss in all 4 worlds",function(s){return Object.keys(s.boss).length>=4}],
 ["daily","📅","Daily dedication","Complete a Daily Challenge",function(s){return s.dn>=1}],
 ["lv5","⭐","Level 5","Reach level 5",function(s){return lvl(s.xp)>=5}],
 ["lv10","🌟","Level 10","Reach level 10",function(s){return lvl(s.xp)>=10}]];
function lvl(xp){return Math.floor(Math.sqrt(xp/50))+1}
function start(l){return 50*(l-1)*(l-1)}
function ttl(l){return TITLES[Math.min(TITLES.length-1,l-1)]}
function esc(s){return H.esc(s)}
function shuf(a){return H.shuf(a)}
function $(s){return document.querySelector(s)}
function today(d){d=d||new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")}
function save(){H.store("jc-p",S)}
function gstop(){if(GT){clearInterval(GT);GT=null}KEYH=null}

/* ---------- progress ---------- */
function touch(){
  var t=today();if(S.last===t)return;
  var y=new Date();y.setDate(y.getDate()-1);
  S.streak=(S.last===today(y))?S.streak+1:1;S.last=t;if(S.streak>S.best)S.best=S.streak;
}
function checkBadges(){
  BADGES.forEach(function(b){if(!S.b[b[0]]&&b[4](S)){S.b[b[0]]=1;H.toast("🏅 Badge: "+b[2]);boom()}});
}
function addXP(n,why){
  if(n<=0)return;touch();
  var o=lvl(S.xp);S.xp+=n;var l=lvl(S.xp);
  H.toast("+"+n+" XP"+(why?" · "+why:""));
  if(l>o){H.toast("🎉 Level "+l+": "+ttl(l));boom()}
  checkBadges();save();chip();
}
function chip(){
  var c=$("#chip");if(!c)return;var l=lvl(S.xp);
  c.textContent="⭐ Lv "+l+(S.streak&&S.last&&daysSince(S.last)<=1?" · 🔥"+S.streak:"");
}
function daysSince(d){var a=new Date(d+"T00:00:00"),b=new Date(today()+"T00:00:00");return Math.round((b-a)/864e5)}
J.q=function(strand,ok){var m=S.m[strand]||[0,0];m[1]++;if(ok){m[0]++;S.qc++}S.m[strand]=m;save()};
J.quizDone=function(score,total){S.qz++;var perfect=score===total&&total>=5;if(perfect)S.perf++;addXP(score*10+(perfect?30:0),perfect?"perfect score!":"quiz");};
J.chapterDone=function(n){if(!S.cd[n]){S.cd[n]=1;addXP(25,"chapter finished")}else{save()}};
J.flash=function(know,total){addXP(know*2+10,"flashcards")};
function boom(){
  var cv=document.createElement("canvas");cv.id="cf";cv.width=innerWidth;cv.height=innerHeight;document.body.appendChild(cv);
  var x=cv.getContext("2d"),P=[],cols=["#ffd166","#ff8a65","#4fc3c3","#8CC152","#ff8fa3","#7fb7ff"];
  for(var i=0;i<70;i++)P.push({x:innerWidth/2,y:innerHeight*.35,vx:(Math.random()-.5)*14,vy:-Math.random()*12-2,c:cols[i%6],s:5+Math.random()*6,r:Math.random()*6});
  var f=0;(function a(){x.clearRect(0,0,cv.width,cv.height);P.forEach(function(p){p.x+=p.vx;p.y+=p.vy;p.vy+=.45;p.r+=.2;x.save();x.translate(p.x,p.y);x.rotate(p.r);x.fillStyle=p.c;x.fillRect(-p.s/2,-p.s/2,p.s,p.s*.6);x.restore()});if(++f<95)requestAnimationFrame(a);else cv.remove()})();
}

/* ---------- pools ---------- */
function clean(n){return n.replace(/\s*\(.*?\)\s*/g,"").trim()}
function poolKW(){var p=KW.filter(function(k){return !SC||k.s===SC});return p.length>=10?p:KW}
function poolQ(){var p=QS.filter(function(k){return !SC||k.s===SC});return p.length>=20?p:QS}
function mask(txt,name){
  var base=clean(name).replace(/[.*+?^${}()|[\]\\]/g,"\\$&");
  return txt.replace(new RegExp("(^|[^A-Za-z])"+base+"(?:s|es)?(?![A-Za-z])","ig"),"$1_____");
}
function clue(k){var t=mask(k.hook,k.name);return t.length>=22?t:mask(k.def,k.name)+" ("+t.replace(/\.$/,"")+")"}
function seeded(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;var t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}

/* ---------- shared UI ---------- */
function crumb(t){return '<p class="crumb"><a href="#games">← All games</a> › <span>'+esc(t)+'</span></p>'}
function ban(emoji,title,desc,color){return '<div class="ban" style="--c:'+color+'"><span class="em">'+emoji+'</span><div><h2>'+esc(title)+'</h2><p style="margin:6px 0 0;opacity:.9">'+esc(desc)+'</p></div></div>'}
function scopeHTML(){
  var h='<div class="scope"><b>Topics:</b>';
  [""].concat(STR).forEach(function(s){h+='<button type="button" class="chp'+(SC===s?" on":"")+'" data-s="'+esc(s)+'">'+(s?SEMO[s]+" "+s:"All worlds")+'</button>'});
  return h+'</div>';
}
function intro(id,onStart,noScope){
  var g=GAMES.filter(function(x){return x[0]===id})[0],b=bestLine(id);
  app.innerHTML=crumb(g[2])+ban(g[1],g[2],g[3],g[4])+(noScope?"":scopeHTML())+'<div class="act" style="--c:'+g[4]+'"><button class="btn q" id="go" type="button">▶ Start</button></div>'+(b?'<p class="hint">Your best: '+b+'</p>':"");
  app.querySelectorAll(".chp").forEach(function(c){c.onclick=function(){SC=c.getAttribute("data-s");app.querySelectorAll(".chp").forEach(function(x){x.classList.toggle("on",x===c)})}});
  $("#go").onclick=function(){S.g[id]=S.g[id]==null?0:S.g[id];save();onStart()};
}
function bestLine(id){
  var v=S.gb[id];if(v==null)return"";
  return {memory:v+" moves",speed:v+" points",hangman:"streak of "+v,match:v+" seconds",ladder:"rung "+v+" of 10",boss:v+" boss"+(v===1?"":"es")+" beaten",wordle:"won in "+v+" tries",unscramble:v+" out of 8"}[id]||"";
}
function setBest(id,v,lowerBetter){var o=S.gb[id];if(o==null||(lowerBetter?v<o:v>o)){S.gb[id]=v;save();return true}return false}
function gend(color,emoji,title,lines,again){
  return '<div class="qcard" style="--c:'+color+';margin-top:14px;text-align:center"><div class="big">'+emoji+' '+esc(title)+'</div>'+lines+'<button class="qbtn" id="ag" type="button">'+again+'</button><a class="qbtn alt" style="display:inline-block;text-decoration:none" href="#games">All games</a></div>';
}
/* ask a question inside el; cb(ok) fires once after an answer */
function ask(el,q,color,cb,opts){
  opts=opts||{};
  var tf=q.o.length===2,order=tf?[0,1]:shuf([0,1,2,3].slice(0,q.o.length)),hidden=opts.hide||[];
  var h='<h3>'+esc(q.q)+'</h3><div class="ops">';
  order.forEach(function(k,pos){h+='<button type="button" class="opt" data-k="'+k+'"'+(hidden.indexOf(k)>=0?' style="visibility:hidden" disabled':"")+'><b>'+(tf?(pos?"✗":"✓"):"ABCD"[pos])+'</b><span>'+esc(q.o[k])+'</span></button>'});
  el.innerHTML=h+"</div>";var lock=false;
  el.querySelectorAll(".opt").forEach(function(b){b.onclick=function(){
    if(lock)return;lock=true;var k=+b.getAttribute("data-k"),ok=k===q.a;
    el.querySelectorAll(".opt").forEach(function(x){x.disabled=true;if(+x.getAttribute("data-k")===q.a)x.classList.add("ok")});
    if(!ok)b.classList.add("bad");
    if(q.s)J.q(q.s,ok);cb(ok,q);
  }});
  return {order:order};
}

/* ---------- menu ---------- */
function menu(){
  H.hero.style.display="none";H.setNav("games");document.title="Games · Junior Cycle Science";scrollTo(0,0);
  var t=today(),dd=S.daily===t;
  var h='<p class="crumb"><a href="#">All chapters</a> › <span>Games</span></p>'+ban("🎮","Science games","Learn without noticing. Every game uses real keywords and questions from the course. Earn XP, level up, keep your streak and collect badges.","#5B3E96");
  h+='<div class="grid" style="margin-top:18px"><a class="card" style="--c:#c0392b" href="#daily">'+(dd?'<span class="badge done">✓ Done today</span>':'<span class="badge">+40 XP bonus</span>')+'<span class="em">📅</span><span class="n">Every day</span><span class="t">Daily Challenge</span><span class="m">10 new questions each day. Same for everyone.</span></a>';
  GAMES.forEach(function(g){var b=bestLine(g[0]);h+='<a class="card" style="--c:'+g[4]+'" href="#game-'+g[0]+'">'+(b?'<span class="badge">Best: '+b+'</span>':"")+'<span class="em">'+g[1]+'</span><span class="t">'+g[2]+'</span><span class="m">'+g[3]+'</span></a>'});
  app.innerHTML=h+'</div><div class="act" style="--c:#5B3E96"><a class="btn q" href="#me">🏅 My level, streak and badges</a></div>';
}
function game(id){
  H.hero.style.display="none";H.setNav("games");scrollTo(0,0);
  var f={memory:gMemory,speed:gSpeed,hangman:gHang,match:gMatch,ladder:gLadder,boss:gBoss,wordle:gWordle,unscramble:gUnscr}[id];
  if(f){document.title=(GAMES.filter(function(x){return x[0]===id})[0]||[0,0,"Game"])[2]+" · Junior Cycle Science";f()}else menu();
}

/* 1. Memory */
function gMemory(){intro("memory",function(){
  var P=shuf(poolKW()).slice(0,8),C=[];
  P.forEach(function(k,i){C.push({i:i,x:k.name,t:1});C.push({i:i,x:k.hook,t:0})});
  C=shuf(C);var moves=0,found=0,open=[],lock=false,col="#5B3E96";
  var h=crumb("Memory Match")+'<div class="qwrap" style="--c:'+col+'"><div class="qtop"><span>Moves: <b id="mv">0</b></span><span>Pairs: <b id="pf">0</b> / 8</span></div><div class="mem">';
  C.forEach(function(c,n){h+='<button type="button" class="mc" data-n="'+n+'"><span class="b">❓</span><span class="a'+(c.t?" t":"")+'">'+esc(c.x)+'</span></button>'});
  app.innerHTML=h+'</div></div>';
  var bs=app.querySelectorAll(".mc");
  bs.forEach(function(b){b.onclick=function(){
    var n=+b.getAttribute("data-n");if(lock||b.classList.contains("done")||b.classList.contains("on"))return;
    b.classList.add("on");open.push(n);if(open.length<2)return;
    moves++;$("#mv").textContent=moves;var a=C[open[0]],c=C[open[1]];
    if(a.i===c.i){open.forEach(function(k){bs[k].classList.remove("on");bs[k].classList.add("done")});open=[];found++;$("#pf").textContent=found;if(found===8)fin()}
    else{lock=true;setTimeout(function(){open.forEach(function(k){bs[k].classList.remove("on")});open=[];lock=false},900)}
  }});
  function fin(){
    var xp=Math.max(10,60-(moves-8)*3),nb=setBest("memory",moves,true);addXP(xp,"memory match");
    app.insertAdjacentHTML("beforeend",gend(col,"🎉","All matched!",'<p>You finished in <b>'+moves+'</b> moves.'+(nb?" New best! 🌟":"")+'</p>',"Play again"));
    $("#ag").onclick=gMemory;
  }
})}

/* 2. Speed round */
function gSpeed(){intro("speed",function(){
  var qs=shuf(poolQ()),i=0,t=60,score=0,streak=0,right=0,col="#B5441A",over=false;
  app.innerHTML=crumb("Speed Round")+'<div class="qwrap" style="--c:'+col+'"><div class="qtop"><span>⏱ <b id="tm">60</b> s</span><span>Score: <b id="sc">0</b> · Streak: <b id="st">0</b></span></div><div class="pbar"><i id="tb" style="width:100%"></i></div><div class="qcard" id="qq"></div><div id="end"></div></div>';
  function next(){
    if(over)return;if(i>=qs.length){qs=shuf(poolQ());i=0}
    var q=qs[i++];
    ask($("#qq"),q,col,function(ok){
      if(over)return;
      if(ok){right++;score+=10+Math.min(streak,5)*2;streak++}else streak=0;
      $("#sc").textContent=score;$("#st").textContent=streak;setTimeout(next,650);
    });
  }
  GT=setInterval(function(){t--;$("#tm").textContent=t;$("#tb").style.width=(100*t/60)+"%";if(t<=0)fin()},1000);
  next();
  function fin(){
    over=true;gstop();var nb=setBest("speed",score);addXP(Math.round(score/4),"speed round");
    $("#qq").style.display="none";
    $("#end").innerHTML=gend(col,"⏰","Time's up!",'<p><b>'+score+'</b> points · '+right+' correct'+(nb?" · New best! 🌟":"")+'</p>',"Play again");
    $("#ag").onclick=gSpeed;
  }
})}

/* 3. Word Rescue */
function gHang(){intro("hangman",function(){
  var col="#0B6E6E",words=shuf(poolKW().filter(function(k){var c=clean(k.name);return /^[A-Za-z][A-Za-z \-]{3,17}$/.test(c)})),wi=0,streak=0,total=0;
  function round(){
    if(wi>=words.length){words=shuf(words);wi=0}
    var k=words[wi++],w=clean(k.name).toUpperCase(),lives=6,got={};
    var hint=clue(k);
    function draw(over,won){
      var shown=w.split("").map(function(c){return /[A-Z]/.test(c)?(got[c]||over?c:"&nbsp;"):c==="-"?"-":"&nbsp;&nbsp;"}).join("");
      var h=crumb("Word Rescue")+'<div class="qwrap" style="--c:'+col+'"><div class="qtop"><span>Streak: <b>'+streak+'</b></span><span>'+"❤️".repeat(lives)+"🖤".repeat(6-lives)+'</span></div><div class="qcard"><p class="hint" style="margin:0">Clue: '+esc(hint)+'</p><div class="word">'+w.split("").map(function(c){return c===" "?'<span style="border:0;width:14px"></span>':'<span'+(over&&!got[c]&&/[A-Z]/.test(c)?' style="color:#c0392b"':"")+'>'+(/[A-Z]/.test(c)?(got[c]||over?c:"&nbsp;"):c)+'</span>'}).join("")+'</div>';
      if(!over){h+='<div class="kb">'+"ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("").map(function(c){return '<button type="button" data-c="'+c+'"'+(got[c]!=null?" disabled":"")+' class="'+(got[c]===true?"ok":got[c]===false?"bad":"")+'">'+c+'</button>'}).join("")+'</div><p class="hint">You can also type on a keyboard.</p>'}
      else h+='<div class="fb '+(won?"ok":"bad")+'"><strong>'+(won?"✓ Rescued!":"✗ Out of lives")+'</strong>'+esc(k.name)+": "+esc(k.def)+'</div>'+(won?'<button class="qbtn" id="nx" type="button">Next word</button>':gend(col,"🔤","Game over",'<p>You rescued <b>'+total+'</b> word'+(total===1?"":"s")+' in a row'+(hnb?" · New best! 🌟":"")+'.</p>',"Play again"));
      app.innerHTML=h+'</div></div>';
      app.querySelectorAll(".kb button").forEach(function(b){b.onclick=function(){guess(b.getAttribute("data-c"))}});
      if(over){if(won){$("#nx").onclick=function(){streak++;round()};$("#nx").focus()}else{$("#ag").onclick=gHang}}
    }
    function guess(c){
      if(got[c]!=null)return;
      if(w.indexOf(c)>=0){got[c]=true}else{got[c]=false;lives--}
      var all=w.split("").every(function(ch){return !/[A-Z]/.test(ch)||got[ch]});
      if(all){total=streak+1;addXP(12,"word rescued");setBest("hangman",total);draw(true,true)}
      else if(lives<=0){hnb=setBest("hangman",total);if(total>0)addXP(total*2,"streak");draw(true,false);gstop()}
      else draw(false);
    }
    KEYH=function(e){var c=e.key.toUpperCase();if(/^[A-Z]$/.test(c)&&app.querySelector(".kb"))guess(c)};
    draw(false);
  }
  round();
})}

/* 4. Keyword Match */
function gMatch(){intro("match",function(){
  var col="#1D4E89",P=shuf(poolKW().filter(function(k){return k.hook.length<=60})).slice(0,6),L=shuf(P.map(function(k,i){return {i:i,x:k.name}})),R=shuf(P.map(function(k,i){return {i:i,x:k.hook}})),sel=null,found=0,secs=0;
  var h=crumb("Keyword Match")+'<div class="qwrap" style="--c:'+col+'"><div class="qtop"><span>⏱ <b id="tm">0</b> s</span><span>Pairs: <b id="pf">0</b> / 6</span></div><p class="hint" style="margin:0 0 8px">Tap a keyword, then tap its meaning.</p><div class="mcols"><div id="cl">';
  L.forEach(function(x){h+='<button type="button" class="mb" data-s="l" data-i="'+x.i+'">'+esc(x.x)+'</button>'});
  h+='</div><div id="cr">';R.forEach(function(x){h+='<button type="button" class="mb" data-s="r" data-i="'+x.i+'">'+esc(x.x)+'</button>'});
  app.innerHTML=h+'</div></div></div>';
  GT=setInterval(function(){secs++;$("#tm").textContent=secs},1000);
  app.querySelectorAll(".mb").forEach(function(b){b.onclick=function(){
    if(b.classList.contains("done"))return;
    var side=b.getAttribute("data-s");
    if(!sel||sel.getAttribute("data-s")===side){if(sel)sel.classList.remove("sel");sel=b;b.classList.add("sel");return}
    if(sel.getAttribute("data-i")===b.getAttribute("data-i")){sel.classList.remove("sel");sel.classList.add("done");b.classList.add("done");sel=null;found++;$("#pf").textContent=found;if(found===6)fin()}
    else{var s2=sel;sel=null;s2.classList.remove("sel");[s2,b].forEach(function(x){x.classList.add("wrong")});setTimeout(function(){[s2,b].forEach(function(x){x.classList.remove("wrong")})},400)}
  }});
  function fin(){
    gstop();var nb=setBest("match",secs,true);addXP(Math.max(15,Math.min(60,90-secs)),"keyword match");
    app.insertAdjacentHTML("beforeend",gend(col,"🎉","All paired!",'<p>Time: <b>'+secs+'</b> seconds'+(nb?" · New best! 🌟":"")+'</p>',"Play again"));$("#ag").onclick=gMatch;
  }
})}

/* 5. Ladder */
function gLadder(){intro("ladder",function(){
  var col="#9B1C31",qs=shuf(poolQ().filter(function(q){return q.o.length===4})),rung=0,f5=true,sk=true,qi=0;
  function show(){
    var q=qs[qi++],h=crumb("Science Ladder")+'<div class="qwrap" style="--c:'+col+'"><div class="qtop"><span>Rung '+(rung+1)+' of 10</span><span>'+(f5?'<button class="qbtn alt" id="f5" type="button" style="padding:6px 12px;margin:0">50:50</button> ':"")+(sk?'<button class="qbtn alt" id="sk" type="button" style="padding:6px 12px;margin:0">Skip</button>':"")+'</span></div><div class="rungs">';
    for(var i=0;i<10;i++)h+='<i class="'+(i<rung?"on":"")+'"></i>';
    app.innerHTML=h+'</div><div class="qcard" id="qq" style="margin-top:14px"></div><div id="fx"></div></div>';
    var info=ask($("#qq"),q,col,function(ok){
      if(ok){rung++;$("#fx").innerHTML='<div class="fb ok"><strong>✓ Correct</strong>Up you go!</div><button class="qbtn" id="nx" type="button">'+(rung>=10?"Reach the top!":"Next rung")+'</button>';$("#nx").focus();$("#nx").onclick=function(){rung>=10?fin(true):show()}}
      else{var c=q.o[q.a];$("#fx").innerHTML='<div class="fb bad"><strong>✗ You slid off</strong>The answer was: '+esc(c)+'</div><button class="qbtn" id="nx" type="button">See result</button>';$("#nx").onclick=function(){fin(false)}}
    });
    if(f5)$("#f5").onclick=function(){
      f5=false;var wrong=[0,1,2,3].filter(function(k){return k!==q.a});var hide=shuf(wrong).slice(0,2);
      this.remove();$("#qq").querySelectorAll(".opt").forEach(function(b){if(hide.indexOf(+b.getAttribute("data-k"))>=0){b.style.visibility="hidden";b.disabled=true}});
    };
    if(sk)$("#sk").onclick=function(){sk=false;show()};
  }
  function fin(won){
    var nb=setBest("ladder",rung);addXP(rung*6+(won?60:0),won?"ladder complete!":"ladder");
    app.innerHTML=crumb("Science Ladder")+gend(col,won?"🏔️":"🪜",won?"You reached the top!":"Rung "+rung+" of 10",'<p>'+(won?"All 10 rungs climbed. Brilliant!":"You climbed "+rung+" rung"+(rung===1?"":"s")+".")+(nb?" New best! 🌟":"")+'</p>',"Play again");
    $("#ag").onclick=gLadder;
  }
  show();
})}

/* 6. Boss battle */
function gBoss(){
  gstop();
  var g=GAMES[5],h=crumb("Boss Battle")+ban(g[1],g[2],g[3],g[4])+'<div class="grid" style="margin-top:16px">';
  STR.forEach(function(s){h+='<button type="button" class="card bossc" data-s="'+esc(s)+'" style="--c:'+({"Biological World":"#2e8b57","Chemical World":"#d9732b","Physical World":"#1d6fb0","Earth and Space":"#0b8a8a"})[s]+';font:inherit;text-align:left;cursor:pointer">'+(S.boss[s]?'<span class="badge done">✓ Beaten</span>':"")+'<span class="em">'+BOSS[s][0]+'</span><span class="n">'+s+'</span><span class="t">'+BOSS[s][1]+'</span><span class="m">10 hits to defeat. You have 3 hearts.</span></a>'.replace("</a>","</button>")});
  app.innerHTML=h+'</div>';
  app.querySelectorAll(".bossc").forEach(function(b){b.onclick=function(){fight(b.getAttribute("data-s"))}});
}
function fight(s){
  var col=({"Biological World":"#2e8b57","Chemical World":"#d9732b","Physical World":"#1d6fb0","Earth and Space":"#0b8a8a"})[s],B=BOSS[s],hp=100,hearts=3,streak=0,hits=0,pool=shuf(QS.filter(function(q){return q.s===s})),qi=0;
  function show(){
    if(qi>=pool.length){pool=shuf(pool);qi=0}var q=pool[qi++];
    app.innerHTML=crumb("Boss Battle")+'<div class="qwrap" style="--c:'+col+'"><div class="boss" style="--c:'+col+'"><span class="be" id="be">'+B[0]+'</span><div class="bi"><b>'+B[1]+'</b><div class="hpb"><i style="width:'+hp+'%"></i></div><small>HP '+hp+' / 100 · Your hearts: '+"❤️".repeat(hearts)+"🖤".repeat(3-hearts)+'</small></div></div><div class="qcard" id="qq"></div><div id="fx"></div></div>';
    ask($("#qq"),q,col,function(ok){
      var be=$("#be");
      if(ok){var d=streak>=2?20:10;hp=Math.max(0,hp-d);streak++;hits++;be.classList.add("hit");$("#fx").innerHTML='<div class="fb ok"><strong>✓ Direct hit! −'+d+' HP</strong>'+(streak>=3?"Streak bonus: double damage!":"")+'</div>'}
      else{hearts--;streak=0;be.classList.add("atk");$("#fx").innerHTML='<div class="fb bad"><strong>✗ The boss strikes!</strong>The answer was: '+esc(q.o[q.a])+'</div>'}
      $("#fx").insertAdjacentHTML("beforeend",'<button class="qbtn" id="nx" type="button">'+(hp<=0?"Finish it!":hearts<=0?"See result":"Next attack")+'</button>');
      $("#nx").focus();$("#nx").onclick=function(){hp<=0?end(true):hearts<=0?end(false):show()};
    });
  }
  function end(won){
    var xp=won?50+hearts*10:hits*3;
    if(won){S.boss[s]=1;setBest("boss",Object.keys(S.boss).length)}addXP(xp,won?"boss defeated!":"boss battle");
    app.innerHTML=crumb("Boss Battle")+gend(col,won?"🏆":"💀",won?B[1]+" is defeated!":B[1]+" wins this time",'<p>'+(won?"You finished with "+hearts+" heart"+(hearts===1?"":"s")+" left.":"You landed "+hits+" hit"+(hits===1?"":"s")+". Revise and come back stronger.")+'</p>',"Fight again");
    $("#ag").onclick=gBoss;if(won)boom();
  }
  show();
}

/* 7. Keyword Wordle */
function gWordle(){intro("wordle",function(){
  var col="#1b6b3a",all=KW.filter(function(k){return /^[A-Za-z]{5,7}$/.test(k.name)&&(!SC||k.s===SC)}),by={};
  all.forEach(function(k){(by[k.name.length]=by[k.name.length]||[]).push(k)});
  var Ls=Object.keys(by).filter(function(l){return by[l].length>=5});if(!Ls.length){all=KW.filter(function(k){return /^[A-Za-z]{5,7}$/.test(k.name)});by={};all.forEach(function(k){(by[k.name.length]=by[k.name.length]||[]).push(k)});Ls=Object.keys(by)}
  var L=+shuf(Ls)[0],k=shuf(by[L])[0],w=k.name.toUpperCase(),rows=[],cur="",done=false,keys={};
  var hint=clue(k);
  function score(g){
    var r=[],left={};w.split("").forEach(function(c){left[c]=(left[c]||0)+1});
    g.split("").forEach(function(c,i){if(c===w[i]){r[i]="g";left[c]--}});
    g.split("").forEach(function(c,i){if(!r[i]){if(left[c]>0){r[i]="y";left[c]--}else r[i]="x"}});
    return r;
  }
  function draw(){
    var h=crumb("Keyword Wordle")+'<div class="qwrap" style="--c:'+col+'"><div class="qcard"><p class="hint" style="margin:0 0 8px">Clue: '+esc(hint)+' ('+L+' letters)</p><div class="wg" style="--n:'+L+'">';
    for(var r=0;r<6;r++)for(var c=0;c<L;c++){
      var g=rows[r],ch=g?g[0][c]:(r===rows.length?cur[c]||"":""),cls=g?g[1][c]:(ch?"f":"");
      h+='<div class="wc '+cls+'">'+ch+'</div>';
    }
    h+='</div>';
    if(!done){
      h+='<div class="wk">'+["QWERTYUIOP","ASDFGHJKL","ZXCVBNM"].map(function(row,i){return '<div>'+(i===2?'<button type="button" class="wide" data-c="ENTER">Enter</button>':"")+row.split("").map(function(c){return '<button type="button" data-c="'+c+'" class="'+(keys[c]||"")+'">'+c+'</button>'}).join("")+(i===2?'<button type="button" class="wide" data-c="DEL">⌫</button>':"")+'</div>'}).join("")+'</div>';
    }else h+='<div class="fb '+(rows.length&&rows[rows.length-1][0]===w?"ok":"bad")+'"><strong>'+(rows[rows.length-1][0]===w?"✓ Got it!":"The word was "+w)+'</strong>'+esc(k.name)+": "+esc(k.def)+'</div>'+gend(col,"🟩","Keyword Wordle","","Play again");
    app.innerHTML=h+'</div></div>';
    app.querySelectorAll(".wk button").forEach(function(b){b.onclick=function(){press(b.getAttribute("data-c"))}});
    if(done)$("#ag").onclick=gWordle;
  }
  function press(c){
    if(done)return;
    if(c==="DEL"){cur=cur.slice(0,-1)}
    else if(c==="ENTER"){
      if(cur.length!==L)return;var r=score(cur);rows.push([cur,r]);
      cur.split("").forEach(function(ch,i){var o=keys[ch],n=r[i];if(o==="g")return;if(o==="y"&&n==="x")return;keys[ch]=n});
      if(cur===w){done=true;var t=rows.length;setBest("wordle",t,true);addXP(10+(7-t)*5,"wordle")}
      else if(rows.length>=6)done=true;
      cur="";
    }else if(cur.length<L)cur+=c;
    draw();
  }
  KEYH=function(e){if(e.key==="Enter")press("ENTER");else if(e.key==="Backspace")press("DEL");else if(/^[a-zA-Z]$/.test(e.key))press(e.key.toUpperCase())};
  draw();
})}

/* 8. Unscramble */
function gUnscr(){intro("unscramble",function(){
  var col="#c0701a",P=shuf(poolKW().filter(function(k){return /^[A-Za-z]{5,12}$/.test(k.name)})).slice(0,8),i=0,ok=0;
  function scr(w){var a=w.split(""),r;for(var t=0;t<20;t++){r=shuf(a).join("");if(r!==w)break}return r.toUpperCase()}
  function show(){
    if(i>=P.length){var nb=setBest("unscramble",ok);addXP(ok*5+10,"unscramble");app.innerHTML=crumb("Unscramble")+gend(col,"🔀","Finished!",'<p>You unscrambled <b>'+ok+'</b> out of 8'+(nb?" · New best! 🌟":"")+'.</p>',"Play again");$("#ag").onclick=gUnscr;return}
    var k=P[i],s=scr(k.name);
    app.innerHTML=crumb("Unscramble")+'<div class="qwrap" style="--c:'+col+'"><div class="qtop"><span>Word '+(i+1)+' of 8</span><span>Correct: '+ok+'</span></div><div class="pbar"><i style="width:'+(100*i/8)+'%"></i></div><div class="qcard"><div class="sortcard" id="sw">'+s.split("").join(" ")+'</div><p style="margin:0 0 10px">Clue: '+esc(clue(k))+'</p><div class="ni"><input id="an" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Your answer"><button class="qbtn" id="ck" type="button" style="margin:0">Check</button><button class="qbtn alt" id="sk" type="button" style="margin:0">Skip</button></div><div id="fx"></div></div></div>';
    var inp=$("#an");inp.focus();
    function check(){
      if(!inp.value.trim())return;var good=inp.value.trim().toLowerCase()===k.name.toLowerCase();
      if(good)ok++;reveal(good);
    }
    function reveal(good){
      $("#sw").className="sortcard "+(good?"good":"badc");$("#sw").textContent=k.name.toUpperCase().split("").join(" ");
      $("#fx").innerHTML='<div class="fb '+(good?"ok":"bad")+'"><strong>'+(good?"✓ Correct":"The word was "+esc(k.name))+'</strong>'+esc(k.def)+'</div><button class="qbtn" id="nx" type="button">'+(i<7?"Next word":"See result")+'</button>';
      inp.disabled=true;$("#ck").disabled=true;$("#sk").disabled=true;$("#nx").focus();$("#nx").onclick=function(){i++;show()};
    }
    $("#ck").onclick=check;$("#sk").onclick=function(){reveal(false)};
    inp.onkeydown=function(e){if(e.key==="Enter")check()};
  }
  show();
})}

/* ---------- daily challenge ---------- */
function daily(){
  H.hero.style.display="none";H.setNav("games");scrollTo(0,0);document.title="Daily Challenge · Junior Cycle Science";
  var t=today(),rnd=seeded(+t.replace(/-/g,"")),pool=QS.slice().sort(function(a,b){return (a.q<b.q)-(a.q>b.q)}),qs=[];
  var a=pool.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(rnd()*(i+1)),x=a[i];a[i]=a[j];a[j]=x}
  qs=a.slice(0,10);var i2=0,score=0,col="#c0392b",first=S.daily!==t;
  function show(){
    var q=qs[i2];
    app.innerHTML='<p class="crumb"><a href="#games">← All games</a> › <span>Daily Challenge</span></p><div class="qwrap" style="--c:'+col+'"><div class="qtop"><span>Question '+(i2+1)+' of 10</span><span>Score '+score+'</span></div><div class="pbar"><i style="width:'+(10*i2)+'%"></i></div><div class="qcard" id="qq"></div><div id="fx"></div></div>';
    ask($("#qq"),q,col,function(ok){
      if(ok)score++;
      $("#fx").innerHTML='<div class="fb '+(ok?"ok":"bad")+'"><strong>'+(ok?"Correct! ✅":"Not quite")+'</strong>'+(ok?"":"The answer is: <b>"+esc(q.o[q.a])+"</b>")+'</div><button class="qbtn" id="nx" type="button">'+(i2<9?"Next question →":"See my score")+'</button>';
      $("#nx").focus();$("#nx").onclick=function(){i2++;i2<10?show():end()};
    });
  }
  function end(){
    var bonus=first?40:0;if(first){S.daily=t;S.dscore=score;S.dn++}
    addXP(score*5+bonus,first?"daily challenge":"practice");
    app.innerHTML='<p class="crumb"><a href="#games">← All games</a> › <span>Daily Challenge</span></p>'+gend(col,"📅",score+" / 10",'<p>'+(first?"Daily bonus earned! Come back tomorrow for 10 new questions.":"You have already done today’s bonus. Well done for practising again!")+'</p>',"Try again");
    $("#ag").onclick=daily;
  }
  show();
}

/* ---------- profile ---------- */
function profile(){
  H.hero.style.display="none";H.setNav("");scrollTo(0,0);document.title="My progress · Junior Cycle Science";
  var l=lvl(S.xp),a=start(l),b=start(l+1),pct=Math.round(100*(S.xp-a)/(b-a)),acc=S.qt?Math.round(100*S.qc/S.qt):0,live=S.last&&daysSince(S.last)<=1?S.streak:0;
  var h='<p class="crumb"><a href="#">All chapters</a> › <span>My progress</span></p><div class="ban" style="--c:#5B3E96"><span class="em">'+["🧑‍🔬","🔬","🧪","🔭","🧬","⚗️","🧠","🏅","🎓","🏆"][Math.min(9,l-1)]+'</span><div><h2>Level '+l+': '+ttl(l)+'</h2><p style="margin:6px 0 0">'+S.xp+' XP · '+(b-S.xp)+' XP to level '+(l+1)+'</p></div></div><div class="prog"><div class="bar"><i style="width:'+pct+'%"></i></div></div>';
  h+='<div class="stats"><div><b>'+S.xp+'</b><span>Total XP</span></div><div><b>🔥 '+live+'</b><span>Day streak</span></div><div><b>'+S.best+'</b><span>Best streak</span></div><div><b>'+S.qc+'</b><span>Correct answers</span></div><div><b>'+acc+'%</b><span>Accuracy</span></div><div><b>'+Object.keys(S.cd).length+'</b><span>Chapters done</span></div></div>';
  h+='<div class="sec-t"><h2>Mastery by world</h2></div><div class="mast">';
  STR.forEach(function(s){var m=S.m[s]||[0,0],p=m[1]?Math.round(100*m[0]/m[1]):0;h+='<div class="mr"><span>'+SEMO[s]+' '+s+'</span><div class="bar"><i style="width:'+p+'%;background:'+({"Biological World":"#2e8b57","Chemical World":"#d9732b","Physical World":"#1d6fb0","Earth and Space":"#0b8a8a"})[s]+'"></i></div><b>'+(m[1]?p+"%":"–")+'</b></div>'});
  h+='</div><div class="sec-t"><h2>Badges</h2><span class="sec-s">'+Object.keys(S.b).length+' of '+BADGES.length+'</span></div><div class="bgs">';
  BADGES.forEach(function(x){var on=S.b[x[0]];h+='<div class="bg'+(on?" on":"")+'"><span>'+(on?x[1]:"🔒")+'</span><b>'+x[2]+'</b><small>'+x[3]+'</small></div>'});
  var th=H.store("jc-th")||"auto";
  h+='</div><div class="sec-t"><h2>How to earn XP</h2></div><div class="note">Quizzes: 10 XP per correct answer (+30 for a perfect score). Finishing a chapter: 25 XP. Flashcards, games and the Daily Challenge all give XP too. Study every day to grow your streak 🔥.</div>';
  h+='<div class="sec-t"><h2>Settings</h2></div><div class="qcard" style="--c:#5B3E96"><div class="set"><b>Colour mode</b><span>'+["auto","light","dark"].map(function(m){return '<button type="button" class="qbtn alt'+(th===m?" sel":"")+'" data-th="'+m+'" style="margin:0 4px 0 0;padding:8px 14px">'+m[0].toUpperCase()+m.slice(1)+'</button>'}).join("")+'</span></div><div class="set"><b>Reset my progress</b><button type="button" class="qbtn alt" id="rs" style="margin:0">Reset…</button></div><p class="hint">Your progress is saved on this device only.</p></div>';
  app.innerHTML=h;
  app.querySelectorAll("[data-th]").forEach(function(b){b.onclick=function(){H.store("jc-th",b.getAttribute("data-th"));applyTheme();profile()}});
  $("#rs").onclick=function(){
    if(this.getAttribute("data-s")!=="1"){this.setAttribute("data-s","1");this.textContent="Tap again to erase everything";this.classList.add("bad");return}
    S=fresh();save();H.store("jc-done",[]);for(var i=1;i<=39;i++)H.store("jc-best-"+i,null);chip();profile();
  };
}
function applyTheme(){var t=H.store("jc-th")||"auto",r=document.documentElement;if(t==="auto")r.removeAttribute("data-th");else r.setAttribute("data-th",t)}

/* ---------- home strip ---------- */
J.homeInject=function(){
  var l=lvl(S.xp),a=start(l),b=start(l+1),pct=Math.round(100*(S.xp-a)/(b-a)),t=today(),dd=S.daily===t,live=S.last&&daysSince(S.last)<=1?S.streak:0;
  var h='<div class="lvs"><a class="lvl" href="#me"><span class="lvn">Lv '+l+'</span><span class="lvi"><b>'+ttl(l)+'</b><span class="bar"><i style="width:'+pct+'%"></i></span><small>'+S.xp+' XP · 🔥 '+live+' day streak · '+Object.keys(S.b).length+' badges</small></span></a><a class="btn p" href="#daily">'+(dd?"✓ Daily done":"📅 Daily Challenge +40 XP")+'</a><a class="btn p" href="#games">🎮 Play games</a></div>';
  var qk=app.querySelector(".quick");if(qk)qk.insertAdjacentHTML("afterend",h);else app.insertAdjacentHTML("afterbegin",h);
};

/* ---------- init and routing ---------- */
function fresh(){return {xp:0,streak:0,best:0,last:"",qc:0,qt:0,qz:0,perf:0,dn:0,daily:"",dscore:0,m:{},b:{},cd:{},g:{},gb:{},boss:{}}}
J.init=function(d,h){
  D=d;H=h;app=h.app;
  S=Object.assign(fresh(),H.store("jc-p")||{});["m","b","cd","g","gb","boss"].forEach(function(k){S[k]=S[k]||{}});
  D.chapters.forEach(function(c){
    c.kw.forEach(function(k){KW.push({name:k[0],def:k[1],hook:k[2],s:c.s,n:c.n})});
    c.q.forEach(function(q){QS.push({q:q.q,o:q.o,a:q.a,s:c.s,n:c.n})});
  });
  applyTheme();chip();
  document.addEventListener("keydown",function(e){if(KEYH&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&document.activeElement.id!=="q"&&document.activeElement.tagName!=="INPUT")KEYH(e)});
};
J.route=function(h){
  gstop();var m;
  if(h==="#games"){menu();return true}
  if(m=/^#game-([a-z]+)$/.exec(h)){game(m[1]);return true}
  if(h==="#daily"){daily();return true}
  if(h==="#me"){profile();return true}
  return false;
};
})();
