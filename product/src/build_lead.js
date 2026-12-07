// Renders lead_magnet.html to PDF (A4) and one PNG per page for review.
// Usage: node build.js [previewDir]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const previewDir = process.argv[2];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, 'lead_magnet.html'));
  await p.evaluate(() => document.fonts.ready);

  // Report any page whose content runs into the footer.
  const over = await p.evaluate(() => [...document.querySelectorAll('.page')].map((pg, i) => {
    const inner = pg.querySelector('.inner');
    const max = Math.max(...[...inner.children].map(c => c.getBoundingClientRect().bottom));
    const foot = pg.querySelector('.foot');
    const limit = foot ? foot.getBoundingClientRect().top - 6 : pg.getBoundingClientRect().bottom - 40;
    return { page: i + 1, overflowPx: Math.round(max - limit) };
  }).filter(x => x.overflowPx > 0));
  console.log('overflow', JSON.stringify(over));

  const out = path.resolve(__dirname, '..', '10_Mistakes_Free_Guide.pdf');
  await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  console.log('pdf', out);

  if (previewDir) {
    fs.mkdirSync(previewDir, { recursive: true });
    const pages = await p.$$('.page');
    for (let i = 0; i < pages.length; i++) {
      await pages[i].screenshot({ path: path.join(previewDir, `p${String(i + 1).padStart(2, '0')}.png`) });
    }
  }
  await b.close();
})();
