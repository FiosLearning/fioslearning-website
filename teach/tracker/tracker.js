/* Topic tracker page. #<class id> opens a class, #add opens the form and #add-physics opens it with Physics chosen.
   Chapter lists come from the same files the course pages use. Topic keys are saved in ticks, so do not change them. */
(function(){
var F=FiosClasses,esc=F.esc,app=document.getElementById("app"),R="../../";
function json(u){return fetch(R+u).then(function(r){if(!r.ok)throw 0;return r.json()})}
function p2(n){return ("0"+n).slice(-2)}
function lc(s){return function(){return json(s+"/manifest.json").then(function(d){return d.chapters.map(function(c){return {k:"ch"+c.n,n:"Ch "+c.n,t:c.title,u:s+"/#ch"+p2(c.n)}})})}}
var LOAD={physics:lc("physics"),chemistry:lc("chemistry"),ag:lc("ag"),biology:lc("biology"),
  jc:function(){return json("jc/data.json").then(function(d){return d.chapters.map(function(c){return {k:"ch"+c.n,n:"Ch "+c.n,t:c.t,g:c.s,u:"jc/#ch"+p2(c.n)}})})},
  jt:function(){return json("jc-themes/lessons.json").then(function(d){return d.units.map(function(c){return {k:"u"+c.n,n:"Unit "+c.n,t:c.t,u:"jc-themes/"+c.dir+"/"}})})},
  ty:function(){return Promise.all([json("ty/modules.json"),json("ty/bank/index.json")]).then(function(a){
    return a[0].modules.filter(function(m){return m.status==="ready"}).map(function(m){return {k:m.id,t:m.title,g:"Modules",u:"ty/#m-"+m.id}})
      .concat(["module","unit"].reduce(function(o,kind){return o.concat(a[1].sets.filter(function(s){return s.kind===kind}).map(function(s){return {k:"bank-"+s.id,t:s.title,g:kind==="unit"?"Short units":"Modules",u:"ty/#m-bank-"+s.id}}))},[]))})}};
var CACHE={};
function topics(k){return CACHE[k]||(CACHE[k]=LOAD[k]().catch(function(e){delete CACHE[k];throw e}))}
function today(){var d=new Date();return d.getFullYear()+"-"+p2(d.getMonth()+1)+"-"+p2(d.getDate())}
function nice(s){return new Date(s+"T12:00:00").toLocaleDateString("en-IE",{day:"numeric",month:"short",year:"numeric"})}
var LOST="This browser would not save your change. Private browsing or a full disk can cause this.";

function home(){
  var L=F.all();
  app.innerHTML='<div class="lead"><h1>Topic tracker</h1><p>Tick off chapters as you teach them, for each of your classes.</p></div>'+
    (L.length?'<div class="grid">'+L.map(function(c){var co=F.course(c.k),n=F.count(c);return co?'<a class="card tk-card" style="--c:var('+co[3]+')" href="#'+esc(c.id)+'"><b>'+esc(c.name)+'</b><span>'+co[1]+'</span>'+F.bar(n,c.total)+'<span>'+(c.total?n+" of "+c.total+" taught":"Not started")+'</span></a>':""}).join("")+'</div>':'<div class="empty">No classes yet.</div>')+
    '<div class="tk-acts"><a class="tk-btn pri" href="#add">Add a class</a></div>';
}
function form(k){
  app.innerHTML='<div class="lead"><h1>Add a class</h1><p>Use any name you will recognise.</p></div><form class="card tk-form"><label for="tk-n">Class name</label><input id="tk-n" maxlength="40" required autocomplete="off" placeholder="For example: 5th Year Physics">'+
    '<label for="tk-c">Course</label><select id="tk-c" required><option value="">Choose a course</option>'+F.COURSES.map(function(c){return '<option value="'+c[0]+'"'+(c[0]===k?" selected":"")+'>'+c[1]+(c[2]?" ("+c[2]+")":"")+'</option>'}).join("")+'</select>'+
    '<p class="tk-msg" aria-live="polite"></p><div class="tk-acts"><button class="tk-btn pri">Add class</button><a class="tk-btn" href="#">Cancel</a></div></form>';
  var f=app.querySelector("form"),n=f.querySelector("#tk-n");n.focus();
  f.onsubmit=function(e){e.preventDefault();var v=n.value.trim();if(!v){n.value="";n.reportValidity();return}
    var c=F.add(v,f.querySelector("#tk-c").value);if(c)location.replace("#"+c.id);else f.querySelector(".tk-msg").textContent=LOST};
}
function open(id){
  var c=F.get(id),co=c&&F.course(c.k);if(!co)return home();
  app.innerHTML='<div class="lead"><h1></h1><p>Loading the '+co[1]+' list…</p></div>';app.querySelector("h1").textContent=c.name;
  var at=location.hash;
  topics(c.k).then(function(T){if(location.hash===at)show(F.get(id)||c,co,T)}).catch(function(){if(location.hash===at)app.querySelector(".lead p").textContent="The chapter list could not load. Check your connection and refresh the page."});
}
function show(c,co,T){
  var keys={};T.forEach(function(t){keys[t.k]=1});
  function sum(){
    var n=c.n=Object.keys(c.done).filter(function(k){return keys[k]}).length, /* a tick for a chapter that has left the course is kept but not counted */
      nx=T.filter(function(t){return !c.done[t.k]})[0];
    c.total=T.length;c.next=c.k==="ty"||!nx?"":nx.n+", "+nx.t; /* TY modules have no set order */
    return {n:n,nx:nx}}
  function draw(){var s=sum();
    app.querySelector(".tk-sum").innerHTML='<b>'+s.n+" of "+T.length+' taught</b>'+F.bar(s.n,T.length)+(c.next?'<span>Next: <a href="'+R+esc(s.nx.u)+'">'+esc(c.next)+'</a></span>':!s.nx?"<span>All done</span>":"")}
  sum();F.update(c);
  var g="",rows=T.map(function(t){var h="",d=c.done[t.k];if(t.g&&t.g!==g){g=t.g;h='<h2 class="tk-g">'+esc(g)+'</h2>'}
    return h+'<div class="tk-row'+(d?" on":"")+'"><label><input type="checkbox" data-k="'+esc(t.k)+'"'+(d?" checked":"")+'><span>'+(t.n?'<b>'+esc(t.n)+'</b> ':"")+esc(t.t)+'<small>'+(d?"Taught "+nice(d):"")+'</small></span></label><a href="'+R+esc(t.u)+'" aria-label="Open '+esc((t.n?t.n+", ":"")+t.t)+'">Open</a></div>'}).join("");
  app.innerHTML='<div class="lead"><h1></h1><p>'+co[1]+'. Tick a '+(c.k==="jt"?"unit":c.k==="ty"?"module":"chapter")+' when you have taught it.</p></div><div class="card tk-sum" style="--c:var('+co[3]+')"></div><p class="tk-msg" aria-live="polite"></p><div class="card tk-list" style="--c:var('+co[3]+')">'+rows+'</div>'+
    '<div class="tk-acts"><a class="tk-btn" href="#">All classes</a><button type="button" class="tk-btn" data-a="name">Rename class</button><button type="button" class="tk-btn" data-a="del">Remove class</button></div><div id="tk-x"></div>';
  app.querySelector("h1").textContent=c.name;draw();document.title=c.name+" · Topic tracker · FIOS Learning";
  var msg=app.querySelector(".tk-msg"),x=app.querySelector("#tk-x");
  app.querySelector(".tk-list").onchange=function(e){var i=e.target,k=i.dataset.k;if(!k)return;
    var now=F.get(c.id);if(now)c=now; /* pick up ticks made in another tab */
    if(i.checked)c.done[k]=today();else delete c.done[k];
    var r=i.closest(".tk-row");r.classList.toggle("on",i.checked);r.querySelector("small").textContent=i.checked?"Taught "+nice(c.done[k]):"";
    draw();msg.textContent=F.update(c)?"":LOST};
  app.querySelector("[data-a=name]").onclick=function(){
    x.innerHTML='<form class="card tk-form"><label for="tk-r">New name</label><input id="tk-r" maxlength="40" required autocomplete="off"><div class="tk-acts"><button class="tk-btn pri">Save name</button></div></form>';
    var n=x.querySelector("input");n.value=c.name;n.select();
    x.firstChild.onsubmit=function(e){e.preventDefault();var v=n.value.trim();if(!v)return;c=F.get(c.id)||c;c.name=v;msg.textContent=F.update(c)?"":LOST;app.querySelector("h1").textContent=v;x.innerHTML=""}};
  app.querySelector("[data-a=del]").onclick=function(){
    x.innerHTML='<div class="card tk-form"><p>Remove this class, its ticks and any names saved for it? This cannot be undone.</p><div class="tk-acts"><button type="button" class="tk-btn del">Remove class</button><button type="button" class="tk-btn">Keep it</button></div></div>';
    var b=x.querySelectorAll("button");b[0].onclick=function(){F.remove(c.id);location.hash=""};b[1].onclick=function(){x.innerHTML=""};b[1].focus()};
}
function route(){var h=location.hash.slice(1),m=/^add(?:-([a-z]+))?$/.exec(h);document.title="Topic tracker · FIOS Learning";window.scrollTo(0,0);if(m)form(m[1]);else if(h)open(h);else home()}
window.addEventListener("hashchange",route);route();
})();
