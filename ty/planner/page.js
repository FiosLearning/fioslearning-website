/* TY Science planner page: the form, the plan and the shopping list. The planning itself is in planner.js. */
(function () {
"use strict";
var T = window.TYPlanner, $ = function (id) { return document.getElementById(id); };
var INTERESTS = [["crime", "🔍", "Crime, codes and puzzles"], ["food", "🧁", "Food and cooking"], ["show", "🎩", "Fizz, tricks and big demos"], ["space", "🚀", "Space and rockets"],
  ["build", "🏗️", "Building and engineering"], ["sport", "🏃", "Sport and the human body"], ["medicine", "🩺", "Medicine and health"], ["nature", "🦊", "Animals, nature and the sea"],
  ["climate", "🌍", "Climate and wild weather"], ["music", "🎸", "Music"], ["art", "👗", "Art and fashion"], ["tech", "🤖", "AI, computers and gadgets"], ["business", "💶", "Business and enterprise"],
  ["mind", "🧠", "Psychology, sleep and the brain"], ["debate", "🎙️", "Debates, news and fakes"], ["careers", "🧭", "Careers and subject choice"], ["research", "🔬", "Running their own experiments"]];
var SHOPS = [["SM", "Supermarket"], ["DS", "Discount shop"], ["HW", "Hardware shop or garden centre"], ["CR", "Craft or stationery shop"], ["PH", "Pharmacy"], ["ON", "Online or school supplier (order early)"],
  ["HOME", "Collect from home, students or a charity shop"], ["LAB", "Science department"], ["SCH", "Already in school"]];
var TERMS = ["Term 1, to Christmas", "Term 2, to Easter", "Term 3, after Easter"];
var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
var planner, data, cfg, o, everything = false, TICK = "fios-ty-planner-ticks";

function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function plural(n, w) { return n + " " + (n === 1 ? w : w === "class" ? "classes" : w + "s"); }
function chips(id, name, type, list) {
  $(id).innerHTML = list.map(function (x) { return '<label><input type="' + type + '" name="' + name + '" value="' + x[0] + '"><span>' + x[1] + "</span></label>"; }).join("");
}
function all(name) { return [].slice.call(document.getElementsByName(name)); }
function set(name, values) { all(name).forEach(function (i) { i.checked = values.indexOf(i.value) >= 0; }); }
function got(name) { return all(name).filter(function (i) { return i.checked; }).map(function (i) { return i.value; }); }
function ticks() { try { return JSON.parse(localStorage.getItem(TICK)) || {}; } catch (e) { return {}; } }
function saveTicks(t) { try { localStorage.setItem(TICK, JSON.stringify(t)); } catch (e) { /* private browsing: ticks last until the page closes */ } }
function dateText(d) { var p = d.split("-"); return +p[2] + " " + MONTHS[+p[1] - 1]; }
// term names only make sense for a plan that follows the school calendar
function termName(w) { var m = +w.date.slice(5, 7); return TERMS[m >= 8 ? 0 : cfg.termOf[w.term]]; }

chips("classes", "classes", "radio", [1, 2, 3, 4, 5].map(function (n) { return [n, n]; }));
chips("minutes", "minutes", "radio", [35, 40, 45, 50, 55, 60, 80, 90, 120].map(function (n) { return [n, n + " min"]; }));
chips("interests", "interests", "checkbox", INTERESTS.map(function (x) { return [x[0], '<i aria-hidden="true" style="font-style:normal">' + x[1] + "</i>" + x[2]]; }));
chips("lab", "lab", "radio", [["1", "Yes, for some classes"], ["0", "No"]]);

function today() { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
function readLink() {
  var q = new URLSearchParams(location.search), n = function (k, lo, hi, d) { var v = parseInt(q.get(k), 10); return v >= lo && v <= hi ? v : d; };
  var s = q.get("start"), keys = INTERESTS.map(function (x) { return x[0]; });
  return { weeks: n("weeks", 1, 40, 10), classes: n("classes", 1, 5, 1), minutes: n("mins", 30, 120, 60), lab: n("lab", 0, 1, 1), seed: n("mix", 1, 9999, 1),
    start: /^20\d\d-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s || "") && !isNaN(Date.parse(s)) ? s : T.defaultStart(today()),
    interests: (q.get("like") || "").split(",").filter(function (k) { return keys.indexOf(k) >= 0; }),
    lanes: q.get("plan") ? q.get("plan").split("|").slice(0, 10).map(function (l) { return l.split(","); }) : null, linked: q.has("weeks") };
}
function codes() { return cfg.lanesOut.map(function (l) { return l.map(function (b) { return b.code; }); }); }
function writeLink() {
  var q = "?weeks=" + o.weeks + "&classes=" + o.classes + "&mins=" + o.minutes + (o.interests.length ? "&like=" + o.interests.join(",") : "") + "&start=" + o.start + (o.lab ? "" : "&lab=0") + "&mix=" + o.seed +
    "&plan=" + codes().map(function (l) { return l.join(","); }).join("|").replace(/\|/g, "%7C");
  history.replaceState(null, "", location.pathname + q);
}
function fill() {
  $("weeks").value = o.weeks; $("start").value = o.start;
  set("classes", [String(o.classes)]); set("lab", [String(o.lab)]); set("interests", o.interests);
  var near = all("minutes").map(function (i) { return +i.value; }).sort(function (a, b) { return Math.abs(a - o.minutes) - Math.abs(b - o.minutes); })[0];
  o.minutes = near; set("minutes", [String(near)]);
}

function lessonHref(x) { return "../" + x.set.u + "-" + x.n; }
function meta(l) { return '<span class="rm' + (l.r ? " lab" : "") + '">' + (l.r ? "Lab" : "Classroom") + "</span>" + (l.l ? '<span class="rm">Laptops</span>' : ""); }
function itemText(it) { // which part of a lesson, when it runs over two classes
  if (!it.part) return "";
  var s = planner.split(it.x.l, o.minutes);
  if (it.part === 1) return "Part 1 of 2" + (s ? ": stop after “" + s[1] + "”" : "");
  return "Part 2 of 2" + (s ? ": carry on from minute " + s[0] : "");
}
function fitNote() {
  if (o.minutes < 45) return "Most lessons are planned for 60 minutes, so each one runs over two of your classes. The plan says where to stop. If a practical can't be left half done, use the first class for the starter, the prediction and the set-up.";
  if (o.minutes < 55) return "Most lessons are planned for 60 minutes. In a " + o.minutes + "-minute class, leave the last worksheet questions and the portfolio page for homework. The Physics Missions are planned for 50 minutes.";
  if (o.minutes >= 110) return "Each class has two lessons, back to back.";
  if (o.minutes >= 75) return "Lessons are planned for 60 minutes. Use the " + (o.minutes - 60) + " minutes left over for the extension task and the portfolio page.";
  return "";
}

function show(focus) {
  cfg = planner.build(o, o.lanes); o.lanes = codes();
  // which school term each part of the plan is in, from its first week
  cfg.termOf = {};
  cfg.cal.forEach(function (w) { if (cfg.termOf[w.term] === undefined) { var m = +w.date.slice(5, 7); cfg.termOf[w.term] = m >= 8 ? 0 : cfg.cal[0].term === w.term ? firstTerm(w.date) : Math.min(2, cfg.termOf[w.term - 1] + 1) % 3; } });
  cfg.named = cfg.cal[cfg.cal.length - 1].date < "2029-06-01" && cfg.cal[0].date >= "2026-08-24";
  writeLink(); summary(); blocks(); weekly(); shop();
  $("out").hidden = false;
  if (focus) { $("plan-h").focus({ preventScroll: true }); $("plan").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }
}
function firstTerm(d) { return { "2027": "2027-03-20", "2028": "2028-04-08", "2029": "2029-03-24" }[d.slice(0, 4)] < d ? 2 : 1; }

function summary() {
  var labs = cfg.lessons.filter(function (x) { return x.l.r; }).length, n = cfg.lessons.length, h = "", w = cfg.cal, picked = INTERESTS.filter(function (x) { return o.interests.indexOf(x[0]) >= 0; });
  h += '<p class="sum"><b>' + plural(o.weeks, "week") + ", " + plural(o.classes, "class") + " a week, " + o.minutes + " minutes each.</b> " + (n === 1 ? "That's 1 lesson" : "That's " + n + " lessons") + (labs ? ", " + labs + " of them in the lab" : ", all in an ordinary classroom") +
    ". It starts in the week of " + dateText(w[0].date) + " " + w[0].date.slice(0, 4) + " and ends in the week of " + dateText(w[w.length - 1].date) + " " + w[w.length - 1].date.slice(0, 4) + ".</p>";
  if (picked.length) {
    var hit = cfg.lanesOut.reduce(function (a, l) { return a + l.reduce(function (c, b) { return c + (planner.match(b, o.interests) >= 1 ? b.lessons.length : 0); }, 0); }, 0);
    h += '<p class="tip">Chosen for: ' + esc(picked.map(function (x) { return x[2]; }).join("; ")) + ". " + (hit >= n ? "Every lesson matches." : hit + " of the " + n + " lessons match. The rest add variety.") + "</p>";
  }
  if (fitNote()) h += '<p class="tip">' + fitNote() + "</p>";
  if (w.some(function (x) { return x.summer; })) h += '<p class="tip"><b>This plan runs past the end of May.</b> Use fewer weeks, or an earlier start.</p>';
  if (!cfg.named) h += '<p class="tip">We don\'t have the school holiday dates for all of these weeks, so check the dates yourself.</p>';
  if (!o.lab && labs) h += '<p class="tip">' + (labs === 1 ? "1 lesson still needs" : labs + " lessons still need") + " a lab. Book one for those days, or swap them below.</p>";
  if (cfg.lessons.length < cfg.total) h += '<p class="tip">You have more classes than we have lessons to suit, so some are left free.</p>';
  $("summary").innerHTML = h;
}

function blocks() {
  var weeks = {};
  cfg.slots.forEach(function (s) { s.items.forEach(function (it) { var k = it.x.lane + "." + it.x.pos, a = weeks[k] || (weeks[k] = [s.week.n, s.week.n]); a[1] = s.week.n; }); });
  var list = [];
  cfg.lanesOut.forEach(function (l, i) { l.forEach(function (b, j) { list.push({ b: b, i: i, j: j, w: weeks[i + "." + j] }); }); });
  list.sort(function (a, b) { return a.w[0] - b.w[0] || a.i - b.i; });
  $("blocks").innerHTML = list.map(function (x) {
    var b = x.b, n = b.lessons.length, lab = planner.labs(b);
    return "<li><b>" + b.set.i + ' <a href="../' + b.set.u + (b.single ? "-" + b.lessons[0].n : "") + '">' + esc(b.title) + "</a></b><small>" + (x.w[0] === x.w[1] ? "Week " + x.w[0] : "Weeks " + x.w[0] + " to " + x.w[1]) + " · " +
      (b.cut ? "first " + n + " of " + b.cut + " lessons" : b.single ? "one-off lesson" : plural(n, "lesson")) + (lab ? " · " + (n === 1 ? "lab" : lab + " in the lab") : "") + '</small><select class="pick" data-l="' + x.i + '" data-p="' + x.j + '" aria-label="Swap ' + esc(b.title) + '"><option value="">Swap for…</option></select></li>';
  }).join("");
}
function fillSwap(sel) { // options are added when a menu is first used, to keep long plans quick
  if (sel.options.length > 1) return;
  var g = { a: [], module: [], unit: [], single: [] };
  planner.options(cfg, +sel.getAttribute("data-l"), +sel.getAttribute("data-p")).forEach(function (b) {
    (o.interests.length && planner.match(b, o.interests) >= 2 ? g.a : b.single ? g.single : g[b.set.k]).push(b);
  });
  [["a", "Fits your interests"], ["module", "Modules"], ["unit", "Short units"], ["single", "One-off lessons"]].forEach(function (k) {
    if (!g[k[0]].length) return;
    var og = document.createElement("optgroup"); og.label = k[1];
    g[k[0]].sort(function (a, b) { return b.lessons.length - a.lessons.length; }).forEach(function (b) {
      var op = document.createElement("option"); op.value = b.code;
      op.textContent = b.title + " (" + (b.cut ? "first " + b.lessons.length + " of " + b.cut + " lessons" : plural(b.lessons.length, "lesson")) + ")"; og.appendChild(op);
    });
    sel.appendChild(og);
  });
}

function spareText(s) { return s.week.n === o.weeks || o.weeks < 12 ? "Catch up, finish portfolios and give out certificates" : "Catch up, finish portfolios"; }
function weekly() {
  var h = "", term = null;
  cfg.cal.forEach(function (w) {
    if (cfg.named && cfg.cal[0].term !== cfg.cal[cfg.cal.length - 1].term && term !== w.term) { term = w.term; h += '<h3 class="term">' + termName(w) + "</h3>"; }
    var cells = cfg.slots.filter(function (s) { return s.week === w; }).map(function (s) {
      var tag = o.classes > 1 ? "<small>Class " + s.c + "</small>" : "";
      if (!s.items.length) return '<div class="c">' + tag + "<span>" + spareText(s) + "</span></div>";
      return '<div class="c">' + tag + s.items.map(function (it) {
        var x = it.x, part = itemText(it);
        return '<div><a href="' + lessonHref(x) + '">' + esc(x.l.t) + "</a><small>" + x.set.i + " " + esc(x.set.t) + (x.single ? "" : ", lesson " + x.n) + (part ? ". " + esc(part) : "") + "</small>" + meta(x.l) + (x.l.p && it.part !== 2 ? '<span class="rm">' + x.l.p + " min set-up</span>" : "") + "</div>";
      }).join("") + "</div>";
    }).join("");
    h += '<div class="wk"><div class="d"><b>Week ' + w.n + "</b><small>" + dateText(w.date) + '</small></div><div class="cs">' + cells + "</div></div>";
  });
  $("weekly").innerHTML = h;
}

function shopTerms() {
  var t = planner.shopping(everything ? planner.allUses() : planner.planUses(cfg)), named = cfg.named && !everything;
  return Object.keys(t).map(Number).sort(function (a, b) { return a - b; }).map(function (k) {
    var w = cfg.cal.filter(function (x) { return x.term === k; })[0];
    return { name: everything ? "Every TY lesson" : named ? termName(w) : "Your whole plan", rows: t[k] };
  });
}
function weekList(ws) { var run = ws[ws.length - 1] - ws[0] === ws.length - 1; if (ws.length > 2 && run) return "weeks " + ws[0] + " to " + ws[ws.length - 1]; return ws.length > 6 ? "from week " + ws[0] : (ws.length > 1 ? "weeks " : "week ") + ws.join(", "); }
function shop() {
  var done = ticks(), terms = shopTerms(), whole = [];
  cfg.lanesOut.forEach(function (l) { l.forEach(function (b) { if (b.set.whole) whole.push(b.title); }); });
  $("shop-t").textContent = (everything ? "The kit for all " + data.sets.reduce(function (a, s) { return a + s.L.length; }, 0) + " TY lessons, if one class did every one of them. " : "Everything your plan needs, for 24 students. ") +
    (terms.length > 1 ? "Kit you reuse is listed once, in the term you first need it. " : "") + (whole.length && !everything ? "For " + whole.join(" and ") + ", the amounts cover the full module; its own equipment list shows which lesson needs what. " : "") + "Buy a few spares of anything small. Printing isn't included: each set has its own printing checklist.";
  $("list").innerHTML = terms.map(function (t) {
    return (terms.length > 1 ? '<h3 class="term">' + t.name + "</h3>" : "") + '<div class="shop">' + SHOPS.map(function (s) {
      var rows = t.rows.filter(function (r) { return r.shop === s[0]; }).sort(function (a, b) { return a.name < b.name ? -1 : 1; });
      return rows.length ? "<section" + (rows.length > 12 ? ' class="long"' : "") + "><h4>" + s[1] + "</h4><ul>" + rows.map(function (r) {
        var id = (everything ? "all" : t.name) + "/" + r.name;
        return '<li><label><input type="checkbox" data-t="' + esc(id) + '"' + (done[id] ? " checked" : "") + "><span>" + esc(r.name) + (everything ? "" : "<small>" + weekList(r.weeks) + "</small>") + "</span><b>" + esc(T.qty(r.n, r.unit)) + "</b></label></li>";
      }).join("") + "</ul></section>" : "";
    }).join("") + "</div>";
  }).join("");
  $("scope").textContent = everything ? "Show kit for my plan only" : "Show kit for every TY lesson";
  $("scope").setAttribute("aria-pressed", everything);
}

function download(name, rows) {
  var text = "\ufeff" + rows.map(function (r) { return r.map(function (c) { return '"' + String(c).replace(/"/g, '""') + '"'; }).join(","); }).join("\r\n");
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" })); a.download = name;
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
}
function say(t) { $("said").textContent = t; setTimeout(function () { $("said").textContent = ""; }, 4000); }

function wire() {
  $("ask").addEventListener("submit", function (e) {
    e.preventDefault();
    var w = Number($("weeks").value), good = w >= 1 && w <= 40 && w === Math.floor(w);
    $("weeks-e").textContent = good ? "" : "Enter a whole number of weeks from 1 to 40.";
    $("weeks").setAttribute("aria-invalid", !good);
    if (!good) { $("weeks").focus(); return; }
    o = { weeks: w, classes: +got("classes")[0], minutes: +got("minutes")[0], lab: +got("lab")[0], interests: got("interests"), start: $("start").value || T.defaultStart(today()), seed: 1, lanes: null };
    $("start").value = o.start; everything = false; show(true);
  });
  $("again").addEventListener("click", function () { o.seed = o.seed % 9999 + 1; o.lanes = null; show(); say("Here's a new mix."); });
  $("print").addEventListener("click", function () { window.print(); });
  $("copy").addEventListener("click", function () {
    var done = function () { say("Link copied."); }, no = function () { say("Copy the address at the top of your browser."); };
    if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(done, no); else no();
  });
  $("csv").addEventListener("click", function () {
    var rows = [["Week", "Week starting", "Class", "Lesson", "Module or set", "Lesson number", "Part", "Room", "Laptops", "Set-up (minutes)", "Link"]];
    cfg.slots.forEach(function (s) {
      if (!s.items.length) rows.push([s.week.n, s.week.date, s.c, spareText(s), "", "", "", "", "", "", ""]);
      s.items.forEach(function (it) { var x = it.x; rows.push([s.week.n, s.week.date, s.c, x.l.t, x.set.t, x.n, itemText(it), x.l.r ? "Lab" : "Classroom", x.l.l ? "Yes" : "", x.l.p || "", new URL(lessonHref(x), location.href).href]); });
    });
    download("ty-science-plan.csv", rows);
  });
  $("csv2").addEventListener("click", function () {
    var rows = [["When", "Where to get it", "Item", "Amount", "Used up or reused", "Weeks needed"]], names = {};
    SHOPS.forEach(function (s) { names[s[0]] = s[1]; });
    shopTerms().forEach(function (t) { SHOPS.forEach(function (s) { t.rows.forEach(function (r) { if (r.shop === s[0]) rows.push([t.name, names[r.shop], r.name, T.qty(r.n, r.unit), r.how === "R" ? "Reused" : "Used up", everything ? "" : r.weeks.join(" ")]); }); }); });
    download("ty-science-shopping-list.csv", rows);
  });
  $("scope").addEventListener("click", function () { everything = !everything; shop(); });
  $("clear").addEventListener("click", function () { saveTicks({}); shop(); });
  $("list").addEventListener("change", function (e) { var k = e.target.getAttribute("data-t"); if (!k) return; var t = ticks(); if (e.target.checked) t[k] = 1; else delete t[k]; saveTicks(t); });
  ["focusin", "pointerdown"].forEach(function (ev) { $("blocks").addEventListener(ev, function (e) { if (e.target.matches("select")) fillSwap(e.target); }); });
  $("blocks").addEventListener("change", function (e) {
    var s = e.target; if (!s.value) return;
    var l = +s.getAttribute("data-l"), p = +s.getAttribute("data-p"), code = s.value, lanes = codes();
    lanes[l][p] = code; o.lanes = lanes; show();
    say("Swapped. The rest of the plan has moved to fit.");
    var next = document.querySelector('.pick[data-l="' + l + '"][data-p="' + p + '"]'); if (next) next.focus();
  });
}

fetch("planner-data.json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
  data = d; planner = T.Planner(d); o = readLink(); fill(); wire(); if (o.linked) show();
}).catch(function () { $("ask").innerHTML = '<p class="tip">Sorry, the planner could not load. Please refresh the page.</p>'; });
})();
