/* Junior Cycle Science planner: turns a teacher's year group, weeks, classes and class length into a week-by-week plan by chapter.
   Data: planner-data.json (lessons and practical equipment) and ../data.json (chapter names and files).
   The school calendar comes from ../../ty/planner/planner.js, so holiday dates are only kept in one place. No page code here, so it can be tested on its own. */
(function (root) {
"use strict";

var REVIEW = 30, OVER = 5; // minutes for a chapter's recap and quiz; how far a class may run over on paper
var EEI = ["CBA 1: explain the task and choose a question", "CBA 1: research, hypothesis and variables", "CBA 1: plan the method and check it for safety", "CBA 1: carry out the investigation", "CBA 1: repeat measurements and finish the results", "CBA 1: graphs, conclusion and evaluation", "CBA 1: finish the report and the student reflection"];
var SSI = ["CBA 2: explain the task and choose an issue", "CBA 2: write research questions and find sources", "CBA 2: check how reliable the sources are", "CBA 2: gather evidence and different points of view", "CBA 2: analyse the data and separate fact from opinion", "CBA 2: reach a conclusion based on evidence", "CBA 2: finish the presentation and the student reflection"];

function Planner(data, chapters, cal) { // cal: the TY planner's calendar functions
  var CH = {};
  chapters.forEach(function (c) { CH[c.n] = { n: c.n, t: c.t, e: c.e, s: c.s, f: c.f, L: data.ch[c.n].L, P: data.ch[c.n].P }; });

  function lessonsOf(n) { // a chapter's lessons in order, ending with a recap and quiz
    var c = CH[n], out = c.L.map(function (l, i) {
      return l === "P" ? { c: c, k: "prac", t: c.P.t, m: 40, r: c.P.r, id: n + "." + i } : { c: c, k: "topic", t: l[0], m: l[1], x: !!l[2], id: n + "." + i };
    });
    out.push({ c: c, k: "review", t: "Recap and quiz", m: REVIEW, id: n + ".r" });
    return out;
  }
  var EXTRA = [["ws", "Worksheet practice: Bronze, Silver or Gold"], ["test", "Topic test and feedback"], ["more", "Stretch and support: go back over what the test showed"]];

  function sequence(chs, cut, extras) {
    var seq = [];
    chs.forEach(function (n) {
      var ls = lessonsOf(n).filter(function (l) { return !cut[l.id]; }), ex = extras[n] || 0, rv = ls.length && ls[ls.length - 1].k === "review" ? ls.pop() : null;
      if (ex > 0) ls.push({ c: CH[n], k: "ws", t: EXTRA[0][1], m: 30, id: n + ".ws" });
      if (rv) ls.push(rv);
      for (var i = 1; i < ex; i++) ls.push({ c: CH[n], k: EXTRA[i][0], t: EXTRA[i][1], m: 30, id: n + "." + EXTRA[i][0] });
      ls.forEach(function (l, j) { l.first = j === 0; seq.push(l); });
    });
    return seq;
  }

  function fill(seq, slots) { // deals lessons into classes in order; returns null if they don't fit
    var put = [], i = 0, s = 0;
    seq = seq.slice();
    while (i < seq.length) {
      if (s >= slots.length) return null;
      var slot = slots[s], room = slot.len + OVER, here = [];
      // a practical that comes just before a double class waits for it, if the next lesson is from the same chapter
      var a = seq[i], b = seq[i + 1], nx = slots[s + 1];
      if (a.k === "prac" && !slot.dbl && nx && nx.dbl && nx.week === slot.week && b && b.k === "topic" && b.c === a.c) { seq[i] = b; seq[i + 1] = a; b.first = a.first; a.first = false; }
      while (i < seq.length) {
        var l = seq[i];
        if (here.length && (l.m > room || (l.first && slot.len < 80))) break;
        if (here.length && l.k === "prac" && here.some(function (h) { return h.k === "prac"; })) break;
        here.push(l); room -= l.m; i++;
      }
      put.push({ slot: slot, items: here }); s++;
    }
    return put;
  }

  function cbaStart(o, cl) { // index of the first of three weeks
    var n = cl.length;
    if (o.year === 2) return Math.max(0, n - 5); // end of second year, leaving two weeks clear afterwards
    var m = +cl[0].date.slice(5, 7), last = 0;
    if (m >= 8) { cl.forEach(function (w, i) { if (w.term === cl[0].term) last = i; }); return Math.max(0, Math.min(n - 3, last - 3)); } // end of the first term
    return Math.min(1, n - 3); // early in the second term
  }

  function build(o) { // o: {year, weeks, classes, minutes, dbl, start, cba, cbaWeek, chapters}
    var cl = cal.calendar(o.start, o.weeks), slots = [], size = {}, end = {}, plan = { o: o, cal: cl, slots: slots };
    cl.forEach(function (w) { size[w.term] = (size[w.term] || 0) + 1; end[w.term] = w.n; });
    plan.canCba = o.year > 1 && o.weeks >= 6;
    var cs = plan.canCba && o.cba ? (o.cbaWeek ? Math.min(o.cbaWeek - 1, o.weeks - 3) : cbaStart(o, cl)) : -1;
    plan.cbaWeek = cs + 1;
    var revise = o.weeks >= 20 ? (o.year === 3 ? 3 : 1) : 0;
    cl.forEach(function (w, i) {
      for (var c = 1; c <= o.classes; c++) {
        var s = { week: w, c: c, dbl: !!o.dbl && c === o.classes, items: [], use: "teach" };
        s.len = o.minutes * (s.dbl ? 2 : 1);
        if (cs >= 0 && i >= cs && i < cs + 3) s.use = "cba";
        else if (i >= o.weeks - revise) s.use = "revise";
        else if (o.weeks >= 12 && size[w.term] >= 6 && end[w.term] === w.n && c === o.classes) s.use = "catch";
        slots.push(s);
      }
    });
    var teach = slots.filter(function (s) { return s.use === "teach"; }), chs = o.chapters.slice(), left = [], cut, extras = {};
    function cuts(list) { var k = {}; list.forEach(function (n) { lessonsOf(n).forEach(function (l) { if (l.x || l.k === "review") k[l.id] = l; }); }); return k; }
    cut = {};
    if (!fill(sequence(chs, cut, extras), teach)) {
      cut = cuts(chs);
      while (chs.length && !fill(sequence(chs, cut, extras), teach)) { left.unshift(chs.pop()); cut = cuts(chs); }
      // put back what there is room for: recaps first, then the extra lessons
      ["review", "topic"].forEach(function (k) {
        Object.keys(cut).filter(function (id) { return cut[id].k === k; }).sort(function (a, b) { return chs.indexOf(cut[a].c.n) - chs.indexOf(cut[b].c.n); }).forEach(function (id) {
          var l = cut[id]; delete cut[id];
          if (!fill(sequence(chs, cut, extras), teach)) cut[id] = l;
        });
      });
    } else if (chs.length) {
      for (var r = 1; r <= EXTRA.length; r++) { // spare classes: practice, then tests, then stretch and support, spread over the year
        var spare = teach.length - fill(sequence(chs, cut, extras), teach).length, want = Math.min(chs.length, Math.max(spare, 0)), pick = [];
        for (var j = 0; j < want; j++) pick.push(chs[Math.floor((j + 0.5) * chs.length / want)]);
        chs.forEach(function (n) { if (pick.indexOf(n) < 0) pick.push(n); });
        var all = true;
        pick.forEach(function (n) { if ((extras[n] || 0) !== r - 1) return; extras[n] = r; if (!fill(sequence(chs, cut, extras), teach)) { extras[n] = r - 1; all = false; } });
        if (!all) break;
      }
    }
    (chs.length ? fill(sequence(chs, cut, extras), teach) : []).forEach(function (p) { p.slot.items = p.items; });
    teach.forEach(function (s) { if (!s.items.length) s.use = "free"; });
    var cba = slots.filter(function (s) { return s.use === "cba"; }), steps = o.year === 2 ? EEI : SSI;
    cba.forEach(function (s, i) { // share the steps out, repeating or joining them to suit
      var a = Math.floor(i * steps.length / cba.length), b = Math.max(a + 1, Math.floor((i + 1) * steps.length / cba.length));
      s.items = steps.slice(a, b).map(function (t) { return { k: "cba", t: t }; });
    });
    var rv = slots.filter(function (s) { return s.use === "revise"; }), strands = [];
    o.chapters.concat(o.year === 3 ? chapters.map(function (c) { return c.n; }) : []).forEach(function (n) { if (strands.indexOf(CH[n].s) < 0 && left.indexOf(n) < 0) strands.push(CH[n].s); });
    if (!strands.length) strands = ["this year’s work"];
    rv.forEach(function (s, i) { s.items = [{ k: "revise", t: (o.year === 3 ? "Exam revision: " : "Revision: ") + strands[i % strands.length] + (o.year === 3 && i >= strands.length ? ", with past exam questions" : "") }]; });
    plan.chapters = chs; plan.left = left; plan.cut = Object.keys(cut).map(function (k) { return cut[k]; });
    plan.free = slots.filter(function (s) { return s.use === "free"; }).length;
    plan.hours = slots.reduce(function (a, s) { return a + s.len; }, 0) / 60;
    plan.span = {};
    slots.forEach(function (s) { s.items.forEach(function (l) { if (!l.c) return; var w = plan.span[l.c.n] || (plan.span[l.c.n] = [s.week.n, s.week.n, 0]); w[1] = s.week.n; }); });
    chs.forEach(function (n) { plan.span[n][2] = slots.filter(function (s) { return s.items.some(function (l) { return l.c && l.c.n === n; }); }).length; });
    return plan;
  }

  function termName(w) { // 0 to 2, or -1 when we don't have the dates
    var m = +w.date.slice(5, 7), y = w.date.slice(0, 4);
    if (w.date > cal.calendarEnd || w.date < "2026-08-24") return -1;
    if (m >= 8) return 0;
    var easter = cal.termEnds.filter(function (t) { return t.slice(0, 4) === y && +t.slice(5, 7) < 6; })[0];
    return w.date <= easter ? 1 : 2;
  }

  function schoolYear(today, next) { // the school year that a date is in, or the one after; from May on, "this year" is the coming one
    var y = +today.slice(0, 4) - (+today.slice(5, 7) < 5 ? 1 : 0) + (next ? 1 : 0);
    return { name: y + "/" + String(y + 1).slice(2), start: cal.monday(y + "-09-01"), end: (y + 1) + "-05-31" };
  }
  function weeksTo(start, end) { return cal.calendar(start, 45).filter(function (w) { return w.date < end; }).length; }

  return { build: build, CH: CH, lessonsOf: lessonsOf, termName: termName, schoolYear: schoolYear, weeksTo: weeksTo, years: data.years };
}

if (typeof module !== "undefined" && module.exports) { module.exports = { Planner: Planner }; return; }
root.JCPlanner = Planner;
})(typeof self !== "undefined" ? self : this);
