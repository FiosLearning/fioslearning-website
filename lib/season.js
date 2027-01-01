/* FIOS Learning: the artwork for the seasonal looks. site.js picks the look from the date and loads this file only while one is on.
   Every page: a decorated top bar, the same decoration along the top of the footer, and a small extra on the logo.
   These sit in backgrounds and inside the logo, so no text or button moves.
   Homepage only: a new sky, a scene behind the page, a few falling or floating pieces, and a greeting beside the logo.
   Each look in S has:
     bar   top bar and footer colour (keep it dark: the text on it is white)
     hang  repeating pattern along the top of the bar, 240 x 18
     edge  repeating pattern along the bottom of the bar and the top of the footer, 240 x 12
     logo  drawn on the logo, which is 64 x 64
     sky   homepage background (keep the left side dark: the text on it is light)
     hide  parts of the usual homepage picture to leave out: moon, rays, stars, glow
     art   homepage scene, 1600 x 1000. The empty space on a computer is x 1130 to 1600, y 200 to 860
     bits  drawings that fall or float, 24 x 24; move: fall, rise or drift
     hi    greeting: [Irish, English] */
(function(){
"use strict";
function rep(n,f){var o="";for(var i=0;i<n;i++)o+=f(i);return o}
function at(x,y,s,inner,r){return '<g transform="translate('+x+" "+y+") scale("+s+")"+(r?" rotate("+r+")":"")+'">'+inner+"</g>"}
/* crest: a settled line of snow. Keep "front" dark, because the homepage headings and footer are light and pass over it.
   The left hills follow the two fields already in the homepage picture, so these fills sit exactly on top of them */
function land(back,front,crest){return '<path d="M940 712C1100 660 1300 742 1600 690V1000H940Z" fill="'+back+'"/><path d="M0 720C180 660 360 700 540 670S820 640 940 700V1000H0Z" fill="'+back+'"/>'+
  '<path d="M0 800C200 760 420 800 640 780S900 770 1000 820 1400 850 1600 800V1000H0Z" fill="'+front+'"/>'+
  (crest?'<g fill="none" stroke="'+crest+'" stroke-width="16"><path d="M940 712C1100 660 1300 742 1600 690M0 720C180 660 360 700 540 670S820 640 940 700" opacity=".7"/><path d="M0 800C200 760 420 800 640 780S900 770 1000 820 1400 850 1600 800"/></g>':"")}
var BARN='<g fill="#1a1020"><rect x="420" y="640" width="70" height="46"/><path d="M412 642L455 612L498 642Z"/><rect x="505" y="622" width="22" height="64" rx="11"/></g><rect x="440" y="654" width="10" height="10" fill="#ffd166"/>';
/* the site's atom, used as the star on the tree */
var ATOM='<g fill="none" stroke="#ffe9a8" stroke-width="2.5"><ellipse rx="46" ry="15"/><ellipse rx="46" ry="15" transform="rotate(60)"/><ellipse rx="46" ry="15" transform="rotate(-60)"/></g><circle r="8" fill="#ffd166"/>';
var PINE='<path d="M-8 0h16v22h-16z" fill="#5a3b22"/><path d="M0-180l44 66h-22l40 60h-24l44 58H-82l44-58h-24l40-60h-22z" fill="#1f6b4a"/>';
var SNOWPINE=PINE+'<path d="M0-180l44 66q-20-14-30 0-14-14-28 0-10-14-30 0zM-62-54q16 12 32-4 16 16 30 2 14 14 30-2 16 16 32 4l-40-60h-44z" fill="#eaf6fa" opacity=".9"/>';
var BULBS=["#ff5d5d","#ffd166","#5fd38a","#6ec6ff"];
function bulbs(c){return '<path d="M0 1Q30 9 60 1T120 1 180 1 240 1" fill="none" stroke="#fff" stroke-opacity=".45"/>'+rep(8,function(i){return '<ellipse cx="'+(15+i*30)+'" cy="'+(i%2?5:9)+'" rx="3.2" ry="4.6" fill="'+c[i%c.length]+'"/>'})}
function bunting(c){return '<path d="M0 1H240" stroke="#fff" stroke-opacity=".5"/>'+rep(8,function(i){return '<path d="M'+(5+i*30)+' 1h20l-10 12z" fill="'+c[i%c.length]+'"/>'})}
function snowEdge(c){return '<path d="M0 12V7Q20 1 44 6T92 5 140 7 190 4 240 7V12Z" fill="'+c+'"/>'}
function grass(c){return '<path d="M0 12'+rep(40,function(i){return 'L'+(i*6+3)+' '+(3+i*7%5)+'L'+(i*6+6)+' 12'})+'Z" fill="'+c+'"/>'}
function leaf(c){return '<path d="M0 0C-9-5-12-12-7-15-3-17 0-13 0-11 0-13 3-17 7-15 12-12 9-5 0 0Z" fill="'+c+'"/>'}
function shamrock(c){return '<path d="M0 0Q1 9 6 14" fill="none" stroke="'+c+'" stroke-width="2.6" stroke-linecap="round"/>'+[0,120,240].map(function(a){return '<g transform="rotate('+a+')">'+leaf(c)+"</g>"}).join("")}
function egg(c,d){return '<path d="M0-46C20-46 32-16 32 2A32 32 0 0 1-32 2C-32-16-20-46 0-46Z" fill="'+c+'"/><path d="M-31-4l10-9 10 9 11-9 11 9 10-9 10 9M-27 16q9-8 18 0t18 0 18 0" fill="none" stroke="'+d+'" stroke-width="5" stroke-linejoin="round"/>'}
function daff(){return '<path d="M0 0V74M0 74Q-16 50-14 30M0 74Q16 54 15 38" fill="none" stroke="#3f8a2a" stroke-width="5" stroke-linecap="round"/>'+rep(6,function(i){return '<ellipse cy="-15" rx="8" ry="15" fill="#ffe27a" transform="rotate('+i*60+')"/>'})+'<circle r="9" fill="#f29a2e"/><circle r="4.500" fill="#c96a12"/>'}
function snowdrop(){return '<path d="M0 60Q-4 10 10 0 20-4 20 8M0 60Q-12 40-10 24" fill="none" stroke="#7cc36a" stroke-width="4" stroke-linecap="round"/><path d="M20 6Q8 20 14 32 20 26 20 26 20 26 26 32 32 20 20 6Z" fill="#fff"/><path d="M16 8h8" stroke="#7cc36a" stroke-width="5" stroke-linecap="round"/>'}
var PUMPKIN='<path d="M-4-34q-2-14 9-19l6 6q-8 4-6 14z" fill="#4f7d1f"/><ellipse cx="-22" rx="24" ry="32" fill="#d9660f"/><ellipse cx="22" rx="24" ry="32" fill="#d9660f"/><ellipse rx="24" ry="35" fill="#f2831f"/>';
var FACE='<path d="M-25-6l9-14 9 14zM7-6l9-14 9 14zM-28 8q28 16 56 0-6 20-28 20T-28 8z" fill="#ffe27a"/>';
var BAT='<path d="M0 0q-6-9-9-1-14-14-31-3 13 1 14 12 9-6 16 2 5-3 10 9 5-12 10-9 7-8 16-2 1-11 14-12-17-11-31 3-3-8-9 1z" fill="#120a20"/>';
var FLAKE='<g stroke="#fff" stroke-width="1.700" stroke-linecap="round">'+[0,60,120].map(function(a){return '<path transform="rotate('+a+' 12 12)" d="M12 2V22M9 4.500l3 2.500 3-2.500M9 19.500l3-2.500 3 2.500"/>'}).join("")+"</g>";
var DOT='<circle cx="12" cy="12" r="5" fill="#fff"/>';
function burst(x,y,r,c,n){return '<g transform="translate('+x+" "+y+')" stroke="'+c+'" stroke-width="4" stroke-linecap="round">'+rep(n,function(i){var a=i*2*Math.PI/n,k=i%2?.72:1,X=Math.cos(a),Y=Math.sin(a);function p(q){return (X*r*q).toFixed(0)+" "+(Y*r*q).toFixed(0)}return '<path d="M'+p(.3*k)+"L"+p(.8*k)+'" opacity=".75"/><path d="M'+p(k)+"L"+p(k)+'" stroke-width="9"/>'})+"</g>"}
/* St Brigid's cross: four woven arms, each offset from the centre */
function cross(){return [0,90,180,270].map(function(a){return '<g transform="rotate('+a+')"><path d="M-30-30H10V-150H-30Z" fill="#d9b45a"/><path d="M-20-32V-150M-10-32V-150M0-32V-150" stroke="#9a7524" stroke-width="2.500"/><path d="M-34-132H14M-34-124H14" stroke="#7a5a18" stroke-width="5"/></g>'}).join("")+'<path d="M-30-30H30V30H-30Z" fill="#e8c873"/><path d="M-30-30L30 30M30-30L-30 30M-15-30L15-30M-22-22H22V22H-22ZM-11-11H11V11H-11Z" fill="none" stroke="#9a7524" stroke-width="2.500"/>'}

var S={
christmas:{bar:"#5f1420",hang:bulbs(BULBS),edge:snowEdge("#fff"),hide:"rays glow",
  logo:'<path d="M2 11Q10-16 36-15 51-13 54 1 46-5 41-3L44 9Z" fill="#d7263d"/><path d="M0 15Q-1 7 7 7L40 4Q48 4 48 10T41 16L7 19Q1 19 0 15Z" fill="#fff"/><circle cx="55" cy="4" r="6" fill="#fff"/>',
  sky:"linear-gradient(100deg,#3b0f1c 0%,#1d2436 42%,#0f3444 72%,#0b2233 100%)",
  art:'<path d="M760 250Q960 90 1180 190T1600 130V300Q1420 210 1200 300T760 250Z" fill="#7df0b5" opacity=".13"/>'+land("#4f7d92","#2f5569","#f2f9fc")+BARN+'<path d="M408 644L455 608L502 644Q480 636 455 640T408 644Z" fill="#fff"/>'+
    at(230,712,.7,SNOWPINE)+at(330,706,.5,SNOWPINE)+at(1180,790,.75,SNOWPINE)+at(1530,770,.85,SNOWPINE)+
    at(1380,830,1.55,PINE+'<path d="M-30-112Q0-96 34-118M-48-52Q0-32 50-58M-66-4Q0 16 70-10" fill="none" stroke="#ffd166" stroke-width="3"/>'+[[-14,-128],[12,-136],[-26,-76],[4,-84],[30,-70],[-46,-22],[-12,-28],[22,-20],[52,-30]].map(function(p,i){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="6" fill="'+BULBS[i%4]+'"/>'}).join(""))+at(1380,551,1,ATOM),
  bits:[FLAKE,DOT,DOT],move:"fall",hi:["Nollaig shona","Happy Christmas!"]},
newyear:{bar:"#1d1f4d",hang:bunting(["#ffd166","#f0a3cb","#4fc3c3","#fff"]),edge:snowEdge("#dfe8f7"),hide:"rays moon glow",
  logo:'<path d="M33-24L49 7Q34 14 16 9Z" fill="#f0a3cb"/><path d="M27-12L40-10M22-1L46 1" stroke="#16324F" stroke-width="4"/><circle cx="33" cy="-25" r="5.500" fill="#ffd166"/>',
  sky:"linear-gradient(100deg,#15163f 0%,#1b1d52 40%,#2c1f5c 70%,#151238 100%)",
  art:burst(1330,290,150,"#ffd166",24)+burst(1500,480,95,"#4fc3c3",18)+burst(1130,500,85,"#f0a3cb",18)+burst(1110,150,70,"#9ccc65",16)+land("#4a5a94","#2e3a70","#e3eafb")+BARN+at(230,712,.7,SNOWPINE)+at(330,706,.5,SNOWPINE)+at(1260,800,.8,SNOWPINE)+at(1420,810,1.1,SNOWPINE)+at(1540,790,.7,SNOWPINE),
  bits:[DOT,FLAKE,DOT],move:"fall",hi:["Athbhliain faoi mhaise","Happy New Year!"]},
brigid:{bar:"#1f4a34",hang:bunting(["#e8c873","#fff","#8cc152"]),edge:grass("#8cc152"),hide:"rays moon",
  logo:at(50,2,.13,cross()),
  sky:"linear-gradient(100deg,#123a2a 0%,#17493d 40%,#2c6670 75%,#b98a55 130%)",
  art:at(1380,420,1.15,cross(),8)+land("#2f7040","#1f5230")+BARN+rep(13,function(i){return at(1050+i*43,790+i*29%46,.85+i%3*.15,snowdrop())})+rep(9,function(i){return at(40+i*92,790+i*17%30,.8,snowdrop())}),
  bits:['<path d="M12 3Q20 12 12 21 4 12 12 3Z" fill="#fff"/>'],move:"drift",hi:["Lá Fhéile Bríde sona","Happy St Brigid’s Day!"]},
patrick:{bar:"#0b5a32",hang:bunting(["#1fa35b","#fff","#ff9a3d"]),edge:grass("#57c46a"),hide:"rays moon",
  logo:at(51,7,1.35,shamrock("#3ddc78")),
  sky:"linear-gradient(100deg,#0a3d22 0%,#0e5230 40%,#12614f 72%,#0d4552 100%)",
  art:'<g fill="none" stroke-width="15" opacity=".8">'+["#ef5350","#ff9a3d","#ffe066","#57c46a","#4aa8e0","#5c6bc0","#9b6bd0"].map(function(c,i){return '<path d="M'+(990+i*15)+" 800A"+(330-i*15)+" "+(430-i*15)+" 0 0 1 "+(1650-i*15)+' 800" stroke="'+c+'"/>'}).join("")+"</g>"+land("#2f8f45","#176332")+BARN+
    at(1380,720,1,'<path d="M-62-20H62Q72 60 34 66H-34Q-72 60-62-20Z" fill="#1b1b24"/><rect x="-72" y="-32" width="144" height="18" rx="9" fill="#2b2b38"/><g fill="#ffd166" stroke="#c98f12" stroke-width="3">'+[[-44,-38],[-18,-46],[10,-44],[38,-38],[-4,-62],[22,-62],[-30,-58]].map(function(p){return '<ellipse cx="'+p[0]+'" cy="'+p[1]+'" rx="17" ry="11"/>'}).join("")+"</g>"+at(0,28,1.9,shamrock("#3ddc78")))+
    rep(9,function(i){return at(1060+i*64,850+i*31%50,1.5+i%3*.4,shamrock(i%2?"#57c46a":"#3aa757"),i*23%40-20)})+rep(8,function(i){return at(50+i*110,850+i*37%60,1.5,shamrock("#3aa757"),i*17%30-15)}),
  bits:['<g transform="translate(12 13) scale(.72)">'+shamrock("#57d685")+"</g>"],move:"drift",hi:["Lá Fhéile Pádraig sona","Happy St Patrick’s Day!"]},
easter:{bar:"#4b2a6b",hang:bunting(["#ffe27a","#f7a8c4","#9be3c0","#a9d4ff"]),edge:grass("#8fd06a"),hide:"rays moon stars glow",
  logo:'<g stroke="#e9c9d8" stroke-width="2"><ellipse cx="18" cy="-11" rx="8" ry="18" fill="#fff" transform="rotate(-10 18 -11)"/><ellipse cx="40" cy="-11" rx="8" ry="18" fill="#fff" transform="rotate(14 40 -11)"/></g><ellipse cx="18" cy="-10" rx="3.500" ry="12" fill="#f7a8c4" transform="rotate(-10 18 -10)"/><ellipse cx="40" cy="-10" rx="3.500" ry="12" fill="#f7a8c4" transform="rotate(14 40 -10)"/>',
  sky:"linear-gradient(100deg,#2b2152 0%,#3a3a78 42%,#42689a 74%,#6c97b5 100%)",
  art:'<g fill="#fff" opacity=".55"><ellipse cx="1180" cy="200" rx="90" ry="26"/><ellipse cx="1220" cy="180" rx="52" ry="32"/><ellipse cx="1480" cy="300" rx="80" ry="22"/><ellipse cx="1450" cy="284" rx="44" ry="26"/></g>'+land("#4f8f3a","#2c5f24")+BARN+
    at(1240,742,1.25,egg("#f7a8c4","#a83a6a"),-10)+at(1350,768,1.6,egg("#ffe27a","#c96a12"),6)+at(1470,748,1.3,egg("#9be3c0","#1f7a5a"),14)+at(1420,810,.9,egg("#a9d4ff","#2b5fa8"),-8)+
    /* a rabbit sitting up behind the eggs */at(1350,640,1.15,'<path d="M-52 50Q-58-6 0-10 58-6 52 50Z" fill="#f3ece4"/><ellipse cx="-16" cy="-92" rx="12" ry="42" fill="#f3ece4" transform="rotate(-8 -16 -92)"/><ellipse cx="18" cy="-92" rx="12" ry="42" fill="#f3ece4" transform="rotate(10 18 -92)"/><ellipse cx="-16" cy="-90" rx="5" ry="30" fill="#f7a8c4" transform="rotate(-8 -16 -90)"/><ellipse cx="18" cy="-90" rx="5" ry="30" fill="#f7a8c4" transform="rotate(10 18 -90)"/><circle cy="-32" r="35" fill="#fbf6f0"/><circle cx="-13" cy="-38" r="4.500" fill="#2b2152"/><circle cx="13" cy="-38" r="4.500" fill="#2b2152"/><path d="M-5-26h10l-5 6z" fill="#e06a92"/><path d="M0-20q-6 8-12 3M0-20q6 8 12 3" fill="none" stroke="#a88" stroke-width="2.500" stroke-linecap="round"/>')+
    rep(5,function(i){return at([1090,1150,1540,1585,1030][i],[770,800,760,790,800][i],1,daff())})+rep(6,function(i){return at(60+i*150,800+i*23%40,.8,i%2?daff():egg(["#f7a8c4","#ffe27a","#9be3c0"][i/2],"#6a3fa0"))}),
  bits:['<path d="M12 3C18 5 20 12 12 21 4 12 6 5 12 3Z" fill="#fbc3d8"/>'],move:"drift",hi:["Cáisc shona","Happy Easter!"]},
summer:{bar:"#0b4f6c",hang:bunting(["#ffd166","#ff8a65","#4fc3c3","#fff"]),edge:'<path d="M0 12V7Q15 0 30 7T60 7 90 7 120 7 150 7 180 7 210 7 240 7V12Z" fill="#5fd0e0"/>',hide:"rays moon stars glow",
  logo:'<path d="M6 20h52" stroke="#0b1620" stroke-width="5" stroke-linecap="round"/><path d="M8 19h21v6a10.500 9 0 0 1-21 0zM35 19h21v6a10.500 9 0 0 1-21 0z" fill="#0b1620"/><path d="M12 22l5-1M39 22l5-1" stroke="#fff" stroke-width="2" stroke-linecap="round"/>',
  sky:"linear-gradient(100deg,#0a3a52 0%,#0d4f6b 40%,#1b7f95 68%,#f0a35a 120%)",
  art:'<circle cx="1340" cy="330" r="220" fill="#ffe08a" opacity=".16"/><g stroke="#ffd94d" stroke-width="12" stroke-linecap="round">'+rep(12,function(i){return '<path transform="translate(1340 330) rotate('+i*30+')" d="M0-128v-34"/>'})+'</g><circle cx="1340" cy="330" r="100" fill="#ffd94d"/>'+
    '<path d="M0 690H1600V1000H0Z" fill="#137a94"/><g fill="none" stroke="#bff0f5" stroke-width="5" stroke-linecap="round" opacity=".55"><path d="M1040 730h70M1240 752h90M1480 726h80M1150 790h60M120 730h90M420 748h70M700 728h90"/></g>'+
    at(1180,690,1.1,'<path d="M-60 10H60L42 40H-42Z" fill="#a83a17"/><path d="M-3-130V8H-62Z" fill="#fff"/><path d="M6-110V8H52Z" fill="#ffd166"/>')+
    '<path d="M0 850C200 800 420 860 640 830S900 850 1000 840 1400 780 1600 800V1000H0Z" fill="#7a5630"/><path d="M0 850C200 800 420 860 640 830S900 850 1000 840 1400 780 1600 800" fill="none" stroke="#f0d6a0" stroke-width="22"/>'+
    at(1440,830,1.2,'<path d="M0 30V-110" stroke="#7a5a3a" stroke-width="7"/><path d="M-96-70Q-80-150 0-156 80-150 96-70Z" fill="#ff6b5d"/><path d="M-58-70Q-50-140 0-156-16-130-20-70ZM20-70Q16-130 0-156 50-140 58-70Z" fill="#fff"/>')+at(1270,850,.9,'<path d="M-40 30L-32-30H32L40 30Z" fill="#4fc3c3"/><path d="M-32-30Q0-90 32-30" fill="none" stroke="#fff" stroke-width="6"/>'),
  bits:['<circle cx="12" cy="12" r="9" fill="#fff" fill-opacity=".25" stroke="#fff" stroke-width="1.500"/><path d="M7 10q1-4 5-4" fill="none" stroke="#fff" stroke-width="1.500" stroke-linecap="round"/>'],move:"rise",hi:["Samhradh sona","Happy summer!"]},
halloween:{bar:"#2b1a45",hang:rep(8,function(i){return '<path d="M'+(15+i*30)+" 0V"+(i%2?4:8)+'" stroke="#fff" stroke-opacity=".4"/>'+(i%2?'<circle cx="'+(15+i*30)+'" cy="7" r="4" fill="#f2831f"/>':'<g transform="translate('+(15+i*30)+' 9) scale(.34)"><path d="M0 0q-6-9-9-1-14-14-31-3 13 1 14 12 9-6 16 2 5-3 10 9 5-12 10-9 7-8 16-2 1-11 14-12-17-11-31 3-3-8-9 1z" fill="#c9a6ff"/></g>')}),
  edge:'<path d="M0 12'+rep(20,function(i){return "V"+(i%2?5:8)+"h2l2-"+(i%2?4:3)+" 2 "+(i%2?4:3)+"h2V12h4"})+'Z" fill="#f2831f"/>',hide:"rays moon glow",
  logo:at(50,6,.36,PUMPKIN+FACE),
  sky:"linear-gradient(100deg,#1b1030 0%,#2a1745 42%,#4a2358 72%,#7a3b4b 110%)",
  art:'<circle cx="1330" cy="330" r="210" fill="#ffb35c" opacity=".13"/><circle cx="1330" cy="330" r="140" fill="#ffd9a0"/><g fill="#eab877"><circle cx="1290" cy="290" r="22"/><circle cx="1372" cy="372" r="32"/><circle cx="1364" cy="268" r="13"/></g>'+at(1270,340,2,BAT)+at(1450,250,1.3,BAT)+at(1120,240,1.1,BAT)+at(1500,420,.9,BAT)+
    land("#2b1a3d","#170d26")+BARN+
    /* a bare tree */'<g fill="none" stroke="#170d26" stroke-linecap="round"><path d="M1545 820Q1560 700 1535 590" stroke-width="26"/><path d="M1540 680Q1490 640 1470 570M1537 620Q1580 560 1590 500M1535 600Q1520 540 1535 480M1490 625Q1450 620 1430 590" stroke-width="11"/></g>'+
    at(1210,790,1.35,PUMPKIN+FACE)+at(1345,812,1.8,PUMPKIN+FACE)+at(1465,800,1.1,PUMPKIN)+at(120,800,.9,PUMPKIN+FACE)+at(700,790,.9,PUMPKIN+FACE),
  bits:['<g transform="translate(12 11) scale(.3)">'+BAT.replace("#120a20","#c9a6ff")+"</g>",'<path d="M12 2Q19 8 12 22 5 8 12 2M12 4V20" fill="#d9660f" stroke="#8a3a08"/>'],move:"drift",hi:["Oíche Shamhna shona","Happy Halloween!"]}
};
var LINK={christmas:1,easter:1,summer:1,halloween:1}; /* looks that have Holiday science sets to link to */

function uri(w,h,b){return 'url("data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+" "+h+'">'+b+"</svg>")+'")'}
var undo=[],NS="http://www.w3.org/2000/svg";
function add(el,parent,before){parent.insertBefore(el,before||null);undo.push(function(){el.remove()})}
function hide(){undo.splice(0).reverse().forEach(function(f){f()})}
function show(k){
  hide();var s=S[k];if(!s)return;
  var root=document.documentElement,bg=document.querySelector("body>.bg"),st=document.createElement("style");
  var css="@media screen{header.top,body>nav.nav{background:"+uri(240,18,s.hang)+" 0 0/240px 18px repeat-x,"+uri(240,12,s.edge)+" 0 100%/240px 12px repeat-x,"+s.bar+"!important}"+
    ".sitefoot,body>footer:not(.foot),header.top~footer.foot{background:"+uri(240,12,s.edge)+" 0 0/240px 12px repeat-x,"+s.bar+"!important}"+
    ".ssn-logo{overflow:visible!important}.ssn-bg{display:block}}@media print{.ssn-x,.ssn-bg{display:none!important}}";
  if(bg){
    css+=".ssn-sky,.ssn-bg{position:absolute;inset:0;animation:ssn-in .8s both}.ssn-sky{background:"+s.sky+"}body>footer.foot{background:rgba(10,22,30,.78)}.bg .float{display:none}"+
      s.hide.split(" ").map(function(x){return x==="stars"?"#stars":".b-"+x}).join(",")+"{display:none}"+
      ".ssn-bit{position:absolute;opacity:.55;animation:ssn-"+s.move+" linear infinite}.ssn-bit svg{position:static;display:block;width:100%;height:100%}"+
      "@keyframes ssn-in{from{opacity:0}}@keyframes ssn-fall{from{transform:translate(0,-110vh)}to{transform:translate(5vw,110vh) rotate(200deg)}}@keyframes ssn-rise{from{transform:translateY(110vh)}to{transform:translate(3vw,-110vh)}}"+
      "@keyframes ssn-drift{from{transform:translate(-8vw,-110vh) rotate(-60deg)}50%{transform:translate(4vw,0) rotate(50deg)}to{transform:translate(-4vw,110vh) rotate(160deg)}}"+
      ".ssn-hi{color:var(--gold);text-decoration:none}a.ssn-hi:hover{text-decoration:underline}.ssn-hi i{font-style:normal;color:var(--ink);margin-right:.5em}@media(max-width:660px){.ssn-hi i{display:none}}";
  }
  st.textContent=css;add(st,document.head);

  var logo=document.querySelector("header.top a.brand svg,body>nav.nav a svg,header .logo svg");
  if(logo&&/^0 0 64 64$/.test(logo.getAttribute("viewBox")||"")){
    var g=document.createElementNS(NS,"g");g.setAttribute("class","ssn-x");g.innerHTML=s.logo;add(g,logo);
    logo.classList.add("ssn-logo");undo.push(function(){logo.classList.remove("ssn-logo")});
  }
  if(!bg)return;
  var sky=document.createElement("div");sky.className="ssn-sky";add(sky,bg,bg.firstChild);
  var sc=document.createElement("div");sc.className="ssn-bg";
  sc.innerHTML='<svg viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice">'+s.art+"</svg>"+rep(innerWidth<700?10:20,function(i){
    var z=12+i*7%5*5,d=16+i*5%9*2;return '<span class="ssn-bit" style="left:'+(i*37+3)%98+"%;top:"+(i*53+7)%92+"%;width:"+z+"px;height:"+z+"px;animation-duration:"+d+"s;animation-delay:-"+i*3.7%d+'s"><svg viewBox="0 0 24 24">'+s.bits[i%s.bits.length]+"</svg></span>"});
  add(sc,bg);
  var tag=document.querySelector(".hero .tagl");
  if(tag){var was=tag.innerHTML,hi=document.createElement(LINK[k]?"a":"span");hi.className="ssn-hi";if(LINK[k]){hi.href="holidays/";hi.title="Holiday science quizzes and puzzles"}
    hi.innerHTML='<i lang="ga">'+s.hi[0]+"</i>"+s.hi[1];tag.textContent="";tag.appendChild(hi);undo.push(function(){tag.innerHTML=was})}
}
window.FIOSSeason={show:show,hide:hide,names:Object.keys(S)};
})();
