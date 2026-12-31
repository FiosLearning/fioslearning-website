/* LC Ag Science year planner: turns a teacher's year group, weeks and classes into a class-by-class plan.
   Chapters and files come from ag/manifest.json and practicals from ag/exps.json, so the plan follows the site.
   School holiday dates come from ty/planner/planner.js (one list for both planners). No page code here, so it can be tested on its own. */
(function (root) {
"use strict";

// Suggested classes of about 40 minutes for each chapter, before practicals, tests, IIS time and revision. Our own suggestion, not from the specification.
var WEIGHT = { 1: 4, 2: 3, 3: 3, 4: 5, 5: 7, 6: 5, 7: 6, 8: 8, 9: 5, 10: 6, 11: 5, 12: 9, 13: 6, 14: 6, 15: 4, 16: 3, 17: 4, 18: 5, 19: 4, 20: 5,
  21: 7, 22: 6, 23: 8, 24: 6, 25: 8, 26: 6, 27: 8, 28: 5, 29: 7, 30: 8, 31: 9, 32: 6 };
// Which chapters are still ahead at each point of the year, from the scheme of work on the Whole course page: [month, first chapter still to teach]
var AHEAD = { "5": [[9, 1], [11, 6], [1, 9], [3, 12], [5, 17]], "6": [[9, 20], [11, 22], [1, 26], [3, 31]] };
var UNITS = [["Soils and scientific practices", 1, 8], ["Plants and crops", 9, 16], ["Grassland", 17, 20], ["Animal science", 21, 24], ["Livestock, environment and markets", 25, 32]];
/* Practicals every student must do, by their number in exps.json. t: 1 = fits one single class, 2 = needs a double or two singles.
   good: months it works best. from: it can start as soon as this chapter has begun. run: weeks it has to run. */
var SPA = {
  7: { t: 1 }, 8: { t: 1, later: "Read the clay layer 24 to 48 hours later." }, 9: { t: 1, later: "Dry the soil in the oven beforehand." },
  10: { t: 2, later: "Take the last capillarity reading after 24 hours." }, 11: { t: 1, later: "The soil needs 24 hours in the oven, so weigh it again next class." },
  12: { t: 1, req: 1 }, 13: { t: 1, later: "Look at the cylinders again after 24 hours." }, 14: { t: 2 }, 15: { t: 2, later: "Air-dry the soil beforehand." },
  16: { t: 2, good: [4, 5, 9, 10], later: "Plates need 3 to 7 days at 25 °C." }, 17: { t: 2, later: "Dry the soil for 24 hours beforehand." },
  18: { t: 2, good: [3, 4, 5, 9, 10, 11], later: "Check the wormery after 1, 2 and 3 weeks." },
  26: { t: 2, good: [3, 4, 5], run: 6, later: "This one goes on for months: seed has to be saved and sown again." },
  30: { t: 2, good: [2, 3, 4, 5, 9, 10], run: 2, later: "Count seedlings every day or two for 2 weeks." },
  31: { t: 1, good: [2, 3, 4, 5, 9, 10], run: 3, later: "Count every 2 days for 2 to 3 weeks, then measure the plants." },
  32: { t: 2, good: [2, 3, 4, 9, 10], run: 6, later: "Measure every week. Harvest and dry the plants after 4 to 6 weeks." },
  35: { t: 1, later: "Weigh again after 24 hours in the oven." }, 38: { t: 2, good: [4, 5, 9, 10] },
  39: { t: 1, good: [3, 4, 5, 9, 10], later: "Weigh again after 24 hours in the oven.", unless: 14 },
  41: { t: 2, good: [3, 4, 9], run: 6, from: 12, later: "Count every 2 days for 3 weeks. Harvest after 6 weeks." },
  53: { t: 2, later: "Arrange the farm visit well ahead." }, 55: { t: 2, later: "Test the milk again over the next 7 days." }
};
var IIS = { // what to do in IIS time, by month
  "5": { 8: "read the SEC brief for this year group", 9: "read the SEC brief and choose an area", 10: "agree each student's outline plan", 11: "background reading and sources", 12: "background reading and sources", 1: "pilot study: design and safety", 2: "pilot study, then improve the method", 3: "start collecting the main data", 4: "collect data and check logbooks", 5: "collect data and check logbooks", 6: "check logbooks before the summer" },
  "6": { 8: "finish collecting data", 9: "finish collecting data", 10: "finish collecting data", 11: "analyse results and draw graphs", 12: "draft the results section", 1: "draft the full report", 2: "draft the full report", 3: "final edits, word count and references", 4: "final check and authentication" },
  "1": { 8: "read the SEC brief and choose an area", 9: "read the SEC brief and choose an area", 10: "agree the outline plan, then pilot study", 11: "collect data", 12: "collect data", 1: "finish collecting data and analyse it", 2: "draft the full report", 3: "final edits, word count and references", 4: "final check and authentication" }
};
var IIS_DUE = { "2027": "2027-04-09" }; // from the SEC's 2027 brief. Other years: the week of 5 April is assumed, and the page says so.

function month(d) { return +d.slice(5, 7); }
function yearEnd(start) { return (month(start) >= 6 ? +start.slice(0, 4) + 1 : +start.slice(0, 4)) + "-05-31"; }
function weeksLeft(cal, start) { var end = yearEnd(start); return Math.max(1, cal(start, 45).filter(function (w) { return w.date < end; }).length); }
function suggested(year, start) {
  var last = year === "5" ? 19 : 32, first = year === "6" ? 20 : 1, m = (month(start) + 4) % 12; // September becomes 1, so the months run in school order
  if (month(start) < 6 && AHEAD[year] || month(start) > 8 && AHEAD[year]) AHEAD[year].forEach(function (a) { if ((a[0] + 4) % 12 <= m) first = a[1]; });
  var out = []; for (var n = first; n <= last; n++) out.push(n); return out;
}
// the 2018 specification is replaced for students starting fifth year in autumn 2027
function newSpec(year, start) {
  var y = month(start) >= 6 ? +start.slice(0, 4) : +start.slice(0, 4) - 1; // autumn this school year began
  return y >= (year === "5" ? 2027 : 2028);
}

function share(total, list, weight, min) { // split a total in proportion, in whole classes
  var out = {}, sum = 0, left = total, rest;
  list.forEach(function (k) { sum += weight(k); });
  rest = list.map(function (k) { var x = total * weight(k) / (sum || 1), n = Math.max(min, Math.floor(x)); out[k] = n; left -= n; return [k, x - n]; });
  rest.sort(function (a, b) { return b[1] - a[1] || a[0] - b[0]; });
  for (var i = 0; left > 0 && rest.length; i = (i + 1) % rest.length) { out[rest[i][0]]++; left--; }
  while (left < 0) { // the minimums took too much: take from the longest
    var big = list.slice().sort(function (a, b) { return out[b] - out[a]; })[0];
    if (!list.length || out[big] <= min) break;
    out[big]--; left++;
  }
  return out;
}

function chunks(secs, k) { var out = [], i; for (i = 0; i < k; i++) out.push(secs.slice(Math.round(i * secs.length / k), Math.round((i + 1) * secs.length / k))); return out; }

function Planner(manifest, exps, calendar) {
  var CH = {}, EX = {};
  manifest.chapters.forEach(function (c) { CH[c.n] = c; });
  exps.forEach(function (e) { EX[e.n] = e; });

  function sections(n, level) {
    return CH[n].secs.filter(function (s) { return !/\(link\)/.test(s) && !(level === "ol" && /\(HL\b/.test(s)); });
  }
  function spasFor(n, o, list) {
    return exps.filter(function (e) { return e.c === n && e.kind === "SPA" && SPA[e.n] && !(o.level === "ol" && e.lvl === "HL") && !(SPA[e.n].unless && list.indexOf(SPA[e.n].unless) >= 0); });
  }
  function lessons(n, k, level) { // the k classes of one chapter, in order
    var secs = sections(n, level), out = [], exam = k >= 3 ? 1 : 0, act = [], extra = [], teach;
    exps.forEach(function (e) { if (e.c === n && e.kind !== "SPA" && k - exam - act.length - 1 >= Math.ceil(secs.length / 2)) act.push(e); });
    teach = k - exam - act.length;
    ["work", "case", "past"].forEach(function (x) { if (teach > secs.length) { extra.push(x); teach--; } });
    if (teach <= secs.length) chunks(secs, teach).forEach(function (s) { out.push({ k: "teach", n: n, secs: s }); });
    else secs.forEach(function (s, i) { // more classes than sections: some sections get several classes
      var c = Math.floor(teach / secs.length) + (i < teach % secs.length ? 1 : 0);
      for (var j = 1; j <= c; j++) out.push({ k: "teach", n: n, secs: [s], part: c > 1 ? [j, c] : null });
    });
    act.forEach(function (e, i) { out.splice(Math.ceil(teach * (i + 1) / act.length), 0, { k: "act", n: n, e: e }); });
    extra.forEach(function (x) { out.push({ k: x, n: n }); });
    if (exam) out.push({ k: "exam", n: n });
    if (out[0]) out[0].first = true;
    return out;
  }

  function build(o) {
    /* o: year "5", "6" or "1"; start, weeks, classes, minutes, double, level "hl", "ol" or "mix"; chapters in teaching order; set {chapter: classes}; iis, tests, revise */
    var cal = calendar(o.start, o.weeks), slots = [], size = {}, end = {}, long = o.minutes >= 75;
    var unitMin = long ? o.minutes / 2 : o.minutes, hasDouble = long || !!o.double;
    var need = function (n) { return SPA[n].t === 2 && unitMin < 55 ? 2 : 1; };
    var due = month(o.start) >= 6 ? +o.start.slice(0, 4) + 1 : +o.start.slice(0, 4);
    due = IIS_DUE[due] || due + "-04-09";
    cal.forEach(function (w) { size[w.term] = (size[w.term] || 0) + 1; end[w.term] = w.n; });
    var revWeeks = !o.revise || o.weeks < 10 ? 0 : o.year === "5" ? 1 : Math.max(1, Math.round(o.weeks * 0.13));
    var dbl_ = !long && o.double; // a double is the last class of the week, so catch-up time is the one before it
    var gap = o.classes <= 2 ? 2 : 1, lastIis = -99;
    cal.forEach(function (w) {
      var rev = w.n > o.weeks - revWeeks, wantIis = false;
      if (o.iis && !rev && o.weeks * o.classes >= 6 && (o.year === "5" || w.date <= due)) {
        var every = (o.year === "5" ? 3 : o.year === "6" && month(w.date) >= 8 ? 2 : 1) * gap;
        if (w.n - lastIis >= every && (w.n > 1 || o.weeks < 6)) { wantIis = true; lastIis = w.n; }
      }
      for (var c = 1; c <= o.classes; c++) {
        var dbl = !long && o.double && c === o.classes;
        var s = { week: w, c: c, dbl: dbl, minutes: o.minutes * (dbl ? 2 : 1), u: long || dbl ? 2 : 1, items: [] };
        s.left = s.u;
        if (rev) { s.items.push({ k: "rev" }); s.left = 0; }
        else if (wantIis && c === 1) { s.items.push({ k: "iis", text: IIS[o.year][month(w.date)] || "check logbooks" }); s.left -= 1; }
        else if (o.weeks >= 12 && size[w.term] >= 6 && end[w.term] === w.n && c === Math.max(1, o.classes - (dbl_ ? 1 : 0))) { s.items.push({ k: "spare" }); s.left -= 1; }
        slots.push(s);
      }
    });
    var room = slots.reduce(function (a, s) { return a + s.left; }, 0);

    // as many chapters as fit, with at least two classes each
    var list = o.chapters.filter(function (n) { return CH[n]; }), out = [], T, spa, tests;
    function unitOf(n) { return UNITS.filter(function (u) { return n >= u[1] && n <= u[2]; })[0]; }
    function count() {
      spa = []; list.forEach(function (n) { spasFor(n, o, list).forEach(function (e) { spa.push({ k: "spa", n: n, e: e, r: SPA[e.n], u: need(e.n) }); }); });
      tests = []; if (o.tests) UNITS.forEach(function (u) { var in_ = list.filter(function (n) { return unitOf(n) === u; }); if (in_.length >= 2) tests.push({ k: "test", title: u[0], chapters: in_.slice().sort(function (a, b) { return a - b; }), after: in_[in_.length - 1] }); });
      T = room - tests.length - spa.reduce(function (a, p) { return a + p.u; }, 0);
    }
    function floor() { return list.reduce(function (a, n) { return a + Math.max(2, o.set[n] || 0); }, 0); }
    count();
    while (list.length > 1 && T < floor()) { out.unshift(list.pop()); count(); }
    var dropped = []; while (spa.length && T < floor()) { var d = spa.pop(); dropped.push(d); T += d.u; } // only in very short plans
    if (tests.length && T < 1) { tests = []; T = 1; }
    var fixed = list.filter(function (n) { return o.set[n]; }), free = list.filter(function (n) { return !o.set[n]; }), k = {};
    fixed.forEach(function (n) { k[n] = o.set[n]; });
    var rest = Math.max(0, T - fixed.reduce(function (a, n) { return a + k[n]; }, 0)), got = share(rest, free, function (n) { return WEIGHT[n]; }, 1);
    free.forEach(function (n) { k[n] = got[n]; });

    var queue = [], begun = {}, taught = {}, pending = spa.slice();
    list.forEach(function (n) {
      queue = queue.concat(lessons(n, k[n], o.level));
      tests.forEach(function (t) { if (t.after === n) queue.push(t); });
    });
    function ready(p) { return p.r.from && begun[p.r.from] || taught[p.n] >= Math.ceil(k[p.n] / 2); }
    function inSeason(p, w) { return !p.r.good || p.r.good.indexOf(month(w.date)) >= 0; }
    function seasonAhead(p, w) { return cal.some(function (x) { return x.n > w.n && x.n <= o.weeks - revWeeks && inSeason(p, x); }); }
    function practical(s) {
      var best = null, w = s.week;
      pending.forEach(function (p) {
        if (p.since === undefined && ready(p)) p.since = w.n;
        if (p.half) { best = best && best.half ? best : p; return; } // finish a practical already begun
        if (best && best.half) return;
        var closing = p.r.run && begun[p.r.from || p.n] && w.n >= o.weeks - revWeeks - p.r.run - 1;
        if (p.since === undefined && !closing) return;
        if (!inSeason(p, w) && queue.length && (seasonAhead(p, w))) return;
        if (p.u > s.left && s.u > 1) return; // needs a whole double
        if (p.u === 2 && s.u === 1 && hasDouble && queue.length && w.n - (p.since || w.n) < 4) return; // wait for the double
        if (!best) best = p;
      });
      return best;
    }
    slots.forEach(function (s) {
      while (s.left > 0) {
        var p = practical(s), last = s.items[s.items.length - 1];
        if (!p && !queue.length) p = pending[0];
        if (p) {
          var two = p.u > s.left;
          s.items.push({ k: "spa", n: p.n, e: p.e, r: p.r, part: p.half ? 2 : two ? 1 : 0, late: !inSeason(p, s.week) });
          if (two && !p.half) { p.half = true; p.u = 1; } else pending.splice(pending.indexOf(p), 1);
          s.left -= two ? s.left : p.half ? 1 : p.u;
          continue;
        }
        var x = queue.shift();
        if (!x) { s.items.push({ k: "spare" }); s.left = 0; break; }
        if (x.n) { begun[x.n] = true; taught[x.n] = (taught[x.n] || 0) + 1; }
        if (last && last.k === "teach" && x.k === "teach" && last.n === x.n) { // both halves of a double on one chapter
          last.secs = last.secs.concat(x.secs.filter(function (t) { return last.secs.indexOf(t) < 0; })); last.part = null;
        } else s.items.push(x);
        s.left -= 1;
      }
    });
    var weeksOf = {};
    slots.forEach(function (s) { s.items.forEach(function (i) { if (i.n && i.k !== "spa") { var a = weeksOf[i.n] || (weeksOf[i.n] = [s.week.n, s.week.n]); a[1] = s.week.n; } }); });
    var want = list.reduce(function (a, n) { return a + WEIGHT[n] * 40; }, 0), have = list.reduce(function (a, n) { return a + k[n]; }, 0) * unitMin;
    return { o: o, cal: cal, slots: slots, chapters: list, left: out, units: k, unitMin: unitMin, weeksOf: weeksOf, pace: have / (want || 1), due: due, dueKnown: due === IIS_DUE[due.slice(0, 4)],
      hours: slots.reduce(function (a, s) { return a + s.minutes; }, 0) / 60, missed: pending.concat(queue), dropped: dropped, spa: spa, tests: tests, revWeeks: revWeeks };
  }
  return { build: build, chapter: CH, exp: EX };
}

var api = { Planner: Planner, weeksLeft: weeksLeft, suggested: suggested, newSpec: newSpec, yearEnd: yearEnd };
if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
root.AgPlanner = api;
})(typeof self !== "undefined" ? self : this);
