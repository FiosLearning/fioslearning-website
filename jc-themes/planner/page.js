/* Junior Cycle Science year planner page: the form, the plan and the equipment list. The planning itself is in planner.js. */
(function () {
"use strict";
var T = window.TYPlanner, J = window.JCPlanner, $ = function (id) { return document.getElementById(id); };
var YEARS = ["", "1st Year", "2nd Year", "3rd Year"], MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
var LAST = "2029-06-01"; // the last date the holiday list covers
var CBA = ["", "CBA 1: Extended Experimental Investigation", "CBA 2: Science in Society Investigation"];
var STAGES = [null, ["Explain the task; students choose and research a question", "Hypothesis, variables, method and safety check", "Carry out the investigation and record data", "Graphs, conclusion and evaluation", "Finish the report and reflection"],
  ["Explain the task; students choose an issue and write questions", "Research and check sources", "Gather evidence and points of view; separate fact from opinion", "Conclusions and recommendations", "Finish the presentation and reflection"]];
var STAGE_ENDS = [2, 4, 8, 10, 12]; // out of the 12 classes in the sample timeline on the CBA page
var planner, cfg, o, own = { weeks: false, units: false }, SAVE = "fios-jc-planner", TICK = "fios-jc-planner-ticks";

function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function plural(n, w) { return n + " " + (n === 1 ? w : w === "class" ? "classes" : w + "s"); }
function read(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
function store(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private browsing: nothing is kept */ } }
function dateText(d, y) { var p = d.split("-"); return +p[2] + " " + MONTHS[+p[1] - 1] + (y ? " " + p[0] : ""); }
function chips(id, name, type, list) { $(id).innerHTML = list.map(function (x) { return '<label><input type="' + type + '" name="' + name + '" value="' + x[0] + '"><span>' + x[1] + "</span></label>"; }).join(""); }
function all(name) { return [].slice.call(document.getElementsByName(name)); }
function set(name, values) { all(name).forEach(function (i) { i.checked = values.indexOf(i.value) >= 0; }); }
function got(name) { return all(name).filter(function (i) { return i.checked; }).map(function (i) { return i.value; }); }
function join(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }
function today() { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
function goodDate(s) { return /^20\d\d-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s || "") && !isNaN(Date.parse(s)) && new Date(s).toISOString().slice(0, 10) === s; }

chips("year", "year", "radio", [[1, "1st Year"], [2, "2nd Year"], [3, "3rd Year"]]);
chips("classes", "classes", "radio", [1, 2, 3, 4, 5, 6].map(function (n) { return [n, n]; }));
var MINUTES = [35, 40, 45, 50, 55, 58, 60, 70, 80, 90, 120];
chips("minutes", "minutes", "radio", MINUTES.map(function (n) { return [n, n + " min"]; }));

/* ---------- the form ---------- */
function unitChips(y, on) {
  chips("units", "units", "checkbox", planner.yearUnits(y).map(function (n) { var u = planner.unit(n); return [n, u.i + " Unit " + n + ": " + esc(u.t)]; }));
  set("units", on.map(String));
}
function extraChips(y, test, cba) {
  var list = [["test", "A test at the end of each unit"]];
  if (y > 1) list.push(["cba", "Three weeks for " + CBA[y - 1]]);
  chips("extras", "extras", "checkbox", list);
  set("extras", [test ? "test" : "", cba ? "cba" : ""]);
}
function suggest() { // fills in weeks and units from the year and start date, until the teacher changes them
  var y = +got("year")[0], s = goodDate($("start").value) ? $("start").value : T.defaultStart(today());
  if (!own.weeks) $("weeks").value = planner.weeksToMay(s);
  if (!own.units) unitChips(y, planner.unitsFrom(y, s));
}
function fill() {
  set("year", [String(o.year)]); set("classes", [String(o.classes)]); $("weeks").value = o.weeks; $("start").value = o.start;
  o.minutes = MINUTES.slice().sort(function (a, b) { return Math.abs(a - o.minutes) - Math.abs(b - o.minutes); })[0];
  set("minutes", [String(o.minutes)]); unitChips(o.year, o.units); extraChips(o.year, o.test, o.cba);
}
function fromLink(text) {
  var q = new URLSearchParams(text), n = function (k, lo, hi, d) { var v = parseInt(q.get(k), 10); return v >= lo && v <= hi ? v : d; };
  var y = n("year", 1, 3, 1), s = goodDate(q.get("start")) ? q.get("start") : T.defaultStart(today()), ok = planner.yearUnits(y);
  var us = (q.get("units") || "").split(",").map(Number).filter(function (u, i, a) { return ok.indexOf(u) >= 0 && a.indexOf(u) === i; });
  own.weeks = q.has("weeks"); own.units = us.length > 0;
  return { year: y, start: s, weeks: n("weeks", 1, 40, planner.weeksToMay(s)), classes: n("classes", 1, 6, 2), minutes: n("mins", 30, 120, 60), units: us.length ? us : planner.unitsFrom(y, s),
    test: q.get("test") !== "0", cba: y > 1 && q.get("cba") !== "0", off: (q.get("off") || "").split(",").filter(goodDate).slice(0, 20), linked: q.has("weeks") };
}
function save() {
  var q = "?year=" + o.year + "&weeks=" + o.weeks + "&classes=" + o.classes + "&mins=" + o.minutes + "&start=" + o.start + "&units=" + o.units.join(",") + (o.test ? "" : "&test=0") + (o.year > 1 && !o.cba ? "&cba=0" : "") + (o.off.length ? "&off=" + o.off.join(",") : "");
  history.replaceState(null, "", location.pathname + q); store(SAVE, q);
}

/* ---------- the plan ---------- */
function dir(u) { return "../unit-" + ("0" + u.u).slice(-2) + "/"; }
function lessonFile(u, l, end) { return "../files/unit-" + ("0" + u.u).slice(-2) + "/L" + ("0" + l.n).slice(-2) + "-" + end; }
function wrote(it) { // one entry in a class: title, link, and a note on how to teach it in the time
  var u = it.u, l = it.l, r = { u: u, title: "", href: "", note: "", tags: [], hands: "" };
  if (it.k === "lesson") {
    r.title = l.t; r.href = dir(u) + "#lesson-" + l.n; r.lesson = l.n;
    if (it.of > 1) r.title += " (part " + it.part + " of " + it.of + ")";
    var stop = planner.stop(l, o.minutes);
    if (it.brief) r.note = it.of > 1 ? "Shortened to fit: finish the write-up for homework." : cfg.fit.kind === "short" ? "Shortened to one class: do the main task" + (stop ? " to " + stop[1] : "") + ", and finish the write-up for homework." : "Shortened to one class: collect the results, and do the write-up for homework.";
    else if (cfg.fit.kind === "short" && it.of > 1) { // where to stop each class, and where the next one picks up
      var from = it.part > 1 && planner.stop(l, o.minutes * (it.part - 1)), to = it.part < it.of && planner.stop(l, o.minutes * it.part);
      r.note = (from ? "Carry on after " + from[1] + (to ? ". " : ", then finish the write-up.") : "") + (to ? "Stop after " + to[1] + "." : "");
    }
    else if (it.twoPeriod && it.of === 2) r.note = it.part === 1 ? "Starter and steps 1 to 2." : "Steps 3 to 4 and the plenary.";
    else if (it.start2) r.note = "Use the time left for the Period 2 plan on the card.";
    if (it.part < 2) { r.hands = l.a; if (l.care) r.tags.push(["Extra care", 1]); if (l.ty === "Fieldwork") r.tags.push(["Fieldwork"]); }
  } else if (it.k === "p2") { r.title = l.t + ": practise and extend"; r.href = dir(u) + "#lesson-" + l.n; r.lesson = l.n; r.note = "The Period 2 plan on the lesson card."; r.soft = 1;
  } else if (it.k === "flex") { var p = u.flex.split(": "); r.title = "Unit " + u.u + " challenge: " + p[0]; r.href = dir(u) + "#plan"; r.note = "The active task for the unit's flex week."; r.soft = 1;
  } else if (it.k === "catch") { r.title = "Unit " + u.u + " catch-up and revision"; r.href = "../students/unit-" + ("0" + u.u).slice(-2) + "/"; r.note = "Missed lessons, unfinished write-ups or the student revision page."; r.soft = 1;
  } else if (it.k === "test") { r.title = "Unit " + u.u + " test and feedback"; r.href = dir(u) + "#end"; r.soft = 1;
  } else if (it.k === "rev") { r.title = o.year === 3 ? "Exam revision" : "Catch-up and end-of-year revision"; r.href = "../students/"; r.soft = 1;
  } else if (it.k === "cba") {
    r.title = "CBA " + it.no + ", class " + (it.at + 1) + " of " + it.of; r.href = "../cba/";
    var a = 12 * it.at / it.of, b = 12 * (it.at + 1) / it.of;
    r.note = STAGES[it.no].filter(function (_, i) { return (i ? STAGE_ENDS[i - 1] : 0) < b - 1e-9 && STAGE_ENDS[i] > a + 1e-9; }).join(". ") + ".";
  }
  return r;
}

function fitNote() {
  var k = cfg.fit.kind, m = o.minutes;
  if (k === "short" && cfg.brief > cfg.kept.length / 2) return "Lessons are written for 58 minutes. Your classes are shorter and there are few of them, so most lessons get one class: do the main task together and leave the write-up for homework.";
  if (k === "short") return "Lessons are written for 58 minutes, so most run over two of your classes. The plan says where to stop. If a practical can't be left half done, use the first class for the starter, the prediction and the set-up.";
  if (k === "one" && m < 55) return "Lessons are written for 58 minutes. In a " + m + "-minute class, finish the last step or the write-up for homework.";
  if (k === "one" && m > 65) return "Lessons are written for 58 minutes. Use the extra " + (m - 58) + " minutes for the write-up and the Stretch task.";
  if (k === "long") return "Lessons are written for 58 minutes, so each class has about " + (m - 58) + " minutes over. Use it for the lesson card's Period 2 plan: a retrieval quiz, the write-up and an extension task.";
  if (k === "double") return "Each class has two 58-minute parts, taught back to back.";
  return "";
}
function lessonLink(x) { return '<a href="' + dir(x.u) + "#lesson-" + x.l.n + '">' + esc(x.l.t) + "</a> (Unit " + x.u.u + ")"; }

function summary() {
  var w = cfg.cal.filter(function (x) { return !x.off; }), a = w[0], z = w[w.length - 1], n = cfg.kept.length, total = n + cfg.cut.length, h = "";
  h += '<p class="sum"><b>' + YEARS[o.year] + ": " + plural(o.weeks, "week") + ", " + plural(o.classes, "class") + " a week, " + o.minutes + " minutes each.</b> That's about " + Math.round(cfg.slots.length * o.minutes / 60) + " hours of science, from the week of " + dateText(a.date, 1) + " to the week of " + dateText(z.date, 1) + ".</p>";
  if (cfg.cut.length) {
    h += '<div class="note warn"><p><b>There isn\'t time for everything.</b> This plan has ' + n + " of the " + total + " lessons in your units" + (cfg.brief ? ", " + cfg.brief + " of them shortened" : "") + ".</p><p>Left out: " + join(cfg.cut.map(lessonLink)) + ".</p><p>" +
      (cfg.lost.length ? "No other lesson in your units covers " + (cfg.lost.length > 1 ? "these outcomes: " : "this outcome: ") + join(cfg.lost.map(function (c) { return '<a href="../outcomes/#' + c + '">' + c + "</a>"; })) + "." : "The learning outcomes in those lessons all come up in other lessons you're teaching.") + "</p>";
    if (cfg.fits && cfg.fits < cfg.units.length) h += '<p><button class="tbtn noprint" type="button" id="fewer">Plan only ' + (cfg.fits > 1 ? "units " : "unit ") + join(o.units.slice(0, cfg.fits)) + ", in full</button></p>";
    h += "</div>";
  } else if (cfg.brief) {
    h += '<div class="note"><p><b>It\'s tight, but all ' + n + " lessons fit.</b> " + (cfg.brief === 1 ? "1 is" : cfg.brief + " are") + " shortened, with the write-up for homework." + (cfg.extWanted ? " There's no time for the Period 2 plans." : "") + "</p></div>";
  } else {
    var extra = [];
    if (cfg.ext) extra.push(plural(cfg.ext, "class") + " to practise and extend");
    if (cfg.spare) extra.push(plural(cfg.spare, "class") + " for catch-up and revision");
    h += '<div class="note ok"><p><b>All ' + n + " lessons fit.</b> " + (extra.length ? "You also have " + join(extra) + "." : cfg.fit.kind === "long" ? "" : "Every class is used, so there's no slack for missed classes.") + "</p></div>";
  }
  if (cfg.cbaSlots) h += '<div class="note"><p>Three weeks are set aside for ' + CBA[o.year - 1] + ". Schools set their own dates, so check yours, and read the <a href=\"../cba/\">CBA guide</a> first.</p></div>";
  if (fitNote()) h += '<div class="note"><p>' + fitNote() + "</p></div>";
  if (w.some(function (x) { return x.summer; })) h += '<div class="note warn"><p><b>This plan runs past the end of May.</b> Use fewer weeks or an earlier start.</p></div>';
  if (z.date >= LAST || a.date < "2026-08-24") h += '<div class="note"><p>We don\'t have the school holidays for all of these weeks, so check the dates yourself.</p></div>';
  $("summary").innerHTML = h;
}

function unitWeeks() {
  var at = {};
  cfg.slots.forEach(function (s) { s.items.forEach(function (it) { if (it.u) { var a = at[it.u.u] || (at[it.u.u] = [s.week, s.week, 0]); a[1] = s.week; a[2]++; } }); });
  return at;
}
function blocks() {
  var at = unitWeeks();
  $("blocks").innerHTML = cfg.units.map(function (u, i) {
    var a = at[u.u], n = cfg.kept.filter(function (x) { return x.u === u; }).length;
    return '<li style="--c:' + u.c + '"><b>' + u.i + ' <a href="' + dir(u) + '">Unit ' + u.u + ": " + esc(u.t) + "</a></b><small>" + (a ? (a[0].n === a[1].n ? "Week " + a[0].n : "Weeks " + a[0].n + " to " + a[1].n) + ", from " + dateText(a[0].date) : "Doesn't fit") + "<br>" +
      (n === u.L.length ? plural(n, "lesson") : n + " of " + u.L.length + " lessons") + "</small>" + (i ? '<button class="tbtn noprint" type="button" data-up="' + i + '" aria-label="Move Unit ' + u.u + ' earlier">↑ Move earlier</button>' : "") + "</li>";
  }).join("");
}

function entry(it, week) {
  var r = wrote(it), m = +week.date.slice(5, 7);
  var tags = r.tags.map(function (t) { return '<span class="rm' + (t[1] ? " care3" : "") + '">' + t[0] + "</span>"; }).join("");
  if (it.l && it.l.ty === "Fieldwork" && it.k === "lesson" && (m >= 11 || m <= 2)) r.note = "Winter: " + (it.l.alt ? "use the indoor alternative on the card if you need it." : "check the weather and daylight first.") + (r.note ? " " + r.note : "");
  return '<div class="it"><a' + (r.soft ? ' class="soft"' : "") + ' href="' + r.href + '">' + esc(r.title) + "</a>" + (r.hands ? "<small>★ " + esc(r.hands) + "</small>" : "") + (r.note ? "<small>" + esc(r.note) + "</small>" : "") + tags + "</div>";
}
function weekly() {
  var by = {}, prev = null, h = "";
  cfg.slots.forEach(function (s) { (by[s.week.date] || (by[s.week.date] = [])).push(s); });
  cfg.cal.forEach(function (w) {
    if (prev) { var gap = Math.round((Date.parse(w.date) - Date.parse(prev)) / 6048e5) - 1; if (gap > 0) h += '<div class="wk gap"><span>School holiday' + (gap > 1 ? ", " + gap + " weeks" : "") + "</span></div>"; }
    prev = w.date;
    if (w.off) { h += '<div class="wk"><div class="d"><b>No classes</b><small>' + dateText(w.date) + '</small></div><div class="cs"></div><button class="tbtn no noprint" type="button" data-back="' + w.date + '" aria-label="Put back the week of ' + dateText(w.date) + '">Put back</button></div>'; return; }
    h += '<div class="wk"><div class="d"><b>Week ' + w.n + "</b><small>" + dateText(w.date) + '</small></div><div class="cs">' + by[w.date].map(function (s) {
      var u = s.items[0] && s.items[0].u, no = o.classes > 1 ? "<small>Class " + s.c + (u ? " · Unit " + u.u : "") + "</small>" : u ? "<small>Unit " + u.u + "</small>" : "";
      return '<div class="c"' + (u ? ' style="--c:' + u.c + '"' : "") + ">" + no + (s.items.length ? s.items.map(function (it) { return entry(it, w); }).join("") : "Free") + "</div>";
    }).join("") + '</div><button class="tbtn no noprint" type="button" data-off="' + w.date + '" aria-label="No classes in the week of ' + dateText(w.date) + '">No classes</button></div>';
  });
  $("weekly").innerHTML = h;
}

function kit() {
  var done = {}, first = {};
  try { done = JSON.parse(read(TICK)) || {}; } catch (e) { done = {}; }
  cfg.slots.forEach(function (s) { s.items.forEach(function (it) { if (it.k === "lesson" && it.part < 2) first[it.u.u + "." + it.l.n] = s.week; }); });
  $("kit").innerHTML = cfg.units.map(function (u, i) {
    var L = cfg.kept.filter(function (x) { return x.u === u && first[u.u + "." + x.l.n]; });
    if (!L.length) return "";
    return '<details class="kit"' + (i ? "" : " open") + "><summary>" + u.i + " Unit " + u.u + ": " + esc(u.t) + "</summary><ul>" + L.map(function (x) {
      var k = u.u + "." + x.l.n, w = first[k];
      return '<li><label><input type="checkbox" data-t="' + k + '"' + (done[k] ? " checked" : "") + "><span>" + dateText(w.date) + "</span><span><b>" + esc(x.l.t) + "</b><br>" + esc(x.l.e) + "</span></label>" + (x.l.risk ? '<p><a href="' + lessonFile(u, x.l, "risk-assessment.pdf") + '" target="_blank" rel="noopener">Risk assessment for ' + esc(x.l.t) + " (PDF)</a></p>" : "") + "</li>";
    }).join("") + '</ul><p><a href="../files/unit-' + ("0" + u.u).slice(-2) + '/preparation-list.pdf" target="_blank" rel="noopener">Print the full preparation list for Unit ' + u.u + " (PDF)</a></p></details>";
  }).join("");
}

function show(focus) {
  cfg = planner.build(o);
  o.off = o.off.filter(function (d) { return cfg.cal.some(function (w) { return w.off && w.date === d; }); });
  save(); summary(); blocks(); weekly(); kit(); $("out").hidden = false;
  if (focus) { $("plan-h").focus({ preventScroll: true }); $("plan-h").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }
}
function say(t) { $("said").textContent = t; setTimeout(function () { $("said").textContent = ""; }, 4000); }
function cell(c) { c = String(c); return '"' + (/^[=+@-]/.test(c) ? "'" : "") + c.replace(/"/g, '""') + '"'; }
function csv() {
  var rows = [["Week", "Week starting", "Class", "Unit", "Plan", "Active task", "Notes", "Extra care", "Equipment", "Link"]];
  cfg.cal.forEach(function (w) {
    if (w.off) rows.push(["", w.date, "", "", "No classes", "", "", "", "", ""]);
    cfg.slots.forEach(function (s) { if (s.week === w) s.items.forEach(function (it) { var r = wrote(it); rows.push([w.n, w.date, s.c, it.u ? "Unit " + it.u.u + ": " + it.u.t : "", r.title, r.hands, r.note, it.l && it.l.care && it.k === "lesson" ? "Yes" : "", r.hands ? it.l.e : "", new URL(r.href, location.href).href]); }); });
  });
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob(["\ufeff" + rows.map(function (r) { return r.map(cell).join(","); }).join("\r\n")], { type: "text/csv;charset=utf-8" }));
  a.download = "junior-science-year-" + o.year + "-plan.csv"; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
}

function wire() {
  $("ask").addEventListener("change", function (e) {
    if (e.target.name === "year") { own.units = false; var x = got("extras"); extraChips(+e.target.value, x.indexOf("test") >= 0, true); }
    if (e.target.name === "units") own.units = true;
    if (e.target.name === "year" || e.target.id === "start") suggest();
  });
  $("weeks").addEventListener("input", function () { own.weeks = true; });
  $("sept").addEventListener("click", function () { var t = today(); $("start").value = T.monday((+t.slice(0, 4) + (t.slice(5) >= "09-01" ? 1 : 0)) + "-09-01"); own = { weeks: false, units: false }; suggest(); });
  $("ask").addEventListener("submit", function (e) {
    e.preventDefault();
    var w = Number($("weeks").value), good = w >= 1 && w <= 40 && w === Math.floor(w), us = got("units").map(Number);
    $("weeks-e").textContent = good ? "" : "Enter a whole number of weeks from 1 to 40."; $("weeks").setAttribute("aria-invalid", !good);
    $("units-e").textContent = us.length ? "" : "Tick at least one unit.";
    if (!good) { $("weeks").focus(); return; }
    if (!us.length) { all("units")[0].focus(); return; }
    var y = +got("year")[0], x = got("extras"), s = goodDate($("start").value) ? $("start").value : T.defaultStart(today());
    var was = o.year === y ? o.units.filter(function (n) { return us.indexOf(n) >= 0; }) : []; // keep the teacher's own order
    o = { year: y, start: s, weeks: w, classes: +got("classes")[0], minutes: +got("minutes")[0], units: was.length === us.length ? was : us, test: x.indexOf("test") >= 0, cba: x.indexOf("cba") >= 0, off: o.start === s ? o.off : [] };
    $("start").value = s; show(true);
  });
  $("summary").addEventListener("click", function (e) { if (e.target.id === "fewer") { o.units = o.units.slice(0, cfg.fits); own.units = true; unitChips(o.year, o.units); show(true); } });
  $("blocks").addEventListener("click", function (e) {
    var i = +e.target.getAttribute("data-up"); if (!i) return;
    var u = o.units.splice(i, 1)[0]; o.units.splice(i - 1, 0, u); show(); say("Unit " + u + " is now earlier.");
    var b = document.querySelector('[data-up="' + (i - 1) + '"]') || $("plan-h"); b.focus();
  });
  $("weekly").addEventListener("click", function (e) {
    var a = e.target.getAttribute("data-off"), b = e.target.getAttribute("data-back"); if (!a && !b) return;
    if (a) o.off.push(a); else o.off.splice(o.off.indexOf(b), 1);
    show(); var n = document.querySelector('[data-off="' + (a || b) + '"],[data-back="' + (a || b) + '"]'); if (n) n.focus();
  });
  $("kit").addEventListener("change", function (e) { var k = e.target.getAttribute("data-t"); if (!k) return; var t = {}; try { t = JSON.parse(read(TICK)) || {}; } catch (x) { t = {}; } if (e.target.checked) t[k] = 1; else delete t[k]; store(TICK, JSON.stringify(t)); });
  $("clear").addEventListener("click", function () { store(TICK, "{}"); kit(); });
  $("print").addEventListener("click", function () { window.print(); });
  window.addEventListener("beforeprint", function () { [].forEach.call(document.querySelectorAll(".kit"), function (d) { d.open = true; }); });
  $("csv").addEventListener("click", csv);
  $("copy").addEventListener("click", function () {
    var no = function () { say("Copy the address at the top of your browser."); };
    if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(function () { say("Link copied."); }, no); else no();
  });
}

fetch("planner-data.json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
  planner = J.Planner(d, T.calendar);
  o = fromLink(new URLSearchParams(location.search).has("weeks") ? location.search : read(SAVE) || ""); fill(); wire(); if (o.linked) show();
}).catch(function () { $("ask").innerHTML = '<p class="note">Sorry, the planner could not load. Please refresh the page.</p>'; });
})();
