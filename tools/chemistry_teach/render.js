// Renders the drawings: node render.js jobs.json   (each job: {html, out, w, h})
const { chromium } = require(process.env.PW || 'playwright'), fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2])), css = fs.readFileSync(process.argv[3], 'utf8'), b = await chromium.launch();
  await Promise.all([0, 1, 2].map(async (k) => {
    const c = await b.newContext({ deviceScaleFactor: 1 }), p = await c.newPage();
    for (let i = k; i < jobs.length; i += 3) {
      const j = jobs[i]; await p.setViewportSize({ width: j.w, height: j.h });
      await p.setContent(`<style>${css}*{margin:0}body{font-family:'Source Sans 3','DejaVu Sans'}svg{display:block}</style>${j.svg}`); await p.evaluate(() => document.fonts.ready);
      await p.screenshot({ path: j.out, omitBackground: true });
    }
  })); await b.close();
})();
