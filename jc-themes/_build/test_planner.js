// Checks the Junior Cycle Science year planner across every year group, class length and size of plan: node jc-themes/_build/test_planner.js
const fs = require("fs"), path = require("path"), assert = require("assert"), D = path.join(__dirname, "..", "planner");
const T = require("../../ty/planner/planner.js"), J = require("../planner/planner.js");
const data = JSON.parse(fs.readFileSync(path.join(D, "planner-data.json"), "utf8")), P = J.Planner(data, T.calendar);
const site = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "lessons.json"), "utf8")).units;
let runs = 0;

// every lesson on the site is in the planner once
site.forEach((u, i) => assert.deepStrictEqual(u.lessons.map(l => l.n + l.t).sort(), data[i].L.map(l => l.n + l.t).sort(), "Unit " + u.n));

for (const year of [1, 2, 3]) for (const start of ["2026-09-01", "2027-01-11", "2027-08-30"]) for (const weeks of [1, 3, 8, 20, 33, 40]) for (const classes of [1, 2, 3, 4, 6])
  for (const minutes of [35, 40, 45, 58, 60, 80, 90, 120]) for (const cba of [false, true]) for (const test of [false, true]) for (const off of [[], ["2027-02-01", "2027-05-10"]]) for (const units of [P.yearUnits(year), P.yearUnits(year).slice(2).reverse()]) {
    const o = { year, start, weeks, classes, minutes, cba: cba && year > 1, test, off, units }, c = P.build(o), at = JSON.stringify(o); runs++;
    const items = [].concat(...c.slots.map(s => s.items)), lessons = items.filter(i => i.k === "lesson");
    assert.strictEqual(c.slots.length, weeks * classes, at);
    assert(items.filter(i => i.k === "test").every(t => c.kept.some(x => x.u === t.u)), "test for a unit with no lessons " + at);
    assert.strictEqual(c.cal.filter(w => !w.off).length, weeks, at);
    assert(c.slots.every(s => s.items.length === c.fit.per || s.items[0].k === "cba"), "empty class " + at);
    assert(!c.slots.some(s => off.includes(s.week.date)), at);
    // each kept lesson is taught in full, once, with its parts in order, and units run in the chosen order
    const want = [].concat(...c.kept.map(x => Array.from({ length: x.size }, (_, i) => x.u.u + "." + x.l.n + "." + (x.size > 1 ? i + 1 : 0))));
    assert.deepStrictEqual(lessons.map(i => i.u.u + "." + i.l.n + "." + i.part), want, at);
    assert.strictEqual(c.kept.length + c.cut.length, units.reduce((a, n) => a + P.unit(n).L.length, 0), at);
    assert(!c.cut.length || items.filter(i => ["p2", "flex", "catch", "rev"].includes(i.k)).length < 3, "left out a lesson with time to spare " + at);
    assert(!c.cut.some(x => x.l.keep), "lab safety left out " + at);
    assert.strictEqual(items.filter(i => i.k === "test").length, c.tests, at);
    const cbaAt = c.slots.map((s, i) => s.items[0].k === "cba" ? i : -1).filter(i => i >= 0);
    assert.strictEqual(cbaAt.length, c.cbaSlots, at);
    assert(cbaAt.every((x, i) => !i || x === cbaAt[i - 1] + 1), "CBA split " + at);
  }
console.log("ok: " + runs + " plans");
