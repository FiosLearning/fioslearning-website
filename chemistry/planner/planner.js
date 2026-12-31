/* LC Chemistry year planner: turns a teacher's weeks, year group and class times into a plan for every class.
   No page code here, so it can be tested on its own. The school calendar comes from ty/planner/planner.js, so holiday dates are kept in one place.
   Chapter topics come from ../manifest.json and experiments from ../exps.json. The times below are FIOS suggestions, not official ones. */
(function (root) {
"use strict";
var CAL = typeof module !== "undefined" && module.exports ? require("../../ty/planner/planner.js") : root.TYPlanner;

// suggested hours for each chapter, experiments and test included: 160 hours, plus 20 for the investigation
var HOURS = { 1: 3, 2: 3.5, 3: 4.5, 4: 5, 5: 8, 6: 5, 7: 4.5, 8: 5, 9: 8, 10: 8, 11: 3.5, 12: 12, 13: 3.5, 14: 5.5, 15: 8, 16: 3, 17: 9, 18: 6.5, 19: 7, 20: 6, 21: 8, 22: 8, 23: 7.5, 24: 5, 25: 10, 26: 3 };
// minutes for each experiment, from getting started to clearing up
var LAB = { 1: 40, 2: 60, 3: 40, 4: 60, 5: 40, 6: 40, 7: 40, 8: 60, 9: 60, 10: 60, 11: 60, 12: 60, 13: 80, 14: 60, 15: 60, 16: 40, 17: 40, 18: 60, 19: 40, 20: 60, 21: 60, 22: 40, 23: 40, 24: 40, 25: 60, 26: 60, 27: 80, 28: 60, 29: 120, 30: 80 };
// an experiment too long for one class, done as two: title and minutes
var SPLIT = { 29: [["Making benzoic acid", 80], ["Purifying benzoic acid and finding its melting point", 40]] };
// the four research-based investigations (marked RI) in the specification, each beside the chapter it fits best
var RI = { 20: "Research investigation: an area of the course, through health, sustainability or technology", 22: "Research investigation: electrochemistry in sustainable technology", 23: "Research investigation: one major impact of hydrocarbons on society", 24: "Research investigation: organic compounds in pharmaceuticals" };
// Chemistry in Practice Investigation: stages and hours, from the top of the ranges in the NCCA guidelines
var AAC = [["Respond to the brief", 120], ["Background research", 180], ["Design and plan the experiment", 180], ["Lab session", 120, 1], ["Lab session", 120, 1], ["Lab session", 120, 1], ["Analyse the data and draw conclusions", 120], ["Write the report", 240]];
var GROUPS = [["The atom and the Periodic Table", 1, 4], ["Bonding and trends", 5, 7], ["Moles, gases and equations", 8, 10], ["Acids, redox and titrations", 11, 16], ["Rates, equilibrium and pH", 17, 19], ["Environment and energy", 20, 22], ["Organic chemistry and yields", 23, 26]];
var PAPERS = [["Mixed Revision Paper 1", "Mixed Revision Paper 1"], ["Mixed Revision Paper 2", "Mixed Revision Paper 2"], ["Mixed Revision Paper 3", "Mixed Revision Paper 3"], ["Whole-Course Practice Paper A", "Practice paper A"], ["Whole-Course Practice Paper B", "Practice paper B"]];
var LASTDATE = "2029-06-01", DAY = 864e5, SHORT = 30; // shortest useful piece of a class, in minutes

function range(a, b) { var o = []; for (; a <= b; a++) o.push(a); return o; }
function defaults(year) { return year === "5" ? range(1, 16) : year === "6" ? range(17, 26) : range(1, 26); }
function september(d) { return CAL.monday(d.slice(0, 4) + "-09-01"); }
function schoolYearEnd(start) { return (+start.slice(0, 4) + (+start.slice(5, 7) >= 7 ? 1 : 0)) + "-06-01"; }
function weeksLeft(start) { // open weeks from a start date to the end of May
  var end = schoolYearEnd(start).slice(0, 4) + "-05-28", n = CAL.calendar(start, 48).filter(function (w) { return w.date < end; }).length;
  return Math.max(1, Math.min(40, n));
}
function defaultStart(today) { // from November on, teachers are usually planning the next school year
  var y = +today.slice(0, 4), m = +today.slice(5, 7);
  return m >= 9 && m <= 10 ? CAL.defaultStart(today) : september((m > 10 ? y + 1 : y) + "-09-01");
}
function gap(a, b) { return (Date.parse(b) - Date.parse(a)) / DAY; }

/* o: {year:"5"|"6"|"b", weeks, weeks6, singles, doubles, minutes, start, chapters:[in teaching order], time:{chapter: steps}, tests:{xmas,mock,summer}, revision, aac:"none"|"start"|"finish"|"all"} */
function setUp(o, course) {
  var years = [];
  function year(y, start, weeks) {
    var cal = CAL.calendar(start, weeks);
    cal.forEach(function (w, i) { w.year = y; w.next = cal[i + 1]; w.i = i; });
    years.push({ y: y, cal: cal });
  }
  if (o.year === "b") { year(5, o.start, o.weeks); year(6, september(schoolYearEnd(o.start)), o.weeks6); }
  else year(+o.year, o.start, o.weeks);
  years.forEach(function (Y) {
    var cal = Y.cal, long = cal.length >= 12;
    if (o.tests.xmas) cal.forEach(function (w) { if (w.date.slice(5, 7) === "12" && w.i >= 4 && (!w.next || w.next.date.slice(0, 4) !== w.date.slice(0, 4))) w.off = "Christmas tests"; });
    if (o.tests.mock && Y.y === 6 && long) cal.filter(function (w) { return w.date.slice(5, 7) === "02"; }).slice(0, 2).forEach(function (w) { w.off = "Mock exams"; });
    if (o.tests.summer && Y.y === 5 && long) cal[cal.length - 1].off = "Summer tests";
  });
  var last = years[years.length - 1], n = Math.min(o.revision, Math.max(0, last.cal.length - 4));
  last.cal.slice().reverse().forEach(function (w) { if (n && !w.off) { w.rev = true; n--; } });
  // the classes in one week: doubles are spread out among the singles
  var shape = range(1, o.singles).map(function () { return o.minutes; });
  range(1, o.doubles).forEach(function (d) { shape.splice(Math.min(shape.length, d * 2 - 1), 0, o.minutes * 2); });
  var slots = [], weeks = [];
  years.forEach(function (Y) {
    Y.cal.forEach(function (w) {
      w.abs = weeks.length; weeks.push(w);
      shape.forEach(function (m, c) {
        var beforeBreak = Y.cal.length >= 12 && shape.length > 2 && c === shape.length - 1 && w.next && gap(w.date, w.next.date) > 7;
        slots.push({ week: w, c: c + 1, min: m, dbl: m > o.minutes, use: w.off ? "off" : w.rev ? "rev" : beforeBreak ? "catch" : "teach" });
      });
    });
  });
  return { o: o, course: course, years: years, weeks: weeks, slots: slots, aac: investigation(o, years) };
}

function investigation(o, years) { // pieces of the investigation, each with the first week it should be done in
  var out = [];
  function put(list, Y, from, to) {
    var cal = Y.cal.filter(function (w) { return !w.off && !w.rev; }), pieces = [];
    cal = cal.filter(function (w) { var m = +w.date.slice(5, 7); return Y.y === 5 ? true : m >= 9 || m <= 2 || w.date.slice(5) < "03-20"; });
    if (!cal.length) cal = Y.cal;
    var labs = 0;
    list.forEach(function (s) {
      if (s[2]) { labs++; pieces.push({ t: s[0] + " " + labs + " of 3", min: s[1], lab: 1 }); return; }
      var k = Math.max(1, Math.round(s[1] / Math.max(o.minutes, 40)));
      for (var i = 1; i <= k; i++) pieces.push({ t: s[0] + (k > 1 ? " (" + i + " of " + k + ")" : ""), min: s[1] / k });
    });
    pieces.forEach(function (p, i) { var at = Math.floor((from + (to - from) * i / pieces.length) * cal.length); p.week = cal[Math.min(cal.length - 1, at)]; p.y = Y.y; out.push(p); });
  }
  var a = o.aac, Y5 = years.filter(function (Y) { return Y.y === 5; })[0], Y6 = years.filter(function (Y) { return Y.y === 6; })[0];
  if (a === "none") return out;
  if (Y5 && Y6) { put(AAC.slice(0, 2), Y5, .68, 1); put(AAC.slice(2), Y6, .15, 1); return out; }
  put(a === "start" ? AAC.slice(0, 2) : a === "finish" ? AAC.slice(2) : AAC, Y5 || Y6, Y5 ? .68 : .1, 1);
  return out;
}

function chapterNeeds(o, course) {
  return o.chapters.map(function (n) {
    var labs = [], m = 0;
    course.exps.forEach(function (e) {
      if (e.c !== n) return;
      m += LAB[e.n];
      (SPLIT[e.n] || [[e.title, LAB[e.n]]]).forEach(function (x, i) { var c = {}; Object.keys(e).forEach(function (k) { c[k] = e[k]; }); c.label = x[0]; c.min = x[1]; c.again = i > 0; labs.push(c); });
    });
    return { n: n, labs: labs, theory: (HOURS[n] * 60 - m) * (1 + .2 * (o.time[n] || 0)), minutes: 0 };
  });
}

function run(P, pace) { // one pass through the year at a given pace
  var o = P.o, chs = chapterNeeds(o, P.course), ci = 0, used = 0, queue = [], aac = P.aac.map(function (a) { return { t: a.t, min: a.min, lab: a.lab, week: a.week, y: a.y }; }), half = null, hasDbl = o.doubles > 0;
  P.slots.forEach(function (s) { s.items = []; });
  chs.forEach(function (c) { c.goal = c.theory * pace; c.chunks = []; c.next = 0; });
  function release() {
    var c = chs[ci]; if (!c) return;
    while (c.next < c.labs.length && used / c.goal >= (c.next + .5) / (c.labs.length + .5)) queue.push({ e: c.labs[c.next++], c: c, since: now });
  }
  function close() { var c = chs[ci]; while (c.next < c.labs.length) queue.push({ e: c.labs[c.next++], c: c, since: now }); ci++; used = 0; }
  var now = 0;
  P.slots.forEach(function (s) {
    if (s.use !== "teach") return;
    var left = s.min; now = s.week.abs;
    // the investigation
    if (aac.length && !half && aac[0].week.abs <= now) {
      var late = now - aac[0].week.abs;
      if (!aac[0].lab || !hasDbl || s.dbl || late > 2) {
        var a = aac[0], first = left; a.got = (a.got || 0) + left;
        s.items.push({ k: "aac", a: a, min: first, part: a.got > first ? "continued" : "" });
        if (a.got >= a.min * .75) aac.shift();
        if (s.dbl && aac.length && !a.lab && !aac[0].lab && a.min < left * .75 && aac[0].week.abs <= now + 2) { s.items.push({ k: "aac", a: aac[0], min: left / 2, part: "" }); s.items[0].min = left / 2; aac.shift(); }
        return;
      }
    }
    // the second half of an experiment that was split over two classes
    if (half) { s.items.push({ k: "lab", e: half.e, min: left, part: 2 }); half = null; return; }
    release();
    // experiments that fit this class
    for (var i = 0; i < queue.length && left >= SHORT; i++) {
      var q = queue[i], need = q.e.min;
      if (q.e.again && queue.slice(0, i).some(function (x) { return x.e.n === q.e.n; })) continue; // the first part has to come first
      if (left >= need * .8) { var m = left - need < SHORT ? left : need; s.items.push({ k: "lab", e: q.e, min: m }); left -= m; queue.splice(i--, 1); }
      else if (left === s.min && !s.dbl && (!hasDbl || now - q.since > 2 || ci >= chs.length)) { s.items.push({ k: "lab", e: q.e, min: left, part: 1 }); half = q; queue.splice(i, 1); left = 0; }
    }
    // theory
    while (left >= SHORT && ci < chs.length) {
      var c = chs[ci], want = c.goal - used, take = left - want < SHORT ? left : Math.max(want, SHORT);
      var it = { k: "ch", c: c, min: take }; s.items.push(it); c.chunks.push(it); used += take; left -= take;
      if (c.goal - used < Math.min(15, o.minutes * .4)) close(); else release();
    }
  });
  return { done: ci >= chs.length && !queue.length && !half && !aac.length, chapters: chs, left: { chapters: chs.slice(ci), labs: queue.length + (half ? 1 : 0), aac: aac.length } };
}

function share(topics, chunks, tail) { // which topics each piece of class time covers
  var total = chunks.reduce(function (a, c) { return a + c.min; }, 0), test = tail && total >= 110 ? Math.min(40, total * .2) : 0, span = (total - test) / topics.length, at = 0;
  chunks.forEach(function (c, i) {
    var a = at, b = at + c.min; at = b; c.topics = []; c.more = null; c.test = test > 0 && i === chunks.length - 1; c.first = i === 0; c.i = i; c.of = chunks.length;
    topics.forEach(function (t, j) { var mid = (j + .5) * span; if (mid >= a && mid < b) c.topics.push(t); });
    if (!c.topics.length && !(c.test && c.min <= test + 25)) c.more = topics[Math.min(topics.length - 1, Math.floor((a + b) / 2 / span))];
  });
  var seen = {}; // a topic that starts before its middle is reached should not be called "more"
  chunks.forEach(function (c) { if (c.more && !seen[c.more]) { c.topics = [c.more]; c.more = null; } else if (c.more === null) c.topics = c.topics.map(function (t) { return t; }); c.topics.forEach(function (t) { c.again = !!seen[t] && c.topics.length === 1; seen[t] = 1; }); });
}

function build(o, course) {
  var P = setUp(o, course), pace = 1.3, r;
  for (; pace >= .5; pace -= .01) { r = run(P, pace); if (r.done) break; }
  if (!r.done) { pace = .5; r = run(P, pace); }
  P.pace = pace; P.done = r.done; P.chapters = r.chapters; P.left = r.left;
  r.chapters.forEach(function (c) { c.info = course.chapters[c.n - 1]; if (c.chunks.length) share(c.info.secs.concat(RI[c.n] || []), c.chunks, true); });
  // revision classes, then spare ones
  var covered = o.year === "5" ? o.chapters : range(1, 26);
  var tasks = GROUPS.filter(function (g) { return covered.some(function (n) { return n >= g[1] && n <= g[2]; }); }).map(function (g) {
    return { t: "Revise: " + g[0], from: g[1], to: o.year === "5" ? Math.max.apply(null, covered.filter(function (n) { return n >= g[1] && n <= g[2]; })) : g[2] };
  });
  if (o.year !== "5") { var papers = PAPERS.map(function (p) { return { t: p[1], file: p[0] }; }); tasks.splice(3, 0, papers[0]); tasks.splice(6, 0, papers[1]); tasks = tasks.concat(papers.slice(2)); }
  var rev = P.slots.filter(function (s) { return s.use === "rev"; });
  rev.forEach(function (s, i) {
    var a = Math.floor(i * tasks.length / rev.length), b = Math.max(a + 1, Math.floor((i + 1) * tasks.length / rev.length));
    s.items = [{ k: "rev", tasks: tasks.slice(a, b), more: i > 0 && Math.floor((i - 1) * tasks.length / rev.length) === a }];
  });
  P.spare = 0;
  P.slots.forEach(function (s) { if (s.use === "teach" && !s.items.length) { s.use = "catch"; s.extra = true; P.spare++; } });
  P.minutes = P.slots.reduce(function (a, s) { return a + (s.use === "off" ? 0 : s.min); }, 0);
  P.labs = P.slots.reduce(function (a, s) { return a + s.items.filter(function (i) { return i.k === "lab" && i.part !== 2 && !i.e.again; }).length; }, 0);
  return P;
}

function copy(o, ch) { var c = {}; Object.keys(o).forEach(function (k) { c[k] = o[k]; }); c.chapters = ch; return c; }
function advice(P) { // which chapters to take out, or add, for a comfortable year
  var o = P.o, ch = o.chapters, cut = [], q;
  if (P.pace < .8 || !P.done) {
    var keep = ch.slice();
    while (keep.length > 1) { cut.unshift(keep.pop()); q = build(copy(o, keep), P.course); if (q.done && q.pace >= .85) break; }
    return { cut: cut };
  }
  if (P.pace >= 1.25 && o.year !== "b") {
    var add = [], n = Math.max.apply(null, ch) + 1;
    for (; n <= 26; n++) { q = build(copy(o, ch.concat(add, n)), P.course); if (q.done && q.pace >= .95) add.push(n); else break; }
    if (add.length) return { add: add };
  }
  return {};
}

var api = { build: build, advice: advice, defaults: defaults, defaultStart: defaultStart, weeksLeft: weeksLeft, september: september, schoolYearEnd: schoolYearEnd, nextOpen: CAL.defaultStart, HOURS: HOURS, LAB: LAB, GROUPS: GROUPS, LASTDATE: LASTDATE };
if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
root.ChemPlanner = api;
})(typeof self !== "undefined" ? self : this);
