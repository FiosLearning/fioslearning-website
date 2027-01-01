/* FIOS Learning: small shared helpers loaded on every page.
   1. A "Skip to main content" link for keyboard and screen-reader users.
   2. Descriptive browser-tab titles on Physics, Chemistry, Ag Science and Biology chapter views.
   3. A simple "Report a problem" form that opens the visitor's email, with no account needed.
   4. A subject switcher on the "← Subjects" button in every subject's top bar.
   5. A "Back to top" button on phones once the page has been scrolled a long way.
   6. Teacher and student views. The choice made on the homepage is saved on this device only (no login).
      Teacher view hides XP, levels and games. Student view hides marking schemes, answer keys, lesson plans
      and teacher guides. Teachers also get Share with class, Pin to My classes, Projector mode,
      a countdown timer and a random name picker (the last two are in lib/classroom.js, loaded when first opened).
   7. PowerPoints on phones and tablets: a tapped .pptx link opens in the slide viewer (slides/), because phones often
      have no app that opens the file. Computers still download it.
   8. Seasonal looks (Christmas, St Patrick's Day, Easter and so on), chosen from today's date. The artwork is in lib/season.js.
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
  if(!/Leaving Cert (Physics|Chemistry|Agricultural Science|Biology)/.test(base))return;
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
var SUBJECTS=[["","All subjects (home)"],["jc/","Junior Cycle Science"],["jc-themes/","JC Science by Theme"],["physics/","Leaving Cert Physics"],["chemistry/","Leaving Cert Chemistry"],["ag/","Leaving Cert Ag Science"],["biology/","Leaving Cert Biology"],["ty/","TY Science"],["find/","Resource Finder"],["holidays/","Holiday science"]];
function switcher(){
  var b=document.querySelector("a.back");if(!b)return;
  var root=ROOT||b.href,here=location.href.split("#")[0].split("?")[0];
  var st=document.createElement("style");
  st.textContent=".sw-menu{position:fixed;z-index:1000;min-width:240px;margin:0;padding:6px;list-style:none;background:#fbf8ef;color:#14263f;border-radius:14px;box-shadow:0 14px 40px rgba(0,0,0,.35);font:16px/1.3 'Source Sans 3',system-ui,sans-serif}"+
  ".sw-menu[hidden]{display:none}.sw-menu a{display:flex;align-items:center;min-height:44px;padding:8px 12px;border-radius:10px;color:#14263f;text-decoration:none;font-weight:600}"+
  ".sw-menu a:hover,.sw-menu a:focus-visible{background:#ece6d4;outline:none}.sw-menu a[aria-current=page]{background:#ffd166;color:#3b2c00;font-weight:800}"+
  ".sw-menu li.sep{border-top:1px solid #ddd5c0;margin:4px 6px}@media print{.sw-menu{display:none!important}}";
  document.head.appendChild(st);
  var vm=lget("fios-mode",""),LIST=SUBJECTS.slice();
  if(vm==="teacher"||vm==="student")LIST.splice(1,0,[vm==="teacher"?"teach/":"learn/",vm==="teacher"?"Your teacher page":"Your student page"]);
  var cur="";LIST.forEach(function(x){if(x[0]&&here.indexOf(root+x[0])===0&&x[0].length>cur.length)cur=x[0]});
  var m=document.createElement("ul");m.className="sw-menu";m.id="sw-menu";m.hidden=true;m.setAttribute("aria-label","Subjects");
  var sep=LIST.length-1;m.innerHTML=LIST.map(function(x,i){return (i===LIST.length-SUBJECTS.length+1||i===sep?'<li class="sep" role="presentation"></li>':"")+'<li><a href="'+root+x[0]+'"'+(x[0]===cur&&cur?' aria-current="page"':"")+">"+x[1]+"</a></li>"}).join("");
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

/* 6. teacher and student views */
var ROOT=(function(){var c=document.currentScript||document.querySelector('script[src$="site.js"]');return c?c.src.replace(/site\.js(\?.*)?$/,""):""})();
var MK="fios-mode",PK="fios-pins",LK="fios-last";
function lget(k,d){try{var v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}}
function lset(k,v){try{if(v==null)localStorage.removeItem(k);else localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function mode(){var m=lget(MK,"");return m==="teacher"||m==="student"?m:""}
function setMode(m){lset(MK,m||null);applyMode()}
function applyMode(){var m=mode(),c=document.documentElement.classList;c.toggle("fios-teacher",m==="teacher");c.toggle("fios-student",m==="student")}
window.FIOS={mode:mode,setMode:setMode,pins:function(){return lget(PK,[])},setPins:function(p){lset(PK,p)},last:function(){return lget(LK,null)},root:ROOT};
(function(){ /* ?as=student or ?as=teacher (used by Share with class) sets the view, then is removed from the address */
  var q=/[?&]as=(teacher|student)(&|$)/.exec(location.search);
  if(q){lset(MK,q[1]);try{var u=new URL(location.href);u.searchParams.delete("as");history.replaceState(history.state,"",u.pathname+u.search+u.hash)}catch(e){}}
  applyMode();
  var st=document.createElement("style");
  st.textContent=
  ".fios-teacher #chip,.fios-teacher #n-games,.fios-teacher a[href='#games'],.fios-teacher a[href^='#game-'],.fios-teacher a[href='#me'],.fios-teacher #cf{display:none!important}"+
  ".fios-student #n-teach,.fios-student a[href='#teach'],.fios-student a[href='#teachers'],.fios-student .fios-tonly{display:none!important}";
  (document.head||document.documentElement).appendChild(st);
})();
function courseOf(){var here=location.href.split("#")[0].split("?")[0],best=null;
  SUBJECTS.forEach(function(x){if(x[0]&&x[0]!=="find/"&&here.indexOf(ROOT+x[0])===0&&(!best||x[0].length>best[0].length))best=x});
  return best?best[1]:""}
function hubPage(){var p=location.href.split("#")[0].split("?")[0];return p===ROOT||p===ROOT+"index.html"||/\/(teach|teach\/tracker|learn|junior|parents|aac)\/(index\.html)?$/.test(p)}
function pageTitle(){var t=document.title.split(/ [·|] /)[0].replace(/\s+/g," ").trim();return t||"This page"}

/* student view: hide teacher-only resources wherever they appear, including search results that load later */
var TONLY=/\b(marking schemes?|model answers?|answer keys?|answer sheets?|lesson( \d+)? plans?|teacher'?s? (guides?|notes)|schemes? of work|solutions? sheets?)\b/i;
var TONLY_ANY=/\b(marking schemes?|model answers?|answer keys?)\b/i; /* also checked against a link's description, e.g. "Answer, then check the marking scheme" */
var TONLY_HREF=/(answer[-_ ]?key|marking[-_ ]?scheme|lesson[-_ ]?plan|teacher[-_ ]?guide|scheme[-_ ]of[-_ ]work)/i;
/* Junior Science by Theme: the teacher's retrieval quiz has the answers on its last page, so students get the copy
   without answers (retrieval-quiz-student.pdf, one in every unit folder). Biology's activity and practical sheets have a
   teacher page at the end, so students get the copy without it (made by tools/biology_student_sheets.py) */
function quizCopy(a){
  var h=a.getAttribute("href")||"",b=/(^|\/)(Activity|Practical)-\d+\.pdf(?=[?#]|$)/.exec(h);
  if(b&&/(^|\/)biology\//.test(a.pathname)){a.setAttribute("href",h.replace(b[0],b[0].replace(".pdf","-student.pdf")));return}
  if(!/(^|\/)retrieval-quiz\.pdf([?#]|$)/.test(h))return;
  a.setAttribute("href",h.replace("retrieval-quiz.pdf","retrieval-quiz-student.pdf"));
  var w=document.createTreeWalker(a,NodeFilter.SHOW_TEXT,null),n;
  while((n=w.nextNode()))n.nodeValue=n.nodeValue.replace(/, answers on the last page.*$/," to print · PDF");
}
function sweep(root){
  if(!root.querySelectorAll)return;
  var L=[].slice.call(root.querySelectorAll("a[href]"));if(root.matches&&root.matches("a[href]"))L.push(root);
  L.forEach(function(a){
    if(a.hasAttribute("data-fm"))return;a.setAttribute("data-fm","");
    quizCopy(a);
    var h=a.querySelector("b,strong,h3,h4"),lab=(h?h.textContent:a.textContent)||"";
    if(!TONLY.test(lab)&&!TONLY_ANY.test(a.textContent||"")&&!TONLY_HREF.test(a.getAttribute("href")||""))return;
    var t=a,li=a.closest("li");if(li&&li.querySelectorAll("a").length===1)t=li;
    t.classList.add("fios-tonly");
    var box=t.parentNode;if(box&&box.children.length&&[].every.call(box.children,function(c){return c.classList.contains("fios-tonly")})){var sec=box.closest("section.stage,details,.fios-group");(sec||box).classList.add("fios-tonly")}
  });
}
/* Ag's real SEC past exam questions: students get the questions only. The marking scheme panel and its button are
   removed, and the wording that promises a marking scheme is changed, so the questions themselves stay visible. */
var QONLY=[[/questions and marking schemes/g,"questions"],[/ with the official SEC marking schemes/g,""],
  [/Try a question, reveal the marking scheme and mark yourself\./g,"Try a question on paper, then check it with your teacher."],
  [/Try them and mark yourself with the SEC scheme/g,"Questions only: check your answers with your teacher"],
  [/Official questions and marking schemes/g,"Official questions only"]];
function questionsOnly(root){
  if(!root.querySelectorAll)return;
  [].forEach.call(root.querySelectorAll("#pqr,#pqm"),function(e){e.remove()});
  if(root.id==="pqr"||root.id==="pqm"){root.remove();return}
  var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),n;
  while((n=w.nextNode())){var v=n.nodeValue;if(v.indexOf("SEC")<0&&v.indexOf("marking scheme")<0&&v.indexOf("Official questions")<0)continue;
    var o=v;QONLY.forEach(function(r){v=v.replace(r[0],r[1])});if(v!==o)n.nodeValue=v}
}
function studentView(){
  if(mode()!=="student")return;
  questionsOnly(document.body);sweep(document.body);
  [].forEach.call(document.querySelectorAll("input[placeholder]"),function(i){i.placeholder=i.placeholder.replace(/,? ?marking scheme/i,"")});
  var pend=[],raf=0;
  new MutationObserver(function(ms){ms.forEach(function(m){[].forEach.call(m.addedNodes,function(n){if(n.nodeType===1)pend.push(n)})});
    if(!raf)raf=requestAnimationFrame(function(){raf=0;var p=pend;pend=[];p.forEach(function(x){if(x.isConnected){questionsOnly(x);sweep(x)}})})}).observe(document.body,{childList:true,subtree:true});
}

/* remember the last chapter or module opened, for "Study this next" on the student page */
function track(){
  if(hubPage())return;
  function rec(){
    var c=courseOf(),h=location.hash,p=location.pathname;if(!c)return;
    if(!(/^#ch\d+$/.test(h)||/\/(chapters|unit-\d+)\//.test(p)||/^#m-[\w-]+$/.test(h)))return;
    setTimeout(function(){var el=[].filter.call(document.querySelectorAll("main h1,#app h2,#app h1,h1"),function(x){return x.offsetParent})[0],t=el?el.textContent.replace(/\s+/g," ").trim():pageTitle();
      lset(LK,{c:c,t:t.slice(0,90),u:location.href.replace(/[?&]as=\w+/,""),ts:Date.now()})},900);
  }
  window.addEventListener("hashchange",rec);rec();
}

/* the view note in the footer, with a way to switch */
function viewNote(){
  var m=mode();if(!m||/\/parents\/(index\.html)?$/.test(location.pathname))return; /* parents are not offered the teacher view */
  var p=document.createElement("p");p.className="fios-vn";p.style.cssText="margin:12px 0 0;font-size:.95rem";
  var other=m==="teacher"?"student":"teacher";
  p.innerHTML="You are using the <b>"+m+" view</b>"+(m==="teacher"?" (no XP or games)":" (no marking schemes or lesson plans)")+'. <a href="#" data-sw style="text-decoration:underline">Switch to the '+other+" view</a>";
  p.querySelector("[data-sw]").onclick=function(e){e.preventDefault();setMode(other);location.reload()};
  var f=document.querySelector(".sitefoot,footer");if(f)(f.querySelector(".wrap,.w,.fw")||f).appendChild(p);
}

/* countdown timer and random name picker, fetched the first time a teacher opens one */
function classroom(which){
  if(window.FIOSClass)return FIOSClass[which]();
  var s=document.createElement("script");s.src=ROOT+"lib/classroom.js";s.onload=function(){FIOSClass[which]()};
  s.onerror=function(){s.remove();alert("This tool could not load. Check the internet connection and try again.")};document.head.appendChild(s);
}
FIOS.classroom=classroom;

/* teacher tools: Share with class, Pin to My classes, Projector mode, timer and name picker */
function teacherTools(){
  if(mode()!=="teacher"||hubPage())return;
  var st=document.createElement("style");
  st.textContent=".tt{position:fixed;left:14px;bottom:14px;z-index:65;font:16px/1.3 'Source Sans 3',system-ui,sans-serif}"+
  ".tt>button{font:inherit;font-weight:700;min-height:48px;padding:0 18px;border-radius:999px;border:0;background:#16324F;color:#fff;box-shadow:0 6px 18px rgba(0,0,0,.3);cursor:pointer}"+
  ".tt ul{position:absolute;left:0;bottom:56px;margin:0;padding:6px;list-style:none;min-width:230px;background:#fbf8ef;border-radius:14px;box-shadow:0 14px 40px rgba(0,0,0,.35)}.tt ul[hidden]{display:none}"+
  ".tt li button{display:flex;gap:10px;align-items:center;width:100%;min-height:46px;padding:8px 12px;border:0;border-radius:10px;background:none;color:#14263f;font:inherit;font-weight:700;text-align:left;cursor:pointer}.tt li button:hover,.tt li button:focus-visible{background:#ece6d4;outline:none}"+
  ".sh-dlg{border:0;border-radius:18px;padding:0;width:min(440px,94vw);color:#14263f;background:#fbf8ef;box-shadow:0 20px 60px rgba(0,0,0,.4)}.sh-dlg::backdrop{background:rgba(0,0,0,.55)}"+
  ".sh-dlg form{padding:20px 22px;display:flex;flex-direction:column;gap:12px;font:16px/1.5 'Source Sans 3',system-ui,sans-serif}.sh-dlg h2{margin:0;font:800 1.3rem Sora,system-ui,sans-serif}"+
  ".sh-qr{background:#fff;border-radius:14px;padding:14px;display:grid;place-items:center}.sh-qr svg{width:220px;height:220px;max-width:100%}"+
  ".sh-url{font-weight:700;word-break:break-all;font-size:.95rem}.sh-row{display:flex;flex-wrap:wrap;gap:8px}.sh-row button{flex:1 1 120px;font:inherit;font-weight:700;min-height:46px;padding:0 14px;border-radius:12px;cursor:pointer;border:1px solid #16324F;background:#fff;color:#16324F}"+
  ".sh-row .pri{background:#16324F;color:#fff}.sh-note{margin:0;font-size:.9rem;color:#4d5d70}"+
  ".sh-dlg.big{width:100vw;max-width:100vw;height:100vh;max-height:100vh;border-radius:0}.sh-dlg.big form{height:100%;box-sizing:border-box;justify-content:center;align-items:center;text-align:center}.sh-dlg.big .sh-qr svg{width:min(70vh,86vw);height:min(70vh,86vw)}.sh-dlg.big .sh-url{font-size:1.6rem}.sh-dlg.big .sh-hide{display:none}"+
  ".fios-proj body{zoom:1.35}.fios-proj nav.nav,.fios-proj .nav,.fios-proj .topbar,.fios-proj header.site,.fios-proj .sitefoot,.fios-proj footer,.fios-proj .fb-fix,.fios-proj .totop,.fios-proj .tt,.fios-proj .skip,.fios-proj .mbtn{display:none!important}"+
  ".pj-b{position:fixed;top:10px;right:10px;z-index:90;display:flex;gap:8px}.pj-b .pj-i{background:#16324F;color:#fff}"+
  ".pj-x{font:700 16px 'Source Sans 3',system-ui,sans-serif;min-height:44px;padding:0 16px;border-radius:12px;border:0;background:#FFD166;color:#0B1A2B;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.3)}"+
  "@media print{.tt,.sh-dlg,.pj-b{display:none!important}}";
  document.head.appendChild(st);
  var w=document.createElement("div");w.className="tt";
  w.innerHTML='<button type="button" aria-expanded="false" aria-controls="tt-m">Teacher tools</button><ul id="tt-m" hidden>'+
    '<li><button type="button" data-a="share">📲 Share with class</button></li><li><button type="button" data-a="pin"></button></li><li><button type="button" data-a="proj">📽️ Projector mode</button></li><li><button type="button" data-a="timer">⏱️ Countdown timer</button></li><li><button type="button" data-a="picker">🎲 Random name picker</button></li></ul>';
  document.body.appendChild(w);
  var tb=w.firstChild,menu=w.querySelector("ul"),pinB=w.querySelector("[data-a=pin]");
  function here(){return location.href.replace(/[?&]as=\w+/,"")}
  function pinned(){return FIOS.pins().some(function(x){return x.u===here()})}
  function pinLabel(){pinB.textContent=pinned()?"⭐ Pinned (tap to unpin)":"☆ Pin to My classes"}
  function shut(){menu.hidden=true;tb.setAttribute("aria-expanded","false")}
  tb.onclick=function(){var o=menu.hidden;menu.hidden=!o;tb.setAttribute("aria-expanded",String(o));if(o){pinLabel();menu.querySelector("button").focus()}};
  document.addEventListener("click",function(e){if(!w.contains(e.target))shut()});
  document.addEventListener("keydown",function(e){if(e.key==="Escape"){shut();if(document.documentElement.classList.contains("fios-proj")&&!document.querySelector("dialog.ct[open]:not(.mini)"))proj(false)}});
  pinB.onclick=function(){var p=FIOS.pins(),u=here();
    if(pinned())p=p.filter(function(x){return x.u!==u});else{p.unshift({t:pageTitle(),c:courseOf(),u:u});p=p.slice(0,12)}
    FIOS.setPins(p);pinLabel()};
  w.querySelector("[data-a=proj]").onclick=function(){shut();proj(true)};
  ["timer","picker"].forEach(function(t){w.querySelector("[data-a="+t+"]").onclick=function(){shut();classroom(t)}});
  var px=null;
  function proj(on){document.documentElement.classList.toggle("fios-proj",on);
    if(on){px=document.createElement("div");px.className="pj-b";px.innerHTML='<button type="button" class="pj-x pj-i" aria-label="Countdown timer" title="Countdown timer">⏱️</button><button type="button" class="pj-x pj-i" aria-label="Random name picker" title="Random name picker">🎲</button><button type="button" class="pj-x">Exit projector mode</button>';
      var pb=px.children;pb[0].onclick=function(){classroom("timer")};pb[1].onclick=function(){classroom("picker")};pb[2].onclick=function(){proj(false)};document.body.appendChild(px);pb[2].focus();
      if(document.documentElement.requestFullscreen)document.documentElement.requestFullscreen().catch(function(){})}
    else{if(px)px.remove();px=null;if(document.fullscreenElement&&document.exitFullscreen)document.exitFullscreen().catch(function(){})}}
  document.addEventListener("fullscreenchange",function(){if(!document.fullscreenElement&&px)proj(false)});
  var d=null;
  w.querySelector("[data-a=share]").onclick=function(){shut();
    var url;try{var u=new URL(here());u.searchParams.set("as","student");url=u.toString()}catch(e){url=here()}
    if(!d){d=document.createElement("dialog");d.className="sh-dlg";d.setAttribute("aria-labelledby","sh-h");document.body.appendChild(d)}
    d.classList.remove("big");
    d.innerHTML='<form method="dialog"><h2 id="sh-h" class="sh-hide">Share with class</h2><p class="sh-note sh-hide">'+pageTitle().replace(/</g,"&lt;")+'</p>'+
      '<div class="sh-qr" aria-label="QR code for this page">Making the QR code…</div><div class="sh-url"></div>'+
      '<p class="sh-note sh-hide">Students scan the code or type the link. It opens in the student view, where answers, marking schemes and lesson plans are hidden. No student accounts needed.</p>'+
      '<div class="sh-row"><button type="button" class="pri" data-c>Copy link</button><button type="button" data-b>Show on the board</button><button type="button" data-x>Close</button></div><p class="sh-note" data-m aria-live="polite"></p></form>';
    d.querySelector(".sh-url").textContent=url.replace(/^https?:\/\//,"");
    d.querySelector("[data-x]").onclick=function(){d.close()};
    d.querySelector("[data-b]").onclick=function(){var b=d.classList.toggle("big");this.textContent=b?"Smaller":"Show on the board"};
    d.querySelector("[data-c]").onclick=function(){var m=d.querySelector("[data-m]");
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(url).then(function(){m.textContent="Link copied. Paste it into Google Classroom, Teams or an email."},function(){m.textContent="Copy did not work here. Select the link above and copy it."});else m.textContent="Select the link above and copy it."};
    if(d.showModal)d.showModal();else d.setAttribute("open","");
    function draw(){try{var q=qrcode(0,"M");q.addData(url);q.make();d.querySelector(".sh-qr").innerHTML=q.createSvgTag({cellSize:4,margin:2,scalable:true})}catch(e){d.querySelector(".sh-qr").textContent="The QR code could not be made. Use the link instead."}}
    if(window.qrcode)draw();else{var sc=document.createElement("script");sc.src=ROOT+"lib/qrcode.js";sc.onload=draw;sc.onerror=function(){d.querySelector(".sh-qr").textContent="The QR code could not be loaded. Use the link instead."};document.head.appendChild(sc)}
  };
}

/* 7. PowerPoints on phones and tablets */
function handheld(){var n=navigator,u=n.userAgent||"";return /Android|iPhone|iPad|iPod|Mobile/i.test(u)||(/Macintosh/.test(u)&&n.maxTouchPoints>1)} /* an iPad calls itself a Macintosh */
function slideTitle(a){
  var h=a.querySelector("b,strong,h3,h4"),t=((h||a).textContent||"").replace(/\s+/g," ").trim(),box=a.parentElement,i,x=null;
  if(/^(open|slides|lesson slides|(download )?powerpoint|download)$/i.test(t)){ /* "Slides" alone says little, so use the lesson's name from the same row or card */
    for(i=0;i<5&&box&&box!==document.body&&!x;i++,box=box.parentElement){x=box.tagName==="TR"?box.cells[0]:box.querySelector("h1,h2,h3,h4");if(x&&x.contains(a))x=null}
    t=(x?x.textContent:pageTitle()).replace(/\s+/g," ").trim()}
  return t.slice(0,90)}
function slidesOnPhone(){
  if(!ROOT||!handheld())return;
  document.addEventListener("click",function(e){
    if(e.defaultPrevented||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    var a=e.target.closest&&e.target.closest("a[href]");if(!a||!/\.pptx$/i.test(a.pathname)||a.href.indexOf(ROOT)!==0)return;
    e.preventDefault();e.stopPropagation();
    location.href=ROOT+"slides/?f="+encodeURIComponent(decodeURIComponent(a.href.split(/[?#]/)[0].slice(ROOT.length)))+"&t="+encodeURIComponent(slideTitle(a));
  },true);
}
/* the chapter pages say "PowerPoint, downloads" on a computer and "PowerPoint, opens here" on a phone */
if(handheld()){var hs=document.createElement("style");hs.textContent=".ppd{display:none}.ppo[hidden]{display:inline!important}";(document.head||document.documentElement).appendChild(hs)}

/* 8. seasonal looks. Each one starts two weeks before its day. The dates are worked out for every year, Easter included,
   so nothing here needs a yearly update. The artwork is in lib/season.js, which is fetched only while a look is on.
   To see a look at any time, add ?season=halloween (or any name below) to an address. It stays on in that tab until
   ?season=auto. Visitors can turn the looks off in the footer, and that is remembered on their device. */
var SEASONS=["newyear","brigid","patrick","easter","summer","halloween","christmas"],SK="fios-season";
function easterDay(y){ /* Easter Sunday as [month, day] (the standard Gregorian calculation) */
  var a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,g=Math.floor((8*b+13)/25),h=(19*a+b-d-g+15)%30,
    i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),n=h+l-7*m+114;
  return [Math.floor(n/31),n%31+1]}
function seasonOn(t){
  var y=t.getFullYear(),now=Date.UTC(y,t.getMonth(),t.getDate())/864e5;
  function day(m,d){return Date.UTC(y,m-1,d)/864e5}
  function within(a,b){return now>=a&&now<=b}
  var e=easterDay(y),E=day(e[0],e[1]),w=new Date(y,1,1).getDay(),feb=day(2,1),
    bh=w===5?feb:feb+(8-w)%7; /* St Brigid's bank holiday: the first Monday in February, or 1 February when that is a Friday */
  if(within(day(12,11),day(12,26)))return "christmas";
  if(within(day(12,27),day(12,31))||within(day(1,1),day(1,6)))return "newyear";
  if(within(feb-14,bh))return "brigid";
  if(within(day(3,3),day(3,17)))return "patrick"; /* checked before Easter, which can overlap it */
  if(within(E-14,E+1))return "easter"; /* to Easter Monday */
  if(within(day(6,1),day(8,20)))return "summer";
  if(within(day(10,17),day(10,31)))return "halloween";
  return ""}
function season(){
  var q=/[?&]season=(\w+)/.exec(location.search),p="";
  try{if(q){if(SEASONS.indexOf(q[1])>=0)sessionStorage.setItem(SK,q[1]);else sessionStorage.removeItem(SK)}p=sessionStorage.getItem(SK)||""}catch(e){if(q&&SEASONS.indexOf(q[1])>=0)p=q[1]}
  var s=p||seasonOn(new Date());if(!s)return;
  function load(){var c=document.createElement("script");c.src=ROOT+"lib/season.js";c.onload=function(){FIOSSeason.show(s)};document.head.appendChild(c)}
  var off=!p&&lget(SK,"")==="off",f=document.querySelector(".sitefoot,footer");
  if(!off)load();
  if(!f)return;
  var n=document.createElement("p"),b=document.createElement("button");n.style.cssText="margin:6px 0 0;font-size:.95rem";
  b.type="button";b.style.cssText="font:inherit;color:inherit;background:none;border:0;padding:10px 4px;min-height:44px;cursor:pointer;text-decoration:underline";
  function label(){b.textContent=off?"Turn on seasonal decorations":"Turn off seasonal decorations"}
  b.onclick=function(){off=!off;lset(SK,off?"off":null);label();
    if(!off)window.FIOSSeason?FIOSSeason.show(s):load();else if(window.FIOSSeason)FIOSSeason.hide()};
  label();n.appendChild(b);(f.querySelector(".wrap,.w,.fw")||f).appendChild(n);
}
FIOS.seasonOn=seasonOn;

ready(function(){season();slidesOnPhone();skip();titles();feedback();switcher();totop();studentView();track();viewNote();teacherTools()});
})();
