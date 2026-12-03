// Exporta cada slide como PNG 1080x1350 e gera uma prévia (contact sheet) por carrossel.
// Uso: node exportar.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const FILES = process.argv.slice(2).length ? process.argv.slice(2) : ['carrossel-1-juros', 'carrossel-2-selic', 'carrossel-3-mcmv', 'carrossel-4-renda', 'carrossel-5-retrospectiva', 'carrossel-6-2027', 'carrossel-7-erros', 'carrossel-8-aluguel', 'carrossel-9-fgts', 'carrossel-10-terreno-apto', 'carrossel-11-documentos'];

(async () => {
  const browser = await chromium.launch();
  for (const name of FILES) {
    const outDir = path.join(__dirname, 'png', name);
    fs.mkdirSync(outDir, { recursive: true });
    const page = await browser.newPage({ viewport: { width: 420, height: 525 }, deviceScaleFactor: 1080 / 420 });
    await page.goto('file://' + path.join(__dirname, name + '.html'), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(1500);
    const total = await page.evaluate(() => {
      document.querySelectorAll('.ig-header,.ig-dots,.ig-actions,.ig-caption').forEach(e => (e.style.display = 'none'));
      document.querySelector('.ig-frame').style.cssText = 'width:420px;height:525px;border-radius:0;box-shadow:none;overflow:hidden;margin:0;';
      document.body.style.cssText = 'padding:0;margin:0;display:block;overflow:hidden;';
      return document.querySelectorAll('.slide').length;
    });
    for (let i = 0; i < total; i++) {
      await page.evaluate(i => {
        const t = document.querySelector('.carousel-track');
        t.style.transition = 'none';
        t.style.transform = `translateX(${-i * 420}px)`;
      }, i);
      await page.waitForTimeout(200);
      await page.screenshot({ path: path.join(outDir, `slide_${i + 1}.png`), clip: { x: 0, y: 0, width: 420, height: 525 } });
    }
    await page.close();
    console.log(name, total, 'slides');
  }
  await browser.close();
})();
