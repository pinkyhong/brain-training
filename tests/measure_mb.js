// 测量 360x640 下 memo/balance 各部分高度，确定需要压缩多少
const puppeteer = require('puppeteer-core');
const { CHROME, BASE } = require('./env');
(async () => {
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new',
    args: ['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'] });
  const p = await b.newPage();
  await p.setViewport({ width: 360, height: 640, deviceScaleFactor: 1 });
  await p.goto(BASE, { waitUntil: 'networkidle2', timeout: 40000 });
  await p.evaluate(() => {
    document.documentElement.style.setProperty('--sys-top','28px');
    document.documentElement.style.setProperty('--sys-bottom','24px');
  });
  for (const k of ['memo','balance']) {
    for (const diff of ['easy','medium','hard']) {
      await p.evaluate((k,d) => { ngStart(k,d,12345,'practice'); }, k, diff);
      await new Promise(r => setTimeout(r, k==='memo' ? 1200 : 400));
      const m = await p.evaluate(() => {
        const card = document.querySelector('#ngStage .ng-card');
        const hud = document.getElementById('ngHud');
        const grid = document.querySelector('.ng-memo');
        const svg = document.querySelector('.ng-balance svg');
        const opts = document.querySelector('#ngStage .ng-options');
        const parts = [];
        if (grid) parts.push('grid ' + Math.round(grid.getBoundingClientRect().width) + 'x' + Math.round(grid.getBoundingClientRect().height));
        if (svg) parts.push('svgH ' + Math.round(svg.getBoundingClientRect().height));
        if (opts) parts.push('opts ' + Math.round(opts.getBoundingClientRect().height));
        const cr = card.getBoundingClientRect(), hr = hud.getBoundingClientRect();
        return { card: Math.round(cr.height), hudTop: Math.round(hr.top), hudOut: Math.round(hr.bottom - innerHeight), parts: parts.join(', ') };
      });
      console.log(k + ' ' + diff + ': ' + JSON.stringify(m));
    }
  }
  await b.close();
})().catch(e => { console.log('FAILED:', e.message); process.exit(1); });
