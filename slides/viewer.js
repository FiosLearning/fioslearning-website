/* FIOS Learning: the slide viewer page. slides/?f=physics/teach/01/ch01-teaching-slides.pptx&t=Title#3 opens slide 3.
   site.js sends phones and tablets here when a PowerPoint link is tapped. Drawing is done by pptx.js. */
(function(){
"use strict";
var $=function(i){return document.getElementById(i)},stage=$("stage"),q=new URLSearchParams(location.search),root=new URL("../",location.href);
var deck=null,cur=0,S=null,cache={},sound=null;
/* only a .pptx on this site can be opened */
var file=null;try{var u=new URL(q.get("f")||"",root);if(u.origin===root.origin&&u.pathname.indexOf(root.pathname)===0&&/\.pptx$/i.test(u.pathname))file=u}catch(e){}
var title=(q.get("t")||"").slice(0,120)||"Slides";$("ttl").textContent=title;document.title=title+" · FIOS Learning";
if(file){$("dl").href=file.pathname;$("dl").hidden=false}
$("back").onclick=function(e){if(history.length>1&&document.referrer.indexOf(root.origin)===0){e.preventDefault();history.back()}};
function fail(t){stage.textContent="";var p=document.createElement("p");p.className="msg";p.setAttribute("role","alert");p.textContent=t;
  if(file){p.appendChild(document.createElement("br"));var a=document.createElement("a");a.className="b gold";a.href=file.pathname;a.download="";a.textContent="Download the PowerPoint";p.appendChild(a)}stage.appendChild(p);stage.style.height="auto"}
function fit(){if(!deck||!S)return;
  var side=matchMedia("(orientation:landscape) and (max-height:520px)").matches,m=$("main"),tip=document.querySelector(".tip"),W=side?innerWidth-172:Math.min(m.clientWidth,1280),H=side?m.clientHeight:m.clientHeight-20-(tip.offsetHeight?tip.offsetHeight+12:0);
  var k=Math.min(W/deck.w,Math.max(H,160)/deck.h);stage.style.width=Math.floor(deck.w*k)+"px";stage.style.height=Math.floor(deck.h*k)+"px";S.el.style.transform="scale("+k+")"}
function draw(i){if(!cache[i]){cache[i]=deck.slide(i)}return cache[i]}
function label(){$("count").textContent=(cur+1)+" of "+deck.count;$("prev").disabled=cur===0;var more=S.left()>0;$("nextt").textContent=more?"Reveal":"Next";$("next").disabled=!more&&cur===deck.count-1}
function show(i,done){
  i=Math.max(0,Math.min(deck.count-1,i));if(sound){sound.pause();sound=null}
  try{delete cache[i];S=draw(i)}catch(e){if(window.console)console.error(e);cur=i;fail("This slide could not be drawn here.");S={el:stage.firstChild,left:function(){return 0},step:function(){},showAll:function(){}};label();return}
  cur=i;if(done)S.showAll();stage.textContent="";stage.appendChild(S.el);S.el.setAttribute("role","group");S.el.setAttribute("aria-label","Slide "+(i+1)+" of "+deck.count);fit();label();
  try{history.replaceState(history.state,"",location.pathname+location.search+"#"+(i+1))}catch(e){}
  if(i+1<deck.count&&!cache[i+1])setTimeout(function(){try{if(cur===i)draw(i+1)}catch(e){}},300); /* get the next pictures ready */
  Object.keys(cache).forEach(function(k){if(Math.abs(k-i)>1)delete cache[k]})}
function next(){if(!deck)return;if(S.left()>0){S.step();label()}else if(cur<deck.count-1)show(cur+1)}
function prev(){if(deck&&cur>0)show(cur-1,true)}
$("next").onclick=next;$("prev").onclick=prev;
function hit(t){ /* run whatever was tapped; true if it did something */
  for(;t&&t!==stage;t=t.parentNode){
    if(t._go){var g=t._go;if(g.url)window.open(g.url,"_blank","noopener");else if(g.slide!=null)show(g.slide);else if(g.jump==="nextslide")show(cur+1);else if(g.jump==="previousslide")show(cur-1);else if(g.jump==="firstslide")show(0);else if(g.jump==="lastslide")show(deck.count-1);return true}
    if(t._run){t._run();return true}
    if(t._audio){if(sound)sound.pause();var same=sound&&sound._o===t&&!sound.ended;if(same){sound=null;return true}sound=new Audio(t._audio);sound._o=t;sound.play().catch(function(){});return true}}
  return false}
var sw=null,swiped=0;
stage.addEventListener("click",function(e){if(Date.now()-swiped<400||!deck||e.target.closest("a"))return;if(!hit(e.target)&&S.left()>0)next()});
stage.addEventListener("touchstart",function(e){sw=e.touches.length===1&&!(window.visualViewport&&visualViewport.scale>1.05)?{x:e.touches[0].clientX,y:e.touches[0].clientY}:null},{passive:true});
stage.addEventListener("touchend",function(e){if(!sw)return;var t=e.changedTouches[0],dx=t.clientX-sw.x,dy=t.clientY-sw.y;sw=null;if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.5){swiped=Date.now();dx<0?next():prev()}},{passive:true});
document.addEventListener("keydown",function(e){if(!deck||e.ctrlKey||e.metaKey||e.altKey)return;var k=e.key;
  if((k==="Enter"||k===" ")&&e.target.closest&&e.target.closest(".sl")){if(hit(e.target))e.preventDefault();return}
  if(k==="ArrowRight"||k==="PageDown"){e.preventDefault();next()}else if(k==="ArrowLeft"||k==="PageUp"){e.preventDefault();prev()}else if(k==="Home")show(0);else if(k==="End")show(deck.count-1)});
window.addEventListener("resize",fit);window.addEventListener("orientationchange",function(){setTimeout(fit,250)});
window.addEventListener("hashchange",function(){var n=parseInt(location.hash.slice(1),10);if(deck&&n&&n-1!==cur)show(n-1)});
window.FIOSViewer={show:show,deck:function(){return deck}};
if(!file){fail("No slides were chosen. Go back and tap a PowerPoint.");return}
fetch(file.href).then(function(r){if(!r.ok)throw new Error(r.status);return r.arrayBuffer()}).then(function(b){
  deck=FIOSPptx.open(new Uint8Array(b));if(!deck.count)throw new Error("empty");show((parseInt(location.hash.slice(1),10)||1)-1)
}).catch(function(e){if(window.console)console.error(e);deck=null;fail(navigator.onLine===false?"You are offline. Connect to the internet and try again.":"These slides could not be opened here. You can still download the PowerPoint.")});
})();
