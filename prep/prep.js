/* Lab prep list. The amounts are in data.json, built by tools/build_lab_prep.py from tools/lab_prep/ */
(function(){
"use strict";
var $=function(i){return document.getElementById(i)},D=null,KEY="fios-prep",SPARE=1.1;
var COL={jc:"--jc",bi:"--bi",ch:"--ch",ph:"--ph",ag:"--ag"};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function subj(k){return D.subjects.filter(function(s){return s.k===k})[0]}
function num(e,min,max,d){var v=Math.round(+e.value);return v>=min?Math.min(v,max):d}
function trim(x){return String(+x.toFixed(x<10?2:x<100?1:0))}
/* round up to 2 figures, so a list never comes out short */
function up(x){if(x<=0)return 0;var p=Math.pow(10,Math.floor(Math.log(x)/Math.LN10)-1);return +(Math.ceil(x/p-1e-6)*p).toPrecision(2)}
var WORD=/^(sheet|piece|pair|set|roll|bag|bottle|handful)$/;
function amt(n,u){
  if(u==="cm³"&&n>=1000){n/=1000;u="L"}
  if(u==="cm"&&n>=100){n/=100;u="m"}
  if(u==="g"&&n>=1000){n/=1000;u="kg"}
  return trim(n)+(u?" "+u+(WORD.test(u)&&n!==1?"s":""):"");
}
function each(o){
  var s=o.g?"about ":"",n=o.hi?trim(o.n)+" to "+amt(o.hi,o.u):amt(o.n,o.u),t=o.t?" "+o.t:"";
  if(o.k==="=")return n+t+" for the class";
  if(o.k==="/")return "1 between "+o.n;
  if(o.k==="s")return n+t+" a student";
  return (o.g&&o.u?s:"")+n+t;
}
function total(o,G,N){
  if(o.k==="=")return o.n;
  if(o.k==="/")return Math.ceil(G/o.n);
  if(o.k==="s")return o.n*N;
  var x=(o.hi||o.n)*G;
  return o.c&&(o.u==="cm³"||o.u==="g"||o.u==="L")?up(x*SPARE):x;
}
/* sig figs for weighing out */
function sf(x,n){return String(+x.toPrecision(n||3))}
/* the next handy size to make up, so nobody has to measure 830 cm³ */
function batch(V){return [50,100,250,500,1000].filter(function(b){return b>=V})[0]||Math.ceil(V/500)*500}
function make(o,V){ /* how to make at least V cm³ */
  var c=D.chem[o.c],t;V=batch(V);t="To make "+amt(V,"cm³")+": ";
  if(o.pc)return t+sf(o.pc*V/100)+" g of "+c.solid+(c.how?". "+c.how:", made up with water.");
  if(!o.m)return c.make||"";
  var std=/standard/.test(o.i)&&!/^(na2co3|fas)$/.test(o.c)?" This is only close to the right strength, so standardise it or use a ready-made volumetric solution.":"";
  if(c.stock){
    if(o.m>=c.stock*0.95)return "Use straight from the bottle.";
    var v=o.m*V/c.stock;
    if(v<5&&o.m<=0.5)return t+sf(o.m*V)+" cm³ of a 1 mol/L solution, made up with water."+std;
    return t+"add "+sf(v)+" cm³ of "+c.liquid+" (about "+c.stock+" mol/L) slowly to about half the water, then make up with water. Never add water to the concentrated liquid."+std;
  }
  var g=o.m*V/1000*c.M;t+=sf(g)+" g of "+c.solid;
  if(c["with"])t+=" and "+sf(g*c["with"][0])+" g of "+c["with"][1];
  return t+", made up with "+(/acidified/.test(o.i)?"1 mol/L sulfuric acid":c["in"]||"water")+"."+(c.note?" "+c.note:"")+std;
}
function hazard(o){
  var c=D.chem[o.c];if(!c)return "";
  var t=o.s?c.s:o.m&&c.bands?c.bands.filter(function(b){return o.m>=b[0]})[0][1]:c.t||(c.bands?c.bands[c.bands.length-1][1]:"");
  if(o.c==="water")return "";
  return t+(/acidified/.test(o.i)?" The acid in it irritates eyes and skin.":"")+(c.src==="G"?" ‡":"");
}
function row(o,G,N){
  var n=total(o,G,N),V=o.u==="L"?n*1000:n,h=o.c?hazard(o):"",m=o.c?make(o,V):"";
  /* "20 cm³ each" means each kind, so the total is for each kind too */
  var tail=o.t&&/^each/.test(o.t)?" "+o.t:"";
  return '<tr><td class="bx"><i></i></td><td>'+esc(o.i)+(o.a?" †":"")+(o.g?" *":"")+(h?"<small><b>Hazard:</b> "+esc(h)+"</small>":"")+(m?"<small><b>Prep:</b> "+esc(m)+"</small>":"")+
    '</td><td class="q">'+esc(each(o))+'</td><td class="tot">'+esc(amt(n,o.u)+tail)+"</td></tr>";
}
function table(t,L,G,N){
  return L&&L.length?"<h3>"+t+'</h3><table><thead><tr><th class="bx"><span aria-hidden="true">✓</span></th><th>Item</th><th class="q">Each group</th><th class="tot">Total</th></tr></thead><tbody>'+
    L.map(function(o){return row(o,G,N)}).join("")+"</tbody></table>":"";
}
function list(t,L){return L&&L.length?"<h3>"+t+"</h3><ul>"+L.map(function(x){return "<li>"+esc(x)+"</li>"}).join("")+"</ul>":""}
function sheetLink(s,p){return s.k==="jc"?"../jc/#pdf-"+(p.n<10?"0":"")+p.n+"-prac":"../"+s.f+"/#lab-"+p.n}
function draw(){
  var s=subj($("s").value),p=s.p.filter(function(x){return x.n===+$("p").value})[0]||s.p[0],G=num($("g"),1,40,6),N=num($("n"),1,200,24);
  var o=$("out");o.style.setProperty("--c","var("+COL[s.k]+")");
  var h="<h2>"+esc(p.t)+'</h2><p class="what">'+esc(s.t)+" · "+esc(p.r)+(p.hl?" · Higher Level":"")+" · practical sheet "+p.n+' <span class="noprint">· <a href="'+sheetLink(s,p)+'">open the sheet</a></span></p>'+
    '<p class="what"><b>'+G+(G===1?" group":" groups")+", "+N+(N===1?" student":" students")+'</b></p><p class="fill"><span>Teacher:</span><span>Class:</span><span>Date and time:</span><span>Room:</span></p>';
  if(p.data)h+='<p class="none"><b>No lab equipment is needed.</b> This one uses data, pens and paper.</p>';
  h+=list("Before the day",p.p)+table("Equipment",p.e,G,N)+table("Materials",p.m,G,N)+table("Chemicals and solutions",p.c,G,N);
  h+=list("Safety notes on the practical sheet",p.s)+list("More safety notes from FIOS",p.x)+list("Clearing up",p.d);
  if(!p.data){
    var all=[].concat(p.e||[],p.m||[],p.c||[]),any=function(f){return all.some(f)};
    var k=[];
    if(any(function(x){return x.g}))k.push("* The amount or the sharing is a FIOS suggestion, not from the practical sheet. Change it to suit your lab.");
    if(any(function(x){return x.a}))k.push("† Added by FIOS. It is not in the sheet’s equipment list.");
    if(any(function(x){return x.c&&/‡$/.test(hazard(x))}))k.push("‡ This hazard note is general knowledge and has not been checked against a published source. Read the supplier’s safety data sheet.");
    if(p.p||p.x||p.d)k.push("The notes under “Before the day”, “More safety notes” and “Clearing up” are from FIOS, not from the practical sheet.");
    h+='<div class="key"><p><b>Check this list before you use it.</b> It does not replace your school’s own risk assessment or the supplier’s safety data sheets.</p>'+(k.length?"<p>"+k.map(esc).join("<br>")+"</p>":"")+
      (p.c?"<p>Totals for chemicals include about 10% extra. Hazard notes without ‡ follow the CLEAPSS student safety sheets (2022).</p>":"")+"</div>";
  }
  h+='<p class="fill"><span>Checked by:</span><span>Notes:</span></p>';
  o.innerHTML=h;
  document.title="Lab prep list: "+p.t+" · FIOS Learning";
  var hash="#"+s.k+"-"+p.n;if(location.hash!==hash)history.replaceState(null,"",hash);
  try{localStorage.setItem(KEY,JSON.stringify({s:s.k,p:p.n,g:G,n:N}))}catch(e){}
}
function fill(n){
  var s=subj($("s").value);
  $("p").innerHTML=s.p.map(function(x){return '<option value="'+x.n+'">'+x.n+". "+esc(x.t)+"</option>"}).join("");
  if(n&&s.p.some(function(x){return x.n===n}))$("p").value=n;
}
function fromHash(){var m=/^#(jc|bi|ch|ph|ag)-(\d+)$/.exec(location.hash);if(!m)return false;$("s").value=m[1];fill(+m[2]);return true}
fetch("data.json").then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){
  D=d;var v={};try{v=JSON.parse(localStorage.getItem(KEY))||{}}catch(e){}
  $("s").innerHTML=D.subjects.map(function(s){return '<option value="'+s.k+'">'+esc(s.t)+"</option>"}).join("");
  if(v.g>0)$("g").value=v.g;if(v.n>0)$("n").value=v.n;
  if(!fromHash()){if(v.s&&subj(v.s))$("s").value=v.s;fill(v.p)}
  draw();
  $("s").onchange=function(){fill();draw()};$("p").onchange=draw;
  $("g").oninput=$("n").oninput=function(){if(this.value)draw()};
  $("f").onsubmit=function(e){e.preventDefault();draw();print()};
  addEventListener("hashchange",function(){if(fromHash())draw()});
}).catch(function(){$("out").innerHTML="<p>The practicals could not be loaded. Check your connection and refresh the page.</p>"});
})();
