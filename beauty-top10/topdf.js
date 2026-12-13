// node topdf.js out/2026-12-05.html  -> 같은 이름 .pdf
// 클라우드: playwright(내장 Chromium) / 윈도우: playwright-core + 설치된 Chrome
const path = require('path');
let pw;
try { pw = require('playwright'); } catch (e) { pw = require('playwright-core'); }
(async () => {
  const src = path.resolve(process.argv[2]);
  const opts = process.platform === 'win32' ? { channel: 'chrome' } : {};
  const b = await pw.chromium.launch(opts);
  const p = await b.newPage();
  await p.goto('file:///' + src.replace(/\\/g, '/'), { waitUntil: 'networkidle' });
  await p.pdf({ path: src.replace(/\.html$/, '.pdf'), format: 'A4', printBackground: true });
  await b.close();
  console.log(src.replace(/\.html$/, '.pdf'));
})();
