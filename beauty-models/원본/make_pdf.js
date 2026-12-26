// 공고 txt를 72번 HTML에 끼워 넣고 72·73번 PDF를 만든다. 실행: node make_pdf.js
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const out = path.dirname(__dirname);
const parts = fs.readFileSync(path.join(out, '72_복사용_공고문.txt'), 'utf8')
  .split(/=+\n\d\. .*\n=+\n/).slice(1);

const block = (text) => '<pre>' + text.trim()
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
  .replace(/\[ \]/g, '□')
  .replace(/\[(?!재택)[^\]]+\]/g, (m) => `<mark>${m}</mark>`) + '</pre>';

const days = [1, 8, 15, 22].map((w) =>
  '<tr>' + [0, 1, 2, 3, 4, 5, 6].map((d) => `<td>${w + d}일 □</td>`).join('') + '</tr>').join('');

const jobs = {
  '72_모델모집_공고세트': Object.fromEntries(parts.map((p, i) => [`<!--S${i + 1}-->`, block(p)])),
  '73_셀프캠_촬영안내서_모델용': { '<!--CAL-->': `<table style="text-align:center">${days}</table>` },
};

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [name, subs] of Object.entries(jobs)) {
    let src = fs.readFileSync(path.join(__dirname, `${name}.html`), 'utf8');
    for (const [key, value] of Object.entries(subs)) src = src.replace(key, () => value);
    const tmp = path.join(__dirname, `_${name}.html`);
    fs.writeFileSync(tmp, src);
    await page.goto(pathToFileURL(tmp).href);
    await page.evaluate(() => document.fonts.ready.then(() => true));
    await page.pdf({ path: path.join(out, `${name}.pdf`), preferCSSPageSize: true, printBackground: true });
    fs.unlinkSync(tmp);
  }
  await browser.close();
})();
