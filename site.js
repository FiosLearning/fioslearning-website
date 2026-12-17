/* FIOS Learning: small shared helpers loaded on every page.
   1. A "Skip to main content" link for keyboard and screen-reader users.
   2. Descriptive browser-tab titles on Physics and Ag Science chapter views.
   3. A simple "Report a problem" form that opens the visitor's email, with no account needed.
   4. A subject switcher on the "← Subjects" button in every subject's top bar.
   5. A "Back to top" button on phones once the page has been scrolled a long way.
   The reporting address is stored scrambled below and is never displayed on the page. Empty FB hides the button. */
(function(){
var FB = "686c316e72726f777872437c68716875696d77"; /* reporting address, scrambled so it is not readable in the code or shown on the page */
function to(){var o="";for(var i=0;i<FB.length;i+=2)o=String.fromCharCode(parseInt(FB.substr(i,2),16)-3)+o;return o}

function ready(f){if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",f);else f()}

/* 1. skip link */
function skip(){
  if(document.querySelector(".skip")||[].some.call(document.querySelectorAll('a[href^="#"]'),function(a){return /^skip to/i.test(a.textContent.trim())}))return;
  var m=document.querySelector("main")||document.getElementById("app");if(!m)return;
  if(!m.id)m.id="main";
  if(!m.hasAttribute("tabindex"))m.setAttribute("tabindex","-1");
  var a=document.createElement("a");a.className="skip";a.href="#"+m.id;a.textContent="Skip to main content";
  a.addEventListener("click",function(e){e.preventDefault();m.focus();m.scrollIntoView()});
  var st=document.createElement("style");
  st.textContent=".skip{position:absolute;left:-9999px;top:0;background:#ffd166;color:#14263f;padding:10px 16px;font-weight:700;z-index:1000;border-radius:0 0 10px 0;text-decoration:none}.skip:focus{left:0}";
  document.head.appendChild(st);
  document.body.insertBefore(a,document.body.firstChild);
}

/* 2. tab titles for hash routes that do not set their own */
function titles(){
  var base=document.title;
  if(!/Leaving Cert (Physics|Agricultural Science)/.test(base))return;
  var subj=base.split("·").pop().trim();
  function upd(){
    setTimeout(function(){
      if(!location.hash){document.title=base;return}
      if(document.title!==base)return;
      var h=document.querySelector("main h1, main h2, #app h1, #app h2");
      var t=h&&h.textContent.replace(/\s+/g," ").trim();
      if(t)document.title=t.slice(0,70)+" · "+subj;
    },80);
  }
  window.addEventListener("hashchange",function(){document.title=base;upd()});
  setTimeout(upd,600);
}

/* 3. report a problem */
var TYPES=["Broken link or file","Incorrect information","Missing resource","Suggestion for improvement","Something else"];
function feedback(){
  if(!FB)return;
  var css=".fb-btn{font:inherit;font-weight:700;cursor:pointer;border-radius:999px;padding:8px 14px;min-height:40px;border:1px solid rgba(127,127,127,.45);background:#fff;color:#173a24}"+
  ".fb-btn:hover{text-decoration:underline}.fb-fix{position:fixed;right:16px;bottom:16px;z-index:70;box-shadow:0 6px 18px rgba(0,0,0,.25);font-size:.9rem}"+
  "@media(max-width:899px){.fb-fix{display:none}}@media print{.fb-btn,.fb-dlg{display:none!important}}"+
  ".fb-dlg{border:0;border-radius:16px;padding:0;max-width:min(520px,94vw);width:100%;color:#14263f;background:#fbf8ef;box-shadow:0 20px 60px rgba(0,0,0,.4)}.fb-dlg::backdrop{background:rgba(0,0,0,.5)}"+
  ".fb-dlg form{padding:20px 22px;display:flex;flex-direction:column;gap:12px;font:16px/1.5 'Source Sans 3',system-ui,sans-serif}.fb-dlg h2{margin:0;font:800 1.25rem Sora,system-ui,sans-serif}"+
  ".fb-dlg fieldset{border:0;margin:0;padding:0;display:flex;flex-direction:column;gap:4px}.fb-dlg legend{font-weight:700;margin-bottom:4px}.fb-dlg label{display:flex;gap:8px;align-items:center;min-height:32px}"+
  ".fb-dlg textarea{font:inherit;width:100%;min-height:110px;padding:10px;border:1px solid #b9b3a3;border-radius:10px;background:#fff;color:inherit}"+
  ".fb-row{display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end}.fb-row button{font:inherit;font-weight:700;min-height:44px;padding:0 16px;border-radius:10px;cursor:pointer;border:1px solid #173a24;background:#fff;color:#173a24}"+
  ".fb-row .fb-send{background:#173a24;color:#fff}.fb-note{font-size:.9rem;color:#4d5d70;margin:0}.fb-dlg :focus-visible{outline:3px solid #b8860b;outline-offset:2px}";
  var st=document.createElement("style");st.textContent=css;document.head.appendChild(st);
  var d=document.createElement("dialog");d.className="fb-dlg";d.setAttribute("aria-labelledby","fb-h");
  d.innerHTML='<form method="dialog"><h2 id="fb-h">Report a problem</h2>'+
    '<p class="fb-note">Spotted a mistake, a broken link or something missing? Tell us and we will look into it. This page’s address is added for you.</p>'+
    '<fieldset><legend>What kind of problem?</legend>'+TYPES.map(function(t,i){return '<label><input type="radio" name="fbt" value="'+t+'"'+(i===0?" checked":"")+'> '+t+'</label>'}).join("")+'</fieldset>'+
    '<label for="fb-d" style="font-weight:700">Details</label><textarea id="fb-d" placeholder="For example: the answer to question 3 on the Chapter 5 worksheet says 20 N but it should be 2 N."></textarea>'+
    '<p class="fb-note">Please do not include personal details such as your name or school.</p>'+
    '<div class="fb-row"><button type="button" class="fb-cancel">Cancel</button><button type="button" class="fb-copy">Copy report</button><button type="button" class="fb-send">Send by email</button></div>'+
    '<p class="fb-note" id="fb-alt" hidden></p></form>';
  document.body.appendChild(d);
  function text(){var t=d.querySelector("input[name=fbt]:checked").value;return {sub:"FIOS Learning report: "+t,body:"Problem: "+t+"\nPage: "+document.title+"\nAddress: "+location.href+"\n\nDetails:\n"+d.querySelector("#fb-d").value+"\n"}}
  d.querySelector(".fb-cancel").onclick=function(){d.close()};
  d.querySelector(".fb-send").onclick=function(){var x=text();location.href="mailto:"+to()+"?subject="+encodeURIComponent(x.sub)+"&body="+encodeURIComponent(x.body);
    var al=d.querySelector("#fb-alt");al.hidden=false;al.textContent="If no email window opened, use Copy report: it copies the report with the address included, ready to paste into any email."};
  d.querySelector(".fb-copy").onclick=function(){var x=text(),al=d.querySelector("#fb-alt"),all="To: "+to()+"\nSubject: "+x.sub+"\n\n"+x.body;
    function done(){al.hidden=false;al.textContent="Copied. Paste it into a new email; the address is on the first line."}
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(all).then(done,function(){al.hidden=false;al.textContent="Copy did not work on this computer. Please try Send by email."});else{al.hidden=false;al.textContent="Copy is not available on this computer. Please try Send by email."}};
  function open(){if(d.showModal)d.showModal();else d.setAttribute("open","");d.querySelector("#fb-d").focus()}
  var fx=document.createElement("button");fx.type="button";fx.className="fb-btn fb-fix";fx.textContent="Report a problem";fx.onclick=open;document.body.appendChild(fx);
  var f=document.querySelector("footer");
  var b=document.createElement("button");b.type="button";b.className="fb-btn";b.textContent="Report a problem with this page";b.onclick=open;
  var p=document.createElement("p");p.style.cssText="margin:12px 0 0";p.appendChild(b);
  if(f)(f.querySelector(".wrap,.w")||f).appendChild(p);else{var s=document.createElement("div");s.style.cssText="max-width:1040px;margin:24px auto;padding:0 20px";s.appendChild(p);document.body.appendChild(s)}
}

/* 4. subject switcher: the "← Subjects" button opens a short list of every FIOS subject.
   The button is still a plain link to the landing page if this script does not run. */
var SUBJECTS=[["","All subjects (home)"],["jc/","Junior Cycle Science"],["jc-themes/","JC Science by Theme"],["physics/","Leaving Cert Physics"],["ag/","Leaving Cert Ag Science"],["ty/","TY Science"],["find/","Resource Finder"]];
function switcher(){
  var b=document.querySelector("a.back");if(!b)return;
  var root=b.href,here=location.href.split("#")[0].split("?")[0];
  var st=document.createElement("style");
  st.textContent=".sw-menu{position:fixed;z-index:1000;min-width:240px;margin:0;padding:6px;list-style:none;background:#fbf8ef;color:#14263f;border-radius:14px;box-shadow:0 14px 40px rgba(0,0,0,.35);font:16px/1.3 'Source Sans 3',system-ui,sans-serif}"+
  ".sw-menu[hidden]{display:none}.sw-menu a{display:flex;align-items:center;min-height:44px;padding:8px 12px;border-radius:10px;color:#14263f;text-decoration:none;font-weight:600}"+
  ".sw-menu a:hover,.sw-menu a:focus-visible{background:#ece6d4;outline:none}.sw-menu a[aria-current=page]{background:#ffd166;color:#3b2c00;font-weight:800}"+
  ".sw-menu li.sep{border-top:1px solid #ddd5c0;margin:4px 6px}@media print{.sw-menu{display:none!important}}";
  document.head.appendChild(st);
  var cur="";SUBJECTS.forEach(function(x){if(x[0]&&here.indexOf(root+x[0])===0&&x[0].length>cur.length)cur=x[0]});
  var m=document.createElement("ul");m.className="sw-menu";m.id="sw-menu";m.hidden=true;m.setAttribute("aria-label","Subjects");
  m.innerHTML=SUBJECTS.map(function(x,i){return (i===1||i===6?'<li class="sep" role="presentation"></li>':"")+'<li><a href="'+root+x[0]+'"'+(x[0]===cur&&cur?' aria-current="page"':"")+">"+x[1]+"</a></li>"}).join("");
  document.body.appendChild(m);
  b.setAttribute("title","Switch subject");b.setAttribute("aria-label","Subjects: switch subject");b.setAttribute("aria-haspopup","true");b.setAttribute("aria-expanded","false");b.setAttribute("aria-controls","sw-menu");
  function place(){var r=b.getBoundingClientRect();m.style.top=(r.bottom+6)+"px";m.style.left=Math.max(8,Math.min(r.left,innerWidth-m.offsetWidth-8))+"px"}
  function shut(f){if(m.hidden)return;m.hidden=true;b.setAttribute("aria-expanded","false");if(f)b.focus()}
  function open(){m.hidden=false;place();b.setAttribute("aria-expanded","true");var a=m.querySelector("a[aria-current]")||m.querySelector("a");a.focus()}
  b.addEventListener("click",function(e){if(e.ctrlKey||e.metaKey||e.shiftKey||e.button)return;e.preventDefault();m.hidden?open():shut()});
  document.addEventListener("click",function(e){if(!m.hidden&&!m.contains(e.target)&&!b.contains(e.target))shut()});
  document.addEventListener("keydown",function(e){if(m.hidden)return;var L=[].slice.call(m.querySelectorAll("a")),i=L.indexOf(document.activeElement);
    if(e.key==="Escape"){shut(true)}else if(e.key==="ArrowDown"){e.preventDefault();L[(i+1)%L.length].focus()}else if(e.key==="ArrowUp"){e.preventDefault();L[(i-1+L.length)%L.length].focus()}else if(e.key==="Tab"){shut()}});
  window.addEventListener("resize",function(){shut()});window.addEventListener("scroll",function(){if(!m.hidden)place()},{passive:true});
}

/* 5. back to top (phones and small tablets, where the Report a problem button is hidden) */
function totop(){
  var st=document.createElement("style");
  st.textContent=".totop{position:fixed;right:14px;bottom:14px;z-index:60;width:48px;height:48px;border-radius:50%;border:1px solid rgba(127,127,127,.45);background:#fff;color:#173a24;font:700 1.3rem/1 system-ui,sans-serif;box-shadow:0 6px 18px rgba(0,0,0,.25);cursor:pointer;display:none}"+
  "@media(max-width:899px){.totop.on{display:block}}@media print{.totop{display:none!important}}";
  document.head.appendChild(st);
  var t=document.createElement("button");t.type="button";t.className="totop";t.setAttribute("aria-label","Back to top");t.textContent="↑";
  t.onclick=function(){window.scrollTo({top:0,behavior:"smooth"})};document.body.appendChild(t);
  function chk(){t.classList.toggle("on",window.scrollY>window.innerHeight*2)}
  window.addEventListener("scroll",chk,{passive:true});chk();
}

ready(function(){skip();titles();feedback();switcher();totop()});
})();
