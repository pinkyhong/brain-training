/* 数立方体 安全区模拟验证：注入 --sys-top:28px / --sys-bottom:24px（模拟 APK 壳），
   截图 detail / practice / play(easy,hard) / tutorial 四屏，检查 topbar 首元素与 HUD 末元素
   是否落进系统栏区域（重叠=按不到）。 */
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const { CHROME, BASE, LAUNCH_ARGS } = require('./env');

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: LAUNCH_ARGS
      .concat(['--font-render-hinting=none']),
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 412, height: 892, deviceScaleFactor: 2 });
  await page.goto(BASE, { waitUntil: 'networkidle0' });
  // 模拟壳注入的系统栏高度（Android WebView env() 恒为 0，必须用 --sys-*）
  await page.evaluate(() => {
    const s = document.documentElement.style;
    s.setProperty('--sys-top', '28px');
    s.setProperty('--sys-bottom', '24px');
  });
  await new Promise(r => setTimeout(r, 500));

  const shot = (name) => page.screenshot({ path: `/tmp/cube_safe_${name}.png` });

  // 1) 详情屏：从 hub 点进数立方体
  await page.evaluate(() => { document.querySelector('[data-ng="cube"]').click(); });
  await new Promise(r => setTimeout(r, 400));
  await shot('detail');

  // 检查详情屏 topbar 顶部距离
  const detailCheck = await page.evaluate(() => {
    const bar = document.querySelector('#ngdetail .topbar');
    const r = bar.getBoundingClientRect();
    return { top: r.top, bottom: window.innerHeight - r.bottom };
  });

  // 2) 对局屏 easy
  await page.evaluate(() => { document.getElementById('ngPracticeBtn').click(); });
  await new Promise(r => setTimeout(r, 400));
  await page.evaluate(() => { document.getElementById('ngStartBtn').click(); });
  await new Promise(r => setTimeout(r, 900));
  await shot('play_easy');
  const playEasyCheck = await page.evaluate(() => {
    const bar = document.querySelector('#ngplay .topbar');
    const hud = document.getElementById('ngHud');
    const rb = bar.getBoundingClientRect(), rh = hud.getBoundingClientRect();
    const stage = document.getElementById('ngStage').getBoundingClientRect();
    return {
      topbarTop: rb.top, topbarBottom: rb.bottom,
      hudBottomGap: window.innerHeight - rh.bottom,
      hudTop: rh.top, stageBottom: stage.bottom,
      overlap: rh.top < rb.bottom, hudOffscreen: rh.bottom > window.innerHeight,
    };
  });

  // 3) 对局屏 hard（4×4 最挤）
  await page.evaluate(() => { document.getElementById('ngBack').click(); });
  await new Promise(r => setTimeout(r, 300));
  await page.evaluate(() => {
    document.getElementById('ngPracticeBtn').click();
  });
  await new Promise(r => setTimeout(r, 300));
  await page.evaluate(() => {
    const cards = document.querySelectorAll('#ngDiff .size-card');
    cards[cards.length - 1].click();
    document.getElementById('ngStartBtn').click();
  });
  await new Promise(r => setTimeout(r, 900));
  await shot('play_hard');
  const playHardCheck = await page.evaluate(() => {
    const bar = document.querySelector('#ngplay .topbar');
    const hud = document.getElementById('ngHud');
    const rb = bar.getBoundingClientRect(), rh = hud.getBoundingClientRect();
    return {
      topbarTop: rb.top,
      hudTop: rh.top, hudBottomGap: window.innerHeight - rh.bottom,
      overlap: rh.top < rb.bottom, hudOffscreen: rh.bottom > window.innerHeight,
    };
  });

  // 4) 教学屏
  await page.evaluate(() => { document.getElementById('ngBack').click(); });
  await new Promise(r => setTimeout(r, 300));
  await page.evaluate(() => { document.getElementById('ngTutBtn').click(); });
  await new Promise(r => setTimeout(r, 500));
  await shot('tut');
  const tutCheck = await page.evaluate(() => {
    const bar = document.querySelector('#ngtutorial .topbar');
    const btns = document.querySelector('#ngtutorial .tut-btns');
    const rb = bar.getBoundingClientRect(), rt = btns.getBoundingClientRect();
    return { topbarTop: rb.top, btnsBottomGap: window.innerHeight - rt.bottom };
  });

  console.log(JSON.stringify({ detailCheck, playEasyCheck, playHardCheck, tutCheck }, null, 2));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
