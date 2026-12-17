// Draws each job's HTML file to PDF with headless Chromium. Used by resources.py.
const {chromium} = require('playwright');
const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const j of jobs) {
    await page.goto('file://' + j.html, {waitUntil: 'networkidle'});
    await page.evaluate(() => document.fonts.ready);
    const foot = await page.evaluate(() => (document.querySelector('meta[name=foot]') || {}).content || '');
    const esc = s => s.replace(/[&<>]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;'})[c]);
    await page.pdf({path: j.pdf, format: 'A4', printBackground: true, preferCSSPageSize: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: '<div style="font:7pt Arial,sans-serif;color:#8a958c;width:100%;padding:0 14mm;display:flex;justify-content:space-between"><span>FIOS Learning · Junior Cycle Science by Theme · ' + esc(foot) + '</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'});
  }
  await browser.close();
})();
