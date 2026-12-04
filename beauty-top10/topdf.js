// node topdf.js out/2026-12-05.html  -> 같은 이름 .pdf
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const src = path.resolve(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + src, { waitUntil: 'networkidle' });
  await p.pdf({ path: src.replace(/\.html$/, '.pdf'), format: 'A4', printBackground: true });
  await b.close();
  console.log(src.replace(/\.html$/, '.pdf'));
})();
