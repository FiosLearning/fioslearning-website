/* TY Science planner: turns a teacher's weeks, classes, class length and interests into a week-by-week plan and a shopping list.
   Data: planner-data.json, built by ty/_build/planner/build_planner.py. No plan leaves the page; it is kept in the address so it can be saved or shared. */
(function (root) {
"use strict";

/* ---------- making a plan (no page code here, so it can be tested on its own) ---------- */

// Weeks (named by their Monday) when schools close, from the Department's Circular 0018/2026. Part weeks count as closed.
var CLOSED = ["2026-10-26", "2026-12-21", "2026-12-28", "2027-01-04", "2027-02-15", "2027-03-22", "2027-03-29",
  "2027-10-25", "2027-12-20", "2027-12-27", "2028-01-03", "2028-02-21", "2028-04-10", "2028-04-17",
  "2028-10-30", "2028-12-25", "2029-01-01", "2029-02-12", "2029-03-26", "2029-04-02"];
// last teaching week before Christmas and before Easter: a new term starts after each
var TERM_ENDS = ["2026-12-14", "2027-03-15", "2027-12-13", "2028-04-03", "2028-12-18", "2029-03-19"];
var CALENDAR_END = "2029-06-01";
var DAY = 864e5;

function iso(d) { return d.toISOString().slice(0, 10); }
function parse(s) { return new Date(s + "T00:00:00Z"); }
function monday(s) { var d = parse(s), w = (d.getUTCDay() + 6) % 7; return iso(new Date(d - w * DAY)); }
function addWeek(s) { return iso(new Date(+parse(s) + 7 * DAY)); }

function defaultStart(today) {
  var d = monday(today);
  if (d < today) d = addWeek(d);
  var m = +today.slice(5, 7);
  if (m >= 6 && m <= 8) d = monday(today.slice(0, 4) + "-09-01");
  while (CLOSED.indexOf(d) >= 0) d = addWeek(d);
  return d;
}

function calendar(start, weeks) {
  var out = [], d = monday(start), term = 0;
  while (out.length < weeks) {
    if (CLOSED.indexOf(d) < 0) {
      out.push({ n: out.length + 1, date: d, term: term, summer: +d.slice(5, 7) === 6 || +d.slice(5, 7) === 7 || +d.slice(5, 7) === 8 && +d.slice(8) < 24 });
      if (TERM_ENDS.indexOf(d) >= 0) term++;
    } else if (TERM_ENDS.some(function (t) { return t < d && +parse(d) - parse(t) <= 7 * DAY; }) && !out.length) term = 0;
    d = addWeek(d);
  }
  var last = out[out.length - 1].term;
  out.forEach(function (w) { w.lastTerm = last; });
  return out;
}

function rng(seed) { // small repeatable random numbers, so a shared link gives the same plan
  return function () { seed = (seed + 0x6D2B79F5) | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
}

// how lessons fit a class: classes per lesson, or lessons per class
function fit(minutes) {
  if (minutes < 45) return { classes: 2, lessons: 1 };
  if (minutes >= 110) return { classes: 1, lessons: 2 };
  return { classes: 1, lessons: 1 };
}

function Planner(data) {
  var SETS = {};
  data.sets.forEach(function (s) { SETS[s.id] = s; });

  function lookup(code) { // "kitchen-chemistry" is a whole set, "kitchen-chemistry:6" its first six lessons, "grab-and-go.3" one lesson
    var cut = code.split(":"), full;
    if (cut.length === 2) {
      full = lookup(cut[0]); var k = +cut[1];
      return full && full.set.part && k >= 4 && k < full.lessons.length ? { code: code, set: full.set, title: full.title, lessons: full.lessons.slice(0, k), tags: full.tags, cut: full.lessons.length } : null;
    }
    var p = code.split("."), s = SETS[p[0]], n = +p[1];
    if (!s || (p[1] !== undefined && !(s.one && s.L[n - 1]))) return null;
    if (p[1] === undefined) return s.k === "one-off" ? null : { code: code, set: s, title: s.t, lessons: s.L.map(function (l, i) { return { set: s, n: i + 1, l: l }; }), tags: s.tags };
    return { code: code, set: s, title: s.L[n - 1].t, lessons: [{ set: s, n: n, l: s.L[n - 1] }], tags: s.one[n - 1], single: true };
  }
  var BLOCKS = data.sets.filter(function (s) { return s.k !== "one-off"; }).map(function (s) { return lookup(s.id); });
  var SINGLES = [];
  data.sets.forEach(function (s) { if (s.one) s.L.forEach(function (_, i) { SINGLES.push(lookup(s.id + "." + (i + 1))); }); });

  function match(b, interests) { // 0 to 3, a little more if it fits several
    var best = 0, sum = 0;
    interests.forEach(function (k) { var v = b.tags[k] || 0; sum += v; if (v > best) best = v; });
    return best + Math.min(sum - best, 3) * 0.2;
  }
  function labs(b) { return b.lessons.filter(function (x) { return x.l.r; }).length; }
  function clash(code, used) { // the missions are one set and also single lessons
    code = code.split(":")[0];
    return used[code] || (code === "missions" && Object.keys(used).some(function (u) { return u.indexOf("missions.") === 0; })) ||
      (code.indexOf("missions.") === 0 && used.missions);
  }
  function month(cfg, cal, lanes, at) {
    var w = cal[Math.min(cal.length - 1, Math.floor(at * lanes / Math.max(cfg.rate, 0.01)))];
    return +w.date.slice(5, 7);
  }

  function settings(o) {
    var f = fit(o.minutes), cal = calendar(o.start, o.weeks), slots = [], n = 0;
    // keep the last class of each term of six or more weeks, in plans of 12 weeks or more, for catching up, portfolios and certificates
    var size = {}, end = {};
    cal.forEach(function (w) { size[w.term] = (size[w.term] || 0) + 1; end[w.term] = w.n; });
    cal.forEach(function (w) {
      for (var c = 1; c <= o.classes; c++) slots.push({ week: w, c: c, spare: o.weeks >= 12 && size[w.term] >= 6 && end[w.term] === w.n && c === o.classes, items: [] });
    });
    slots.forEach(function (s) { if (!s.spare) n++; });
    var cfg = { o: o, fit: f, cal: cal, slots: slots, total: Math.floor(n / f.classes) * f.lessons, rate: o.classes * f.lessons / f.classes };
    cfg.lanes = Math.max(1, Math.min(cfg.total, Math.round(cfg.rate)));
    return cfg;
  }

  function laneLength(cfg, i) { return Math.ceil((cfg.total - i) / cfg.lanes); }

  function choose(cfg, lane, i, used, rand) { // fills one lane (one lesson a week) to its full length
    var o = cfg.o, len = laneLength(cfg, i), at = lane.reduce(function (a, b) { return a + b.lessons.length; }, 0);
    function add(b) { lane.push(b); used[b.code.split(":")[0]] = 1; at += b.lessons.length; }
    function repeats(b) { // topics already in the plan that nobody asked for
      var n = 0;
      Object.keys(b.tags).forEach(function (t) {
        if (b.tags[t] < 2 || o.interests.indexOf(t) >= 0) return;
        Object.keys(used).forEach(function (u) { if ((lookup(u).tags[t] || 0) >= 2 && !lookup(u).single) n++; });
      });
      return Math.min(n, 4);
    }
    function ok(b) { return !clash(b.code, used) && !(o.lab === 0 && labs(b) / b.lessons.length > 0.4); }
    function single(min) {
      var best = null, top = -1;
      SINGLES.forEach(function (b) {
        if (!ok(b)) return;
        var m = match(b, o.interests); if (m < min) return;
        var v = m * 10 + rand() * 6 + (o.minutes < 55 && b.set.id === "missions" ? 3 : 0);
        if (v > top) { top = v; best = b; }
      });
      return best;
    }
    if (!at && i === 0 && len >= 14) {
      var st = data.starters.map(lookup).filter(ok);
      if (st.length) add(st[Math.floor(rand() * Math.min(3, st.length))]);
    }
    while (at < len) {
      var rem = len - at, last = lane[lane.length - 1], best = null, top = -1e9, mo = month(cfg, cfg.cal, cfg.lanes, at);
      BLOCKS.forEach(function (b) {
        var n = b.lessons.length, s = b.set;
        if (n > rem || !ok(b)) return;
        var v = match(b, o.interests) * 10 + rand() * 6;
        if ((s.good || []).indexOf(mo) >= 0) v += 5;
        if ((s.bad || []).indexOf(mo) >= 0) v -= 9;
        if (last && !last.single) v += (last.set.k === "module") !== (s.k === "module") ? 5 : -3; // long, then short
        if (rem - n === 0) v += 4;
        v -= 2.5 * repeats(b);
        if (s.id === "missions" && o.minutes >= 45 && o.minutes < 55) v += 4;
        if (v > top) { top = v; best = b; }
      });
      if (o.interests.length && rem >= 4 && !(best && match(best, o.interests) >= 2)) { // the right module may be too long: use its first lessons
        var cuts = BLOCKS.filter(function (b) { return b.set.part && b.lessons.length > rem && ok(b) && match(b, o.interests) >= 2; });
        if (cuts.length) { cuts.sort(function (a, b) { return match(b, o.interests) - match(a, o.interests); }); add(lookup(cuts[0].code + ":" + rem)); continue; }
      }
      if (best && o.interests.length && match(best, o.interests) < 1) { // nothing long left on their interests: try single lessons first
        var one = single(1.9);
        if (one) { add(one); continue; }
      }
      if (best) { add(best); continue; }
      var x = single(0);
      if (!x) { SINGLES.some(function (b) { if (!clash(b.code, used)) { x = b; return true; } }); }
      if (!x) break; // every lesson in the bank is used
      add(x);
    }
    return lane;
  }

  function build(o, lanes) { // lanes: lists of codes to keep, from a link or a swap
    var cfg = settings(o), rand = rng(o.seed * 7919 + 17), used = {}, out = [];
    var given = (lanes || []).map(function (l) { return l.map(lookup).filter(Boolean); });
    for (var i = 0; i < cfg.lanes; i++) {
      var keep = [], at = 0, len = laneLength(cfg, i);
      (given[i] || []).forEach(function (b) { if (at + b.lessons.length <= len && !clash(b.code, used)) { keep.push(b); used[b.code.split(":")[0]] = 1; at += b.lessons.length; } });
      out.push(keep);
    }
    out.forEach(function (l, i) { choose(cfg, l, i, used, rand); });
    cfg.lanesOut = out;
    // deal the lanes out a lesson at a time, then into class slots in order
    var rows = out.map(function (l, i) { var a = []; l.forEach(function (b, j) { b.lessons.forEach(function (x, k) { a.push({ set: x.set, n: x.n, l: x.l, lane: i, pos: j, k: k, of: b.lessons.length, single: !!b.single }); }); }); return a; });
    var order = [], r, most = Math.max.apply(null, rows.map(function (a) { return a.length; }));
    for (r = 0; r < most; r++) rows.forEach(function (a) { if (a[r]) order.push(a[r]); });
    var free = cfg.slots.filter(function (s) { return !s.spare; }), q = 0;
    order.forEach(function (x) {
      if (cfg.fit.classes === 2) { free[q++].items.push({ x: x, part: 1 }); free[q++].items.push({ x: x, part: 2 }); }
      else { free[q].items.push({ x: x }); if (free[q].items.length >= cfg.fit.lessons) q++; }
    });
    cfg.slots.forEach(function (s) { if (!s.items.length) s.spare = true; });
    cfg.lessons = order;
    return cfg;
  }

  function options(cfg, lane, pos) { // what could replace a block: anything that fits before the end of its lane
    var l = cfg.lanesOut[lane], used = {}, room = laneLength(cfg, lane);
    cfg.lanesOut.forEach(function (a, i) { a.forEach(function (b, j) { if (i !== lane || j !== pos) used[b.code.split(":")[0]] = 1; }); });
    l.slice(0, pos).forEach(function (b) { room -= b.lessons.length; });
    return BLOCKS.map(function (b) { return b.lessons.length > room && b.set.part && room >= 4 ? lookup(b.code + ":" + room) : b; }).concat(SINGLES).filter(function (b) { return b.lessons.length <= room && b.code !== l[pos].code && !clash(b.code, used); });
  }

  function split(l, minutes) { // where to stop a lesson that runs over two short classes
    var best = null;
    (l.s || []).forEach(function (s) { if (s[0] <= minutes && l.m - s[0] <= minutes) best = s; });
    return best;
  }

  /* shopping: things used up are added together; things reused are listed once, in the term they are first needed */
  function shopping(uses) { // uses: [{e, term, weeks}]
    var by = {}, terms = {};
    uses.forEach(function (u) {
      (u.e || []).forEach(function (p) {
        var a = by[p[0]] || (by[p[0]] = { terms: {}, first: u.term });
        a.first = Math.min(a.first, u.term);
        var t = a.terms[u.term] || (a.terms[u.term] = { n: 0, sum: 0, max: 0, weeks: [] });
        t.sum += p[1]; t.max = Math.max(t.max, p[1]);
        u.weeks.forEach(function (w) { if (t.weeks.indexOf(w) < 0) t.weeks.push(w); });
      });
    });
    Object.keys(by).forEach(function (i) {
      var it = data.items[i], a = by[i], ks = Object.keys(a.terms).map(Number);
      function put(t, n, weeks) { (terms[t] || (terms[t] = [])).push({ i: +i, name: it[0], shop: it[1], how: it[2], unit: it[3], n: n, weeks: weeks }); }
      if (it[2] === "R" || it[2] === "S") {
        var all = []; ks.forEach(function (t) { all = all.concat(a.terms[t].weeks); });
        put(a.first, Math.max.apply(null, ks.map(function (t) { return a.terms[t].max; })), all.filter(function (w, j) { return all.indexOf(w) === j; }).sort(function (x, y) { return x - y; }));
      } else ks.forEach(function (t) { var x = a.terms[t]; put(t, it[2] === "T" ? Math.max(x.max, Math.ceil(x.sum / 2)) : x.sum, x.weeks.sort(function (p, q) { return p - q; })); });
    });
    return terms;
  }
  function planUses(cfg) {
    var u = [], weeks = {}; // some modules list their kit for the whole module, so it covers every week the module runs
    cfg.slots.forEach(function (s) { s.items.forEach(function (it) { var a = weeks[it.x.set.id] || (weeks[it.x.set.id] = []); if (a.indexOf(s.week.n) < 0) a.push(s.week.n); }); });
    cfg.slots.forEach(function (s) { s.items.forEach(function (it) { if (it.part !== 2) u.push({ e: it.x.l.e, term: s.week.term, weeks: it.x.set.whole ? weeks[it.x.set.id] : [s.week.n] }); }); });
    return u;
  }
  function allUses() { var u = []; data.sets.forEach(function (s) { s.L.forEach(function (l) { u.push({ e: l.e, term: 0, weeks: [] }); }); }); return u; }

  return { build: build, options: options, split: split, shopping: shopping, planUses: planUses, allUses: allUses, lookup: lookup, match: match, labs: labs };
}

function qty(n, unit) {
  function r(x) { return String(x >= 100 ? Math.ceil(x / 10) * 10 : x >= 10 ? Math.ceil(x) : Math.ceil(x * 10 - 1e-6) / 10); }
  if (unit === "g" && n >= 1000) return r(n / 1000) + " kg";
  if (unit === "ml" && n >= 1000) return r(n / 1000) + (r(n / 1000) === "1" ? " litre" : " litres");
  if (unit === "ml" || unit === "g" || unit === "cm" || unit === "m" || unit === "kg") return r(n) + " " + unit;
  if (!unit) return String(Math.ceil(n));
  if (n === 1 || Math.ceil(n) === 1) unit = unit.replace(/^(bottles|packs|bags|rolls|tins|tubes|sheets|sets|pairs|heads|balls|litres|books|packets|punnets|tablespoons|pieces|lengths)\b/, function (w) { return w.slice(0, -1); }).replace("half sheets", "half sheet");
  return Math.ceil(n) + " " + (n > 1 ? unit.replace(/^(bottle|pack|bag|jar|tub|roll|box|set|pot)\b(?!s)/, function (w) { return w === "box" ? "boxes" : w + "s"; }) : unit);
}

var api = { Planner: Planner, termEnds: TERM_ENDS, calendarEnd: CALENDAR_END, calendar: calendar, defaultStart: defaultStart, monday: monday, fit: fit, qty: qty };
if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
root.TYPlanner = api;
})(typeof self !== "undefined" ? self : this);
