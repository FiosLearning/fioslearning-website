/* Teacher page: the topic tracker cards, the timer and name picker tiles, and "What's new" (from new.json). */
(function(){
var F=FiosClasses,esc=F.esc;
/* topic tracker */
var box=document.getElementById("track");
function track(){
  var L=F.all(),h="";
  if(L.length)h='<div class="grid">'+L.map(function(c){var co=F.course(c.k);if(!co)return "";var n=F.count(c),t=c.total||0;
    return '<a class="card tk-card" style="--c:var('+co[3]+')" href="tracker/#'+esc(c.id)+'"><b>'+esc(c.name)+'</b><span>'+co[1]+'</span>'+F.bar(n,t)+
      '<span>'+(t?n+" of "+t+" taught":"Not started")+(c.next?" · Next: "+esc(c.next):t&&n>=t?" · All done":"")+'</span></a>'}).join("")+'</div>';
  else h='<div class="empty">Add a class, such as “5th Year Physics”, then tick each chapter as you finish it. You will see how far along each class is here.</div>';
  /* courses that already have something pinned but no class yet */
  var seen={},pins=[];try{pins=JSON.parse(localStorage.getItem("fios-pins"))||[]}catch(e){}
  var sug=pins.map(function(p){return F.byName(p.c)}).filter(function(c){if(!c||seen[c[0]]||L.some(function(x){return x.k===c[0]}))return false;return seen[c[0]]=1});
  h+='<div class="tk-acts"><a class="tk-btn pri" href="tracker/#add">Add a class</a>'+sug.map(function(c){return '<a class="tk-btn" href="tracker/#add-'+c[0]+'">Track '+c[1]+'</a>'}).join("")+'</div>';
  box.innerHTML=h;
}
track();
window.addEventListener("pageshow",function(e){if(e.persisted)track()});
document.getElementById("pins").addEventListener("click",function(){setTimeout(track,0)});

/* classroom tools */
[].forEach.call(document.querySelectorAll("[data-tool]"),function(b){b.onclick=function(){if(window.FIOS&&FIOS.classroom)FIOS.classroom(b.dataset.tool)}});

/* what's new: "New" marks anything added since this device last opened the page. No marks on a first visit. */
var SHOW=5,SK="fios-news-seen";
fetch("new.json").then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){
  var L=d.items.slice().sort(function(a,b){return a.d<b.d?1:a.d>b.d?-1:0}),ids=L.map(function(x){return x.t}),prev=null;
  try{prev=JSON.parse(sessionStorage.getItem(SK)||localStorage.getItem(SK));
    if(prev)sessionStorage.setItem(SK,JSON.stringify(prev));else sessionStorage.setItem(SK,JSON.stringify(ids)); /* marks stay for the whole visit */
    localStorage.setItem(SK,JSON.stringify(ids))}catch(e){}
  var isNew=function(x){return !!prev&&prev.indexOf(x.t)<0},n=L.filter(isNew).length,ul=document.getElementById("newsl");
  function date(s){return new Date(s+"T12:00:00").toLocaleDateString("en-IE",{day:"numeric",month:"short",year:"numeric"})}
  function draw(all){
    ul.innerHTML=(all?L:L.slice(0,SHOW)).map(function(x){return '<a href="../'+esc(x.u)+'"><b>'+esc(x.t)+(isNew(x)?' <em>New</em>':"")+'</b><span>'+esc(x.s)+'</span><time datetime="'+esc(x.d)+'">'+date(x.d)+'</time></a>'}).join("")+
      (!all&&L.length>SHOW?'<button type="button">Show '+(L.length-SHOW)+' more</button>':"");
    var b=ul.querySelector("button");if(b)b.onclick=function(){draw(true);ul.querySelectorAll("a")[SHOW].focus()}}
  if(!L.length)return;
  document.getElementById("newsn").textContent=n?n+" added since your last visit":"";
  draw(false);document.getElementById("news").hidden=false;
}).catch(function(){});
})();
