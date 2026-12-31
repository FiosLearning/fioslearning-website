/* Topic tracker: the classes a teacher has added, kept on this device only (fios-classes in localStorage).
   A class is {id, name, k: course key, done: {topic key: "2026-12-31"}, n, total, next}. n, total and next are saved
   by the tracker page so the teacher page can show progress without loading a course's chapter list. */
var FiosClasses=(function(){
  var K="fios-classes",NK="fios-names";
  var COURSES=[["jc","Junior Cycle Science","by chapter","--jc"],["jt","JC Science by Theme","by unit","--jt"],["ty","TY Science","modules and short units","--ty"],["physics","Leaving Cert Physics","","--ph"],["chemistry","Leaving Cert Chemistry","","--ch"],["ag","Leaving Cert Ag Science","","--ag"],["biology","Leaving Cert Biology","","--bi"]];
  function all(){try{var v=JSON.parse(localStorage.getItem(K));return Array.isArray(v)?v:[]}catch(e){return []}}
  function save(a){try{localStorage.setItem(K,JSON.stringify(a));return true}catch(e){return false}}
  function course(k){return COURSES.filter(function(c){return c[0]===k})[0]}
  return {COURSES:COURSES,all:all,course:course,
    byName:function(n){return COURSES.filter(function(c){return c[1]===n})[0]},
    get:function(id){return all().filter(function(c){return c.id===id})[0]},
    add:function(name,k){var a=all(),c={id:"c"+Date.now().toString(36),name:name,k:k,done:{}};a.push(c);return save(a)?c:null},
    update:function(c){return save(all().map(function(x){return x.id===c.id?c:x}))},
    remove:function(id){save(all().filter(function(x){return x.id!==id}));
      try{var n=JSON.parse(localStorage.getItem(NK));if(n&&n[id]){delete n[id];localStorage.setItem(NK,JSON.stringify(n))}}catch(e){}},
    esc:function(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})},
    count:function(c){return c.n||0},
    bar:function(n,t){return '<span class="tk-bar" aria-hidden="true"><i style="width:'+(t?Math.round(n/t*100):0)+'%"></i></span>'}};
})();
