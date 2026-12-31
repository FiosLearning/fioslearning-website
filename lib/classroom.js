/* FIOS Learning: classroom tools for teachers, a countdown timer and a random name picker.
   Loaded by site.js only when a teacher opens one, from Teacher tools, the projector bar or the teacher page.
   window.FIOSClass.timer() and window.FIOSClass.picker() open them.
   Names stay in the browser: they are kept only if the teacher ticks "Remember these names" (fios-names in localStorage). */
(function(){
if(window.FIOSClass)return;
var NK="fios-names",SK="fios-timer-sound",CK="fios-classes";
function get(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}}
function put(k,v){try{if(v==null)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(v));return true}catch(e){return false}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var st=document.createElement("style");
st.textContent=
".ct{border:0;padding:0;margin:auto;color:#fff;background:#0B1A2B;width:100vw;height:100vh;height:100dvh;max-width:none;max-height:none;font:18px/1.4 'Source Sans 3',system-ui,sans-serif}"+
".ct *{box-sizing:border-box}.ct::backdrop{background:rgba(0,0,0,.6)}"+
".ct-in{min-height:100%;display:flex;flex-direction:column;align-items:center;gap:18px;padding:16px}"+
".ct-top{align-self:stretch;display:flex;align-items:center;gap:8px}.ct-top h2{margin:0 auto 0 0;color:#fff;font:800 1.25rem Sora,system-ui,sans-serif}"+
".ct button{font:inherit;font-weight:700;min-height:48px;padding:0 18px;border-radius:12px;border:1px solid rgba(255,255,255,.4);background:rgba(255,255,255,.08);color:#fff;cursor:pointer}"+
".ct button:hover{background:rgba(255,255,255,.18)}.ct .pri{background:#FFD166;border-color:#FFD166;color:#0B1A2B}.ct .pri:hover{background:#ffdc8c}"+
".ct :focus-visible{outline:3px solid #fff;outline-offset:3px}.ct button[disabled]{opacity:.45;cursor:default}"+
".ct-row{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:10px}"+
".ct-mid{flex:1;align-self:stretch;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;min-width:0}"+
".ct-dig{font:800 min(30vw,46vh)/1 Sora,system-ui,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:-.02em;white-space:nowrap}"+
".ct-dig.long{font-size:min(20vw,46vh)}"+
".ct-bar{width:min(900px,100%);height:14px;border-radius:9px;background:rgba(255,255,255,.16);overflow:hidden}.ct-bar i{display:block;height:100%;width:100%;background:#8CC152}"+
".ct-msg{position:absolute;left:-9999px;margin:0}"+
".ct.end{background:#8a1f1f}.ct.end .ct-dig{font-size:min(15vw,34vh)}"+
".ct label.n{display:inline-flex;align-items:center;gap:8px;font-weight:700}.ct input[type=number]{font:inherit;font-weight:700;width:5em;min-height:48px;padding:0 10px;border-radius:12px;border:1px solid #fff;background:#fff;color:#14263f}"+
".ct label.c{display:inline-flex;align-items:center;gap:10px;min-height:44px;cursor:pointer}.ct input[type=checkbox]{width:22px;height:22px;flex:none}"+
".ct.mini{position:fixed;inset:auto 14px 14px auto;width:auto;height:auto;border-radius:16px;box-shadow:0 10px 34px rgba(0,0,0,.45);z-index:95;margin:0}"+
".ct.mini .ct-in{min-height:0;padding:12px 14px;gap:8px}.ct.mini .ct-top,.ct.mini .ct-set,.ct.mini .ct-bar{display:none}"+
".ct.mini .ct-mid{gap:8px}.ct.mini .ct-dig{font-size:3.4rem}.ct.mini.end .ct-dig{font-size:1.9rem}.ct.mini .ct-row{gap:6px;flex-wrap:nowrap}.ct.mini button{min-height:44px;padding:0 12px;font-size:1rem}"+
".ct:not(.mini) .ct-big{display:none}.ct.mini .ct-fullonly{display:none}"+
".ct-name{font:800 min(13vw,30vh)/1.1 Sora,system-ui,sans-serif;text-align:center;overflow-wrap:anywhere;max-width:100%}.ct-name.long{font-size:min(8vw,20vh)}.ct-name.idle{font-size:min(6vw,3rem);opacity:.75}"+
".ct-names{width:min(560px,100%);display:flex;flex-direction:column;gap:10px}.ct-names[hidden]{display:none}.ct-names>label{font-weight:700}"+
".ct-names textarea,.ct-names select{font:inherit;width:100%;padding:12px;border-radius:12px;border:1px solid #fff;background:#fff;color:#14263f}.ct-names textarea{min-height:min(300px,38vh)}.ct-names select{min-height:48px}"+
".ct-names p,.ct-small{margin:0;font-size:1rem;color:#cfdbe6}"+
"@media print{.ct{display:none!important}}";
document.head.appendChild(st);

/* the tools sit beside <body>, not in it, so Projector mode's larger page zoom does not push them off the screen */
function dlg(label,html){var d=document.createElement("dialog");d.className="ct";d.setAttribute("aria-label",label);d.innerHTML=html;document.documentElement.appendChild(d);return d}
function full(d){if(d.open)d.close();d.classList.remove("mini");if(d.showModal)d.showModal();else d.setAttribute("open","")}

/* ---------- countdown timer ---------- */
var T=null;
function makeTimer(){
  var total=300,left=300,end=0,run=false,tick=0,done=false,ac=null,lock=null;
  var d=dlg("Countdown timer",'<div class="ct-in"><div class="ct-top"><h2>Countdown timer</h2><button type="button" data-a="mini">Shrink to corner</button><button type="button" data-a="close">Close</button></div>'+
    '<div class="ct-mid"><div class="ct-dig" role="timer" aria-live="off"></div><div class="ct-bar" aria-hidden="true"><i></i></div><p class="ct-msg" aria-live="assertive"></p>'+
    '<div class="ct-row"><button type="button" class="pri" data-a="go"></button><button type="button" data-a="plus" class="ct-fullonly">+1 minute</button><button type="button" data-a="reset" class="ct-fullonly">Reset</button><button type="button" class="ct-big" data-a="full">Bigger</button><button type="button" class="ct-big" data-a="close" aria-label="Close the timer">✕</button></div></div>'+
    '<div class="ct-set ct-row">'+[1,2,5,10,15,20].map(function(m){return '<button type="button" data-m="'+m+'">'+m+' min</button>'}).join("")+
    '<label class="n">Minutes <input type="number" min="0" max="180" step="1" inputmode="numeric" data-i="m"></label><label class="n">Seconds <input type="number" min="0" max="59" step="1" inputmode="numeric" data-i="s"></label><button type="button" data-a="set">Set</button>'+
    '<label class="c"><input type="checkbox" data-i="snd"> Sound at the end</label></div></div>');
  var $=function(q){return d.querySelector(q)},dig=$(".ct-dig"),bar=$(".ct-bar i"),msg=$(".ct-msg"),go=$("[data-a=go]"),snd=$("[data-i=snd]");
  snd.checked=get(SK,true)!==false;snd.onchange=function(){put(SK,snd.checked)};
  function fmt(s){var h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=("0"+s%60).slice(-2);return h?h+":"+("0"+m).slice(-2)+":"+x:m+":"+x}
  function draw(){var s=Math.ceil(left);dig.textContent=done?"Time’s up":fmt(s);dig.classList.toggle("long",s>=3600&&!done);
    bar.style.width=(total?Math.max(0,Math.min(1,left/total))*100:0)+"%";d.classList.toggle("end",done);
    go.textContent=run?"Pause":done?"Again":left<total?"Carry on":"Start";go.disabled=!total}
  function awake(on){try{if(on&&navigator.wakeLock&&!lock)navigator.wakeLock.request("screen").then(function(l){if(run)lock=l;else l.release()},function(){});else if(!on&&lock){lock.release();lock=null}}catch(e){}}
  function audio(){try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state==="suspended")ac.resume()}catch(e){ac=null}}
  function beep(){if(!snd.checked||!ac)return;[0,.35,.7].forEach(function(t){var o=ac.createOscillator(),g=ac.createGain(),a=ac.currentTime+t;o.frequency.value=880;o.connect(g);g.connect(ac.destination);
    g.gain.setValueAtTime(.0001,a);g.gain.exponentialRampToValueAtTime(.4,a+.02);g.gain.exponentialRampToValueAtTime(.0001,a+.28);o.start(a);o.stop(a+.3)})}
  function stop(){run=false;clearInterval(tick);awake(false)}
  function step(){left=Math.max(0,(end-Date.now())/1000);if(left<=0){stop();done=true;msg.textContent="Time’s up";beep()}draw()}
  function start(){audio();if(done||left<=0){left=total;done=false}if(!total)return;msg.textContent="";end=Date.now()+left*1000;run=true;clearInterval(tick);tick=setInterval(step,200);awake(true);draw()}
  function set(s){stop();done=false;msg.textContent="";total=left=Math.max(0,Math.min(s,10859));$("[data-i=m]").value=Math.floor(total/60);$("[data-i=s]").value=total%60;draw()}
  function num(k){var v=parseInt($("[data-i="+k+"]").value,10);return v>0?v:0}
  function mini(){d.close();d.classList.add("mini");if(d.show)d.show();else d.setAttribute("open","")}
  d.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var a=b.dataset.a;
    if(b.dataset.m)return set(+b.dataset.m*60);
    if(a==="go"){if(run){step();stop();draw()}else start()}
    else if(a==="plus"){if(done){total=left=60;done=false;msg.textContent="";start()}else{if(run)end+=60000;left+=60;total=Math.max(total,Math.ceil(left));draw()}}
    else if(a==="reset")set(total);
    else if(a==="set")set(Math.min(num("m"),180)*60+Math.min(num("s"),59));
    else if(a==="mini")mini();
    else if(a==="full")full(d);
    else if(a==="close"){stop();d.close();set(total)}});
  d.addEventListener("keydown",function(e){if(e.key==="Enter"&&e.target.type==="number"){e.preventDefault();$("[data-a=set]").click();go.focus()}});
  d.addEventListener("cancel",function(e){if(run){e.preventDefault();mini()}}); /* Esc keeps a running timer in the corner */
  document.addEventListener("visibilitychange",function(){if(!document.hidden&&run){lock=null;awake(true)}});
  set(300);
  return {open:function(){full(d);go.focus()}};
}

/* ---------- random name picker ---------- */
function rnd(n){ /* an even pick from 0 to n-1 */
  if(!(window.crypto&&crypto.getRandomValues))return Math.floor(Math.random()*n);
  var a=new Uint32Array(1),lim=Math.floor(4294967296/n)*n;do{crypto.getRandomValues(a)}while(a[0]>=lim);return a[0]%n}
function makePicker(){
  var names=[],pool=[],cur=-1,key="",spin=0;
  var d=dlg("Random name picker",'<div class="ct-in"><div class="ct-top"><h2>Random name picker</h2><button type="button" data-a="edit" hidden>Change names</button><button type="button" data-a="close">Close</button></div>'+
    '<div class="ct-mid"><div class="ct-names"><label class="k" for="ct-k" hidden>Class</label><select id="ct-k" hidden></select><label for="ct-t">Names, one on each line</label><textarea id="ct-t" spellcheck="false" autocomplete="off" placeholder="Aoife&#10;Conor&#10;Zuzanna"></textarea>'+
    '<p>First names or initials are enough. Names never leave this device.</p><label class="c"><input type="checkbox" data-i="keep"> Remember these names on this device</label><p>Leave this off on a computer that other people use.</p>'+
    '<div class="ct-row" style="justify-content:flex-start"><button type="button" class="pri" data-a="use">Use these names</button></div></div>'+
    '<div class="ct-play" hidden style="display:contents"><div class="ct-name idle"></div><p class="ct-small" data-l></p>'+
    '<div class="ct-row"><button type="button" class="pri" data-a="pick">Pick a name</button><button type="button" data-a="back">Put back</button><button type="button" data-a="again">Start over</button></div>'+
    '<label class="c"><input type="checkbox" data-i="once" checked> Pick everyone once before repeating</label></div><div class="ct-sr" aria-live="assertive" style="position:absolute;left:-9999px"></div></div></div>');
  var $=function(q){return d.querySelector(q)},box=$(".ct-names"),play=$(".ct-play"),sel=$("#ct-k"),ta=$("#ct-t"),keep=$("[data-i=keep]"),once=$("[data-i=once]"),out=$(".ct-name");
  function reset(){pool=names.map(function(_,i){return i});cur=-1}
  function show(t,idle){out.textContent=t;out.classList.toggle("idle",!!idle);out.classList.toggle("long",!idle&&t.length>9)}
  function info(){$("[data-l]").textContent=once.checked?(pool.length?pool.length+" of "+names.length+" still to be picked":"Everyone has been picked. The next pick starts again."):names.length+" names in the list";
    $("[data-a=back]").disabled=cur<0||!once.checked||pool.indexOf(cur)>=0}
  function mode(ed){box.hidden=!ed;play.style.display=ed?"none":"contents";play.hidden=ed;$("[data-a=edit]").hidden=ed}
  function load(){var s=get(NK,{})[key];ta.value=s?s.join("\n"):"";keep.checked=!!s}
  function classes(){var c=get(CK,[]);sel.innerHTML='<option value="">No class: a general list</option>'+c.map(function(x){return '<option value="'+esc(x.id)+'">'+esc(x.name)+'</option>'}).join("");
    var has=c.length>0;sel.hidden=!has;$("label.k").hidden=!has;if(!c.some(function(x){return x.id===key}))key="";sel.value=key}
  sel.onchange=function(){key=sel.value;load()};
  function store(){var all=get(NK,{});if(keep.checked&&names.length)all[key]=names;else delete all[key];put(NK,Object.keys(all).length?all:null)}
  keep.onchange=function(){if(!keep.checked){var all=get(NK,{});delete all[key];put(NK,Object.keys(all).length?all:null)}}; /* unticking forgets them straight away */
  function pick(){if(spin)return;if(once.checked&&!pool.length)reset();
    var from=once.checked?pool:names.map(function(_,i){return i}).filter(function(i){return names.length<2||i!==cur});
    var c=from[rnd(from.length)],n=0;
    function land(){spin=0;cur=c;if(once.checked)pool=pool.filter(function(i){return i!==c});show(names[c]);info();$(".ct-sr").textContent="";$(".ct-sr").textContent=names[c]}
    if(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches||names.length<3)return land();
    spin=setInterval(function(){if(++n>11){clearInterval(spin);land()}else show(names[rnd(names.length)])},75)}
  function halt(){clearInterval(spin);spin=0}
  d.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var a=b.dataset.a;
    if(a==="use"){names=ta.value.split(/\n/).map(function(x){return x.replace(/\s+/g," ").trim().slice(0,40)}).filter(Boolean);
      if(!names.length){ta.focus();return}store();reset();show("Ready",true);mode(false);info();$("[data-a=pick]").focus()}
    else if(a==="pick")pick();
    else if(a==="back"){if(cur>=0&&!spin){pool.push(cur);cur=-1;show("Ready",true);info()}}
    else if(a==="again"){halt();reset();show("Ready",true);info()}
    else if(a==="edit"){halt();mode(true);ta.focus()}
    else if(a==="close")d.close()});
  once.onchange=function(){if(!spin){reset();show("Ready",true);info()}};
  return {open:function(){classes();if(!names.length){mode(true);load()}full(d);(names.length?$("[data-a=pick]"):ta).focus()}};
}
var P=null;
window.FIOSClass={timer:function(){(T=T||makeTimer()).open()},picker:function(){(P=P||makePicker()).open()}};
})();
