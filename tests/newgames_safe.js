// 新游戏安全区/横屏通用验证：竖屏(412×892, --sys-top:28/--sys-bottom:24) + 横屏(740×360)
const puppeteer = require('puppeteer-core');
const { CHROME, BASE } = require('./env');
const GAMES = process.env.GAMES ? process.env.GAMES.split(',') : ['reverse','memo','view','shadow','balance','focus','add'];
(async () => {
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'] });
  const out = [];
  async function check(w, h, tag) {
    const p = await b.newPage();
    await p.setViewport({ width: w, height: h, deviceScaleFactor: 2 });
    await p.goto(BASE, { waitUntil: 'networkidle2', timeout: 40000 });
    for (const k of GAMES) {
      await p.evaluate((k) => { ngDetail(k); ngStart(k,'hard',12345,'practice');
        document.documentElement.style.setProperty('--sys-top','28px');
        document.documentElement.style.setProperty('--sys-bottom','24px'); }, k);
      await new Promise(r => setTimeout(r, k==='reverse'||k==='memo' ? 4200 : 500));
      const m = await p.evaluate(() => {
        const stage = document.getElementById('ngStage');
        const card = stage.querySelector('.ng-card, .ng-maze-wrap');
        const hud = document.getElementById('ngHud');
        const topbar = document.querySelector('#ngplay .topbar');
        if (!card) return { noCard: true };
        const cr = card.getBoundingClientRect(), hr = hud.getBoundingClientRect(), tr = topbar.getBoundingClientRect();
        return { clipped: cr.left < -1 || cr.right > innerWidth + 1 || cr.bottom > innerHeight - 1,
          hudGap: Math.round(innerHeight - hr.bottom), topTop: Math.round(tr.top),
          cardH: Math.round(cr.height) };
      });
      out.push(tag + ' ' + k + ': ' + JSON.stringify(m));
      if (w === 412 && k !== 'add') await p.screenshot({ path: '/tmp/ng_' + k + '.png' });
    }
    await p.close();
  }
  await check(412, 892, 'portrait');
  await check(740, 360, 'landscape');
  console.log(out.join('\n'));
  await b.close();
})().catch(e => { console.log('FAILED:', e.message); process.exit(1); });
