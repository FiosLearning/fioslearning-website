/* FIOS Learning: the artwork for the seasonal looks. site.js picks the look from the date and loads this file only while one is on.
   Every page: top bar, tab icon, logo, page background, banners, neutral buttons, a scene above the footer, and the footer.
   Homepage too: a full scene behind the page, falling or floating pieces, a greeting beside the logo and in the welcome intro.
   Subject and chapter colours are left alone, because they tell subjects and chapters apart.
   Each look in S has:
     bar    top bar, footer and neutral buttons (keep it dark: the text on it is white)
     page   [background, soft panel, line] for light pages (keep them pale: the text on them is dark)
     pop    the homepage's highlight colour (keep it light)
     trio   the Teacher, Student and Parent icons on the homepage (keep them light)
     hang   repeating pattern along the top of bars, 240 x 18
     edge   repeating pattern along the bottom of bars and pictures, 240 x 12
     cap    optional repeating pattern along the top of the homepage pictures, 240 x 16
     tile   three small drawings, 24 x 24, for the faint pattern on the page background
     logo   drawn on the logo, which is 64 x 64
     sky    homepage background and course banners (keep the left side dark: the text on it is light)
     hide   parts of the usual homepage picture to leave out: moon, rays, stars, glow, atom
     art    homepage scene, 1600 x 1000. The empty space on a computer is x 1130 to 1600, y 60 to 860
     row    the scene above the footer, 1600 x 220. Banners show its right-hand end, from x 1000
     bits   drawings that fall or float, 24 x 24; move: fall, rise or drift
     hi     greeting: [Irish, English] */
(function(){
"use strict";
function rep(n,f){var o="";for(var i=0;i<n;i++)o+=f(i);return o}
function at(x,y,s,inner,r){return '<g transform="translate('+x+" "+y+") scale("+s+")"+(r?" rotate("+r+")":"")+'">'+inner+"</g>"}
function mv(c,inner,d){return '<g class="'+c+'"'+(d?' style="animation-delay:-'+d+'s"':"")+">"+inner+"</g>"} /* c: a-bob, a-sway, a-spin, a-glow or a-fly */
function each(a,f){return a.map(f).join("")}

/* ---------- the ground ---------- */
/* crest: a settled line of snow or sand. Keep "front" dark, because the homepage headings and footer are light and pass over it.
   The left hills follow the two fields already in the homepage picture, so these fills sit exactly on top of them */
function land(back,front,crest){return '<path d="M940 712C1100 660 1300 742 1600 690V1000H940Z" fill="'+back+'"/><path d="M0 720C180 660 360 700 540 670S820 640 940 700V1000H0Z" fill="'+back+'"/>'+
  '<path d="M0 800C200 760 420 800 640 780S900 770 1000 820 1400 850 1600 800V1000H0Z" fill="'+front+'"/>'+
  (crest?'<g fill="none" stroke="'+crest+'" stroke-width="16"><path d="M940 712C1100 660 1300 742 1600 690M0 720C180 660 360 700 540 670S820 640 940 700" opacity=".7"/><path d="M0 800C200 760 420 800 640 780S900 770 1000 820 1400 850 1600 800"/></g>':"")}
function strip(back,front){return '<path d="M0 150C200 110 420 168 700 138S1200 108 1600 146V220H0Z" fill="'+back+'"/><path d="M0 184C260 156 520 204 820 180S1300 166 1600 186V220H0Z" fill="'+front+'"/>'}

/* ---------- pieces: each one stands on 0,0 unless it says otherwise ---------- */
var BULBS=["#ff5d5d","#ffd166","#5fd38a","#6ec6ff"];
var ATOM='<g fill="none" stroke="#ffe9a8" stroke-width="2.5"><ellipse rx="46" ry="15"/><ellipse rx="46" ry="15" transform="rotate(60)"/><ellipse rx="46" ry="15" transform="rotate(-60)"/></g><circle r="8" fill="#ffd166"/>';
var PINE='<path d="M-8-22h16V0h-16z" fill="#5a3b22"/><path d="M0-202l44 66h-22l40 60h-24l44 58H-82l44-58h-24l40-60h-22z" fill="#1f6b4a"/>';
var SNOWPINE=PINE+'<path d="M0-202l44 66q-20-14-30 0-14-14-28 0-10-14-30 0zM-62-76q16 12 32-4 16 16 30 2 14 14 30-2 16 16 32 4l-40-60h-44z" fill="#eaf6fa" opacity=".9"/>';
var XTREE=PINE+'<path d="M-30-134Q0-118 34-140M-48-74Q0-54 50-80M-66-26Q0-6 70-32" fill="none" stroke="#ffd166" stroke-width="3"/>'+each([[-14,-150],[12,-158],[-26,-98],[4,-106],[30,-92],[-46,-44],[-12,-50],[22,-42],[52,-52]],function(p,i){return mv("a-glow",'<circle cx="'+p[0]+'" cy="'+p[1]+'" r="6.500" fill="'+BULBS[i%4]+'"/>',i*.5)})+at(0,-208,.62,mv("a-spin",ATOM));
function house(wall,roof,snow,win){return '<path d="M50-118h20v44H50z" fill="#4a2c2c"/><path d="M-78-70H78V0H-78Z" fill="'+wall+'"/><path d="M-94-66L-62-122H62L94-66Z" fill="'+roof+'"/>'+(snow?'<path d="M-94-66L-62-122H62L94-66Q78-78 62-68 44-80 26-68 8-80-10-68-28-80-46-68-62-80-78-66Z" fill="#fff"/><path d="M46-122h28v6H46z" fill="#fff"/>':"")+
  '<g fill="'+win+'" stroke="#fff" stroke-width="3"><path d="M-60-52h30v26h-30zM30-52h30v26H30z"/></g><path d="M-45-52v26M45-52v26" stroke="#fff" stroke-width="3"/><path d="M-13 0v-42q13-14 26 0V0z" fill="#8c2230"/><circle cx="7" cy="-20" r="2.500" fill="#ffd166"/>'}
var SMOKE='<g fill="#fff" opacity=".35"><circle cx="60" cy="-134" r="7"/><circle cx="68" cy="-152" r="10"/><circle cx="62" cy="-174" r="13"/></g>';
var SNOWMAN='<circle cy="-30" r="32" fill="#f4fafc"/><circle cy="-78" r="23" fill="#fff"/><path d="M-26-60Q0-46 26-60L24-50Q0-38-24-50ZM12-52l10 30-14 3-6-30z" fill="#d7263d"/><path d="M-22-96H22V-103H14V-128H-14V-103H-22Z" fill="#1d2436"/><path d="M-14-110h28v6h-28z" fill="#d7263d"/><circle cx="-8" cy="-84" r="3" fill="#1d2436"/><circle cx="8" cy="-84" r="3" fill="#1d2436"/><path d="M0-79l20 5-20 4z" fill="#f2831f"/><g fill="#1d2436"><circle cy="-38" r="3"/><circle cy="-24" r="3"/></g><path d="M-30-42l-28-18M-48-54l-6 10M30-42l26-22M46-54l10 6" stroke="#5a3b22" stroke-width="4" stroke-linecap="round"/>';
function gift(c,r){return '<path d="M-24-36H24V0H-24Z" fill="'+c+'"/><path d="M-28-44H28V-32H-28Z" fill="'+c+'"/><path d="M-5-44H5V0H-5ZM-28-40H28" stroke="'+r+'" stroke-width="2" fill="'+r+'"/><path d="M0-44Q-22-64-20-48T0-44Q22-64 20-48T0-44Z" fill="'+r+'"/>'}
/* drawn flying to the left, centred on 0,0 */
var DEER='<path d="M-24-4Q-8-12 12-8L18 2 24 18H20L12 6-10 6-20 20H-24L-18 4ZM-24-4L-34-20-44-16-42-11-34-9-28 4ZM-35-20l-5-14M-38-27l-7-3M-34-20l4-14M-32-27l7-2" stroke-width="2.500"/>';
var SLEIGH='<g fill="#ffe2a0" stroke="#ffe2a0" stroke-linejoin="round" stroke-linecap="round">'+at(-96,6,.9,DEER)+at(-34,0,.9,DEER)+'<path d="M12-4Q20 18 46 18H86Q100 14 98-12L86-4H60Q44 2 36-8Z"/><path d="M8 28H92Q106 26 106 18M30 18v10M76 18v10M-16-4L14 0" fill="none" stroke-width="3"/><circle cx="62" cy="-18" r="13"/><circle cx="60" cy="-35" r="8"/><path d="M52-38Q58-56 76-44L68-36Z"/><path d="M76-8q-4-26 14-26t14 26z"/></g>';
function burst(x,y,r,c,n,d){return '<g transform="translate('+x+" "+y+')">'+mv("a-burst",'<g stroke="'+c+'" stroke-width="4" stroke-linecap="round">'+rep(n,function(i){var a=i*2*Math.PI/n,k=i%2?.72:1,X=Math.cos(a),Y=Math.sin(a);function p(q){return (X*r*q).toFixed(0)+" "+(Y*r*q).toFixed(0)}return '<path d="M'+p(.3*k)+"L"+p(.8*k)+'" opacity=".8"/><path d="M'+p(k)+"L"+p(k)+'" stroke-width="9"/>'})+"</g>",d)+"</g>"}
function town(c,n,w,hi){return rep(n,function(i){var h=40+(i*37%7)*hi,x=i*w;return '<path d="M'+x+" 0V-"+h+(i%3===1?"L"+(x+w/2)+" -"+(h+24)+"L"+(x+w)+" -"+h:"H"+(x+w))+'V0Z" fill="'+c+'"/>'+rep(Math.floor(h/24),function(j){return rep(2,function(k){return (i*5+j*3+k*7)%4?'<path d="M'+(x+w*.2+k*w*.38)+" -"+(h-10-j*22)+"h"+w*.2+'v9h-'+w*.2+'z" fill="#ffd98a" opacity=".85"/>':""})})})}
var CLOCK='<path d="M-34 0V-190H34V0Z" fill="#3a2f6e"/><path d="M-42-190H42L0-262Z" fill="#54459a"/><path d="M0-262v-22" stroke="#ffd166" stroke-width="5"/><circle cy="-150" r="27" fill="#fff6d8" stroke="#ffd166" stroke-width="5"/><path d="M0-150V-170M0-150L-3-164" stroke="#1d1f4d" stroke-width="4" stroke-linecap="round"/><path d="M-12 0v-40q12-14 24 0V0z" fill="#ffd98a"/><path d="M-16-100h10v22h-10zM6-100h10v22H6z" fill="#ffd98a"/>';
function balloon(c){return '<path d="M0 0Q8-30 0-62" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2"/><ellipse cy="-92" rx="24" ry="30" fill="'+c+'"/><path d="M-5-62h10l-5-8z" fill="'+c+'"/><path d="M-12-102q3-12 12-13" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>'}
function leaf(c){return '<path d="M0 0C-9-5-12-12-7-15-3-17 0-13 0-11 0-13 3-17 7-15 12-12 9-5 0 0Z" fill="'+c+'"/>'}
function shamrock(c){return '<path d="M0 0Q1 9 6 14" fill="none" stroke="'+c+'" stroke-width="2.6" stroke-linecap="round"/>'+each([0,120,240],function(a){return '<g transform="rotate('+a+')">'+leaf(c)+"</g>"})}
var POT='<path d="M-62-80H62Q72 0 34 6H-34Q-72 0-62-80Z" fill="#1b1b24"/><path d="M-50-64Q-54-30-38-8" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".2"/><rect x="-72" y="-92" width="144" height="18" rx="9" fill="#2b2b38"/><g fill="#ffd166" stroke="#c98f12" stroke-width="3">'+each([[-44,-98],[-18,-106],[10,-104],[38,-98],[-4,-122],[22,-122],[-30,-118]],function(p){return '<ellipse cx="'+p[0]+'" cy="'+p[1]+'" rx="17" ry="11"/>'})+"</g>"+at(0,-30,1.9,shamrock("#3ddc78"));
var TOWER='<path d="M-26 0L-19-210H19L26 0Z" fill="#8a948c"/><path d="M-24-208L0-256 24-208Z" fill="#6b756e"/><path d="M4-210H19L26 0H6Z" fill="#000" opacity=".14"/><g fill="#2a332d"><path d="M-6-186h12v18H-6zM-5-128h10v16H-5zM-8-60h16v26H-8z"/></g><g stroke="#6b756e" stroke-width="2"><path d="M-20-160h12M8-146h12M-22-100h14M6-84h16M-24-30h14M10-16h14"/></g>';
var HAT='<ellipse cy="-6" rx="58" ry="11" fill="#0b4a2a"/><path d="M-36-8L-30-66H30L36-8Q0 4-36-8Z" fill="#12713f"/><path d="M-35-24L-33-38H33L35-24Q0-14-35-24Z" fill="#1b1b24"/><path d="M-11-40H11V-18H-11Z" fill="none" stroke="#ffd166" stroke-width="5"/>';
var HARP='<path d="M-30 0Q-36-110-20-120 2-130 20-104T54-112" fill="none" stroke="#ffd166" stroke-width="11" stroke-linecap="round"/><path d="M-28-4Q20-20 52-108" fill="none" stroke="#e0a92e" stroke-width="12" stroke-linecap="round"/><path d="M-18-16V-112M-6-22V-116M6-32V-108M18-46V-98M30-62V-100" stroke="#fff3cf" stroke-width="2"/>';
function sheep(scarf,lamb){return '<path d="M-20-16V0M-8-14V0M12-14V0M22-16V0" stroke="#2b2b38" stroke-width="5" stroke-linecap="round"/><g fill="#fbf6f0"><circle cx="-18" cy="-28" r="15"/><circle cx="-4" cy="-36" r="17"/><circle cx="12" cy="-30" r="17"/><circle cx="-4" cy="-22" r="15"/></g><ellipse cx="-36" cy="-36" rx="10" ry="13" fill="#2b2b38" transform="rotate(24 -36 -36)"/><path d="M-30-44l12-4" stroke="#2b2b38" stroke-width="5" stroke-linecap="round"/><circle cx="-39" cy="-39" r="2" fill="#fff"/>'+(scarf?'<path d="M-30-22q8 2 10-18" fill="none" stroke="'+scarf+'" stroke-width="7" stroke-linecap="round"/>':"")}
/* centred on 0,0 */
function egg(c,d){return '<path d="M0-46C20-46 32-16 32 2A32 32 0 0 1-32 2C-32-16-20-46 0-46Z" fill="'+c+'"/><path d="M-31-4l10-9 10 9 11-9 11 9 10-9 10 9M-27 16q9-8 18 0t18 0 18 0" fill="none" stroke="'+d+'" stroke-width="5" stroke-linejoin="round"/><path d="M-16-22q4-12 11-14" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".6"/>'}
function daff(){return '<path d="M0 0V-74M0 0Q-16-24-14-44M0 0Q16-20 15-36" fill="none" stroke="#3f8a2a" stroke-width="5" stroke-linecap="round"/><g transform="translate(0 -74)">'+rep(6,function(i){return '<ellipse cy="-15" rx="8" ry="15" fill="#ffe27a" transform="rotate('+i*60+')"/>'})+'<circle r="9" fill="#f29a2e"/><circle r="4.500" fill="#c96a12"/></g>'}
function tulip(c){return '<path d="M0 0V-54M0 0Q-14-14-14-34" fill="none" stroke="#3f8a2a" stroke-width="5" stroke-linecap="round"/><path d="M-14-76l7 9 7-13 7 13 7-9q4 28-14 28t-14-28z" fill="'+c+'"/>'}
var BUNNY='<path d="M-52 0Q-58-56 0-60 58-56 52 0Z" fill="#f3ece4"/><ellipse cx="-16" cy="-142" rx="12" ry="42" fill="#f3ece4" transform="rotate(-8 -16 -142)"/><ellipse cx="18" cy="-142" rx="12" ry="42" fill="#f3ece4" transform="rotate(10 18 -142)"/><ellipse cx="-16" cy="-140" rx="5" ry="30" fill="#f7a8c4" transform="rotate(-8 -16 -140)"/><ellipse cx="18" cy="-140" rx="5" ry="30" fill="#f7a8c4" transform="rotate(10 18 -140)"/><circle cy="-82" r="35" fill="#fbf6f0"/><circle cx="-13" cy="-88" r="4.500" fill="#2b2152"/><circle cx="13" cy="-88" r="4.500" fill="#2b2152"/><path d="M-5-76h10l-5 6z" fill="#e06a92"/><path d="M0-70q-6 8-12 3M0-70q6 8 12 3" fill="none" stroke="#aa8888" stroke-width="2.500" stroke-linecap="round"/>';
var CHICK='<path d="M-8 0v-8M8 0v-8" stroke="#f2831f" stroke-width="4" stroke-linecap="round"/><circle cy="-28" r="23" fill="#ffd94d"/><path d="M-22-28q-12-4-10-14 10 0 16 8z" fill="#f2c02e"/><circle cx="6" cy="-36" r="3.500" fill="#2b2152"/><path d="M21-34l15 5-14 6z" fill="#f2831f"/><path d="M-2-50q-2-9 5-11M3-50q2-7 8-7" fill="none" stroke="#f2c02e" stroke-width="3" stroke-linecap="round"/>';
var HATCH='<path d="M-30-24l10 9 10-9 10 9 10-9 10 9 10-9A30 28 0 0 1-30-24Z" fill="#fff" transform="translate(0 2)"/>';
var BASKET='<path d="M-54-46Q0-150 54-46" fill="none" stroke="#a8763a" stroke-width="9"/>'+at(-26,-52,.7,egg("#f7a8c4","#a83a6a"),-14)+at(4,-60,.75,egg("#ffe27a","#c96a12"))+at(32,-52,.7,egg("#9be3c0","#1f7a5a"),14)+'<path d="M-62-48H62L48 0H-48Z" fill="#c48d4a"/><path d="M-58-32H58M-54-16H54M-36-48l6 48M-12-48l2 48M12-48l-2 48M36-48l-6 48" stroke="#94642c" stroke-width="4"/>';
var BLOSSOM='<path d="M-8 0Q-2-60-10-110L-46-150M-8-90Q16-116 40-140M-6-60Q-34-84-52-92" fill="none" stroke="#6b4a3a" stroke-width="13" stroke-linecap="round"/><g fill="#f7b6cf">'+each([[-50,-160,34],[-14,-178,38],[30,-160,36],[52,-130,26],[-64,-108,26],[0,-136,34]],function(c){return '<circle cx="'+c[0]+'" cy="'+c[1]+'" r="'+c[2]+'"/>'})+'</g><g fill="#fde3ec">'+each([[-56,-170],[-24,-190],[6,-170],[34,-172],[56,-136],[-10,-142],[-68,-112],[24,-140]],function(c){return '<circle cx="'+c[0]+'" cy="'+c[1]+'" r="8"/>'})+"</g>";
function fly(c){return '<g fill="'+c+'"><ellipse cx="-11" cy="-6" rx="12" ry="9" transform="rotate(28 -11 -6)"/><ellipse cx="11" cy="-6" rx="12" ry="9" transform="rotate(-28 11 -6)"/><ellipse cx="-8" cy="8" rx="8" ry="6"/><ellipse cx="8" cy="8" rx="8" ry="6"/></g><path d="M0-12V12M0-12l-5-8M0-12l5-8" stroke="#2b2152" stroke-width="3" stroke-linecap="round"/>'}
var PARASOL='<path d="M0 0V-142" stroke="#7a5a3a" stroke-width="7"/><path d="M-96-102Q-80-182 0-188 80-182 96-102Z" fill="#ff6b5d"/><path d="M-58-102Q-50-172 0-188-16-162-20-102ZM20-102Q16-162 0-188 50-172 58-102Z" fill="#fff"/>';
var BOAT='<path d="M-60-30H60L42 0H-42Z" fill="#a83a17"/><path d="M-3-170V-32H-62Z" fill="#fff"/><path d="M6-150V-32H52Z" fill="#ffd166"/>';
var LIGHT='<path d="M-60 6Q-40-30 0-28T64 6Z" fill="#5b6b70"/><path d="M-26-22L-17-170H17L26-22Z" fill="#fff"/><path d="M-24-52L-21.500-88H21.500L24-52ZM-19.500-122L-17.500-150H17.500L19.500-122Z" fill="#e0453a"/><path d="M-22-170H22V-178H-22ZM-13-178V-202H13V-178ZM-18-202L0-220 18-202Z" fill="#26343a"/><path d="M-9-198H9V-180H-9Z" fill="#ffe27a"/>';
var BUCKET='<path d="M-40 0L-32-60H32L40 0Z" fill="#4fc3c3" transform="rotate(180 0 -30)"/><path d="M-38-60Q0-122 38-60" fill="none" stroke="#fff" stroke-width="6"/>';
var CASTLE='<g fill="#f0d6a0"><path d="M-70 0V-50H-62V-58H-52V-50H-44V-58H-34V-50H34V-58H44V-50H52V-58H62V-50H70V0Z"/><path d="M-26-50V-92H-18V-100H-6V-92H6V-100H18V-92H26V-50Z"/></g><path d="M-12 0V-22Q0-36 12-22V0Z" fill="#b98a48"/><path d="M0-100V-134" stroke="#7a5a3a" stroke-width="4"/><path d="M2-134L28-125 2-116Z" fill="#e0453a"/>';
var BALL='<circle cy="-28" r="28" fill="#fff"/><path d="M0-56Q-26-28 0 0-28-4-28-28T0-56Z" fill="#e0453a"/><path d="M0-56Q26-28 0 0 28-4 28-28T0-56Z" fill="#4fa3e0"/>';
var CONE='<path d="M-20-56L0 0 20-56Z" fill="#d99a4a"/><path d="M-14-40L8-22M14-40L-8-22" stroke="#a86c26" stroke-width="2.500"/><path d="M-26-54Q-32-74-14-78-14-96 4-102 2-90 16-82 32-72 26-54Z" fill="#fff8ea"/><path d="M10-84L30-116" stroke="#6b3a1e" stroke-width="8"/>';
var GULL='<path d="M-26 0Q-14-16 0 0 14-16 26 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>';
var PUMPKIN='<g transform="translate(0 -32)"><path d="M-4-34q-2-14 9-19l6 6q-8 4-6 14z" fill="#4f7d1f"/><ellipse cx="-22" rx="24" ry="32" fill="#d9660f"/><ellipse cx="22" rx="24" ry="32" fill="#d9660f"/><ellipse rx="24" ry="35" fill="#f2831f"/></g>';
var FACE='<g transform="translate(0 -32)">'+mv("a-glow",'<path d="M-25-6l9-14 9 14zM7-6l9-14 9 14zM-28 8q28 16 56 0-6 20-28 20T-28 8z" fill="#ffe27a"/>')+"</g>";
var BATP='<path d="M0 0q-6-9-9-1-14-14-31-3 13 1 14 12 9-6 16 2 5-3 10 9 5-12 10-9 7-8 16-2 1-11 14-12-17-11-31 3-3-8-9 1z"/>';
var BAT='<g fill="#120a20">'+BATP+"</g>";
var GHOST='<path d="M-34 0V-56Q-34-92 0-92T34-56V0L22-12 11 0 0-12-11 0-22-12Z" fill="#f4f0ff" opacity=".93"/><ellipse cx="-11" cy="-58" rx="5" ry="8" fill="#2a1745"/><ellipse cx="11" cy="-58" rx="5" ry="8" fill="#2a1745"/><ellipse cy="-38" rx="7" ry="9" fill="#2a1745"/>';
var HAUNT='<g fill="#0e0718"><path d="M-80 0V-120H-28V-170H32V-96H84V0Z"/><path d="M-92-116L-54-180-16-116ZM-40-166L2-246 44-166ZM24-92L58-146 94-92Z"/><path d="M0-240v-24M-7-256H7" stroke="#0e0718" stroke-width="4"/></g>'+mv("a-glow",'<g fill="#ffc24d"><path d="M-64-92h20v28h-20zM-8-146h20v32H-8zM48-70h20v24H48zM-64-44h20v24h-20z"/></g>')+'<path d="M-54-92v28M-64-78h20M2-146v32M-8-130h20M58-70v24M48-58h20" stroke="#0e0718" stroke-width="3"/><path d="M-12 0V-44Q4-60 20-44V0Z" fill="#7a3b1a"/>';
var CAULDRON='<path d="M-20 4l-8 10M20 4l8 10" stroke="#0e0718" stroke-width="8" stroke-linecap="round"/><path d="M-46-62H46Q62 6 0 6T-46-62Z" fill="#1b1030"/><rect x="-56" y="-74" width="112" height="16" rx="8" fill="#33214f"/><path d="M-44-72Q-34-92-20-80-10-98 6-82 20-96 30-80 42-88 44-72Z" fill="#8cf25a"/>'+mv("a-bob",'<g fill="#8cf25a"><circle cx="-16" cy="-108" r="7"/><circle cx="10" cy="-120" r="10"/><circle cx="26" cy="-102" r="5"/></g>');
var WITCH='<g fill="#120a20" stroke="#120a20" stroke-linejoin="round" stroke-linecap="round"><path d="M-70 14L70-2" stroke-width="5"/><path d="M62-10l34-8-4 12 8 8-36 2z"/><path d="M-14 8Q-16-22 8-28L26 2 8 20-4 40H-14L-8 16Z"/><path d="M2-26l-26 20" stroke-width="6"/><circle cx="4" cy="-38" r="9"/><path d="M-18-42L18-50 8-54 4-80-6-50Z"/><path d="M10-36q14 2 22-8-2 16-18 18z"/></g>';
var TREE='<g fill="none" stroke="#120a20" stroke-linecap="round"><path d="M0 0Q15-120-10-230" stroke-width="26"/><path d="M-5-140Q-55-180-75-250M-8-200Q35-260 45-320M-10-220Q-25-280-10-340M-55-195Q-95-200-115-230" stroke-width="11"/></g>';
var WEB='<g fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2"><path d="M0 0L-190 20M0 0L-160 100M0 0L-90 160M0 0L-10 190M-60 6Q-56 30-50 32-34 46-30 54-14 52-4 60M-115 12Q-106 56-98 62-72 88-56 98-28 102-6 114M-165 17Q-152 82-138 88-104 122-79 140-40 150-9 165"/></g>';
var SPIDER='<path d="M0-90V0" stroke="#fff" stroke-opacity=".5" stroke-width="2"/><g stroke="#c9a6ff" stroke-width="3" fill="none" stroke-linecap="round"><path d="M-8 6Q-24-6-28 6M-9 11Q-26 6-30 18M-8 15Q-20 18-22 30M8 6Q24-6 28 6M9 11Q26 6 30 18M8 15Q20 18 22 30"/></g><circle cy="12" r="12" fill="#c9a6ff"/><circle cx="-4" cy="14" r="2" fill="#1b1030"/><circle cx="4" cy="14" r="2" fill="#1b1030"/>';
var CLOUD='<g fill="#fff"><ellipse rx="90" ry="26"/><ellipse cx="36" cy="-20" rx="52" ry="32"/><ellipse cx="-30" cy="-12" rx="38" ry="24"/></g>';

/* ---------- patterns ---------- */
function bulbs(c){return '<path d="M0 1Q30 9 60 1T120 1 180 1 240 1" fill="none" stroke="#fff" stroke-opacity=".45"/>'+rep(8,function(i){return '<ellipse cx="'+(15+i*30)+'" cy="'+(i%2?5:9)+'" rx="3.2" ry="4.6" fill="'+c[i%c.length]+'"/>'})}
function bunting(c){return '<path d="M0 1H240" stroke="#fff" stroke-opacity=".5"/>'+rep(8,function(i){return '<path d="M'+(5+i*30)+' 1h20l-10 12z" fill="'+c[i%c.length]+'"/>'})}
function snowEdge(c){return '<path d="M0 12V7Q20 1 44 6T92 5 140 7 190 4 240 7V12Z" fill="'+c+'"/>'}
function grass(c){return '<path d="M0 12'+rep(40,function(i){return 'L'+(i*6+3)+' '+(3+i*7%5)+'L'+(i*6+6)+' 12'})+'Z" fill="'+c+'"/>'}
var ICICLES='<path d="M0 0H240V6Q228 14 216 6T190 8 166 5 140 9 112 5 84 9 58 5 30 9 0 6Z" fill="#fff"/>';
var FLAKE='<g fill="none" stroke="#fff" stroke-width="1.700" stroke-linecap="round">'+each([0,60,120],function(a){return '<path transform="rotate('+a+' 12 12)" d="M12 2V22M9 4.500l3 2.500 3-2.500M9 19.500l3-2.500 3 2.500"/>'})+"</g>";
var DOT='<circle cx="12" cy="12" r="5" fill="#fff"/>',STAR='<path d="M12 2l3 7 7 .6-5.400 4.800L18.400 22 12 17.800 5.600 22l1.800-7.600L2 9.600 9 9z" fill="#ffd166"/>';
function small(s,inner){return '<g transform="translate(12 13) scale('+s+')">'+inner+"</g>"}
function ink(c,d){return d.replace(/(fill|stroke)="#[0-9a-f]{3,6}"/g,'$1="'+c+'"')} /* one-colour copy of a drawing */
var BATHANG=rep(8,function(i){return '<path d="M'+(15+i*30)+" 0V"+(i%2?4:8)+'" stroke="#fff" stroke-opacity=".4"/>'+(i%2?'<circle cx="'+(15+i*30)+'" cy="7" r="4" fill="#f2831f"/>':'<g fill="#c9a6ff" transform="translate('+(15+i*30)+' 9) scale(.34)">'+BATP+"</g>")});

/* the year the New Year look is about: the one that is starting */
var NOW=new Date(),YEAR=NOW.getMonth()>5?NOW.getFullYear()+1:NOW.getFullYear();

var S={
christmas:{bar:"#5f1420",page:["#edf4f7","#dbe8ee","#c9dbe3"],pop:"#ffd166",trio:["#ffd166","#7fd6a0","#ff9a9a"],
  hang:bulbs(BULBS),edge:snowEdge("#fff"),cap:ICICLES,tile:[FLAKE,small(.085,at(0,110,1,PINE)),STAR],hide:"rays glow atom",
  logo:'<path d="M2 11Q10-16 36-15 51-13 54 1 46-5 41-3L44 9Z" fill="#d7263d"/><path d="M0 15Q-1 7 7 7L40 4Q48 4 48 10T41 16L7 19Q1 19 0 15Z" fill="#fff"/><circle cx="55" cy="4" r="6" fill="#fff"/>',
  sky:"linear-gradient(100deg,#3b0f1c 0%,#1d2436 42%,#0f3444 72%,#0b2233 100%)",
  art:'<path d="M760 250Q960 90 1180 190T1600 130V300Q1420 210 1200 300T760 250Z" fill="#7df0b5" opacity=".13"/><path d="M1000 330Q1180 230 1330 300T1600 270V370Q1420 330 1290 390T1000 330Z" fill="#6ec6ff" opacity=".12"/>'+
    at(1300,250,1.5,mv("a-fly",SLEIGH))+land("#4f7d92","#2f5569","#f2f9fc")+
    at(470,690,.9,house("#8b3a34","#5a2426",1,"#ffd98a"))+at(230,726,.7,SNOWPINE)+at(330,716,.5,SNOWPINE)+
    at(1520,706,.95,SMOKE+house("#a8453c","#5a2426",1,"#ffd98a"))+at(1175,790,.72,SNOWPINE)+
    at(1345,858,1.72,XTREE)+at(1500,842,1,SNOWMAN)+at(1228,858,.9,gift("#2f8f6a","#ffd166"))+at(1274,866,.7,gift("#d7263d","#fff"))+at(1420,862,.85,gift("#6ec6ff","#d7263d")),
  row:strip("#a9c8d6","#fff")+rep(6,function(i){return at([60,150,520,610,980,1060][i],[168,176,182,176,160,164][i],[.5,.34,.55,.38,.4,.55][i],SNOWPINE)})+at(330,182,.75,house("#a8453c","#5a2426",1,"#ffd98a"))+at(770,190,.72,SNOWMAN)+at(1180,178,.7,house("#a8453c","#5a2426",1,"#ffd98a"))+at(1330,196,.8,XTREE)+at(1388,200,.5,gift("#2f8f6a","#ffd166"))+at(1276,200,.45,gift("#d7263d","#fff"))+at(1460,194,.8,SNOWMAN)+at(1555,186,.6,SNOWPINE),
  bits:[FLAKE,DOT,DOT],move:"fall",hi:["Nollaig shona","Happy Christmas!"]},
newyear:{bar:"#1d1f4d",page:["#f0f0fa","#e1e1f3","#cfd0e8"],pop:"#ffd166",trio:["#ffd166","#f0a3cb","#7fdcdc"],
  hang:bunting(["#ffd166","#f0a3cb","#4fc3c3","#fff"]),edge:snowEdge("#dfe8f7"),cap:bunting(["#ffd166","#f0a3cb","#4fc3c3","#fff"]),tile:[STAR,FLAKE,small(.2,'<g transform="translate(0 80)">'+balloon("#f0a3cb")+"</g>")],hide:"rays moon glow atom",
  logo:'<path d="M33-24L49 7Q34 14 16 9Z" fill="#f0a3cb"/><path d="M27-12L40-10M22-1L46 1" stroke="#16324F" stroke-width="4"/><circle cx="33" cy="-25" r="5.500" fill="#ffd166"/>',
  sky:"linear-gradient(100deg,#15163f 0%,#1b1d52 40%,#2c1f5c 70%,#151238 100%)",
  art:burst(1300,200,130,"#ffd166",24)+burst(1510,170,90,"#4fc3c3",18,1.3)+burst(1160,400,75,"#f0a3cb",18,2.1)+burst(1110,130,62,"#9ccc65",16,.7)+burst(1540,400,70,"#ff9a6b",16,2.8)+
    '<text x="1370" y="468" text-anchor="middle" font-family="Sora,system-ui,sans-serif" font-weight="800" font-size="118" letter-spacing="4" fill="#ffd166" stroke="#fff3cf" stroke-width="3">'+YEAR+"</text>"+
    at(900,752,1,town("#3d3685",15,48,18))+land("#4a5a94","#2e3a70","#e3eafb")+at(470,690,.9,house("#4a4288","#2a2560",1,"#ffd98a"))+at(230,726,.7,SNOWPINE)+at(330,716,.5,SNOWPINE)+
    at(1380,790,1.05,CLOCK)+at(1230,850,1,SNOWPINE)+at(1540,842,.9,SNOWPINE)+mv("a-sway",at(1290,870,1,balloon("#f0a3cb"),-8)+at(1312,870,1.1,balloon("#ffd166"),6)+at(1476,864,1,balloon("#4fc3c3"),8)),
  row:at(0,176,.62,town("#4a4a8f",54,48,14))+strip("#b9c4e3","#fff")+at(330,184,.75,house("#5a4f9c","#2a2560",1,"#ffd98a"))+rep(5,function(i){return at([90,560,700,1040,1580][i],184,[.5,.55,.38,.45,.5][i],SNOWPINE)})+at(900,190,.7,balloon("#f0a3cb"),-6)+at(922,190,.8,balloon("#ffd166"),6)+at(1180,178,.68,house("#5a4f9c","#2a2560",1,"#ffd98a"))+at(1360,186,.6,CLOCK)+at(1450,196,.85,balloon("#f0a3cb"),-8)+at(1474,196,.95,balloon("#ffd166"),4)+at(1498,196,.8,balloon("#4fc3c3"),12),
  bits:[DOT,FLAKE,'<rect x="7" y="9" width="10" height="5" fill="#ffd166"/>','<rect x="7" y="9" width="10" height="5" fill="#f0a3cb"/>'],move:"fall",hi:["Athbhliain faoi mhaise","Happy New Year!"]},
patrick:{bar:"#0b5a32",page:["#eaf6ed","#d7ecdc","#c0dec9"],pop:"#ffc24d",trio:["#ffc24d","#6fe09a","#fff"],
  hang:bunting(["#1fa35b","#fff","#ff9a3d"]),edge:grass("#57c46a"),cap:bunting(["#1fa35b","#fff","#ff9a3d"]),tile:[small(.72,shamrock("#3aa757")),small(.72,shamrock("#3aa757")),small(.17,'<g transform="translate(0 40)">'+HAT+"</g>")],hide:"rays moon glow atom",
  logo:at(51,7,1.35,shamrock("#3ddc78")),
  sky:"linear-gradient(100deg,#0a3d22 0%,#0e5230 40%,#12614f 72%,#0d4552 100%)",
  art:at(1180,170,1,'<g opacity=".3">'+CLOUD+"</g>")+at(1500,120,.8,'<g opacity=".25">'+CLOUD+"</g>")+'<g fill="none" stroke-width="17" opacity=".88">'+each(["#ef5350","#ff9a3d","#ffe066","#57c46a","#4aa8e0","#5c6bc0","#9b6bd0"],function(c,i){return '<path d="M'+(960+i*17)+" 800A"+(360-i*17)+" "+(500-i*17)+" 0 0 1 "+(1680-i*17)+' 800" stroke="'+c+'"/>'})+"</g>"+land("#2f8f45","#176332")+
    at(470,688,.9,house("#f4efe2","#b98a48",0,"#ffd98a"))+at(1180,716,1.2,TOWER)+at(1290,742,.8,sheep("#ff9a3d"))+
    at(1410,846,1.25,POT)+at(1540,842,.95,HARP)+at(1270,852,.85,HAT,-8)+at(700,768,.7,sheep("#ff9a3d"))+
    rep(10,function(i){return at(1060+i*58,880+i*31%50,1.5+i%3*.5,shamrock(i%2?"#57c46a":"#3aa757"),i*23%40-20)})+rep(8,function(i){return at(50+i*110,850+i*37%60,1.5,shamrock("#3aa757"),i*17%30-15)}),
  row:'<g fill="none" stroke-width="9" opacity=".75">'+each(["#ef5350","#ff9a3d","#ffe066","#57c46a","#4aa8e0","#9b6bd0"],function(c,i){return '<path d="M'+(1130+i*9)+" 200A"+(230-i*9)+" "+(190-i*9)+" 0 0 1 "+(1590-i*9)+' 200" stroke="'+c+'"/>'})+"</g>"+strip("#7ccf8b","#2f8f45")+at(150,160,.6,TOWER)+at(330,178,.72,house("#fffaf0","#b98a48",0,"#ffd98a"))+at(520,188,.8,sheep("#ff9a3d"))+at(600,192,.6,sheep("#1fa35b"))+at(860,190,.55,HARP)+at(1060,186,.8,sheep("#ff9a3d"))+at(1210,160,.5,TOWER)+at(1450,196,.72,POT)+at(1350,198,.6,HAT,-6)+at(1550,190,.6,HARP)+
    rep(18,function(i){return at(40+i*90,206,.8+i%3*.25,shamrock("#8fe3a0"),i*23%40-20)}),
  bits:['<g transform="translate(12 13) scale(.72)">'+shamrock("#57d685")+"</g>"],move:"drift",hi:["Lá Fhéile Pádraig sona","Happy St Patrick’s Day!"]},
easter:{bar:"#4b2a6b",page:["#fbf1f7","#f3e2ee","#e6cede"],pop:"#ffe27a",trio:["#ffe27a","#9be3c0","#f7b6cf"],
  hang:bunting(["#ffe27a","#f7a8c4","#9be3c0","#a9d4ff"]),edge:grass("#6fbf4f"),cap:bunting(["#ffe27a","#f7a8c4","#9be3c0","#a9d4ff"]),tile:[small(.24,egg("#c06a98","#fff")),small(.5,fly("#8a6ac0")),small(.24,egg("#c06a98","#fff"))],hide:"rays moon stars glow atom",
  logo:'<g stroke="#e9c9d8" stroke-width="2"><ellipse cx="18" cy="-11" rx="8" ry="18" fill="#fff" transform="rotate(-10 18 -11)"/><ellipse cx="40" cy="-11" rx="8" ry="18" fill="#fff" transform="rotate(14 40 -11)"/></g><ellipse cx="18" cy="-10" rx="3.500" ry="12" fill="#f7a8c4" transform="rotate(-10 18 -10)"/><ellipse cx="40" cy="-10" rx="3.500" ry="12" fill="#f7a8c4" transform="rotate(14 40 -10)"/>',
  sky:"linear-gradient(100deg,#2b2152 0%,#3a3a78 42%,#42689a 74%,#6c97b5 100%)",
  art:'<circle cx="1480" cy="170" r="130" fill="#ffe9a8" opacity=".18"/><circle cx="1480" cy="170" r="62" fill="#ffe9a8" opacity=".9"/>'+at(1190,210,1,'<g opacity=".6">'+CLOUD+"</g>")+at(1420,300,.8,'<g opacity=".55">'+CLOUD+"</g>")+land("#4f8f3a","#2c5f24")+
    at(470,688,.9,house("#f4efe2","#8a5a8f",0,"#ffe9a8"))+at(1545,722,1.45,BLOSSOM)+at(1180,724,.95,BLOSSOM)+at(1265,738,.8,sheep())+at(700,768,.7,sheep())+
    at(1385,800,1.15,BUNNY)+at(1290,862,1.05,BASKET)+at(1400,838,1.3,egg("#a9d4ff","#2b5fa8"),8)+at(1462,850,1,egg("#f7a8c4","#a83a6a"),-10)+at(1520,862,1.05,CHICK)+at(1578,858,1,CHICK+HATCH)+
    mv("a-bob",at(1290,480,1.3,fly("#ffd94d")))+mv("a-bob",at(1470,440,1,fly("#f7a8c4")),1.6)+mv("a-bob",at(1160,420,.9,fly("#9be3c0")),2.4)+
    each([[1070,860],[1110,884],[1180,872],[1210,896]],function(p,i){return at(p[0],p[1],.95,i%2?tulip("#f26a8d"):daff())})+rep(7,function(i){return at(60+i*140,880+i*23%40,.8,i%2?daff():tulip(["#f26a8d","#c9a6ff","#ffb35c","#f26a8d"][i/2]))}),
  row:at(240,50,.5,CLOUD)+at(900,40,.45,CLOUD)+at(1290,50,.5,CLOUD)+strip("#a5d68a","#5fa843")+at(110,166,.68,BLOSSOM)+at(330,178,.72,house("#fffaf0","#8a5a8f",0,"#ffe9a8"))+at(520,188,.75,sheep())+at(590,192,.5,sheep())+at(780,196,.62,BASKET)+at(870,198,.7,CHICK)+at(1040,176,.68,BLOSSOM)+at(1150,188,.75,sheep())+at(1330,190,.72,BUNNY)+at(1400,188,.55,egg("#ffe27a","#c96a12"),8)+at(1256,198,.6,BASKET)+at(1450,198,.7,CHICK)+at(1550,176,.75,BLOSSOM)+
    rep(14,function(i){return at(40+i*118,210,.55,i%2?daff():tulip(i%4?"#c9a6ff":"#f26a8d"))})+mv("a-bob",at(690,90,.9,fly("#c9a6ff"))),
  bits:['<path d="M12 3C18 5 20 12 12 21 4 12 6 5 12 3Z" fill="#fbc3d8"/>'],move:"drift",hi:["Cáisc shona","Happy Easter!"]},
summer:{bar:"#0b4f6c",page:["#fdf6e6","#f8ebcd","#ebd9b0"],pop:"#ffd94d",trio:["#ffd94d","#7fe0e0","#ff9f8a"],
  hang:bunting(["#ffd166","#ff8a65","#4fc3c3","#fff"]),edge:'<path d="M0 12V7Q15 0 30 7T60 7 90 7 120 7 150 7 180 7 210 7 240 7V12Z" fill="#5fd0e0"/>',cap:bunting(["#ffd166","#ff8a65","#4fc3c3","#fff"]),
  tile:['<circle cx="12" cy="12" r="5" fill="#f2a83a"/><path d="M12 1v4M12 19v4M1 12h4M19 12h4M4 4l3 3M17 17l3 3M20 4l-3 3M7 17l-3 3" stroke="#f2a83a" stroke-width="2" stroke-linecap="round"/>',small(.2,'<g transform="translate(0 52)">'+CONE+"</g>"),'<path d="M1 12q5.500-7 11 0t11 0" fill="none" stroke="#1b8fa5" stroke-width="2.500" stroke-linecap="round"/>'],hide:"rays moon stars glow atom",
  logo:'<path d="M6 20h52" stroke="#0b1620" stroke-width="5" stroke-linecap="round"/><path d="M8 19h21v6a10.500 9 0 0 1-21 0zM35 19h21v6a10.500 9 0 0 1-21 0z" fill="#0b1620"/><path d="M12 22l5-1M39 22l5-1" stroke="#fff" stroke-width="2" stroke-linecap="round"/>',
  sky:"linear-gradient(100deg,#0a3a52 0%,#0d4f6b 40%,#1b7f95 68%,#f0a35a 120%)",
  art:'<circle cx="1390" cy="250" r="220" fill="#ffe08a" opacity=".16"/><g transform="translate(1390 250)">'+mv("a-spin",'<circle r="164" fill="none"/><g stroke="#ffd94d" stroke-width="12" stroke-linecap="round">'+rep(12,function(i){return '<path transform="rotate('+i*30+')" d="M0-122v-34"/>'})+"</g>")+'</g><circle cx="1390" cy="250" r="96" fill="#ffd94d"/>'+
    at(1170,180,.8,'<g opacity=".5">'+CLOUD+"</g>")+mv("a-bob",at(1180,330,1.2,GULL)+at(1250,370,.8,GULL))+at(1560,420,.9,GULL)+
    '<path d="M0 690H1600V1000H0Z" fill="#137a94"/><path d="M0 690Q200 640 420 690Z" fill="#2c6b4a"/>'+at(330,668,.8,LIGHT)+mv("a-sway",'<g fill="none" stroke="#bff0f5" stroke-width="5" stroke-linecap="round" opacity=".55"><path d="M1020 730h70M1280 752h90M1500 716h80M1130 790h60M120 730h90M420 748h70M700 728h90"/></g>')+
    at(1560,712,1.15,LIGHT)+at(1190,744,1.1,mv("a-sway",BOAT))+at(760,722,.5,BOAT)+
    '<path d="M0 850C200 800 420 860 640 830S900 850 1000 840 1400 780 1600 800V1000H0Z" fill="#7a5630"/><path d="M0 850C200 800 420 860 640 830S900 850 1000 840 1400 780 1600 800" fill="none" stroke="#f0d6a0" stroke-width="22"/>'+
    at(1465,862,1.25,PARASOL)+at(1330,862,1,CASTLE)+at(1235,872,.8,BUCKET)+at(1545,868,1.1,BALL)+at(1100,872,1.1,CONE,10),
  row:'<circle cx="1480" cy="60" r="42" fill="#ffd94d"/><g stroke="#ffd94d" stroke-width="6" stroke-linecap="round">'+rep(12,function(i){return '<path transform="translate(1480 60) rotate('+i*30+')" d="M0-52v-12"/>'})+"</g>"+'<path d="M0 140H1600V220H0Z" fill="#43b5c8"/><path d="M0 140Q160 96 330 140Z" fill="#4f9d6a"/><g stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".6"><path d="M420 156h50M640 150h70M900 158h40M1120 152h60M1260 160h44"/></g>'+at(180,124,.5,LIGHT)+at(560,162,.62,BOAT)+at(1040,160,.55,BOAT)+at(1160,148,.5,LIGHT)+at(760,60,1,GULL)+at(820,82,.7,GULL)+at(1270,60,.9,GULL)+
    '<path d="M0 184Q200 164 420 184T840 182 1240 178 1600 178V220H0Z" fill="#f0d08c"/>'+at(330,200,.62,PARASOL)+at(430,204,.62,CASTLE)+at(720,204,.55,BUCKET)+at(800,204,.6,BALL)+at(930,206,.7,CONE,8)+at(1340,202,.6,CASTLE)+at(1250,204,.5,BUCKET)+at(1430,202,.7,PARASOL)+at(1520,204,.65,BALL)+at(1570,206,.7,CONE,8),
  bits:['<circle cx="12" cy="12" r="9" fill="#fff" fill-opacity=".25" stroke="#fff" stroke-width="1.500"/><path d="M7 10q1-4 5-4" fill="none" stroke="#fff" stroke-width="1.500" stroke-linecap="round"/>'],move:"rise",hi:["Samhradh sona","Happy summer!"]},
halloween:{bar:"#2b1a45",page:["#fbf1e6","#f5e2cf","#e6cdb4"],pop:"#ffae4d",trio:["#ffae4d","#9df07a","#c9a6ff"],
  hang:BATHANG,cap:BATHANG,edge:'<path d="M0 12'+rep(20,function(i){return "V"+(i%2?5:8)+"h2l2-"+(i%2?4:3)+" 2 "+(i%2?4:3)+"h2V12h4"})+'Z" fill="#f2831f"/>',
  tile:[small(.3,'<g fill="#5b3a86">'+BATP+"</g>"),small(.28,'<g transform="translate(0 32)">'+PUMPKIN+"</g>"),small(.3,'<g fill="#5b3a86">'+BATP+"</g>")],hide:"rays moon glow atom",
  logo:at(50,18,.36,PUMPKIN+FACE),
  sky:"linear-gradient(100deg,#1b1030 0%,#2a1745 42%,#4a2358 72%,#7a3b4b 110%)",
  art:'<circle cx="1370" cy="270" r="205" fill="#ffb35c" opacity=".13"/><circle cx="1370" cy="270" r="138" fill="#ffd9a0"/><g fill="#eab877"><circle cx="1330" cy="230" r="22"/><circle cx="1412" cy="322" r="30"/><circle cx="1404" cy="208" r="13"/></g>'+mv("a-bob",at(1352,290,1.25,WITCH))+
    at(1600,0,1.15,WEB)+mv("a-bob",at(1480,150,1,SPIDER),1)+mv("a-bob",at(1170,200,1.3,BAT)+at(1120,290,.8,BAT))+mv("a-bob",at(1530,380,1.1,BAT)+at(1220,420,.9,BAT),2)+
    land("#2b1a3d","#170d26")+at(470,690,.9,HAUNT)+at(1215,716,1.15,HAUNT)+at(1560,830,1,TREE)+
    mv("a-bob",at(1440,720,1,GHOST))+mv("a-bob",at(1040,720,.7,GHOST),1.5)+mv("a-bob",at(260,740,.7,GHOST),2)+
    at(1385,866,1.15,CAULDRON)+at(1265,872,1.2,PUMPKIN+FACE)+at(1490,876,1.4,PUMPKIN+FACE)+at(1565,880,.8,PUMPKIN)+at(120,880,.9,PUMPKIN+FACE)+at(520,880,.9,PUMPKIN+FACE),
  row:'<circle cx="1470" cy="62" r="48" fill="#ffc46b"/>'+at(1455,66,.6,BAT)+at(1330,50,.8,BAT)+at(620,60,.9,BAT)+at(690,90,.6,BAT)+strip("#6a4a8c","#2b1a45")+at(170,162,.55,HAUNT)+at(60,180,.5,TREE)+at(330,186,.62,GHOST)+at(450,200,.65,PUMPKIN+FACE)+at(530,202,.5,PUMPKIN)+at(790,198,.62,CAULDRON)+at(890,202,.6,PUMPKIN+FACE)+at(1050,180,.62,GHOST)+at(1190,166,.6,HAUNT)+at(1320,200,.66,CAULDRON)+at(1400,204,.8,PUMPKIN+FACE)+at(1470,186,.6,GHOST)+at(1565,190,.52,TREE)+at(1520,206,.55,PUMPKIN),
  bits:['<g transform="translate(12 11) scale(.3)" fill="#c9a6ff">'+BATP+"</g>",'<path d="M12 2Q19 8 12 22 5 8 12 2M12 4V20" fill="#d9660f" stroke="#8a3a08"/>'],move:"drift",hi:["Oíche Shamhna shona","Happy Halloween!"]}
};
var LINK={christmas:1,easter:1,summer:1,halloween:1}; /* looks that have Holiday science sets to link to */

/* ---------- putting it on the page ---------- */
var NS="http://www.w3.org/2000/svg",undo=[],watching=false,now="";
function svg(w,h,b,x){return '<svg xmlns="'+NS+'" viewBox="'+(x||0)+" 0 "+w+" "+h+'" '+(x?'preserveAspectRatio="xMaxYMax meet"':'width="'+w+'" height="'+h+'"')+">"+b+"</svg>"}
function uri(s){return 'url("data:image/svg+xml,'+encodeURIComponent(s)+'")'}
function pat(w,h,b){return uri(svg(w,h,b))}
function add(el,parent,before){parent.insertBefore(el,before||null);undo.push(function(){el.remove()})}
function hide(){undo.splice(0).reverse().forEach(function(f){f()});now=""}
/* pages in dark mode keep their dark background, so check what the page is using before changing it */
function tone(){var c=document.documentElement.classList;c.remove("ssn-light");
  var m=getComputedStyle(document.body).backgroundColor.match(/[\d.]+/g)||[0,0,0];
  if(now&&!document.querySelector("body>.bg")&&+m[0]+ +m[1]+ +m[2]>600)c.add("ssn-light")}
function show(k){
  hide();var s=S[k];if(!s)return;now=k;
  var bg=document.querySelector("body>.bg"),st=document.createElement("style"),B="header.top,header.bar,body>nav.nav",
    hang=pat(240,18,s.hang),edge=pat(240,12,s.edge),F="body>footer,.sitefoot";
  try{sessionStorage.setItem("fios-season-now",k)}catch(e){}
  var css="@media screen{"+B+"{background:"+hang+" 0 0/240px 18px repeat-x,"+edge+" 0 100%/240px 12px repeat-x,"+s.bar+"!important}"+
    ".ssn-logo{overflow:visible!important}.ssn-row{height:clamp(120px,15vw,220px);margin:28px 0 0;overflow:hidden;pointer-events:none}.ssn-row svg{display:block;width:100%;height:100%}::selection{background:"+s.bar+";color:#fff}@keyframes ssn-in{from{opacity:0}}";
  if(bg){
    css+=":root{--gold:"+s.pop+"!important}.lvl,.foot a,.foot button:not(.fb-btn){text-shadow:0 0 3px #0b1620,0 1px 10px #0b1620}.ssn-sky,.ssn-bg{position:absolute;inset:0;animation:ssn-in .8s both}.ssn-sky{background:"+s.sky+"}body>footer.foot{background:rgba(10,22,30,.78)}@media(min-width:701px){.ssn-row{display:none}}.bg .float{display:none}"+
      s.hide.split(" ").map(function(x){return x==="stars"?"#stars":".b-"+x}).join(",")+"{display:none}"+
      ".ssn-hang{position:absolute;inset:0 0 auto;height:27px;background:"+hang+" 0 0/360px 27px repeat-x}@media(max-width:660px){.ssn-hang{height:16px;background-size:213px 16px}}"+
      ".ssn-bit{position:absolute;opacity:.55;animation:ssn-"+s.move+" linear infinite}.ssn-bit svg{position:static;display:block;width:100%;height:100%}"+
      "@keyframes ssn-fall{from{transform:translate(0,-110vh)}to{transform:translate(5vw,110vh) rotate(200deg)}}@keyframes ssn-rise{from{transform:translateY(110vh)}to{transform:translate(3vw,-110vh)}}"+
      "@keyframes ssn-drift{from{transform:translate(-8vw,-110vh) rotate(-60deg)}50%{transform:translate(4vw,0) rotate(50deg)}to{transform:translate(-4vw,110vh) rotate(160deg)}}"+
      /* moving parts of the scene */
      ".ssn-bg g[class^=a-]{transform-box:fill-box;transform-origin:center}.a-bob{animation:ssn-bob 5s ease-in-out infinite alternate}@keyframes ssn-bob{from{transform:translateY(-10px)}to{transform:translateY(12px)}}"+
      ".ssn-bg g.a-sway{transform-origin:50% 100%;animation:ssn-sway 4s ease-in-out infinite alternate}@keyframes ssn-sway{from{transform:rotate(-2deg)}to{transform:rotate(2.5deg)}}"+
      ".a-spin{animation:ssn-spin 40s linear infinite}@keyframes ssn-spin{to{transform:rotate(360deg)}}.a-glow{animation:ssn-glow 2.2s ease-in-out infinite alternate}@keyframes ssn-glow{from{opacity:.55}}"+
      ".a-burst{animation:ssn-burst 4.5s ease-out infinite}@keyframes ssn-burst{0%{transform:scale(.1);opacity:0}12%{opacity:1}45%{transform:scale(1);opacity:1}80%{transform:scale(1.04);opacity:.75}100%{transform:scale(1.08);opacity:0}}"+
      ".a-fly{animation:ssn-fly 26s linear infinite}@keyframes ssn-fly{0%{transform:translate(260px,60px)}70%,100%{transform:translate(-1250px,-110px)}}"+
      /* cards, buttons and search box */
      ".pick .pe{background:"+s.trio[0]+"!important}.pick.st .pe{background:"+s.trio[1]+"!important}.pick.pr .pe{background:"+s.trio[2]+"!important}.sbox{box-shadow:0 14px 40px rgba(0,0,0,.35),0 0 0 4px "+s.pop+"66!important}"+
      ".card .pic{position:relative}.card .pic::after{content:'';position:absolute;inset:0;background:"+(s.cap?pat(240,16,s.cap)+" 0 0/240px 16px repeat-x,":"")+edge+" 0 100%/240px 12px repeat-x}.card:hover,.card:focus-visible{border-color:"+s.pop+"}"+
      ".ssn-hi{color:var(--gold);text-decoration:none}a.ssn-hi:hover{text-decoration:underline}.ssn-hi i{font-style:normal;color:var(--ink);margin-right:.5em}@media(max-width:660px){.ssn-hi i{display:none}}";
  }else{
    var p=s.page,band=uri(svg(600,220,s.row,1000)),tile=pat(260,260,'<g opacity=".13">'+at(30,30,1.5,s.tile[0])+at(160,80,1.4,s.tile[1])+at(70,170,1.3,s.tile[2])+at(200,210,1.5,s.tile[0])+"</g>");
    if(k==="christmas"||k==="newyear")tile=pat(260,260,'<g opacity=".2">'+ink("#8fb0c4",at(30,30,1.5,s.tile[0])+at(160,80,1.4,s.tile[1])+at(70,170,1.3,s.tile[2])+at(200,210,1.5,s.tile[0]))+"</g>");
    css+="html.ssn-light{--bg:"+p[0]+"!important;--paper:"+p[0]+"!important;--cream:"+p[0]+"!important;--soft:"+p[1]+"!important;--line:"+p[2]+"!important;--muted:#47566a!important;--head:"+s.bar+"!important;--head-2:"+s.bar+"!important;--green:"+s.bar+"!important;--navy:"+s.bar+"!important}"+
      "html.ssn-light body{background-image:"+tile+"!important;background-size:260px!important}"+
      /* course banners take the seasonal sky; chapter and unit banners keep their own colour and get the scene */
      "header.hero,section.hero,section.hd{background:"+s.sky+"!important}"+
      ".hero,.hd,.ban,.mhead{position:relative;isolation:isolate;overflow:hidden}.hero::before,.hd::before,.ban::before,.mhead::before{content:'';position:absolute;z-index:-1;right:0;bottom:0;height:100%;aspect-ratio:600/220;max-width:100%;pointer-events:none;background:"+band+" 100% 100%/cover no-repeat;-webkit-mask-image:linear-gradient(90deg,transparent,#000 35%);mask-image:linear-gradient(90deg,transparent,#000 35%)}"+
      /* these often have text right across them, so the scene is small and faint; a Junior Cycle chapter banner (.k) has only a short title */
      ".ban:not(:has(.k))::before,.mhead::before,.hd::before{height:min(100%,150px);opacity:.32}@media(max-width:700px){.hero::before,.ban::before,.mhead::before,.hd::before,.ban:has(.k)::before{height:min(100%,130px);opacity:.34}}"+
      /* the scene above the footer, and the footer itself */
      ".ssn-row+footer,.ssn-row+.sitefoot{margin-top:0!important}"+
      F+"{background:"+s.bar+"!important;color:#f3f6f4!important;border-top:0!important;max-width:none!important}:is("+F+") :is(p,a,b,small,span,strong){color:inherit!important}"+
      (document.querySelector('link[href$="hub.css"]')?"body>footer.foot{padding-inline:max(16px,calc(50% - 504px))!important}":"")+"html.ssn-light .kick{filter:brightness(.9)}nav.ctl{background:"+s.bar+"!important}html.ssn-light .note{background:"+p[1]+"!important}"+
      ".fios-proj .ssn-row{display:none}.pc,a.sub{position:relative}.fb-btn,.totop{color:"+s.bar+"!important}.tt>button{background:"+s.bar+"!important}"+
      ".pc::after,a.sub::after{content:'';position:absolute;left:0;right:0;bottom:0;height:10px;border-radius:0 0 14px 14px;background:"+edge+" 0 100%/200px 10px repeat-x;pointer-events:none}";
  }
  css+="}@media print{.ssn-x,.ssn-bg,.ssn-sky,.ssn-hang,.ssn-row{display:none!important}}@media (prefers-reduced-motion:reduce){.ssn-bg *,.ssn-sky,.ssn-bg{animation:none!important}}";
  st.textContent=css;add(st,document.head);undo.push(function(){document.documentElement.classList.remove("ssn-light")});
  tone();
  if(!watching){watching=true;new MutationObserver(tone).observe(document.documentElement,{attributes:true,attributeFilter:["data-th"]});matchMedia("(prefers-color-scheme:dark)").addEventListener("change",tone)}

  /* the logo, the browser tab icon and, on phones, the colour around the page */
  var logo=document.querySelector("header.top a.brand svg,body>nav.nav a svg,header .logo svg");
  if(logo&&/^0 0 64 64$/.test(logo.getAttribute("viewBox")||"")){
    var ic=document.querySelector('link[rel="icon"]');
    if(ic){var old=ic.getAttribute("href"),ot=ic.getAttribute("type");ic.type="image/svg+xml";ic.href="data:image/svg+xml,"+encodeURIComponent('<svg xmlns="'+NS+'" viewBox="-2 -30 72 96">'+logo.innerHTML+s.logo+"</svg>");
      undo.push(function(){ic.setAttribute("href",old);ot?ic.setAttribute("type",ot):ic.removeAttribute("type")})}
    each([logo,document.querySelector(".intro-mark svg")],function(l){if(!l)return "";
      var g=document.createElementNS(NS,"g");g.setAttribute("class","ssn-x");g.innerHTML=s.logo;add(g,l);
      l.classList.add("ssn-logo");undo.push(function(){l.classList.remove("ssn-logo")});return ""});
  }
  var tc=document.querySelector('meta[name="theme-color"]'),tw=tc&&tc.content;
  if(!tc){tc=document.createElement("meta");tc.name="theme-color";add(tc,document.head)}else undo.push(function(){tc.content=tw});
  tc.content=s.bar;

  var f=document.querySelector("body>footer,body>.sitefoot");
  if(f){var row=document.createElement("div");row.className="ssn-row";row.setAttribute("aria-hidden","true");
    row.innerHTML='<svg viewBox="0 0 1600 220" preserveAspectRatio="xMaxYMax slice">'+s.row+"</svg>";add(row,f.parentNode,f)}
  if(!bg)return;
  /* homepage: on computers the scene is behind the page, so only phones get the one above the footer */
  var sky=document.createElement("div");sky.className="ssn-sky";add(sky,bg,bg.firstChild);
  var sc=document.createElement("div");sc.className="ssn-bg";
  sc.innerHTML='<svg viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice">'+s.art+'</svg><div class="ssn-hang"></div>'+rep(innerWidth<700?10:24,function(i){
    var z=12+i*7%5*5,d=16+i*5%9*2;return '<span class="ssn-bit" style="left:'+(i*37+3)%98+"%;top:"+(i*53+7)%92+"%;width:"+z+"px;height:"+z+"px;animation-duration:"+d+"s;animation-delay:-"+i*3.7%d+'s"><svg viewBox="0 0 24 24">'+s.bits[i%s.bits.length]+"</svg></span>"});
  add(sc,bg);
  var tag=document.querySelector(".hero .tagl");
  if(tag){var was=tag.innerHTML,hi=document.createElement(LINK[k]?"a":"span");hi.className="ssn-hi";if(LINK[k]){hi.href="holidays/";hi.title="Holiday science quizzes and puzzles"}
    hi.innerHTML='<i lang="ga">'+s.hi[0]+"</i>"+s.hi[1];tag.textContent="";tag.appendChild(hi);undo.push(function(){tag.innerHTML=was})}
  var iw=document.querySelector(".intro-hi");if(iw)iw.innerHTML='<b lang="ga">'+s.hi[0]+'!</b> Welcome to';
}
window.FIOSSeason={show:show,hide:hide,names:Object.keys(S)};
})();
