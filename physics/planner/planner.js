/* LC Physics "Plan my year": turns a teacher's weeks, classes, class length, level and chapters into a week-by-week plan.
   Data: data.json, built by tools/physics_teach/planner_data.py. Nothing leaves the page; the plan is kept in the address so it can be saved or shared. */
(function () {
"use strict";
var $ = function (id) { return document.getElementById(id); };

/* ---------- school calendar ---------- */
// Weeks (named by their Monday) when schools close, from the Department's Circular 0018/2026 (same list as the TY planner). Part weeks count as closed.
var CLOSED = ["2026-10-26", "2026-12-21", "2026-12-28", "2027-01-04", "2027-02-15", "2027-03-22", "2027-03-29",
  "2027-10-25", "2027-12-20", "2027-12-27", "2028-01-03", "2028-02-21", "2028-04-10", "2028-04-17",
  "2028-10-30", "2028-12-25", "2029-01-01", "2029-02-12", "2029-03-26", "2029-04-02"];
var DAY = 864e5, MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
function iso(d) { return d.toISOString().slice(0, 10); }
function parse(s) { return new Date(s + "T00:00:00Z"); }
function monday(s) { var d = parse(s), w = (d.getUTCDay() + 6) % 7; return iso(new Date(d - w * DAY)); }
function addWeek(s) { return iso(new Date(+parse(s) + 7 * DAY)); }
function today() { var d = new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
function defaultStart(t) {
  // a year plan usually starts in September: from December on, offer next September; in the autumn, offer next week
  var d = monday(t); if (d < t) d = addWeek(d);
  var m = +t.slice(5, 7);
  if (m < 9 || m === 12) { var y = +t.slice(0, 4) + (m === 12 ? 1 : 0), sep = y + "-09-01"; d = monday(sep); }
  while (CLOSED.indexOf(d) >= 0) d = addWeek(d);
  return d;
}
function calendar(start, weeks) { // teaching weeks only, skipping school holidays; summer (July and August) is skipped too
  var out = [], d = monday(start), guard = 0;
  while (out.length < weeks && guard++ < 400) {
    var m = +d.slice(5, 7), summer = m === 6 || m === 7 || m === 8 && +d.slice(8) < 25; // schools are closed or in exams from June to late August
    if (CLOSED.indexOf(d) < 0 && !summer) out.push({ n: out.length + 1, date: d });
    d = addWeek(d);
  }
  return out;
}
function dateText(d) { var p = d.split("-"); return +p[2] + " " + MONTHS[+p[1] - 1] + " " + p[0]; }
function shortDate(d) { var p = d.split("-"); return +p[2] + " " + MONTHS[+p[1] - 1]; }

/* ---------- the form ---------- */
var D, o, plan;
var YEARS = [["5", "5th year (first year of the course)"], ["6", "6th year (second year)"], ["56", "Both years (the whole course)"]];
var LEVELS = [["H", "Higher Level"], ["O", "Ordinary Level"], ["M", "Mixed class"]];
var PIPWHEN = [["aut", "Before Christmas"], ["jan", "After Christmas"], ["feb", "After February mid-term"]];
function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function plural(n, w) { return n + " " + (n === 1 ? w : /class$/.test(w) ? w + "es" : w + "s"); }
function chips(id, name, list) { $(id).innerHTML = list.map(function (x) { return '<label><input type="radio" name="' + name + '" value="' + x[0] + '"><span>' + x[1] + "</span></label>"; }).join(""); }
function pick(name) { var r = [].slice.call(document.getElementsByName(name)).filter(function (i) { return i.checked; })[0]; return r ? r.value : null; }
function setPick(name, v) { [].slice.call(document.getElementsByName(name)).forEach(function (i) { i.checked = i.value === String(v); }); }
function lessonsFor(c, lvl) { return c.L.filter(function (l) { return lvl !== "O" || !l.hl; }); }
function half() { // the chapter where half the course's lessons are done: the default end of 5th year
  var tot = 0, run = 0, i; D.chapters.forEach(function (c) { tot += c.L.length; });
  for (i = 0; i < D.chapters.length; i++) { run += D.chapters[i].L.length; if (run >= tot / 2) return D.chapters[i].n; }
  return 16;
}
function defaults(yr) {
  var h = half();
  if (yr === "5") return { weeks: 32, from: 1, to: h, rev: 1, pip: 0 };
  if (yr === "6") return { weeks: 28, from: h + 1, to: 31, rev: 4, pip: 6 };
  return { weeks: 60, from: 1, to: 31, rev: 4, pip: 6 };
}
function readLink() {
  var q = new URLSearchParams(location.search), n = function (k, lo, hi, d) { var v = parseInt(q.get(k), 10); return v >= lo && v <= hi ? v : d; };
  var yr = ["5", "6", "56"].indexOf(q.get("yr")) >= 0 ? q.get("yr") : "5", df = defaults(yr), okDate = function (s) { return /^20\d\d-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s || "") && !isNaN(Date.parse(s)); };
  return { yr: yr, weeks: n("weeks", 4, 70, df.weeks), classes: n("classes", 1, 8, 4), mins: n("mins", 30, 90, 40), lvl: ["H", "O", "M"].indexOf(q.get("lvl")) >= 0 ? q.get("lvl") : "H",
    from: n("from", 1, 31, df.from), to: n("to", 1, 31, df.to), rev: n("rev", 0, 10, df.rev), pip: n("pip", 0, 12, df.pip), pipw: ["aut", "jan", "feb"].indexOf(q.get("pipw")) >= 0 ? q.get("pipw") : "jan",
    tests: q.get("tests") === "0" ? 0 : 1, mock: okDate(q.get("mock")) ? q.get("mock") : "", start: okDate(q.get("start")) ? q.get("start") : defaultStart(today()), linked: q.has("weeks") };
}
function writeLink() {
  var q = "?yr=" + o.yr + "&weeks=" + o.weeks + "&classes=" + o.classes + "&mins=" + o.mins + "&lvl=" + o.lvl + "&from=" + o.from + "&to=" + o.to + "&rev=" + o.rev + "&pip=" + o.pip +
    (o.pip ? "&pipw=" + o.pipw : "") + (o.tests ? "" : "&tests=0") + (o.mock ? "&mock=" + o.mock : "") + "&start=" + o.start;
  history.replaceState(null, "", location.pathname + q);
}
function fill() {
  setPick("yr", o.yr); setPick("lvl", o.lvl); setPick("pipw", o.pipw); setPick("tests", o.tests);
  $("weeks").value = o.weeks; $("classes").value = o.classes; $("mins").value = o.mins; $("from").value = o.from; $("to").value = o.to;
  $("rev").value = o.rev; $("pip").value = o.pip; $("mock").value = o.mock; $("start").value = o.start; showPipWhen();
}
function showPipWhen() { $("pipw-q").hidden = !(+$("pip").value > 0); }
function read() {
  var err = 0, num = function (id, lo, hi) { var el = $(id), v = Number(el.value), bad = !(v >= lo && v <= hi && Math.floor(v) === v); el.setAttribute("aria-invalid", bad); $(id + "-e").textContent = bad ? "Enter a whole number from " + lo + " to " + hi + "." : ""; err += bad; return v; };
  var r = { yr: pick("yr") || "5", lvl: pick("lvl") || "H", pipw: pick("pipw") || "jan", tests: +(pick("tests") || 1), weeks: num("weeks", 4, 70), classes: num("classes", 1, 8), mins: num("mins", 30, 90),
    from: +$("from").value, to: +$("to").value, rev: num("rev", 0, 10), pip: num("pip", 0, 12), mock: $("mock").value || "", start: $("start").value || defaultStart(today()) };
  $("to-e").textContent = ""; if (r.to < r.from) { $("to-e").textContent = "The last chapter must come after the first."; err++; }
  if (!err && r.rev + r.pip + (r.mock ? 1 : 0) > r.weeks - 4) { $("rev-e").textContent = "That leaves fewer than 4 teaching weeks. Set aside fewer weeks, or add more weeks."; err++; } else if (!err) $("rev-e").textContent = "";
  return err ? null : r;
}

/* ---------- making the plan ---------- */
function make(o) {
  var cal = calendar(o.start, o.weeks), i, n;
  cal.forEach(function (w) { w.kind = "teach"; });
  if (o.mock) { var mw = monday(o.mock); cal.forEach(function (w) { if (w.date === mw) w.kind = "mock"; }); }
  for (i = cal.length - 1, n = 0; i >= 0 && n < o.rev; i--) if (cal[i].kind === "teach") { cal[i].kind = "rev"; n++; }
  if (o.pip) { // a block of weeks for the investigation, from the first teaching week after the chosen point
    var y = +cal[0].date.slice(0, 4) + (+cal[0].date.slice(5, 7) >= 8 ? 0 : -1), last6 = o.yr === "56";
    if (last6) y++; // in a two-year plan the investigation is in 6th year
    var mark = o.pipw === "jan" ? (y + 1) + "-01-01" : o.pipw === "feb" ? (y + 1) + "-02-24" : null, idx = -1;
    if (mark) { for (i = 0; i < cal.length; i++) if (cal[i].date >= mark && cal[i].kind === "teach") { idx = i; break; } }
    else { // before Christmas: the block ends with the last teaching week before Christmas
      var xmas = y + "-12-15", endI = -1; for (i = 0; i < cal.length; i++) if (cal[i].date <= xmas && cal[i].kind === "teach") endI = i;
      var cnt = 0; for (i = endI; i >= 0 && cnt < o.pip; i--) if (cal[i].kind === "teach") { idx = i; cnt++; }
    }
    if (idx < 0) idx = Math.max(0, cal.length - o.rev - o.pip);
    for (i = idx, n = 0; i < cal.length && n < o.pip; i++) if (cal[i].kind === "teach") { cal[i].kind = "pip"; n++; }
  }
  var slots = []; cal.forEach(function (w) { if (w.kind === "teach") for (var c = 0; c < o.classes; c++) slots.push(w); });
  var chs = D.chapters.filter(function (c) { return c.n >= o.from && c.n <= o.to; });
  var avail = slots.length, mins = o.mins;
  function need(f) { return chs.map(function (c) { var L = lessonsFor(c, o.lvl); return Math.max(1, Math.ceil(L.length * 60 * f / mins - 1e-9)) + (o.tests ? 1 : 0); }); }
  var f = 1, base = need(1), sum = function (a) { return a.reduce(function (x, y) { return x + y; }, 0); };
  while (sum(base) > avail && f > 0.3) { f -= 0.02; base = need(f); }
  var spare = Math.max(0, avail - sum(base)), extra = chs.map(function () { return 0; });
  if (spare) { // spare classes go to the chapters with most lessons, as practice and catch-up
    var tot = sum(chs.map(function (c) { return lessonsFor(c, o.lvl).length; })), give = chs.map(function (c) { return spare * lessonsFor(c, o.lvl).length / tot; });
    extra = give.map(Math.floor); var left = spare - sum(extra), order = give.map(function (g, i) { return [g - Math.floor(g), i]; }).sort(function (a, b) { return b[0] - a[0]; });
    for (i = 0; i < left; i++) extra[order[i % order.length][1]]++;
  }
  // lay each chapter's items across its classes
  var at2 = 0, items = [];
  chs.forEach(function (c, k) {
    var L = lessonsFor(c, o.lvl), teachC = base[k] - (o.tests ? 1 : 0), per = teachC / L.length;
    L.forEach(function (l, j) { items.push({ kind: "lesson", c: c, l: l, j: c.L.indexOf(l) + 1, a: at2 + j * per, b: at2 + (j + 1) * per }); });
    at2 += teachC;
    if (extra[k]) { items.push({ kind: "practice", c: c, a: at2, b: at2 + extra[k] }); at2 += extra[k]; }
    if (o.tests) { items.push({ kind: "test", c: c, a: at2, b: at2 + 1 }); at2 += 1; }
  });
  var cut = sum(base) > avail; // even at the tightest pace it doesn't fit
  // which weeks each item touches
  var wk = {}; cal.forEach(function (w) { wk[w.n] = []; });
  var first = {}; slots.forEach(function (w, s) { if (first[w.n] === undefined) first[w.n] = s; });
  items.forEach(function (it) {
    var s0 = Math.floor(it.a + 1e-9), s1 = Math.ceil(it.b - 1e-9) - 1;
    if (s0 >= slots.length) { it.over = true; return; }
    s1 = Math.min(s1, slots.length - 1); it.w0 = slots[s0]; it.w1 = slots[s1];
    var seen = {};
    for (var s = s0; s <= s1; s++) { var w = slots[s]; if (!seen[w.n]) { seen[w.n] = 1; wk[w.n].push({ it: it, cont: w !== it.w0, more: w !== it.w1 }); } }
  });
  return { cal: cal, slots: slots, items: items, wk: wk, f: f, spare: spare, chs: chs, cut: cut, over: items.filter(function (i) { return i.over; }) };
}

/* ---------- showing it ---------- */
function L(href, text) { return '<a href="../' + esc(href) + '">' + esc(text) + "</a>"; }
function itemHTML(e) {
  var it = e.it, c = it.c, tag = "", note = e.cont ? (e.more ? " (continues)" : " (finish)") : e.more ? " (starts)" : "";
  if (it.kind === "lesson") {
    var l = it.l;
    tag = (l.hl ? '<span class="rm hl">HL only</span>' : "") + l.labs.map(function (x) { return '<span class="rm lab">🧪 ' + esc(x.t.split(":")[0]) + (x.hl ? " (HL)" : "") + "</span>"; }).join("");
    return '<div class="c"><b>Ch ' + c.n + " · Lesson " + it.j + ":</b> " + esc(l.t) + esc(note) + " " + tag +
      '<small>' + L(l.pdf, "Lesson plan (PDF)") + " · " + L(l.docx, "Word") + " · " + L(c.slides, "Slides") + " · " + L(c.page, "Chapter page") + "</small></div>";
  }
  if (it.kind === "practice") return '<div class="c"><b>Ch ' + c.n + " · Practice and catch-up</b>" + esc(note) + '<small>' + L(c.ws, "Worksheet") + " · " + L(c.eq, "Exam questions") + " · " + L(c.page, "Chapter page") + "</small></div>";
  return '<div class="c"><b>Ch ' + c.n + " · Chapter test</b>" + esc(note) + '<small>' + L(c.test, "Chapter test (PDF)") + "</small></div>";
}
function weekHTML(w) {
  var body;
  if (w.kind === "rev") body = '<div class="c"><b>Revision</b><small>' + L(D.course["Complete Course - Revision Checklist"], "Revision checklist") + " · " + L(D.course["Mixed Revision Paper 1"], "Mixed paper 1") + " · " +
    L(D.course["Mixed Revision Paper 2"], "Mixed paper 2") + " · " + L(D.course["Mixed Revision Paper 3"], "Mixed paper 3") + " · " + L(D.course["SEC-Format Practice Paper - Higher Level"], "Practice paper HL") + " · " +
    L(D.course["SEC-Format Practice Paper - Ordinary Level"], "Practice paper OL") + " · " + L(D.course["Examination Technique and Command Words"], "Exam technique") + "</small></div>";
  else if (w.kind === "pip") body = '<div class="c"><b>Physics in Practice investigation</b><small>' + L(D.course["Physics in Practice - Student Guide and Investigative Log"], "Student guide and log") + " · " +
    L(D.course["Physics in Practice - Report Template (SEC formatting)"], "Report template") + " · " + L(D.course["Physics in Practice - Report Checklist and Self-Assessment"], "Checklist") + "</small></div>";
  else if (w.kind === "mock") body = '<div class="c"><b>Mock exams</b><small>No new teaching this week.</small></div>';
  else body = plan.wk[w.n].length ? plan.wk[w.n].map(itemHTML).join("") : '<div class="c"><small>Spare week</small></div>';
  return '<div class="wk k-' + w.kind + '"><div class="d"><b>Week ' + w.n + "</b><small>w/c " + shortDate(w.date) + "</small></div><div>" + body + "</div></div>";
}
function render() {
  plan = make(o);
  var nl = plan.items.filter(function (i) { return i.kind === "lesson"; }).length, p = plan, mins = 60 * p.f, tWeeks = p.cal.filter(function (w) { return w.kind === "teach"; }).length;
  var yrName = YEARS.filter(function (y) { return y[0] === o.yr; })[0][1].replace(/ \(.*\)/, "");
  var s = '<p class="sum">' + esc(yrName) + ", " + (o.lvl === "H" ? "Higher Level" : o.lvl === "O" ? "Ordinary Level" : "mixed class") + ": chapters " + o.from + " to " + o.to + " in " + plural(o.weeks, "week") +
    ", from " + dateText(p.cal[0].date) + " to the week of " + dateText(p.cal[p.cal.length - 1].date) + ". That is " + plural(tWeeks, "teaching week") + " of " + plural(o.classes, "class") + " of " + o.mins + " minutes, for " + plural(nl, "lesson") + ".</p>";
  if (p.over.length || p.cut) s += '<p class="tip warn"><b>Not enough time.</b> Even at a fast pace, the plan runs out of classes' + (p.over.length ? ": the last " + plural(p.over.length, "lesson or test") + " don't fit" : "") + ". Add weeks or classes, set aside fewer weeks, or cover fewer chapters.</p>";
  else if (p.f < 0.995) s += '<p class="tip warn"><b>Tight pace.</b> Each 60-minute lesson plan gets about ' + Math.round(mins) + " minutes of class time, so trim each lesson (the practice blocks in each plan are the easiest place to save time).</p>";
  else s += '<p class="tip"><b>Time to spare.</b> Each lesson gets its full 60 minutes, and ' + plural(p.spare, "spare class") + " are spread across the chapters as practice and catch-up.</p>";
  if (o.yr !== "5" && o.pip) s += '<p class="tip">The Physics in Practice weeks are a placeholder. Check the SEC brief for your year for the dates the investigation must be done by, and move the weeks if you need to.</p>';
  $("summary").innerHTML = s;
  $("chaps").innerHTML = '<table class="ct"><thead><tr><th scope="col">Chapter</th><th scope="col">Lessons</th><th scope="col">Weeks</th></tr></thead><tbody>' + p.chs.map(function (c) {
    var its = p.items.filter(function (i) { return i.c === c && !i.over; }), a = its[0], b = its[its.length - 1];
    return "<tr><td>" + L(c.page, c.n + ". " + c.t) + "</td><td>" + lessonsFor(c, o.lvl).length + "</td><td>" + (a ? "Week " + a.w0.n + (b.w1.n !== a.w0.n ? " to " + b.w1.n : "") + ' <small>(' + shortDate(a.w0.date) + (b.w1.n !== a.w0.n ? " to " + shortDate(b.w1.date) : "") + ")</small>" : "Doesn't fit") + "</td></tr>";
  }).join("") + "</tbody></table>";
  $("weekly").innerHTML = p.cal.map(weekHTML).join("");
  $("out").hidden = false; writeLink();
}
function csv() {
  var rows = [["Week", "Week starting", "Type", "Chapter", "What", "Lesson plan", "Notes"]], kinds = { rev: "Revision", pip: "Physics in Practice", mock: "Mock exams" };
  plan.cal.forEach(function (w) {
    if (w.kind !== "teach") { rows.push([w.n, w.date, kinds[w.kind], "", kinds[w.kind], "", ""]); return; }
    plan.wk[w.n].forEach(function (e) {
      var it = e.it, what = it.kind === "lesson" ? "Lesson " + it.j + ": " + it.l.t : it.kind === "practice" ? "Practice and catch-up" : "Chapter test";
      rows.push([w.n, w.date, it.kind === "lesson" ? "Lesson" : it.kind === "practice" ? "Practice" : "Test", it.c.n + ". " + it.c.t, what, it.kind === "lesson" ? new URL("../" + it.l.pdf, location.href).href : "",
        (e.cont ? (e.more ? "continues" : "finish") : e.more ? "starts" : "") + (it.kind === "lesson" && it.l.hl ? " HL only" : "") + (it.kind === "lesson" && it.l.labs.length ? " Lab: " + it.l.labs.map(function (x) { return x.t; }).join("; ") : "")]);
    });
  });
  var text = "\ufeff" + rows.map(function (r) { return r.map(function (v) { v = String(v).trim(); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }).join(","); }).join("\r\n");
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/csv" })); a.download = "physics-year-plan.csv"; document.body.appendChild(a); a.click(); a.remove();
}
function said(t) { $("said").textContent = t; setTimeout(function () { $("said").textContent = ""; }, 4000); }

chips("yr-c", "yr", YEARS); chips("lvl-c", "lvl", LEVELS); chips("pipw-c", "pipw", PIPWHEN); chips("tests-c", "tests", [["1", "Yes"], ["0", "No"]]);
fetch("data.json").then(function (r) { return r.json(); }).then(function (d) {
  D = d;
  var opts = D.chapters.map(function (c) { return '<option value="' + c.n + '">' + c.n + ". " + esc(c.t) + "</option>"; }).join("");
  $("from").innerHTML = opts; $("to").innerHTML = opts;
  o = readLink(); fill(); if (o.linked) render();
  [].slice.call(document.getElementsByName("yr")).forEach(function (r) { r.addEventListener("change", function () { // a new year group gives its usual weeks and chapters
    var df = defaults(r.value); $("weeks").value = df.weeks; $("from").value = df.from; $("to").value = df.to; $("rev").value = df.rev; $("pip").value = df.pip; showPipWhen(); }); });
  $("pip").addEventListener("input", showPipWhen);
  $("ask").addEventListener("submit", function (e) { e.preventDefault(); var r = read(); if (!r) { var b = document.querySelector("[aria-invalid=true]") || $("to"); b.focus(); return; } o = r; render(); $("plan-h").focus(); $("plan").scrollIntoView(); });
  $("print").onclick = function () { window.print(); };
  $("csv").onclick = csv;
  $("copy").onclick = function () { (navigator.clipboard ? navigator.clipboard.writeText(location.href) : Promise.reject()).then(function () { said("Link copied"); }, function () { said("Copy the address from your browser's address bar"); }); };
  $("edit").onclick = function () { $("ask").scrollIntoView(); $("weeks").focus(); };
}).catch(function () { $("summary").innerHTML = '<p class="tip warn">The planner could not load. Please refresh the page.</p>'; $("out").hidden = false; });
})();
