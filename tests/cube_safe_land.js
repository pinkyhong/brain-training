/* 数立方体 横屏矮屏 + 安全区模拟：740x360（典型手机横屏），
   验证 hard 对局在 overflow:hidden 的 #ngplay 里不被裁切、不与系统栏重叠。 */
const puppeteer = require('puppeteer-core');
const { CHROME, BASE, LAUNCH_ARGS } = require('./env');

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME, headless: 'new',
    args: LAUNCH_ARGS.concat(['--font-render-hinting=none']),
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 740, height: 360, deviceScaleFactor: 2 });
  await page.goto(BASE, { waitUntil: 'networkidle0' });
  await page.evaluate(() => {
    const s = document.documentElement.style;
    s.setProperty('--sys-top', '24px');
    s.setProperty('--sys-bottom', '20px');
  });
  await new Promise(r => setTimeout(r, 400));
  await page.evaluate(() => { document.querySelector('[data-ng="cube"]').click(); });
  await new Promise(r => setTimeout(r, 300));
  await page.evaluate(() => { document.getElementById('ngPracticeBtn').click(); });
  await new Promise(r => setTimeout(r, 300));
  await page.evaluate(() => {
    const cards = document.querySelectorAll('#ngDiff .size-card');
    cards[cards.length - 1].click();
    document.getElementById('ngStartBtn').click();
  });
  await new Promise(r => setTimeout(r, 900));
  const check = await page.evaluate(() => {
    const bar = document.querySelector('#ngplay .topbar').getBoundingClientRect();
    const hud = document.getElementById('ngHud').getBoundingClientRect();
    const card = document.querySelector('#ngStage .ng-card').getBoundingClientRect();
    return {
      topbarTop: bar.top, topbarBottom: bar.bottom,
      hudTop: hud.top, hudBottomGap: window.innerHeight - hud.bottom,
      cardTop: card.top, cardBottom: card.bottom,
      overlapTop: card.top < bar.bottom, overlapBottom: card.bottom > hud.top,
      cardClipped: card.bottom > window.innerHeight,
    };
  });
  await page.screenshot({ path: '/tmp/cube_safe_land.png' });
  console.log(JSON.stringify(check, null, 2));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
