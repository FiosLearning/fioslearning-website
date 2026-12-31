/* Biology year planner: turns a year group, weeks, classes and class length into a week-by-week plan.
   Data: planner-data.json, built by tools/biology_planner.py. No page code here, so it can be tested on its own. */
(function (root) {
"use strict";

// Weeks (named by their Monday) when schools close, from the Department's Circular 0018/2026. Part weeks count as closed. Same list as the TY planner.
var CLOSED = ["2026-10-26", "2026-12-21", "2026-12-28", "2027-01-04", "2027-02-15", "2027-03-22", "2027-03-29",
  "2027-10-25", "2027-12-20", "2027-12-27", "2028-01-03", "2028-02-21", "2028-04-10", "2028-04-17",
  "2028-10-30", "2028-12-25", "2029-01-01", "2029-02-12", "2029-03-26", "2029-04-02"];
var TERM_ENDS = ["2026-12-14", "2027-03-15", "2027-12-13", "2028-04-03", "2028-12-18", "2029-03-19"];
var FIRST = "2026-08-24", LAST = "2029-05-28", DAY = 864e5;

function iso(d) { return d.toISOString().slice(0, 10); }
function parse(s) { return new Date(s + "T00:00:00Z"); }
function monday(s) { var d = parse(s); return iso(new Date(d - (d.getUTCDay() + 6) % 7 * DAY)); }
function addWeek(s) { return iso(new Date(+parse(s) + 7 * DAY)); }
function open(s) { var d = monday(s); while (CLOSED.indexOf(d) >= 0) d = addWeek(d); return d; }
function nextWeek(today) { var d = monday(today); return open(d < today ? addWeek(d) : d); }
function nextYear(today) { var y = +today.slice(0, 4); return monday((today.slice(5) > "09-07" ? y + 1 : y) + "-09-01"); }
// a teacher planning from September to November usually means this year; after that, the next one
function defaultStart(today) { var m = +today.slice(5, 7); return m >= 9 && m <= 11 ? nextWeek(today) : nextYear(today); }
function weeksLeft(start) { // teaching weeks from a date to the last full week of May
  var d = open(start), y = +d.slice(0, 4), end = (d.slice(5) >= "08-01" ? y + 1 : y) + "-05-31", n = 0;
  while (iso(new Date(+parse(d) + 4 * DAY)) <= end) { if (CLOSED.indexOf(d) < 0) n++; d = addWeek(d); }
  return n;
}
function calendar(start, weeks) {
  var out = [], d = monday(start), term = 0;
  while (out.length < weeks) {
    if (CLOSED.indexOf(d) < 0) {
      out.push({ n: out.length + 1, date: d, term: term, month: +d.slice(5, 7), summer: d.slice(5) > "05-31" && d.slice(5) < "08-20" });
      if (TERM_ENDS.indexOf(d) >= 0) term++;
    }
    d = addWeek(d);
  }
  return out;
}

// hours for each stage, from the NCCA guidelines: about 20 hours over the two years
var STAGES = {
  5: [["Read and discuss the brief", 1.5], ["Research the topic and choose a question", 2.5], ["Write the hypothesis, plan the method and assess the risks", 2.5], ["Trial the method and start the experiment", 3]],
  6: [["Finish and repeat the experiment", 3], ["Analyse the results and draw the graph", 2], ["Write the report", 3.5], ["Check the report and hand it in", 0.5]]
};
var PRACTICE = ["worksheet", "cards", "exam", "mcq"];

function sum(a, f) { return a.reduce(function (t, x) { return t + f(x); }, 0); }
// share a run of slots among weighted jobs, in order: each job gets at least one slot. Returns the end index of each job.
function share(slots, weights) {
  var total = sum(weights, Number), time = sum(slots, function (s) { return s.mins; }), ends = [], at = 0, done = 0, want = 0;
  weights.forEach(function (w, i) {
    want += w * time / total;
    var most = slots.length - (weights.length - 1 - i), e = at + 1; done += slots[at].mins;
    while (e < most && done + slots[e].mins / 2 <= want) { done += slots[e].mins; e++; }
    if (i === weights.length - 1) e = slots.length;
    ends.push(e); at = e;
  });
  return ends;
}

function Planner(data) {
  var CH = {}, LAB = {};
  data.chapters.forEach(function (c) { CH[c.n] = c; });
  data.labs.forEach(function (l) { (LAB[l.c] = LAB[l.c] || []).push(l); });

  function sections(n, o) { return CH[n].s.map(function (s, i) { return { t: s[0], b: s[1], hl: s[2], i: i }; }).filter(function (s) { return !(s.hl && o.level === "O"); }); }
  function secTime(s) { return 12 + 5 * s.b; }
  // rough class time a chapter needs, in minutes: its notes, its practicals and a review class
  function need(n, o) { return (sum(sections(n, o), secTime) + 60 * (LAB[n] || []).length + 35) * (o.more.indexOf(n) >= 0 ? 1.4 : o.less.indexOf(n) >= 0 ? 0.65 : 1); }

  function layout(n, slots, o) { // fill one chapter's classes
    var c = slots.length, secs = sections(n, o), labs = (LAB[n] || []).slice(), items = slots.map(function () { return { ch: n, secs: [], labs: [] }; });
    items[0].first = true; items[c - 1].last = true;
    var mins = sum(slots, function (s) { return s.mins; }), spare = mins - slots[c - 1].mins - labs.length * mins / c;
    var review = c >= 4 && spare >= sum(secs, secTime) * 0.6 ? 1 : 0, // no review class when the notes themselves would be squeezed
       t = c - review, free = [], i;
    if (review) items[c - 1].kind = "review";
    for (i = 0; i < t; i++) free.push(i);
    var fits = Math.min(labs.length, t - 1), taken = [];
    // practicals go in double classes when there are any, and towards the end of the chapter
    var doubles = free.filter(function (i) { return i > 0 && slots[i].dbl; }).reverse(), singles = free.filter(function (i) { return i > 0 && !slots[i].dbl; }).reverse();
    var half = function (i) { return i >= Math.floor(t / 2); };
    doubles.filter(half).concat(singles.filter(half), doubles.filter(function (i) { return !half(i); }), singles.filter(function (i) { return !half(i); })).slice(0, fits).forEach(function (i) { taken.push(i); });
    taken.sort(function (a, b) { return a - b; });
    var room = t - taken.length - 2;
    taken.slice().forEach(function (i, k) {
      var it = items[i]; it.kind = "lab"; it.labs = [labs[k]];
      // a short single class: use the class before it to set up, if there is time
      if (!slots[i].dbl && slots[i].mins < 50 && room > 0 && i - 1 > 0 && !items[i - 1].kind) { items[i - 1].kind = "lab"; items[i - 1].labs = [labs[k]]; items[i - 1].part = 1; it.part = 2; room--; }
    });
    var left = labs.slice(taken.length), rest = free.filter(function (i) { return !items[i].kind; }), extra = Math.max(0, rest.length - secs.length);
    // more classes than sections: spread practice classes through the chapter
    for (i = 0; i < extra; i++) {
      var at = Math.min(rest.length - 1, Math.max(1, Math.round((i + 1) * (rest.length) / extra) - 1));
      while (items[rest[at]].kind) at--;
      items[rest[at]].kind = "practice";
    }
    rest.filter(function (i) { return items[i].kind; }).forEach(function (i, k) { items[i].use = PRACTICE[k % 4]; });
    rest = rest.filter(function (i) { return !items[i].kind; });
    var from = 0, ends;
    if (rest.length) {
      ends = share(secs.map(function (s) { return { mins: secTime(s) }; }), rest.map(function (i) { return slots[i].mins; }));
      rest.forEach(function (i, k) { items[i].kind = "teach"; items[i].secs = secs.slice(from, ends[k]); from = ends[k]; });
    }
    if (left.length) items[rest[rest.length - 1]].maybe = left;
    slots.forEach(function (s, i) { s.item = items[i]; });
  }

  function build(o) {
    var cal = calendar(o.start, o.weeks), slots = [], size = {}, end = {};
    cal.forEach(function (w) {
      size[w.term] = (size[w.term] || 0) + 1; end[w.term] = w;
      for (var c = 1; c <= o.classes; c++) { var d = c > o.classes - o.doubles; slots.push({ week: w, c: c, dbl: d, mins: o.minutes * (d ? 2 : 1), item: null }); }
    });
    var all = sum(slots, function (s) { return s.mins; }), notes = {}, isFree = function (s) { return !s.item; };
    // 1. the last class of each term: a test and time to catch up
    if (o.weeks >= 12) Object.keys(end).forEach(function (t) {
      var final = end[t] === cal[cal.length - 1];
      if (final ? o.year === 6 : size[t] < 6) return;
      var last = slots.filter(function (s) { return s.week === end[t]; }), one = !final && last.filter(function (s) { return !s.dbl; }).pop() || last[last.length - 1];
      one.item = { kind: "test", year: final };
    });
    // 2. the investigation: one class a week, spread over the months when it is done, in double classes where possible
    notes.aac = 0;
    if (o.aac) {
      var ok = slots.filter(function (s) { return isFree(s) && !s.week.summer && !(o.weeks >= 12 && s.week.n === o.weeks) && (o.year === 5 ? s.week.month >= 2 && s.week.month <= 5 : s.week.month >= 8 || s.week.month === 1); });
      var goal = Math.min(600, all * 0.12, sum(ok, function (s) { return s.mins; }) * 0.45), weeks = [];
      ok.forEach(function (s) { if (weeks.indexOf(s.week) < 0) weeks.push(s.week); });
      var best = weeks.map(function (w) { return ok.filter(function (s) { return s.week === w; }).sort(function (a, b) { return b.mins - a.mins; }); });
      var per = best.length ? best[0][0].mins : 1, count = Math.max(1, Math.min(Math.round(goal / per), Math.floor(600 / per))), chosen = [];
      if (best.length && goal >= o.minutes * 0.75) {
        for (var r = 0; chosen.length < count && r < o.classes; r++) {
          var row = best.filter(function (b) { return b[r]; }), k = Math.min(count - chosen.length, row.length);
          for (var i = 0; i < k; i++) chosen.push(row[Math.floor((i + 1) * row.length / k) - 1][r]);
        }
        chosen.sort(function (a, b) { return slots.indexOf(a) - slots.indexOf(b); });
        var st = STAGES[o.year], tot = sum(st, function (s) { return s[1]; });
        chosen.forEach(function (s, i) {
          var a = i / chosen.length * tot, b = (i + 1) / chosen.length * tot, p = 0, names = [];
          st.forEach(function (x) { var q = p + x[1], over = Math.min(b, q) - Math.max(a, p); if (over > 0.34 * Math.min(b - a, x[1])) names.push(x[0]); p = q; });
          s.item = { kind: "aac", names: names };
          notes.aac += s.mins;
        });
      }
    }
    // 3. how much of the rest is for chapters and how much is kept for revision at the end
    var free = slots.filter(isFree), time = sum(free, function (s) { return s.mins; }), list = o.chapters.slice(), dropped = [];
    var needs = function () { return sum(list, function (n) { return need(n, o); }); };
    var most = all * (o.year === 6 ? 0.18 : 0.05), least = o.weeks < 8 ? 0 : all * (o.year === 6 ? 0.08 : 0.02), keep = Math.max(least, Math.min(most, time - needs()));
    if (time - keep > needs() * 1.35) keep = time - needs() * 1.35;
    var tail = 0, got = 0;
    while (tail < free.length - 1 && got + free[free.length - 1 - tail].mins * 0.5 < keep) { got += free[free.length - 1 - tail].mins; tail++; }
    if (!list.length) { tail = free.length; got = time; }
    var teach = free.slice(0, free.length - tail), rev = free.slice(free.length - tail), have = time - got;
    while (list.length > 1 && (have < needs() * 0.6 || list.length > teach.length)) dropped.unshift(list.pop());
    var pace = list.length ? have / needs() : 1, from = 0;
    if (list.length && teach.length) share(teach, list.map(function (n) { return need(n, o); })).forEach(function (e, i) { layout(list[i], teach.slice(from, e), o); from = e; });
    // 4. revision: 6th years go back over the whole course, 5th years over what this plan covered
    var pool = o.year === 6 ? data.order[5].concat(data.order[6]).sort(function (a, b) { return a - b; }) : list.slice(), short = o.year === 6 && rev.length > 4 ? 1 : 0, n = rev.length - short, at = 0;
    if (!pool.length) pool = o.chapters.slice();
    var rounds = n >= pool.length * 1.5 ? Math.floor(n / pool.length) : 1, seq = [];
    for (var z = 0; z < rounds; z++) seq = seq.concat(pool);
    rev.forEach(function (s, i) {
      if (i >= n) { s.item = { kind: "final" }; return; }
      var e = Math.max(at + 1, Math.round((i + 1) * seq.length / n)), from = Math.min(at, seq.length - 1);
      s.item = { kind: "revise", chs: seq.slice(from, Math.max(from + 1, e)), use: PRACTICE[(i + 1) % 4] }; at = e;
    });
    // 5. what each test covers: the chapters finished since the one before
    var done = [];
    slots.forEach(function (s) { var x = s.item; if (!x) return; if (x.kind === "test") { x.chs = x.year ? list : done; done = []; } else if (x.last) done.push(x.ch); });
    return { o: o, cal: cal, slots: slots, list: list, dropped: dropped, pace: pace, minutes: all, aac: notes.aac, revision: sum(rev, function (s) { return s.mins; }),
      named: cal[0].date >= FIRST && cal[cal.length - 1].date <= LAST };
  }
  return { build: build, chapter: function (n) { return CH[n]; }, labs: function (n) { return LAB[n] || []; }, order: data.order, sections: sections };
}

var api = { Planner: Planner, calendar: calendar, monday: monday, open: open, nextWeek: nextWeek, nextYear: nextYear, defaultStart: defaultStart, weeksLeft: weeksLeft };
if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
root.BioPlanner = api;
})(typeof self !== "undefined" ? self : this);
