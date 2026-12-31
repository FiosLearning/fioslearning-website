/* Junior Cycle Science Plan my year page: the form, the plan and the equipment list. The planning itself is in planner.js.
   No plan leaves the page: it is kept in the address, so it can be saved or shared. */
(function () {
"use strict";
var T = window.TYPlanner, $ = function (id) { return document.getElementById(id); };
var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
var TERMS = ["Term 1, to Christmas", "Term 2, to Easter", "Term 3, after Easter"];
var YEARS = { 1: "1st Year", 2: "2nd Year", 3: "3rd Year" };
var STRANDS = [["Biological World", "🌱"], ["Chemical World", "⚗️"], ["Physical World", "⚡"], ["Earth and Space", "🌍"]];
var ROOM = { lab: "Lab", "class": "Classroom", out: "Outdoors" };
var P, o, plan;

function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function plural(n, w) { return n + " " + (n === 1 ? w : w === "class" ? "classes" : w + "s"); }
function pad(n) { return ("0" + n).slice(-2); }
function chips(id, name, type, list) { $(id).innerHTML = list.map(function (x) { return '<label><input type="' + type + '" name="' + name + '" value="' + x[0] + '"><span>' + x[1] + "</span></label>"; }).join(""); }
function all(name) { return [].slice.call(document.getElementsByName(name)); }
function set(name, values) { values = values.map(String); all(name).forEach(function (i) { i.checked = values.indexOf(i.value) >= 0; }); }
function got(name) { return all(name).filter(function (i) { return i.checked; }).map(function (i) { return i.value; }); }
function dateText(d) { return +d.slice(8) + " " + MONTHS[+d.slice(5, 7) - 1]; }
function today() { var d = new Date(); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
function goodDate(s) { return /^20\d\d-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s || "") && !isNaN(Date.parse(s)); }
function same(a, b) { return a.slice().sort().join() === b.slice().sort().join(); }

/* ---------- the questions ---------- */
function setUp() {
  chips("year", "year", "radio", [[1, "1st Year"], [2, "2nd Year"], [3, "3rd Year"]]);
  chips("classes", "classes", "radio", [1, 2, 3, 4, 5].map(function (n) { return [n, n]; }));
  chips("minutes", "minutes", "radio", [35, 40, 45, 50, 55, 60, 80, 90, 120].map(function (n) { return [n, n + " min"]; }));
  chips("dbl", "dbl", "radio", [[0, "No"], [1, "Yes, one a week"]]);
  chips("cba", "cba", "radio", [[1, "Yes, three weeks"], [0, "No"]]);
  var now = P.schoolYear(today()), next = P.schoolYear(today(), true), from = T.defaultStart(today()), left = P.weeksTo(from, now.end);
  var spans = [[now.start + "/30", "All of " + now.name]];
  if (from > now.start && left > 0) spans.push([from + "/" + left, "From " + dateText(from) + " to the summer"]);
  spans.push([next.start + "/30", "All of " + next.name]);
  chips("spans", "span", "radio", spans);
  $("chs").innerHTML = STRANDS.map(function (s) {
    return "<h4>" + s[1] + " " + s[0] + '</h4><div class="chips">' + Object.keys(P.CH).filter(function (n) { return P.CH[n].s === s[0]; }).map(function (n) { return '<label><input type="checkbox" name="ch" value="' + n + '"><span>' + n + ". " + esc(P.CH[n].t) + "</span></label>"; }).join("") + "</div>";
  }).join("");
}
function hints() {
  var y = +got("year")[0], n = got("ch").length, usual = same(got("ch").map(Number), P.years[y]);
  $("cbaq").hidden = y === 1; $("dblq").hidden = +got("minutes")[0] > 60;
  $("cba-h").innerHTML = (y === 2 ? "CBA 1, the Extended Experimental Investigation." : "CBA 2, the Science in Society Investigation.") + ' Schools choose one or two CBAs, so <a href="../../jc-themes/cba/">check this year\'s arrangements</a>.';
  $("ch-h").textContent = usual ? "We suggest these " + n + " for " + YEARS[y] + ". Schools split the course differently, so add or take out chapters to match yours." : plural(n, "chapter") + " picked.";
  var v = $("start").value + "/" + $("weeks").value; set("span", [v]);
}
function read() {
  var q = new URLSearchParams(location.search), n = function (k, lo, hi, d) { var v = parseInt(q.get(k), 10); return v >= lo && v <= hi ? v : d; };
  var y = n("year", 1, 3, 1), seen = {}, ch = (q.get("ch") || "").split(".").map(Number).filter(function (c) { if (!P.CH[c] || seen[c]) return false; return seen[c] = true; });
  return { year: y, weeks: n("weeks", 1, 40, 30), classes: n("classes", 1, 5, 4), minutes: n("mins", 30, 120, 40), dbl: n("double", 0, 1, 0), cba: n("cba", 0, 1, 1), cbaWeek: n("cbaweek", 1, 40, 0),
    start: goodDate(q.get("start")) ? q.get("start") : P.schoolYear(today()).start, chapters: ch.length ? ch : P.years[y].slice(), linked: q.has("weeks") };
}
function write() {
  history.replaceState(null, "", location.pathname + "?year=" + o.year + "&weeks=" + o.weeks + "&classes=" + o.classes + "&mins=" + o.minutes + (o.dbl ? "&double=1" : "") + (o.year > 1 && !o.cba ? "&cba=0" : "") + (o.cbaWeek ? "&cbaweek=" + o.cbaWeek : "") + "&start=" + o.start + "&ch=" + o.chapters.join("."));
}
function fillForm() {
  o.minutes = all("minutes").map(function (i) { return +i.value; }).sort(function (a, b) { return Math.abs(a - o.minutes) - Math.abs(b - o.minutes); })[0];
  if (o.minutes > 60) o.dbl = 0;
  $("weeks").value = o.weeks; $("start").value = o.start;
  set("year", [o.year]); set("classes", [o.classes]); set("minutes", [o.minutes]); set("dbl", [o.dbl]); set("cba", [o.cba]); set("ch", o.chapters); hints();
}

/* ---------- the plan ---------- */
function show(focus) {
  plan = P.build(o); write(); summary(); blocks(); weekly(); practicals();
  $("out").hidden = false;
  if (focus) { $("plan-h").focus({ preventScroll: true }); $("plan").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }
}
function names(list) { return list.map(function (n) { return n + ". " + P.CH[n].t; }).join("; "); }
function summary() {
  var w = plan.cal, a = w[0].date, z = w[w.length - 1].date, h = "", pr = plan.chapters.filter(function (n) { return P.CH[n].P; }).length;
  function tip(t, warn) { h += '<p class="tip' + (warn ? " warn" : "") + '">' + t + "</p>"; }
  h += '<p class="sum"><b>' + YEARS[o.year] + ": " + plural(o.weeks, "week") + ", " + plural(o.classes, "class") + " a week, " + o.minutes + " minutes each" + (o.dbl ? ", with one double" : "") + ".</b> That's " + plural(plan.slots.length, "class") + ", or about " + plural(Math.round(plan.hours), "hour") + ", for " + plural(plan.chapters.length, "chapter") + " and " + plural(pr, "practical") +
    ". It starts in the week of " + dateText(a) + " " + a.slice(0, 4) + " and ends in the week of " + dateText(z) + " " + z.slice(0, 4) + ".</p>";
  if (plan.left.length) tip("<b>Not enough time for:</b> " + esc(names(plan.left)) + ". Add weeks, take out a different chapter, or leave " + (plan.left.length === 1 ? "it" : "them") + " for another year.", true);
  if (plan.cut.length) {
    var rec = plan.cut.filter(function (l) { return l.k === "review"; }), top = plan.cut.filter(function (l) { return l.k === "topic"; });
    tip("<b>It's a tight fit.</b> " + (top.length ? "To make room, the plan leaves out: " + esc(top.map(function (l) { return l.t + " (chapter " + l.c.n + ")"; }).join("; ")) + ". " : "") + (rec.length ? "Set the recap quiz for homework in " + (rec.length === 1 ? "chapter " : "chapters ") + rec.map(function (l) { return l.c.n; }).sort(function (x, y) { return x - y; }).join(", ") + "." : ""));
  }
  if (plan.free) tip("You have " + plural(plan.free, "spare class") + " at the end." + (plan.free >= 5 ? " Add a chapter below, or use them for projects, a science fair or revision." : " Use " + (plan.free === 1 ? "it" : "them") + " for catching up."));
  if (o.minutes < 45) tip("Practicals are planned for about 40 minutes, including clearing up. In a " + o.minutes + "-minute class, have the equipment set out beforehand and leave the write-up for homework" + (o.dbl ? ". Where it can, the plan puts them in your double." : "."));
  if (plan.cbaWeek && o.weeks > 2) tip((o.year === 2 ? "CBA 1" : "CBA 2") + " runs from week " + plan.cbaWeek + " to week " + (plan.cbaWeek + 2) + '. Check the <a href="../../jc-themes/cba/">CBA page</a> and this year\'s key dates before you fix it.');
  if (o.weeks >= 28 && plan.hours < 60) tip("The specification is designed for at least 200 hours over three years, or about 67 hours a year. This plan has about " + Math.round(plan.hours) + ".");
  if (w.some(function (x) { return x.summer; })) tip("<b>This plan runs past the end of May.</b> Use fewer weeks, or an earlier start.", true);
  if (w.some(function (x) { return P.termName(x) < 0; })) tip("We don't have the school holiday dates for all of these weeks, so check the dates yourself.");
  $("summary").innerHTML = h;
}
function blocks() {
  $("blocks").innerHTML = plan.chapters.map(function (n, i) {
    var c = P.CH[n], s = plan.span[n], b = function (act, label, text, off) { return '<button type="button" data-act="' + act + '" data-n="' + n + '" aria-label="' + label + " " + esc(c.t) + '"' + (off ? " disabled" : "") + (act === "out" ? ' class="x"' : "") + ">" + text + "</button>"; };
    return '<li><b><span aria-hidden="true">' + c.e + '</span> <a href="../#ch' + pad(n) + '">' + n + ". " + esc(c.t) + "</a></b><small>" + (s[0] === s[1] ? "Week " + s[0] : "Weeks " + s[0] + " to " + s[1]) + " · " + plural(s[2], "class") + '</small><div class="mv">' +
      b("up", "Move earlier:", "↑", !i) + b("down", "Move later:", "↓", i === plan.chapters.length - 1) + b("out", "Take out:", "Take out", plan.chapters.length === 1) + "</div></li>";
  }).join("");
  $("addch").innerHTML = '<option value="">Choose…</option>' + STRANDS.map(function (s) {
    var L = Object.keys(P.CH).filter(function (n) { return P.CH[n].s === s[0] && o.chapters.indexOf(+n) < 0; });
    return L.length ? '<optgroup label="' + s[0] + '">' + L.map(function (n) { return '<option value="' + n + '">' + n + ". " + esc(P.CH[n].t) + "</option>"; }).join("") + "</optgroup>" : "";
  }).join("");
  $("cbamove").hidden = !plan.cbaWeek;
  if (plan.cbaWeek) $("cbaw").innerHTML = plan.cal.slice(0, -2).map(function (w) { return '<option value="' + w.n + '"' + (w.n === plan.cbaWeek ? " selected" : "") + ">Week " + w.n + ", " + dateText(w.date) + "</option>"; }).join("");
}
function href(l) {
  if (!l.c) return l.k === "cba" ? "../../jc-themes/cba/" : "../#course";
  var n = pad(l.c.n), f = l.c.f;
  if (l.k === "prac") return "../#pdf-" + n + "-prac";
  if (l.k === "review") return "../#quiz-" + n;
  if (l.k === "ws") return "../#pdf-" + n + "-ws";
  if (l.k === "test" && f.indexOf("quiz") >= 0) return "../#pdf-" + n + "-quiz";
  return "../#ch" + n;
}
function emptyText(s) { return s.use === "catch" ? "Catch up and end-of-term quiz" : "Spare class: catch up, a project or revision"; }
function weekly() {
  var h = "", term = -1;
  plan.cal.forEach(function (w) {
    var t = P.termName(w);
    if (t >= 0 && t !== term) { term = t; h += '<h3 class="term">' + TERMS[t] + "</h3>"; }
    h += '<div class="wk"><div class="d"><b>Week ' + w.n + "</b><small>" + dateText(w.date) + '</small></div><div class="cs">' + plan.slots.filter(function (s) { return s.week === w; }).map(function (s) {
      var tag = o.classes > 1 ? "<small>Class " + s.c + (s.dbl ? ", double" : "") + "</small>" : "", last = null;
      if (!s.items.length) return '<div class="c">' + tag + "<span>" + emptyText(s) + "</span></div>";
      return '<div class="c">' + tag + s.items.map(function (l) {
        var ch = l.c && l.c !== last ? '<small><span aria-hidden="true">' + l.c.e + "</span> " + l.c.n + ". " + esc(l.c.t) + "</small>" : ""; last = l.c;
        return "<div>" + ch + '<a href="' + href(l) + '">' + (l.k === "prac" ? "Practical: " : "") + esc(l.t) + "</a>" + (l.k === "prac" ? ' <span class="rm ' + l.r + '">' + ROOM[l.r] + "</span>" : "") + "</div>";
      }).join("") + "</div>";
    }).join("") + "</div></div>";
  });
  $("weekly").innerHTML = h;
}
function pracList() {
  var out = [];
  plan.slots.forEach(function (s) { s.items.forEach(function (l) { if (l.k === "prac") out.push({ s: s, c: l.c, p: l.c.P }); }); });
  return out;
}
function practicals() {
  var L = pracList(), term = -1;
  $("prac").hidden = !L.length;
  $("prac-t").textContent = "What each practical needs, in the order you teach them. The amounts are for one group, so multiply by the number of groups in your class. Check every practical against your own risk assessment first.";
  $("list").innerHTML = L.map(function (x) {
    var t = P.termName(x.s.week), head = t >= 0 && t !== term ? '<h3 class="term">' + TERMS[t] + "</h3>" : ""; term = t;
    return head + '<div class="pr"><b><a href="../#pdf-' + pad(x.c.n) + '-prac">' + esc(x.p.t) + '</a></b> <span class="rm ' + x.p.r + '">' + ROOM[x.p.r] + "</span><small>Week " + x.s.week.n + " (" + dateText(x.s.week.date) + ")" + (o.classes > 1 ? ", class " + x.s.c : "") + " · Chapter " + x.c.n + (x.p.n ? ". " + esc(x.p.n) : "") + "</small><ul>" + x.p.k.map(function (k) { return "<li>" + esc(k) + "</li>"; }).join("") + "</ul></div>";
  }).join("");
}

function download(name, rows) {
  var text = "\ufeff" + rows.map(function (r) { return r.map(function (c) { return '"' + String(c).replace(/"/g, '""') + '"'; }).join(","); }).join("\r\n");
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" })); a.download = name;
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
}
function say(t) { $("said").textContent = t; setTimeout(function () { $("said").textContent = ""; }, 4000); }
function url(h) { return new URL(h, location.href).href; }

function wire() {
  $("ask").addEventListener("change", function (e) {
    var n = e.target.name;
    if (n === "year") set("ch", P.years[+got("year")[0]]);
    if (n === "span") { var v = e.target.value.split("/"); $("start").value = v[0]; $("weeks").value = v[1]; }
    hints();
  });
  $("ask").addEventListener("submit", function (e) {
    e.preventDefault();
    var w = Number($("weeks").value), good = w >= 1 && w <= 40 && w === Math.floor(w), y = +got("year")[0], ch = got("ch").map(Number), mins = +got("minutes")[0];
    $("weeks-e").textContent = good ? "" : "Enter a whole number of weeks from 1 to 40.";
    $("weeks").setAttribute("aria-invalid", !good);
    if (!good) { $("weeks").focus(); return; }
    if (!ch.length) { ch = P.years[y].slice(); set("ch", ch); }
    // keep an order the teacher has already set, then our suggested order
    var order = (o.year === y ? o.chapters : []).concat(P.years[y], P.years[1], P.years[2], P.years[3]);
    ch.sort(function (a, b) { return order.indexOf(a) - order.indexOf(b); });
    o = { year: y, weeks: w, classes: +got("classes")[0], minutes: mins, dbl: mins > 60 ? 0 : +got("dbl")[0], cba: +got("cba")[0], cbaWeek: 0, start: goodDate($("start").value) ? $("start").value : P.schoolYear(today()).start, chapters: ch };
    $("start").value = o.start; hints(); show(true);
  });
  $("blocks").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    var n = +b.getAttribute("data-n"), act = b.getAttribute("data-act"), i = o.chapters.indexOf(n), c = o.chapters, name = P.CH[n].t;
    if (act === "out") c.splice(i, 1); else { var j = act === "up" ? i - 1 : i + 1; c[i] = c[j]; c[j] = n; }
    set("ch", c); hints(); show(); say(act === "out" ? name + " taken out." : name + (act === "up" ? " moved earlier." : " moved later."));
    var next = document.querySelector('#blocks button[data-n="' + n + '"][data-act="' + act + '"]:not(:disabled)') || document.querySelector('#blocks button[data-n="' + n + '"]:not(:disabled)') || $("addch"); next.focus();
  });
  $("addch").addEventListener("change", function () { var n = +this.value; if (!n) return; o.chapters.push(n); set("ch", o.chapters); hints(); show(); say(P.CH[n].t + " added at the end."); });
  $("cbaw").addEventListener("change", function () { o.cbaWeek = +this.value; show(); say("CBA moved."); });
  $("print").addEventListener("click", function () { window.print(); });
  $("copy").addEventListener("click", function () {
    var done = function () { say("Link copied."); }, no = function () { say("Copy the address at the top of your browser."); };
    if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(done, no); else no();
  });
  $("csv").addEventListener("click", function () {
    var rows = [["Week", "Week starting", "Class", "Length (minutes)", "Chapter", "Lesson", "Type", "Room", "Link"]], K = { topic: "Lesson", prac: "Practical", review: "Recap", ws: "Practice", test: "Test", more: "Support", cba: "CBA", revise: "Revision" };
    plan.slots.forEach(function (s) {
      if (!s.items.length) rows.push([s.week.n, s.week.date, s.c, s.len, "", emptyText(s), "", "", ""]);
      s.items.forEach(function (l) { rows.push([s.week.n, s.week.date, s.c, s.len, l.c ? l.c.n + ". " + l.c.t : "", l.t, K[l.k], l.k === "prac" ? ROOM[l.r] : "", url(href(l))]); });
    });
    download("junior-cycle-science-year-" + o.year + "-plan.csv", rows);
  });
  $("csv2").addEventListener("click", function () {
    var rows = [["Week", "Week starting", "Chapter", "Practical", "Room", "Equipment (per group)", "Note"]];
    pracList().forEach(function (x) { x.p.k.forEach(function (k, i) { rows.push([x.s.week.n, x.s.week.date, x.c.n, x.p.t, ROOM[x.p.r], k, i ? "" : x.p.n || ""]); }); });
    download("junior-cycle-science-year-" + o.year + "-equipment.csv", rows);
  });
}

function json(u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
Promise.all([json("planner-data.json"), json("../data.json")]).then(function (d) {
  P = window.JCPlanner(d[0], d[1].chapters, T); setUp(); o = read(); fillForm(); wire(); if (o.linked) show();
}).catch(function () { $("ask").innerHTML = '<p class="tip">Sorry, the planner could not load. Please refresh the page.</p>'; });
})();
