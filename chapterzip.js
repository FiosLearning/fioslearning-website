/* FIOS Learning: "Download whole chapter". Loaded after site.js on the four Leaving Cert course pages, jc/ and the jc-themes/ unit pages.
   Any <button data-zip> packs the files linked on the page into one zip, made in the browser, so there are no zip files to keep up to date.
   It packs only what the current view shows: in the student view, anything site.js hides (marking schemes, answer keys, lesson plans)
   is left out, and a link that site.js has not checked yet is left out too.
   A page can set window.FIOSZIP=function(){return {name:"...",files:[{path:"folder/file.pdf",get:function(){return Promise of a Uint8Array}}]}}
   when its files are not plain links (Junior Cycle makes its PDFs from pictures). */
(function(){
var FILE=/\.(pdf|pptx|docx)([?#]|$)/i;

function safe(s){ /* a name that Windows, Mac and Chromebooks all accept */
  s=String(s).replace(/\s+/g," ").replace(/\s*:\s*/g," - ").replace(/[\\\/]/g,"-").replace(/[*?"<>|\u0000-\u001f]/g,"").trim();
  if(s.length>80)s=s.slice(0,80).replace(/[\s,&-]+\S*$/,"");
  return s.replace(/[. ]+$/,"")||"File";
}
function txt(e){return e?e.textContent.replace(/\s+/g," ").trim():""}
function student(){return !!(window.FIOS&&FIOS.mode()==="student")}
function shown(a){return !a.closest(".fios-tonly")&&(!student()||a.hasAttribute("data-fm"))}

function getFile(url,again){
  return fetch(url).then(function(r){if(!r.ok)throw new Error(r.status);return r.arrayBuffer()}).then(function(b){return new Uint8Array(b)})
    .catch(function(e){if(again)throw e;return new Promise(function(f){setTimeout(f,800)}).then(function(){return getFile(url,true)})});
}
function linkFile(folder,a,name){
  var u=a.href,x=FILE.exec(u)[1].toLowerCase();
  return {path:folder+"/"+safe(name.replace(/\s*\((PDF|Word|PowerPoint)\)\s*$/i,""))+"."+x,get:function(){return getFile(u)}};
}

/* Leaving Cert chapter: one folder for each step on the page */
function lcChapter(){
  var out=[],i=0;
  [].forEach.call(document.querySelectorAll("#app section.stage"),function(s){
    var L=[].filter.call(s.querySelectorAll("a.tile[href]"),function(a){return FILE.test(a.href)&&shown(a)});if(!L.length)return;
    var h=s.querySelector("h3"),n=h.querySelector("i"),dir=(++i)+" "+safe(txt(h).slice(txt(n).length));
    L.forEach(function(a){out.push(linkFile(dir,a,txt(a.querySelector("b"))))});
  });
  var subj=document.title.split("·").pop().split("|")[0].replace(/FIOS Learning|Leaving Cert(ificate)?/g,"").trim();
  return {name:"FIOS "+subj+" "+txt(document.querySelector("#app .ban h2")).replace(/^Chapter (\d+):/,function(m,n){return "Ch "+("0"+n).slice(-2)}),files:out};
}
/* JC Science by Theme unit: a whole-unit folder, then one folder for each lesson */
function themeUnit(){
  var out=[];
  function add(dir,box){[].forEach.call(box.querySelectorAll("a.file[href]"),function(a){if(FILE.test(a.href)&&shown(a))out.push(linkFile(dir,a,txt(a.querySelector("b"))))})}
  add("00 Whole unit",document.querySelector(".side .files"));
  [].forEach.call(document.querySelectorAll("details.lc"),function(d){
    add("Lesson "+("0"+txt(d.querySelector("summary .n"))).slice(-2)+" "+safe(txt(d.querySelector("summary .h b"))),d.querySelector(".lfiles")||d)});
  var n=/unit-(\d+)/.exec(location.pathname);
  return {name:"FIOS JC Science Unit "+(n?n[1]:"")+" "+txt(document.querySelector("h1")),files:out};
}

/* a plain zip with no extra compression: PDFs and Office files are compressed already */
var T=null;
function crc(b){
  if(!T){T=new Uint32Array(256);for(var n=0;n<256;n++){var c=n;for(var k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;T[n]=c}}
  var r=-1;for(var i=0;i<b.length;i++)r=T[(r^b[i])&255]^(r>>>8);return (r^-1)>>>0;
}
function zip(list){
  var enc=new TextEncoder(),parts=[],dir=[],at=0,dirLen=0,d=new Date();
  var tm=d.getHours()<<11|d.getMinutes()<<5|d.getSeconds()>>1,dt=(d.getFullYear()-1980)<<9|(d.getMonth()+1)<<5|d.getDate();
  list.forEach(function(f){
    var nm=enc.encode(f.path),c=crc(f.data),n=f.data.length;
    var h=new DataView(new ArrayBuffer(30)),e=new DataView(new ArrayBuffer(46));
    h.setUint32(0,0x04034b50,true);e.setUint32(0,0x02014b50,true);e.setUint16(4,20,true);
    [[h,4],[e,6]].forEach(function(x){var v=x[0],o=x[1]; /* version, UTF-8 names, stored, time, date, crc, sizes, name length */
      v.setUint16(o,20,true);v.setUint16(o+2,0x0800,true);v.setUint16(o+6,tm,true);v.setUint16(o+8,dt,true);
      v.setUint32(o+10,c,true);v.setUint32(o+14,n,true);v.setUint32(o+18,n,true);v.setUint16(o+22,nm.length,true)});
    e.setUint32(42,at,true);
    parts.push(h.buffer,nm,f.data);dir.push(e.buffer,nm);at+=30+nm.length+n;dirLen+=46+nm.length;
  });
  var z=new DataView(new ArrayBuffer(22));z.setUint32(0,0x06054b50,true);z.setUint16(8,list.length,true);z.setUint16(10,list.length,true);
  z.setUint32(12,dirLen,true);z.setUint32(16,at,true);
  return new Blob(parts.concat(dir,[z.buffer]),{type:"application/zip"});
}

function unique(files){
  var seen={};files.forEach(function(f){var p=f.path,k=2;while(seen[p.toLowerCase()])p=f.path.replace(/(\.\w+)$/," ("+(k++)+")$1");seen[p.toLowerCase()]=1;f.path=p});return files;
}
function size(n){return n<1e6?Math.max(1,Math.round(n/1e3))+" KB":(n/1e6).toFixed(1)+" MB"}

function run(B){
  if(B.getAttribute("aria-disabled")==="true")return;
  var S=B.parentNode.querySelector(".cz-s");
  if(!S){S=document.createElement("span");S.className="cz-s";S.setAttribute("role","status");B.insertAdjacentElement("afterend",S)}
  var label=B.getAttribute("data-label")||B.textContent;B.setAttribute("data-label",label);
  function end(m){B.removeAttribute("aria-disabled");B.textContent=label;S.textContent=m}
  var P;try{P=window.FIOSZIP?window.FIOSZIP():document.querySelector("details.lc")?themeUnit():lcChapter()}catch(e){P=null}
  if(!P||!P.files.length)return end("No files were found to download. Please refresh the page and try again.");
  var F=unique(P.files),i=0,done=0;
  B.setAttribute("aria-disabled","true");S.textContent="Getting "+F.length+" files…";
  function step(){B.textContent="⏳ "+done+" of "+F.length+" files"}
  function next(){if(i>=F.length)return Promise.resolve();var f=F[i++];
    return f.get().then(function(b){f.data=b;done++;step();return next()},function(){i=F.length;throw f})}
  step();
  Promise.all([next(),next(),next(),next()]).then(function(){
    var b=zip(F),u=URL.createObjectURL(b),a=document.createElement("a");
    a.href=u;a.download=safe(P.name)+".zip";document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},60000);
    end("Downloaded "+F.length+" files in one zip ("+size(b.size)+"). Open it from your Downloads folder.");
  }).catch(function(f){end((f&&f.path?"“"+f.path.split("/").pop()+"” could not be downloaded":"The zip could not be made")+", so nothing was saved. Check your connection and try again.")});
}

var st=document.createElement("style");
st.textContent=".cz-s{display:block;flex-basis:100%;margin-bottom:8px;font-size:.95rem;color:var(--muted)}.cz-s:empty{display:none}[data-zip][aria-disabled=true]{opacity:.75;cursor:progress}@media print{[data-zip],.cz-s{display:none!important}}";
document.head.appendChild(st);
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-zip]");if(b)run(b)});
})();
