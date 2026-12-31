/* Junior Cycle Science year planner: turns a teacher's year group, weeks, classes and class length into a week-by-week plan.
   Data: planner-data.json, written by build_planner() in jc-themes/_build/build.py. School holidays come from ty/planner/planner.js,
   so both planners share one list. No page code here, so it can be tested on its own (jc-themes/_build/test_planner.js). */
(function (root) {
"use strict";

var PERIOD = 58; // minutes each lesson card is written for

// how a 58-minute lesson fits a class. per: periods in one class; lesson: classes for one lesson; two: classes for a two-period lesson
function fit(minutes) {
  if (minutes < 45) return { kind: "short", per: 1, lesson: 2, two: 3 };
  if (minutes < 80) return { kind: "one", per: 1, lesson: 1, two: 2 };
  if (minutes < 110) return { kind: "long", per: 1, lesson: 1, two: 2 }; // the rest of the class starts the Period 2 plan
  return { kind: "double", per: 2, lesson: 1, two: 2 };
}

function spread(k, n) { var out = []; for (var i = 0; i < k; i++) out.push(Math.floor((i + 0.5) * n / k)); return out; } // k places spaced evenly in n

function Planner(data, calendar) {
  var UNITS = {};
  data.forEach(function (u) { UNITS[u.u] = u; });

  function yearUnits(y) { return data.filter(function (u) { return u.y === y; }).map(function (u) { return u.u; }); }

  // the units normally still to come for a plan that starts on this date
  function unitsFrom(y, start) {
    var m = +start.slice(5, 7), us = yearUnits(y), at = m >= 8 || m === 7 ? m : m + 12;
    var left = us.filter(function (n) { return UNITS[n].ends >= at + (at > 10 ? 1 : 0); });
    return m === 6 ? us : left.length ? left : us.slice(-1);
  }
  function weeksToMay(start) { // teaching weeks from the start date to the end of May
    var n = 0;
    calendar(start, 40).some(function (w) { if (w.summer) return true; n++; });
    return Math.max(1, Math.min(40, n));
  }

  function weeks(o) { // teaching weeks, with the weeks the teacher took out kept as "off" rows
    var all = calendar(o.start, o.weeks + o.off.length), out = [], n = 0;
    all.some(function (w) {
      var off = o.off.indexOf(w.date) >= 0;
      out.push({ date: w.date, term: w.term, summer: w.summer, off: off, n: off ? 0 : ++n });
      return n === o.weeks;
    });
    return out;
  }

  function build(o) {
    var f = fit(o.minutes), cal = weeks(o), slots = [];
    cal.forEach(function (w) { if (!w.off) for (var c = 1; c <= o.classes; c++) slots.push({ week: w, c: c, items: [] }); });
    var S = slots.length, k = o.cba ? Math.min(3 * o.classes, Math.floor(S / 2)) : 0, room = (S - k) * f.per;
    var units = o.units.map(function (n) { return UNITS[n]; }), test = {}, tests = 0;
    if (o.test) units.forEach(function (u) { if (tests < room) { test[u.u] = 1; tests++; } });

    var all = [], i;
    units.forEach(function (u, ui) { u.L.forEach(function (l) { var full = l.two ? f.two : f.lesson; all.push({ u: u, ui: ui, l: l, size: full, full: full }); }); });
    function sum(a) { return a.reduce(function (t, x) { return t + x.size; }, 0); }
    var fullNeed = sum(all) + tests, over = fullNeed - room;

    /* not enough time: first shorten lessons, then leave some out. Practicals and fieldwork are the last to be shortened. */
    function shorten(list, by) { // takes one class from each of some lessons, spaced through the year
      if (over <= 0 || !list.length) return;
      var n = Math.min(over, list.length);
      spread(n, list.length).forEach(function (j) { list[j].size -= by; }); over -= n;
    }
    function hands(x) { return x.l.ty === "Practical" || x.l.ty === "Fieldwork"; }
    shorten(all.filter(function (x) { return x.size === 3; }), 1);
    shorten(all.filter(function (x) { return x.size === 2 && !hands(x); }), 1);
    shorten(all.filter(function (x) { return x.size === 2 && hands(x); }), 1);
    var kept = all.slice(), cut = [], count = {};
    all.forEach(function (x) { x.l.o.forEach(function (c) { count[c] = (count[c] || 0) + 1; }); });
    /* leave out lessons whose outcomes are met most often elsewhere, from the unit with most lessons left. Early lessons in a unit, which
       the rest build on, are the last to go; a unit with no lessons left loses its test too. */
    while (over > 0) {
      var best = -1, top = -1e9, left = {};
      kept.forEach(function (x) { left[x.u.u] = (left[x.u.u] || 0) + 1; });
      for (i = 0; i < kept.length; i++) {
        if (kept[i].l.keep) continue;
        var least = Math.min.apply(null, kept[i].l.o.map(function (c) { return count[c]; }));
        var v = (least > 1 ? 100 : 0) + Math.min(least, 4) * 3 + left[kept[i].u.u] * 2 + 12 * kept[i].u.L.indexOf(kept[i].l) / kept[i].u.L.length;
        if (v > top) { top = v; best = i; }
      }
      if (best < 0) { units.forEach(function (u) { if (over > 0 && test[u.u]) { delete test[u.u]; tests--; over--; } }); break; }
      var gone = kept.splice(best, 1)[0];
      gone.l.o.forEach(function (c) { count[c]--; }); cut.push(gone); over -= gone.size;
      if (left[gone.u.u] === 1 && test[gone.u.u]) { delete test[gone.u.u]; tests--; over--; }
    }
    cut.sort(function (a, b) { return all.indexOf(a) - all.indexOf(b); });
    var lost = Object.keys(count).filter(function (c) { return !count[c]; }).sort();

    /* time to spare: Period 2 plans first, then each unit's challenge task, then catch-up and revision */
    var spare = Math.max(0, room - tests - sum(kept));
    var more = f.kind === "long" ? [] : kept.filter(function (x) { return x.l.p2; }), wanted = more.length, m = Math.min(spare, more.length);
    spread(m, more.length).forEach(function (j) { more[j].ext = true; }); spare -= m;
    var flex = Math.min(spare, units.length), last = o.year === 3; spare -= flex;
    var toEnd = last ? Math.ceil(spare / 2) : 0, each = Math.min(3, Math.floor((spare - toEnd) / Math.max(1, units.length)));
    toEnd = spare - each * units.length;

    var items = [], after10 = -1;
    units.forEach(function (u, ui) {
      kept.forEach(function (x) {
        if (x.ui !== ui) return;
        for (var p = 1; p <= x.size; p++) items.push({ k: "lesson", u: u, l: x.l, part: x.size > 1 ? p : 0, of: x.size, brief: x.size < x.full, twoPeriod: x.l.two, start2: f.kind === "long" && x.l.p2 });
        if (x.ext) items.push({ k: "p2", u: u, l: x.l });
      });
      if (ui < flex) items.push({ k: "flex", u: u });
      for (var c = 0; c < each; c++) items.push({ k: "catch", u: u });
      if (test[u.u]) items.push({ k: "test", u: u });
      if (u.u === 10) after10 = items.length;
    });
    for (i = 0; i < toEnd; i++) items.push({ k: "rev", u: null });

    /* the CBA gets three weeks of classes in a row, in one school term if it can */
    if (k) {
      var at = cbaStart(slots, k, o, after10 < 0 ? -1 : Math.ceil(after10 / f.per));
      for (i = 0; i < k; i++) slots[at + i].items.push({ k: "cba", at: i, of: k, no: o.year === 3 ? 2 : 1 });
    }
    var q = 0;
    slots.forEach(function (s) { if (!s.items.length) while (q < items.length && s.items.length < f.per) s.items.push(items[q++]); });

    return { o: o, fit: f, cal: cal, slots: slots, units: units, kept: kept, cut: cut, lost: lost, tests: tests, cbaSlots: k,
      brief: kept.filter(function (x) { return x.size < x.full; }).length, ext: m, extWanted: wanted, spare: spare, fits: fitting(units, f, room, o.test) };
  }

  function cbaStart(slots, k, o, after10) {
    var S = slots.length, s;
    function same(a) { return a >= 0 && a + k <= S && slots[a].week.term === slots[a + k - 1].week.term; }
    if (o.year === 3) { // Science in Society: after Unit 10, which prepares for it, so around Christmas
      var from = after10;
      if (from < 0) { from = 0; if (+o.start.slice(5, 7) >= 8) while (from < S - 1 && slots[from].week.term === 0) from++; }
      for (s = from; s + k <= S; s++) if (same(s)) return s;
      return Math.max(0, Math.min(from, S - k));
    }
    var late = Math.max(0, S - k - o.classes); // Extended Experimental Investigation: near the end of 2nd Year, with a week after it
    for (s = late; s >= 0; s--) if (same(s)) return s;
    return late;
  }

  function fitting(units, f, room, test) { // how many units, in order, can be taught in full
    var t = 0, n = 0;
    units.some(function (u) { t += u.L.reduce(function (a, l) { return a + (l.two ? f.two : f.lesson); }, 0) + (test ? 1 : 0); if (t > room) return true; n++; });
    return n;
  }

  function stop(l, minutes) { // the last step that ends inside a short class
    var best = null;
    l.s.forEach(function (s) { if (s[0] <= minutes) best = s; });
    return best;
  }

  return { build: build, yearUnits: yearUnits, unitsFrom: unitsFrom, weeksToMay: weeksToMay, stop: stop, unit: function (n) { return UNITS[n]; } };
}

var api = { Planner: Planner, fit: fit, PERIOD: PERIOD };
if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
root.JCPlanner = api;
})(typeof self !== "undefined" ? self : this);
