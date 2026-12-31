/* FIOS Learning: "Key word of the day" on each subject's home page.
   The page leaves an empty <div class="kwd" data-s="a"></div> (a Ag Science, b Biology, c Chemistry, p Physics, j Junior Cycle)
   and this fills it, again each time the page redraws its home view. Words come from the site search index, so there is nothing to update here. */
(function(){
var app=document.getElementById("app"),DATA=null,CSS=".kwd:empty{display:none}.kwd{background:var(--surface);color:var(--ink);border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:14px;padding:14px 18px;margin:18px 0 0}.kwd small{font-weight:700;color:var(--accent);font-size:.92rem}.kwd h2{font-size:1.35rem;margin:2px 0 4px}.kwd p{margin:0;color:var(--ink)}.kwd div{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}.kwd a,.kwd button{font:inherit;font-weight:700;font-size:.95rem;min-height:44px;display:inline-flex;align-items:center;padding:6px 14px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);text-decoration:none;cursor:pointer}.kwd a:hover,.kwd button:hover{border-color:var(--accent)}";
if(!app)return;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return "&#"+c.charCodeAt(0)+";"})}
function load(s){
  if(!DATA)DATA=fetch(s==="j"?"../search-j.json":"../search.json").then(function(r){if(!r.ok)throw r.status;return r.json()}).then(function(d){
    var ch={};(s==="j"?d.ch:d.ch[s]).forEach(function(c){ch[c[0]]=c[1]});
    return {ch:ch,w:d.r.filter(function(r){return r[0]===s&&r[1]===3&&r[3].length>25&&r[3].length<220})};
  });
  return DATA;
}
function fill(){
  var box=app.querySelector(".kwd:empty");if(!box)return;
  load(box.getAttribute("data-s")).then(function(d){
    if(!d.w.length||box.firstChild)return;
    var i=Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5)%d.w.length;
    function draw(focus){
      var r=d.w[i];
      box.innerHTML="<small>🔤 Key word of the day</small><h2>"+esc(r[2])+"</h2><p>"+esc(r[3])+'</p><div><a href="#ch'+(r[4]<10?"0":"")+r[4]+'">Ch '+r[4]+": "+esc(d.ch[r[4]]||"")+' →</a><button type="button">Another word</button></div>';
      var b=box.querySelector("button");b.onclick=function(){i=Math.floor(Math.random()*d.w.length);draw(true)};if(focus)b.focus({preventScroll:true});
    }
    draw();
  }).catch(function(){DATA=null});
}
var st=document.createElement("style");st.textContent=CSS;document.head.appendChild(st);
new MutationObserver(fill).observe(app,{childList:true});fill();
})();
