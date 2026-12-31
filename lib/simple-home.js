/* FIOS Learning: the simple home page shared by Ag Science, Biology, Chemistry, Physics and Junior Cycle Science by chapter.
   Each course's home() still draws its chapters, key word and quick links. simpleHome() then lays them out as:
   a short banner, the chapters in groups, resource types, the key word of the day and a few useful links.
   Groups start closed on phones and open on bigger screens, and stay as the visitor left them for the rest of the visit. */
window.simpleHome=function(k,at){
  var N={ag:["Ag Science","Soils, crops and animals"],bi:["Biology","Cells, genetics and ecology"],ch:["Chemistry","Atoms, bonding and titrations"],ph:["Physics","Mechanics, light and electricity"],jc:["Junior Cycle Science","Every chapter, step by step"]}[k];
  var app=document.getElementById("app"),hero=document.getElementById("hero"),q=function(s){return app.querySelector(s)},all=function(s){return [].slice.call(app.querySelectorAll(s))};
  function el(h){var t=document.createElement("template");t.innerHTML=h;return t.content.firstElementChild}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
  var grids=all(".grid"),cards=all(".grid>a.card"),jc=k==="jc",out=el('<div class="sh"></div>');
  /* the older banner stays in the page, hidden, because each course's home() still fills it in */
  if(!hero.querySelector(".sh-hero"))hero.insertAdjacentHTML("beforeend",'<div class="wrap sh-hero"><img src="../brand/pic-'+k+'.svg" alt=""><div><h1>'+N[0]+'</h1><p>'+N[1]+'</p></div></div>');

  /* carry on where you left off: only once a chapter has been opened on this device */
  var L=null;try{L=JSON.parse(localStorage.getItem("fios-last"))}catch(e){}
  var lm=L&&L.u&&new RegExp("/"+location.pathname.split("/").slice(-2)[0]+"/(?:index\\.html)?(#ch\\d+)$").exec(L.u),lc=lm&&cards.filter(function(c){return c.getAttribute("href")===lm[1]})[0];
  if(lc)out.appendChild(el('<a class="sh-row go" href="'+lm[1]+'"><span><small>Carry on</small><b>'+esc(lc.querySelector(".n").textContent+": "+lc.querySelector(".t").textContent)+'</b></span><i aria-hidden="true">→</i></a>'));

  /* chapters */
  var KEY="fios-open-"+k,open=null,wide=matchMedia("(min-width:800px)").matches;
  try{open=JSON.parse(sessionStorage.getItem(KEY))}catch(e){}
  var done=cards.filter(function(c){return c.querySelector(".badge.done")||c.classList.contains("dn")}).length;
  var sec=el('<section id="chapters"><h2>Choose a chapter'+(done?' <small>'+done+' of '+cards.length+' finished</small>':'')+'</h2></section>');
  grids.forEach(function(g,i){
    var cs=[].slice.call(g.querySelectorAll("a.card"));if(!cs.length)return;
    var hd=g.previousElementSibling;while(hd&&!hd.classList.contains("sec-t"))hd=hd.previousElementSibling;
    var nm=hd.querySelector("h2,h3").textContent.trim(),n=cs.map(function(c){return +/\d+/.exec(c.querySelector(".n").textContent)[0]});
    var d=el('<details class="sh-g" style="--c:'+cs[0].style.getPropertyValue("--c")+'"><summary><b>'+esc(nm)+'</b><small>Chapters '+n[0]+' to '+n[n.length-1]+'</small></summary></details>');
    if(n.length===1)d.querySelector("small").textContent="Chapter "+n[0];
    d.open=open?open.indexOf(i)>=0:wide;
    d.appendChild(g);sec.appendChild(d);
    d.addEventListener("toggle",function(){try{sessionStorage.setItem(KEY,JSON.stringify([].map.call(sec.querySelectorAll("details"),function(x,j){return x.open?j:-1}).filter(function(j){return j>=0})))}catch(e){}});
  });
  out.appendChild(sec);

  /* resource types */
  var ty=el('<section><h2>Find by type</h2></section>'),tg=q(".rp-g");
  if(tg){tg.appendChild(el('<a class="rp-t" href="../find/"><span class="e" aria-hidden="true">🔎</span><b>Search all subjects</b></a>'));ty.appendChild(tg);out.appendChild(ty)}

  /* key word of the day, filled in by lib/keyword.js */
  var kw=q(".kwd");if(kw)out.appendChild(kw);

  /* useful links: the course's own quick links, without the ones already listed under the resource types */
  var us=el('<section><h2>Useful links</h2><div class="sh-l"></div></section>'),ul=us.querySelector(".sh-l");
  function add(u,e,t,c){ul.appendChild(el('<a class="sh-row'+(c?" "+c:"")+'" href="'+u+'"><span class="e" aria-hidden="true">'+e+'</span><b>'+t+'</b></a>'))}
  if(!jc){
    var first=q(".quick");if(first)[].forEach.call(first.querySelectorAll("a.qt"),function(a){var u=a.getAttribute("href");if(!/^#quiz-/.test(u))add(u,a.querySelector(".e").textContent,esc(a.querySelector("b").textContent))});
    if(k!=="ag"&&!ul.querySelector('[href="#aac"]'))add("#aac","🔬","AAC investigation");
    add("#study","🚀","Revise: study tools");
    add("planner/","🗓️","Plan my year","fios-tonly");
  }else{add("#daily","📅","Daily challenge","sh-game");add("../jc-themes/","🧭","Junior Cycle by theme")}
  add("../teach/","🧑‍🏫","Teacher page: tracker, timer, name picker","fios-tonly");
  out.appendChild(us);
  if(jc){var lv=q("#levels .lv3");if(lv){var f=el('<details class="sh-g" id="levels"><summary><b>What do Bronze, Silver and Gold mean?</b></summary></details>');f.appendChild(lv);f.open=at==="levels";out.appendChild(f)}}

  app.innerHTML="";app.appendChild(out);
  if(at){var t=document.getElementById(at);if(t)setTimeout(function(){t.scrollIntoView()},0)}
};
