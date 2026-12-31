/* LC Ag Science year planner page: the form and the plan. The planning itself is in planner.js. No plan leaves the page; it is kept in the address so it can be saved or shared. */
(function () {
"use strict";
var A = window.AgPlanner, T = window.TYPlanner, $ = function (id) { return document.getElementById(id); };
var BANDS = [["Scientific practices", 1, 3], ["Soils", 4, 8], ["Plants and crops", 9, 16], ["Grassland", 17, 20], ["Animal science", 21, 24], ["Livestock production", 25, 31], ["Environment and markets", 32, 32]];
var YEARS = [["5", "5th Year"], ["6", "6th Year"], ["1", "The whole course in one year"]];
var KEEP = [["iis", "IIS coursework"], ["tests", "A test after each section"], ["revise", "Revision at the end"]];
var TERMS = ["Term 1, to Christmas", "Term 2, to Easter", "Term 3, after Easter"];
var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
var CAL_END = "2029-06-01"; // last date covered by the holiday list in ty/planner/planner.js
var planner, D, cfg, o, touched = { weeks: false, chapters: false };

function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function plural(n, w) { return n + " " + (n === 1 ? w : w === "class" ? "classes" : w + "s"); }
function pad(n) { return (n < 10 ? "0" : "") + n; }
function chips(id, name, type, list) { $(id).innerHTML = list.map(function (x) { return '<label><input type="' + type + '" name="' + name + '" value="' + x[0] + '"><span>' + x[1] + "</span></label>"; }).join(""); }
function all(name) { return [].slice.call(document.getElementsByName(name)); }
function set(name, values) { values = values.map(String); all(name).forEach(function (i) { i.checked = values.indexOf(i.value) >= 0; }); }
function got(name) { return all(name).filter(function (i) { return i.checked; }).map(function (i) { return i.value; }); }
function dateText(d, y) { var p = d.split("-"); return +p[2] + " " + MONTHS[+p[1] - 1] + (y ? " " + p[0] : ""); }
function today() { var d = new Date(); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
function title(n) { return planner.chapter[n].title; }
function join(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }

chips("year", "year", "radio", YEARS);
chips("classes", "classes", "radio", [1, 2, 3, 4, 5, 6].map(function (n) { return [n, n]; }));
chips("minutes", "minutes", "radio", [35, 40, 45, 50, 55, 60, 80, 90, 120].map(function (n) { return [n, n + " min"]; }));
chips("double", "double", "radio", [["1", "Yes, one double a week"], ["0", "No doubles"]]);
chips("level", "level", "radio", [["hl", "Higher"], ["ol", "Ordinary"], ["mix", "Mixed class"]]);
chips("keep", "keep", "checkbox", KEEP);

/* ---------- the form ---------- */
function validDate(s) { return /^20\d\d-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s || "") && !isNaN(Date.parse(s)); }
function start() { var s = $("start").value; return validDate(s) ? s : T.defaultStart(today()); }
function suggest() { // fill in weeks and chapters from the year group and start date, unless the teacher has changed them
  var s = start(), y = got("year")[0], n = Math.min(40, A.weeksLeft(T.calendar, s));
  $("weeks-h").textContent = "There " + (n === 1 ? "is 1" : "are " + n) + " from your start date to the end of May. Take off any lost to mocks, work experience or trips.";
  if (!touched.weeks) $("weeks").value = n;
  if (!touched.chapters) set("ch", A.suggested(y, s));
  $("dq").hidden = +got("minutes")[0] >= 75; // a class this long is already a double
}
function fill() {
  set("year", [o.year]); $("start").value = o.start; set("classes", [o.classes]); set("minutes", [o.minutes]); set("double", [o.double]); set("level", [o.level]);
  set("keep", KEEP.map(function (k) { return k[0]; }).filter(function (k) { return o[k]; }));
  suggest();
  if (o.weeks) $("weeks").value = o.weeks; if (o.chapters) set("ch", o.chapters);
}
function readLink() {
  var q = new URLSearchParams(location.search), n = function (k, lo, hi, d) { var v = parseInt(q.get(k), 10); return v >= lo && v <= hi ? v : d; };
  var pick = function (k, list, d) { return list.indexOf(q.get(k)) >= 0 ? q.get(k) : d; }, keep = q.has("keep") ? q.get("keep").split(",") : ["iis", "tests", "revise"], fixed = {}, seen = {};
  (q.get("set") || "").split(",").forEach(function (p) { var a = p.split("-"); if (planner.chapter[a[0]] && +a[1] >= 1 && +a[1] <= 40) fixed[+a[0]] = +a[1]; });
  var ch = (q.get("ch") || "").split(",").map(Number).filter(function (c) { return planner.chapter[c] && !seen[c] && (seen[c] = true); });
  var min = n("mins", 35, 120, 40), near = all("minutes").map(function (i) { return +i.value; }).sort(function (a, b) { return Math.abs(a - min) - Math.abs(b - min); })[0];
  return { linked: q.has("weeks") && ch.length > 0, year: pick("year", ["5", "6", "1"], "5"), start: validDate(q.get("start")) ? q.get("start") : T.defaultStart(today()), weeks: n("weeks", 1, 40, 0), classes: n("classes", 1, 6, 4), minutes: near,
    double: n("double", 0, 1, 1), level: pick("level", ["hl", "ol", "mix"], "hl"), chapters: ch.length ? ch : null, set: fixed, iis: keep.indexOf("iis") >= 0, tests: keep.indexOf("tests") >= 0, revise: keep.indexOf("revise") >= 0 };
}
function writeLink() {
  history.replaceState(null, "", location.pathname + "?year=" + o.year + "&start=" + o.start + "&weeks=" + o.weeks + "&classes=" + o.classes + "&mins=" + o.minutes + "&double=" + o.double + "&level=" + o.level +
    "&keep=" + KEEP.map(function (k) { return k[0]; }).filter(function (k) { return o[k]; }).join(",") + "&ch=" + o.chapters.join(",") +
    (Object.keys(o.set).length ? "&set=" + Object.keys(o.set).map(function (k) { return k + "-" + o.set[k]; }).join(",") : ""));
}

/* ---------- the plan ---------- */
function show(focus) {
  cfg = planner.build(o); cfg.termOf = {};
  cfg.cal.forEach(function (w) { if (cfg.termOf[w.term] === undefined) { var m = +w.date.slice(5, 7); cfg.termOf[w.term] = m >= 8 ? 0 : cfg.cal[0].term === w.term ? (m >= 4 ? 2 : 1) : (cfg.termOf[w.term - 1] + 1) % 3; } });
  cfg.named = cfg.cal[cfg.cal.length - 1].date < CAL_END && cfg.cal[0].date >= "2026-08-24";
  writeLink(); summary(); blocks(); weekly(); practicals();
  $("out").hidden = false;
  if (focus) { $("plan-h").focus({ preventScroll: true }); $("plan").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }
}
function tip(h) { return '<p class="tip">' + h + "</p>"; }
function summary() {
  var w = cfg.cal, last = w[w.length - 1], long = o.minutes >= 75, h, has = function (n) { return cfg.chapters.indexOf(n) >= 0; };
  h = '<p class="sum"><b>' + YEARS.filter(function (y) { return y[0] === o.year; })[0][1] + ": " + plural(o.weeks, "week") + ", " + plural(o.classes, "class") + " a week, " + o.minutes + " minutes each" + (o.double && !long ? (o.classes === 1 ? " as a double" : " with one double") : "") + ".</b> It covers " + plural(cfg.chapters.length, "chapter") +
    (cfg.spa.length ? " and " + plural(cfg.spa.length, "required practical") : "") + ", from the week of " + dateText(w[0].date, 1) + " to the week of " + dateText(last.date, 1) + ". That's about " + plural(Math.round(cfg.hours), "hour") + " of class time. The specification asks for at least 180 hours over the two years.</p>";
  if (A.newSpec(o.year, o.start)) h += tip("<b>Check the specification first.</b> A new Agricultural Science specification applies to students who start 5th Year from autumn 2027. These chapters follow the 2018 one, so this plan may not suit that group.");
  if (cfg.left.length) h += tip("<b>There isn't time for everything.</b> Left out: " + join(cfg.left.map(function (n) { return "Chapter " + n + " " + esc(title(n)); })) + ". Add weeks or classes, or untick chapters you have already taught.");
  if (cfg.dropped.length) h += tip("<b>No room for these practicals:</b> " + join(cfg.dropped.map(function (p) { return esc(name(p.e)); })) + ".");
  if (!cfg.left.length && cfg.pace < 0.7) h += tip("<b>This is a fast pace.</b> There is about " + Math.round(cfg.pace * 100) + "% of the time we'd suggest for these chapters. Untick any you have already taught, or keep less time for other things.");
  if (!cfg.left.length && cfg.pace > 1.6) h += tip("<b>You have time to spare.</b> You could add chapters, or give the hardest ones more classes below.");
  if ((cfg.left.length || cfg.pace < 0.9) && (has(13) && has(14) || has(15) && has(16))) h += tip("Short of time? Students study " + join([has(13) && has(14) ? "one food crop, so you could drop Barley or Potatoes" : "", has(15) && has(16) ? "one energy or catch crop, so you could drop Kale or Miscanthus" : ""].filter(Boolean)) + ".");
  if (o.iis) h += tip(o.year === "5" ? "The SEC issues the IIS brief for each year group on examinations.ie. Always work from the brief for your own students." :
    cfg.dueKnown ? "The IIS must be with you by " + dateText(cfg.due, 1) + ". Your school may set an earlier date." : "We've assumed the IIS is due in early April. Check the date in this year's SEC brief on examinations.ie.");
  if (o.year === "1" && o.iis) h += tip("Data for the IIS often needs the growing season. In a one-year course, choose questions that can be tested between October and January.");
  if (w.some(function (x) { return x.summer; })) h += tip("<b>This plan runs past the end of May.</b> Use fewer weeks, or an earlier start.");
  if (!cfg.named) h += tip("We don't have the school holiday dates for all of these weeks, so check the dates yourself.");
  $("summary").innerHTML = h;
}
function name(e) { return e.title.replace(/^(SPA( \(Higher Level only\))?|Classroom activity( \d)?|Classroom practical|Secondary data activity|Field activity|Activity|Practical \d): */, "").replace(/ \(Higher Level only\)$/, "").replace(/^./, function (c) { return c.toUpperCase(); }); }

function blocks() {
  $("blocks").innerHTML = cfg.chapters.map(function (n, i) {
    var w = cfg.weeksOf[n], k = cfg.units[n], t = esc(title(n)), sp = cfg.spa.filter(function (p) { return p.n === n; }).length;
    return '<li data-n="' + n + '"><b><a href="../#ch' + pad(n) + '">' + n + ". " + t + "</a></b><small>" + (w[0] === w[1] ? "Week " + w[0] : "Weeks " + w[0] + " to " + w[1]) + (sp ? " · plus " + plural(sp, "required practical") : "") + "</small>" +
      '<div class="ctl"><button type="button" data-a="up"' + (i ? "" : " disabled") + ' aria-label="Move ' + t + ' earlier">↑</button><button type="button" data-a="down"' + (i < cfg.chapters.length - 1 ? "" : " disabled") + ' aria-label="Move ' + t + ' later">↓</button>' +
      '<button type="button" data-a="less"' + (k > 1 ? "" : " disabled") + ' aria-label="One class fewer for ' + t + '">−</button><span class="n">' + plural(k, "class") + '</span><button type="button" data-a="more" aria-label="One class more for ' + t + '">+</button></div></li>';
  }).join("");
}
function change(e) {
  var b = e.target.closest("button[data-a]"); if (!b) return;
  var n = +b.closest("li").getAttribute("data-n"), a = b.getAttribute("data-a"), L = o.chapters, i = L.indexOf(n);
  if (a === "up" || a === "down") { var j = i + (a === "up" ? -1 : 1), x = L[j]; if (x === undefined) return; L[j] = n; L[i] = x; }
  else {
    var was = o.set[n]; o.set[n] = cfg.units[n] + (a === "more" ? 1 : -1);
    var c = planner.build(o);
    if (c.left.length > cfg.left.length || c.dropped.length > cfg.dropped.length || c.missed.length) { if (was === undefined) delete o.set[n]; else o.set[n] = was; say("There's no room for another class there."); return; }
  }
  show();
  var li = document.querySelector('#blocks li[data-n="' + n + '"]'), again = li && li.querySelector('[data-a="' + a + '"]:not(:disabled)'); // keep the keyboard where it was
  if (again) again.focus(); else if (li) li.querySelector("a").focus();
}

function file(n, s) { var g = "ch" + pad(n), f = D.files.filter(function (x) { return x.g === g && x.s === s; })[0]; return f ? "../" + f.p : ""; }
function describe(i) { // {head, sub, tag, cls, links, note} for one part of a class; used by the page and the spreadsheet
  var n = i.n, ch = n ? "Chapter " + n + ": " + title(n) : "", F = function (label, s) { return [label, file(n, s)]; }, secs = (i.secs || []).map(function (s) { return s.replace(/ \((SEC [^]*|HL SPA|HL)\)$/, function (m) { return /^ \(HL/.test(m) ? " (HL)" : ""; }); });
  if (i.k === "teach") return { head: secs.join("; ") + (i.part ? ", part " + i.part[0] + " of " + i.part[1] : ""), sub: ch, links: i.first ? [F("Slides", "Teaching PowerPoints"), F("Notes", "Student Notes"), F("Key words", "Key Words")] : [F("Slides", "Teaching PowerPoints"), F("Notes", "Student Notes")] };
  if (i.k === "work") return { head: "Worksheet and key words", sub: ch, links: [F("Worksheet", "Worksheets"), F("Key words", "Key Words")] };
  if (i.k === "case") return { head: "Case study", sub: ch, links: [F("Case study", "Case Studies")] };
  if (i.k === "past") return { head: "Past exam questions", sub: ch, links: [F("Exam preparation", "Exam Preparation"), ["Past papers", "../#past"]] };
  if (i.k === "exam") return { head: "Exam questions and quiz", sub: ch, links: [F("Exam questions", "Examination Questions"), F("Marking scheme", "Marking Schemes"), ["Quiz", "../#quiz-" + pad(n)]] };
  if (i.k === "act") return { head: name(i.e), sub: ch, tag: "Class activity", links: [["Method", "../#lab-" + i.e.n]] };
  if (i.k === "spa") return { head: name(i.e) + (i.part ? ", part " + i.part + " of 2" : ""), sub: ch, tag: i.r.req ? "Required practical" : "SPA", cls: "lab", hl: i.e.lvl === "HL", links: [["Method", "../#lab-" + i.e.n]],
    note: (i.part === 2 ? "" : i.r.later || "") + (i.late ? (i.part !== 2 && i.r.later ? " " : "") + "Works best in " + seasons(i.r.good) + ", so move it if you can." : "") };
  if (i.k === "test") return { head: "Class test: " + i.title, sub: "Chapters " + join(i.chapters), tag: "Test", cls: "test", links: [["Question bank", "../#bank"]] };
  if (i.k === "iis") return { head: "IIS: " + i.text, sub: "Individual Investigative Study", tag: "IIS", cls: "iis", links: [["IIS studio", "../#invest"], ["IIS guide", "../f/389.pdf"]] };
  if (i.k === "rev") return o.year === "5" ? { head: "Revision and summer test", sub: "", links: [["Revision sheets", "../#sheets"], ["Question bank", "../#bank"]] } : { head: "Revision and exam practice", sub: "", links: [["Past papers", "../#past"], ["Mock paper", "../#exam"], ["Revision sheets", "../#sheets"]] };
  return { head: "Catch up and check SPA portfolios", sub: "", links: [["SPA portfolio guide", "../f/390.pdf"]] };
}
function seasons(g) { // [2,3,4,9,10] becomes "February to April or September to October"
  var full = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], runs = [];
  g.forEach(function (m) { var r = runs[runs.length - 1]; if (r && r[1] === m - 1) r[1] = m; else runs.push([m, m]); });
  return runs.map(function (r) { return full[r[0] - 1] + (r[1] > r[0] ? (r[1] === r[0] + 1 ? " and " : " to ") + full[r[1] - 1] : ""); }).join(", or ");
}
function weekly() {
  var h = "", term = null, multi = cfg.named && cfg.cal[0].term !== cfg.cal[cfg.cal.length - 1].term;
  cfg.cal.forEach(function (w) {
    if (multi && term !== w.term) { term = w.term; h += '<h3 class="term">' + TERMS[cfg.termOf[term]] + "</h3>"; }
    var slots = cfg.slots.filter(function (s) { return s.week === w; }), whole = w.n > o.weeks - cfg.revWeeks;
    if (whole) slots = slots.slice(0, 1);
    h += '<div class="wk"><div class="d"><b>Week ' + w.n + "</b><small>" + dateText(w.date) + '</small></div><div class="cs">' + slots.map(function (s) {
      return '<div class="c">' + (whole ? "<small>All classes</small>" : o.classes > 1 || s.dbl ? "<small>Class " + s.c + (s.dbl ? ' <span class="rm dbl">Double</span>' : "") + "</small>" : "") + s.items.map(function (i) {
        var d = describe(i);
        return "<div><b>" + esc(d.head) + "</b>" + (d.sub ? "<small>" + esc(d.sub) + "</small>" : "") + (d.tag ? '<span class="rm ' + (d.cls || "") + '">' + d.tag + "</span>" : "") + (d.hl ? '<span class="rm">Higher only</span>' : "") + (d.note ? "<small>" + esc(d.note) + "</small>" : "") +
          '<div class="lk">' + d.links.filter(function (l) { return l[1]; }).map(function (l) { return '<a href="' + esc(l[1]) + '">' + l[0] + "</a>"; }).join("") + "</div></div>";
      }).join("") + "</div>";
    }).join("") + "</div></div>";
  });
  $("weekly").innerHTML = h;
}
function practicals() {
  var rows = [], done = {};
  cfg.slots.forEach(function (s) { s.items.forEach(function (i) { if (i.k === "spa" && !done[i.e.n]) { done[i.e.n] = 1; rows.push([i, s.week]); } }); });
  $("spasec").hidden = !rows.length;
  $("spas").innerHTML = '<p class="hint">Students keep an individual report on each specified practical activity (SPA) in their portfolio.</p><table class="tb"><thead><tr><th>Practical</th><th>Week</th></tr></thead><tbody>' + rows.map(function (r) {
    return '<tr><td><a href="../#lab-' + r[0].e.n + '">' + esc(name(r[0].e)) + "</a>" + (r[0].e.lvl === "HL" ? ' <span class="rm">Higher only</span>' : "") + (r[0].r.req ? ' <span class="rm">Required, not an SPA</span>' : "") + "</td><td>Week " + r[1].n + ", " + dateText(r[1].date) + "</td></tr>";
  }).join("") + "</tbody></table>";
}

function csv() {
  var rows = [["Week", "Week starting", "Class", "Minutes", "Topic", "Chapter", "Type", "Notes", "Link"]];
  cfg.slots.forEach(function (s) { s.items.forEach(function (i) {
    var d = describe(i), l = d.links.filter(function (x) { return x[1]; })[0];
    rows.push([s.week.n, s.week.date, s.c + (s.dbl ? " (double)" : ""), s.minutes, d.head, d.sub, (d.tag || "") + (d.hl ? ", Higher only" : ""), d.note || "", l ? new URL(l[1], location.href.split("?")[0]).href : ""]);
  }); });
  var text = "\ufeff" + rows.map(function (r) { return r.map(function (c) { return '"' + String(c).replace(/"/g, '""') + '"'; }).join(","); }).join("\r\n");
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" })); a.download = "ag-science-plan.csv";
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
}
function say(t) { $("said").textContent = t; setTimeout(function () { $("said").textContent = ""; }, 4000); }

function wire() {
  $("weeks").addEventListener("input", function () { touched.weeks = true; });
  $("start").addEventListener("change", suggest);
  ["year", "minutes"].forEach(function (k) { $(k).addEventListener("change", suggest); });
  $("chapters").addEventListener("change", function () { touched.chapters = true; });
  $("c-sug").addEventListener("click", function () { touched.chapters = false; suggest(); });
  $("c-all").addEventListener("click", function () { touched.chapters = true; set("ch", Object.keys(planner.chapter)); });
  $("c-none").addEventListener("click", function () { touched.chapters = true; set("ch", []); });
  $("ask").addEventListener("submit", function (e) {
    e.preventDefault();
    var w = Number($("weeks").value), good = w >= 1 && w <= 40 && w === Math.floor(w), ch = got("ch").map(Number);
    $("weeks-e").textContent = good ? "" : "Enter a whole number of weeks from 1 to 40.";
    $("weeks").setAttribute("aria-invalid", !good);
    $("ch-e").textContent = ch.length ? "" : "Tick at least one chapter.";
    if (!good) { $("weeks").focus(); return; }
    if (!ch.length) { $("c-sug").focus(); return; }
    var keep = got("keep");
    o = { year: got("year")[0], start: start(), weeks: w, classes: +got("classes")[0], minutes: +got("minutes")[0], double: +got("double")[0], level: got("level")[0], chapters: ch, set: {}, iis: keep.indexOf("iis") >= 0, tests: keep.indexOf("tests") >= 0, revise: keep.indexOf("revise") >= 0 };
    $("start").value = o.start; show(true);
  });
  $("blocks").addEventListener("click", change);
  $("reset").addEventListener("click", function () { o.set = {}; o.chapters.sort(function (a, b) { return a - b; }); show(); say("Back to the suggested order."); });
  $("print").addEventListener("click", function () { window.print(); });
  $("csv").addEventListener("click", csv);
  $("copy").addEventListener("click", function () {
    var done = function () { say("Link copied."); }, no = function () { say("Copy the address at the top of your browser."); };
    if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(done, no); else no();
  });
}
function json(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(u); return r.json(); }); }
Promise.all([json("../manifest.json"), json("../exps.json")]).then(function (r) {
  D = r[0]; planner = A.Planner(D, r[1], T.calendar);
  $("chapters").innerHTML = BANDS.map(function (b) {
    return '<div class="band" role="group" aria-label="' + b[0] + '"><b>' + b[0] + '</b><div class="chips sm">' + D.chapters.filter(function (c) { return c.n >= b[1] && c.n <= b[2]; }).map(function (c) { return '<label><input type="checkbox" name="ch" value="' + c.n + '"><span>' + c.n + ". " + esc(c.title) + "</span></label>"; }).join("") + "</div></div>";
  }).join("");
  o = readLink(); wire(); fill(); $("go").disabled = false;
  if (o.linked) { touched.weeks = touched.chapters = true; show(false); }
}).catch(function () { $("summary").innerHTML = ""; $("ch-e").textContent = "The planner could not load. Please refresh the page."; });
})();
