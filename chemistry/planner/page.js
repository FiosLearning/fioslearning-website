/* LC Chemistry year planner page: the form, the plan and the lab list. The planning itself is in planner.js. */
(function () {
"use strict";
var T = window.ChemPlanner, $ = function (id) { return document.getElementById(id); };
var TERMS = ["Term 1, to Christmas", "Term 2, to Easter", "Term 3, after Easter"];
var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
var AACS = { "5": [["none", "Not this year"], ["start", "Read the brief and research (5 hours)"]], "6": [["none", "Already done"], ["finish", "Design, lab, report (15 hours)"], ["all", "All of it (20 hours)"]], b: [["none", "Leave it out"], ["all", "All of it (20 hours)"]] };
var TESTS = [["xmas", "Christmas tests"], ["mock", "Mock exams (2 weeks)"], ["summer", "Summer tests"]];
var TICK = "fios-chem-planner-ticks", course, files = {}, o, plan, touched = false, open = 0;

function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function plural(n, w) { return n + " " + (n === 1 ? w : w === "class" ? "classes" : w + "s"); }
function pad(n) { return ("0" + n).slice(-2); }
function chips(id, name, type, list) { $(id).innerHTML = list.map(function (x) { return '<label><input type="' + type + '" name="' + name + '" value="' + x[0] + '"><span>' + x[1] + "</span></label>"; }).join(""); }
function all(name) { return [].slice.call(document.getElementsByName(name)); }
function set(name, values) { all(name).forEach(function (i) { i.checked = values.indexOf(i.value) >= 0; }); }
function got(name) { return all(name).filter(function (i) { return i.checked; }).map(function (i) { return i.value; }); }
function ticks() { try { return JSON.parse(localStorage.getItem(TICK)) || {}; } catch (e) { return {}; } }
function saveTicks(t) { try { localStorage.setItem(TICK, JSON.stringify(t)); } catch (e) { /* private browsing: ticks last until the page closes */ } }
function dateText(d) { var p = d.split("-"); return +p[2] + " " + MONTHS[+p[1] - 1]; }
function longDate(d) { return dateText(d) + " " + d.slice(0, 4); }
function today() { var d = new Date(); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
function name(c) { return c.title; }
function list(ns) { // 1, 2, 3, 7 becomes "1 to 3 and 7"
  var runs = [], a = ns.slice().sort(function (x, y) { return x - y; });
  a.forEach(function (n) { var r = runs[runs.length - 1]; if (r && r[1] === n - 1) r[1] = n; else runs.push([n, n]); });
  var t = runs.map(function (r) { return r[0] === r[1] ? String(r[0]) : r[1] === r[0] + 1 ? r[0] + " and " + r[1] : r[0] + " to " + r[1]; });
  return t.length > 1 && a.length > 2 ? t.slice(0, -1).join(", ") + (t.length === 2 && /and/.test(t[0] + t[1]) ? ", " : " and ") + t[t.length - 1] : t.join(", ");
}

/* ---------- the form ---------- */
chips("year", "year", "radio", [["5", "5th year"], ["6", "6th year"], ["b", "Both, a two-year plan"]]);
chips("minutes", "minutes", "radio", [35, 40, 45, 50, 55, 60, 70, 80].map(function (n) { return [n, n + " min"]; }));
chips("singles", "singles", "radio", [0, 1, 2, 3, 4, 5, 6].map(function (n) { return [n, n]; }));
chips("doubles", "doubles", "radio", [0, 1, 2, 3].map(function (n) { return [n, n]; }));

function yearParts(y) { // parts of the form that change with the year group
  chips("tests", "tests", "checkbox", TESTS.filter(function (t) { return !(t[0] === "mock" && y === "5") && !(t[0] === "summer" && y === "6"); }).map(function (t) { return [t[0], t[1] + (y === "b" && t[0] === "mock" ? ", 6th year" : y === "b" && t[0] === "summer" ? ", 5th year" : "")]; }));
  chips("aac", "aac", "radio", AACS[y]);
  $("w6").hidden = y !== "b"; $("weeks-u").textContent = y === "b" ? "weeks in 5th year" : "weeks";
}
function chapterBoxes() {
  $("chapters").innerHTML = T.GROUPS.map(function (g) {
    return '<div class="gp" role="group" aria-label="' + g[0] + '"><b>' + g[0] + '</b><div class="chips">' + course.chapters.slice(g[1] - 1, g[2]).map(function (c) { return '<label><input type="checkbox" name="ch" value="' + c.n + '"><span>' + c.n + ". " + esc(name(c)) + "</span></label>"; }).join("") + "</div></div>";
  }).join("");
}
function chapterCount() { var n = got("ch").map(Number); $("chs").textContent = "10. Chapters to cover" + (n.length ? ": " + list(n) : ""); }
function yearDefaults(y, start) {
  var w6 = T.weeksLeft(T.september(T.schoolYearEnd(start)));
  return { year: y, start: start, weeks: T.weeksLeft(start), weeks6: w6, singles: 3, doubles: 1, minutes: 40, chapters: T.defaults(y), time: {}, tests: { xmas: 1, mock: 1, summer: 1 }, revision: y === "5" ? 1 : 4, aac: y === "5" ? "start" : y === "6" ? "finish" : "all" };
}
function quickDates() {
  var t = today(), now = T.nextOpen(t), sep = T.defaultStart(t), opts = [[now, "Next open week, " + dateText(now)]];
  if (sep !== now) opts.push([sep, "September " + sep.slice(0, 4)]);
  $("quick").innerHTML = opts.map(function (x) { return '<button type="button" data-d="' + x[0] + '">' + x[1] + "</button>"; }).join("");
}
function fill() {
  set("year", [o.year]); yearParts(o.year);
  $("start").value = o.start; $("weeks").value = o.weeks; $("weeks6").value = o.weeks6; $("revision").value = o.revision;
  set("minutes", [String(o.minutes)]); set("singles", [String(o.singles)]); set("doubles", [String(o.doubles)]);
  set("tests", Object.keys(o.tests).filter(function (k) { return o.tests[k]; })); set("aac", [o.aac]);
  set("ch", o.chapters.map(String)); chapterCount();
}
function autoWeeks() {
  if (touched) return;
  var s = $("start").value; if (!s) return;
  $("weeks").value = T.weeksLeft(s); $("weeks6").value = T.weeksLeft(T.september(T.schoolYearEnd(s)));
}

function readLink() {
  var q = new URLSearchParams(location.search), n = function (k, lo, hi, d) { var v = parseInt(q.get(k), 10); return v >= lo && v <= hi ? v : d; };
  var y = ["5", "6", "b"].indexOf(q.get("year")) >= 0 ? q.get("year") : "5", s = q.get("start") || "";
  var d = yearDefaults(y, /^20\d\d-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s) && !isNaN(Date.parse(s)) ? s : T.defaultStart(today()));
  d.linked = q.has("year");
  if (!d.linked) return d;
  touched = true;
  d.weeks = n("weeks", 1, 40, d.weeks); d.weeks6 = n("weeks6", 1, 40, d.weeks6); d.singles = n("singles", 0, 6, 3); d.doubles = n("doubles", 0, 3, 1); if (!d.singles && !d.doubles) d.singles = 1;
  d.minutes = n("mins", 35, 80, 40); if (!all("minutes").some(function (i) { return +i.value === d.minutes; })) d.minutes = 40;
  d.revision = n("rev", 0, 12, d.revision);
  if (q.has("tests")) { d.tests = {}; q.get("tests").split(".").forEach(function (k) { if (/^(xmas|mock|summer)$/.test(k)) d.tests[k] = 1; }); }
  if (AACS[y].some(function (a) { return a[0] === q.get("aac"); })) d.aac = q.get("aac");
  var seen = {}, ch = (q.get("ch") || "").split(".").map(Number).filter(function (c) { return c >= 1 && c <= 26 && c % 1 === 0 && !seen[c] && (seen[c] = 1); });
  if (ch.length) d.chapters = ch;
  (q.get("time") || "").split(".").forEach(function (t) { var m = /^(\d+)([+-]?\d)$/.exec(t.replace("p", "+").replace("m", "-")); if (m && seen[m[1]] && +m[2] >= -2 && +m[2] <= 5) d.time[m[1]] = +m[2]; });
  return d;
}
function writeLink() {
  var time = Object.keys(o.time).filter(function (k) { return o.time[k] && o.chapters.indexOf(+k) >= 0; }).map(function (k) { return k + (o.time[k] > 0 ? "p" : "m") + Math.abs(o.time[k]); }).join(".");
  history.replaceState(null, "", location.pathname + "?year=" + o.year + "&start=" + o.start + "&weeks=" + o.weeks + (o.year === "b" ? "&weeks6=" + o.weeks6 : "") + "&mins=" + o.minutes + "&singles=" + o.singles + "&doubles=" + o.doubles +
    "&tests=" + Object.keys(o.tests).filter(function (k) { return o.tests[k]; }).join(".") + "&rev=" + o.revision + "&aac=" + o.aac + "&ch=" + o.chapters.join(".") + (time ? "&time=" + time : ""));
}

/* ---------- the plan ---------- */
function show(focus) {
  plan = T.build(o, course);
  // school terms: a new one starts after Christmas and after Easter
  plan.weeks.forEach(function (w) { var m = +w.date.slice(5, 7); w.termNo = m >= 8 ? 0 : w.date > easter(w.date) ? 2 : 1; w.key = w.year + "." + w.termNo; });
  plan.named = plan.weeks[plan.weeks.length - 1].date < T.LASTDATE && plan.weeks[0].date >= "2026-08-24";
  writeLink(); summary(); blocks(); weekly(); labs();
  $("out").hidden = false;
  if (focus) { $("plan-h").focus({ preventScroll: true }); $("plan").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }
}
function easter(d) { // Easter Sunday, by the usual calendar rule
  var y = +d.slice(0, 4), a = y % 19, b = Math.floor(y / 100), c = y % 100, h = (19 * a + b - Math.floor(b / 4) - Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3) + 15) % 30, l = (32 + 2 * (b % 4) + 2 * Math.floor(c / 4) - h - c % 4) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451), k = h + l - 7 * m + 114;
  return y + "-" + pad(Math.floor(k / 31)) + "-" + pad(k % 31 + 1);
}
function termName(w) { return (o.year === "b" ? (w.year === 5 ? "5th year, " : "6th year, ") + TERMS[w.termNo].toLowerCase() : TERMS[w.termNo]); }

function summary() {
  var w = plan.weeks, end = w[w.length - 1], adv = T.advice(plan), h = "", who = { "5": "5th year", "6": "6th year", b: "5th and 6th year" }[o.year];
  var perWeek = [o.singles ? plural(o.singles, "single") : "", o.doubles ? plural(o.doubles, "double") : ""].filter(Boolean).join(" and ");
  h += '<p class="sum"><b>' + who + ": " + (o.year === "b" ? o.weeks + " and " + o.weeks6 + " weeks" : plural(o.weeks, "week")) + ", " + perWeek + " a week, " + o.minutes + "-minute classes.</b> That's about " + Math.round(plan.minutes / 60) + " hours in class for " + plural(o.chapters.length, "chapter") + (plan.labs ? ", " + plural(plan.labs, "experiment") : "") +
    (o.aac === "none" ? "" : o.aac === "start" ? ", and the start of the investigation" : ", and the investigation") + ". It starts in the week of " + longDate(w[0].date) + " and ends in the week of " + longDate(end.date) + ".</p>";
  if (adv.cut) h += '<p class="tip"><b>' + (plan.done ? "This is a tight year." : "This doesn't all fit.") + "</b> " + (plan.done ? "Classes move through topics faster than we'd suggest. " : missing() + " ") + (adv.cut.length < o.chapters.length ? "Taking out " + chapterWord(adv.cut) + " gives a comfortable pace.</p>" + '<div class="acts noprint"><button class="act" type="button" data-cut="' + adv.cut.join(".") + '">Take out ' + chapterWord(adv.cut) + "</button></div>" : "</p>");
  else if (adv.add) h += '<p class="tip"><b>You have time to spare.</b> There is room for ' + chapterWord(adv.add) + " too.</p>" + '<div class="acts noprint"><button class="act" type="button" data-add="' + adv.add.join(".") + '">Add ' + chapterWord(adv.add) + "</button></div>";
  else h += '<p class="tip"><b>' + (plan.pace < .9 ? "This fits, with little time to spare." : "This fits comfortably.") + "</b> " + (plan.spare > 8 ? "There are " + plan.spare + " free classes left over. Use More time below to share them out. " : "") + "The last class before each holiday is kept for catching up.</p>";
  if (!o.doubles && o.minutes < 55) h += '<p class="tip">With no double class, longer experiments run over two single classes. Use the first to prepare solutions and practise, and the second to do the experiment.</p>';
  if (o.aac !== "none") h += '<p class="tip">The new brief is sent to schools in the second term of 5th year. ' + (o.year === "5" ? "" : "Check the final date on it, and move faster if your school sets an earlier one. ") + '<a href="../#aac">Open the AAC section</a></p>';
  if (w.some(function (x) { return x.summer || x.date.slice(5, 7) === "06"; })) h += '<p class="tip"><b>This plan runs past the end of May.</b> Use fewer weeks, or an earlier start.</p>';
  if (!plan.named) h += '<p class="tip">We don\'t have the school holiday dates for all of these weeks, so check the dates yourself.</p>';
  $("summary").innerHTML = h;
}
function chapterWord(ns) { return (ns.length > 1 ? "chapters " : "chapter ") + list(ns); }
function missing() {
  var a = [], L = plan.left;
  if (L.chapters.length) a.push(L.chapters.length === o.chapters.length ? "every chapter" : "all of " + chapterWord(L.chapters.map(function (c) { return c.n; })));
  if (L.labs) a.push(plural(L.labs, "experiment")); if (L.aac) a.push("part of the investigation");
  return "There isn't time for " + (a.length > 1 ? a.slice(0, -1).join(", ") + " and " + a[a.length - 1] : a[0]) + ".";
}
function chapterWeeks(c) { // weeks a chapter runs over, its experiments included
  var a = [];
  plan.slots.forEach(function (s) { s.items.forEach(function (it) { if ((it.k === "ch" && it.c.n === c.n) || (it.k === "lab" && it.e.c === c.n)) a.push(s.week); }); });
  return a.length ? [a[0], a[a.length - 1]] : null;
}
function weekText(a) { var y = o.year === "b" ? (a[0].year === 5 ? "5th year, " : "6th year, ") : ""; return y + (a[0] === a[1] ? "week " + a[0].n : a[0].year !== a[1].year ? "week " + a[0].n + " into 6th year" : "weeks " + a[0].n + " to " + a[1].n); }
function blocks() {
  $("blocks").innerHTML = plan.chapters.map(function (c, i) {
    var w = chapterWeeks(c), t = o.time[c.n] || 0, mins = c.chunks.reduce(function (a, x) { return a + x.min; }, 0), l = c.labs.filter(function (e) { return !e.again; }).length, b = function (act, label, off) { return '<button type="button" data-act="' + act + '" data-n="' + c.n + '" aria-label="' + label + ", chapter " + c.n + '"' + (off ? " disabled" : "") + ">" + label + "</button>"; };
    return '<li><b><a href="../#ch' + pad(c.n) + '">' + c.n + ". " + esc(name(c.info)) + "</a></b><small>" + (w ? weekText(w).replace(/^./, function (x) { return x.toUpperCase(); }) : "Doesn't fit") + (mins ? " · about " + plural(Math.max(1, Math.round(mins / o.minutes)), "class") : "") + (l ? " · " + plural(l, "experiment") : "") + "</small><small>" + esc(c.info.unit.replace(/^Course unit /, "")) + "</small>" +
      '<details class="tw"' + (open === c.n ? " open" : "") + '><summary aria-label="Change chapter ' + c.n + '">Change</summary><div>' + b("up", "Earlier", i === 0) + b("down", "Later", i === plan.chapters.length - 1) + b("less", "Less time", t <= -2) + b("more", "More time", t >= 5) + "</div></details></li>";
  }).join("");
}

function file(n, sub) { var f = (files["ch" + pad(n)] || []).filter(function (x) { return x.s === sub; })[0]; return f ? "../" + f.p : null; }
function courseFile(t) { var f = (files.course || []).filter(function (x) { return x.t.indexOf(t) >= 0; })[0]; return f ? "../" + f.p : null; }
function homework(it) { // [text, link]
  var n = it.c.n, p = pad(n), list = [["Worksheet", file(n, "Student Worksheets")], ["Self-marking quiz", "../#quiz-" + p], ["Read the notes", "../#notes-" + p], ["True or false: fix it", file(n, "Common mistakes")]];
  if (it.test) return ["Examination questions", file(n, "Examination Questions")];
  return it.first ? ["Learn the flashcards", "../#fc-" + p] : list[(it.i - 1) % list.length];
}
function cell(it, s) { // what one part of a class looks like: title, link, small print, tags, homework
  if (it.k === "lab") return { t: it.e.label, h: "../#lab-" + it.e.n, s: "Experiment for chapter " + it.e.c + (it.part === 1 ? ". Class 1 of 2: get ready and practise" : it.part === 2 ? ". Class 2 of 2: do it and write it up" : ""), tags: [["lab", "Lab"]] };
  if (it.k === "aac") return { t: it.a.t + (it.part ? ", " + it.part : ""), h: "../#aac-stages", s: "Chemistry in Practice Investigation", tags: [["aac", "AAC"]].concat(it.a.lab ? [["lab", "Lab"]] : []) };
  if (it.k === "rev") return { rev: it.tasks.map(function (x) { return x.file ? { t: x.t, h: courseFile(x.file) } : { t: x.t + (it.more ? ", continued" : ""), h: "../#ch" + pad(x.from), s: "Chapters " + x.from + " to " + x.to }; }), tags: [["", "Revision"]] };
  var n = it.c.n, t = it.topics.length ? it.topics.join("; ") + (it.again ? ", continued" : "") : it.more ? it.more + ", continued" : "";
  if (it.test) t = t ? t + "; then chapter test" : "Exam questions and chapter test";
  return { t: t, h: it.test && !it.topics.length ? file(n, "Chapter Tests") : "../#notes-" + pad(n), s: "Chapter " + n + ": " + name(it.c.info), slides: it.first ? file(n, "Teaching PowerPoints") : null, test: it.test && it.topics.length ? file(n, "Chapter Tests") : null, tags: it.test ? [["test", "Test"]] : [], hw: homework(it) };
}
function catchText(s) { return s.extra ? "Free class: catch up, or exam questions on recent chapters" : "Catch up before the holidays"; }
function tag(x) { return '<span class="rm ' + x[0] + '">' + x[1] + "</span>"; }
function weekly() {
  var h = "", key = null;
  plan.weeks.forEach(function (w) {
    if (plan.named && key !== w.key) { key = w.key; h += '<h3 class="term">' + termName(w) + "</h3>"; }
    var d = '<div class="d"><b>Week ' + w.n + "</b><small>" + dateText(w.date) + "</small></div>";
    if (w.off) { h += '<div class="wk off">' + d + "<div><b>" + w.off + "</b></div></div>"; return; }
    h += '<div class="wk">' + d + '<div class="cs">' + plan.slots.filter(function (s) { return s.week === w; }).map(function (s) {
      var top = '<span class="n">Class ' + s.c + (s.dbl ? "</span> " + tag(["dbl", "Double"]) : "</span>");
      if (s.use === "catch") return '<div class="c">' + top + "<div>" + catchText(s) + "</div></div>";
      return '<div class="c">' + top + s.items.map(function (it) {
        var c = cell(it, s);
        if (c.rev) return c.rev.map(function (r) { return '<div><a href="' + r.h + '">' + esc(r.t) + "</a>" + (r.s ? "<small>" + r.s + "</small>" : "") + "</div>"; }).join("");
        return '<div><a href="' + c.h + '">' + esc(c.t) + "</a><small>" + esc(c.s) + (c.slides ? ' · <a href="' + c.slides + '">Slides</a>' : "") + (c.test ? ' · <a href="' + c.test + '">Test</a>' : "") + "</small>" + c.tags.map(tag).join("") + (c.hw ? '<small class="hw">Homework: <a href="' + c.hw[1] + '">' + c.hw[0] + "</a></small>" : "") + "</div>";
      }).join("") + "</div>";
    }).join("") + "</div></div>";
  });
  $("weekly").innerHTML = h;
}

/* ---------- the lab list ---------- */
function labRows() { // each experiment once, in the week it happens
  var rows = [];
  plan.slots.forEach(function (s) { s.items.forEach(function (it) { if (it.k === "lab" && it.part !== 2 && !it.e.again) rows.push({ w: s.week, s: s, e: it.e }); }); });
  return rows;
}
function labs() {
  var rows = labRows(), done = ticks(), keys = [], h = "";
  rows.forEach(function (r) { if (keys.indexOf(r.w.key) < 0) keys.push(r.w.key); });
  $("shop-t").textContent = rows.length ? "What to book, order and get ready for each experiment, in order. Tick each one off when it's ready. Do a risk assessment and try the experiment yourself first." : "There are no experiments in this plan.";
  keys.forEach(function (k) {
    var a = rows.filter(function (r) { return r.w.key === k; });
    h += (plan.named ? '<h3 class="term">' + termName(a[0].w) + "</h3>" : "") + '<div class="shop labs"><ul>' + a.map(function (r) {
      return '<li><label><input type="checkbox" data-t="' + r.e.n + '"' + (done[r.e.n] ? " checked" : "") + "><span><strong>" + esc(r.e.title) + "</strong><small>" + esc(r.e.app) + "</small>" + (r.e.teach && r.e.teach.Precautions ? "<small><strong>Safety:</strong> " + esc(r.e.teach.Precautions) + "</small>" : "") + "</span><b>Week " + r.w.n + "</b></label></li>";
    }).join("") + "</ul></div>";
  });
  var inv = plan.slots.filter(function (s) { return s.items.some(function (it) { return it.k === "aac" && it.a.lab; }); });
  if (inv.length) h += '<p class="tip" style="margin-top:14px"><b>Investigation:</b> also book the lab for ' + (o.year === "b" ? "6th year, " : "") + "week" + (inv.length > 1 ? "s " : " ") + inv.map(function (s) { return s.week.n; }).filter(function (n, i, a) { return a.indexOf(n) === i; }).join(", ") + ". Students choose their own method, so collect their equipment lists two weeks before.</p>";
  $("list").innerHTML = h;
}

/* ---------- buttons ---------- */
function download(file, rows) {
  var text = "\ufeff" + rows.map(function (r) { return r.map(function (c) { return '"' + String(c).replace(/"/g, '""') + '"'; }).join(","); }).join("\r\n");
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" })); a.download = file;
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
}
function say(t) { $("said").textContent = t; setTimeout(function () { $("said").textContent = ""; }, 4000); }
function whole(id, lo, hi) { var v = Number($(id).value), ok = $(id).value !== "" && v >= lo && v <= hi && v === Math.floor(v); $(id).setAttribute("aria-invalid", !ok); return ok; }
function put(n) { // a chapter added later goes in front of the first one with a bigger number
  for (var i = 0; i < o.chapters.length; i++) if (o.chapters[i] > n) { o.chapters.splice(i, 0, n); return; }
  o.chapters.push(n);
}
function wire() {
  $("year").addEventListener("change", function () {
    var y = got("year")[0], d = yearDefaults(y, $("start").value || T.defaultStart(today()));
    yearParts(y); set("tests", ["xmas", "mock", "summer"]); set("aac", [d.aac]); set("ch", d.chapters.map(String)); $("revision").value = d.revision; chapterCount(); autoWeeks();
  });
  $("start").addEventListener("change", autoWeeks);
  $("quick").addEventListener("click", function (e) { var d = e.target.getAttribute("data-d"); if (d) { $("start").value = d; touched = false; autoWeeks(); } });
  ["weeks", "weeks6"].forEach(function (k) { $(k).addEventListener("input", function () { touched = true; }); });
  $("chapters").addEventListener("change", chapterCount);
  $("ask").addEventListener("submit", function (e) {
    e.preventDefault();
    var y = got("year")[0], okW = whole("weeks", 1, 40), ok6 = y !== "b" || whole("weeks6", 1, 40), okR = whole("revision", 0, 12), s = +got("singles")[0], d = +got("doubles")[0], ch = got("ch").map(Number);
    $("weeks-e").textContent = okW && ok6 ? "" : "Enter a whole number of weeks from 1 to 40.";
    $("rev-e").textContent = okR ? "" : "Enter a whole number of weeks from 0 to 12.";
    $("class-e").textContent = s + d ? "" : "Pick at least one class a week.";
    $("ch-e").textContent = ch.length ? "" : "Tick at least one chapter.";
    if (!ch.length) $("chd").open = true;
    var bad = !okW ? $("weeks") : !ok6 ? $("weeks6") : !(s + d) ? all("singles")[0] : !okR ? $("revision") : !ch.length ? all("ch")[0] : null;
    if (bad) { bad.focus(); return; }
    var old = o.chapters.filter(function (n) { return ch.indexOf(n) >= 0; }), tests = {}; got("tests").forEach(function (t) { tests[t] = 1; });
    o = { year: y, start: $("start").value || T.defaultStart(today()), weeks: +$("weeks").value, weeks6: +$("weeks6").value, singles: s, doubles: d, minutes: +got("minutes")[0], chapters: old, time: o.time, tests: tests, revision: +$("revision").value, aac: got("aac")[0] };
    ch.forEach(function (n) { if (old.indexOf(n) < 0) put(n); });
    $("start").value = o.start; show(true);
  });
  $("summary").addEventListener("click", function (e) {
    var cut = e.target.getAttribute("data-cut"), add = e.target.getAttribute("data-add"); if (!cut && !add) return;
    if (cut) { cut = cut.split(".").map(Number); o.chapters = o.chapters.filter(function (n) { return cut.indexOf(n) < 0; }); } else add.split(".").map(Number).forEach(put);
    set("ch", o.chapters.map(String)); chapterCount(); show(); $("plan-h").focus({ preventScroll: true }); say("Plan updated.");
  });
  $("blocks").addEventListener("click", function (e) {
    var act = e.target.getAttribute("data-act"), n = +e.target.getAttribute("data-n"); if (!act) return;
    var i = o.chapters.indexOf(n), j = act === "up" ? i - 1 : i + 1;
    if (act === "up" || act === "down") { o.chapters[i] = o.chapters[j]; o.chapters[j] = n; } else o.time[n] = (o.time[n] || 0) + (act === "more" ? 1 : -1);
    open = n; show(); say("Plan updated.");
    var b = document.querySelector('[data-act="' + act + '"][data-n="' + n + '"]'); if (b.disabled) b = b.parentNode.querySelector("button:not(:disabled)"); if (b) b.focus();
  });
  $("print").addEventListener("click", function () { window.print(); });
  $("copy").addEventListener("click", function () {
    var done = function () { say("Link copied."); }, no = function () { say("Copy the address at the top of your browser."); };
    if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(done, no); else no();
  });
  $("csv").addEventListener("click", function () {
    var rows = [["Year", "Week", "Week starting", "Class", "Length (minutes)", "What", "Chapter or part of the course", "Type", "Homework", "Link"]], link = function (h) { return new URL(h, location.href).href; };
    plan.weeks.forEach(function (w) {
      if (w.off) { rows.push([w.year, w.n, w.date, "", "", w.off, "", "Tests", "", ""]); return; }
      plan.slots.filter(function (s) { return s.week === w; }).forEach(function (s) {
        var base = [w.year, w.n, w.date, s.c, s.min];
        if (s.use === "catch") { rows.push(base.concat([catchText(s), "", "Catch-up", "", ""])); return; }
        s.items.forEach(function (it) {
          var c = cell(it, s);
          if (c.rev) c.rev.forEach(function (r) { rows.push(base.concat([r.t, r.s || "", "Revision", "", link(r.h)])); });
          else rows.push(base.concat([c.t, c.s, it.k === "lab" ? "Experiment" : it.k === "aac" ? "Investigation" : it.test ? "Theory and test" : "Theory", c.hw ? c.hw[0] : "", link(c.h)]));
        });
      });
    });
    download("chemistry-year-plan.csv", rows);
  });
  $("csv2").addEventListener("click", function () {
    download("chemistry-lab-list.csv", [["Year", "Week", "Week starting", "Class", "Experiment", "Chapter", "Equipment and chemicals", "Safety"]].concat(labRows().map(function (r) { return [r.w.year, r.w.n, r.w.date, r.s.c, r.e.title, r.e.c, r.e.app, (r.e.teach && r.e.teach.Precautions) || ""]; })));
  });
  $("clear").addEventListener("click", function () { saveTicks({}); labs(); });
  $("list").addEventListener("change", function (e) { var k = e.target.getAttribute("data-t"); if (!k) return; var t = ticks(); if (e.target.checked) t[k] = 1; else delete t[k]; saveTicks(t); });
}

function get(u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
Promise.all([get("../manifest.json"), get("../exps.json")]).then(function (d) {
  course = { chapters: d[0].chapters, exps: d[1] };
  d[0].files.forEach(function (f) { (files[f.g] || (files[f.g] = [])).push(f); });
  chapterBoxes(); quickDates(); o = readLink(); fill(); wire(); if (o.linked) show();
}).catch(function () { $("ask").innerHTML = '<p class="tip">Sorry, the planner could not load. Please refresh the page.</p>'; });
})();
