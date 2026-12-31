/* Biology year planner page: the form, the plan and the practicals list. The planning itself is in planner.js.
   No plan leaves the page: it is kept in the address, so it can be saved or shared. */
(function () {
"use strict";
var T = window.BioPlanner, $ = function (id) { return document.getElementById(id); };
var TERMS = ["Term 1, to Christmas", "Term 2, to Easter", "Term 3, after Easter"], MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
var USE = { worksheet: ["Practice: worksheet", "Worksheet", "Worksheet"], cards: ["Practice: key words and flashcards", "Flashcards", "Flashcards"], exam: ["Practice: exam questions", "Exam questions", "Exam-Questions"], mcq: ["Practice: multiple choice", "Multiple choice", "MCQ"] };
var REV = { worksheet: "Key words and worksheets", cards: "Flashcards and quizzes", exam: "Exam questions", mcq: "Multiple choice and diagrams" };
var KIND = { teach: "New material", lab: "Practical", practice: "Practice", review: "Review", aac: "AAC", test: "Test", revise: "Revision", final: "Revision" };
var planner, data, cfg, o, TICK = "lcb_planner_ticks";

function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
function plural(n, w) { return n + " " + (n === 1 ? w : w === "class" ? "classes" : w + "s"); }
function pad(n) { return (n < 10 ? "0" : "") + n; }
function chips(id, list) { $(id).innerHTML = list.map(function (x) { return '<label><input type="radio" name="' + id + '" value="' + x[0] + '"><span>' + x[1] + "</span></label>"; }).join(""); }
function all(name) { return [].slice.call(document.getElementsByName(name)); }
function set(name, v) { all(name).forEach(function (i) { i.checked = i.value === String(v); }); }
function got(name) { return all(name).filter(function (i) { return i.checked; }).map(function (i) { return i.value; }); }
function dateText(d) { var p = d.split("-"); return +p[2] + " " + MONTHS[+p[1] - 1]; }
function ticks() { try { return JSON.parse(localStorage.getItem(TICK)) || {}; } catch (e) { return {}; } }
function saveTicks(t) { try { localStorage.setItem(TICK, JSON.stringify(t)); } catch (e) { /* private browsing */ } }
function hours(m) { var h = Math.round(m / 60); return h < 1 ? "under 1 hour" : "about " + plural(h, "hour"); }
function today() { var d = new Date(); return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()); }
function same(a, b) { return a.join() === b.join(); }
function ranges(a) { // 1, 2, 3, 7 becomes "1 to 3, 7"
  var s = a.slice().sort(function (x, y) { return x - y; }).filter(function (x, i, b) { return x !== b[i - 1]; }), out = [];
  for (var i = 0; i < s.length; i++) { var j = i; while (s[j + 1] === s[j] + 1) j++; if (j - i > 1) { out.push(s[i] + " to " + s[j]); i = j; } else out.push(s[i]); }
  return out.length > 1 ? out.slice(0, -1).join(", ") + " and " + out[out.length - 1] : String(out[0]);
}
function chName(a) { return (a.length === 1 ? "Chapter " : "Chapters ") + ranges(a); }

chips("year", [[5, "5th year"], [6, "6th year"]]);
chips("classes", [1, 2, 3, 4, 5, 6].map(function (n) { return [n, n]; }));
chips("doubles", [[0, "None"], [1, 1], [2, 2], [3, 3]]);
chips("minutes", [35, 40, 45, 50, 55, 60].map(function (n) { return [n, n + " min"]; }));
chips("level", [["H", "Higher or mixed"], ["O", "Ordinary"]]);
chips("aac", [[1, "Yes"], [0, "No"]]);

function readLink() {
  var q = new URLSearchParams(location.search), n = function (k, lo, hi, d) { var v = parseInt(q.get(k), 10); return v >= lo && v <= hi ? v : d; };
  var nums = function (k) { return (q.get(k) || "").split(".").map(Number).filter(function (x, i, a) { return planner.chapter(x) && a.indexOf(x) === i; }); };
  var s = q.get("start"), year = n("year", 5, 6, 5), start = /^20\d\d-(0[1-9]|1[0-2])-([0-2]\d|3[01])$/.test(s || "") && !isNaN(Date.parse(s)) ? s : T.defaultStart(today()), ch = nums("ch"), classes = n("classes", 1, 6, 4);
  return { year: year, start: start, weeks: n("weeks", 1, 40, Math.max(1, Math.min(40, T.weeksLeft(start)))), classes: classes, doubles: Math.min(classes, n("doubles", 0, 3, 1)), minutes: n("mins", 30, 60, 40),
    level: q.get("level") === "O" ? "O" : "H", aac: n("aac", 0, 1, 1), chapters: ch.length ? ch : data.order[year].slice(), more: nums("more"), less: nums("less"), linked: q.has("weeks") };
}
function writeLink() {
  history.replaceState(null, "", location.pathname + "?year=" + o.year + "&weeks=" + o.weeks + "&classes=" + o.classes + "&doubles=" + o.doubles + "&mins=" + o.minutes + "&level=" + o.level + "&aac=" + o.aac + "&start=" + o.start +
    (same(o.chapters, data.order[o.year]) ? "" : "&ch=" + o.chapters.join(".")) + (o.more.length ? "&more=" + o.more.join(".") : "") + (o.less.length ? "&less=" + o.less.join(".") : ""));
}
function tickList(on) {
  $("chs").innerHTML = [5, 6].map(function (y) {
    return "<b>Usual " + y + 'th year chapters</b><div class="ck">' + data.order[y].map(function (n) { return '<label><input type="checkbox" name="ch" value="' + n + '"' + (on.indexOf(n) >= 0 ? " checked" : "") + "><span>" + n + ". " + esc(planner.chapter(n).t) + "</span></label>"; }).join("") + "</div>";
  }).join("");
  count();
}
function count() { var n = got("ch").length; $("chs-n").textContent = n + " chosen"; }
function hint() {
  var s = $("start").value; if (!s) return;
  var n = T.weeksLeft(s); $("weeks-h").textContent = "Teaching weeks only." + (s < "2029-05-28" ? " There " + (n === 1 ? "is 1" : "are " + n) + " from this date to the end of May." : "");
}
function setStart(s) { $("start").value = s; $("weeks").value = Math.max(1, Math.min(40, T.weeksLeft(s))); $("weeks-e").textContent = ""; $("weeks").removeAttribute("aria-invalid"); hint(); }
function limitDoubles() { var c = +got("classes")[0]; all("doubles").forEach(function (i) { i.disabled = +i.value > c; i.parentNode.style.opacity = i.disabled ? 0.4 : 1; }); if (+got("doubles")[0] > c) set("doubles", c); }
function fill() {
  $("weeks").value = o.weeks; $("start").value = o.start;
  o.minutes = [35, 40, 45, 50, 55, 60].sort(function (a, b) { return Math.abs(a - o.minutes) - Math.abs(b - o.minutes); })[0];
  ["year", "classes", "doubles", "minutes", "level", "aac"].forEach(function (k) { set(k, o[k]); });
  tickList(o.chapters); hint(); limitDoubles();
}

/* links and words for one class */
function link(href, text) { return { h: href, t: text }; }
function pdf(n, f, t) { return link("../f/" + pad(n) + "-" + f + ".pdf", t); }
function cell(it) {
  var c = it.ch && planner.chapter(it.ch), out = { sub: "", links: [], tag: "" };
  if (it.kind === "teach") {
    out.title = c.t; out.href = "../#ch" + pad(it.ch); out.sub = "Chapter " + it.ch + ": " + it.secs.map(function (s) { return s.t + (s.hl ? " (HL)" : ""); }).join("; ");
    if (it.maybe) out.sub += ". Practical if you have time: " + it.maybe.map(function (l) { return l.t; }).join("; ");
    out.links = [link("../#slides-" + pad(it.ch), "Slides"), pdf(it.ch, "Notes", "Notes")].concat((it.maybe || []).map(function (l) { return link("../#lab-" + l.n, "Practical"); }));
    if (it.last) out.links.push(link("../#quiz-" + pad(it.ch), "Quiz"));
  } else if (it.kind === "practice") { out.title = c.t; out.href = "../#ch" + pad(it.ch); out.sub = "Chapter " + it.ch + ". " + USE[it.use][0]; out.links = [pdf(it.ch, USE[it.use][2], USE[it.use][1])]; }
  else if (it.kind === "lab") {
    var l = it.labs[0]; out.title = l.t; out.href = "../#lab-" + l.n; out.tag = "Practical"; out.cls = "lab";
    out.sub = "Chapter " + it.ch + "." + (it.part === 1 ? " Part 1: plan it, assess the risks and set up" : it.part === 2 ? " Part 2: carry it out and record the results" : " Carry it out and record the results") + (l.w && it.part !== 1 ? ". " + l.w : "");
    out.links = [link("../f/Practical-" + pad(l.n) + ".pdf", "Practical sheet")];
  } else if (it.kind === "review") { out.title = "Review " + c.t; out.href = "../#ch" + pad(it.ch); out.sub = "Chapter " + it.ch + ": correct the worksheet, take the quiz and try exam questions"; out.links = [pdf(it.ch, "Worksheet", "Worksheet"), link("../#quiz-" + pad(it.ch), "Quiz"), pdf(it.ch, "Exam-Questions", "Exam questions")]; }
  else if (it.kind === "aac") { out.title = "Biology in Practice Investigation"; out.href = "../#aac"; out.sub = it.names.join("; "); out.tag = "AAC"; out.cls = "aac"; out.links = [link("../#aac", "AAC section")]; }
  else if (it.kind === "test") {
    out.title = it.year ? "End-of-plan test" : "Term test and catch-up"; out.tag = "Test"; out.cls = "rev";
    out.sub = it.chs && it.chs.length ? chName(it.chs) + ". The multiple choice tests come with marking schemes" : "Finish anything left over";
    if (it.chs && it.chs.length && it.chs.length < 5) out.links = it.chs.map(function (n) { return pdf(n, "MCQ", "Ch " + n + " test"); });
  } else if (it.kind === "revise") {
    out.title = "Revise " + chName(it.chs).replace("C", "c"); out.tag = "Revision"; out.cls = "rev"; out.sub = REV[it.use];
    if (it.chs.length < 5) { out.sub = it.chs.map(function (n) { return planner.chapter(n).t; }).join("; ") + ". " + out.sub; out.links = it.chs.map(function (n) { return link("../#ch" + pad(n), "Ch " + n); }); }
  } else { out.title = "Exam practice"; out.tag = "Revision"; out.cls = "rev"; out.sub = "Timing, choosing questions and answering well"; out.links = [link("../f/Course-Exam-Guide.pdf", "Exam guide")]; }
  return out;
}

function show(focus) {
  cfg = planner.build(o); cfg.termOf = {};
  cfg.cal.forEach(function (w) {
    if (cfg.termOf[w.term] === undefined) cfg.termOf[w.term] = w.month >= 8 ? 0 : cfg.cal[0].term === w.term ? (w.date > { "2027": "2027-03-20", "2028": "2028-04-08", "2029": "2029-03-24" }[w.date.slice(0, 4)] ? 2 : 1) : (cfg.termOf[w.term - 1] + 1) % 3;
  });
  writeLink(); summary(); blocks(); weekly(); kit(); $("out").hidden = false;
  if (focus) { $("plan-h").focus({ preventScroll: true }); $("plan").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }
}
function tip(t) { return '<p class="tip">' + t + "</p>"; }
function summary() {
  var w = cfg.cal, e = w[w.length - 1], labs = 0, h; cfg.list.forEach(function (n) { labs += planner.labs(n).length; });
  h = '<p class="sum"><b>' + o.year + "th year, " + (o.level === "O" ? "Ordinary Level" : "Higher Level or mixed") + ": " + plural(o.weeks, "week") + ", " + plural(o.classes, "class") + " a week" + (o.doubles ? " (" + plural(o.doubles, "double") + ")" : "") + ", " + o.minutes + "-minute singles.</b> That's " + hours(cfg.minutes) + " of class time for " + plural(cfg.list.length, "chapter") +
    (labs ? " and " + plural(labs, "practical") : "") + (cfg.aac ? ", with " + hours(cfg.aac) + " for the AAC" : "") + (cfg.revision ? " and " + hours(cfg.revision) + " for revision" : "") + ". It starts in the week of " + dateText(w[0].date) + " " + w[0].date.slice(0, 4) + " and ends in the week of " + dateText(e.date) + " " + e.date.slice(0, 4) + ".</p>";
  if (cfg.dropped.length) h += tip("<b>There isn't enough time for everything.</b> These don't fit: " + cfg.dropped.map(function (n) { return n + ". " + esc(planner.chapter(n).t); }).join("; ") + ". Add weeks or classes, give some chapters less time, or untick chapters you've already taught.");
  else if (cfg.pace < 0.85) h += tip("<b>This is a tight plan.</b> It has about " + Math.round(cfg.pace * 100) + "% of the time we'd suggest for these chapters. Set the worksheets and quizzes for homework, or untick chapters you've already taught.");
  else if (cfg.revision > cfg.minutes * (o.year === 6 ? 0.3 : 0.2)) h += tip("You have time to spare, so the end of the plan is for revision. You could add chapters from the other year.");
  if (o.weeks >= 26 && cfg.minutes < 5370) h += tip("<b>This plan has fewer hours than the course is designed for.</b> The specification expects at least 180 hours over two years, which is about 90 hours a year. This plan has " + hours(cfg.minutes) + ".");
  if (o.aac && !cfg.aac) h += tip(o.year === 5 ? "The 5th year AAC work usually happens from February to May. This plan has no room for it then, so none is shown." : "The 6th year AAC work usually happens before the end of January. This plan has no room for it then, so none is shown.");
  else if (cfg.aac) h += tip(o.year === 5 ? "The AAC work runs from February. The SEC sets a new brief for each exam year, so check its dates on examinations.ie." : "The AAC work finishes by the end of January, to leave time before the SEC date. " + (e.date < "2027-08-01" ? "For the 2027 exam, reports are due by 26 February 2027." : "Check the date in the brief for your exam year on examinations.ie."));
  if (o.year === 6 && o.weeks >= 20) h += tip("Mock exams aren't in the plan. If yours take up class time, enter a week or two less.");
  if (w.some(function (x) { return x.summer; })) h += tip("<b>This plan runs past the end of May.</b> Use fewer weeks, or an earlier start.");
  if (!cfg.named) h += tip("We don't have the school holiday dates for all of these weeks, so check the dates yourself.");
  $("summary").innerHTML = h;
}
function blocks() {
  $("blocks").innerHTML = cfg.list.map(function (n, i) {
    var s = cfg.slots.filter(function (x) { return x.item.ch === n; }), a = s[0].week.n, b = s[s.length - 1].week.n, c = planner.chapter(n), labs = planner.labs(n), v = o.more.indexOf(n) >= 0 ? "more" : o.less.indexOf(n) >= 0 ? "less" : "";
    return "<li><b>" + n + '. <a href="../#ch' + pad(n) + '">' + esc(c.t) + "</a></b><small>" + (a === b ? "Week " + a : "Weeks " + a + " to " + b) + " · " + plural(s.length, "class") + (labs.length ? " · " + plural(labs.length, "practical") : "") + '</small><div class="pace noprint"><select class="pick" data-n="' + n + '" aria-label="Time for ' + esc(c.t) + '">' +
      [["", "Usual time"], ["more", "More time"], ["less", "Less time"]].map(function (x) { return '<option value="' + x[0] + '"' + (x[0] === v ? " selected" : "") + ">" + x[1] + "</option>"; }).join("") + '</select><button class="mv" type="button" data-n="' + n + '" data-d="-1" aria-label="Teach ' + esc(c.t) + ' earlier"' + (i ? "" : " disabled") + '>↑</button><button class="mv" type="button" data-n="' + n + '" data-d="1" aria-label="Teach ' + esc(c.t) + ' later"' + (i < cfg.list.length - 1 ? "" : " disabled") + ">↓</button></div></li>";
  }).join("");
}
function termName(w) { return TERMS[cfg.termOf[w.term]]; }
function weekly() {
  var h = "", term = null;
  cfg.cal.forEach(function (w) {
    if (cfg.named && cfg.cal[0].term !== cfg.cal[cfg.cal.length - 1].term && term !== w.term) { term = w.term; h += '<h3 class="term">' + termName(w) + "</h3>"; }
    h += '<div class="wk"><div class="d"><b>Week ' + w.n + "</b><small>" + dateText(w.date) + '</small></div><div class="cs">' + cfg.slots.filter(function (s) { return s.week === w; }).map(function (s) {
      var x = cell(s.item);
      return '<div class="c">' + (o.classes > 1 || s.dbl ? "<small>Class " + s.c + (s.dbl ? ' <span class="rm dbl">Double</span>' : "") + "</small>" : "") + (x.href ? '<a href="' + x.href + '">' + esc(x.title) + "</a>" : "<b>" + esc(x.title) + "</b>") + "<small>" + esc(x.sub) + "</small>" + (x.tag ? '<span class="rm ' + x.cls + '">' + x.tag + "</span>" : "") +
        (x.links.length ? '<span class="go noprint">' + x.links.map(function (l) { return '<a href="' + l.h + '">' + l.t + "</a>"; }).join(" · ") + "</span>" : "") + "</div>";
    }).join("") + "</div></div>";
  });
  $("weekly").innerHTML = h;
}
function labWeeks() { // each practical once, with the week it is carried out
  var seen = {}, out = [];
  cfg.slots.forEach(function (s) { (s.item.labs || []).concat(s.item.maybe || []).forEach(function (l) { if (!seen[l.n]) { seen[l.n] = 1; out.push({ l: l, w: s.week, maybe: (s.item.maybe || []).indexOf(l) >= 0 }); } }); });
  return out;
}
function kit() {
  var done = ticks(), rows = labWeeks();
  $("shop").hidden = !rows.length;
  $("shop-t").textContent = "In the order you'll need them. Tick things off as you find them.";
  $("list").innerHTML = '<div class="shop">' + rows.map(function (r) {
    return '<section><h4>Week ' + r.w.n + " (" + dateText(r.w.date) + '): <a href="../#lab-' + r.l.n + '">' + esc(r.l.t) + "</a></h4>" + (r.maybe || r.l.w ? '<small style="margin:0 0 4px">' + (r.maybe ? "If you have time. " : "") + (r.l.w ? r.l.w + "." : "") + "</small>" : "") + "<ul>" + r.l.kit.map(function (k, i) {
      var id = r.l.n + "." + i; return '<li><label style="grid-template-columns:22px minmax(0,1fr)"><input type="checkbox" data-t="' + id + '"' + (done[id] ? " checked" : "") + "><span>" + esc(k) + "</span></label></li>";
    }).join("") + "</ul></section>";
  }).join("") + "</div>";
}
function download(name, rows) {
  var text = "\ufeff" + rows.map(function (r) { return r.map(function (c) { return '"' + String(c).replace(/"/g, '""') + '"'; }).join(","); }).join("\r\n");
  var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" })); a.download = name;
  document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
}
function say(t) { $("said").textContent = t; setTimeout(function () { $("said").textContent = ""; }, 4000); }
function without(a, n) { return a.filter(function (x) { return x !== n; }); }

function wire() {
  $("start").addEventListener("change", hint);
  $("s-now").addEventListener("click", function () { setStart(T.nextWeek(today())); });
  $("s-year").addEventListener("click", function () { setStart(T.nextYear(today())); });
  all("year").forEach(function (i) { i.addEventListener("change", function () { tickList(data.order[i.value]); }); });
  all("classes").forEach(function (i) { i.addEventListener("change", limitDoubles); });
  $("chs").addEventListener("change", count);
  $("ask").addEventListener("submit", function (e) {
    e.preventDefault();
    var w = Number($("weeks").value), good = w >= 1 && w <= 40 && w === Math.floor(w), ch = got("ch").map(Number), year = +got("year")[0];
    $("weeks-e").textContent = good ? "" : "Enter a whole number of weeks from 1 to 40."; $("weeks").setAttribute("aria-invalid", !good);
    $("ask-e").textContent = ch.length ? "" : "Tick at least one chapter to teach.";
    if (!good) { $("weeks").focus(); return; }
    if (!ch.length) { document.querySelector("details.chs").open = true; return; }
    // keep an order the teacher has already changed, if it's the same set of chapters
    var kept = o.year === year && same(o.chapters.slice().sort(), ch.slice().sort());
    o = { year: year, start: $("start").value || T.defaultStart(today()), weeks: w, classes: +got("classes")[0], doubles: +got("doubles")[0], minutes: +got("minutes")[0], level: got("level")[0], aac: +got("aac")[0], chapters: kept ? o.chapters : ch,
      more: o.more.filter(function (n) { return ch.indexOf(n) >= 0; }), less: o.less.filter(function (n) { return ch.indexOf(n) >= 0; }) };
    $("start").value = o.start; show(true);
  });
  $("print").addEventListener("click", function () { window.print(); });
  $("copy").addEventListener("click", function () {
    var done = function () { say("Link copied."); }, no = function () { say("Copy the address at the top of your browser."); };
    if (navigator.clipboard) navigator.clipboard.writeText(location.href).then(done, no); else no();
  });
  $("csv").addEventListener("click", function () {
    var rows = [["Week", "Week starting", "Class", "Minutes", "Type", "Chapter", "Title", "What to do", "Link"]];
    cfg.slots.forEach(function (s) { var x = cell(s.item); rows.push([s.week.n, s.week.date, s.c, s.mins, KIND[s.item.kind], s.item.ch || "", x.title, x.sub, x.href ? new URL(x.href, location.href).href : ""]); });
    download("biology-year-plan.csv", rows);
  });
  $("csv2").addEventListener("click", function () {
    var rows = [["Week", "Week starting", "Practical", "Item"]];
    labWeeks().forEach(function (r) { r.l.kit.forEach(function (k) { rows.push([r.w.n, r.w.date, r.l.t, k]); }); });
    download("biology-practicals-list.csv", rows);
  });
  $("clear").addEventListener("click", function () { saveTicks({}); kit(); });
  $("list").addEventListener("change", function (e) { var k = e.target.getAttribute("data-t"); if (!k) return; var t = ticks(); if (e.target.checked) t[k] = 1; else delete t[k]; saveTicks(t); });
  $("blocks").addEventListener("change", function (e) {
    var n = +e.target.getAttribute("data-n"), v = e.target.value; o.more = without(o.more, n); o.less = without(o.less, n); if (v) o[v].push(n);
    show(); say("Changed. The rest of the plan has moved to fit."); var s = document.querySelector('.pick[data-n="' + n + '"]'); if (s) s.focus();
  });
  $("blocks").addEventListener("click", function (e) {
    var b = e.target.closest(".mv"); if (!b) return;
    var n = +b.getAttribute("data-n"), d = +b.getAttribute("data-d"), i = o.chapters.indexOf(n), a = o.chapters.slice(); a[i] = a[i + d]; a[i + d] = n; o.chapters = a;
    show(); say("Moved. The rest of the plan has moved to fit.");
    var f = document.querySelector('.mv[data-n="' + n + '"][data-d="' + d + '"]'); if (f && f.disabled) f = document.querySelector('.mv[data-n="' + n + '"][data-d="' + -d + '"]'); if (f) f.focus();
  });
}

fetch("planner-data.json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
  data = d; planner = T.Planner(d); o = readLink(); fill(); wire(); if (o.linked) show();
}).catch(function () { $("ask").innerHTML = '<p class="tip">Sorry, the planner could not load. Please refresh the page.</p>'; });
})();
