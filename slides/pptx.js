/* FIOS Learning: draws a .pptx file as web page slides, with nothing sent to any other site.
   FIOSPptx.open(Uint8Array) gives {w,h,count,slide(i)}; slide(i) gives {el,steps,triggers,start,showAll}.
   It covers what the FIOS PowerPoints use: shapes, text, pictures, tables, bar and line charts, links, sounds,
   click-to-reveal and moving shapes. If a new kind of thing is added to the PowerPoints (a gradient, a pie chart,
   SmartArt), add it here too. Sizes are worked out in CSS pixels: 9525 EMU = 1px. */
window.FIOSPptx=(function(){
"use strict";
var E=9525,PT=4/3,SVG="http://www.w3.org/2000/svg";
var LINE={"calibri":1.22,"impact":1.22,"arial black":1.41,"arial":1.15,"georgia":1.136,"courier new":1.133};
var FONT={"calibri":'Calibri,"FIOS Calibri",Carlito,sans-serif',"impact":'Impact,"FIOS Impact",sans-serif',"arial black":'"Arial Black","FIOS Arial Black",sans-serif',
  "arial":"Arial,Helvetica,sans-serif","georgia":"Georgia,serif","courier new":'"Courier New",Courier,monospace'};

/* small XML helpers: names are matched without their prefix */
function kids(n,name){var o=[];if(n)for(var c=n.firstElementChild;c;c=c.nextElementSibling)if(!name||c.localName===name)o.push(c);return o}
function kid(n){for(var i=1;n&&i<arguments.length;i++){var c=n.firstElementChild;while(c&&c.localName!==arguments[i])c=c.nextElementSibling;n=c}return n||null}
function deep(n,name){return n?[].slice.call(n.getElementsByTagNameNS("*",name)):[]}
function at(n,a,d){var v=n&&n.getAttribute(a);return v==null||v===""?d:v}
function num(n,a,d){var v=parseFloat(at(n,a,""));return isNaN(v)?d:v}
function rid(n,a){return n&&(n.getAttributeNS("http://schemas.openxmlformats.org/officeDocument/2006/relationships",a)||n.getAttribute("r:"+a))}
function yes(v){return v==="1"||v==="true"}
function mk(tag,cls,st){var e=document.createElement(tag);if(cls)e.className=cls;if(st)for(var k in st)e.style[k]=st[k];return e}
function sv(tag,a,txt){var e=document.createElementNS(SVG,tag);for(var k in a)if(a[k]!=null)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;return e}

/* colours */
function rgb(h){return [0,2,4].map(function(i){return parseInt(h.substr(i,2),16)})}
function hsl(c){var r=c[0]/255,g=c[1]/255,b=c[2]/255,x=Math.max(r,g,b),n=Math.min(r,g,b),l=(x+n)/2,d=x-n,h=0,s=0;
  if(d){s=l>.5?d/(2-x-n):d/(x+n);h=x===r?(g-b)/d+(g<b?6:0):x===g?(b-r)/d+2:(r-g)/d+4;h/=6}return [h,s,l]}
function unhsl(a){var h=a[0],s=a[1],l=a[2];if(!s)return [l*255,l*255,l*255];var q=l<.5?l*(1+s):l+s-l*s,p=2*l-q;
  return [h+1/3,h,h-1/3].map(function(t){t=(t+1)%1;return 255*(t<1/6?p+(q-p)*6*t:t<.5?q:t<2/3?p+(q-p)*(2/3-t)*6:p)})}
var NAMED={white:"FFFFFF",black:"000000",red:"FF0000",green:"008000",blue:"0000FF",yellow:"FFFF00"};
function colour(n,cx,ph){ /* n is a parent such as solidFill; ph is the colour that "phClr" stands for */
  var c=n&&n.firstElementChild;if(!c)return null;var h;
  if(c.localName==="srgbClr")h=at(c,"val","000000");
  else if(c.localName==="sysClr")h=at(c,"lastClr","000000");
  else if(c.localName==="prstClr")h=NAMED[at(c,"val")]||"000000";
  else if(c.localName==="schemeClr"){var v=at(c,"val");if(v==="phClr"){if(!ph)return null;h=ph}else h=cx.theme.col[cx.map[v]||v]||"000000"}
  else return null;
  if(typeof h!=="string")return h;
  var r=rgb(h),a=1;
  kids(c).forEach(function(m){var v=num(m,"val",100000)/1e5,k=m.localName,t;
    if(k==="alpha")a=v;
    else if(k==="tint")r=r.map(function(x){return x*v+255*(1-v)});
    else if(k==="shade")r=r.map(function(x){return x*v});
    else if(k==="lumMod"||k==="lumOff"){t=hsl(r);t[2]=Math.min(1,Math.max(0,k==="lumMod"?t[2]*v:t[2]+v));r=unhsl(t)}});
  return "rgba("+r.map(Math.round).join(",")+","+a+")";
}
/* undefined = nothing said, null = no fill */
function fill(p,cx){var k=kids(p);for(var i=0;i<k.length;i++){var n=k[i].localName;
  if(n==="noFill")return null;if(n==="solidFill")return colour(k[i],cx);
  if(n==="gradFill")return colour(kid(k[i],"gsLst","gs"),cx)}}

/* zip parts */
function Pack(bytes){
  var z=fflate.unzipSync(bytes),docs={},urls={};
  this.has=function(p){return !!z[p]};
  this.xml=function(p){if(!(p in docs)){docs[p]=null;if(z[p]){var d=new DOMParser().parseFromString(fflate.strFromU8(z[p]),"application/xml");docs[p]=d.documentElement}}return docs[p]};
  this.rels=function(p){var i=p.lastIndexOf("/"),dir=p.slice(0,i+1),o={};
    kids(this.xml(dir+"_rels/"+p.slice(i+1)+".rels")).forEach(function(r){var t=at(r,"Target","");
      if(at(r,"TargetMode")!=="External"){var s=t.charAt(0)==="/"?[]:dir.split("/").slice(0,-1);t.split("/").forEach(function(x){if(x==="..")s.pop();else if(x&&x!==".")s.push(x)});t=s.join("/")}
      o[at(r,"Id")]={t:t,type:at(r,"Type","").split("/").pop(),ext:at(r,"TargetMode")==="External"}});return o};
  this.url=function(p){if(!urls[p]&&z[p]){var e=p.split(".").pop().toLowerCase(),T={png:"image/png",jpg:"image/jpeg",jpeg:"image/jpeg",gif:"image/gif",svg:"image/svg+xml",webp:"image/webp",mp3:"audio/mpeg",wav:"audio/wav",m4a:"audio/mp4"};
    urls[p]=URL.createObjectURL(new Blob([z[p]],{type:T[e]||"application/octet-stream"}))}return urls[p]||""};
}
function relOf(rels,type){for(var k in rels)if(rels[k].type===type)return rels[k].t}

/* outlines, as SVG paths in a w by h box */
function poly(p){return "M"+p.map(function(a){return a[0]+" "+a[1]}).join("L")+"Z"}
function geom(pr,w,h){
  var g=kid(pr,"prstGeom"),t=at(g,"prst","rect"),adj={};
  kids(kid(g,"avLst"),"gd").forEach(function(d){adj[at(d,"name")]=parseFloat(at(d,"fmla","val 0").split(" ")[1])/1e5});
  function A(n,d){return n in adj?adj[n]:d}
  var m=Math.min(w,h),r,x,y,i,p,c=kid(pr,"custGeom");
  if(c){var out="";kids(kid(c,"pathLst"),"path").forEach(function(q){var sx=w/(num(q,"w",0)||w*E)/1,sy=h/(num(q,"h",0)||h*E)/1;
      function P(n){return kids(n,"pt").map(function(a){return num(a,"x",0)*sx+" "+num(a,"y",0)*sy}).join(" ")}
      kids(q).forEach(function(n){var L={moveTo:"M",lnTo:"L",cubicBezTo:"C",quadBezTo:"Q",close:"Z"}[n.localName];if(L)out+=L+P(n)})});return {d:out}}
  function ell(){return "M0 "+h/2+"A"+w/2+" "+h/2+" 0 1 1 "+w+" "+h/2+"A"+w/2+" "+h/2+" 0 1 1 0 "+h/2+"Z"}
  function star(n,q){p=[];for(i=0;i<n*2;i++){var a=-Math.PI/2+i*Math.PI/n,k=i%2?q:1;p.push([w/2+Math.cos(a)*w/2*k,h/2+Math.sin(a)*h/2*k])}
    if(n===5){var ys=p.map(function(a){return a[1]}),xs=p.map(function(a){return a[0]}),y0=Math.min.apply(0,ys),y1=Math.max.apply(0,ys),x0=Math.min.apply(0,xs),x1=Math.max.apply(0,xs);p=p.map(function(a){return [(a[0]-x0)/(x1-x0)*w,(a[1]-y0)/(y1-y0)*h]})}return poly(p)}
  switch(t){
    case "roundRect":r=Math.min(A("adj",.16667),.5)*m;
      return {r:r,d:"M"+r+" 0H"+(w-r)+"A"+r+" "+r+" 0 0 1 "+w+" "+r+"V"+(h-r)+"A"+r+" "+r+" 0 0 1 "+(w-r)+" "+h+"H"+r+"A"+r+" "+r+" 0 0 1 0 "+(h-r)+"V"+r+"A"+r+" "+r+" 0 0 1 "+r+" 0Z"};
    case "ellipse":return {r:"50%",d:ell()};
    case "line":case "straightConnector1":return {line:1,d:"M0 0L"+w+" "+h};
    case "triangle":x=A("adj",.5)*w;return {d:poly([[x,0],[w,h],[0,h]])};
    case "parallelogram":x=A("adj",.25)*m;return {d:poly([[x,0],[w,0],[w-x,h],[0,h]])};
    case "chevron":x=A("adj",.5)*m;return {d:poly([[0,0],[w-x,0],[w,h/2],[w-x,h],[0,h],[x,h/2]])};
    case "homePlate":x=A("adj",.5)*m;return {d:poly([[0,0],[w-x,0],[w,h/2],[w-x,h],[0,h]])};
    case "rightArrow":case "leftArrow":x=A("adj2",.5)*m;y=h*(1-A("adj1",.5))/2;p=[[0,y],[w-x,y],[w-x,0],[w,h/2],[w-x,h],[w-x,h-y],[0,h-y]];
      return {d:poly(t==="leftArrow"?p.map(function(a){return [w-a[0],a[1]]}):p)};
    case "downArrow":case "upArrow":y=A("adj2",.5)*m;x=w*(1-A("adj1",.5))/2;p=[[x,0],[x,h-y],[0,h-y],[w/2,h],[w,h-y],[w-x,h-y],[w-x,0]];
      return {d:poly(t==="upArrow"?p.map(function(a){return [a[0],h-a[1]]}):p)};
    case "star5":return {d:star(5,A("adj",.19098)*2)};
    case "star4":return {d:star(4,A("adj",.125)*2)};
    case "teardrop":return {d:"M0 "+h/2+"A"+w/2+" "+h/2+" 0 0 1 "+w/2+" 0Q"+w*.75+" 0 "+w+" 0Q"+w+" "+h*.25+" "+w+" "+h/2+"A"+w/2+" "+h/2+" 0 0 1 0 "+h/2+"Z"};
    case "mathMultiply":var k=A("adj1",.2352)*m/2,a=Math.atan2(h,w),s=Math.sin(a),o=Math.cos(a),L=Math.sqrt(w*w+h*h)*.5*.65;
      function R(q){return "M"+[[-L,-k],[L,-k],[L,k],[-L,k]].map(function(v){return (w/2+v[0]*o-v[1]*s*q)+" "+(h/2+v[0]*s*q+v[1]*o)}).join("L")+"Z"}return {d:R(1)+R(-1)};
    default:return {d:"M0 0H"+w+"V"+h+"H0Z",r:0,rect:1}}
}
function lineOf(pr,style,cx){ /* {c,w,dash} or null */
  var ln=kid(pr,"ln"),c=ln?fill(ln,cx):undefined,ref=kid(style,"lnRef"),w=num(ln,"w",0);
  if(c===undefined&&ref&&num(ref,"idx",0)>0){c=colour(ref,cx);if(!w)w=cx.theme.ln[num(ref,"idx",1)-1]||9525}
  if(!c)return null;
  var d=at(kid(ln,"prstDash"),"val","solid"),px=(w||9525)/E,D={dash:[4,3],sysDash:[3,1],dot:[1,3],sysDot:[1,1],lgDash:[8,3],dashDot:[4,3,1,3]}[d];
  return {c:c,w:px,dash:D?D.map(function(x){return x*px}).join(" "):null,head:kid(ln,"headEnd"),tail:kid(ln,"tailEnd")};
}
function shadow(pr,cx){var s=kid(pr,"effectLst","outerShdw");if(!s)return "";
  var a=num(s,"dir",0)/60000*Math.PI/180,d=num(s,"dist",0)/E;return "drop-shadow("+(Math.cos(a)*d).toFixed(1)+"px "+(Math.sin(a)*d).toFixed(1)+"px "+(num(s,"blurRad",0)/E/2).toFixed(1)+"px "+colour(s,cx)+")"}

/* text: each level of defaults is a list of nodes, nearest first */
function pick(list,f){for(var i=0;i<list.length;i++){var v=f(list[i]);if(v!==undefined&&v!==null&&v!=="")return v}}
function face(n,cx){var l=at(kid(n,"latin"),"typeface");if(!l)return;if(l==="+mj-lt")l=cx.theme.major;if(l==="+mn-lt")l=cx.theme.minor;return l}
function run(txt,rp,chain,cx,base){
  var L=[rp].concat(chain),s=mk("span"),f=pick(L,function(n){return face(n,cx)})||cx.theme.minor,k=f.toLowerCase();
  var sz=pick(L,function(n){return at(n,"sz")})||1800,c=pick(L,function(n){return fill(n,cx)||undefined})||base,bl=num(rp,"baseline",0);
  var lk=kid(rp,"hlinkClick");
  s.style.fontFamily=FONT[k]||'"'+f.replace(/["\\]/g,"")+'",sans-serif';
  s.style.fontSize=(sz/100*PT*(bl?.66:1)*cx.shrink).toFixed(2)+"px";
  s.style.fontWeight=yes(pick(L,function(n){return at(n,"b")}))&&k!=="arial black"&&k!=="impact"?"700":"400";
  if(yes(pick(L,function(n){return at(n,"i")})))s.style.fontStyle="italic";
  if(lk&&rid(lk,"id"))c="#"+(cx.theme.col[cx.map.hlink||"hlink"]||"0563C1");
  s.style.color=c||"#000";
  var u=at(rp,"u"),st=at(rp,"strike"),deco=(u&&u!=="none"||lk&&rid(lk,"id")?"underline ":"")+(st&&st!=="noStrike"?"line-through":"");if(deco)s.style.textDecoration=deco.trim();
  if(bl){s.style.position="relative";s.style.top=-bl/1e5+"em"}
  if(pick(L,function(n){return at(n,"cap")})==="all")s.style.textTransform="uppercase";
  s.textContent=txt;s._sz=sz/100*PT*cx.shrink;s._lh=LINE[k]||1.2;
  if(lk)link(s,lk,cx);
  return s;
}
function alpha(n,t){var s="";if(/^alpha/.test(t)){while(n>0){n--;s=String.fromCharCode(97+n%26)+s;n=Math.floor(n/26)}if(/^alphaUc/.test(t))s=s.toUpperCase()}
  else if(/^roman/.test(t)){[[10,"x"],[9,"ix"],[5,"v"],[4,"iv"],[1,"i"]].forEach(function(r){while(n>=r[0]){s+=r[1];n-=r[0]}});if(/^romanUc/.test(t))s=s.toUpperCase()}else s=String(n);
  return /ParenBoth$/.test(t)?"("+s+")":/ParenR$/.test(t)?s+")":/Plain$/.test(t)?s:s+"."}
function text(body,cx,lists,base,align){ /* lists: lstStyle-like nodes, nearest first */
  var box=document.createDocumentFragment(),cnt={},first=true;
  kids(body,"p").forEach(function(p){
    var pp=kid(p,"pPr"),lvl=num(pp,"lvl",0),chain=[pp].concat(lists.map(function(l){return kid(l,"lvl"+(lvl+1)+"pPr")||kid(l,"defPPr")})).filter(Boolean),rc=chain.map(function(n){return kid(n,"defRPr")}).filter(Boolean);
    var d=mk("div","p"),mar=+(pick(chain,function(n){return at(n,"marL")})||0)/E,ind=+(pick(chain,function(n){return at(n,"indent")})||0)/E;
    var al=pick(chain,function(n){return at(n,"algn")})||align||"l";d.style.textAlign={l:"left",ctr:"center",r:"right",just:"justify"}[al]||"left";
    d._al=al;
    var runs=[],max=0,lh=1.2;
    kids(p).forEach(function(r){var n=r.localName;
      if(n==="br"){runs.push(document.createElement("br"));return}
      if(n!=="r"&&n!=="fld")return;
      var t=(kid(r,"t")||{textContent:""}).textContent;if(n==="fld"&&at(r,"type")==="slidenum")t=String(cx.no);
      var s=run(t,kid(r,"rPr"),rc,cx,base);runs.push(s);if(s._sz>max){max=s._sz;lh=s._lh}});
    var blank=!max;if(blank){var e=run("\u200b",kid(p,"endParaRPr"),rc,cx,base);max=e._sz;lh=e._lh;runs.push(e)}
    var sp=pick(chain,function(n){return kid(n,"lnSpc")}),pct=num(kid(sp,"spcPct"),"val",0),pts=num(kid(sp,"spcPts"),"val",0);
    d.style.fontSize=max.toFixed(2)+"px";d.style.lineHeight=pts?pts/100*PT+"px":(max*lh*(pct?pct/1e5:1)).toFixed(2)+"px";
    runs.forEach(function(s){if(s.style)s.style.lineHeight="1"});
    function gap(k){var g=pick(chain,function(n){return kid(n,k)});return g?num(kid(g,"spcPts"),"val",0)/100*PT*cx.shrink+num(kid(g,"spcPct"),"val",0)/1e5*max*lh:0}
    if(!first)d.style.marginTop=gap("spcBef").toFixed(1)+"px";d.style.marginBottom=gap("spcAft").toFixed(1)+"px";first=false;
    var bu=pick(chain,function(n){return kid(n,"buNone")||kid(n,"buChar")||kid(n,"buAutoNum")}),b=null;
    if(bu&&bu.localName!=="buNone"&&!blank){
      if(bu.localName==="buChar")b=at(bu,"char","•");else{cnt[lvl]=cnt[lvl]==null?num(bu,"startAt",1):cnt[lvl]+1;b=alpha(cnt[lvl],at(bu,"type",""))}}
    if(!bu||bu.localName!=="buAutoNum")delete cnt[lvl];
    if(mar)d.style.paddingLeft=mar+"px";if(ind)d.style.textIndent=ind+"px";
    if(b!=null){var s0=runs[0]&&runs[0].style?runs[0].style:{},bs=mk("span","bu"),bc=pick(chain,function(n){var c=kid(n,"buClr");return c?colour(c,cx):undefined}),bz=pick(chain,function(n){var z=kid(n,"buSzPct");return z?num(z,"val",1e5)/1e5:undefined})||1;
      bs.textContent=b;bs.style.minWidth=Math.max(0,-ind)+"px";bs.style.color=bc||s0.color||"";bs.style.fontFamily=s0.fontFamily||"";bs.style.fontWeight=bu.localName==="buAutoNum"?s0.fontWeight||"":"";if(bz!==1)bs.style.fontSize=bz+"em";bs.style.lineHeight="1";d.appendChild(bs)}
    runs.forEach(function(s){d.appendChild(s)});box.appendChild(d)});
  if(box.lastChild)box.lastChild.style.marginBottom="0"; /* space after the last line does not count */
  return box;
}
function link(el,h,cx){
  var act=at(h,"action",""),r=cx.rels[rid(h,"id")],go=null;
  if(/hlinksldjump/.test(act)&&r)go={slide:cx.deck.paths.indexOf(r.t)};
  else if(/hlinkshowjump/.test(act))go={jump:(/jump=(\w+)/.exec(act)||[])[1]};
  else if(r&&r.ext&&/^(https?:|mailto:)/i.test(r.t))go={url:r.t};
  if(!go||go.slide===-1)return;
  el._go=go;el.classList.add("tap");el.setAttribute("role","link");el.tabIndex=0;
}

/* tables */
var MED="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}",GRID="{5940675A-B579-460E-94D1-54222C63F5DA}";
function table(tb,cx){
  var pr=kid(tb,"tblPr"),id=(kid(pr,"tableStyleId")||{}).textContent,med=id===MED,grid=id===GRID,head=yes(at(pr,"firstRow")),band=yes(at(pr,"bandRow"));
  var cols=kids(kid(tb,"tblGrid"),"gridCol").map(function(c){return num(c,"w",0)/E}),T=mk("table",0,{width:cols.reduce(function(a,b){return a+b},0)+"px"}),cg=mk("colgroup");
  cols.forEach(function(w){cg.appendChild(mk("col",0,{width:w+"px"}))});T.appendChild(cg);
  var B=mk("tbody");T.appendChild(B);
  function acc(p){var c=rgb(cx.theme.col.accent1||"4472C4");return "rgb("+c.map(function(x){return Math.round(x*p+255*(1-p))}).join(",")+")"}
  kids(tb,"tr").forEach(function(tr,ri){
    var R=mk("tr",0,{height:num(tr,"h",0)/E+"px"}),H=head&&ri===0;B.appendChild(R);
    kids(tr,"tc").forEach(function(tc){
      if(yes(at(tc,"hMerge"))||yes(at(tc,"vMerge")))return;
      var cp=kid(tc,"tcPr"),D=mk("td"),f=fill(cp,cx),gs=num(tc,"gridSpan",1),rs=num(tc,"rowSpan",1);
      if(gs>1)D.colSpan=gs;if(rs>1)D.rowSpan=rs;
      if(f===undefined&&med)f=H?acc(1):band&&(ri-(head?1:0))%2===0?acc(.4):acc(.2);
      if(f)D.style.background=f;
      D.style.padding=[["marT",45720],["marR",91440],["marB",45720],["marL",91440]].map(function(m){return num(cp,m[0],m[1])/E+"px"}).join(" ");
      D.style.verticalAlign={ctr:"middle",b:"bottom"}[at(cp,"anchor")]||"top";
      if(med)D.style.border="1px solid #fff";if(grid)D.style.border="1px solid "+(cx.theme.col[cx.map.tx1]?"#"+cx.theme.col[cx.map.tx1]:"#000");
      [["lnL","Left"],["lnR","Right"],["lnT","Top"],["lnB","Bottom"]].forEach(function(b){var l=kid(cp,b[0]);if(!l)return;var c=fill(l,cx);if(c===null)D.style["border"+b[1]]="0";else if(c)D.style["border"+b[1]]=Math.max(1,num(l,"w",12700)/E)+"px solid "+c});
      var base=H&&med?"#"+cx.theme.col[cx.map.bg1||"lt1"]:"#"+(cx.theme.col[cx.map.tx1||"dk1"]||"000000");
      var bx=mk("div");bx.appendChild(text(kid(tc,"txBody"),cx,[cx.deck.defText],base));
      if(H&&med)[].forEach.call(bx.querySelectorAll("span"),function(s,i){s.style.fontWeight="700"});
      D.appendChild(bx);R.appendChild(D)})});
  return T;
}

/* bar and line charts */
function chart(x,cx,w,h){
  var S=sv("svg",{viewBox:"0 0 "+w+" "+h}),pa=deep(x,"plotArea")[0],tx1="#"+(cx.theme.col[cx.map.tx1||"dk1"]||"000");
  if(!pa)return S;
  function tp(n,d){var r=deep(n,"rPr")[0]||deep(n,"defRPr")[0]||null;return {sz:num(r,"sz",d*100)/100*PT,c:r&&fill(r,cx)||tx1,b:yes(at(r,"b"))?700:400}}
  function say(t,px,py,s,o){S.appendChild(sv("text",Object.assign({x:px,y:py,"font-size":s.sz,fill:s.c,"font-weight":s.b,"font-family":FONT.calibri,"text-anchor":"middle"},o||{}),t))}
  function ttl(n){var r=kid(n,"tx");return r?deep(r,"t").map(function(t){return t.textContent}).join(""):""}
  var types=kids(pa).filter(function(n){return /^(bar|line)Chart$/.test(n.localName)});if(!types.length)throw new Error("chart type");
  var ser=[];types.forEach(function(t){kids(t,"ser").forEach(function(s){function pts(n){var o=[];deep(n,"pt").forEach(function(p){o[num(p,"idx",0)]=kid(p,"v").textContent});return o}
    var sp=kid(s,"spPr"),bar=t.localName==="barChart",i=ser.length,acc="#"+cx.theme.col["accent"+(i%6+1)];
    ser.push({bar:bar,hz:at(kid(t,"barDir"),"val")==="bar",stack:/tacked/.test(at(kid(t,"grouping"),"val","")),gap:num(kid(t,"gapWidth"),"val",150)/100,name:pts(kid(s,"tx"))[0]||"",cat:pts(kid(s,"cat")),val:pts(kid(s,"val")).map(Number),
      c:(bar?fill(sp,cx):fill(kid(sp,"ln"),cx))||acc,lw:num(kid(sp,"ln"),"w",28575)/E,dash:at(kid(sp,"ln","prstDash"),"val","solid")!=="solid",mark:at(kid(s,"marker","symbol"),"val","none")!=="none"?num(kid(s,"marker","size"),"val",5)*PT:0,
      dp:kids(s,"dPt").reduce(function(o,d){var c=fill(kid(d,"spPr"),cx);if(c)o[num(kid(d,"idx"),"val",0)]=c;return o},{}),
      lab:yes(at(kid(s,"dLbls","showVal")||kid(t,"dLbls","showVal"),"val")),ls:tp(kid(s,"dLbls")||kid(t,"dLbls"),12)})})});
  var ca=kid(pa,"catAx"),va=kid(pa,"valAx"),sc=kid(va,"scaling"),all=[].concat.apply([],ser.map(function(s){return s.val.filter(isFinite)}));
  var n=Math.max.apply(0,ser.map(function(s){return Math.max(s.cat.length,s.val.length)})),cats=ser[0].cat,hz=ser[0].hz;
  if(ser[0].stack)for(var q=0;q<n;q++)all.push(ser.reduce(function(a,s){return a+(s.val[q]||0)},0));
  var hi=num(kid(sc,"max"),"val",NaN),lo=num(kid(sc,"min"),"val",NaN),step=num(kid(va,"majorUnit"),"val",NaN);
  var mx=isNaN(hi)?Math.max.apply(0,all)*1.05:hi,mn=isNaN(lo)?Math.min(0,Math.min.apply(0,all)):lo;
  if(isNaN(step)||!step){var g=(mx-mn)/5,m=Math.pow(10,Math.floor(Math.log(g)/Math.LN10));step=[1,2,5,10].filter(function(k){return k*m>=g})[0]*m}
  if(isNaN(hi))mx=Math.ceil(mx/step)*step;
  var cs=tp(kid(ca,"txPr"),14),vs=tp(kid(va,"txPr"),14),ct=ttl(kid(ca,"title")),vt=ttl(kid(va,"title")),cts=tp(kid(ca,"title"),14),vts=tp(kid(va,"title"),14);
  var fmt=at(kid(va,"numFmt"),"formatCode",""),lg=kid(deep(x,"chart")[0],"legend"),lgS=tp(lg,14),mt=kid(deep(x,"chart")[0],"title"),mts=tp(mt,18),mtt=ttl(mt);
  function F(v){v=+v.toFixed(6);var s=/#,##0/.test(fmt)?v.toLocaleString("en-IE"):String(v);return /%/.test(fmt)?Math.round(v*100)+"%":s}
  var ticks=[];for(var v=mn;v<=mx+step/1e6;v+=step)ticks.push(v);
  function wide(t,s){return String(t).length*s.sz*.5}
  var catW=Math.max.apply(0,cats.map(function(c){return wide(c,cs)})),valW=Math.max.apply(0,ticks.map(function(t){return wide(F(t),vs)}));
  var lt=hz?ct:vt,lts=hz?cts:vts,bt=hz?vt:ct,bts=hz?vts:cts,l=(hz?Math.min(catW,w*.35):valW)+14+(lt?lts.sz*1.5:0),top=10+(mtt?mts.sz*1.6:0),right=w-14,lp=at(kid(lg,"legendPos"),"val","r");
  var slot,rows,bs=hz?vs:cs;
  if(lg&&lp==="r")right-=Math.max.apply(0,ser.map(function(s){return wide(s.name,lgS)}))+34;
  slot=(right-l)/n;
  function wrap(t,max,s){var o=[""];String(t).split(/\s+/).forEach(function(k){var u=o[o.length-1];if(u&&wide(u+" "+k,s)>max)o.push(k);else o[o.length-1]=u?u+" "+k:k});return o}
  rows=hz?1:Math.max.apply(0,cats.map(function(c){return wrap(c||"",slot-4,cs).length}));
  var bot=h-8-rows*bs.sz*1.15-6-(bt?bts.sz*1.5:0)-(lg&&lp==="b"?lgS.sz*1.7:0);if(lg&&lp==="t")top+=lgS.sz*1.7;
  function V(v){return hz?l+(v-mn)/(mx-mn)*(right-l):bot-(v-mn)/(mx-mn)*(bot-top)}
  var gl=kid(va,"majorGridlines"),glc=gl&&(fill(kid(gl,"spPr","ln"),cx)||"#d0d0d0"),off=yes(at(kid(va,"delete"),"val"));
  ticks.forEach(function(t){var p=V(t);if(gl)S.appendChild(sv("path",{d:hz?"M"+p+" "+top+"V"+bot:"M"+l+" "+p+"H"+right,stroke:glc,"stroke-width":1.2}));
    if(!off)hz?say(F(t),p,bot+vs.sz*1.2,vs):say(F(t),l-8,p+vs.sz*.34,vs,{"text-anchor":"end"})});
  S.appendChild(sv("path",{d:"M"+l+" "+top+"V"+bot+"H"+right,fill:"none",stroke:"#888","stroke-width":1.3}));
  var cw=hz?(bot-top)/n:slot,bars=ser.filter(function(s){return s.bar}),stack=bars.length&&bars[0].stack,per=stack?1:bars.length,rev=hz&&at(kid(ca,"scaling","orientation"),"val")==="maxMin";
  function mid(i){return hz?(rev?top+cw*(i+.5):bot-cw*(i+.5)):l+cw*(i+.5)}
  cats.forEach(function(c,i){if(hz){var L=wrap(c,l-(lt?lts.sz*1.5:0)-14,cs);L.forEach(function(t,k){say(t,l-8,mid(i)+cs.sz*.34+(k-(L.length-1)/2)*cs.sz*1.1,cs,{"text-anchor":"end"})})}
    else wrap(c,slot-4,cs).forEach(function(t,k){say(t,mid(i),bot+cs.sz*(1.2+k*1.15),cs)})});
  var sum=[],bw=bars.length?cw/(per+bars[0].gap):0;
  bars.forEach(function(s,k){s.val.forEach(function(v,i){if(!isFinite(v))return;var a=stack?sum[i]||0:Math.max(mn,0),z=stack?a+v:v;if(stack)sum[i]=z;
    var p=mid(i)-bw*per/2+(stack?0:(hz&&!rev?per-1-k:k)*bw),A=V(a),Z=V(z),e=hz?{x:Math.min(A,Z),y:p,width:Math.abs(Z-A),height:bw}:{x:p,y:Math.min(A,Z),width:bw,height:Math.abs(Z-A)};
    e.fill=s.dp[i]||s.c;S.appendChild(sv("rect",e));
    if(s.lab)hz?say(F(v),Z+6,p+bw/2+s.ls.sz*.34,s.ls,{"text-anchor":"start"}):say(F(v),p+bw/2,stack?(A+Z)/2+s.ls.sz*.34:Z-5,s.ls)})});
  ser.forEach(function(s){if(s.bar)return;var d="";s.val.forEach(function(v,i){if(isFinite(v))d+=(d?"L":"M")+mid(i)+" "+V(v)});
    S.appendChild(sv("path",{d:d,fill:"none",stroke:s.c,"stroke-width":s.lw,"stroke-linejoin":"round","stroke-dasharray":s.dash?s.lw*4+" "+s.lw*3:null}));
    s.val.forEach(function(v,i){if(!isFinite(v))return;if(s.mark)S.appendChild(sv("circle",{cx:mid(i),cy:V(v),r:s.mark/2,fill:s.c}));if(s.lab)say(F(v),mid(i),V(v)-s.mark-4,s.ls)})});
  if(bt)say(bt,(l+right)/2,bot+rows*bs.sz*1.15+6+bts.sz*1.05,bts);
  if(lt){var ty=(top+bot)/2,tx=lts.sz;say(lt,tx,ty,lts,{transform:"rotate(-90 "+tx+" "+ty+")"})}
  if(mtt)say(mtt,w/2,mts.sz*1.2,mts);
  if(lg){var L=ser.map(function(s){return wide(s.name,lgS)+34}),tot=L.reduce(function(a,b){return a+b},0),px=w/2-tot/2;
    ser.forEach(function(s,i){var x0=lp==="r"?right+10:px,y0=lp==="r"?(top+bot)/2+(i-ser.length/2)*lgS.sz*1.4:lp==="t"?top-lgS.sz*.8:h-lgS.sz*.7;px+=L[i];
      S.appendChild(sv("rect",s.bar?{x:x0,y:y0-6,width:12,height:12,fill:s.c}:{x:x0-3,y:y0-2,width:18,height:4,fill:s.c}));say(s.name,x0+19,y0+lgS.sz*.34,lgS,{"text-anchor":"start"})})}
  S.setAttribute("role","img");S.setAttribute("aria-label","Chart: "+[mtt,vt,ct].filter(Boolean).join(", "));
  return S;
}

/* one shape, picture, line, table or chart */
function place(sp){var x=kid(sp,"spPr","xfrm")||kid(sp,"xfrm");if(!x)return null;var o=kid(x,"off"),e=kid(x,"ext");if(!o||!e)return null;
  return {x:num(o,"x",0)/E,y:num(o,"y",0)/E,w:num(e,"cx",0)/E,h:num(e,"cy",0)/E,rot:num(x,"rot",0)/60000,fh:yes(at(x,"flipH")),fv:yes(at(x,"flipV"))}}
function phOf(n){return deep(kid(n,"nvSpPr")||kid(n,"nvPicPr")||kid(n,"nvGraphicFramePr"),"ph")[0]||null}
var SAME={ctrTitle:"title",subTitle:"body",obj:"body"};
function findPh(tree,ph,byIdx){var idx=at(ph,"idx"),ty=at(ph,"type","obj"),L=kids(tree,"sp"),t=SAME[ty]||ty;
  var a=byIdx&&idx!=null&&L.filter(function(s){return at(phOf(s),"idx")===idx})[0];
  return a||L.filter(function(s){var p=phOf(s);return p&&at(p,"type","obj")===ty})[0]||L.filter(function(s){var p=phOf(s),y=at(p,"type","obj");return p&&(SAME[y]||y)===t})[0]||null}
function shape(sp,cx,tr){
  var kind=sp.localName,nv=kids(sp)[0],cn=kid(nv,"cNvPr"),pr=kid(sp,"spPr"),style=kid(sp,"style"),ph=phOf(sp),lp=null,mp=null;
  if(yes(at(cn,"hidden")))return null;
  if(ph&&cx.layout){lp=findPh(kid(cx.layout,"cSld","spTree"),ph,true);mp=findPh(kid(cx.master,"cSld","spTree"),lp?phOf(lp):ph)}
  var b=place(sp)||place(lp)||place(mp);if(!b)return null;
  if(tr){b.x=tr.x+(b.x-tr.cx)*tr.sx;b.y=tr.y+(b.y-tr.cy)*tr.sy;b.w*=tr.sx;b.h*=tr.sy}
  var body=kid(sp,"txBody");
  var el=mk("div","o",{left:b.x+"px",top:b.y+"px",width:b.w+"px",height:b.h+"px"});el._id=at(cn,"id");
  if(b.rot)el.style.transform="rotate("+b.rot+"deg)";
  if(kind==="graphicFrame"){
    var gd=kid(sp,"graphic","graphicData"),tb=kid(gd,"tbl"),ch=kid(gd,"chart");
    if(tb)el.appendChild(table(tb,cx));
    else if(ch){var r=cx.rels[rid(ch,"id")];if(r)el.appendChild(chart(cx.pack.xml(r.t),cx,b.w,b.h))}
  }else{
    var g=geom(kid(pr,"prstGeom")||kid(pr,"custGeom")?pr:kid(lp,"spPr"),b.w,b.h),f=fill(pr,cx),ln=lineOf(pr,style,cx),fr=kid(style,"fillRef"),sh=shadow(pr,cx);
    if(f===undefined&&lp)f=fill(kid(lp,"spPr"),cx);
    if(f===undefined&&fr&&num(fr,"idx",0)>0)f=colour(fr,cx);
    if(kind==="pic"){
      var bl=kid(sp,"blipFill"),bp=kid(bl,"blip"),im=cx.rels[rid(bp,"embed")],sr=kid(bl,"srcRect"),c=["l","t","r","b"].map(function(k){return num(sr,k,0)/1e5}),W=1-c[0]-c[2],H=1-c[1]-c[3];
      if(im){var wr=mk("div","im"),i=mk("img");if(f)wr.style.background=f;if(g.r)wr.style.borderRadius=typeof g.r==="number"?g.r+"px":g.r;else if(!g.rect)wr.style.clipPath=wr.style.webkitClipPath='path("'+g.d+'")';
        i.alt=at(cn,"descr","");i.draggable=false;i.src=cx.pack.url(im.t);i.style.width=100/W+"%";i.style.height=100/H+"%";i.style.left=-c[0]/W*100+"%";i.style.top=-c[1]/H*100+"%";
        var am=kid(bp,"alphaModFix");if(am)i.style.opacity=num(am,"amt",1e5)/1e5;
        if(b.fh||b.fv)i.style.transform="scale("+(b.fh?-1:1)+","+(b.fv?-1:1)+")";
        if(sh)el.style.filter=sh;wr.appendChild(i);el.appendChild(wr)}
      f=null;
      var md=deep(nv,"media")[0],au=deep(nv,"audioFile")[0],m=cx.rels[md?rid(md,"embed"):rid(au,"link")];
      if(m&&!m.ext&&(md||au)){el._audio=cx.pack.url(m.t);el.classList.add("tap");el.setAttribute("role","button");el.setAttribute("aria-label","Play the sound");el.tabIndex=0}
    }
    if(f||ln){var s=sv("svg",{"aria-hidden":"true"}),p=sv("path",{d:g.d,fill:g.line||!f?"none":f,stroke:ln?ln.c:null,"stroke-width":ln?ln.w:null,"stroke-dasharray":ln?ln.dash:null});
      if(b.fh||b.fv)p.setAttribute("transform","translate("+(b.fh?b.w:0)+" "+(b.fv?b.h:0)+") scale("+(b.fh?-1:1)+" "+(b.fv?-1:1)+")");
      if(sh&&kind!=="pic")s.style.filter=sh;s.appendChild(p);el.appendChild(s)}
    if(body){
      var ty=ph?at(ph,"type","obj"):"",ts=kid(cx.master,"txStyles"),main=!ph?null:/itle$/.test(ty)&&ty!=="subTitle"?kid(ts,"titleStyle"):/^(body|obj|subTitle)$/.test(ty)?kid(ts,"bodyStyle"):kid(ts,"otherStyle");
      var lists=[kid(body,"lstStyle"),kid(lp,"txBody","lstStyle"),kid(mp,"txBody","lstStyle"),main,cx.deck.defText].filter(Boolean);
      var bps=[kid(body,"bodyPr"),kid(lp,"txBody","bodyPr"),kid(mp,"txBody","bodyPr")].filter(Boolean),A=function(k,d){var v=pick(bps,function(n){return at(n,k)});return v==null?d:v};
      var na=pick(bps,function(n){return kid(n,"normAutofit")||kid(n,"spAutoFit")||kid(n,"noAutofit")});cx.shrink=na&&na.localName==="normAutofit"?num(na,"fontScale",1e5)/1e5:1;
      var fc=kid(style,"fontRef"),tx=mk("div","tx"),nw=A("wrap","square")==="none",an=A("anchor","t");
      if(deep(body,"t").some(function(t){return t.textContent!==""})){
        tx.style.padding=[["tIns",45720],["rIns",91440],["bIns",45720],["lIns",91440]].map(function(m){return A(m[0],m[1])/E+"px"}).join(" ");
        tx.style.justifyContent={ctr:"center",b:"flex-end"}[an]||"flex-start";if(nw)tx.classList.add("nw");
        tx.appendChild(text(body,cx,lists,fc&&colour(fc,cx)||null));
        if(nw)[].forEach.call(tx.children,function(d){d.style.alignSelf={ctr:"center",r:"flex-end"}[d._al]||"flex-start"});
        el.appendChild(tx)}
      else if(!f&&!ln)return null;
      cx.shrink=1;
    }
  }
  var hl=kid(cn,"hlinkClick");if(hl&&!el._audio){link(el,hl,cx);if(el._go&&!el.textContent.trim())el.setAttribute("aria-label",at(hl,"tooltip","")||at(cn,"descr","")||"Open link")}
  return el;
}
function tree(t,cx,out,own,tr){kids(t).forEach(function(n){var k=n.localName;
  if(k==="AlternateContent"){tree(kid(n,"Fallback")||kid(n,"Choice"),cx,out,own,tr);return}
  if(k==="grpSp"){var x=kid(n,"grpSpPr","xfrm"),o=kid(x,"off"),e=kid(x,"ext"),co=kid(x,"chOff"),ce=kid(x,"chExt"),T=null;
    if(x&&ce){T={cx:num(co,"x",0)/E,cy:num(co,"y",0)/E,sx:num(e,"cx",1)/(num(ce,"cx",1)||1),sy:num(e,"cy",1)/(num(ce,"cy",1)||1),x:num(o,"x",0)/E,y:num(o,"y",0)/E};
      if(tr){T.x=tr.x+(T.x-tr.cx)*tr.sx;T.y=tr.y+(T.y-tr.cy)*tr.sy;T.sx*=tr.sx;T.sy*=tr.sy}}
    tree(n,cx,out,own,T||tr);return}
  if(!/^(sp|pic|cxnSp|graphicFrame)$/.test(k)||!own&&phOf(n))return;
  var el=shape(n,cx,tr);if(el)out.appendChild(el)})}

/* click-to-reveal and movement. A step is a list of {id,show,path,delay,dur} that happen together */
function steps(seq){return kids(kid(seq,"cTn","childTnLst"),"par").map(function(par){var o=[];
  deep(par,"cTn").forEach(function(c){if(!at(c,"presetClass"))return;var dl=num(kid(c,"stCondLst","cond"),"delay",0);
    kids(kid(c,"childTnLst")).forEach(function(a){var cb=kid(a,"cBhvr"),id=at(kid(cb,"tgtEl","spTgt"),"spid"),t=num(kid(cb,"cTn"),"dur",400);if(!id)return;
      if(a.localName==="set"&&(kid(cb,"attrNameLst","attrName")||{}).textContent==="style.visibility")o.push({id:id,show:at(kid(a,"to","strVal"),"val")!=="hidden",delay:dl});
      else if(a.localName==="animMotion")o.push({id:id,path:at(a,"path",""),delay:dl,dur:t})})});return o}).filter(function(s){return s.length})}
function timing(root){var T={main:[],trig:{}};
  deep(kid(root,"timing"),"seq").forEach(function(s){var c=kid(s,"cTn"),nt=at(c,"nodeType");
    if(nt==="mainSeq")T.main=T.main.concat(steps(s));
    else if(nt==="interactiveSeq"){var id=at(deep(kid(c,"stCondLst"),"spTgt")[0],"spid"),L=steps(s);if(id&&L.length)T.trig[id]=(T.trig[id]||[]).concat(L)}});return T}

function open(bytes){
  var pk=new Pack(bytes),P="ppt/presentation.xml",pres=pk.xml(P);if(!pres)throw new Error("not a PowerPoint");
  var rl=pk.rels(P),sz=kid(pres,"sldSz"),deck={w:num(sz,"cx",12192000)/E,h:num(sz,"cy",6858000)/E,defText:kid(pres,"defaultTextStyle")};
  deck.paths=kids(kid(pres,"sldIdLst"),"sldId").map(function(s){return rl[rid(s,"id")].t}).filter(function(p){return at(pk.xml(p),"show")!=="0"});
  deck.count=deck.paths.length;
  var themes={};
  function theme(p){if(themes[p])return themes[p];var x=pk.xml(p),t={col:{},ln:[]},fs=deep(x,"fontScheme")[0];
    kids(deep(x,"clrScheme")[0]).forEach(function(c){var v=c.firstElementChild;t.col[c.localName]=at(v,"lastClr")||at(v,"val","000000")});
    t.major=at(kid(fs,"majorFont","latin"),"typeface","Calibri");t.minor=at(kid(fs,"minorFont","latin"),"typeface","Calibri");
    kids(deep(x,"lnStyleLst")[0],"ln").forEach(function(l){t.ln.push(num(l,"w",9525))});return themes[p]=t}
  deck.slide=function(i){
    var path=deck.paths[i],x=pk.xml(path),rels=pk.rels(path),lpth=relOf(rels,"slideLayout"),lay=pk.xml(lpth),lr=pk.rels(lpth),mpth=relOf(lr,"slideMaster"),mas=pk.xml(mpth),mr=pk.rels(mpth),map={};
    [].forEach.call((kid(mas,"clrMap")||{attributes:[]}).attributes,function(a){map[a.name]=a.value});
    var ov=kid(x,"clrMapOvr","overrideClrMapping");if(ov)[].forEach.call(ov.attributes,function(a){map[a.name]=a.value});
    var cx={deck:deck,pack:pk,rels:rels,layout:lay,master:mas,map:map,theme:theme(relOf(mr,"theme")),no:i+1,shrink:1};
    var el=mk("div","sl",{width:deck.w+"px",height:deck.h+"px",background:"#fff"});
    [[x,rels],[lay,lr],[mas,mr]].some(function(q){var bg=kid(q[0],"cSld","bg");if(!bg)return false;var pr=kid(bg,"bgPr"),rf=kid(bg,"bgRef"),b=kid(pr,"blipFill","blip"),f=pr?fill(pr,cx):colour(rf,cx);
      if(f)el.style.background=f;if(b&&q[1][rid(b,"embed")])el.style.background="center/100% 100% url("+pk.url(q[1][rid(b,"embed")].t)+")";return true});
    if(at(x,"showMasterSp")!=="0"){
      if(at(lay,"showMasterSp")!=="0")tree(kid(mas,"cSld","spTree"),Object.assign({},cx,{rels:mr}),el,false);
      tree(kid(lay,"cSld","spTree"),Object.assign({},cx,{rels:lr}),el,false)}
    var own=mk("div");tree(kid(x,"cSld","spTree"),cx,own,true);
    var by={};[].slice.call(own.children).forEach(function(c){if(c._id)by[c._id]=c;el.appendChild(c)});
    var T=timing(x),hid={},all=T.main.slice();Object.keys(T.trig).forEach(function(k){all=all.concat(T.trig[k])});
    all.forEach(function(s){s.forEach(function(a){if(a.show&&!(a.id in hid))hid[a.id]=1;else if(a.show===false&&!(a.id in hid))hid[a.id]=0})});
    Object.keys(hid).forEach(function(k){if(hid[k]&&by[k])by[k].classList.add("hid")});
    function play(s,now){s.forEach(function(a){var t=by[a.id];if(!t)return;
      function f(){if(a.path!=null)move(t,a,now);else t.classList.toggle("hid",!a.show)}
      if(a.delay&&!now)setTimeout(f,a.delay);else f()})}
    function move(t,a,now){var n=a.path.match(/-?[\d.]+(?:e-?\d+)?/gi)||[],k=[],r=t.style.transform.replace(/translate\([^)]*\) ?/,"");
      for(var i=0;i+1<n.length;i+=2)k.push("translate("+(n[i]*deck.w).toFixed(1)+"px,"+(n[i+1]*deck.h).toFixed(1)+"px) "+r);if(!k.length)return;
      t.style.transform=k[k.length-1];
      if(!now&&t.animate&&!(window.matchMedia&&matchMedia("(prefers-reduced-motion:reduce)").matches))t.animate(k.map(function(v){return {transform:v}}),{duration:a.dur,easing:"ease-in-out"})}
    var trig=[];Object.keys(T.trig).forEach(function(k){var t=by[k];if(!t)return;var L=T.trig[k],i=0;t.classList.add("tap");t.setAttribute("role","button");t.tabIndex=0;
      t._run=function(now){if(i<L.length)play(L[i++],now)};trig.push(function(){while(i<L.length)play(L[i++],true)})});
    var at_=0;
    return {el:el,left:function(){return T.main.length-at_},step:function(){if(at_<T.main.length)play(T.main[at_++])},
      showAll:function(){while(at_<T.main.length)play(T.main[at_++],true);trig.forEach(function(f){f()})}};
  };
  return deck;
}
return {open:open};
})();
