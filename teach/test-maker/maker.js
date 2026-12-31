/* Test and homework maker (teachers).
   Builds a printable class test or homework sheet, with separate answers, from the question files the subject pages
   already use, so a correction in one of those files shows up here too:
     Leaving Cert: <subject>/quiz.json, defs.json, practice.json and the chapter list in manifest.json
     Junior Cycle: jc/data.json and parents/jc.json
   Nothing is sent anywhere. The last sheet is kept on this device only (fios-maker in localStorage).
   A link can open it at a subject and chapter: teach/test-maker/#test-physics-5 or #homework-jc-3 */
(function(){
"use strict";
var UP="../../",KEY="fios-maker";
var COURSES={
  jc:{t:"Junior Cycle Science",v:"--jc"},
  physics:{t:"Leaving Cert Physics",v:"--ph"},
  chemistry:{t:"Leaving Cert Chemistry",v:"--ch"},
  biology:{t:"Leaving Cert Biology",v:"--bi"},
  ag:{t:"Leaving Cert Ag Science",v:"--ag"}};
/* m: marks for each question (null: each question has its own marks) */
var TYPES=[
  {k:"tf",t:"True or false",s:"Circle True or False for each statement.",m:1},
  {k:"mc",t:"Multiple choice",s:"Circle the letter of the correct answer.",m:2},
  {k:"de",t:"Key terms",s:"Explain each term.",m:2},
  {k:"sh",t:"Short questions",s:"Answer each question.",m:null},
  {k:"ca",t:"Calculations",s:"Show your work and give the unit.",m:3},
  {k:"lo",t:"Long questions",s:"Answer all parts of each question.",m:null}];
var START={
  test:{jc:{tf:5,mc:10,de:4,sh:3},lc:{mc:8,de:3,sh:4,ca:2,lo:1}},
  homework:{jc:{mc:4,de:3,sh:2},lc:{de:2,sh:3,ca:1}}};
function $(i){return document.getElementById(i)}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
/* text from the data files, with V_A and 10^6 shown as subscripts and superscripts */
function tx(s){return esc(s).replace(/(^|[^A-Za-z_])([A-Za-z])_([A-Za-z]{1,3})(?![A-Za-z_])/g,"$1$2<sub>$3</sub>").replace(/\^(\d+)/g,"<sup>$1</sup>")}
function hash(s){var h=5381;for(var i=0;i<s.length;i++)h=((h*33)^s.charCodeAt(i))>>>0;return h.toString(36)}
function norm(s){return String(s).toLowerCase().replace(/\s*\([^)]*\)/g,"").replace(/[^a-z0-9α-ω]+/g," ").trim()}
function each(l,f){Array.prototype.forEach.call(l,f)}

/* ---------- questions ---------- */
var FIG=/\b(The|Use the) (pie chart|diagram|graph|figure|drawing|photo\w*|picture)s?\b[^.]{0,60}\b(shows?|below)\b/;
var TAB=/\b(results|table|data)\b[^.]{0,40}\b(below|shows)\b/i;
var JOINED=/\b[BSGQ]\d{1,2}\s{2,}\S/; /* two questions run together in the source file */
var HL=/\bHL\b|Higher Level/;
/* a question is left out if it needs a picture that is only on the original worksheet */
function usable(t){return !FIG.test(t)&&!(TAB.test(t)&&t.indexOf("§")<0)&&!JOINED.test(t)}
function lines(a){return a.filter(function(l){return !/\b(BRONZE|SILVER|GOLD) LEVEL\b/.test(l)})}
/* the key terms named in a matching table or word bank, so the same test does not also ask for their meanings */
function terms(q){var t=[];q.forEach(function(l){
  if(l.charAt(0)==="§"){var x=l.slice(1).split(" | ");if(x.length===2&&!x[1].trim())t.push(norm(x[0]))}
  else if(/^Word bank:/.test(l))l.slice(10).split(/\s{3,}/).forEach(function(w){if(w.trim())t.push(norm(w))})});return t}
function item(o){o.id=o.k+hash(o.c+"|"+JSON.stringify(o.q)+(o.parts?JSON.stringify(o.parts):""));return o}
/* options in a fixed mixed order for each question, unless they are numbers or refer to each other */
function mix(o,a,seed){
  if(o.some(function(x){return /\b(above|both|neither|none of|all of)\b/i.test(x)})||o.every(function(x){return /^[\s−-]*[\d.]/.test(x)}))return {o:o,a:a};
  var ix=o.map(function(x,i){return i}).sort(function(x,y){var p=hash(seed+o[x]),q=hash(seed+o[y]);return p<q?-1:p>q?1:0});
  return {o:ix.map(function(i){return o[i]}),a:ix.indexOf(a)}}
function mcq(c,q,o,a,e,hl){
  var asked=/(?:meaning of|meant by) (.+?)\?$/.exec(q),m=mix(o,a,q);
  return item({k:"mc",c:c,q:[q],o:m.o,a:m.a,e:e||"",hl:!!hl||HL.test(q),dup:[norm(asked?asked[1]:o[a])]})}
function buildJC(d,par){
  var B=[],P={};par.forEach(function(p){P[p.n]=p.qs});
  d.chapters.forEach(function(c){
    c.q.forEach(function(q){
      if(q.o.length===2&&/^True or false:/i.test(q.q)){var tm=/^True or false: “(.+?)” means/i.exec(q.q);B.push(item({k:"tf",c:c.n,q:[q.q.replace(/^True or false:\s*/i,"")],a:q.a===0,dup:tm?[norm(tm[1])]:null}))}
      else B.push(mcq(c.n,q.q,q.o,q.a))});
    c.kw.forEach(function(w){B.push(item({k:"de",c:c.n,q:[w[0]],a:[w[1]],dup:[norm(w[0])]}))});
    c.cf.forEach(function(x){var p=x[0].split(" vs ");
      B.push(item({k:"sh",c:c.n,m:4,q:["Explain the difference between: "+p[0].charAt(0).toLowerCase()+p[0].slice(1)+" and "+p[1]+"."],a:[x[1]]}))});
    (P[c.n]||[]).forEach(function(x){B.push(item({k:"sh",c:c.n,m:2,q:[x.q],a:[x.a]}))});
  });
  return {ch:d.chapters.map(function(c){return {n:c.n,t:c.t}}),items:B}}
function buildLC(man,quiz,defs,prac){
  var B=[];
  quiz.forEach(function(q){B.push(mcq(q.c,q.q,q.o,q.a,q.e,q.hl))});
  defs.forEach(function(d){var t=d.t.replace(/\s*\((HL|extra)\)/,"");B.push(item({k:"de",c:d.c,q:[t],a:[d.d],hl:!!d.hl||HL.test(d.t),dup:[norm(t)]}))});
  prac.num.forEach(function(n){var w=n.w.slice(),last=w[w.length-1]||"";
    B.push(item({k:"ca",c:n.c,q:[n.q],a:norm(last)===norm(n.a)?w:w.concat("Answer: "+n.a),hl:!!n.hl||HL.test(n.q+n.t),dup:["ca"+n.c+n.t]}))});
  prac.docs.forEach(function(d){d.items.forEach(function(i){
    if(i.t!=="w")return; /* multiple choice in these files repeats quiz.json */
    var q=lines(i.q),all=q.concat(i.parts.map(function(p){return p.q})).join("\n");
    if(!usable(all))return;
    var hl=!!i.hl||HL.test(i.id+" "+all);
    q=q.map(function(l){return l.replace(/^HL:\s*/,"").replace(/^Higher Level\.\s*/,"").replace(/\s*\((HL|Higher Level)\)/,"")});
    B.push(item({k:i.parts.length||i.marks>10?"lo":"sh",c:d.c,m:i.marks,q:q,a:i.a,parts:i.parts.length?i.parts:null,hl:hl,dup:terms(q)}))})});
  return {ch:man.chapters.map(function(c){return {n:c.n,t:c.title}}),items:B}}
var CACHE={};
function get(u){return fetch(UP+u).then(function(r){if(!r.ok)throw new Error(u+" "+r.status);return r.json()})}
function load(c){
  if(!CACHE[c]){
    CACHE[c]=(c==="jc"?Promise.all([get("jc/data.json"),get("parents/jc.json")]).then(function(r){return buildJC(r[0],r[1])}):
      Promise.all(["manifest","quiz","defs","practice"].map(function(f){return get(c+"/"+f+".json")})).then(function(r){return buildLC(r[0],r[1],r[2],r[3])}))
    .then(function(b){var seen={};b.items=b.items.filter(function(i){if(seen[i.id])return false;return seen[i.id]=true});b.by=seen={};b.items.forEach(function(i){seen[i.id]=i});return b});
    CACHE[c].catch(function(){delete CACHE[c]});
  }
  return CACHE[c]}

/* ---------- the sheet being made ---------- */
var S={mode:"test",test:null,homework:null},bank=null,view="paper",tick=0;
function fresh(mode,course){
  var lv=course==="jc"?"jc":"lc",m={};TYPES.forEach(function(t){if(t.m)m[t.k]=t.k==="mc"&&lv==="jc"?1:t.m});
  return {course:course,ch:[],want:Object.assign({},START[mode][lv]),m:m,hl:true,space:mode==="test",marks:mode==="test",title:"",when:"",picks:{}}}
function cur(){return S[S.mode]}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function restore(){
  try{var o=JSON.parse(localStorage.getItem(KEY));
    if(o&&(o.mode==="test"||o.mode==="homework")){S.mode=o.mode;["test","homework"].forEach(function(m){var x=o[m];
      if(x&&COURSES[x.course]&&Array.isArray(x.ch)&&x.want&&x.m&&x.picks)S[m]=x})}}catch(e){}}
function pool(k){var s=cur();return bank.items.filter(function(i){return i.k===k&&s.ch.indexOf(i.c)>=0&&(s.hl||!i.hl)})}
/* choose one more question: even spread over the chapters, and no term or calculation type twice if that can be avoided */
function choose(k,only,avoid){
  var s=cur(),used={},dup={},per={};
  TYPES.forEach(function(t){(s.picks[t.k]||[]).forEach(function(id){used[id]=1;var i=bank.by[id];if(i&&i.dup)i.dup.forEach(function(d){dup[d]=1})})});
  (s.picks[k]||[]).forEach(function(id){var i=bank.by[id];if(i)per[i.c]=(per[i.c]||0)+1});
  var L=pool(k).filter(function(i){return !used[i.id]&&i.id!==avoid&&(!only||i.c===only)});
  if(!L.length)return null;
  var N=L.filter(function(i){return !i.dup||!i.dup.some(function(d){return dup[d]})});if(N.length)L=N;
  var min=Math.min.apply(null,L.map(function(i){return per[i.c]||0}));
  var chs=[];L.forEach(function(i){if((per[i.c]||0)===min&&chs.indexOf(i.c)<0)chs.push(i.c)});
  var c=chs[Math.floor(Math.random()*chs.length)];L=L.filter(function(i){return i.c===c});
  return L[Math.floor(Math.random()*L.length)].id}
/* keep the questions already chosen where they still fit, then add or drop to match the numbers asked for */
function fill(){
  var s=cur();
  TYPES.forEach(function(t){
    var ok={};pool(t.k).forEach(function(i){ok[i.id]=1});
    var p=s.picks[t.k]=(s.picks[t.k]||[]).filter(function(id){return ok[id]});
    var n=s.want[t.k]||0;
    if(p.length>n){ /* drop from the chapter with the most questions first */
      while(p.length>n){var per={},mx=0;p.forEach(function(id){var c=bank.by[id].c;per[c]=(per[c]||0)+1;mx=Math.max(mx,per[c])});
        for(var j=p.length-1;j>=0;j--)if(per[bank.by[p[j]].c]===mx){p.splice(j,1);break}}}
    while(p.length<n){var id=choose(t.k);if(!id)break;p.push(id)}
  })}
function chosen(k){return (cur().picks[k]||[]).map(function(id){return bank.by[id]}).filter(Boolean).map(function(i,n){return [i,n]})
  .sort(function(a,b){return a[0].c-b[0].c||a[1]-b[1]}).map(function(x){return x[0]})}
function worth(i){var m=cur().m[i.k];return i.m||m||0}

/* ---------- drawing the sheet ---------- */
function table(r){return '<table class="tb">'+r.map(function(x,n){return "<tr>"+x.map(function(c){var g=n?"td":"th";return "<"+g+">"+tx(c)+"</"+g+">"}).join("")+"</tr>"}).join("")+"</table>"}
function block(a){ /* lines that start with § are table rows */
  var h="",t=[];function end(){if(t.length)h+=table(t);t=[]}
  a.join("\n").replace(/^Meanings:.*$/mg,function(l){return l.replace(/^Meanings:\s*/,"Meanings:\n").replace(/\s{3,}(?=[A-Z]\s)/g,"\n")}).split("\n").forEach(function(l){if(l.charAt(0)==="§")t.push(l.slice(1).split(" | "));else if(l.trim()){end();h+="<p>"+tx(l)+"</p>"}});end();return h}
function len(a){return a.join(" ").length}
function room(q,a){ /* writing space, sized from the length of the answer */
  if(!cur().space)return "";
  if(/_{4,}/.test(q)||/\|\s*(\n|$)/.test(q)||/\bcomplete the\b/i.test(q))return "";
  if(/\b(draw|sketch|plot)\b/i.test(q))return '<div class="box"></div>';
  var n=Math.max(2,Math.min(9,Math.ceil(len(a)/75)+1)),h="";while(n--)h+="<i></i>";return '<div class="ln">'+h+"</div>"}
function mk(n){return cur().marks&&n?'<span class="mk">['+n+"]</span>":""}
function ctl(i,n){return '<span class="qc" role="group" aria-label="Question '+n+'"><button type="button" data-swap="'+i.id+'">Swap</button><button type="button" data-drop="'+i.id+'">Remove</button></span>'}
function paperQ(i,n){
  var h='<li class="qn"><span class="no">'+n+'.</span><div class="qb">',m=mk(worth(i));
  if(i.k==="tf")h+='<div class="tfq">'+m+"<p>"+tx(i.q[0])+'</p><span class="tfo">True &nbsp;/&nbsp; False</span></div>';
  else if(i.k==="mc")h+=m+"<p>"+tx(i.q[0])+'</p><ol class="op'+(i.o.every(function(o){return o.length<28})?" two":"")+'">'+i.o.map(function(o,x){return "<li><b>"+"ABCD".charAt(x)+"</b> "+tx(o)+"</li>"}).join("")+"</ol>";
  else if(i.k==="de")h+=m+"<p><b>"+tx(i.q[0])+"</b></p>"+room("",i.a);
  else if(i.parts){h+=m+block(i.q);
    h+=i.parts.map(function(p){return '<div class="pt">'+mk(p.marks)+'<b class="pl">'+esc(p.id)+"</b><div>"+block([p.q])+room(p.q,p.a)+"</div></div>"}).join("")}
  else h+=m+block(i.q)+room(i.q.join("\n"),i.a);
  return h+"</div>"+ctl(i,n)+"</li>"}
function schemeQ(i,n){
  var h='<li class="qn"><span class="no">'+n+'.</span><div class="qb">'+mk(worth(i));
  if(i.k==="tf")h+="<p><b>"+(i.a?"True":"False")+'</b> <span class="was">'+tx(i.q[0])+"</span></p>";
  else if(i.k==="mc")h+="<p><b>"+"ABCD".charAt(i.a)+"</b> "+tx(i.o[i.a])+"</p>"+(i.e?'<p class="was">'+tx(i.e)+"</p>":"");
  else if(i.k==="de")h+="<p><b>"+tx(i.q[0])+":</b> "+tx(i.a[0])+"</p>";
  else{var q=i.q.join(" ").split("\n")[0].split("§")[0].trim();
    if(q)h+='<p class="was">'+tx(q.length>150?q.slice(0,147).replace(/\s+\S*$/,"")+"…":q)+"</p>";h+=block(i.a);
    if(i.parts)h+=i.parts.map(function(p){return '<div class="pt">'+mk(p.marks)+'<b class="pl">'+esc(p.id)+"</b><div>"+block(p.a)+"</div></div>"}).join("")}
  return h+"</div></li>"}
function chapTitle(n){var c=bank.ch.filter(function(c){return c.n===n})[0];return c?c.t:""}
function autoTitle(){var s=cur(),w=S.mode==="test"?"Class test":"Homework";
  return s.ch.length===1?w+": "+chapTitle(s.ch[0]):w}
function drawSheet(){
  var s=cur(),n=0,tot=0,A="",B="",sec=0,L="ABCDEF";
  TYPES.forEach(function(t){
    var l=chosen(t.k);if(!l.length)return;
    var sub=0,p="",q="";l.forEach(function(i){n++;sub+=worth(i);p+=paperQ(i,n);q+=schemeQ(i,n)});tot+=sub;
    var hd='<div class="sc"><h3>Section '+L.charAt(sec++)+": "+t.t+(s.marks?' <small>'+sub+" mark"+(sub===1?"":"s")+"</small>":"")+"</h3>";
    A+="<section>"+hd+"<p>"+t.s+'</p></div><ol class="qs">'+p+"</ol></section>";
    B+="<section>"+hd+'</div><ol class="qs">'+q+"</ol></section>"});
  var ti=s.title.trim()||autoTitle(),chs=s.ch.slice().sort(function(a,b){return a-b}).map(function(c){return c+". "+chapTitle(c)});
  var ct=chs.length>1?(chs.length>6?"Chapters "+s.ch.slice().sort(function(a,b){return a-b}).join(", "):chs.join(" · ")):"Chapter "+(s.ch[0]||"");
  var top='<h2>'+esc(ti)+"</h2><p class='ct'>"+COURSES[s.course].t+" &nbsp;|&nbsp; "+esc(ct)+"</p>";
  $("paper").innerHTML=n?'<header>'+top+'<div class="nm"><span>Name:</span><span>Class:</span>'+(S.mode==="test"?"<span>"+(s.when?"Date: "+esc(s.when):"Date:")+"</span>":"<span>Due: "+esc(s.when)+"</span>")+(s.marks?'<span class="sm">Marks: &emsp;&emsp;/ '+tot+"</span>":"")+"</div></header>"+A+'<p class="ft">FIOS Learning · fioslearning.github.io/fioslearning-website</p>':"";
  $("scheme").innerHTML=n?"<header>"+top.replace("</h2>",": "+(S.mode==="test"?"marking scheme":"answers")+"</h2>")+'<p class="tk"><b>For the teacher.</b> '+(s.marks?"Total: "+tot+" marks. ":"")+"Accept other correct answers.</p></header>"+B:"";
  $("none").hidden=!!n;$("none").textContent=s.ch.length?"No questions yet. Raise one of the numbers in step 3.":"Tick a chapter in step 2 and your "+(S.mode==="test"?"test":"homework")+" appears here.";
  $("bar").hidden=!n;$("sum").textContent=n+" question"+(n===1?"":"s")+(s.marks?", "+tot+" marks":"");
  $("sum").dataset.title=ti}
function drawView(){
  $("paper").hidden=view!=="paper";$("scheme").hidden=view!=="scheme";
  each(document.querySelectorAll("[data-view]"),function(b){b.setAttribute("aria-pressed",b.dataset.view===view)})}

/* ---------- the controls ---------- */
function drawCounts(){
  var s=cur();
  $("cnt").innerHTML=TYPES.map(function(t){
    if(!bank.items.some(function(i){return i.k===t.k}))return "";
    var av=s.ch.length?pool(t.k).length:0,got=(s.picks[t.k]||[]).length,sh=s.ch.length?got:(s.want[t.k]||0);
    return '<div class="ct1"><div><b id="l-'+t.k+'">'+t.t+"</b><small>"+(s.ch.length?(av?av+" to choose from"+(s.marks&&!t.m?", marks vary":""):"None for "+(s.ch.length>1?"these chapters":"this chapter")):"")+"</small></div>"+
      '<div class="st" role="group" aria-labelledby="l-'+t.k+'"><button type="button" data-n="'+t.k+'" data-d="-1" aria-label="One fewer"'+(sh<=0?" disabled":"")+">−</button><output>"+sh+'</output><button type="button" data-n="'+t.k+'" data-d="1" aria-label="One more"'+(s.ch.length&&got>=av?" disabled":"")+">+</button></div>"+
      (s.marks&&t.m?'<label class="mm"><input type="number" min="1" max="20" data-m="'+t.k+'" value="'+s.m[t.k]+'"> marks each</label>':"")+"</div>"}).join("")}
function drawControls(){
  var s=cur();
  document.title=(S.mode==="test"?"Test maker":"Homework maker")+" · FIOS Learning";
  $("h").textContent=S.mode==="test"?"Make a class test":"Make a homework sheet";
  each(document.querySelectorAll("input[name=mode]"),function(r){r.checked=r.value===S.mode});
  each(document.querySelectorAll("input[name=course]"),function(r){r.checked=r.value===s.course});
  document.documentElement.style.setProperty("--acc","var("+COURSES[s.course].v+")");
  $("chs").innerHTML=bank.ch.map(function(c){return '<label><input type="checkbox" value="'+c.n+'"'+(s.ch.indexOf(c.n)>=0?" checked":"")+"><span><b>"+c.n+"</b> "+esc(c.t)+"</span></label>"}).join("");
  $("hlw").hidden=!bank.items.some(function(i){return i.hl});
  $("hl").checked=!s.hl;$("space").checked=s.space;$("marks").checked=s.marks;
  $("ti").value=s.title;$("ti").placeholder=autoTitle();
  $("wl").textContent=S.mode==="test"?"Date":"Due";$("wh").value=s.when;
  $("ps").textContent=S.mode==="test"?"Print marking scheme":"Print answers";$("pp").textContent=S.mode==="test"?"Print test":"Print homework";
  $("vs").textContent=S.mode==="test"?"Marking scheme":"Answers";$("vp").textContent=S.mode==="test"?"Test":"Homework"}
function refresh(){fill();drawCounts();drawSheet();drawView();$("ti").placeholder=autoTitle();save()}
function open(){
  var s=cur(),my=++tick;$("msg").textContent="Loading questions…";$("work").hidden=true;
  return load(s.course).then(function(b){if(my!==tick)return;
    bank=b;s.ch=s.ch.filter(function(n){return b.ch.some(function(c){return c.n===n})});
    $("msg").textContent="";$("work").hidden=false;drawControls();refresh()},
  function(){if(my!==tick)return;$("msg").innerHTML='The questions did not load. Check your connection. <button type="button" id="again" class="btn2">Try again</button>';$("again").onclick=open})}
function fromHash(){
  var h=/^#(test|homework)(?:-(jc|physics|chemistry|biology|ag)(?:-0*(\d+))?)?$/.exec(location.hash);if(!h)return false;
  S.mode=h[1];
  if(h[2]&&(!cur()||cur().course!==h[2]))S[S.mode]=fresh(S.mode,h[2]);
  if(!cur())S[S.mode]=fresh(S.mode,"jc");
  if(h[3])cur().ch=[+h[3]];
  return true}
function find(id){var s=cur(),r=null;TYPES.forEach(function(t){var x=(s.picks[t.k]||[]).indexOf(id);if(x>=0)r={k:t.k,x:x}});return r}
function print(v){view=v;drawView();
  var old=document.title;document.title=$("sum").dataset.title+(v==="scheme"?(S.mode==="test"?" - marking scheme":" - answers"):"");
  window.addEventListener("afterprint",function f(){document.title=old;window.removeEventListener("afterprint",f)});
  window.print()}

function start(){
  $("crs").innerHTML=Object.keys(COURSES).map(function(k){return '<label><input type="radio" name="course" value="'+k+'"><span>'+COURSES[k].t+"</span></label>"}).join("");
  restore();if(!fromHash()&&!cur())S[S.mode]=fresh(S.mode,"jc");
  each(document.querySelectorAll("input[name=mode]"),function(r){r.onchange=function(){
    var from=cur();S.mode=r.value;if(!cur()){S[S.mode]=fresh(S.mode,from.course);S[S.mode].ch=from.ch.slice(0,1)}
    history.replaceState(null,"","#"+S.mode);view="paper";open()}});
  each(document.querySelectorAll("input[name=course]"),function(r){r.onchange=function(){S[S.mode]=fresh(S.mode,r.value);view="paper";open()}});
  $("chs").onchange=function(){cur().ch=[].map.call($("chs").querySelectorAll("input:checked"),function(i){return +i.value});refresh()};
  $("clr").onclick=function(){cur().ch=[];drawControls();refresh()};
  $("cnt").onclick=function(e){var b=e.target.closest("[data-n]");if(!b)return;var s=cur(),k=b.dataset.n,d=+b.dataset.d,
    n=s.ch.length?(s.picks[k]||[]).length:(s.want[k]||0);
    s.want[k]=Math.max(0,n+d);refresh();
    var f=$("cnt").querySelector('[data-n="'+k+'"][data-d="'+d+'"]');if(f&&f.disabled)f=$("cnt").querySelector('[data-n="'+k+'"][data-d="'+-d+'"]');if(f)f.focus()};
  $("cnt").onchange=function(e){var k=e.target.dataset.m;if(!k)return;var v=Math.round(+e.target.value);cur().m[k]=v>=1&&v<=20?v:cur().m[k];e.target.value=cur().m[k];drawSheet();save()};
  $("hl").onchange=function(){cur().hl=!this.checked;refresh()};
  $("space").onchange=function(){cur().space=this.checked;drawSheet();save()};
  $("marks").onchange=function(){cur().marks=this.checked;refresh()};
  $("ti").oninput=function(){cur().title=this.value;drawSheet();save()};
  $("wh").oninput=function(){cur().when=this.value;drawSheet();save()};
  $("mixb").onclick=function(){cur().picks={};refresh();$("say").textContent="New questions chosen."};
  each(document.querySelectorAll("[data-view]"),function(b){b.onclick=function(){view=b.dataset.view;drawView()}});
  $("pp").onclick=function(){print("paper")};$("ps").onclick=function(){print("scheme")};
  $("paper").onclick=function(e){var b=e.target.closest("[data-swap],[data-drop]");if(!b)return;
    var s=cur(),id=b.dataset.swap||b.dataset.drop,f=find(id);if(!f)return;
    var all=[].slice.call($("paper").querySelectorAll(b.dataset.swap?"[data-swap]":"[data-drop]")),at=all.indexOf(b);
    if(b.dataset.swap){var nw=choose(f.k,bank.by[id].c,id)||choose(f.k,0,id);
      if(!nw){$("say").textContent="There are no other questions of this kind for the chapters you ticked.";return}
      s.picks[f.k][f.x]=nw;$("say").textContent="Question swapped."}
    else{s.picks[f.k].splice(f.x,1);s.want[f.k]=s.picks[f.k].length;$("say").textContent="Question removed."}
    drawCounts();drawSheet();save();
    all=$("paper").querySelectorAll(b.dataset.swap?"[data-swap]":"[data-drop]");var n=all[Math.min(at,all.length-1)];if(n)n.focus({preventScroll:true})};
  window.addEventListener("hashchange",function(){if(fromHash()){view="paper";open()}});
  open()}

var md="";try{md=JSON.parse(localStorage.getItem("fios-mode"))}catch(e){}
var as=/[?&]as=(teacher|student)/.exec(location.search);if(as)md=as[1];
if(md==="student"){$("stud").hidden=false;$("app").hidden=true}else start();
})();
